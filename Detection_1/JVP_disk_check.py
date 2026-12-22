#!/usr/bin/env python3
"""Finite checks for JVP_disk.tex. Use Python 3.10+, SymPy and assertions.

Keep JVP_ribbon_check.py alongside this file. Its planar pairings compute the
bracket without floating point. The parallel determinant comparison below
uses the explicit Habiro coefficients of Beliakova and Hikami (2009.13285).
No test assumes a nontrivial Jones unit exists.
"""
from collections import Counter
from functools import lru_cache
from itertools import permutations
from math import comb, factorial

import sympy as sp

from JVP_ribbon_check import (P as B, S, bracket, cable, conjugate, divide, is_knot,
                              jones, norm, square_norm, t)


def sign(g):
    return 1 if g>0 else -1


@lru_cache(None)
def closed(n,w):
    """Return delta V_L for a two-component closure without half exponents."""
    wr=sum(map(sign,w))
    data=bracket(n,w)
    assert all((3*wr-k)%4==0 for k in data)
    return (-1)**(wr%2)*sum(v*t**((3*wr-k)//4) for k,v in data.items())


@lru_cache(None)
def smoothing(n,w):
    return jones(n,w,2)


def mixed_sites(n,p,upper):
    # Track the two parallel copies by alternating labels at the top.
    # Flip exactly those mixed crossings where the chosen copy is under.
    labels=list(range(2))*n
    selected={1:[],-1:[]}
    double_lk=0
    for index,g in enumerate(p):
        i=abs(g)-1
        if labels[i]!=labels[i+1]:
            double_lk+=sign(g)
            if labels[i+(g>0)]==upper:
                selected[sign(g)].append(index)
        labels[i],labels[i+1]=labels[i+1],labels[i]
    assert labels==list(range(2))*n and double_lk==0
    assert len(selected[1])==len(selected[-1])
    return selected


def mixed_check(w):
    n=max(map(abs,w))+1
    assert is_knot(n,w)
    v,j=jones(n,w,2),jones(n,w,3)
    wr=sum(map(sign,w))
    p=cable(w)+(-1 if wr>0 else 1,)*(2*abs(wr))
    par=closed(2*n,p)
    assert sp.expand(par-1-S*j)==0
    lhs=sp.expand(S*(j-1)-(S+1)*(v**2-1))
    count=0
    for upper in (0,1):
        sel=mixed_sites(n,p,upper)
        split=list(p)
        for index in sel[1]+sel[-1]:
            split[index]*=-1
        last0=closed(2*n,tuple(split))
        assert sp.expand(last0-(S+1)*v**2)==0
        for plus in permutations(sel[1]):
            for minus in permutations(sel[-1]):
                stage=split[:]
                last=last0
                terms=[]
                for step,index in enumerate(i for pair in zip(plus,minus) for i in pair):
                    e=(-1)**step
                    assert sign(p[index])==e
                    # With all braid strands oriented down a smoothing
                    # deletes its generator and merges the two components.
                    m=smoothing(2*n,tuple(stage[:index]+stage[index+1:]))
                    if step==0:
                        assert sp.expand(m-v**2)==0
                    terms.append(e*m)
                    stage[index]*=-1
                    nxt=closed(2*n,tuple(stage))
                    # Both upwards and downwards steps traverse levels 0,1.
                    assert sp.expand(t**(-1-e)*nxt-t**(-1+e)*last
                                     -e*(1/t-t)*m/t)==0
                    last=nxt
                assert tuple(stage)==p
                assert sp.expand(lhs-(1/t-t)*sum(terms)/t)==0
                count+=1
    print(w, count, 'alternating mixed-switch paths,',len(terms),'steps per path')
    return count


def check_parallel(nmax=20):
    one = [1]+[0]*nmax
    add = lambda a,b: [x+y for x,y in zip(a,b)]
    scale = lambda c,a: [c*x for x in a]
    parity = lambda i: (-1)**(i%2)
    def mul(a,b):
        return [sum(comb(k,j)*a[j]*b[k-j] for j in range(k+1))
                for k in range(nmax+1)]
    def div(a,b):
        out = []
        assert b[0] == 1
        for k in range(nmax+1):
            out.append(a[k]-sum(comb(k,j)*b[j]*out[k-j] for j in range(1,k+1)))
        return out
    def hyper(a,odd=0):
        return [a**k if k%2==odd else 0 for k in range(nmax+1)]
    def Y(k):
        return scale(2*parity(k),hyper(2*k))
    def colors(trefoil):
        out = {}
        for m in range(1,nmax+2):
            J, prod = one, one
            for k in range(1,m):
                prod = mul(prod,add(Y(m),scale(-1,Y(k))))
                factor = prod
                if trefoil:
                    e=k*(k+3)//2
                    factor = mul(prod,[parity(k+e)*(2*e)**i for i in range(nmax+1)])
                J=add(J,factor)
            out[m]=J
        return out
    def direct(n,vals):
        # Remove the common cosh(s) denominator of [m]. The remaining
        # terms are real after pulling out 1/i for n odd.
        numerator=scale(0,one)
        for j in range(n//2+1):
            m=n+1-2*j
            c=comb(n,j)-(comb(n,j-1) if j else 0)
            row=mul(hyper(m,n%2),vals[m])
            numerator=add(numerator,scale(c*parity(m//2),row))
        assert not any(numerator[:n])
        c,r=divmod(numerator[n]*parity((n+1)//2),2**n*factorial(n))
        assert not r
        return c
    def doubled(a):
        return mul(a,[parity(k)*x for k,x in enumerate(a)])
    for trefoil in (False, True):
        colored=colors(trefoil)
        for mirror_double in (False, True):
            def alexander(a,sign):
                D=add(one,scale(2 if trefoil else -2,add(scale(sign,hyper(a)),scale(-1,one))))
                return mul(D,D) if mirror_double else D
            vals={m:doubled(J) if mirror_double else J for m,J in colored.items()}
            e=mul(hyper(1),alexander(2,1))
            o=mul(hyper(1,1),alexander(2,-1))
            egf=div(add(e,o),alexander(4,1))
            dets=[direct(n,vals) for n in range(nmax+1)]
            assert egf==dets
            if mirror_double:
                assert all((d-dets[1]**n)%32==0 for n,d in enumerate(dets))
            print('trefoil' if trefoil else 'figure-eight', 'double' if mirror_double else 'single',
                  'through',nmax,'first values',dets[:6])


def grid(w=14):
    """Build all EGF columns for powers of the doubled trefoil."""
    def multiply(a, b):
        return [sum(comb(k,i)*a[i]*b[k-i] for i in range(k+1)) for k in range(w+1)]

    def divide(a, b):
        assert b[0] == 1
        ans = []
        for k in range(w+1):
            ans.append(a[k]-sum(comb(k,i)*b[i]*ans[k-i] for i in range(1,k+1)))
        return ans

    def delta(d, sgn):
        return [2*sgn*d**k-int(k == 0) if k%2 == 0 else 0 for k in range(w+1)]

    columns = []
    for sign_choice in (1,-1):
        ratio = divide(delta(2,sign_choice),delta(4,1))
        assert ratio[:3] == ([1,0,-24] if sign_choice == 1 else [-3,0,88])
        columns.append(multiply(ratio,ratio))
    a,b = ([int(k%2==i) for k in range(w+1)] for i in (0,1))
    rows = []
    for _ in range(w+1):
        rows.append([x+y for x,y in zip(a,b)])
        a,b = multiply(a,columns[0]),multiply(b,columns[1])
    m = sp.Matrix(rows)
    for k in range(1,w+2):
        assert m[:k,:k].det(method="bareiss") != 0
    print("Trefoil interpolation grids through width",w,"nonsingular.")


def disk_checks():
    # Resolve I+(x-1)f and I+(y-1)f using the four external closures.
    x,y,d = sp.symbols('x y d')
    a,b = -(x-1)/d, -(y-1)/d
    closure = x*y+d*(x*b+y*a)+a*b
    assert sp.cancel(closure-1+(d**2-1)*(x-1)*(y-1)/d**2) == 0
    # Classical spin-one projection, normalized Gram form on the three
    # possible pairings of four indices. The second band interchanges Y,Z.
    gram = sp.ones(3)+2*sp.eye(3)
    e = sp.Matrix([[-3,3,0],[3,3,-2]])/6
    f = e[:, [0,2,1]]
    C = e*gram*f.T
    assert C == sp.Matrix([[9,-15],[-15,5]])/18
    dims = sp.Matrix([8,24])
    assert (dims.T*C*dims)[0] == -16*8
    # Real examples exercise normalizations. Nonconstant formal examples
    # exercise the divisibility, support and norm gaps on the putative fiber.
    samples = [jones(2,(1,1,1),3), jones(3,(1,-2,1,-2),3)]
    samples.extend([sp.Integer(1), 1-B*(1+t**4)/t**12, 1-B/t**10,
                    1-B*(1-t**2)/t**9])
    def laurent(expr):
        val = sp.expand(sp.cancel(expr))
        assert all(v.is_Integer and p.is_Integer
                   for v,p in (s.as_coeff_exponent(t) for s in sp.Add.make_args(val)))
        return val
    for k,p in enumerate(samples):
        X = sp.expand(norm(sp.expand(p)))
        R = laurent((t*S*X-t**2)/(1+t))
        G = R-1
        Z = laurent(1-S*(X-1)**2/(S+1))
        b = R.coeff(t,2)+2*R.coeff(t,1)
        c = 1-Z.coeff(t,0)-2*Z.coeff(t,1)
        assert sp.expand(G-t*conjugate(G)) == 0
        assert sp.expand(S*(1-Z)-norm(G)) == 0
        assert square_norm(sp.expand(S*p)) == 3+2*b
        assert c == square_norm(G) and 5*c >= 2*b*b
        if k >= 2:
            phi = laurent(t*G/(1-t))
            assert sp.expand(phi+t**2*conjugate(phi)) == 0
            assert b == phi.coeff(t,2)+phi.coeff(t,3)
            v = X.coeff(t,0)-1
            a = G.coeff(t,0)
            d = square_norm(R)
            assert 2*a == v+2*X.coeff(t,1)
            assert c >= 2*(v+abs(a)*(abs(a)-1))
            assert d == 1+c+2*a
            assert (b==c==0 and d==1 if k==2 else b>=2 and c>=20 and d>=25)
            if k==3:
                assert (v,X.coeff(t,1),a,b)==(26,-12,1,2)
            if k>2:
                exps = [z.as_coeff_exponent(t)[1] for z in sp.Add.make_args(phi)]
                assert max(exps)-min(exps) >= 40
        print("Band sample",k,"b =",b,"c =",c)



def small_norm_checks():
    """Test both small-N cases in the gap proof on sparse formal data."""
    def product(x, y):
        p = Counter()
        for i,a in x.items():
            for j,b in y.items():
                p[i+j] += a*b
        return {j:v for j,v in p.items() if v}
    plus,minus = (1,2,9,10),(0,4,7,11)
    for k in range(4):
        assert sum(i**k for i in plus) == sum(i**k for i in minus)
    # Scale the equal moments by 60 so all roots of B have multiplicity >= 4.
    for shift in (0,1):
        p = Counter({0:1})
        for i in plus+minus:
            p[60*i+shift] += 1 if i in plus else -1
        X = product(p, {-i:v for i,v in p.items()})
        X[0] -= 1
        assert X[0] == 6+2*shift
        G = divide(product({0:1,3:-1},X),{0:1,2:-1})
        assert all(v == G[1-i] for i,v in G.items())
        a = G[0]
        c = sum(v*v for v in G.values())
        assert 2*a == X[0]+2*X.get(1,0)
        assert c >= 2*(X[0]+abs(a)*(abs(a)-1))
        assert c >= 20 and c+1+2*a >= 25
        print("Formal N =",X[0]+1,"a =",a,"c =",c)


def torus_checks():
    """Compare unreduced traces as Laurent polynomials modulo A^(4d)-1.

    The comparison includes all vanishing quantum dimensions. For w=1
    the normalized trace must equal the quantum dimension identically.
    """
    def dim(m):
        return range(2*(m-1),-2*m,-4)

    def trace(m,w,mod=None):
        p = m-1
        out = Counter()
        for k in range(m):
            shift = 2*w*(k*(k+1)-p*(p+2))
            for j in dim(2*k+1):
                z = shift+j
                out[z if mod is None else z%mod] += (-1)**(k+p)
        return out

    for m in range(1,26):
        assert trace(m,1) == Counter(dim(m))
        for order in range(1,26):
            period = 4*order
            assert trace(m,1+2*period,period) == Counter(j%period for j in dim(m))
    for w in (3,5,7):
        for m in (2,3):
            A = sp.Symbol('A')
            tr = sum(c*A**j for j,c in trace(m,w).items())
            assert sp.cancel(tr-jones(2,(1,)*w,m).subs(t,A**-4)*sum(A**j for j in dim(m))) == 0
    print("625 unreduced root-period tests and six braid comparisons passed.")


def run():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    total = sum(mixed_check(w) for w in [(1,), (1,1,1), (-1,-1,-1), (1,-2,1,-2)])
    assert total == 154
    check_parallel()
    grid()
    disk_checks()
    small_norm_checks()
    torus_checks()
    print("All checks passed.")


if __name__ == "__main__":
    run()
