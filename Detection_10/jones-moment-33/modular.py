"""Coefficientwise V, J3, and Habiro H2 for archived B4 words. Python 3.10+.

Run from anywhere with -IB. Uses only the standard library. All polynomial
operations after obtaining integral V are modulo 30. No numerical evaluation
is used to infer polynomial equality. See README.md for the conventions.
"""
import sys
from pathlib import Path
from runpy import run_path
from itertools import product
from math import gcd

HERE = Path(__file__).resolve().parent
B4 = run_path(str(HERE.parent / 'jones-moment-31/b4.py'))
archive = Path(sys.argv[1]) if len(sys.argv)>1 else HERE.parents[1]
JVP = run_path(str(archive/'01-applications/JVP_check.py'))
MOD = 30
BITS = 6

# Dicts of Laurent coefficients for the local 9-by-9 matrices only.
def mul(a,b):
    c = {}
    for i,x in a.items():
        for j,y in b.items():
            c[i+j] = c.get(i+j,0)+x*y
    return {i:x for i,x in c.items() if x}

def accum(c,a):
    for i,x in a.items():
        c[i] = c.get(i,0)+x
        if not c[i]:
            del c[i]

def fused(s):
    # Same fundamental braiding and invariant submodule as Note 31 b4.py,
    # with v formal. Normalize the basis vector 1 by multiplying it by v.
    a = {-s:1}
    r = {'00':{'00':{s:1}}, '11':{'11':{s:1}},
         '01':{'10':a}, '10':{'01':a}}
    r['01' if s>0 else '10']['01' if s>0 else '10'] = {s:1,-3*s:-1}
    sym = {'0':{'00':{0:1}}, '1':{'01':{1:1},'10':{-1:1}}, '2':{'11':{0:1}}}
    lift = {i+j:{a+b:mul(x,y) for a,x in sym[i].items() for b,y in sym[j].items()}
            for i,j in product(sym,repeat=2)}
    g = {}
    for source,col in lift.items():
        for i in (1,0,2,1):
            out = {}
            for word,x in col.items():
                for pair,y in r[word[i:i+2]].items():
                    accum(out.setdefault(word[:i]+pair+word[i+2:],{}),mul(x,y))
            col = out
        g[source] = {}
        rebuilt = {}
        for dest,basis in lift.items():
            first = next(iter(basis))
            c = {k-dest.count("1"):z for k,z in col.get(first,{}).items()}
            if not c:
                continue
            for y,h in basis.items():
                rebuilt[y] = mul(c,h)
            assert all(k%4==0 and abs(k)<=8 and abs(z)==1 for k,z in c.items())
            g[source][dest] = {-k//4:z for k,z in c.items()}  # q=v^-4
        assert rebuilt == {w:x for w,x in col.items() if x}
    return g

def transitions():
    ans = {}
    for s in (1,-1):
        local = fused(s)
        for i in range(3):
            trans = {}
            for word in map(''.join,product('012',repeat=4)):
                trans[word] = [(word[:i]+pair+word[i+2:], BITS*(k+2), sign)
                               for pair,entry in local[word[i:i+2]].items()
                               for k,sign in entry.items()]
            ans[(i+1)*s] = trans
    return ans

MOVES = transitions()

def plus(x,y,ones):
    # All digits are in 0..29. No carry reaches the next base-64 slot.
    z = x+y
    flag = (z+(ones<<1)) & (ones<<5)
    return z-flag+(flag>>4)  # subtract 32-2 exactly where z>=30

def third(word):
    assert B4['is_knot'](word)
    n = len(word)
    # Partial quantum trace. Leave strand four open and take the 0,0 entry.
    # Each step includes the common shift q^2 to keep all exponents >= 0.
    ones = [1]
    for _ in range(n):
        ones.append((ones[-1]<<(4*BITS)) + sum(1<<(i*BITS) for i in range(4)))
    wide = ((ones[-1]<<(6*BITS)) + sum(1<<(i*BITS) for i in range(6)))
    total = 0
    for tail in product('012',repeat=3):
        start = ''.join(tail)+'0'
        state = {start:1}
        for step,letter in enumerate(reversed(word),1):
            mask = ones[step]
            neg = 30*mask
            new = {}
            for x,val in state.items():
                for y,shift,sign in MOVES[letter][x]:
                    term = val << shift
                    if sign<0:
                        term = neg-term
                        # Complement can include digits 30. Reduce immediately.
                        term = plus(0,term,mask)
                    if y in new:
                        new[y] = plus(new[y],term,mask)
                    else:
                        new[y] = term
            state = new
        total = plus(total,state.get(start,0) << (BITS*sum(map(int,tail))),wide)
    lo = -2*n-3+2*B4['writhe'](word)
    out = {}
    while total:
        d = total & 63
        assert d < MOD
        if d:
            out[lo] = d
        total >>= BITS
        lo += 1
    return out

def reduce(poly,mod):
    return {i:x%mod for i,x in poly.items() if x%mod}

def divide(poly,divisor,mod):
    # Monic up to a unit. Stop at the lowest possible quotient exponent.
    if not poly:
        return {}
    a = reduce(poly,mod)
    b = reduce(divisor,mod)
    r = max(b)
    inv = pow(b[r],-1,mod)
    q = {}
    for k in range(max(a)-r,min(a)-min(b)-1,-1):
        v = (a.get(k+r,0)*inv)%mod
        if v:
            q[k] = v
            for j,d in b.items():
                a[k+j] = (a.get(k+j,0)-v*d)%mod
    assert not any(a.values())
    return q

def jet(poly,p):
    # First nonzero coefficient about q=1. Strip monomials freely.
    if not poly:
        return 'zero'
    poly = dict(poly)
    for k in range(max(poly)-min(poly)+1):
        c = sum(poly.values())%p
        if c:
            return f'{c}*u^{k}'
        poly = divide(poly,{1:1,0:-1},p)
    raise AssertionError

def z(j,k):
    return {j:1,-j:1,k:-1,-k:-1}

def test(m,ending):
    start,end = JVP['W'+str(m)], JVP[ending]
    word = start+end
    assert B4['writhe'](word)==3 and B4['is_knot'](word)
    diff = JVP['trace_jones_diff'](start,end)
    assert gcd(*diff.values())==m
    print(f'W{m}{ending} length {len(word)} V-1 content {m}',flush=True)
    j = third(word)
    accum(j,{0:-1})
    for p in (2,3,5):
        if m%p:
            continue
        f = reduce(j,p)
        h2 = divide(f,mul(z(3,1),z(3,2)),p)
        print('  mod',p,'J3-1 support',len(f),'range', (min(f),max(f)) if f else None,
              'first term at q=1+u',jet(f,p),'H2',jet(h2,p),flush=True)
        assert f and h2

if __name__=='__main__':
    assert __debug__
    for signs in product((1,-1),repeat=3):
        assert third([i*s for i,s in enumerate(signs,1)])=={0:1}
    # Both handednesses of a trefoil. Quantum trace on two strands,
    # J3=(q^12 - [3]q^9 + [5]q^3)/[3] in the positive convention.
    numerator = {12:1,10:-1,9:-1,8:-1,5:1,4:1,3:1,2:1,1:1}
    trefoil = divide(numerator,{1:1,0:1,-1:1},MOD)
    for s in (-1,1):
        assert third([s]*3+[2,3])=={s*i:x for i,x in trefoil.items()}
    print("Unknot and two-strand torus checks passed.",flush=True)
    for m,ending in [(6,'Q'),(5,'P'),(30,'P')]:
        test(m,ending)
