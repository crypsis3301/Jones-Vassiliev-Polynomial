#!/usr/bin/env python3
"""Finite checks for 'Jones unity under geometric constructions'.

Run with Python 3.10+ from Detection_1 or from the repository root of
https://github.com/crypsis3301/Jones-Vassiliev-Polynomial at 8365f5c.
Alternatively put JVP_two_switches_check.py on PYTHONPATH. No pip packages.
Words in jones() are written in operator order. The independent leading
coefficient test below enumerates syllables from the RIGHT, starting at A.
These checks do not test isotopies or certify an unbounded theorem.
"""
from fractions import Fraction
from itertools import product
from math import factorial
from random import Random
from pathlib import Path
import sys

verifier_dir = Path(__file__).resolve().parents[1] / 'Detection' / '08-two-switches'
if (verifier_dir / 'JVP_two_switches_check.py').is_file():
    sys.path.insert(0, str(verifier_dir))
from JVP_two_switches_check import jones, transfer, times, parameters


def moment(poly, n):
    return Fraction(sum(c * i**n for i, c in poly.items()), factorial(n))


def calculate(case):
    p = jones(*case)
    num, den = transfer(*case)
    assert times(p, den) == num, case
    assert [moment(p, i) for i in range(3)] == [1, 0, 0], case
    return p, -moment(p, 3)/6, moment(p, 4)


def ordinary():
    rng = Random(6213301)
    count = 0
    for e, s, r, x, length in product((0, 1), (-1, 1), (-1, 1),
                                        range(-3, 4), range(7)):
        y = -r*(s*x + e*s*r)
        w = tuple(rng.choices((-2, -1, 1, 2), k=length))
        l, m = parameters(w, 0, 0)
        case = w, l-x, m-y, e, s, r
        _, j, k = calculate(case)
        # Reflect to make s positive. Reflection sends j to -j.
        x, l, j = s*x, s*l, s*j
        if e:
            assert j == (x*(x+1) if s == r else 0), case
        elif s == r:
            assert j == x*x+l and k == 9*l*l+3*l-15*j, case
        else:
            assert j == x-l and k == -6*x*j-9*j*j, case
        count += 1
    print(count, 'ordinary transfers and low-order constraints passed.')


def strict():
    w0 = (1,)
    case = w0, 2, -2, 0, 2, 1
    p, j, k = calculate(case)
    assert (j, k) == (4, -102)
    assert [p.get(i, 0) for i in range(-1, 11)] == [
        2, -4, 8, -12, 14, -15, 14, -11, 8, -4, 2, -1]
    print('W=A, (s,r)=(2,1): j =', j, 'k =', k)
    for m in range(2, 13):
        w = (1,)*m + (2,) + (-1,)*m + (-2, 1)
        p, j, k = calculate((w, 2, -2, 0, 2, 1))
        assert (j, k) == (4, -102)
        assert (min(p), max(p)) == (-3*m-2, 3*m+7), (m, min(p), max(p))
    print('Infinite-family sample m=2..12, j=4, k=-102, span=6m+9.')



def add(*ps):
    out = {}
    for p in ps:
        for i,v in p.items():
            out[i] = out.get(i,0)+v
    return {i:v for i,v in out.items() if v}

def move(p, k, sign=1):
    return {i+k:sign*v for i,v in p.items()}

def step(x, y, j):
    # Values of S<v_A,w> and S<v_B,w>. A^j acts on the latter.
    for _ in range(abs(j)):
        if j>0:
            y=add(move(y,3),move(x,2),move(x,1,-1))
        else:
            y=add(move(y,-3),move(x,-1,-1),move(x,-2))
    return y,x

