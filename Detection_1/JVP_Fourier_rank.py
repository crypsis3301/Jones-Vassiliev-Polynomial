#!/usr/bin/env python3
"""Exact original-layer histograms and a linear Fourier witness.

Run python3 JVP_Fourier_rank.py in Detection_1/ for the checks.
Use python3 JVP_Fourier_rank.py input.json for your own data, e.g.
{"Q":[[1,1,1,1,1],[1,1,1,1,1],[1,1,1,1,1],[1,1,1,1,1],[1,1,1,1,1]],
 "t":1, "center":0}
Q is the symmetric signed interlacement matrix (or a difference), with
any chosen diagonal, modulo 5. 'center' is the difference of the two
unswitched quadratic coefficients, default zero. Rank is for the supplied
completion, not minimized. The solver returns the exact phase histogram
and one w certifying |E omega^(t P - w.x)| >= 5^(-rank(Q)/2).
This is a linear witness. Section 4 uses it to prove existence of an
unknot comparison when P is a single profile. The program neither tests
diagram realizability nor searches for that unknot. Complexity is
exponential in rank. Python 3.10+, uses two files in this directory.
"""
from collections import Counter
from itertools import combinations, product
from math import comb
import json
from random import Random
import sys
from JVP_layer_check import check, dot, rank_mod5
from JVP_Fourier_lift import ONE, ZERO, add, mul, scale, w


def pivot_columns(rows):
    a = [[v % 5 for v in row] for row in rows]
    r = 0
    for j in range(len(a[0])):
        i = next((i for i in range(r, len(a)) if a[i][j]), None)
        if i is None:
            continue
        a[i], a[r] = a[r], a[i]
        d = pow(a[r][j], -1, 5)
        a[r] = [b*d % 5 for b in a[r]]
        for i, row in enumerate(a):
            if i != r and row[j]:
                a[i] = [(b-row[j]*v) % 5 for b,v in zip(row,a[r])]
        yield j
        r += 1


def factor(Q):
    """Q=L^T H L. Basis columns of Q represent a basis modulo its radical."""
    n = len(Q)
    check(n > 0 and all(len(row)==n for row in Q))
    check(all((Q[i][j]-Q[j][i])%5==0 for i,j in combinations(range(n),2)))
    P = list(pivot_columns(Q))
    r = len(P)
    L = [Q[i] for i in P]
    A = [[Q[i][j] % 5 for j in P]+[int(i==j) for j in P] for i in P]
    for j in range(r):
        k = next(i for i in range(j,r) if A[i][j])
        A[j],A[k] = A[k],A[j]
        d = pow(A[j][j], -1,5)
        A[j] = [d*v%5 for v in A[j]]
        for i in range(r):
            if i != j:
                A[i] = [(a-A[i][j]*b)%5 for a,b in zip(A[i], A[j])]
    return L,[row[r:] for row in A]


def quad(Q, x):
    return dot(x, [dot(row,x) for row in Q]) % 5


def counts(cols, k):
    """Count points by number of minus spins and projected residue Lx."""
    dp = [Counter() for _ in range(k+1)]
    dp[0][(0,)*len(cols[0])] = 1
    n = len(cols)
    for i, col in enumerate(cols):
        out = [Counter() for _ in range(k+1)]
        for j in range(max(0,k-(n-i)),min(k,i)+1):
            for y, multiplicity in dp[j].items():
                if k-j <= n-i-1:
                    out[j][tuple((a+b)%5 for a,b in zip(y,col))] += multiplicity
                if j<k:
                    out[j+1][tuple((a-b)%5 for a,b in zip(y,col))] += multiplicity
        dp = out
    return dp[k]


def transform(data, r):
    """Unnormalized Fourier transform in Z[omega], one coordinate at a time."""
    for i in range(r):
        out = {}
        for y, val in data.items():
            for a in range(5):
                j = y[:i] + (a,) + y[i+1:]
                out[j] = add(out.get(j,ZERO), mul(w(-a*y[i]),val))
        data = out
    return data


