"""Checks of the progression estimate using exact integer arithmetic."""
from itertools import product
from math import gcd, comb


def multiply(a, b):
    z = [0] * (len(a) + len(b) - 1)
    for j, t in enumerate(b):
        if t:
            for i, s in enumerate(a):
                z[i+j] += t*s
    return z


def primitive(a):
    while a and not a[-1]:
        a.pop()
    if a:
        m = gcd(*a)
        return [v//m for v in a]
    return []


def distinct_roots(p):
    a = list(p)
    b = [i*p[i] for i in range(1, len(p))]
    while b:
        while len(a) >= len(b):
            c, z = a[-1], b[-1]
            shifted = [0]*(len(a)-len(b)) + b
            a = primitive([z*u - c*v for u, v in zip(a, shifted)])
        a, b = b, a
    return len(p) - len(a)


def examples():
    yield "general", (1,3,-3)
    for d in range(1,7):
        for coeffs in product((-1,0,1), repeat=d-1):
            for sign in (-1,1):
                p = (1, *coeffs, sign)
                yield 'general', p
                yield 'mirror', multiply(p,p[::-1])
    for p in [(1,1,0,-1), (2,0,0,-3), (1,0,1,0,-1)]:
        yield 'general', multiply(multiply(p,p), (3,1))
        yield 'mirror', multiply(multiply(p,p[::-1]), (1,-2,1))


def check():
    tested = blocks = bad = weighted = 0
    stats = {}
    for kind, p in examples():
        g = gcd(*(i for i,v in enumerate(p) if v))
        k = distinct_roots(p)
        power = [1]
        for n in range(1,26):
            power = multiply(power,p)
            for r in range(1,6):
                if gcd(g,r) != 1 or r*r > n:
                    continue
                tested += 1
                count = 0
                for z in range(r):
                    seq = power[z::r]
                    assert any(seq)
                    run = 0
                    for x in seq:
                        run = 0 if x else run+1
                        count += (run >= k)
                    blocks += max(0, len(seq)-k+1)
                    if n==25 and r==5:
                        weights = [comb(32,i) for i in range(33)]
                        for shift in (-8,0, len(seq)//2-16, len(seq)-24):
                            total = hit = 0
                            for i,w in enumerate(weights):
                                if 0 <= i+shift < len(seq):
                                    total += w
                                    if seq[i+shift]:
                                        hit += w
                            assert k*hit >= total-(k-1)*r*max(weights)
                            weighted += 1
                bad += count
                assert count <= (k-1)*(r-1), (p,n,r,count)
                if count and kind not in stats:
                    stats[kind] = (p,n,r,k,count)
    print(tested, "polynomial-power-step cases,", blocks, "blocks,",
          bad, "all-zero blocks,", weighted, "weighted tests")
    print("First exceptions (polynomial, power, step, distinct roots, count)", stats)


if __name__ == '__main__':
    check()
