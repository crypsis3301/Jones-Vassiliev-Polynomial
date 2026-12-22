#!/usr/bin/env python3
"""Certificates for JVP_ribbon.tex, Python 3.10+, SymPy. Run without -O.

The braid calculation uses planar pairings. Every closed circle has value
-A^2-A^-2. The 2-parallel is the sum of a trivial channel and color 3,
whose framing correction is A^(-8*w). Exponents use t=A^(-4).
"""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, prod

import sympy as sp



@lru_cache(None)
def join(state,i):
    """Join neighboring boundary points. A fixed state signals an extra loop."""
    j = list(state)
    a,b = j[i:i+2]
    if a==i+1:
        return state
    j[a],j[b]=b,a
    j[i],j[i+1]=i+1,i
    return tuple(j)


def cable(word):
    return tuple((1 if i>0 else -1)*(2*abs(i)+k) for i in word for k in (0,-1,1,0))


@lru_cache(None)
def loops(p):
    """Count circles after identifying the upper and lower boundary rows."""
    n = len(p)//2
    s = list(range(n))
    for i,j in enumerate(p):
        first,second = s[i%n],s[j%n]
        if first!=second:
            s = [first if x==second else x for x in s]
    return len(set(s))


def bracket(n,word):
    init = tuple(range(n,2*n))+tuple(range(n))
    states = {init:{0:1}}
    for g in word:
        nxt = defaultdict(lambda:defaultdict(int))
        h = 1 if g>0 else -1
        for p,w in states.items():
            b = join(p,abs(g)-1)
            f = nxt[p]
            if b==p:
                for k,a in w.items():
                    f[k-3*h]-=a
            else:
                e = nxt[b]
                for k,a in w.items():
                    f[k+h]+=a
                    e[k-h]+=a
        states = {p:{k:a for k,a in v.items() if a} for p,v in nxt.items() if any(v.values())}
    out = defaultdict(int)
    for p,w in states.items():
        for _ in range(loops(p)):
            v = defaultdict(int)
            for k,a in w.items():
                v[k+2] -= a
                v[k-2] -= a
            w = v
        for k,a in w.items():
            out[k]+=a
    return {k:a for k,a in out.items() if a}


def divide(d,g):
    """Exact Laurent division over Z, consuming the dividend dictionary."""
    top = max(g)
    span = top-min(g)
    q = {}
    while d:
        assert max(d)-min(d)>=span
        k = max(d)-top
        a = d[k+top]//g[top]
        assert a and a*g[top]==d[k+top]
        q[k] = a
        for i,c in g.items():
            j = i+k
            d[j] = d.get(j,0)-c*a
            if not d[j]:
                del d[j]
    return q


