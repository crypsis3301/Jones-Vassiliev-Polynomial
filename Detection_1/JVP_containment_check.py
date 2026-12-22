#!/usr/bin/env python3
"""Exact verification of the finite calculations in JVP_containment.tex.

Requires SymPy. Run with python3 JVP_containment_check.py.
The padding induction and the geometric implications are proved in the text.
"""
from fractions import Fraction as F
from itertools import product
from math import comb, isqrt
from functools import lru_cache
import sympy as sp

t, z = sp.symbols('t z')
a = (t + t**3)/(1+t)
b = 1-a


def gaussian_grid(j):
    """Exact at t=(j+i)/(j-i). A complex number is a pair of rationals."""
    def mul(u, v):
        return u[0]*v[0]-u[1]*v[1], u[0]*v[1]+u[1]*v[0]

    def sub(u, v):
        return u[0]-v[0], u[1]-v[1]

    def norm(u):
        return u[0]**2+u[1]**2

    def inv(u):
        return u[0]/norm(u), -u[1]/norm(u)

    @lru_cache(None)
    def w(k):
        if k < 0:
            x, y = w(-k)
            return x, -y
        if k > 1:
            return mul(w(1), w(k-1))
        if k == 1:
            return F(j*j-1, j*j+1), F(2*j, j*j+1)
        return F(1), F(0)

    A = mul(sub(w(1), (-w(3)[0], -w(3)[1])), inv((1+w(1)[0], w(1)[1])))
    B = sub(w(0), A)
    signs = {1:A, -1:(A[0], -A[1])}
    U, V = norm(A), norm(B)

    @lru_cache(None)
    def leaf(r, x):
        return sub(w(0), mul(sub(w(0), signs[r]), sub(w(0), w(2*r*x))))

    def possible(r, s, x, y, E):
        f = mul(leaf(r, x), leaf(s, y))
        Y = mul(sub(w(0), mul(A, f)), inv(B))
        g = mul(w(2*(x+y+E)), Y)
        R = norm(sub(g, mul(signs[r], signs[s]))) - 4*U*V - V**2
        return R <= 0 or R**2 <= 16*U*V**3
    return possible


def finite():
    # Nonzero x,y. Use x and x+y as the bounded variables for mixed signs.
    tests = [gaussian_grid(j) for j in range(2, 31)]
    passed = 0
    assignments = 0
    grouped = {}
    for r, s in ((1, 1), (1, -1), (-1, -1)):
        for x, v in product(range(-14, 15), repeat=2):
            y = v-x if r != s else v
            if not x or not y or (r == s and x > y):
                continue
            for e, h in ((0,0), (0,1), (1,0)):
                E = r*e + s*h
                if all(test(r, s, x, y, E) for test in tests):
                    grouped.setdefault((r,s,x,y), []).append((e,h))
                    passed += 1

    for (r,s,x,y), choices in grouped.items():
        def leaf(i, m):
            return 1+(b if i==1 else -b/t**2)*(t**(2*i*m)-1)
        Y = sp.cancel((1-a*leaf(r,x)*leaf(s,y))/b)
        u, v = Y.as_numer_denom()
        assert v == t**sp.degree(v, t)
        content, fac = sp.factor_list(u, t)
        assert abs(content) == 1
        factors = [p for p,k in fac if p != t for _ in range(k)]
        for mask in range(2**len(factors)):
            H = sp.Integer(1)
            for j,p in enumerate(factors):
                if (mask >> j) & 1:
                    H *= p
            if abs(H.subs(t,-1)) != abs(1-4*x):
                continue
            H = H/H.subs(t,1)
            for e,h in choices:
                G = t**(2*r*e-sp.diff(H,t).subs(t,1))*H
                J = sp.cancel(t**(2*(x+y+r*e+s*h))*Y/G)
                if G.subs(t,-1) != 1-4*x or J.subs(t,-1) != 1-4*y:
                    continue
                assignments += 1
                def violates(p, i):
                    R = sp.cancel((p-(a if i==1 else a/t**3))/b)
                    D = sp.cancel(R*R.subs(t,1/t)-1)
                    for j in range(2, 31):
                        value = sp.cancel(D.subs(t,(j+sp.I)/(j-sp.I)))
                        if value > 0:
                            return True
                    return False
                assert violates(G, r) or violates(J, s), (r,s,x,y,e,h,G,J)
    assert (passed, assignments) == (193, 23)
    print("Small cases passed.", passed, "disk survivors,", assignments,
          "remaining divisor assignments, all excluded.")


