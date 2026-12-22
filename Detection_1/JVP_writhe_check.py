#!/usr/bin/env python3
"""Exact checks for Low Jones coefficients beyond total writhe.

Python 3.10+, standard library. Keep the repository's JVP_layer_check.py
and JVP_layer_twists.py beside this file. All Laurent powers are in t.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import chain, combinations, combinations_with_replacement, product
from math import comb, factorial

from JVP_layer_check import (bracket_states, check, edges, face_count,
                             jones, signed_edges)
from JVP_layer_twists import denominator, direct, numerator, times, transfer


def jet(poly, order, sign=1):
    """Coefficient of h**order in poly(sign*exp(h)), sign in {+1,-1}."""
    return F(sum(a * k**order * (sign if k % 2 else 1)
                 for k, a in poly.items()), factorial(order))


def jets(poly, stop=4):
    return tuple(jet(poly, k) for k in range(stop+1))


def odd_formulas(p):
    w = sum(p)
    a = sum(t*t-1 for t in p)
    b = sum(t*(t*t-1) for t in p)
    f2 = F(3*(a-w*w+1), 8)
    f3 = w*f2+F(w*(w*w-1)-b, 8)
    return f2, f3


def check_odd():
    count = 0
    for r in range(1, 12, 2):
        word = tuple(range(r))*2
        for p in combinations_with_replacement(range(-11, 12, 2), r):
            if sum(map(abs, p)) > 11:
                continue
            poly = direct(word, (0,)*r, tuple((a-1)//2 for a in p))
            f2, f3 = odd_formulas(p)
            check(jets(poly, 3) == (1, 0, f2, f3), "odd jets", p)
            check((poly == {0: 1}) == (f2 == f3 == 0), "odd test", p)
            if r == 3:
                check(jet(poly, 0, -1) == -sum(u*v for u,v in combinations(p, 2)),
                      "three-box determinant", p)
            count += 1
    tight = ((5, 5, -1, -1, -1), (3, 3, 3, -1, -1, -1, -1))
    for p in tight:
        poly = direct(tuple(range(len(p)))*2, (0,)*len(p),
                      tuple((a-1)//2 for a in p))
        check(jets(poly, 3) == (1, 0, 0, (sum(p)**2-1)//4), "tight", p)
    numerical = 0
    for r in range(3, 10, 2):
        for p in combinations_with_replacement(range(-9, 10, 2), r):
            f2, f3 = odd_formulas(p)
            if not f2 and f3:
                w = sum(p)
                check((1 if w > 0 else -1)*f3 >= F(w*w-1, 4) > 0,
                      "odd inequality", p)
                numerical += 1
    print(f"Odd parts: {count} direct brackets, both equality examples,"
          f" {numerical} additional arithmetic bound checks.")


def check_writhe_controls():
    p = transfer((0, 1, 2)*2, (0, 0, 0))
    den = denominator(3)
    for j in range(2, 102):
        size = (2*j+1, 2*j*j+1, 2*j-1)
        d, e = (2*j+1, 2*j*j-1, 1-2*j), (1, 2*j*j+1, -1)
        check(sum(d) == sum(e) == 2*j*j+1, "writhe equality", j)
        for z in (d, e):
            check(all(abs(v) <= a and (v-a)%2 == 0 for v,a in zip(z,size)),
                  "realizable signs", j, z)
            num = numerator(p, tuple((v-1)//2 for v in z))
            # The denominator (t^2-1)^3 starts with 8 h^3 at both signs.
            check(jet(num, 3, -1) == 8, "determinant", j, z)
            check(jets(num, 5) == jets(den, 5), "through quadratic", j, z)
            check((num == den) == (z == e), "full Jones test", j, z)
            expected = 3*j*j*(j*j-1) if z == d else 0
            check(jet(num, 6)-jet(den, 6) == 8*expected, "cubic", j, z)
    print("Same-shadow controls: 100 matched pairs of three-box examples.")


def binary_rank(rows):
    basis = {}
    for x in rows:
        while x:
            high = x.bit_length()-1
            if high not in basis:
                basis[high] = x
                break
            x ^= basis[high]
    return len(basis)


def check_tree():
    """Every labelled tree through six vertices via its Pruefer sequence."""
    count = 0
    for n in range(2, 7):
        for seq in product(range(n), repeat=n-2):
            remaining = set(range(n))
            graph = [[] for _ in remaining]
            for index in range(n-1):
                if index < n-2:
                    a, b = min(remaining-set(seq[index:])), seq[index]
                else:
                    a, b = sorted(remaining)
                graph[a].append((b, index))
                graph[b].append((a, index))
                remaining.remove(a)

            def walk(v, parent, code):
                root_path[v] = code
                for w, i in graph[v]:
                    if w != parent:
                        walk(w, v, code | (1 << i))
            root_path = [0]*n
            walk(0, -1, 0)
            paths = [a ^ b for a,b in combinations(root_path, 2)]
            outer = [sum(mask << (n*i) for i in range(n-1) if mask >> i & 1)
                     for mask in paths]
            check(binary_rank(outer) == n*(n-1)//2, "tree paths", n, seq)
            count += 1
    print(f"Path outer products have full binary rank on {count} labelled trees.")


def paired(word):
    """First pass in forward order, second pass in reverse order."""
    result, seen = [], set()
    for i in word:
        a = 2*i
        result.extend((a+1, a) if i in seen else (a, a+1))
        seen.add(i)
    return tuple(result)


def block(word, m):
    r = len(word)//2
    adj = dict(zip(edges(r), signed_edges(word, [1]*r)))
    check(all(not v or i < m <= j for (i,j),v in adj.items()), "colors", word)
    return [[adj[i,j] for j in range(m,r)] for i in range(m)]


def rank_sum(B, z):
    """Full rank expression times (1+t)^(2*min(number of rows,columns))."""
    m, n = len(B), len(B[0])
    q = min(m, n)
    out = Counter()
    for sel in product((0, 1), repeat=m+n):
        rows = [sum((bit & use) << j for j,(bit,use)
                    in enumerate(zip(row,sel[m:])))
                for row,inc in zip(B,sel) if inc]
        d = binary_rank(rows)
        a = {i+d: comb(2*(q-d),i) for i in range(2*(q-d)+1)}
        for v, use in zip(z, sel):
            if use and v == 0:
                a = {}
                break
            a = times(a, {0: 1, v: -1} if use else {v: 1})
        out.update(a)
    return {i:v for i,v in out.items() if v}


def cycle(r):
    return tuple(chain.from_iterable((i, r+(i-1)%r, r+i, i) for i in range(r)))


def check_coefficients(B, z, poly):
    m = len(B)
    x, y = z[:m], z[m:]
    d = [sum(u*a for u,a in zip(x,col)) for col in zip(*B)]
    a = [sum(v*a for v,a in zip(y,row)) for row in B]
    f2 = -F(3, 4)*sum(q*v for q,v in zip(d,y))
    f3 = -F(3, 8)*(sum(u*b*b for u,b in zip(x,a))
                   + sum(q*q*v for q,v in zip(d,y)))
    check(jets(poly, 3) == (1,0,f2,f3), "matched low jets", B, z)
    totals = {q:sum(v for q1,v in zip(d,y) if q == q1) for q in set(d)}
    ordered = any(all((q-threshold)*v >= 0 for q,v in totals.items())
                  for threshold in totals)
    if min(x) <= 0 or not ordered or f2 or f3:
        return
    check(not any(totals.values()) and not any(a), "zero sums", B, z)
    squares = 0
    for i,k in edges(m):
        w = sum(b*c*v for b,c,v in zip(B[i],B[k],y))
        squares += x[i]*x[k]*w*w
    check(jet(poly,4) == F(9,16)*squares, "matched quartic", B,z)
    check((squares == 0) == (poly == {0:1}), "matched unit", B,z)


def check_irregular():
    word = cycle(4)
    B = block(word,4)
    x, y = (2,2,4,2), (2,-2,2,-2)
    subsets, rotation, signs = [], [], []
    for i,v in enumerate(x+y):
        subsets.append(tuple(range(len(signs),len(signs)+abs(v))))
        signs.extend([1 if v>0 else -1]*abs(v))
        rotation.extend(([1,-1] if i<4 else [-1,1])*(abs(v)//2))
    shadow, seen = [], set()
    for i in word:
        shadow.extend(subsets[i][::-1] if i in seen else subsets[i])
        seen.add(i)
    check(face_count(shadow, rotation) == 20, "irregular sphere")
    poly = jones(bracket_states(shadow), signs)
    check_coefficients(B, x+y, poly)
    check(jets(poly) == (1,0,0,0,54), "irregular quartic")
    den = {k:comb(8,k) for k in range(9)}
    check(times(poly,den) == rank_sum(B,x+y), "irregular rank sum")
    print("Unequal weighted degrees: 20 faces, 262144 states, quartic 54.")


def check_matched():
    count = 0
    for m, word in [(1, (0,1,0,1)), (2, (1,3,0,3,2,0,1,2)),
                    (2, (0,1,2,3,1,0,3,2)), (3, cycle(3)), (4, cycle(4))]:
        B = block(word,m)
        shadow = paired(word)
        r = len(word)//2
        expected = len(shadow)//2+2
        # Endpoint order relative to the base point can reverse a box.
        rotations = product((1, -1), repeat=r)
        witness = next((tuple(chain.from_iterable((s,-s) for s in rot))
                        for rot in rotations if face_count(
                            shadow,tuple(chain.from_iterable((s,-s) for s in rot)))
                        == expected), None)
        check(witness is not None, "no spherical rotation", word)
        states = tuple(bracket_states(shadow))
        check(len(states) == 2**(2*r), "state count", word)
        q = min(m, r-m)
        den = {k:comb(2*q,k) for k in range(2*q+1)}
        if m == 4:
            print("Sixteen-crossing sphere:", expected, "faces, rotation", witness)
            choices = [(2,)*m+(2, -2, 2, -2), (2,)*m+(0,)*m]
        elif m == 3:
            choices = list(product((2, -2), repeat=r))
        else:
            choices = list(product((2, 0, -2), repeat=r))
        for z in choices:
            signs = tuple(chain.from_iterable(
                (1, -1) if v == 0 else (v//2,)*2 for v in z))
            poly = jones(states, signs)
            check_coefficients(B,z,poly)
            check(times(poly, den) == rank_sum(B, z), "rank expression", word, z)
            if m == 4:
                check(jets(poly) == (1,0,0,0,36 if z[-1] else 0), "quartic", z)
                check((poly == {0:1}) == (z[-1] == 0), "control", z)
            count += 1
    print(f"Matched diagrams: {count} full rank-sum versus bracket checks.")
    print("All 65536 states checked for the example and its same-writhe control.")


if __name__ == "__main__":
    check_odd()
    check_writhe_controls()
    check_tree()
    check_matched()
    check_irregular()
