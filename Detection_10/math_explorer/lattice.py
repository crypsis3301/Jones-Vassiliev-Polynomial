"""Integral spans of leading matrices for local five-strand changes."""
from itertools import permutations
from math import gcd

from .insertions import (EYE, ZERO, add, pair, product, jets, permword, table)
from .compatibility import inverse, verify, words


def echelon(rows):
    """Canonical row Hermite form, using only unimodular row operations."""
    basis = {}
    for v in rows:
        while True:
            i = next((j for j,a in enumerate(v) if a), None)
            if i is None:
                break
            if i not in basis:
                basis[i] = v if v[i]>0 else tuple(-x for x in v)
                break
            b = basis[i]
            v = add(v,b,-(v[i]//b[i]))
            if v[i]:
                basis[i], v = v, b
    keys = sorted(basis)
    for i in keys:
        for j in keys:
            if j >= i:
                break
            basis[j] = add(basis[j],basis[i],-(basis[j][i]//basis[i][i]))
    return tuple(basis[k] for k in keys)


def conjugators():
    for perm in permutations(range(5)):
        word = permword(perm)
        yield jets(word,0)[0], jets(inverse(word),0)[0]


def commutators(span, transpositions):
    return echelon(add(product(r,v),product(v,r),-1)
                   for r in transpositions for v in span)


def report(span):
    traces = [[pair(a,v) for v in span] for knot, _, (a, _) in table() if knot]
    counts = {gcd(*row) for row in traces}
    verify(counts == {72}, "all knot wirings have leading step 72")
    return {"rank":len(span),
            "pivots":[next(x for x in row if x) for row in span],
            "common_gcd":72, "knot_wirings":len(traces)}


def run():
    z = jets(words()[1],3)
    verify(z[:3]==(EYE,ZERO,ZERO), "order three")
    conjugates = tuple(conjugators())
    span = echelon(product(product(g,z[3]),h) for g,h in conjugates)
    pure = jets([1,1],1)[1]
    transpositions = sorted({product(product(g,pure),h) for g,h in conjugates})
    verify(len(transpositions)==10,"transpositions")
    layers = {3:span}
    for d in range(4,7):
        layers[d] = commutators(layers[d-1], transpositions)
    verify(layers[4]==layers[6], "integral two-step recurrence")
    return {str(d):report(span) for d,span in layers.items()}
