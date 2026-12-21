#!/usr/bin/env python3
"""Finite checks for "Monomial orders and the planar Jones rank bound".

Run with Python 3.10 or later, standard library, assertions enabled.
The matrices use binary bit masks. A monomial is a sorted tuple of indices.
All coefficients and linear algebra in the cube are over F_2.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from sys import argv

def bits(x):
    while x:
        bit = x & -x
        yield bit.bit_length()-1
        x ^= bit

def xor(values):
    result = 0
    for v in values:
        result ^= v
    return result

@lru_cache(None)
def mask(monomial):
    return sum(1<<j for j in set(monomial))

def indices(word):
    return tuple(map(int, word))

def reduce_column(pivots, value):
    while value and value.bit_length() in pivots:
        value ^= pivots[value.bit_length()]
    return value

def rank(cols):
    pivots = {}
    for v in cols:
        x = reduce_column(pivots, v)
        if x:
            pivots[x.bit_length()] = x
    return len(pivots)

def product(s, Z, V):
    # A term divisible by x_i y_i vanishes at every allowed specialization.
    allowed = (1<<s)-1
    terms = {((), ())}
    for z,v in zip(Z,V,strict=True):
        out = set()
        for x,y in terms:
            for i in bits(z & ~(allowed & mask(y))):
                out ^= {(tuple(sorted(x+(i,))), y)}
            for i in bits(v & ~(allowed & mask(x))):
                out ^= {(x, tuple(sorted(y+(i,))))}
        terms = out
    return terms

def vertical(terms, Z, s):
    out = set()
    for x,y in terms:
        for i in list(x) + list(bits(xor(Z))):
            if i>=s or not (mask(y)>>i)&1:
                out ^= {(tuple(sorted(x+(i,))), y)}
    return out

def restrictions(terms, s, key=lambda x:x):
    """Return row indices and all specialized columns. Largest row leads."""
    names = sorted({x for x,y in terms}, key=key)
    ids = {x:i for i,x in enumerate(names)}
    cols = [defaultdict(int) for T in range(1<<s)]
    M = (1<<s)-1
    for x,y in terms:
        a,b = mask(x)&M, mask(y)&M
        assert not a&b
        u = rest = M ^ a ^ b
        while True:
            cols[u|a][y] |= 1<<ids[x]
            if not u:
                break
            u = (u-1)&rest
    return names, cols

def echelon(cols):
    pivots = {}
    for x in cols:
        x = reduce_column(pivots,x)
        if x:
            pivots[x.bit_length()] = x
    return {i-1:v for i,v in pivots.items()}

def dims_boundary(cells, D):
    assert all(not xor(D[j] for j in bits(col)) for col in D)
    dim = Counter(t.bit_count() for t,i in cells)
    ranks = Counter()
    for u in dim:
        ranks[u] = rank(D[i] for i,(t,_) in enumerate(cells) if t.bit_count()==u)
    hom = Counter({u:n-ranks[u]-ranks[u+1] for u,n in dim.items()})
    assert min(hom.values(), default=0)>=0
    return dim, ranks, +hom

def cube(names, cols, graded=False):
    """In the actual differential re-expand each projection in the image basis."""
    P = [echelon(c.values()) for c in cols]
    cells = [(t,i) for t,p in enumerate(P) for i in p]
    ids = {c:k for k,c in enumerate(cells)}
    kill = {e:sum(1<<i for i,x in enumerate(names) if e in x)
            for e in range(len(cols).bit_length()-1)}
    D = []
    for t,i in cells:
        d = 0
        for e in bits(t):
            u = t^(1<<e)
            if graded:
                if e not in names[i]:
                    d ^= 1<<ids[u,i]
            else:
                z = P[t][i] & ~kill[e]
                while z:
                    j = z.bit_length()-1
                    d ^= 1<<ids[u,j]
                    z ^= P[u][j]
        D.append(d)
    return dims_boundary(cells,D)

def graph_data():
    neg = [(3,4),(2,4),(1,6),(1,3),(0,2),(3,5)]
    pos = [(0,3),(1,2),(2,5),(2,4),(3,5),(4,6)]
    # Check the connected planar rotation after suppressing the two digons.
    rot = {3:[4,1,5,0],4:[3,2,6],2:[4,0,5,1],1:[2,3,6],
           6:[1,4],0:[2,3],5:[2,3]}
    darts = {(a,b) for a,L in rot.items() for b in L}
    assert darts == {p for a,b in neg+pos for p in [(a,b),(b,a)]}
    edges = len(darts)//2
    faces = 0
    while darts:
        start = a,b = next(iter(darts))
        while True:
            darts.remove((a,b))
            L = rot[b]
            a,b = b,L[(L.index(a)+1)%len(L)]
            if (a,b)==start:
                break
        faces += 1
    assert len(rot)-edges+faces==2 and edges==10
    inc = [((1<<a)^(1<<b))>>1 for a,b in neg+pos]
    assert rank(inc[:6])==rank(inc[6:])==6
    def paths(tree, edges):
        d = {xor(tree[j] for j in bits(t)):t for t in range(64)}
        return [d[x] for x in edges]
    V = paths(inc[:6],inc[6:])
    paths_in_pos = paths(inc[6:],inc[:6])
    Z = [sum(1<<j for j,m in enumerate(paths_in_pos) if m>>i&1) for i in range(6)]
    assert Z==[16,12,25,7,57,4] and V==[19,11,35,2,32,13]
    assert [xor(Z[i] for i,v in enumerate(V) if v>>j&1) for j in range(6)]==[1<<j for j in range(6)]
    # Find cycles d with cut complement.
    cuts = [sum(((v&t).bit_count()%2)<<i for i,v in enumerate(inc)) for t in range(64)]
    choices = [x^4095 for x in cuts if not xor(inc[i] for i in bits(x^4095))]
    assert choices==[0]
    return Z,V

def controls(terms):
    active = {(x,y) for x,y in terms if len(x)==2}
    names, cols = restrictions(active,6)
    assert len(active)==109 and len(names)==10
    assert all(mask(x).bit_count()==2 for x in names)
    for i,x in enumerate(names):
        assert [t for t,c in enumerate(cols)
                if rank(c.values())==rank([*c.values(),1<<i])]==[mask(x)]
    for t,c in enumerate(cols):
        if t.bit_count()==2:
            assert rank(c.values())==int(t in {mask(x) for x in names})
    odd = {t for t,c in enumerate(cols) if t.bit_count()==3 and
           any(v.bit_count()%2 for v in c.values())}
    assert odd=={25} and rank(cols[25].values())==1
    assert {names[i] for i in bits(next(iter(cols[25].values())))}==set(map(indices,['03','04','34']))
    # Check all projected column subcomplexes directly on the primal cube.
    result = Counter()
    for y in {y for x,y in active}:
        sub = [{y:c[y]} if y in c else {} for c in cols]
        _,_,b = cube(names,sub)
        assert set(b)=={2}
        result[b[2]] += 1
    assert result=={1:44,2:2}
    print('10 unit row tests and 46 single-column tests passed:',dict(result))
    free = {(x,y) for x,y in terms if len(x)==3}
    names, cols = restrictions(free,6)
    def coeff(word,v):
        return (v>>names.index(indices(word)))&1
    def phi(t,v):
        if t==22:return coeff('222',v)
        if t==25:return coeff('034',v)^coeff('444',v)
        if t==26:return coeff('134',v)
        return 0
    seen = defaultdict(set)
    for t,c in enumerate(cols):
        for y,v in c.items():
            if phi(t,v):
                seen[t].add(''.join(map(str,y)))
            if t.bit_count()==4:
                assert not xor(phi(t^(1<<e),xor(1<<i for i in bits(v) if e not in names[i]))
                               for e in bits(t))
    assert dict(seen)=={22:{'005','055'},25:{'125','255'},26:{'005','025','055','255'}}
    for w in set.union(*seen.values()):
        t = 26 if w in {'005','025','055'} else 25
        v = cols[t][indices(w)]
        assert v.bit_count()==1 and mask(names[v.bit_length()-1])==t and phi(t,v)
    print('The five free-slice column witnesses passed.')

def block():
    Z,V = graph_data()
    F = product(6,Z,V)
    J = vertical(F,Z,6)
    assert J=={(y,x) for x,y in vertical({(y,x) for x,y in F},V,6)}
    for name,terms in [('F',F),('J',J)]:
        size = 0
        hh = Counter()
        chi = Counter()
        for i in range(8):
            sl = {(x,y) for x,y in terms if len(x)==i}
            obs = restrictions(sl,6)
            dim,ranks,h = cube(*obs)
            size += sum(dim.values())
            for t,n in dim.items():
                chi[i-3] += (-1)**((i-t)%2)*n
            for t,n in h.items():
                hh[i-t,i-3] += n
            if name=='F' and i in (2,3):
                print('Degree',i,'dimensions and outgoing ranks by mask size')
                print([dim[t] for t in range(7)],[ranks[t] for t in range(7)])
        if name=='F':
            assert size==239 and hh=={(0,0):1} and chi==Counter({0:1})
        else:
            assert hh=={(0,j):1 for j in [-2,-1,0]}
        print(name,'dimension',size,'horizontal homology',dict(hh))
    controls(F)

def check_path(n, cuts=None):
    # Lower bounds forced by the proof. Apply the exact rules of Draft 19.
    if cuts is None:
        cuts = list(range(n+1))
    cuts = sorted(set(cuts))
    assert cuts[0]==0 and cuts[-1]==n
    s,c,f = 6*n,-3*n,-n
    assert 0<=f-c<=s
    L = Counter({(0,0):1})
    for k in cuts[1:]:
        L[-1,-k] = L[0,-k] = 1
    W = Counter({(0,j):1 for j in range(c+1,1)})
    L[0,f] -= 1
    for j in range(c+1,f+1):
        W[0,j] -= 1
    poly = Counter({f:1})
    for a,b in zip(cuts,cuts[1:]):
        assert 1<=b-a<=s+1
        L[-1,-b] -= 1
        L[0,-a] -= 1
        for j in range(-b+1,-a+1):
            W[0,j] -= 1
        poly[-b] -= 1
        poly[-a] += 1
    assert min(L.values())>=0 and min(W.values())>=0 and poly==Counter({0:1})

def network(k):
    s = 2*k
    Z,V = [0],[1<<s]
    for i in range(k):
        a,b,c = 1<<(2*i),2<<(2*i),1<<(s+i)
        Z[0] ^= c
        Z += [a^c,b,a^b]
        V += [1<<s,a^b^(1<<s),a^(1<<s)]
    def key(x):
        out = []
        for i in reversed(range(k)):
            a,b,c = x.count(2*i),x.count(2*i+1),x.count(s+i)
            out += [int(b==0),b,-a,-c]
        return tuple(out)
    obs = restrictions(product(s,Z,V),s,key)
    dim,_,h = cube(*obs,graded=True)
    assert h=={k:1}
    assert sum(dim.values())==[0,13,105,725,4625][k]
    for i in range(3*k+2):
        part = [{y:v for y,v in c.items() if len(y)==3*k+1-i} for c in obs[1]]
        assert cube(obs[0],part,graded=True)[2]==({k:1} if i==2*k else {})
    print('Networks',k,'dimension',sum(dim.values()),'one leading class')

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    block()
    for n in range(1,101):
        check_path(n)
        check_path(n,[0,1,n])
    for k in range(1,5 if '--full' in argv else 4):
        network(k)
    print('All checks passed.')
