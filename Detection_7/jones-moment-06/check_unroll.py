"""Exact local checks for unrolling.tex. No third-party packages required."""
from itertools import product
from math import gcd
from collections import Counter
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Tests need assertions enabled")


def rank(columns, p):
    pivots = {}
    for col in columns:
        col = {k: v % p for k, v in col.items() if v % p}
        while col:
            i = max(col)
            if i not in pivots:
                scale = pow(col[i], -1, p)
                pivots[i] = {k: v * scale % p for k, v in col.items()}
                break
            scale = col[i]
            for k, v in pivots[i].items():
                val = (col.get(k, 0) - scale * v) % p
                if val:
                    col[k] = val
                else:
                    col.pop(k, None)
    return len(pivots)


def polynomial_path(n, power, p, special):
    # Coefficients modulo t^power. One class in each of kernel/cokernel
    # for every retained torsion degree of the black row.
    labels = (['W'] if special else []) + ['B']*n + (['W'] if special else [])
    cols = []
    for i, color in enumerate(labels):
        for j in range(power):
            for bit in range(1+(color == 'B')):
                c = {}
                if not bit:
                    if i+1 < len(labels):
                        c[i+1, j, int(labels[i+1]=='B')] = 1
                    if color == 'B' and j+1 < power:
                        c[i, j+1, 1] = (-1)**i
                cols.append(c)
    assert len(cols)-2*rank(cols,p) == (0 if special else 2*min(power,n))


def slide(p):
    # Ordinary saddle R tensor R -> R or R -> R tensor R with both dot ports.
    def add(*inputs):
        r = Counter()
        for x in inputs:
            r.update(x)
        return {k:v%p for k,v in r.items() if v%p}
    def linear(f,x):
        return add(*({j:r*s for j,s in f(i).items()} for i,r in x.items()))
    def saddle(x):
        if len(x)==2:
            return {(sum(x),):1} if sum(x)<2 else {}
        return {(1,1):1} if x[0] else {(1,0):1,(0,1):1}
    def mark(x,b):
        i = (len(x)-1)*b
        return {} if x[i] else {x[:i]+(1,)+x[i+1:]:1}
    for n in [1,2]:
        for x in product([0,1], repeat=n):
            assert linear(saddle,saddle(x)) == add(mark(x,0),mark(x,1))
            assert linear(saddle,mark(x,0)) == linear(lambda y:mark(y,1),saddle(x))
    for sig in [1,-1]:
        for reverse in [False,True]:
            def par(x):
                return (len(x)==1)^reverse
            def change(x):
                return add({x:1}, {j:-sig*2*v for j,v in saddle(x).items()} if par(x) else {})
            def diff(x,b):
                return add({i:sig*v for i,v in saddle(x).items()} if not par(x) else {},
                           {i:2*(-1)**(b+par(x))*v for i,v in mark(x,b).items()})
            for n in [1,2]:
                for x in product([0,1],repeat=n):
                    assert linear(change,diff(x,0)) == linear(lambda v:diff(v,1),change(x))


def morph(n,m):
    # Direct calculation after mod G using words P_n or Q_n.
    def word(n):
        return 'B'*n if n>0 else 'W'+'B'*(-n)+'W'
    a,b = word(n),word(m)
    cols = []
    for i,j in product(range(len(a)),range(len(b))):
        for length in range(int(a[i]!=b[j]),3,2):
            c = {}
            if i:
                r = length+1+int(a[i-1]==a[i])
                if r<=2:
                    c[i-1,j,r] = 1
            if j+1<len(b):
                r = length+1+int(b[j+1]==b[j])
                if r<=2:
                    c[i,j+1,r] = 1
            cols.append(c)
    assert len(cols)-2*rank(cols,2) == (2*min(abs(n),abs(m)) if n*m>0 else 0)


def plus(*args):
    c = Counter()
    for x in args:
        c.update(x)
    return {i:v for i,v in c.items() if v}


def shift(a,s=0,m=1):
    return {i+s:v*m for i,v in a.items()}


def bar(a):
    return {-i:v for i,v in a.items()}


def times(a,b):
    return plus(*(shift(a,i,v) for i,v in b.items()))


def span(a):
    return max(a)-min(a) if a else None


def columns(level):
    for sig in range(2):
        a,b = {0:1}, ({1:-1,-1:-1} if sig else {})
        yield (1,0,sig,a,b)
        yield (0,1,sig,b,a)
        def branch(q,p,a,b,k):
            if k:
                assert span(a.keys()|b.keys()) == 2*k-1+2*sig
                yield (q,p,sig,a,b)
                yield (q,-p,sig,bar(a),bar(b))
            if k<level:
                # L inverse, R. Overall signed monomials are immaterial.
                yield from branch(q,p+q,shift(a,-1),plus(shift(a,-2,-1),shift(b,-3,-1)),k+1)
                if k:
                    yield from branch(q+p,p,plus(shift(a,3,-1),shift(b,2,-1)),shift(b,1),k+1)
        yield from branch(1,0,a,b,0)


def bezout(a,b):
    if b==0:
        return a,0
    i,j = bezout(b,a%b)
    return j,i-j*(a//b)


def cost(a,b):
    s = 0
    while b:
        s += a//b
        a,b = b,a%b
    return s


def verify_width(v,w):
    q,p,s,a,b = v
    x,y,t,c,d = w
    z = times(bar(a),c)
    f = plus(z,times(bar(b),d))
    poly = plus(shift(f,1),shift(f,-1),times(bar(a),d),times(bar(b),c))
    delta = abs(q*y-p*x)
    if not delta:
        expected = None if s!=t else 2+4*s
    elif delta==1:
        expected = 4*int(bool(s+t))
    else:
        i,j = bezout(q,p)
        assert i*q+j*p == 1
        expected = 2*(cost(delta,(i*x+j*y)%delta)+s+t)
    assert span(poly)==expected,(v,w,poly,expected)


@lru_cache(None)
def lower(q,p,j,s):
    delta = abs(2*j*p-q)
    if delta==0:
        return 0
    if delta==1:
        return 3*s
    return cost(delta,p%delta)+2*s


def twists():
    count = 0
    for q,p in product(range(-29,30),range(1,16)):
        if gcd(q,p)!=1:
            continue
        for j,k in product(range(-6,7),repeat=2):
            if j>=k:
                continue
            d = k-j
            for special in [0,1]:
                if not special and p%2 and not q%2:
                    continue
                a,b = [lower(q,p,i,special) for i in (j,k)]
                if special or not p%2:
                    assert a+b>=2*d+1 and max(a,b)>=d+2
                elif d>1:
                    assert a+b>=2*d-1 and max(a,b)>=d+(d%2==0)
                count += 1
    return count


if __name__=='__main__':
    ntests = 0
    for p in [2,3,5,7]:
        slide(p)
        for n,j in product(range(1,13),range(1,15)):
            for special in range(1+(n%2==0)):
                polynomial_path(n,j,p,special)
                ntests += 1
    print("Saddle/slide fields 2,3,5,7, truncated polynomial paths",ntests)
    words = list(range(1,13))+list(range(-12,0,2))
    for a,b in product(words,repeat=2):
        morph(a,b)
    print("Path morphism pairs",len(words)**2)
    states = list(columns(6))
    for a,b in product(states,repeat=2):
        verify_width(a,b)
    print("Exact Laurent pair widths",len(states)**2)
    print("Nonhorizontal twist comparisons",twists())
