"""Exact arithmetic checks for the strengthened marked-tree bound."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from functools import lru_cache
from collections import defaultdict
from math import sqrt
import runpy

baseline=runpy.run_path(str(Path(__file__).resolve().parents[1]/'jones-moment-01'/'tree.py'))
states=(1,2,3,5,6,7)
advance=(1,2,3,3,5,6,7,2)
def index(color,i,j):
    return len(states)*(len(states)*color+states.index(i))+states.index(j)
def child(c,a):
    yield 4 if a in (0,4) else 0, -1
    for b in states:
        yield b,index(1-c,advance[a],b)
def rules():
    for c,i in product(range(2),states):
        for a,l in child(c,i):
            for b,r in child(c,a):
                mark=c==0 and all(v not in [3,7] for v in (i,a,b))
                yield index(c,i,advance[b]),l,r,mark

def mass(row):
    return sum(row[index(c,1,j)] for c,j in product(range(2),states))
def cap(w,z,scale=10**13):
    size=2*len(states)**2
    choices=[(o,i,j,w.numerator*(z.numerator if mark else z.denominator)) for o,i,j,mark in rules()]
    den=scale*w.denominator*z.denominator
    row=[0]*size+[scale]
    for _ in range(10000):
        terms=[0]*size
        for o,i,j,factor in choices:
            terms[o]+=factor*row[i]*row[j]
        update=[(v+den-1)//den for v in terms]+[scale]
        if update==row:
            assert all(t<=den*v for t,v in zip(terms,row))
            return F(mass(row),scale)
        if max(update)>scale*10:
            break
        row=update
    raise ArithmeticError
def coefficients(w,z,n):
    size=2*len(states)**2
    choices=defaultdict(list)
    for o,i,j,mark in rules():
        choices[i,j].append((o,z.numerator if mark else z.denominator))
    rows=[[0]*size+[1]]
    values=[F(0)]
    for k in range(1,n+1):
        row=[0]*(size+1)
        for left,right in zip(rows,reversed(rows)):
            for (i,j),targets in choices.items():
                if left[i] and right[j]:
                    val=left[i]*right[j]
                    for o,factor in targets:
                        row[o]+=val*factor
        rows.append(row)
        values.append(mass(row)*(w/z.denominator)**k)
    return values

def check(d,w,z,M):
    x,w,z=1/F(d),F(w),F(z)
    p=2*x/(1-x)
    f=p/w
    h,s=1-f,f/2
    B,C=1-3*f**2/4,1-f**2
    a,b=z*z-h,z*z-s*(B+C)
    assert 0<f<1 and min(a,b,a*b-h*f*B*B)>0
    assert 0<z<=1 and z*z>s*(B-C)
    U=cap(w,z)
    print('d w z M cap',d,float(w),float(z),M,float(U),flush=True)
    V=coefficients(w,z,M-3)
    R=x*x/(1-2*x)
    E=x*x*(1-x)/(1-x-2*x*x)
    O=R-E
    D=2*x+2*O
    assert max(p,D)<=w
    five=(w-p)*(w**4-D**4)+p*((w*w-3*p*p/4)**2-D**4/16)
    small=sum(q*w**k*baseline['small_template_factor'](k+1,z) for k,q in enumerate(baseline['template_counts'](18),5) if k>=7)
    middle=3*w**3*sum(V[k-3]/(k-1) for k in range(19,M+1))
    tail=3*w**3*(U-sum(V))/M
    P=five+small+middle+tail
    X=(w-2*x-4*R-P)/2
    Y=X+P
    assert min(five,small,middle,tail,P,X)>0 and Y+2*O<1
    def gap(T):
        assert 0<=T<=O
        def seq(j):
            a,e,t=Y+j*(O-T),j*E,j*T
            return a*a/(1-a)+(e+t)*((1-a)**-2-1)+2*e*t/(1-a)**3
        return X-seq(2)-p*(Y+seq(1))
    slack=gap(2*x**3)
    print('five, small, middle, tail',*(float(t) for t in (five,small,middle,tail)))
    print('P, X, slack, no Fox',*(float(t) for t in (P,X,slack,gap(0))))
    return slack

def interstrand(p,q):
    """Both strands oriented left-to-right, positive integer crossing contributes 1."""
    assert q%2
    if not p:
        return 0
    if p>=q:
        return p//q+interstrand(p%q,q)
    if p%2:
        return interstrand(q,p)
    return 1-interstrand(q-p,q)

def cost(p,q):
    return q//p+cost(q%p,p) if p else 0

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    assert check('9.4','.27395','.6168',130)>F(9,10**7)
    for a,p,b,q,total,ell in [(1,3,2,7,8,5),(4,7,5,9,11,-1)]:
        assert a*q-b*p==1 and p*q in (21,63)
        assert cost(a,p)+cost(b,q)==total
        assert interstrand(a,p)-interstrand(b,q)==ell
    print('Arm arithmetic passed.')
