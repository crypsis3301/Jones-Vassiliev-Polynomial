#!/usr/bin/env python3
"""Integer certificates for a strict advantage over 1/5 for n >= 72.

Run with Python 3.10+. No third-party packages or repository imports.
Finite differences of degree <= 144 polynomials certify all sizes.
"""
from collections import Counter
from itertools import combinations
from math import comb


def check(test, *details):
    if not test:
        raise AssertionError(details)


def det(m):
    if not m:
        return 1
    return sum((-1)**i*x*det([r[:i]+r[i+1:] for r in m[1:]])
               for i,x in enumerate(m[0]))


POWERS = (0, 1, 10, 13, 24)
DEGREE = 3*sum(POWERS)


def distributions():
    """For l triple unknots, counts by weight w and residue j."""
    q = Counter({(0,0): 1})
    for i in range(max(POWERS)+1):
        if i in POWERS:
            check(sum(q.values()) == 8**i)
            yield q
        nxt = Counter()
        for (w,u),c in q.items():
            for a,b,d in ((0,0,0),(0,0,1),(0,1,0),(0,1,1),
                          (1,0,0),(1,0,1),(1,1,0),(1,1,1)):
                nxt[w+a+b+d,(u+2*(a!=b==d))%5] += c
        q = nxt


def falling(x):
    v = [1]
    for j in range(3*max(POWERS)):
        v.append(v[-1]*(x-j))
    return v


def cofactors(h, e, tables):
    """Delete one row from a 5 by 4 centered histogram matrix."""
    n = 2*h+e
    a, b, den = falling(h), falling(h+e), falling(n)
    rows = []
    for l,table in zip(POWERS,tables,strict=True):
        d = 3*l
        hist = [0]*5
        for (w,j),m in table.items():
            hist[j] += m*a[w]*b[d-w]
        check(sum(hist)==den[d] and den[d]>0)
        rows.append([5*x-den[d] for x in hist[1:]])
    return [(-1)**(i+1)*det(rows[:i]+rows[i+1:]) for i in range(5)]


def certificate():
    tables = list(distributions())
    total = 0
    for e,h0 in ((1,36),(2,35)):
        data = [cofactors(h,e,tables) for h in range(h0,h0+DEGREE+2)]
        check(min(data[0])>0)
        for degree in range(DEGREE+1):
            check(min(data[0])>=0, "negative forward difference", e, degree)
            total += len(data[0])
            data = [[b-a for a,b in zip(x,y,strict=True)]
                    for x,y in zip(data,data[1:])]
        check(data==[[0]*5], "degree check")
        print(f"All five cofactor polynomials positive for n=2h+{e}, h>={h0}.")
    print(f"Checked {total} Newton coefficients and vanishing differences "
          f"of order {DEGREE+1}.")


def tail_checks():
    for b,expected in [(8,960),(9,28000),(14,6845731200),(11,4630500)]:
        k = (b-1)//2
        rows = [[0]*5 for _ in range(4)]
        for mask in combinations(range(b),k):
            a,c,d,e,f,g = (int(i in mask) for i in range(6))
            vals = [3*(a-c)*(d-e), 3*(a-c)*(1-d-e-f+g),
                    2*(a!=c==d), 2*((a!=c==d)+(e!=f==g))]
            for r,v in enumerate(vals):
                rows[r][v%5] += 1
        N = comb(b,k)
        determinant = det([row[1:] for row in rows])
        check(determinant==expected and N%5!=0)
        check(all(sum(row)==N for row in rows))
        print(f"Tail b={b}, weight {k}, count {N}, determinant {determinant}.")


if __name__ == "__main__":
    certificate()
    tail_checks()
