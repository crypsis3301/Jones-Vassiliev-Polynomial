#!/usr/bin/env python3
"""Exact checks for central propagation through odd twist boxes.

Python 3.10+, standard library. Keep JVP_layer_check.py beside this script.
Polynomials are sparse integer Laurent polynomials in t. Direct smoothed
circle counts and the tensor product of the two-channel interpolation
matrices are compared as polynomials, including negative twist exponents.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import comb
from fractions import Fraction as F
from JVP_layer_check import bracket_states, jones, quadratic, signed_edges, edges, check, dot


def add(*terms):
    ans = Counter()
    for x in terms:
        ans.update(x)
    return {d: a for d, a in ans.items() if a}


def shift(poly, n, scale=1):
    return {d+n: a*scale for d, a in poly.items()}


def denominator(r):
    return {2*i: (-1)**(r-i)*comb(r, i) for i in range(r+1)}


def times(P, Q):
    return add(*(shift(P, d, a) for d, a in Q.items()))


@lru_cache(maxsize=48)
def states(word):
    return tuple(bracket_states(word))


def direct(word, b, x):
    """Odd powers 2*x_i+1 replace visits by two runs on each box."""
    labels = []
    signs = []
    for j in x:
        w = 2*j+1
        labels.append(tuple(range(len(signs), len(signs)+abs(w))))
        signs.extend([1 if w > 0 else -1]*abs(w))
    path, seen = [], set()
    for i in word:
        path.extend(labels[i] if i not in seen or b[i] else labels[i][::-1])
        seen.add(i)
    return jones(states(tuple(path)), signs)


def transfer(word, b):
    """Reconstruct the cleared numerator vector from the untwisted cube."""
    r = len(b)
    P = {x: direct(word, b, x) for x in product((0, -1), repeat=r)}
    for i in range(r):
        R = {}
        for x in P:
            if x[i] != 0:
                continue
            neg = x[:i]+(-1,)+x[i+1:]
            U, V = P[x], shift(P[neg], b[i]+2)
            R[x[:i]+(b[i],)+x[i+1:]] = add(V, shift(U, 0, -1))
            R[x[:i]+(b[i]+2,)+x[i+1:]] = add(shift(U, 2), shift(V, 0, -1))
        P = R
    check(all(-3*r <= 2*d <= 9*r for p in P.values() for d in p), "span")
    return P


def numerator(P, x):
    return add(*(shift(p, dot(a, x)) for a, p in P.items()))


def hessian(word, b):
    H = [[int(i == j)*b[i] for j in range(len(b))] for i in range(len(b))]
    for (i,j), v in zip(edges(len(b)), signed_edges(word, (1,)*len(b))):
        H[i][j] = H[j][i] = v
    return H


def check_transfer():
    pairs = tests = derivatives = 0
    for word in [(0,0), (0,1,1,0), (0,1,2)*2, (0,1,2,3,1,0,3,2)]:
        r = len(word)//2
        for b in product((0,1), repeat=r):
            P, H = transfer(word, b), hessian(word, b)
            pairs += 1
            for x in product((-2,-1,0,1), repeat=r):
                if sum(abs(2*j+1) for j in x) > 8:
                    continue
                check(numerator(P, x) == times(denominator(r), direct(word,b,x)),
                      "full Jones", word,b,x)
                tests += 1
            def f(x):
                return quadratic(direct(word, b, x))
            z = (0,)*r
            for i in range(r):
                for j in range(i, r):
                    p = tuple(-int(k == i) for k in range(r))
                    q = tuple(-int(k == j) for k in range(r))
                    v = tuple(a+c for a,c in zip(p,q))
                    check(f(v)-f(p)-f(q)+f(z) == -3*H[i][j], "Hessian", word,b,i,j)
                    derivatives += 1
    print(f"Twist interpolation: {pairs} templates, {tests} full Jones polynomial "
          f"comparisons, {derivatives} Hessian entries.")


def collision_rows(b, x):
    slopes = [(0,)*len(b)] + list(product(*[(i,i+2) for i in b]))
    for a,c in combinations(slopes, 2):
        row = tuple(v-w for v,w in zip(a,c))
        if any(row) and abs(dot(row,x)) <= 6*len(b):
            yield row


def check_flats():
    b = (1,)*3
    P = transfer((0,1,2)*2,b)
    N = 101
    x = (N,-N-1,0)
    rows = list(collision_rows(b,x))
    check(all(row[0]==row[1] for row in rows), "direction")
    check(any(row[0]*other[2]!=row[2]*other[0] for row in rows for other in rows),
          "two independent relations")
    for t in range(-250,251):
        check(numerator(P,(N+t,-N-1-t,0)) == denominator(3), "propagation",t)
    # Compare the full numerator on collision-free parameters.
    count = 0
    for b in product((0,1),repeat=3):
        P = transfer((0,1,2)*2,b)
        for x in product(*[(s,-s) for s in (41,251,1601)]):
            check(not list(collision_rows(b,x)), "unexpected collision",b,x)
            check(numerator(P,x)!=denominator(3), "unexpected unit",b,x)
            count += 1
    print(f"Propagation: 501 points on a unit line, {count} collision-free nonunits.")


def central_obstruction(word, b, x):
    """Return (dimension of R_x, a witness pair v,w) or (dimension,None).

    A witness in W_x with v^t H w != 0 certifies V != 1. A None result is
    inconclusive. The input must be a classical template and its parameters.
    Enumerating the slope differences can be exponential in len(b).
    """
    r = len(b)
    check(len(x)==r and len(word)==2*r and all(y in (0,1) for y in b), "template")
    H, pivots = hessian(word, b), {}
    for d in collision_rows(b,x):
        a = list(map(F, d))
        for i in sorted(pivots):
            a = [u-a[i]*v for u,v in zip(a,pivots[i])]
        i = next((j for j,y in enumerate(a) if y), None)
        if i is not None:
            pivots[i] = [y/a[i] for y in a]
            if len(pivots)==r:
                return r,None
    null = []
    for j in range(r):
        if j in pivots:
            continue
        v = [F(i==j) for i in range(r)]
        for i in sorted(pivots,reverse=True):
            v[i] = -dot(v,pivots[i])
        check(all(dot(v,row)==0 for row in pivots.values()), "kernel")
        null.append(v)
    for v in null:
        for w in null:
            if dot(v,[dot(row,w) for row in H]):
                return len(pivots), (v,w)
    return len(pivots), None


def check_collision():
    word, b = (0,1,2)*2, (0,0,0)
    P = transfer(word,b)
    for j in range(10,110):
        x = (j,j*j-1,-j)
        p,q,s = (2*m+1 for m in x)
        check(p*q+p*s+q*s == -1, "arithmetic",j)
        rank, pair = central_obstruction(word,b,x)
        check(rank==1 and pair is not None, "obstruction",j)
        Q = numerator(P,x)
        check(Q != denominator(3), "full polynomial",j)
        # Q=(t^2-1)^3 V. Check the leading term at -1 and the first
        # nonconstant quadratic jet at +1 by exact signed binomial sums.
        def binomial(d,r):
            a=1
            for t in range(r):
                a=a*(d-t)//(t+1)
            return a
        def jet(poly, t, r):
            return sum(c*binomial(d,r)*(-1 if t==-1 and (d-r)%2 else 1)
                       for d,c in poly.items())
        check(abs(jet(Q,-1,3))==8, "determinant",j)
        check(all(jet(Q,1,k)==jet(denominator(3),1,k) for k in range(6)),
              "zero quadratic",j)
    check(central_obstruction(word,(1,1,1),(101,-102,0))==(2,None), "unit line")
    print("100 central exclusions with one relation, determinant one and zero quadratic.")


def check_det():
    count = 0
    for n in range(2,10):
        for a in range(1,n+1):
            d = n-a
            A, B = tuple(range(a)), tuple(range(a,n))
            for clique in (False,True):
                if not d and (not clique or a%2==0):
                    continue
                if d and (a%2 or d%2!=int(clique)):
                    continue
                word = A+B+(A if clique else A[::-1])+B[::-1]
                sp = states(word)
                for signs in product((-1,1), repeat=n):
                    X,Y=sum(signs[:a]),sum(signs[a:])
                    expected = abs(X if not d else 1+(1 if clique else -1)*X*Y)
                    value = abs(sum(c*(-1 if i%2 else 1) for i,c in jones(sp,signs).items()))
                    check(expected == value, "determinant",a,d,clique,signs,value)
                    if value == 1:
                        check(jones(sp,signs) == {0:1}, "unit",a,d,clique,signs)
                    count += 1
    print(f"Low-inertia shadows: {count} signed determinant and unit checks.")


if __name__ == "__main__":
    check_transfer()
    check_flats()
    check_det()
    check_collision()