def finite_words():
    # S*Theta has orders (mu-1, nu+1); its relative next coefficients
    # are each one more than for Theta.
    S={-1:1,0:1,1:1}
    table=[{tuple(sorted(S.items())):[()]},{((0,-1),):[()]}]
    words=0
    def walk(x,y,w):
        nonlocal words
        if len(w)==7:
            return
        for j in (-2,-1,1,2):
            m,n=step(x,y,j)
            a=w+(j,)
            e=(len(a)+1)%2
            table[e].setdefault(tuple(sorted(m.items())),[]).append(a)
            words+=1
            h=sum(l*r>0 for l,r in zip(a,a[1:]))
            assert m[min(m)]*m[max(m)]==(-1)**h
            for lo in (1,-1):
                costly=[lo*a[0]>0]+[l*r>0 for l,r in zip(a,a[1:])]+[lo*a[-1]>0]
                H=sum(costly)
                N=sum(abs(v)==1 and costly[i] and costly[i+1] for i,v in enumerate(a))
                lead=H-3*sum(abs(v) for v in a if lo*v<0)-1
                k=lo*lead
                assert k==(min(m) if lo>0 else max(m))
                assert m.get(k+lo,0)==m[k]*(1+N-H)
            if h==0 and e==1:
                assert 2*m.get(min(m)+2,0)==-len(a)*m[min(m)]
            walk(m,n,a)
    walk({0:-1},S,())
    print(words,'trimmed words passed both end-coefficient tests.')
    return table

def predicted(w,e,s,r,a,b):
    if not w:
        if not e:
            return a==b==0
        return (a,b) in [(0,-s),(-r,0)]
    if any(j!=w[0] for j in w) or abs(w[0])!=1:
        return False
    if not e:
        return s==-r and a==b and 2*a==w[0]*(len(w)+1)
    return s==-r and abs(s)==1 and a-b==s and a+b==w[0]*(len(w)+1)

def full_twists(table):
    # Evaluate every possible target on the quadratic line by exact
    # Laurent cross multiplication using the geometric sum formula.
    S={-1:1,0:1,1:1}
    choices=0
    hits=0
    for e,s,r,a in product(range(2),range(-6,7),range(-6,7),range(-18,19)):
        if not s*r or (s*a+e*s*r)%r:
            continue
        b=-(s*a+e*s*r)//r
        choices+=1
        if r==-s:
            J=a+b
            SF=add({2*J:1},{J+(s if e else 1):(-1)**e},{J-(s if e else 1):(-1)**e})
        else:
            if a%r or b%s:
                continue
            SF=move(S,2*(a+b))
            for u,v,d in ((a,b,r),(b,a,s)):
                k=u//d
                for i in range(min(k,0),max(k,0)):
                    SF=add(SF,move(add(S,{2*d:1}),2*(v+i*d),1 if k>0 else -1))
        for word in table[e].get(tuple(sorted(SF.items())),[]):
            assert predicted(word,e,s,r,a,b),(e,s,r,a,b,word)
            hits+=1
    print(choices,'integral targets on quadratic lines;',hits,'matches all classified.')

def twists_bracket():
    rng=Random(607)
    tally=0
    for s,r in product((-5,-3,-2,-1,1,2,3,5),repeat=2):
        cases=[((),0,0,0,s,r),((),0,s,1,s,r),((),r,0,1,s,r)]
        if s==-r:
            for j in range(1,5):
                cases.extend([((2,1)*j,0,0,0,s,r),((-1,-2)*j,0,0,0,s,r)])
        for case in cases:
            assert calculate(case)[0]=={0:1}
            tally+=1
        for e in (0,1):
            w=tuple(rng.choices((1,2,-1,-2),k=5))
            case=w,rng.randrange(-3,4),rng.randrange(-3,4),e,s,r
            P=jones(*case)
            n,d=transfer(*case)
            assert times(P,d)==n
            a,b=parameters(*case[:3])
            assert moment(P,2)==-3*(s*a+r*b+e*s*r)
            tally+=1
    print(tally,'powered closures checked by direct bracket and transfer.')

