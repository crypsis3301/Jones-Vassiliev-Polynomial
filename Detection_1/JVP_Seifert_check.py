#!/usr/bin/env python3
"""Exact checks for JVP_Seifert_genus.tex. Requires Python 3.10+ and SymPy.

Run python3 JVP_Seifert_check.py, without -O.
Jones convention: V of the right trefoil is t + t^3 - t^4.
The proof for arbitrary m uses the checked identities and the recurrence.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import permutations
from math import comb, gcd
from fractions import Fraction
import sympy as s


def bands(n, m):
    if n == 6:
        return ((1, 3), (2, 5)) * (2*m+1) + ((1, 4), (3, 6), (1, 5), (2, 6), (2, 4))
    if n == 5:
        return ((1, 3), (1, 3), (2, 5), (1, 4)) + ((3, 5), (2, 4)) * (2*m+1)
    raise ValueError("Expected five or six strands")


def expand(b):
    """The positive band a_ij has a descending conjugator."""
    return tuple(letter for i, j in b for letter in
                 (*range(j-1, i-1, -1), *range(-i-1, -j, -1)))


def permutation(n, word):
    p = list(range(n))
    for letter in word:
        i = abs(letter)-1
        p[i], p[i+1] = p[i+1], p[i]
    visited, i = set(), 0
    while i not in visited:
        visited.add(i)
        i = p[i]
    assert len(visited) == n, "closure is not a knot"
    return tuple(x+1 for x in p)


# TL_n over Z[q,q^-1], q^2=t. A diagram is a matching of n bottom and
# n top labels. A TL element maps diagrams to Laurent coefficient maps.
def identity(n):
    return {tuple(range(n, 2*n))+tuple(range(n)): {0: 1}}


@lru_cache(None)
def turnback(p, i):
    x, y = p[i], p[i+1]
    if x == i+1:
        return p                  # loop factor handled below
    w = list(p)
    w[i], w[i+1], w[x], w[y] = i+1, i, y, x
    return tuple(w)


def clean(d):
    return {k: c for k, c in d.items() if c}


def compact(state):
    return {p: f for p, c in state.items() if (f := clean(c))}


def apply(state, word):
    """Append q^s(I-q^s e_i) for a letter of sign s. e_i^2=(q+1/q)e_i."""
    for letter in word:
        i, s = abs(letter)-1, (1 if letter > 0 else -1)
        out = defaultdict(lambda: defaultdict(int))
        for p, poly in state.items():
            r = turnback(p, i)
            if r == p:
                for d, c in poly.items():
                    out[p][d+3*s] -= c
            else:
                for d, c in poly.items():
                    out[p][d+s] += c
                    out[r][d+2*s] -= c
        state = compact(out)
    return state


def circles(p):
    n = len(p)//2
    unvisited = set(range(2*n))
    count = 0
    while unvisited:
        count += 1
        i = next(iter(unvisited))
        while i in unvisited:
            unvisited.remove(i)
            unvisited.remove(p[i])
            i = (p[i]+n) % (2*n)
    return count


def jones(n, word):
    """Close and multiply each term by (q+1/q)^(circles-1)."""
    permutation(n, word)
    v = defaultdict(int)
    for p, poly in apply(identity(n), word).items():
        r = circles(p)-1
        for d, c in poly.items():
            for k in range(r+1):
                v[d+r-2*k] += c*comb(r, k)
    v = clean(v)
    assert all(d % 2 == 0 for d in v)
    return dict(sorted((d//2, c) for d, c in v.items()))


def repeated_pair(n):
    return {4: ((1, 3), (2, 4)),
            5: ((3, 5), (2, 4)),
            6: ((1, 3), (2, 5))}[n]


def check_recurrence():
    # Verify all three patterns in their original strand numbers.
    for n in (4, 5, 6):
        block = expand(repeated_pair(n)*2)
        state = identity(n)
        for k in (0, 2, 6, 8):
            new = apply(state, block)
            for p, poly in state.items():
                f = new.setdefault(p, {})
                for d, c in poly.items():
                    f[d+2*k] = f.get(d+2*k, 0)-c
            state = compact(new)
        assert state == {}
        print("TL annihilator for", repeated_pair(n), "passed.")


# Exact unreduced Burau matrices, with variable t rather than q.
def add(a, b, sign=1, shift=0):
    out = dict(a)
    for d, c in b.items():
        out[d+shift] = out.get(d+shift, 0)+sign*c
    return clean(out)


def multiply(a, b):
    out = defaultdict(int)
    for i, x in a.items():
        for j, y in b.items():
            out[i+j] += x*y
    return clean(out)


def burau(n, word):
    # Right multiplication by [[1-t,t],[1,0]] or its inverse.
    mat = [[{0: 1} if i == j else {} for j in range(n)] for i in range(n)]
    for letter in word:
        j = abs(letter)-1
        for row in mat:
            x, y = row[j:j+2]
            if letter > 0:
                row[j], row[j+1] = add(add(x, y), x, -1, 1), add({}, x, 1, 1)
            else:
                row[j], row[j+1] = add({}, y, 1, -1), add(add(x, y), y, -1, -1)
    return mat


def cofactor(n, word):
    mat = burau(n, word)
    out = {}
    for p in permutations(range(n-1)):
        inv = sum(p[i] > p[j] for j in range(n-1) for i in range(j))
        term = {0: (-1)**inv}
        for i, j in enumerate(p):
            term = multiply(term, add({0: 1} if i == j else {}, mat[i][j], -1))
            if not term:
                break
        out = add(out, term)
    return out


def check_burau():
    # B = I + C, with rank C=1 and C^2=(t^4-1)C.
    for n in (4, 5, 6):
        mat = burau(n, expand(repeated_pair(n)*2))
        for i in range(n):
            mat[i][i] = add(mat[i][i], {0: 1}, -1)
        trace = {}
        for i in range(n):
            trace = add(trace, mat[i][i])
            for j in range(i):
                for a in range(n):
                    for b in range(a):
                        assert multiply(mat[i][a], mat[j][b]) == multiply(mat[i][b], mat[j][a])
        assert trace == {4: 1, 0: -1}
    for n, first in [(6, {6: 1}), (5, {4: -1, 5: 3, 6: -1})]:
        assert cofactor(n, expand(bands(n, 0))) == first
        assert cofactor(n, expand(bands(n, 1))) == multiply(first, {4: 1, 2: -1, 0: 1})
    print("Burau rank-one and cofactor checks passed.")


def check_braids():
    if not __debug__:
        raise SystemExit("Enable Python assertions.")
    assert jones(2, [1, 1, 1]) == {1: 1, 3: 1, 4: -1}
    check_recurrence()
    check_burau()
    seeds = {6: [1, 1, -2, 3, -3, 1, 0, -2, 3, -3, 3, -1, 0, 1, -1],
             5: [1, 0, 0, 1, -1, 0, 0, -1, 1, -1, 2, -1]}
    expected_perm = {6: (2, 3, 6, 1, 4, 5), 5: (4, 1, 2, 5, 3)}
    for n in (6, 5):
        for m in range(4):
            word = expand(bands(n, m))
            assert sum(1 if i > 0 else -1 for i in word) == n+1+4*m
            p = permutation(n, word)
            v = jones(n, word)
            assert min(v) == 0 and v[0] == 1
            assert max(v) == (14 if n == 6 else 11)+8*m and v[max(v)] == -1
            assert sum((-1)**j*c for j, c in v.items()) == (1 if n == 6 else 5)
            assert p == expected_perm[n]
            if m == 0:
                assert [v.get(i, 0) for i in range(max(v)+1)] == seeds[n]
            if n == 6 and m == 0:
                assert sum(j**2*c for j, c in v.items()) == 0
                assert sum(j**3*c for j, c in v.items()) == -216
            print(n, m, "permutation", p, "V in ascending powers:",
                  [v.get(i, 0) for i in range(max(v)+1)])
    print("All exact identities and initial values passed.")


def check_blocks():
    """Verify the five-strand representations, exterior-square map, and forms."""
    from itertools import combinations
    pairs=list(combinations(range(4),2))
    patterns=[(1,0,3,2,5,4),(1,0,5,4,3,2),(3,2,1,0,5,4),
              (5,2,1,4,3,0),(5,4,3,2,1,0)]
    c=[0,1,1,0,1]
    d,x,z,w=s.symbols('d x z w')
    G=s.Matrix([[d**2 if a==b else (d if c[a]!=c[b] else 1)
                 for a in range(5)] for b in range(5)])
    y=d**2
    minors=[y,y*(y-1),y*(y-1)**2,(y-1)**4,(y-1)**4*(y-2)]
    for k,minor in enumerate(minors,1):
        assert s.expand(G[:k,:k].det()-minor)==0
    S=s.diag(*[x**v for v in c])
    e=s.eye(6)
    X=s.Matrix.hstack(-e[:,1],-e[:,2],e[:,0]-e[:,3],e[:,4],e[:,5]-e[:,3])
    assert any(abs(X.extract(r,range(5)).det())==1 for r in combinations(range(6),5))
    As,Bs=[],[]
    for i in range(4):
        A=s.eye(4)
        A[i,i]=-t
        if i: A[i,i-1]=1
        if i<3: A[i,i+1]=t
        B,U=s.eye(5),s.zeros(5)
        for j,p in enumerate(patterns):
            if p[i]==i+1:
                B[j,j]=-t
                U[j,j]=d
            else:
                k=patterns.index(turnback(p,i))
                B[k,j]=t**c[j]
                U[k,j]=1
        assert G*U==U.T*G and U*U==d*U
        assert (S*B.subs(t,x**2)*S.inv()-s.eye(5)-x*U.subs(d,-x-1/x)).applyfunc(s.expand)==s.zeros(5)
        ext=s.Matrix([[A.extract(u,v).det() for v in pairs] for u in pairs])
        assert (ext*X-X*B).subs(t,-1)==s.zeros(6,5)
        assert A.det()==-t and B.det()==t**2
        As.append(A)
        Bs.append(B)
    # Compare the two-block trace with the independent full matching trace.
    for word in ([1,2,3,4],[1,-2,3,-4],expand(bands(5,0))):
        A,B=s.eye(4),s.eye(5)
        for a in word:
            i=abs(a)-1
            A=(A*(As[i] if a>0 else As[i].inv())).applyfunc(s.expand)
            B=(B*(Bs[i] if a>0 else Bs[i].inv())).applyfunc(s.expand)
        wr=sum(1 if a>0 else -1 for a in word)
        trace=t**(wr//2)*(1+t**2+t**-2+(t+1/t)*A.trace()+B.trace())
        assert s.expand(trace-sum(v*t**a for a,v in jones(5,word).items()))==0
        sym=(A.rows//2)
        delta=s.cancel((s.eye(4)-A).det()*t**(sym-wr//2)/sum(t**k for k in range(5)))
        assert delta.subs(t,1)==1 and s.cancel(delta-delta.subs(t,1/t))==0
    u=1-z
    rhs=-w/2-(2*z-1)*(1+3*u)
    assert s.expand(s.rem(z*rhs+w,z**2-z+1,z)-w-5+(w/2+7)*z)==0
    print('Block traces, forms, exterior square and derivative checked.')

# Spectra of the five-braid representation at a primitive sixth root.

def check_spectra():
    z = s.Symbol('z')
    x = s.Symbol('x')
    mod = z**2 - z + 1
    def reduce_z(f):
        return s.rem(s.expand(f), mod, z).expand()
    G = 3*s.eye(4)
    for i in range(3):
        G[i,i+1], G[i+1,i] = -1-z, z-2
    for i in range(4):
        R = s.eye(4)
        R[i,i] = -z
        if i: R[i,i-1] = 1
        if i < 3: R[i,i+1] = z
        assert (R.subs(z,1-z).T*G*R-G).applyfunc(reduce_z) == s.zeros(4)
    # 1 is excluded. An orbit over Q(sqrt(-3)) has size phi(n) or phi(n)/2.
    orbits = []
    for n in range(2,129):
        a = [i for i in range(1,n) if gcd(i,n)==1]
        if len(a)>8: continue
        for c in ((1,2) if n%3==0 else (0,)):
            angles = tuple(Fraction(i,n) for i in a if n%3 or i%3==c)
            if len(angles)>4: continue
            norm = int(s.cyclotomic_poly(n,x).subs(x,1))**(1 if n%3==0 else 2)
            if norm in (1,4,16,25,64,121,196): orbits.append((angles,norm))
    hits = []
    def extend(start, phases, norm):
        if len(phases)==4:
            total=sum(phases)
            if ((total==3 and norm in (1,4)) or
                (total==Fraction(8,3) and norm in (4,25,64)) or
                (total in (2,Fraction(7,3)) and norm in (64,121,196)) or
                (total==Fraction(7,3) and norm==25)):
                hits.append((norm,tuple(sorted(phases))))
            return
        for j in range(start,len(orbits)):
            a,c = orbits[j]
            if len(a)+len(phases)<=4 and norm*c<=196:
                extend(j,phases+a,norm*c)
    extend(0,(),1)
    expected=[(1,(5,10,10,11)),(4,(6,10,10,10)),(4,(5,6,10,11)),
              (4,(3,9,10,10)),(64,(3,6,6,9)),(64,(6,6,6,10))]
    assert sorted(hits)==sorted((n,tuple(Fraction(i,12) for i in v)) for n,v in expected)
    for r in (1-z,-1):
        a=reduce_z(r**2-(1-z))
        assert reduce_z(a*a.subs(z,1-z))==1
    a=reduce_z((1-z)**2+1)
    assert reduce_z(a*a.subs(z,1-z))==1
    print('Five strands: all orbits of degree at most four checked, six spectra in the table.')

# Series for the all-integers assertion. Store coefficients up to t^6.
def mul7(a,b):
    return [sum(a[j]*b[i-j] for j in range(i+1)) for i in range(7)]

def pow7(a,n):
    out = [1]+[0]*6
    for _ in range(n): out=mul7(out,a)
    return out

def check_residual():
    """Check all five specializations and the exact HOMFLY support."""
    z,X=s.symbols('z X')
    columns=[
        z**4+9*z**3+28*z**2+35*z+14,
        -z**5-12*z**4-54*z**3-112*z**2-105*z-36,
        z**5+12*z**4+54*z**3+113*z**2+110*z+39,
        -z**4-10*z**3-34*z**2-45*z-20,
        z**2+5*z+4]
    P=sum(c*X**i for i,c in enumerate(columns,2))
    assert all(columns) and s.degree(P,z)==5
    assert s.expand(P.subs(X,1)-1+z**2*(z+4))==0
    for j in (-2,-1,1,2):
        assert s.expand(P.subs({X:t**j,z:t+1/t-2}))==1
    print('Genus three: the five HOMFLY specializations agree.')


def check_range():
    torus = [1,0,1,-1,1,-1,1]
    seed = [1,0,0,1,-1,0,0]
    table = [(-1,1,1),(0,-1,-1),(-3,4,5),(-2,2,0),(-3,4,6),(-2,2,1)]
    for h in (0,2,4,6):
        for e in (0,1):
            a = torus[:]
            a[2*h+2:] = [0]*max(0,5-2*h)
            b = mul7(mul7(a,pow7(seed,e)),[(-1)**i for i in range(7)])
            u,v,w=b[3],b[4],b[6]
            assert b[:2]==[1,-1] and (u,v,w)==table[min(h,4)+e]
            assert u<=0 and w-((-u)*(-u-1)//2)<=v+1
            for p in range(1,13):
                for ell in range(p+1):
                    row=mul7(b,pow7([1,0,0,0,0,-1,0],p-ell))
                    row=mul7(row,pow7([1,0,0,1,0,0,1],p-1))
                    assert row[4]==v+1-p
                    assert row[6]==w+(p-1)*u+p*(p-1)//2+p-ell
    print('All genera: six coefficient triples and interval overlap checked.')

# Independent implementation of the Habiro expansion for the positive clasp.
# All expressions use t, reduced zero-framed colors and the dimension label.
t=s.Symbol('t')
def quantum(j):
    """Quantum integer [2j+1]."""
    return sum(t**a for a in range(-j,j+1))

def val(f):
    a,b=s.cancel(f).as_numer_denom()
    def low(a):
        return s.Poly(a,t).terms()[-1]
    (i,),c=low(a)
    (j,),d=low(b)
    return i-j,c/d

@lru_cache(None)
def coeff(n):
    """L[n,j] for output dimension n+1 via the cyclotomic expansion."""
    q=1/t
    h=1
    a=[1]
    out=[s.Integer(0)]*(n+1)
    for i in range(n+1):
        if i:
            y=t**i+t**(-i)
            h*=t**(n+1)+t**(-n-1)-y
            new=[s.Integer(0)]*(i+1)
            for j,c in enumerate(a):
                # (u+1/u) chi_j = chi_(j+1) + chi_(j-1), chi_(-1)=-chi_0
                new[j+1]+=c
                if j: new[j-1]+=c
                else: new[0]-=c
                new[j]-=y*c
            a=[s.expand(v) for v in new]
        den=s.prod(1-q**r for r in range(i+1,2*i+2))
        f=s.cancel((-1)**i*q**(i*(i+1)//2)*(1-q)*h/den)
        for j,c in enumerate(a):
            out[j]+=f*c*quantum(j)
    return tuple(s.cancel(v) for v in out)

def colored_torus(j,N):
    return s.cancel(sum((-1)**r*quantum(r)*t**((2*j*(j+1)-r*(r+1)//2)*N)
                        for r in range(2*j+1))/quantum(j))

def white(n,k,companion):
    return s.cancel(sum(v*t**(-k*j*(j+1))*companion(j)
                        for j,v in enumerate(coeff(n))))

def iterated(d,k):
    N=1+k*(2**d+1)
    @lru_cache(None)
    def color(n,level):
        if level==0: return white(n,k,lambda j:colored_torus(j,N))
        return white(n,0,lambda j:color(2*j,level-1))
    return color(1,d)

def check_satellites():
    for n in range(6):
        row=coeff(n)
        assert s.cancel(sum(row)-1)==0
        assert [val(v)[0] for v in row]==list(range(n,-1,-1))
        assert val(row[-1])==(0,1)
    assert s.cancel(coeff(1)[1]-t*(1-t)*quantum(1)/(1+t))==0
    assert white(1,-1,lambda j:1)==t+t**3-t**4
    assert white(1,1,lambda j:colored_torus(j,3))==(
        1+t**3-t**4-t**7+t**8-t**9+2*t**10-t**11)
    for a in (2,3):
        N=13
        j3=(t**((a-1)*N)*quantum(a)-t**((a+1)*N)*quantum(a-1)+t**(2*a*N))/quantum(1)
        approx=(1-t**(2*a+1))/(1-t**3)
        assert val(j3*t**(-(a-1)*(N-1))-approx)[0]>6
    for d,k in ((1,2),(1,6),(2,2)):
        v=iterated(d,k)
        assert val(v)==(0,1)
        p=s.Poly(v-1,t,domain=s.ZZ)
        for j in range(d+2):
            p,r=p.div(s.Poly(t-1,t))
            assert r.is_zero
        assert p.eval(1)==3*k*(-4)**d
        for m in range(1,k+1):
            if k%m==0: assert s.rem(v-1,s.cyclotomic_poly(m,t),t)==0
        print('Double depth',d,'framing',k,'Jones degree',s.degree(v,t),
              'first jet',p.eval(1))

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Rerun without -O to enable assertions')
    check_braids()
    check_spectra()
    check_blocks()
    check_residual()
    check_range()
    check_satellites()
    print('All exact checks passed.')
