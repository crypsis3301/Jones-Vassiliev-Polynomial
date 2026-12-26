"""Search for a nonabelian fixed tuple inside a prescribed normal coset.

A word p is a signed stabilization of the unknot.  For a kernel word d,
solve t.g.d = (t.p^-1).g in the *actual* finite color space.  Closing
g d g^-1 p then retains all normal-kernel tests and gives a coloring.
Deduplication uses both endpoints, never just the first or their quotient.
"""
from collections import Counter
from itertools import combinations, permutations
from math import comb
from .colors import _act, verify_witness
from .compatibility import (initial, words, comm, inverse, rotation_orbit,
                            word_action, cycles, tl, verify, generated)


def solve_pair(start, target, moves, step, accepts, depth):
    """Generic synchronized breadth-first search for a shortest transporter.

    A witness is a word sending the ordered pair into a chosen relation.
    The transition must be a function of state and move alone. The visited
    set preserves reachability of the relation, not other properties of
    alternative words reaching the same state.
    """
    todo = [(start, target, ())]
    seen = {(start, target)}
    for i, (a, b, word) in enumerate(todo, 1):
        if accepts(a, b):
            return list(word), i
        if len(word) < depth:
            for letter in moves:
                pair = step(a, letter), step(b, letter)
                if pair not in seen:
                    seen.add(pair)
                    todo.append((*pair, word + (letter,)))
    return None, len(todo)


def bracket(word, n, prime, x):
    """Writhe-zero normalized Jones at q=x^2 via vertical closure."""
    if sum(1 if i > 0 else -1 for i in word):
        raise ValueError("Requires writhe zero")
    delta = -x - pow(x, -1, prime)
    total = 0
    for (matching, _), value in tl(word, n, prime, x).items():
        # Follow one closure edge then one pairing edge. Each circle
        # contributes two cycles, one for each direction around the circle.
        perm = [matching[(i + n) % (2*n)] for i in range(2*n)]
        loops = len(cycles(perm)) // 2
        total += value * pow(delta, loops-1, prime)
    return total % prime


def exact_jones(word, n):
    """Reduced ordinary Laurent coefficients for a writhe-zero knot."""
    from .colors import _validate
    word = _validate(n, word, knot=True)
    if sum(1 if i > 0 else -1 for i in word):
        raise ValueError("Requires writhe zero")
    result = Counter()
    for (matching, k), value in tl(word, n).items():
        perm = [matching[(i+n) % (2*n)] for i in range(2*n)]
        loops = len(cycles(perm)) // 2 - 1
        # Expand x^k (-x-x^-1)^loops, with x^2=q.
        for i in range(loops+1):
            result[k+loops-2*i] += value * (-1)**loops * comb(loops, i)
    verify(all(k % 2 == 0 for k, v in result.items() if v), "knot exponents")
    return {k//2: v for k, v in result.items() if v}


def probes():
    # Each generator occurs once, so the chain of disks and bands has
    # disk Seifert surface. The signs enforce zero writhe.
    for order in permutations(range(1, 5)):
        for positive in combinations(range(1, 5), 2):
            yield [i if i in positive else -i for i in order]


def explore(depth=7, cases=10):
    if not 0 <= depth <= 10 or not 1 <= cases <= 144:
        raise ValueError("Choose depth 0..10 and 1..144 cases")
    d = comm(*words())
    top = initial()
    verify(generated(top) == 60, "surjectivity")
    gen, _, label = rotation_orbit(top)
    action = word_action(gen, d)
    moves = (-4, -3, -2, -1, 1, 2, 3, 4)
    evidence = []

    def accepts(a, b):
        return action[label(a)] == label(b) and _act(d, a) == b

    for p in probes():
        g, visited = solve_pair(top, _act(inverse(p), top), moves,
                                lambda t, i: _act((i,), t), accepts, depth)
        row = {"closing_braid": p, "pairs_examined": visited, "conjugator": g}
        evidence.append(row)
        if g is not None:
            word = g + d + inverse(g) + p
            verify(verify_witness(5, word, top), "actual coloring")
            row.update(letters=len(word), quotient="A5")
            row["test"] = "undecided"
            for prime in (11, 19, 23, 29, 31, 37, 41):
                value = bracket(word, 5, prime, 2)
                if value != 1:
                    row.update(test="V differs", prime=prime, q=4, value=value)
                    break
            else:
                # Only an exact Laurent check can promote a survivor.
                polynomial = exact_jones(word, 5)
                row.update(test="exact unit candidate" if polynomial == {0: 1}
                            else "V differs", coefficients=polynomial)
        if len(evidence) == cases:
            break
    return {"depth": depth, "template": "g D inverse(g) p", "top": top,
            "cases": evidence,
            "scope": "First color solution per closing braid. Passing a finite test never certifies Jones unity."}