def three_braid():
    # Track value and first two Taylor coefficients in log(t), scaled
    # by factorial, for the reduced Burau trace.
    def plus(a,b):
        return tuple(i+j for i,j in zip(a,b))
    def mon(a,k,sign=1):
        i,j,l=a
        return (sign*i,sign*(j+k*i),sign*(l+2*k*j+k*k*i))
    one,zero=(1,0,0),(0,0,0)
    def apply(a,b,i):
        if i==1: return plus(mon(a,1,-1),b),b
        if i==-1: return mon(plus(b,mon(a,0,-1)),-1),b
        if i==2: return a,mon(plus(a,mon(b,0,-1)),1)
        return a,plus(a,mon(b,-1,-1))
    def apply_minus(a,b,i):
        if abs(i)==1: return a+i*b,b
        return a,b-(i//2)*a
    n=units=0
    def rec(length,w,v1,v2,a1,a2,last):
        nonlocal n,units
        trace=a1[0]+a2[1]
        if w%2==0 and trace%2:
            n+=1
            if abs(trace-2)==1:
                units+=1
                term=mon(plus((2,0,2),plus(v1[0],v2[1])),w//2)
                assert term[:2]==(1,0)
                assert term[2]<=0 and term[2]==((4 if trace==1 else 0)-w*w)//2
        if length==9: return
        for j in (1,-1,2,-2):
            if last!=-j:
                rec(length+1,w+(1 if j>0 else -1),apply(*v1,j),apply(*v2,j),
                    apply_minus(*a1,j),apply_minus(*a2,j),j)
    rec(0,0,(one,zero),(zero,one),(1,0),(0,1),0)
    print(n,'three-braid knot words;',units,'with determinant one obey the quadratic law.')

def check_cable_weights():
    # Test the two rational weights against the quantum-integer form.
    # Writing t=v^2, [j]=(v^j-v^(-j))/(v-v^(-1)).
    for v in map(Fraction, (2, 3, 5, 7)):
        t = v**2
        def qnum(j):
            return (v**j - v**(-j))/(v - 1/v)
        for m in range(2, 23):
            A = (1-t**(m+1))/(1-t**2)
            B = t**2*(1-t**(m-1))/(1-t**2)
            assert A == v**(m-1)*qnum(m+1)/qnum(2)
            assert B == v**(m+1)*qnum(m-1)/qnum(2)
            assert A-B == 1
            Ai = (1-t**(-m-1))/(1-t**-2)
            Bi = t**-2*(1-t**(1-m))/(1-t**-2)
            assert Ai/Bi == t**2*A/B
    print("84 quantum-integer, unknot and mirror cable identities passed.")


def iteration():
    # Test the finite sums by enumerating occurrences with independent
    # assignments at each level. Include paths through winding 0 and 1.
    count=0
    for i in range(1,8):
        def p(n):
            return (n*n-1)**i*(n*n-4)
        def Q(m):
            return ((m+1)*p(m+1)-(m-1)*p(m-1))//2
        # Recover Q in powers of m^2 by Lagrange interpolation.
        coeff={}
        for a in range(i+2):
            basis={0:Fraction(Q(a))}
            for b in range(i+2):
                if a==b:
                    continue
                basis=add(move(basis,1),move(basis,0,-b*b))
                basis={j:c/(a*a-b*b) for j,c in basis.items()}
            coeff=add(coeff,basis)
        assert coeff[i+1]==2*i+3 and 0 not in coeff
        for winds in ((1,1,2),(0,1,2,3),(2,),(2,2,3)):
            mult=[1]
            for k in range(6):
                assert sum(Q(m) for m in mult)==sum(
                    c*sum(w**(2*j) for w in winds)**k for j,c in coeff.items())
                mult=[m*w for m in mult for w in winds]
                count+=1
    print(count,'iterated winding identities on test color polynomials.')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    ordinary()
    strict()
    full_twists(finite_words())
    twists_bracket()
    three_braid()
    iteration()
    check_cable_weights()
