#!/usr/bin/env python3
"""Exact checks on the four-strand braid words in the Jones-jet construction.

Run with Python 3.10 or later. Standard library only. Words are multiplied
in the displayed order. Laurent polynomials are dictionaries {power: value}
in x with t=x^2. The zero polynomial is the empty dictionary.
"""
from fractions import Fraction as Q


def check(condition, *data):
    if not condition:
        raise AssertionError(data)


def inverse(word):
    return tuple(-a for a in reversed(word))


def commutator(a, b):
    return a+b+inverse(a)+inverse(b)


def conjugate(p, a):
    return p+a+inverse(p)


def tower(M, depth):
    X = (1,)*(2*M)
    Y = (2, 3)*(6*M)
    W = commutator(X, Y)
    yield W
    for _ in range(depth):
        W = commutator(W, conjugate(X, W))
        yield W


def add(p, q, shift=0, scale=1):
    out = p.copy()
    for e, c in q.items():
        power = e + shift
        val = out.get(power, 0) + scale*c
        if val:
            out[power] = val
        else:
            out.pop(power, None)
    return out


def times(p, q):
    out = {}
    for e, c in q.items():
        out = add(out, p, e, c)
    return out


def identity(d):
    return [[{0: 1} if i == j else {} for j in range(d)] for i in range(d)]


def braid(word, d):
    """Multiply on the left from the last letter back to the first.

    G_i modifies only row i. Its inverse replaces x by x^(-1).
    In the two-dimensional sector the third generator is the first.
    """
    check(d in (2, 3))
    mat = identity(d)
    for letter in reversed(word):
        check(1 <= abs(letter) <= 3)
        i = (abs(letter)-1) % d
        s = 1 if letter > 0 else -1
        row = []
        for j in range(d):
            p = {e+2*s: -c for e,c in mat[i][j].items()}
            if i:
                p = add(p, mat[i-1][j], s)
            if i+1 < d:
                p = add(p, mat[i+1][j], s)
            row.append(p)
        mat[i] = row
    return mat


def trace(A):
    p = {}
    for i, row in enumerate(A):
        p = add(p, row[i])
    return p


def minus_identity(A):
    return [[add(p, {0: -1}) if i == j else p for j,p in enumerate(row)]
            for i,row in enumerate(A)]


def divide_binomial(p, d):
    """Exact division by x^d - 1 after shifting the first power to zero."""
    if not p:
        return {}
    low = min(p)
    work = p.copy()
    quotient = {}
    for j in range(max(p), low+d-1, -1):
        a = work.pop(j, 0)
        if a:
            quotient[j-d] = a
            work[j-d] = work.get(j-d, 0) + a
    check(not any(work.values()), "binomial remainder", d, low)
    return quotient


def eval2(A):
    return [[sum((Q(c)*(Q(2)**e) for e,c in p.items()), Q(0))
             for p in row] for row in A]


def act(A, v):
    return tuple(sum(a*b for a,b in zip(row,v,strict=True)) for row in A)


def scaled(c, v):
    return tuple(c*w for w in v)


def det(mat):
    """Exact rational row reduction with row pivoting."""
    rows = [list(map(Q, row)) for row in mat]
    n = len(rows)
    check(all(len(row)==n for row in rows))
    result = Q(1)
    for i in range(n):
        j = next((h for h in range(i,n) if rows[h][i]), None)
        if j is None:
            return Q(0)
        if i != j:
            rows[i],rows[j] = rows[j],rows[i]
            result = -result
        result *= rows[i][i]
        for h in range(i+1,n):
            ratio = rows[h][i]/rows[i][i]
            rows[h] = [a-ratio*b for a,b in zip(rows[h],rows[i],strict=True)]
    return result


DELTA = (1, 2, 3)
P = ((), (1,), (2,), (3,), (1,1), (1,2), (1,3), (2,1), (3,3))


def check_generators():
    for d in (2,3):
        for i in (1,2,3):
            for s in (1,-1):
                check(braid((s*i,-s*i),d)==identity(d), "inverse")
        for i in (1,2):
            check(braid((i,i+1,i),d)==braid((i+1,i,i+1),d), "R3")
        check(braid((1,3),d)==braid((3,1),d), "commutation")
    H = eval2(braid((2,3)*3,3))
    G = eval2(braid((1,),3))
    check(H == [[1,0,0],[-30,64,0],[-12,0,64]], "H")
    v = (1,0,0)
    u = (21,10,4)
    check(act(H,u)==u and act(G,v)==scaled(-4,v))
    for A,a,lam in ((H,21,64), (G,17,1)):
        w = tuple(ui-a*vi for ui,vi in zip(u,v,strict=True))
        check(act(A,w)==scaled(lam,w), "eigenline", a)
    print("TL relations in both sectors and the four x=2 eigenline tests passed.")


def check_closures():
    loop = {-1:-1, 1:-1}
    loop2 = times(loop,loop)
    q2 = add(loop2,{0:-1})
    q4 = add(add(times(loop2,loop2),loop2,scale=-3),{0:1})
    mats = []
    for p in P:
        word = conjugate(p,DELTA)
        t2 = trace(braid(word,2))
        A = braid(word,3)
        t3 = trace(A)
        check(t2 == {} and t3 == {2:-1}, "sector traces")
        # V = (-x)^w (Q4 + Q2 tr_3 + tr_2)/loop, w=3 here.
        numerator = add(add(q4,times(q2,t3)),t2)
        check(times({3:-1},numerator)==loop, "closure is not a unit",p)
        mats.append(eval2(A))
    flat = [list(v for row in A for v in row) for A in mats]
    value = det(flat)
    check(value == -8489664000, "flattened row-major determinant", value)
    print("All nine conjugate closures have Laurent V=1. Probe determinant:",value)
    return mats


def check_tower(mats, M, L, depth):
    for j,W in enumerate(tower(M,depth)):
        small = minus_identity(braid(W,2))
        check(not any(p for row in small for p in row), "2D sector",M,j)
        defect = minus_identity(braid(W,3))
        for row in defect:
            for p in row:
                quotient = p
                for _ in range(1 << j):
                    quotient = divide_binomial(quotient, 2*L)
        # Scale all entries of the evaluation by one positive power of 2.
        # This avoids large denominators while preserving nonzero traces.
        shift = max([0]+[-min(p) for row in defect for p in row if p])
        A = [[sum(c << (e+shift) for e,c in p.items()) for p in row]
             for row in defect]
        traces = [sum(A[i][k]*B[k][i] for i in range(3) for k in range(3))
                  for B in mats]
        nonzero = [p for p,v in zip(P,traces,strict=True) if v]
        check(nonzero,"all trace probes vanished",M,L,j)
        print(f"M={M} L={L} j={j}: {len(W)} letters, 2D identity, "
              f"3D defect divisible by (x^{2*L}-1)^{1<<j}, "
              f"{len(nonzero)}/9 nonzero traces at x=2, first p={nonzero[0]}.")


if __name__ == "__main__":
    check_generators()
    probes = check_closures()
    for m in (2,6):
        check_tower(probes,m,m,2)
