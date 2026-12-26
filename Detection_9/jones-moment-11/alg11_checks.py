"""Finite checks independent of the proof in algebra.md. Standard library only."""
from collections import defaultdict
from itertools import product
from math import log, sqrt

def tidy(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return tuple(p)

def add(*parts):
    out = [0] * max(map(len, parts))
    for p in parts:
        for i, v in enumerate(p):
            out[i] += v
    return tidy(out)

def scale(p, n):
    return tidy(x*n for x in p)

def shift(p, n=1):
    return (0,)*n + p if p else ()

def mul(*terms):
    out = (1,)
    for p in terms:
        tmp = [0]*(len(out)+len(p))
        for i, x in enumerate(out):
            for j, y in enumerate(p):
                tmp[i+j] += x*y
        out = tidy(tmp)
    return out

def check_fiber():
    # Clear 1-q+q^2 and shift by q^8. Check the stronger equal-value
    # statement with no restriction to parity or to unit values.
    R = (1,-1,1)
    qs = [shift(mul(*([(-1,1)]*r)), j) for j in (0,1) for r in range(3)]
    pairs = []
    for q, sign, c in product(qs, (-1,1), (-2,-1,1,2)):
        x = scale(q,c)
        f = add((sign,),scale(x,-1))
        if f:
            pairs.append((f,x))
    counts = defaultdict(int)
    for (f,x),(g,y) in product(pairs,repeat=2):
        fixed, left, right, cross = mul(f,g,R), mul(x,g,R), mul(f,y,R), shift(mul(x,y))
        fibers = defaultdict(list)
        for a,b in product(range(-4,5),repeat=2):
            val = add(shift(fixed,8),shift(left,a+8),shift(right,b+8),shift(cross,a+b+8))
            fibers[val].append((a,b))
        for vals in fibers.values():
            assert len(vals) <= 2
            counts[len(vals)] += 1
    assert counts[2]
    print('Equal-value fibers on the 9 by 9 grid, sizes 1 and 2:',counts[1],counts[2])

def step_r(v,letter):
    a,b = v
    return (shift(a),add(a,b)) if letter == 'B' else (shift(add(a,b)),b)

def step_c(v,letter):
    a,b = v
    return (add(shift(a),b),b) if letter == 'B' else (shift(a),add(shift(a),b))

def deg(v):
    return max(map(len,v))-1

def reverse(v):
    return tuple(tidy(tuple(reversed(a+(0,)*(deg(v)+1-len(a))))) for a in v[::-1])

def delay(v,w,step):
    d = deg(v)
    l = 0
    for j,letter in enumerate(w):
        v = step(v,letter)
        if l == j and deg(v) == d:
            l += 1
        assert deg(v) == d+j+1-l
    return v,l

def height(v):
    return max(abs(sum(x)) for x in v)

def action(c,v):
    return add(mul(c[0],v[0]),mul(c[1],v[1]))

def unit(val):
    return sum(map(abs,val)) == 1

def words(lim):
    for i in range(lim+1):
        yield from product('BD',repeat=i)

def vals():
    for a,b,c,d in product((-1,0,1),repeat=4):
        if (a or c) and max(abs(a+b),abs(c+d)):
            yield tidy((a,b)),tidy((c,d))

def check_delays():
    allpairs = list(vals())
    tested = 0
    hits = 0
    phi = (1+sqrt(5))/2
    for w in words(7):
        n = len(w)
        iw = tuple('D' if c=='B' else 'B' for c in w)
        rows,cols = [],[]
        for v in allpairs:
            y,s = delay(v,w[::-1],step_c)
            _,t = delay(reverse(v),iw[::-1],step_c)
            cols.append((v,y,s,t))
            z,p = delay(v,w,step_r)
            _,r = delay(reverse(v),iw,step_r)
            rows.append((v,z,p,r))
        for (c,z,p,r),(v,y,s,t) in product(rows,cols):
            F = action(c,y)
            tested += 1
            if not unit(F):
                continue
            hits += 1
            assert F == action(z,v)
            k = len(F)-1
            d,e = deg(c),deg(v)
            assert p+s>=n or k == d+e+n-p-s
            assert r+t>=n or k == r+t
            L = max(d,e)+1
            H = L/log(1+L/phi)*log(phi**2*height(c)*height(v))+3*L+1
            if n > max(H,2*H-d-e):
                raise AssertionError('Longest word in this finite grid should be below the bound')
    print('Collar triples, monomial cases:', tested,hits)

def check_packing():
    ps = [tidy(p) for p in product((-1,0,1),repeat=3)]
    cols = [(x,y) for x,y in product(ps,repeat=2) if (x and x[0]) or (y and y[0])]
    checked = 0
    largest = 0
    for c in cols:
        d = deg(c)
        fs = set()
        for v in cols:
            if deg(v)>=d:
                continue
            val=action(c,v)
            if unit(val):
                fs.add((len(val)-1,tuple(scale(a,val[-1]) for a in v)))
        fs = sorted(fs)
        largest = max(largest,len(fs))
        for j,(l,v) in enumerate(fs):
            for k,u in fs[:j]:
                det = add(mul(u[0],v[1]),scale(mul(u[1],v[0]),-1))
                span = len(det)-1-next(i for i,x in enumerate(det) if x)
                assert l-k == d-deg(u)+span
                checked += 1
    print('Ordered-by-exponent pairs, largest list:',checked,largest)

if __name__ == '__main__':
    check_fiber()
    check_delays()
    check_packing()