def colored(n,word,color):
    w = sum(1 if i>0 else -1 for i in word)
    if color==2:
        b = divide(bracket(n,word),{-2:-1,2:-1})
        a = 3*w
        sign = (-1)**(w%2)
    elif color==3:
        data = bracket(2*n,cable(word))
        data[0] = data.get(0,0)-1
        if data[0]==0:
            del data[0]
        b = divide(data,{-4:1,0:1,4:1})
        a = 8*w
        sign = 1
    else:
        raise ValueError
    assert all((a-i)%4==0 for i in b)
    return {(a-i)//4:sign*j for i,j in b.items()}



def nodes(t):
    return 1,-1,t,-1/t,t**3,-1/t**3,-t**3,1/t**3


def values(t, jones):
    return 1,1,1,1,jones(1/t**2)**2,jones(t**2)**2,jones(1/t**4),jones(t**4)


def interpolate(t, jones, y, lower):
    x = nodes(t)
    v = values(t, jones)
    return sum(f*(y/a)**lower*prod((y-b)/(a-b) for b in x if b!=a) for a,f in zip(x,v))


def j2(u,m):
    # T(2,m), m odd. Ordinary Jones in u, from two channels.
    return u**((m-1)//2)*(1+u+u**2-u**(m+1))/(1+u)


def j3(t,m):
    d = 1+t+t**-1
    d5 = d+t**2+t**-2
    return (t**2)**(-m)/d*(t**(-2*m)+d*(-t**-1)**m+d5*t**m)


def D(a,z,m):
    # Reduced framed trace L_n of R^n obeys
    # L_n-L_{n-2}=z(L_{n-1}-a^{-(n-1)}). Unframe by a^{-n}.
    if m<0:
        return D(1/a,-z,-m)
    x,y = 1+(a-1/a)/z,a
    for k in range(2,m+1):
        x,y = y,x+z*(y-a**(1-k))
    return y/a**m


def check_specializations():
    count = 0
    for t in map(F,[2,3,4,5,6,7,8,9,10]):
        z = t-1/t
        P = (t-1)*(t**2-1)*(t**3+1)*(t**4-1)*(t**10-1)
        assert prod(t**2-u for u in nodes(t))==-P/t**2
        for m in range(-19,20,2):
            f = lambda u:j2(u,m)
            assert values(t,f)==tuple(D(a,z,m) for a in nodes(t))
            assert D(t**2,z,m)==j3(t,m)
            count+=1
            if abs(m)<=7:
                # For m>0 the actual support lies between −2m+1 and −m+1.
                lower = -2*m+1 if m>0 else -m-1
                assert interpolate(t,f,t**2,lower)==j3(t,m)
    print(count,'two-strand torus evaluations, 8 specializations and fused trace.')



def ribbon_width_check(maximum=512):
    # The three necessary linear coefficient tests on H.
    def col(i):
        return ((-1 if i % 8 == 4 else 1) if i % 4 == 0 else 0,
                int(i % 8 in (1,7)), int(i % 8 in (3,5)))

    c = [1] + [0]*(maximum+5)
    for k in (1,2,4,10):
        for i in range(k,len(c)):
            c[i] += c[i-k]
    for i in range(3,len(c)):
        c[i] -= c[i-3]
    assert min(c)>0 and all(c[i+4]>c[i] for i in range(0, maximum, 4))
    prefix = [0,0,0]
    for m in range(1,maximum+1):
        prefix = [a+c[m-1]*b for a,b in zip(prefix,col(m-1))]
        # For d<=22, corrections to the prefix are confined to [m,m+2].
        assert any(x and not any(col(j)[i] for j in range(m,m+3))
                   for i,x in enumerate(prefix))
    # Width<=2 in the straddling case with small integer coefficients.
    hits = [0,0,0]
    for d in range(3):
        for a in range(-(20+d),1):
            for coeff in product(range(-3,4),repeat=d+1):
                if not coeff[0]*coeff[-1]: continue
                ok = not any(sum(col(a+i)[k]*v for i,v in enumerate(coeff)) for k in range(3))
                predicted = (d==0 and a%4==2 or
                           d==2 and a%4==3 and coeff[1]==0 and coeff[0]==-coeff[2])
                assert ok == predicted
                hits[d]+=ok
    print('One-sided shifts checked through',maximum,'straddling checks by width',hits)


t,y = sp.symbols('t y')
P = (t-1)*(t**2-1)*(t**3+1)*(t**4-1)*(t**10-1)
W = P/t**10
S = 1+t+1/t


def as_y(expr):
    """Recover the unique integer polynomial in y=t+t^-1, checking every term."""
    h = sp.cancel(expr)
    p = sp.expand(h)
    num,den = sp.fraction(h)
    assert len(sp.Poly(den,t).terms())==1
    g = 0
    for k in range(sp.degree(num,t),0,-1):
        c = p.coeff(t,k)
        if c:
            g+=c*y**k
            p = sp.expand(p-c*(t+1/t)**k)
    assert not p.has(t)
    return sp.Poly(g+p,y,domain=sp.ZZ)


def is_knot(n,w):
    perm = list(range(n))
    for c in w:
        i = abs(c)
        assert 0<i<n
        perm[i],perm[i-1]=perm[i-1],perm[i]
    i = 0
    seen = set()
    while i not in seen:
        seen.add(i)
        i = perm[i]
    return len(seen)==n


def jones(n,w,color):
    assert is_knot(n,w)
    return sum(c*t**d for d,c in colored(n,w,color).items())


def conjugate(f):
    return f.subs(t,1/t)


def norm(f):
    return f*conjugate(f)


def square_norm(f):
    return sp.expand(norm(f)).coeff(t,0)


def certificate():
    # Entries are signed Artin indices in braid order.
    pairs = [
     ((3, (1,1,2,-1,2,1)),(4,(2,1,-3,2,2,1,2,1,2,1,-3))),
     ((3,(-2,1,-2,1,1,-2,1,1)), (4,(3,2,-3,2,-1,3,2,3,2,-1,-1))),
     ((3,(-2,-2,1,1,1,1,-2,-2,1,1,-2,1)),(3,(-1,2,2,-1,2,2,-1,-1,-1,2,2,2)))
    ]
    ratios = [
        t**10*(t**5-t**4-t**3+t**2-1),
        t**5*(t**2-1),
        -(t**2-1)*(t**4+1)*(t**6-t**5+t**4+t**3-t**2+1)/t
    ]
    polys = []
    for k,(left,right) in enumerate(pairs):
        assert sp.expand(jones(*left,2)-jones(*right,2))==0
        p,q = jones(*left,3),jones(*right,3)
        assert sp.expand(p-q-ratios[k]*W)==0
        r = as_y((norm(p)-norm(q))/W)
        assert r.LC()==1 and all(r.nth(j)%2==0 for j in range(3))
        polys.append(r)
        print("Ribbon quotient", k+1, "descending coefficients:", r.all_coeffs())
    f,g,h = polys
    assert [p.degree() for p in polys]==[15,14,23]
    d1,d2 = [abs(int(sp.resultant(f,q))) for q in (g,h)]
    assert (d1,d2)==(65160504,20815509886449088)
    assert gcd(d1,d2)==8
    # Independently compute the two indices as determinants in Z[y]/(f).
    for b,expected in ((g,d1),(h,d2)):
        rows = []
        w = b.rem(f)
        for _ in range(f.degree()):
            rows.append([w.nth(i) for i in range(f.degree())])
            w = (w*sp.Poly(y,y)).rem(f)
        assert abs(sp.Matrix(rows).det(method="bareiss")) == expected
    print("Resultant magnitudes",d1,d2,"gcd",gcd(d1,d2))
    F = t**5-t**4-t**3+t**2-1
    assert sp.rem(F,t**2-1,t)==-1
    assert sp.expand(W-(S-1)*((S-1)**2-4)**2*((S-1)**4-3*(S-1)**2+1)*(S-2))==0


def formal_tests():
    # Formal Laurent data only. No realization as a knot is assumed.
    H = t**(-12)*(1+t**4)
    J = sp.expand(1-P*H)
    L = sp.expand(S*J)
    assert sp.expand(L-(1-t**13-t**-13+t**11+t**-11+t**7+t**-7))==0
    assert square_norm(L)==7
    def mult(d,e):
        out = defaultdict(int)
        for i,c in d.items():
            for j,b in e.items():
                out[i+j]+=c*b
        return {i:c for i,c in out.items() if c}
    for p in [sp.Integer(1),J,sp.expand(1-P/t**10),sp.expand(1-P/t**9*(1-t**2))]:
        f = {int(term.as_coeff_exponent(t)[1]):int(term.as_coeff_exponent(t)[0])
           for term in sp.Add.make_args(p)}
        assert sum(c*t**d for d,c in f.items())==p
        x = {0:1}
        for n in (1,2,3):
            x = mult(f,x)
            q = mult({0:1,1:1,2:1},mult(x,{-i:c for i,c in x.items()}))
            q[2] = q.get(2,0)-1
            if q[2]==0:
                del q[2]
            R = divide(q.copy(),{0:1,1:1})
            assert mult(R,{0:1,1:1})==q
            T = 3+2*(R.get(2,0)+2*R.get(1,0))
            assert T==sum(c*c for c in mult(x,{-1:1,0:1,1:1}).values())
            assert (T==3 if p==1 else T*3**(n-1)>=7**n)
    print("12 cable coefficient identities and the sharp formal T_1 witness passed.")


def run():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check_specializations()
    a,z = sp.symbols('a z')
    b = (a*a-1)*(a*a-a*z-1)*(a**4-(z**6+6*z**4+9*z**2+2)*a*a+1)
    extra = a**4-(z**4+4*z**2+2)*a*a+1
    assert sp.expand(b.subs(z,t-1/t)-prod(a-u for u in nodes(t)))==0
    assert sp.expand(b.subs({a:t**2,z:t-1/t})+P/t**2)==0
    assert sp.expand(extra.subs(z,t-1/t)-(a*a-t**4)*(a*a-t**-4))==0
    for i,j in ((1,160),(-1,480)):
        # The leading coefficient is unchanged by t=i exp(h) at even order.
        assert sp.diff(P,t,4).subs(t,i) == 24*j
        assert all(sp.diff(P,t,k).subs(t,i) == 0 for k in range(4))
    assert sp.expand((1+t+t**2)*P-prod(t**i-1 for i in (2,4,6,10)))==0
    for m in range(-7,8,2):
        sgn = 1 if m>0 else -1
        w = (sgn,)*abs(m)
        assert sp.cancel(jones(2,w,2)-j2(t,m))==0
        assert sp.cancel(jones(2,w,3)-j3(1/t,m))==0
    print('Parallel bracket normalizations agree with eight symbolic torus traces.')
    certificate()
    ribbon_width_check()
    for w in [(1,),(1,)*3,(-1,)*5,(1,-2,1,-2),(1,1,2,-1,2,1)]:
        n = max(map(abs,w))+1
        f = jones(n,w,3)
        # The parallel of a writhe-w diagram has w framing turns.
        # Undo all of them and then add one positive half twist.
        twists = 1-2*sum(1 if i>0 else -1 for i in w)
        b = cable(w)+(1 if twists>0 else -1,)*abs(twists)
        direct = jones(2*n,b,2)
        assert sp.expand((1+t)*direct-(1+t+t**2)*f+t**2)==0
    print("Five direct zero-framed cable closures passed.")
    formal_tests()

if __name__=='__main__':
    run()