def squared(z):
    return mul(z,add(*(scale(v,w(-i)) for i,v in enumerate(z))))


def nonnegative(z):
    """Exact sign for a real element of Z[omega], via 2 z = a + b sqrt(5)."""
    check(z[1]==0 and z[2]==z[3])
    a,b = 2*z[0]-z[2],-z[2]
    if b==0:
        return a>=0
    if b>0:
        return a>=0 or a*a<=5*b*b
    return a>=0 and a*a>=5*b*b


def solve(Q, t=1, center=0):
    check(t%5 != 0)
    L,H = factor(Q)
    n,r = len(Q), len(L)
    k = (n-1)//2
    N = comb(n,k)
    cols = [tuple(row[i]%5 for row in L) for i in range(n)]
    law = counts(cols,k)
    check(sum(law.values())==N)
    central = quad(Q,[1]*n)
    def residue(y):
        return (t*(center + 3*pow(8,-1,5)*(central-quad(H,y))))%5
    hist = [0]*5
    for y,num in law.items():
        hist[residue(y)] += num
    data = {y:scale(num,w(residue(y))) for y,num in law.items()}
    spec = transform(data,r)
    # Inversion paired with the quadratic phase. The Gauss coefficients
    # have modulus 5^(-r/2), so the requested witness must exist.
    for a,v in spec.items():
        if nonnegative(add(scale(5**r,squared(v)),scale(-N*N,ONE))):
            field = [dot(a,col)%5 for col in cols]
            return dict(rank=r, size=N, histogram=hist, field=field,
                        witness_numerator=v)
    raise AssertionError("missing Fourier witness")


def brute(Q, t, center, result):
    n = len(Q)
    s = ZERO
    h = [0]*5
    for mask in combinations(range(n), (n-1)//2):
        x = [1-2*(j in mask) for j in range(n)]
        # Independent cut formula. In F5, 3/2 equals 4.
        u = (t*(center+4*sum(Q[i][j] for i in mask for j in range(n)
                             if j not in mask)))%5
        h[u] += 1
        s = add(s,w(u-dot(x,result["field"])))
    check(h==result["histogram"] and s==result["witness_numerator"])


def tests():
    rng = Random(1025)
    total = 0
    for r in range(5):
        for n in range(5,11):
            cols = [tuple(rng.randrange(5) for _ in range(r)) for _ in range(n)]
            Q = [[dot(a,b)%5 for a in cols] for b in cols]
            for t in range(1,5):
                center = rng.randrange(5)
                sol = solve(Q,t,center)
                check(sol["rank"]==rank_mod5(Q))
                brute(Q,t,center,sol)
                total += 1
    print(total,"exact compressed histograms and linear witnesses vs direct masks.")
    for r in range(5):
        for t in range(1,5):
            # Diagonal forms with all entries nonzero
            f = {y:w(t*sum((1+i%4)*b*b for i,b in enumerate(y)))
                 for y in product(range(5),repeat=r)}
            check(all(squared(z)==scale(5**r,ONE) for z in transform(f,r).values()))
    print("All Gauss coefficients through dimension four have the stated modulus.")
    # Section 8. This fixed-pair example uses a rank-four difference.
    from JVP_Fourier_lift import rank_four_hist
    for m in (2,4,8,16):
        B = [[0,2,0,0],[2,0,0,0],[0,0,0,-2],[0,0,-2,0]]
        Q = [[B[i//m][j//m] for j in range(4*m)] for i in range(4*m)]
        sol = solve(Q)
        h = rank_four_hist(m)
        check(sol['rank']==4)
        check(sol['histogram']==[h[i] for i in range(5)],sol['histogram'],h)
        print(f"n={4*m}: rank-four histogram verified on {sol['size']} masks.")


if __name__=="__main__":
    if len(sys.argv)==1:
        tests()
    elif len(sys.argv)==2:
        with open(sys.argv[1],encoding="utf-8") as f:
            print(json.dumps(solve(**json.load(f)),indent=2))
    else:
        raise SystemExit(__doc__)

