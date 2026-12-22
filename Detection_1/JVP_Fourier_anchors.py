#!/usr/bin/env python3
"""Finite certificates for linear character synthesis by unknots.

Python 3.10+, standard library and JVP_layer_check.py.
Compute geometry and bracket checks over the integers. Test interpolation
identities both in complex numbers and in F_11 with a primitive fifth root.
The finite-field tests are independent checks of the formulas, not a lift
of the proof from finite characteristic.
"""
from cmath import exp
from itertools import product, combinations
from math import pi, prod, sin, cos, sqrt
from random import Random
from JVP_layer_check import (check, face_count, edges, signed_edges, jones, rank_mod5,
                             bracket_states, quadratic)


def geometry():
    count = 0
    for lengths in product((0,2,4), repeat=3):
        sizes = (2,4) + lengths
        n = sum(sizes)
        labels = [tuple(range(sum(sizes[:i]),sum(sizes[:i+1]))) for i in range(5)]
        seen, word = set(), []
        for i in (0,2,1,4,3,1,3,0,4,2):
            word.extend(labels[i][::-1] if i in seen else labels[i])
            seen.add(i)
        allowed = {(0,2),(0,4),(1,3),(1,4)}
        groups = [i for i,b in enumerate(sizes) for _ in range(b)]
        check(signed_edges(word, (1,)*n) ==
              [int((groups[i],groups[j]) in allowed) for i,j in edges(n)])
        check(rank_mod5([[int(tuple(sorted((i,j))) in allowed)
                          for j in groups] for i in groups])<=4)
        rotations = (tuple(x*(-1)**i for x,b in zip(signs,sizes) for i in range(b))
                     for signs in product((1,-1),repeat=5))
        check(any(face_count(word, rot)==n+2 for rot in rotations))
        if lengths == (2,2,2):
            states = tuple(bracket_states(word))
            signs = (1,-1,1,1,-1,-1,1,-1,1,1,-1,-1)
            check(jones(states,signs)=={0:1})
            rng = Random(48)
            for _ in range(48):
                eps = [v*rng.choice((-1,1)) for v in signs]
                a,b,d,e,f = [sum(eps[j] for j in group) for group in labels]
                expected = -3*(a*(d+f)+b*(e+f))
                check(4*quadratic(jones(states,eps)) == expected)
                count += 1
    print(f"27 spherical matched shadows, a direct Jones unit and {count} "
          "switched brackets.")


def interp(mod):
    # Odd factor uses (z-z^{-1})/2 instead of division by 2i. The common
    # scalar cancels from all normalized selectors and both determinant tests.
    root = 3 if mod else exp(2j*pi/5)
    def red(x):
        return x % mod if mod else x
    def same(x,y):
        return red(x-y)==0 if mod else abs(x-y)<1e-8
    def inv(x):
        check(not same(x,0), "singular interpolation")
        return pow(x,-1,mod) if mod else 1/x
    def W(x):
        return red(root**(x%5))
    half = inv(2)
    tests = 0
    for t in range(1,5):
        eta = (-3*t)%5
        def f(e,u):
            return red((W(eta*u)+(-1)**e*W(-eta*u))*half - (1-e))
        def multiplier(a,b,h,e,d):
            # Raw helper factors actually available from the diagram.
            base = f(e,a*h)*inv(f(e,1))
            if d is None:
                return red(base)
            shift = int(same(f(e,d),f(e,2)))
            return red((f(e,(b+shift*a)*h)-base*f(e,d+shift)) *
                       inv(f(e,2+shift)-f(e,d+shift)))
        for a,b in product((-1,0,1),range(-2,3)):
            tables = [{h:red(half*sum(multiplier(a,b,h,e,d) for e in range(2)))
                       for h in (-1,0,1)} for d in (None,0,1,3,4)]
            for hs in product((-1,0,1),repeat=5):
                val = prod(row[h] for row,h in zip(tables,hs))
                target = int(a!=0 and b==2*a and all(h==a for h in hs))
                check(same(val,target), "selector", mod, t,a,b,hs)
                tests += 1

    def solve(u,v,d,e,y,z):
        det = inv(red(u*e-v*d))
        return red((e*y-v*z)*det), red((u*z-d*y)*det)
    # Two spare labels and interpolation for the charge-repair step.
    for a,b in combinations(range(5),2):
        for c in range(5):
            u,v = solve(W(a),W(b),W(-a),W(-b),W(c),W(-c))
            for x in (1,-1):
                check(same(u*W(a*x)+v*W(b*x),W(c*x)))
        for s in (1,2):
            u,v = solve(W(a*(s-2)),W(b*(s-2)),W(-a*(s+2)),W(-b*(s+2)),1,0)
            for sigma,r in product((1,-1),range(5)):
                got = sum(h*W(sigma*(r+c*(s-2*sigma))) for h,c in ((u,a),(v,b)))
                check(same(got,W(r) if sigma==1 else 0))
    for q in range(1,5):
        u,v = solve(W(q),W(-q),W(-q),W(q),1,0)
        for x in (1,-1):
            check(same(u*W(q*x)+v*W(-q*x),int(x==1)))
    print(f"{'F11' if mod else 'Complex'}: {tests} five-helper projections, "
          "two-shift orientation and one-spin interpolation.")


def check_parities():
    total = 0
    def valid(w):
        return [c for c in range(5) if sum((x+c)%5!=0 for x in w)%2==0]
    for m in range(2,7):
        for w in product(range(5),repeat=m):
            g = valid(w)
            check(len(g) in (1,3,5))
            if len(g)==1:
                b = (-g[0])%5
                if set(w)=={b}:
                    c,d,e,f = sorted(set(range(5))-{b})
                    replacements = ((u,v)+w[2:] for u,v in product((c,d),(e,f)))
                else:
                    i = next(i for i,x in enumerate(w) if x!=b)
                    replacements = (w[:i]+(x,)+w[i+1:] for x in set(range(5))-{b,w[i]})
                check(all(len(valid(y))==3 for y in replacements))
            for c,t in product(g,range(1,5)):
                kappa = (-3*t*3)%5
                v = [(x+c)%5 for x in w]
                a,b = [sum(x in (q%5,(-q)%5) for x in v)
                       for q in (kappa,2*kappa)]
                check((a-b)%2==0 and a+b==sum(x!=0 for x in v))
            total += 1
    delta = min(abs(op(2*pi*j/5)-op(2*pi*i/5))
                for op in (sin,cos) for i,j in combinations(range(5),2)
                if abs(op(2*pi*j/5)-op(2*pi*i/5))>1e-10)
    check(abs(delta-sqrt(5-2*sqrt(5))/2)<1e-10 and delta>1/3)
    for n in range(20,10001):
        k=(n-1)//2
        check(n-2*k in (1,2))
        check(2**18*prod(n-k-i for i in range(10))*prod(k-i for i in range(8))
              >=prod(n-i for i in range(18)))
    print(f"Spare parity and charge repair for {total} tails, n=20 through 24. "
          "Averaging bound through n=10000.")


if __name__ == '__main__':
    geometry()
    interp(11)
    interp(None)
    check_parities()
