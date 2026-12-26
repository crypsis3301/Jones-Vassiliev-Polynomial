"""Bounded exact test of cyclic wirings of the eight ends of Ren's T3."""

import json
from collections import Counter
from functools import lru_cache
from itertools import product

from .rencheck import WORD, _block, _cap, _cup, _expand


IDENTITY4 = (4, 5, 6, 7, 0, 1, 2, 3)
CYCLIC = (0, 1, 2, 3, 7, 6, 5, 4)
PLANAR = {(1, 0, 3, 2), (3, 2, 1, 0)}


def _reorder(m, order):
    return tuple(order.index(m[i]) for i in order)


def _swap(m, i):
    order = list(range(len(m)))
    j = (i + 1) % len(m)
    order[i], order[j] = order[j], order[i]
    return _reorder(m, order)


def _physical():
    """Trace actual strands, independent of the bracket smoothings."""
    m = _cup(IDENTITY4, 6)
    for g in reversed(WORD):
        m = _swap(m, 4 + abs(g) - 1)
    m, loops = _cap(m, 6)
    return _reorder(m, CYCLIC), loops


def _caps():
    """Deduplicate disjoint joins. A nested pair has only one removal order."""
    labels = tuple(range(8))
    for i in labels:
        first = (i, (i + 1) % 8)
        live = [x for x in labels if x not in first]
        for j, x in enumerate(live):
            y = live[(j + 1) % len(live)]
            if (y - x) % 8 == 1 and x < i:
                continue
            yield first, (x, y)


@lru_cache(None)
def _join(m, i, j):
    """Cap original labels i,j and retain the sorted order of the survivors."""
    p = list(m)
    loop = m[i] == j
    if not loop:
        p[m[i]], p[m[j]] = m[j], m[i]
    return _reorder(p, [k for k in range(len(m)) if k not in (i, j)]), int(loop)


@lru_cache(None)
def _contract(m, caps):
    first, second = caps
    live = [x for x in range(len(m)) if x not in first]
    h, a = _join(m, *first)
    k, b = _join(h, *(live.index(x) for x in second))
    return k, a + b


def _cross(vector, g):
    """Act at cyclic sites |g|-1, |g| mod 8 by A^s I + A^-s E."""
    i, j = abs(g) - 1, abs(g) % 8
    s = 1 if g > 0 else -1
    states = Counter()
    for m, poly in vector.items():
        p = list(m)
        if m[i] != j:
            p[m[i]], p[m[j]] = m[j], m[i]
            p[i], p[j] = j, i
        h = tuple(p)
        for power, coeff in poly.items():
            states[m, power + s, 0] += coeff
            states[h, power - s, int(m[i] == j)] += coeff
    return _expand(states)


def _evaluate(vector, caps):
    states = Counter()
    for m, poly in vector.items():
        h, loops = _contract(m, caps)
        for power, coeff in poly.items():
            states[h, power, loops] += coeff
    return _expand(states)


def _unit(vector):
    """Recognize exactly (-A^3)^k times one of the two planar matchings."""
    if len(vector) != 1:
        return False
    m, poly = next(iter(vector.items()))
    if m not in PLANAR or len(poly) != 1:
        return False
    power, coeff = next(iter(poly.items()))
    return power % 3 == 0 and coeff == (-1 if power // 3 % 2 else 1)


def run() -> dict:
    """Count instructions, including inverse cancellations and braid duplicates."""
    initial = {_reorder(m, CYCLIC): p for m, p in _expand(_block(IDENTITY4)).items()}
    physical, original_loops = _physical()
    caps = list(_caps())
    letters = tuple(s * i for i in range(1, 9) for s in (1, -1))
    rows = []
    hits = []
    for length in range(3):
        row = Counter(dict(length=length, cases=0, closed=0, single_pairing=0, units=0))
        for word in product(letters, repeat=length):
            vector, strands = initial, physical
            for g in word:
                vector = _cross(vector, g)
                strands = _swap(strands, abs(g) - 1)
            for joins in caps:
                output = _evaluate(vector, joins)
                if output.keys() - PLANAR:
                    raise ArithmeticError("Nonplanar smoothing")
                pairing, extra = _contract(strands, joins)
                loops = original_loops + extra
                row["cases"] += 1
                row["closed"] += int(loops > 0)
                row["single_pairing"] += int(len(output) == 1)
                if _unit(output):
                    row["units"] += 1
                    diagram, poly = next(iter(output.items()))
                    power, coeff = next(iter(poly.items()))
                    hits.append(dict(word=list(word), caps=list(map(list, joins)),
                                     physical=list(pairing), circles=loops,
                                     diagram=list(diagram), power=power, coeff=coeff))
        rows.append(dict(row))
    return {
        "scope": (
            "Bottom left to right then top right to left, numbered 0..7. "
            "All ordered words of 0..2 signed cyclic adjacent crossings, "
            "then two cyclic adjacent caps with four survivors. Count distinct "
            "cap sets per word, including braid-equivalent words. Closed counts "
            "cases with a physical circle. Test for one planar pairing times "
            "(-A^3)^k only. Physical connectivity is traced without smoothing. "
            "No isotopy test or conclusion for other exterior tangles."
        ),
        "cap_sets": len(caps),
        "one_cap_each_edge": sum({a // 4 for a, b in c if a // 4 == b // 4} == {0, 1}
                                 for c in caps),
        "by_length": rows,
        "hits": hits,
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
