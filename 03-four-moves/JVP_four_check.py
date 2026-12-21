#!/usr/bin/env python3
"""Exact finite checks for Integral Jones jets in every 4-move class of knots.

Run python3 JVP_four_check.py with Python 3.9+ and no external packages.
The first Jones calculation uses the planar matching basis of Temperley-Lieb.
A separate calculation uses explicit reduced Burau generator matrices.
The argument for all orders is in the note and uses no finite extrapolation.
"""
from fractions import Fraction
from math import comb

ORDER = 17
ONE = (1,) + (0,) * ORDER
ZERO = (0,) * (ORDER + 1)


def inverse(word):
    return [-x for x in reversed(word)]


def comm(x, y):
    return x + y + inverse(x) + inverse(y)


def add(dst, src, shift=0, scale=1):
    for i, x in src.items():
        j = i + shift
        dst[j] = dst.get(j, 0) + scale*x
        if not dst[j]:
            del dst[j]


def times_delta(dst,src,shift):
    add(dst,src,shift-1,-1)
    add(dst,src,shift+1,-1)


def tl_jones(w, n=3):
    """Independent all-state bracket compressed into planar matchings.
    Top indices 0..n-1, bottom n..2n-1, both ordered left-to-right.
    """
    start = tuple(range(n,2*n))+tuple(range(n))
    terms = {start:{0:1}}
    wr = 0
    for s in w:
        sign = 1 if s>0 else -1
        wr += sign
        i = n+abs(s)-1
        j = i+1
        nxt = {}
        for state,poly in terms.items():
            add(nxt.setdefault(state,{}),poly)
            u,v = state[i],state[j]
            if u==j:
                times_delta(nxt[state],poly,sign)
            else:
                z = list(state)
                z[u],z[v],z[i],z[j] = v,u,j,i
                add(nxt.setdefault(tuple(z),{}),poly,sign)
        terms = {s:p for s,p in nxt.items() if p}
    ans = {}
    for state,poly in terms.items():
        todo = set(range(2*n))
        circles = 0
        while todo:
            circles += 1
            j = next(iter(todo))
            while j in todo:
                todo.remove(j)
                todo.remove(state[j])
                j = start[state[j]]
        for _ in range(circles-1):
            dest = {}
            times_delta(dest,poly,0)
            poly = dest
        add(ans,poly,wr,-1 if wr%2 else 1)
    assert all(k%2==0 for k in ans)
    return {k//2:v for k,v in ans.items()}


def binomial(k, j):
    if k < 0:
        return (-1)**j * comb(j-k-1, j)
    return comb(k, j)


def tpower(k):
    return tuple(binomial(k, j) for j in range(ORDER+1))


def plus(x, y):
    return tuple(a+b for a,b in zip(x,y))


def minus(x, y):
    return tuple(a-b for a,b in zip(x,y))


def mul(x, y):
    out = [0]*(ORDER+1)
    for i,a in enumerate(x):
        if a:
            for j,b in enumerate(y[:ORDER+1-i]):
                if b:
                    out[i+j] += a*b
    return tuple(out)


def divide(x, y):
    """Formal quotient over Q of equally truncated series, y[0] nonzero."""
    z = []
    for i,a in enumerate(x):
        z.append(Fraction(a - sum(c*y[i-j] for j,c in enumerate(z)), y[0]))
    return tuple(z)


def logseries(x):
    assert x[0] == 1
    # h times the logarithmic derivative.
    y = divide(tuple(i*a for i,a in enumerate(x)),x)
    return (0,) + tuple(y[i]/i for i in range(1,len(x)))


T, TI = tpower(1), tpower(-1)
S = plus(T, TI)
E = mul(plus(plus(tpower(2), T), ONE),plus(tpower(2), ONE))
assert E[:5] == (6, 12, 11, 5, 1)


def matmul(A, B):
    a,b,c,d = A
    e,f,g,h = B
    return (plus(mul(a,e),mul(b,g)), plus(mul(a,f),mul(b,h)),
            plus(mul(c,e),mul(d,g)), plus(mul(c,f),mul(d,h)))


I = (ONE, ZERO, ZERO, ONE)
GEN = {1:(minus(ZERO,T), ONE, ZERO, ONE),
       2:(ONE, ZERO, T, minus(ZERO,T)),
       -1:(minus(ZERO,TI), TI, ZERO, ONE),
       -2:(ONE, ZERO, ONE, minus(ZERO,TI))}


def rho(word):
    m = I
    for s in word:
        m = matmul(m,GEN[s])
    return m


def expansion(poly):
    coeff = [0]*(ORDER+1)
    for k,v in poly.items():
        w = v
        for i in range(ORDER+1):
            coeff[i] += w
            w = w*(k-i)//(i+1)
    return tuple(coeff)


def jones(word):
    strands = [0,1,2]
    for s in word:
        i = abs(s)-1
        strands[i],strands[i+1] = strands[i+1],strands[i]
    assert strands in ([1,2,0],[2,0,1])
    e = sum(1 if s>0 else -1 for s in word)
    assert e%2 == 0
    a,_,_,d = rho(word)
    burau = mul(tpower(e//2),plus(S,plus(a,d)))
    tl = expansion(tl_jones(word))
    assert tl == burau
    return tl


a,b,p,q,Z = [1,1],[2,2],[1,-2],[1,2],[1,2]*3


def check_steps():
    assert matmul(GEN[1],GEN[-1]) == matmul(GEN[2],GEN[-2]) == I
    assert rho(Z) == (tpower(3),ZERO,ZERO,tpower(3))
    assert jones(p) == jones(q) == ONE
    P = rho(p)
    difference = [minus(mul(T,x),y) for x,y in zip(rho(q),P)]
    assert [x[:2] for x in difference] == [(0,1),(0,-3),(0,2),(0,-3)]
    W = comm(a,b)
    for r in range(2,9,2):
        for v,w,c in zip(rho(W),I,(1,-2,2,-1)):
            assert v[:r] == w[:r] and v[r] == c*(1<<(r-2))
        for eps,word in ((1,W),(-1,inverse(W))):
            x = jones(word+p)
            y = jones(inverse(word)+q)
            z = mul(x,y)
            assert x[:r] == ONE[:r] and x[r] == -eps*3*(1<<(r-2))
            assert z[:r+1] == ONE[:r+1] and z[r+1] == eps*6*(1<<(r-2))
        W = comm(comm(W,a),a)
    trefoil = jones([1,1,1,2])
    mirror = jones([-1,-1,-1,-2])
    figure = jones(p*2)
    assert mul(mul(trefoil,mirror),mul(figure,figure))[:5] == (1,0,0,0,-30)
    for word, v, sign in [([1,1,1,2], trefoil, -1), ([-1,-1,-1,-2], mirror, 1)]:
        assert mul(v,figure)[:4] == (1,0,0,6*sign)
        def at_minus_one(w):
            return sum(c*(-1 if e%2 else 1) for e,c in tl_jones(w).items())
        assert at_minus_one(word)*at_minus_one(p*2) == -15
    for d in range(1,32,2):
        assert abs(at_minus_one([1]*d+[2])) == d
    print("Cubic examples and odd determinant factors through 31 passed.")
    print("Both Jones calculations agree. Steps through order 9 passed.")


def two_adic(x):
    def integer_val(z):
        return (z & -z).bit_length()-1
    assert x
    return integer_val(x.numerator)-integer_val(x.denominator)


def weight(x):
    return min((i+2*two_adic(v) for i,v in enumerate(x) if v),default=10**6)


def mod_two_order(x):
    assert all(v.denominator == 1 for v in x)
    return next(i for i,v in enumerate(x) if v.numerator%2)


def check_matrices():
    P = comm(a,b)
    C = [[],P,P+P,comm(comm(P,a),b)]
    for _ in range(4,9):
        C.append(comm(C[-1],a))
    for k,c in enumerate(C[1:],1):
        R = rho(c)
        D = [minus(u,v) for u,v in zip(R,I)]
        if k == 3:
            assert [x[4:8] for x in D] == [
                (-2,0,-1,1), (4,-2,4,-17), (-4,10,-26,41), (2,0,1,-1)]
        assert min(map(weight,D)) == 2*k
        assert all(mod_two_order(D[i]) == 2*k for i in (0,3))
        assert all(weight(D[i]) >= 2*k+1 for i in (1,2))
        if k >= 3:
            assert mod_two_order(D[2]) == 2*k+1
        assert minus(mul(R[0],R[3]),mul(R[1],R[2])) == ONE
    print("Initial matrix and commutator bounds checked through C_8.")
    return C


def log_row(g,m):
    assert g[:2] == (1,0)
    r = divide(g[2:],E)
    assert weight(r) == mod_two_order(r) == m
    row = divide(logseries(g)[2:],E)
    assert weight(minus(row,r)) >= m+2
    for j,u in enumerate(row):
        if u:
            assert 2*two_adic(u) >= m-j+(j>m)
    assert two_adic(row[m]) == 0
    return row


def det(rows):
    A = [list(r[:len(rows)]) for r in rows]
    d = Fraction(1)
    for i,row in enumerate(A):
        assert row[i] != 0
        d *= row[i]
        for other in A[i+1:]:
            scale = other[i]/row[i]
            for j in range(i,len(A)):
                other[j] -= scale*row[j]
    return d


def check_determinants(C):
    values = [jones(c+p) for c in C]
    full = jones(Z+p)
    rows = []
    sample = {3:3,5:-45,7:-27945,9:-396659835}
    for k in range(1,8):
        rows.append(log_row(values[k+1],2*k-2))
        g = divide(jones(Z+C[k]+p),mul(full,values[k]))
        rows.append(log_row(g,2*k-1))
    for n in range(2,16):
        d = det(rows[:n-1])
        assert d.denominator == 1 and d.numerator%2
        if n in sample:
            assert d == sample[n]
        print(f"N={n:2d}  det={d}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    check_steps()
    check_determinants(check_matrices())
    print("All checks passed.")
