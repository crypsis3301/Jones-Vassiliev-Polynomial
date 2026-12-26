"""Exact small checks of examples and of the cyclotomic part of Proposition 8."""
from math import gcd, isqrt
from functools import lru_cache


def evalp(f, x):
    y = 0
    for a in reversed(f):
        y = y*x+a
    return y


def rem(f, g):
    r = list(f)
    while len(r) >= len(g):
        a = r[-1]
        for i in range(1, len(g)+1):
            r[-i] -= a*g[-i]
        assert r[-1] == 0
        r.pop()
    return tuple(r)


def exact_quot(f, g):
    r = list(f)
    q = [0]*(len(f)-len(g)+1)
    for j in reversed(range(len(q))):
        q[j] = r[j+len(g)-1]
        for i, a in enumerate(g):
            r[j+i] -= q[j]*a
    assert not any(r)
    return tuple(q)


@lru_cache(None)
def phi(n):
    r = (-1,) + (0,)*(n-1) + (1,)
    for d in range(1,n):
        if n % d == 0:
            r = exact_quot(r,phi(d))
    return r


def norm(f, h):
    # determinant of multiplication by f on Z[t]/h
    n = len(h)-1
    if not n:
        return 1
    a = []
    for k in range(n):
        v = rem((0,)*k+f,h)
        a.append(list(v)+[0]*(n-len(v)))
    # fraction-free elimination
    sign = b = 1
    for k in range(n-1):
        if a[k][k] == 0:
            i = next((i for i in range(k+1,n) if a[i][k]),None)
            if i is None:
                return 0
            a[k], a[i] = a[i], a[k]
            sign = -sign
        x = a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                y = x*a[i][j]-a[i][k]*a[k][j]
                assert y%b == 0
                a[i][j] = y//b
        b = x
    return sign*a[-1][-1]


def primes(B):
    return [p for p in range(2,B+1) if all(p%d for d in range(2,isqrt(p)+1))]


def first_missing(p,n):
    a = p-1
    while n%p == 0:
        a *= p
        n //= p
    return a


def example():
    f, g, h = (1,0,1,-1), (-1,1,0,1), (1,-1,1,-1,1)
    for z, row in [(5,[0,8,4]),(9,[2,0,9])]:
        assert evalp(phi(5),z)%11 == 0
        data = [evalp(u,z)%11 for u in [f,g,h]]
        assert data == row
        print('z =',z,'mod 11 gives',data)
    assert [norm(u,phi(5)) for u in [f,g,h]] == [11,11,16]


def criterion():
    # Every j of degree <= D has j <= 2D^2. Only test cyclotomic obstructions.
    cap = 24
    js = [(j, len(phi(j))-1) for j in range(2,2*cap**2+1)
          if sum(gcd(j,r)==1 for r in range(1,j+1)) <= cap
          and evalp(phi(j),1)==1]
    ps = primes(cap+1)
    tests = 0
    for n in range(1,36):
        a = sorted(first_missing(p,n) for p in ps)
        for skip in [False, True]:
            h = (-1,) + (0,)*(n-1) + (1,)
            if skip and n%2 == 0:
                h = exact_quot(h,(1,1))
            data = [(j,d) for j,d in js if abs(norm(phi(j),h))==1]
            for D in range(1,cap+1):
                survives = any(d<=D for j,d in data)
                obstruction = a[0]*a[1] <= D or (skip and any(
                    p>2 and n%p and p<=D+1 for p in ps))
                assert survives == bool(obstruction),(n,D,skip,data)
                tests += 1
    print(tests,'small comparisons with cyclotomic determinants passed')


def knot_family():
    count = 0
    for p in primes(100):
        if p <= 5:
            continue
        exists = (p%8 in [1,7] or p%5 in [1,4])
        for form in [lambda x:x*x+x-1,lambda x:2*x*x-1]:
            for n in range(1,19):
                if n%p == 0:
                    continue
                for i in range(1,p+1):
                    k = 2*n*i
                    s = form(k)
                    if s%p == 0:
                        assert exists and s%(2*n)==2*n-1
                        # (1+t^s)/(1+t) contains Phi_{2p}. At z^n=1 and
                        # z != -1 multiply by 1+z and compare exponents.
                        m = (s-1)//2
                        assert ((-m)%n,(s-m)%n) == (1%n,0)
                        count += 1
                        break
        assert exists == any((i*i+i-1)%p==0 or (2*i*i-1)%p==0 for i in range(p))
    print(count,'Mroczkowski examples checked by modular exponents')


if __name__ == '__main__':
    example()
    criterion()
    knot_family()
