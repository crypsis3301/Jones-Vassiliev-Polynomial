"""Typed, finite Horn search with explicit open conditions and replayable proofs.

All mathematics in an input library is relative to a named trust boundary.
Saturation never treats a proposed rule as established.  A conditional trace
carries the set of *ground instances* that would still need a proof.
"""
from __future__ import annotations

import itertools
import json
import math
import re
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path


class Invalid(ValueError):
    pass


def require(ok, message):
    if not ok:
        raise Invalid(message)


@dataclass(frozen=True)
class Edge:
    key: str
    premises: tuple[str, ...]
    head: str
    info: dict

    @property
    def status(self):
        return self.info["status"]

    @property
    def obligation(self):
        return self.status in ("open", "candidate")

    def serialize(self):
        return dict(self.info, key=self.key, **{"if": list(self.premises), "then": self.head})


def signature(lib, atom, variables=None):
    require(isinstance(atom, str) and atom and atom == " ".join(atom.split()), f"Malformed atom {atom!r}")
    name, *args = atom.split()
    require(name in lib["predicates"], f"Unknown predicate {name}")
    types = lib["predicates"][name]["types"]
    require(len(args) == len(types), f"Wrong arity in {atom}")
    for arg, typ in zip(args, types):
        require(typ in lib["sorts"], f"Unknown type {typ}")
        if arg.startswith("?"):
            require(variables is not None and re.fullmatch(r"\?\w+", arg), f"Unbound variable {arg}")
            require(variables.setdefault(arg, typ) == typ, f"Inconsistent type of {arg}")
        else:
            require(arg in lib["sorts"][typ], f"{arg} in {atom} must have type {typ}")


def compile_library(lib, limit=25000):
    """Validate roles, types and provenance, then expand the finite domains."""
    for prop in ("sorts", "predicates", "goal", "items"):
        require(prop in lib, f"Missing {prop}")
    for name, vals in lib["sorts"].items():
        require(isinstance(vals, list) and vals and all(isinstance(v, str) and
                re.fullmatch(r"[\w.-]+", v) for v in vals)
                and len(vals) == len(set(vals)), f"Bad sort {name}")
    for name, row in lib["predicates"].items():
        require(isinstance(row.get("types"), list) and all(t in lib["sorts"] for t in row["types"])
                and row.get("meaning"), f"Bad predicate {name}")
    for atom in [lib["goal"], *lib.get("questions", [])]:
        signature(lib, atom)
    ids, result = set(), {}
    for item in lib["items"]:
        key = item.get("id", "")
        require(re.fullmatch(r"[\w.-]+", key) and key not in ids, f"Invalid or duplicate id {key}")
        ids.add(key)
        state = item.get("status")
        require(state in {"input", "checked", "open", "candidate", "refuted"}, f"Status needed for {key}")
        require(isinstance(item.get("reason"), str) and item["reason"].strip(), f"Missing reason for {key}")
        if state in {"input", "checked", "refuted"}:
            require(isinstance(item.get("source"), str) and item["source"].strip(), f"Missing evidence for {key}")
        if state == "checked":
            require(all(isinstance(item.get(k), str) and item[k].strip() for k in ("author", "reviewer"))
                    and item["author"].strip().casefold() != item["reviewer"].strip().casefold(),
                    f"Distinct reviewer required for {key}")
        tail = item.get("if", [])
        require(isinstance(tail, list) and "then" in item, f"Malformed rule {key}")
        require(state not in {"open", "refuted"} or not tail, f"{state} must be an atom")
        if state in {"candidate", "open"}:
            require(item.get("test") and item.get("query"), f"Missing test or search terms for {key}")
        variables = {}
        for atom in [*tail, item["then"]]:
            signature(lib, atom, variables)
        domains = [lib["sorts"][t] for t in variables.values()]
        require(len(result) + math.prod(map(len, domains)) <= limit, "Grounding limit reached. Narrow sorts.")
        for values in itertools.product(*domains):
            env = dict(zip(variables, values))
            tag = key + ("[" + ",".join(values) + "]" if values else "")

            def sub(atom):
                return " ".join(env.get(t, t) for t in atom.split())

            edge = Edge(tag, tuple(dict.fromkeys(map(sub, tail))), sub(item["then"]), item)
            require(not (edge.obligation and not tail and edge.head == lib["goal"]),
                    "Cannot assume the target")
            result[tag] = edge
    return result


