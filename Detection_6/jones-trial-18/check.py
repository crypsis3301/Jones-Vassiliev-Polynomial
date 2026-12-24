"""Run from the project root with python3 -IB jones-trial-18/check.py."""
from collections import defaultdict
from math import comb, lcm
from pathlib import Path
import runpy


def add(*polys):
    out = defaultdict(int)
    for poly in polys:
        for k,v in poly.items():
            out[k] += v
    return {k:v for k,v in out.items() if v}


def mul(f,g):
    out = defaultdict(int)
    for a,c in f.items():
        for b,d in g.items():
            out[a+b] += c*d
    return {k:v for k,v in out.items() if v}


def reflect(poly):
    return {-k:v for k,v in poly.items()}


def check_skein():
    # Horizontal, vertical smoothing coefficients with the EF convention.
    loop = {2:-1,-2:-1}
    crossing = ({1:1},{-1:1})
    def h(p,q):
        a,b = p
        c,d = q
        return mul(a,c),add(mul(a,d),mul(b,c),mul(loop,mul(b,d)))
    def v(p,q):
        return h(p[::-1],q[::-1])[::-1]
    def flip(p):
        return tuple(map(reflect,p))
    two = h(crossing,crossing)
    t = v(h(v(h(v(crossing,crossing),crossing),two),flip(h(two,crossing))),two)
    def deriv(f,j):
        return sum(k**j*c for k,c in f.items())
    def moments(pair):
        return [[deriv(f,j) for j in range(5)] for f in pair]
    assert moments(t) == [[1,-14,196,328,62992],[0,-4,80,320,28928]]
    pair = h(t,flip(t))
    assert moments(pair) == [[1,0,0,0,393216],[0,0,0,0,196608]]
    for r in range(1,5):
        n = 2**(r-1)
        f,g = pair
        assert g[28*n-2] == 2**n and max(g) == 28*n-2
        twist = ({},{0:1})
        for k in range(1,5):
            twist = v(twist,v(crossing,crossing))
            a,b = h(pair,twist)
            normalized = mul(add(mul(loop,a),b),{-6*k:1})
            assert all(j%4 == 0 for j in normalized)
            diff = add(normalized,{0:-1})
            assert all(c%2**r == 0 for c in diff.values())
            assert all(deriv(diff,j) == 0 for j in range(5))
            assert deriv(diff,5) == 120*(-4)**5*(-96*k*n)
        pair = h(pair,pair)
    print("16 exact Laurent checks of the tangle construction passed",flush=True)


def check_four_braid():
    def perm(*cyc):
        p=list(range(5))
        for a,b in zip(cyc,cyc[1:]+cyc[:1]):
            p[a]=b
        return tuple(p)
    def compose(p,q):
        return tuple(p[i] for i in q)
    def lie(u,v):
        out = defaultdict(int)
        for p,a in u.items():
            for q,b in v.items():
                out[compose(p,q)] += a*b
                out[compose(q,p)] -= a*b
        return {k:v for k,v in out.items() if v}
    P = {perm(i,j):1 for i,j in ((1,2),(1,3),(2,3))}
    Q = {perm(3,4):1}
    C = lie(P,Q)
    assert lie(Q,lie(P,C)) == {p:-2*c for p,c in C.items()}
    def trace(p):
        rem = set(range(1,5))
        cycles = 0
        while rem:
            a = min(rem)
            cycles += 1
            while a in rem:
                rem.remove(a)
                a = p[a]
        return (-2)**(cycles-1)
    assert sum(c*trace(compose(p,perm(1,2,3,4))) for p,c in C.items()) == -6
    print("four-strand commutator and closure checks passed",flush=True)


def check_lcm():
    M = [1]
    for b in range(1,1001):
        M.append(lcm(M[-1],b))
        assert M[b] <= 4**b
        assert (M[(b+1)//2]*comb(b,b//2))%M[b] == 0
    print("LCM bound checked through 1000",flush=True)


if __name__ == "__main__":
    check_skein()
    check_four_braid()
    check_lcm()
    runpy.run_path(str(Path(__file__).with_name('check_high.py')))
    runpy.run_path(str(Path(__file__).with_name('check_plat.py')))
