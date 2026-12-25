#!/usr/bin/env python3
"""Exposure pages for small connected sums. Run python3 -IB strategy_check.py."""
from collections import Counter
from functools import lru_cache
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
from pathlib import Path

if not __debug__:
    raise RuntimeError("assertions required")
spec = spec_from_file_location("cuts", Path(__file__).resolve().parents[1] /
                               "jones-moment-04" / "check_cuts.py")
cuts = module_from_spec(spec)
spec.loader.exec_module(cuts)
cuts.p, cuts.iota, cuts.scale, cuts.cases = 2, 1, (1, 1), set()


@lru_cache(None)
def cube(edges):
    n = len(edges)//2
    data = {s: cuts.smoothing(s, edges, {}) for s in cuts.bits(n)}
    states = sorted(x for _, _, v in data.values() for x in v)
    dif = []
    for s, src in data.items():
        for j, val in enumerate(s):
            if not val:
                dest = data[s[:j] + (1,) + s[j+1:]]
                dif.extend((x, y) for (y, x, k), c in cuts.saddle(src, dest, j) if not k and c)
    circles = {s: [(min(c), frozenset(i for i,(a,b) in enumerate(edges) if a in c))
                   for c in closed] for s, (closed, _, _) in data.items()}
    return states, dif, circles


@lru_cache(None)
def pages(edges, sites, mark):
    # Compute persistence by prefix-compatible column reduction over F_2.
    # Columns of lower filtration are used first, with latest row as pivot.
    states, dif, circles = cube(edges)
    m = edges[mark][0]
    assert mark in sites
    weight = {s: [a for a,occ in cs if occ & sites and mark not in occ]
              for s,cs in circles.items()}
    f = {(s,x): sum(1-2*x[i] for i in weight[s]) for s,x in states if not x[m]}
    order = sorted(f, key=lambda z: (f[z], -sum(z[0])))
    idx = {z:i for i,z in enumerate(order)}
    columns = [0]*len(order)
    for x,y in dif:
        if x in f and y in f:
            assert idx[x] > idx[y]
            columns[idx[x]] ^= 1 << idx[y]
    drops = Counter()
    pivots = {}
    for i,v in enumerate(columns):
        while v:
            j = v.bit_length()-1
            if j not in pivots:
                pivots[j] = v
                drops[f[order[i]] - f[order[j]]] += 1
                break
            v ^= pivots[j]
    d = len(order)
    out = []
    for r in range(12):
        d -= 2*drops[r]
        out.append(d)
    assert d == len(order)-2*len(pivots)
    return tuple(out)


def test(word1,word2):
    A = cuts.braid(2, word1)
    B = cuts.braid(2, word2)
    off = 4*len(word1)
    b = tuple((x+off,y+off) for x,y in B)
    joint = ((A[0][0],b[0][1]),) + A[1:] + ((b[0][0],A[0][1]),) + b[1:]
    p = len(A)
    counts = Counter()
    diff = None
    for k in (1,2,3,4,5,6):
        for P in combinations(range(len(joint)), k):
            sites = frozenset(P)
            left = frozenset({0} | {x for x in sites if 0<x<p})
            right = frozenset({0} | {x-p for x in sites if x>p})
            a = pages(A, left, 0)
            b0 = pages(B, right, 0)
            product = tuple(x*y for x,y in zip(a,b0))
            all_marks = {pages(joint, sites, m) for m in sites}
            assert len(all_marks) == 1
            out = all_marks.pop()
            counts['cuts'] += 1
            counts['marked'] += k
            counts['length-two deaths'] += (out[1]-out[2])//2
            if sites & {0,p}:
                counts['connector'] += 1
                assert out == product
            elif len(left) == 1 or len(right) == 1:
                counts['insertion'] += 1
                G = A if len(left)>1 else B
                local = frozenset(x if x<p else x-p for x in sites)
                h = b0[-1] if len(left)>1 else a[-1]
                assert out == tuple(h*v for v in pages(G, local, min(local)))
            for r in range(10):
                assert out[r+2] <= product[r] and product[r+2] <= out[r]
            if product != out and len(left)>1 and len(right)>1 and diff is None:
                diff = (P, out[:4], product[:4])
    print(word1,word2,dict(counts),'nonconnector difference',diff)


if __name__ == '__main__':
    test((1,1,1),(1,))
    test((1,1,1),(1,-1,1))
    test((1,1,1),(1,1,1))