def arc():
    a=(t+t**3)/(1+t)
    b=1-a
    bound=F(11,200)
    count=0
    fails=[]
    for family in range(3):
        for m in range(-6,7):
            if m in ((0,-1,1),(0,1),(0,-1))[family]:
                continue
            if family==0:
                q,r,c,d = t**(2*m),-t**(2*m),1,-t**-2
                shift=q/r
            if family==1:
                q,r,c,d = -1,-t**(-2*m),1,-t**-2
                shift=t**(2*m)
            if family==2:
                q,r,c,d = t**(-2*m),-1,-t**-2,-t**-2
                shift=-t**(2*m)
            p = 1-a*(c*(q-1)+d*(r-1)+b*c*d*(q-1)*(r-1))
            for E in ((0,-1) if family==2 else (0,1,-1)):
                g=shift*p-t**(-2*E)*a**2/t**(6 if family==2 else 3)
                h=sp.cancel((1+t)**2*g)
                num,den=h.as_numer_denom()
                assert den == t**sp.degree(den,t)
                P=sp.Poly(num,t)
                n=P.degree()
                # (1-iu)^n P((1+iu)/(1-iu)) evaluated in y=iu
                C=[0]*(n+1)
                for (k,),v in P.terms():
                    for i in range(k+1):
                        for j in range(n-k+1):
                            C[i+j]+=int(v)*comb(k,i)*comb(n-k,j)*(-1)**j
                assert C[0]==0
                lhs=abs(C[1])-sum(abs(C[i])*bound**(i-1) for i in range(3,n+1,2))
                rhs=28*(1+bound**2)**((n+1)//2)
                if lhs<=rhs:fails.append((family,m,E,n,C[1],float(lhs),float(rhs)))
                count+=1
    assert count==85 and not fails, fails
    print("All 85 short-arc estimates passed.")


# Coefficient arrays in ascending order. Each row gives the blocks of P(t,z).
blocks = [
    [[0,2,-2,1,-1], [1,0,2,-1,1,-1]],
    [[-1,1,-3,3,-1,1], [1,-1,2,-2,2,-1,1]],
    [[0,0,3,0,1], [-1,1,-2,2,-1,1], [1,0,1,-1,0,-1]],
    [[0,0,0,0,3,0,1], [0,1,-1,2,-2,1,-1], [1,0,1,-1,0,-1]]
]


def conv(l,h):
    v = [0]*(len(l)+len(h)-1)
    for j,x in enumerate(l):
        if x:
            for k,y in enumerate(h):
                v[j+k] += x*y
    return tuple(v)


def extend(states,c):
    nxt = set()
    for l,h,e in states:
        r = c - sum(x*y for x,y in zip(l[1:], h[:0:-1]))
        for x in range(-isqrt(e), isqrt(e)+1):
            if (r-x*h[0]) % l[0]:
                continue
            y = (r-x*h[0])//l[0]
            left = e-x*x-y*y
            if left >= 0:
                nxt.add((l+(x,), h+(y,), left))
    return nxt


def fill(i,sgn,N):
    row = blocks[i][::sgn]
    p = [0]*(N*(len(row)-1)+10)
    for j,block in enumerate(row):
        for k,y in enumerate(block):
            p[j*N+k] += y
    while not p[0]:
        p.pop(0)
    while not p[-1]:
        p.pop()
    return tuple(p)


def sparse(i,sgn,N):
    p = fill(i,sgn,N)
    v = conv(p,p[::-1])
    n = len(p)-1
    E = sum(x*x for x in p)
    # Both products of extreme coefficients are +/-1 or +/- a prime.
    assert abs(p[0]*p[-1]) in (1,2,3)
    states = {((p[0],), (p[-1],), E-p[0]**2-p[-1]**2)}

    def padded(q):
        return q[:6]+(0,)+q[6:]

    for j in range(1,(n+1)//2):
        new = extend(states,v[j])
        if i<2 and j==9:
            assert all(e==0 for l,h,e in new)
            for l,h,e in new:
                r = l+(0,)*(n+1-2*len(l))+h[::-1]
                assert any(r==s or r==s[::-1] for s in (p,tuple(-x for x in p)))
        if i>=2 and j==19 and N==48:
            assert len(states) == (8 if sgn>0 else 252)
            assert all(not any(q[6:-6]) for l,h,e in states for q in (l,h))
            assert {(padded(l),padded(h),e) for l,h,e in states} == new
        states = new
    hits = 0
    for l,h,e in states:
        if n%2:
            middles = [()] if e==0 else []
        else:
            middles = [(u,) for u in range(-isqrt(e),isqrt(e)+1) if u*u==e]
        for mid in middles:
            r = l+mid+h[::-1]
            if abs(sum(r)) != sum(p) or conv(r,r[::-1]) != v:
                continue
            assert any(r==s or r==s[::-1] for s in (p,tuple(-x for x in p)))
            hits += 1
    assert hits>0


def resultants():
    phi = t**2-t+1
    A = t**6-2*t**5+3*t**4-5*t**3+3*t**2-2*t+1
    B = t**10-3*t**9+8*t**8-14*t**7+20*t**6-23*t**5+20*t**4-14*t**3+8*t**2-3*t+1
    C = t**10-3*t**9+9*t**8-15*t**7+23*t**6-26*t**5+23*t**4-15*t**3+9*t**2-3*t+1
    for f,prime,v in ((A,3,17),(B,2,115),(C,37,128)):
        assert sp.Poly(f,t,modulus=prime).is_irreducible and abs(f.subs(t,-1))==v
    for i,(q,r) in enumerate(((t**2,z),(t**-2,z),(z,z),(z,z/t**2))):
        p = sum(z**j * sum(x*t**k for k,x in enumerate(block))
                for j,block in enumerate(blocks[i]))
        Y = (1-a*(a+b*q)*(1-b*(r-1)/t**2))/b
        den = (1+t,t**3*(1+t),t*(1+t)**2,t**3*(1+t)**2)[i]
        assert sp.cancel(p - Y*den)==0
        if i==1:
            # The same singleton for r=-1 and x=-1.
            assert sp.cancel(a+b*t**-2 - (1-b*(t**2-1)/t**2))==0
            assert sp.rem(sp.cancel(p.subs(z,t**-58)).as_numer_denom()[0], B, t)!=0
        q = sp.cancel(p.subs({t:1/t, z:1/z})).as_numer_denom()[0]
        target = (-(t+1)**2*phi*A,(t+1)**2*B,
                  t*(t+1)**6*phi*C,t**3*(t+1)**6*phi*C)[i]
        assert sp.expand(sp.resultant(p,q,z)-target)==0
        if i==0:
            w = (1 + sp.I*sp.sqrt(3))/2
            for k in range(3):
                value = sp.simplify(sp.expand_complex(Y.subs({t:w,z:w**(2*k)})))
                assert (value==0) == (k==1)
            m = sp.Symbol("m",real=True)
            L = (sp.diff(Y,t)+2*m*z/t*sp.diff(Y,z))/(2*t-1)
            v = sp.simplify(sp.expand_complex(L.subs({t:w,z:w**2})))
            assert sp.simplify(v*sp.conjugate(v)-4*(m**2+m+1)/3)==0
    print("Sparse identities, reciprocal factors and the sixth-root check passed.")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable exact assertions")
    arc()
    resultants()
    for i,sgn,N in product(range(4),(-1,1),range(28,49,2)):
        sparse(i,sgn,N)
    print("Coefficient recursion and the two stable state sets passed.")
    finite()