def closure(edges, extra=()):
    """Only unconditional inputs and rules admitted by the curator."""
    known = set(extra)
    while True:
        new = {e.head for e in edges.values() if e.status in ("input", "checked")
               and all(p in known for p in e.premises)} - known
        if not new:
            return known
        known.update(new)


def replay(edges, target, steps, missing=()):
    """Independent linear proof checker. Never accepts an undeclared assumption."""
    facts, used = set(), set()
    for tag in steps:
        require(tag in edges, f"Unknown proof step {tag}")
        e = edges[tag]
        require(e.status != "refuted", f"Refutation used as proof {tag}")
        require(set(e.premises) <= facts, f"Premises not yet available at {tag}")
        if e.obligation:
            used.add(tag)
        facts.add(e.head)
    require(used == set(missing) and target in facts, f"Evidence mismatch for {target}")
    return facts


def saturate(edges, budget=500000):
    # A proof is a tuple of rule IDs in dependency order. Only minimal open
    # supports can survive. For equal support prefer a shorter witness.
    front = defaultdict(dict)
    live = [e for e in edges.values() if e.status != "refuted"]
    forbidden = {e.head for e in edges.values() if e.status == "refuted"}
    require(not (closure(edges) & forbidden), "Trusted library contradicts a recorded refutation")
    changed = True
    while changed:
        changed = False
        for e in live:
            if e.head in forbidden or any(not front[p] for p in e.premises):
                continue
            for combo in itertools.product(*(tuple(front[p].items()) for p in e.premises)):
                budget -= 1
                require(budget >= 0, "Search budget exhausted. No completeness claim. Narrow the library.")
                support = frozenset([e.key] if e.obligation else ()).union(*(x[0] for x in combo))
                current = front[e.head]
                if any(old < support for old in current):
                    continue
                proof = tuple(dict.fromkeys(itertools.chain(*(x[1] for x in combo), (e.key,))))
                if support in current and len(current[support]) <= len(proof):
                    continue
                for old in list(current):
                    if support < old:
                        del current[old]
                current[support] = proof
                changed = True
    return front


def analyze(lib, *, without=(), budget=500000):
    all_edges = compile_library(lib)
    skip = set(without)
    require(skip <= {e.info["id"] for e in all_edges.values()}, f"Unknown ablation {skip}")
    edges = {k: e for k, e in all_edges.items() if e.info["id"] not in skip}
    front = saturate(edges, budget)
    trusted = closure(edges)
    reverse = closure(edges, [lib["goal"]])
    reports = {}
    for target in dict.fromkeys([lib["goal"], *lib.get("questions", [])]):
        plans = []
        for missing, proof in sorted(front[target].items(), key=lambda x: (len(x[0]), sorted(x[0]))):
            replay(edges, target, proof, missing)
            # Activate only the proposed instances in this plan, and test
            # all consequences, including those outside the requested trace.
            if missing:
                activated = {
                    k: Edge(k, e.premises, e.head, dict(e.info, status="input")) if k in missing else e
                    for k, e in edges.items()
                }
                would_prove = closure(activated)
                conflicts = sorted(k for k, e in edges.items()
                                   if e.status == "refuted" and e.head in would_prove)
            else:
                conflicts = []
            plans.append({"missing": sorted(missing), "steps": list(proof), "conflicts": conflicts,
                          "implied_by_goal": sorted(k for k in missing if edges[k].head in reverse)})
        require((target in trusted) == any(not p["missing"] for p in plans), "Closure disagreement")
        state = ("derived" if target in trusted else "conditional" if any(not p["conflicts"] for p in plans)
                 else "no_viable_route")
        reports[target] = {"state": state, "plans": plans}
    return {"goal": lib["goal"], "state": reports[lib["goal"]]["state"],
            "without": sorted(skip), "claims": reports, "established": sorted(trusted),
            "edges": {k: e.serialize() for k, e in edges.items()}}


def load(path):
    return json.loads(Path(path).read_text(encoding="utf8"))
