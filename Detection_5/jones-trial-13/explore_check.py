"""Finite self-checks for explore.md. Both input families are abstract."""
from collections import Counter
from fractions import Fraction
from math import comb


def check_variance(m):
    h = 2*m+1
    def partitions(left, maximum, accum=()):
        if left == 0:
            yield accum
        for a in range(min(left, maximum), 0, -1):
            yield from partitions(left-a, a, accum+(a,))
    total = 0
    for col in partitions(h, m+1):
        if len(col) < 3:
            continue
        total += 1
        assert sum(a*a for a in col) <= (m+1)**2+(m-1)**2+1
        for a in col:
            assert max(1, m-a)*a >= m-1
    assert 8*m*(m*m+5*m-4) > h**3
    return total


def floor_bound(N, h):
    # A_k >= b_k by the fair characteristic function and inversion.
    return sum(comb(N,k)*(h-1)**k*Fraction(comb(k,k//2)**2, 4**k)
               for k in range(N+1))


def check_model(points, copies, nmax):
    data = Counter({x: copies for x in points})
    data[(0,0)] += 1
    h = sum(data.values())
    for y in {j for i,j in data}:
        assert sum((-1)**i*v for (i,j),v in data.items() if j==y) == (y==0)
    conv = Counter({(0,0):1})
    for n in range(1,nmax+1):
        new = Counter()
        for (i,j),v in data.items():
            for (r,s),u in conv.items():
                new[i+r,j+s] += v*u
        conv = new
        assert max(conv.values()) <= floor_bound(n,h)
        assert sum(a*a for a in conv.values()) <= floor_bound(2*n,h)
    print("formal model", h, "powers tested", nmax)


if __name__ == "__main__":
    print("column partitions tested", sum(check_variance(m) for m in range(2,16)))
    check_model([(j-d,j) for j in (-2,-1,1,2) for d in (-1,0)], 2, 15)
    check_model([(0,0),(6,3),(4,7),(3,0),(1,3),(7,7)], 3, 15)
