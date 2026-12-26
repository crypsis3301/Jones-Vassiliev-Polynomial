"""Exact probe eigenvalues over Z[A,A^-1]. Run without -O."""
from collections import defaultdict


class Laurent(dict):
    def __init__(self, expr):
        if isinstance(expr, int):
            expr = {0: expr}
        super().__init__((j,c) for j,c in expr.items() if c)

    def __add__(self, b):
        r = defaultdict(int, self)
        for j,c in Laurent(b).items():
            r[j] += c
        return Laurent(r)

    __radd__ = __add__

    def __mul__(self, b):
        r = defaultdict(int)
        for j,c in self.items():
            for k,f in Laurent(b).items():
                r[j+k] += c*f
        return Laurent(r)

    __rmul__ = __mul__

    def __sub__(self, b):
        return self + (-1)*Laurent(b)

    def __truediv__(self, b):
        b = Laurent(b)
        maxdeg = max(b)
        mindeg = min(self, default=0) - min(b)
        q = Laurent(0)
        r = Laurent(self)
        while r:
            j = max(r) - maxdeg
            assert j >= mindeg
            assert r[j+maxdeg] % b[maxdeg] == 0
            step = Laurent({j: r[j+maxdeg]//b[maxdeg]})
            q = q + step
            r = r - step*b
        assert q*b == self
        return q


def A(j):
    return Laurent({j:1})


def Q(j):
    return A(4*j)


delta = -1*A(2) - A(-2)
d = Q(-1) + 1 + Q(1)


def X(a, color):
    if color == 2:
        return ((-1)**(a%2)*A(-3*a), A(a))
    return (Q(-2*a), (-1)**(a%2)*Q(-a), Q(a))


def R(t):
    if len(t) == 2:
        v,w = t
        h = (v-w)/delta
        return (delta*w+h, h)
    m,n,r = t
    y = (r-n)/(Q(1)+Q(-1))
    x = n + y*Q(-1)
    z = (m-x-y*Q(-2))/d
    return (d*x+y*Q(2)+z, z-y*Q(1), z+y*Q(-1))


def probe(color):
    a = R(X(2,color))
    b = R(X(-3,color))
    return R(tuple(x*y for x,y in zip(a,b)))


for color in (2,3):
    for j in (-3,-1,0,1,2):
        assert R(R(X(j,color))) == X(j,color)
    assert R(X(1,color)) == X(-1,color)
assert probe(2)[0] == -1*A(-3)
m,s,t = probe(3)
assert m == Q(-2)
assert s == Q(-4)-Q(-2)+Q(-1)+1-2*Q(1)+Q(2)+Q(3)-Q(4)
assert t == Q(-6)+Q(-1)-Q(1)+Q(4)-Q(5)-Q(6)+Q(7)
assert sum(x*x for x in s.values()) == 11
assert sum(x*x for x in t.values()) == 7
print('Exact rotations and probe eigenvalues passed.')
