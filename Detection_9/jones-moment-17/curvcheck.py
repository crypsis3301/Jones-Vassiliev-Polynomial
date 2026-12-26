"""Check determinant curvatures by exact Laurent brackets. Run with Python 3.10+."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import comb, gcd, prod
from fractions import Fraction as Q


# KnotInfo PD_3-16, crossing tuples cyclically ordered, underpass first.
NEG = [(2,0,3,27),(0,9,1,10),(8,1,9,2),(3,15,4,14),(4,19,5,20),
       (12,6,13,5),(25,7,26,6),(7,23,8,22),(15,10,16,11),(11,18,12,19),
       (20,13,21,14),(16,23,17,24),(24,17,25,18),(21,26,22,27)]
POS = [(4,0,5,27),(0,8,1,7),(8,2,9,1),(2,12,3,11),(12,4,13,3),
       (5,19,6,18),(19,7,20,6),(9,21,10,20),(21,11,22,10),(13,23,14,22),
       (23,15,24,14),(15,25,16,24),(25,17,26,16),(17,27,18,26)]


class Poly(dict):
    """Z[z,z^-1], z=A^-2. Exclude zero coefficients."""
    def __add__(self, g):
        h = Counter(self)
        h.update(g)
        return Poly((j,c) for j,c in h.items() if c)

    def __mul__(self, g):
        h = Counter()
        for i,a in self.items():
            for j,b in g.items():
                h[i+j] += a*b
        return Poly((j,c) for j,c in h.items() if c)

    def star(self):
        return Poly((-j,c) for j,c in self.items())

    def moment(self, k):
        """(z d/dz)^k at z=i, represented by real and imaginary parts."""
        a = [0,0]
        for j,c in self.items():
            a[j%2] += (-1 if j%4 >= 2 else 1)*j**k*c
        return tuple(a)

    def norm0(self):
        a,b = self.moment(0)
        return a*a+b*b

    def curvature(self):
        assert self.norm0() == 1
        h = self*self.star()
        a,b = h.moment(2)
        assert not b and a%8 == 0
        return -a//8

    def reduced(self):
        """Mod out by a monomial and optional sign. Display consecutive t powers."""
        a = [self.get(i,0) for i in range(min(self),max(self)+1)]
        assert not any(a[1::2]) and abs(sum(a)) == 1
        return [sum(a)*c for c in a[::2]]


ONE, ZERO = Poly({0:1}), Poly()
D = Poly({1:-1,-1:-1})
I, E = (ONE,ZERO), (ZERO,ONE)


def glue(t, w):
    a,b = t
    c,e = w
    return D*(a*c+b*e) + a*e + b*c


def X(t):
    h = glue(t,tuple(a.star() for a in t))
    assert h.norm0() == 0
    a,b = h.moment(1)
    assert a == 0 and (b+2)%4 == 0
    return (b+2)//4


def stack(t, w):
    a,b = t
    c,e = w
    return a*c, a*e+b*c+D*b*e


def twist(t, n):
    for _ in range(abs(n)):
        t = stack(t, (ONE, Poly({1 if n>0 else -1:1})))
    return t


def shear(t, n):
    return twist(t[::-1],-n)[::-1]


def slope(t):
    a,b = t
    (p,q),(s,r) = a.moment(0), b.moment(0)
    if q or s:
        assert p == r == 0
        p,r = q,-s
    return (p,r) if p>0 or (p==0 and r>=0) else (-p,-r)


@lru_cache(None)
def rational(p,r):
    if p == 1:
        t = twist(I,r)
    else:
        k,m = divmod(r,p)
        assert m
        t = twist(rational(m,-p)[::-1],k)
    assert slope(t) == (p,r) and X(t)==0
    return t


def check_cut(t, w):
    """Both inputs normalized to I. Turn the second one before gluing."""
    assert slope(t) == slope(w) == (1,0)
    f,g = glue(t,E), glue(w,E)
    k = glue(t,w[::-1])
    data = (f.curvature(),g.curvature(),X(t),X(w),k.curvature())
    a,b,x,y,c = data
    assert c == a+b+2*x*y
    return data


def check_pd(pd):
    """Euler and strand tests independent of the Jones calculation."""
    edges = {}
    for j,c in enumerate(pd):
        for h,e in enumerate(c):
            edges.setdefault(e,[]).append((j,h))
    assert set(edges)==set(range(2*len(pd)))
    mate = {a:b for e in edges.values() for a,b in (e,e[::-1])}
    for step,expected in [(1,len(pd)+2),(2,2)]:
        remaining = set(mate)
        count = 0
        while remaining:
            v = next(iter(remaining))
            count += 1
            while v in remaining:
                remaining.remove(v)
                i,j = mate[v]
                v = i,(j+step)%4
        assert count == expected


def crossing_complement(pd, j):
    """Resolve all other crossings independently, retaining the four open ends."""
    n = len(pd)
    a,b,c,e = pd[j]
    rest = pd[:j]+pd[j+1:]
    res = [Counter(), Counter()]
    for state in range(1<<(n-1)):
        roots = list(range(2*n))
        def root(u):
            while roots[u] != u:
                u = roots[u]
            return u
        for h,(s,t,u,v) in enumerate(rest):
            if (state >> h)&1:
                t,v = v,t
            roots[root(s)] = root(t)
            roots[root(u)] = root(v)
        assert root(a)!=root(c) and root(a) in (root(b), root(e))
        circles = sum(k==v for k,v in enumerate(roots))-2
        res[root(a)==root(e)][state.bit_count(),circles] += 1
    out = []
    for counts in res:
        h = Counter()
        for (k,m),count in counts.items():
            for l in range(m+1):
                h[k+2*l-m] += (-1)**m*comb(m,l)*count
        out.append(Poly((k,v) for k,v in h.items() if v))
    return tuple(out)


def check_knots():
    pair = []
    for pd,label,expected in [(NEG,'K14n10510',-96),(POS,'K14n21881',96)]:
        check_pd(pd)
        t = crossing_complement(pd,0)
        f = glue(t,twist(I,1))
        assert f.curvature()==expected and len(f.reduced())>1
        pair.append(f)
        print(label, f.reduced(), expected)
    h = pair[0]*pair[1]
    assert h.curvature()==0 and len(h.reduced())>1
    return pair


def family(t):
    """Compute C0, B, X independently, then check the claimed family formula."""
    assert slope(t)==(1,0)
    c = {k:glue(shear(t,k),E).curvature() for k in range(-4,5)}
    x = X(t)
    b = (c[1]-c[-1])//2
    assert x%12==0 and c[0]%24==0 and (b-x)%24==0
    for n,y in c.items():
        assert y == c[0]+b*n+x*(x-1)*n*n
    return c[0],b,x


def check_trees():
    def normalize_65(t):
        assert slope(t)==(6,5)
        return twist(shear(t,-1),-5)

    a = normalize_65(stack(rational(2,1),rational(3,1)))
    assert family(a)==(0,-84,12)
    s = shear(a,1)
    assert check_cut(a,a)==(0,0,12,12,288)
    assert check_cut(s,s)==(48,48,12,12,384)
    # Three cherries meet a central trivalent vertex. First two are re-marked.
    t = shear(twist(s,1),1)
    w = shear(twist(s,1),2)
    y = shear(normalize_65(stack(t,w)),1)
    assert check_cut(y,s)==(23232,48,168,12,27312)
    # An internal through coordinate may vanish in a determinant-one gluing.
    t = stack(s[::-1],s)[::-1]
    assert check_cut(t,s)==(384,48,12,12,720)
    print('Six leaves',check_cut(y,s),'zero through',check_cut(t,s))
    return a


def check_external(a, pair):
    b = crossing_complement(POS,3)
    assert family(b)==(0,-60,-12)
    assert glue(b,twist(I,1))==pair[1]
    m = tuple(v.star() for v in a)
    assert family(m)==(0,84,12)
    assert family(stack(m,b))==(0,24,0)
    print('All multiples of 24', family(stack(m,b)))

    s = shear(b,-1)
    t = stack(rational(2,1),rational(5,1))
    t = shear(shear(twist(shear(t,-1),-2),-3)[::-1],-1)
    assert check_cut(s,t)==(216,648,-12,36,0)
    assert len(glue(s,t[::-1]).reduced())==16
    print('Opposite signs',check_cut(s,t),glue(s,t[::-1]).reduced())

    n = crossing_complement(NEG,3)
    assert glue(n,twist(I,1))==pair[0]
    s = shear(shear(twist(n,1),11)[::-1],-2)
    r = stack(rational(2,1),rational(5,2))
    t = shear(twist(shear(r,-1),-9),1)
    assert check_cut(s,t)==(-1704,840,12,36,0)
    assert len(glue(s,t[::-1]).reduced())==36
    print('Both positive',check_cut(s,t),'span 35')


def check_triples():
    hits = Counter()
    for ps in combinations(range(2,19),3):
        p,q,m = ps
        if any(gcd(u,v)>1 for u,v in combinations(ps,2)):
            continue
        # The signed determinant +1 fixes every numerator mod its denominator.
        r = pow(q*m,-1,p)
        s = pow(p*m,-1,q)
        z = (1-r*q*m-s*p*m)//(p*q)
        f = glue(stack(rational(p,r),rational(q,s)),rational(m,z))
        c = f.curvature()
        d = prod(ps)
        j = sum(Q(1,u*u) for u in ps)
        bound = d*d*(1-j)**2/4-Q(d*sum(ps),6)-Q(sum(u*u for u in ps),4)-Q(5,2)
        assert c%24==0 and c >= bound+(1-Q(1,d*d))/12
        if ps in {(2,3,5),(2,3,7),(2,3,11),(2,5,7),(3,4,5)}:
            print('Triple',ps,'C',c,'first four terms',bound,'Jones',f.reduced())
        if c<216:
            assert ps==(2,3,5) and c==48
        hits[c] += 1
    assert sorted(hits)[:2]==[48,216]
    print('Checked',sum(hits.values()),'triples')


if __name__ == '__main__':
    assert __debug__
    pair = check_knots()
    check_triples()
    a = check_trees()
    check_external(a,pair)
