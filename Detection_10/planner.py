#!/usr/bin/env python3
"""Find minimal sufficient sets of outstanding lemmas in a finite proof plan.

Uses trusted implications only. It checks the combinatorics of a plan, not the
mathematics of its inputs. Python 3.10+, standard library only.
"""
import argparse
from itertools import combinations, product
import json
from math import prod
from pathlib import Path
from random import Random


def _names(items):
    if not isinstance(items, list) or any(
        not isinstance(s, str) or not s.strip() for s in items
    ):
        raise ValueError("Expected a list of nonempty proposition IDs")
    return set(items)


def minimal_sets(goal, facts, candidates, rules):
    """rules is a list of {'if': [id, ...], 'then': id} dictionaries.

    Return an antichain of frozensets. Empty list = no known plan.
    A list containing the empty set = derivable with no open premises.
    """
    _names([goal])
    known = _names(facts)
    allowed = _names(candidates) - known
    if goal in allowed:
        raise ValueError("The target cannot be an outstanding premise")
    nodes = known | allowed | {goal}
    edges = []
    for rule in rules:
        head = rule["then"]
        _names([head])
        tail = _names(rule["if"])
        nodes.update(tail | {head})
        edges.append((tuple(sorted(tail)), head))

    families = {node: set() for node in nodes}
    for node in known:
        families[node].add(frozenset())
    for node in allowed:
        families[node].add(frozenset([node]))

    changed = True
    while changed:
        changed = False
        for tail, head in edges:
            frontier = families[head]
            if frozenset() in frontier:
                continue
            # product snapshots its inputs, including for recursive rules.
            for choices in product(*(families[node] for node in tail)):
                proposal = frozenset().union(*choices)
                if any(old <= proposal for old in frontier):
                    continue
                frontier.difference_update({old for old in frontier if proposal < old})
                frontier.add(proposal)
                changed = True
                if not proposal:
                    break
    return sorted(families[goal], key=lambda s: (len(s), sorted(s)))


def residual_profile(candidates, sets):
    """Exact counts with a fixed vocabulary, bounded to small demonstration plans."""
    basis = sorted(_names(candidates))
    if len(basis) > 16:
        return {"skipped": "more than 16 candidates"}
    bits = {v: 1 << i for i, v in enumerate(basis)}
    total = 1 << len(bits)
    # Mark supersets of sufficient sets by upward closure on Boolean masks.
    enough = bytearray(total)
    for s in sets:
        enough[sum(bits[v] for v in s)] = 1
    for bit in bits.values():
        for mask in range(total):
            if mask & bit:
                enough[mask] |= enough[mask ^ bit]
    gains = {v: sum(enough[mask | bit] for mask in range(total) if not enough[mask])
             for v, bit in bits.items()}
    return {"total": total, "unresolved": total - sum(enough),
            "newly_sufficient_if_proved": gains}


def report(plan):
    fields = ("goal", "facts", "candidates", "rules")
    sets = minimal_sets(**{k: plan[k] for k in fields})
    weights = plan.get("weights", {})
    if any(type(w) is not int or w < 1 for w in weights.values()):
        raise ValueError("Use positive integer planning weights")
    options = [{"missing": sorted(s), "cost": sum(weights.get(x, 1) for x in s)}
               for s in sets]
    options.sort(key=lambda x: (x["cost"], x["missing"]))
    if not sets:
        state = "no_route_in_library"
    elif not sets[0]:
        state = "derivable_from_inputs"
    else:
        state = "conditional"
    return {"goal": plan["goal"], "status": state, "routes": options,
            "profile": residual_profile(plan["candidates"], sets),
            "common_to_all_routes": sorted(set.intersection(*map(set, sets)))
            if sets else []}


def at_most_one_bit(counts):
    """Exact H(p) <= 1 for small integer counts giving rational p_i."""
    if (not counts or any(type(c) is not int or c < 0 for c in counts)
            or not sum(counts)):
        raise ValueError("Expected nonnegative integer counts of positive total")
    total = sum(counts)
    return prod((2*c)**c for c in counts if c) >= total**total


def _brute(goal, facts, candidates, rules):
    """Independent exhaustive reference for small graphs."""
    hits = set()
    pool = sorted(set(candidates) - set(facts))
    for length in range(len(pool)+1):
        for added in combinations(pool, length):
            established = set(facts) | set(added)
            while True:
                expanded = established | {
                    r["then"] for r in rules if set(r["if"]) <= established
                }
                if expanded == established:
                    break
                established = expanded
            if goal in established:
                hits.add(frozenset(added))
    return {s for s in hits if not any(t < s for t in hits)}


def self_test():
    rng = Random(123)
    nodes = list("abcdefg")
    for _ in range(500):
        facts = rng.sample(nodes[:-1], rng.randrange(3))
        candidates = rng.sample(nodes[:-1], rng.randrange(7))
        rules = [{"then": rng.choice(nodes), "if": rng.sample(nodes, rng.randrange(4))}
                 for _ in range(rng.randrange(14))]
        expected = _brute("g", facts, candidates, rules)
        assert set(minimal_sets("g", facts, candidates, rules)) == expected

        profile = residual_profile(candidates, expected)
        all_sets = [set(c) for j in range(len(candidates)+1)
                    for c in combinations(candidates, j)]
        residual = [s for s in all_sets if not any(h <= s for h in expected)]
        assert profile["unresolved"] == len(residual)
        for key in candidates:
            gain = sum(any(h <= s | {key} for h in expected) for s in residual)
            assert profile["newly_sufficient_if_proved"][key] == gain

    circle = [{"if": ["a"], "then": "b"}, {"if": ["b"], "then": "a"}]
    assert minimal_sets("a", [], [], circle) == []
    assert minimal_sets("a", ["b"], [], circle) == [frozenset()]
    assert at_most_one_bit([1, 1, 0, 0])
    assert at_most_one_bit([13, 1, 1, 1])
    assert not at_most_one_bit([1, 1, 1, 1])
    assert not at_most_one_bit([50, 49, 1, 0])
    print("Passed 500 graph and profile comparisons, cycle checks and rational entropy checks.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", nargs="?", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
    if args.plan:
        print(json.dumps(report(json.loads(args.plan.read_text(encoding="utf-8"))), indent=2))
    elif not args.self_test:
        parser.print_help()
