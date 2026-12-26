"""Check one density and all the weighted product inequalities in mixed.md.

Usage: python3 -I mixedverify.py [extended.jsonl] [number_of_workers]
The only floating point is in guesses for the root disks. Each disk and
every inequality involving it is checked by integer arithmetic.
"""
from cmath import exp
from collections import Counter
from fractions import Fraction
from functools import lru_cache
import json
from math import lcm, pi
from multiprocessing import Pool
from sys import argv


def convolve(a, b):
    c = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return c


def graeffe(p):
    a = convolve(p[::2], p[::2])
    b = convolve(p[1::2], p[1::2])
    c = [0]*len(p)
    for i, x in enumerate(a):
        c[i] += x
    for i, x in enumerate(b):
        c[i+1] -= x
    return c


# f = H^2 / constant_term(H^2) as a Laurent polynomial, stored in
# order from its least exponent through its greatest.
H = [-2, 0, 1, -2, -1, -2, 0, 5, -5, 16, -5, 5, 0, -2, -1, -2, 1, 0, -2]
F = convolve(H,H)
D = len(F)//2
N = F[D]
assert H == H[::-1] and D == 18 and max(map(abs, F)) == N
S = 10**10
R = 10**4    # disks have radius R/S = 10^-6
STEP = 35*S//100


def check_entropy():
    # log y <= log 2 + (y/2-1) - (y/2-1)^2/2 + (y/2-1)^3/3
    p = F
    c = Fraction(693148, 10**6) - Fraction(11,6)
    for i, t in enumerate([Fraction(3,2), Fraction(-3,8), Fraction(1,24)], 2):
        p = convolve(p,F)
        c += t*Fraction(p[D*i], N**i)
    assert c < Fraction(63,100)
    return c


def guesses(p, offset):
    # Simultaneous Durand-Kerner steps give guesses, with no accuracy
    # assumption in the verification below.
    d = len(p)-1
    z = [2.1*exp(2j*pi*(k+offset)/d) for k in range(d)]
    for _ in range(90):
        err = 0
        for k, x in enumerate(z):
            v = p[-1]
            for y in reversed(p[:-1]):
                v = x*v+y
            b = p[-1]
            for i, y in enumerate(z):
                if i != k:
                    b *= x-y
            corr = v/b
            err = max(err, abs(corr))
            z[k] -= corr
        if err < 1e-12:
            break
    return [(round(x.real*S), round(x.imag*S)) for x in z]


def disk(p,x,y):
    # Coefficients of S^d P((x+iy+Rw)/S) in ascending powers of w.
    h = [(p[-1],0)]
    power = 1
    for c in reversed(p[:-1]):
        power *= S
        u,v = h[-1]
        h.append((u*R,v*R))
        for i in range(len(h)-2,0,-1):
            u,v = h[i]
            a,b = h[i-1]
            h[i] = (x*u-y*v+R*a,x*v+y*u+R*b)
        u,v = h[0]
        h[0] = (x*u-y*v+c*power, x*v+y*u)
    # Strict Rouche domination by the linear term gives exactly one root.
    a,b = h.pop(1)
    return max(abs(a),abs(b)) > sum(abs(u)+abs(v) for u,v in h)


def centers(p):
    for offset in [0.271,0.129,0.4]:
        try:
            g = guesses(p,offset)
        except (OverflowError, ArithmeticError, ValueError):
            continue
        if any((x-u)**2+(y-v)**2 <= (2*R)**2 for i,(x,y) in enumerate(g) for u,v in g[:i]):
            continue
        if len(g) == len(p)-1 and all(disk(p,x,y) for x,y in g):
            return g
    raise ArithmeticError(('Uncertified root disk', p))


def log_lower(a,b):
    # Output <= S log(a/b), for a >= b > 0.
    assert a >= b > 0
    r = 0
    while a >= 2*b:
        r += 693147*(S//10**6)
        b *= 2
    x,y = a-b,a+b
    u,v = x,y
    for j in range(1,22,2):
        r += (2*S*u)//(j*v)
        u *= x*x
        v *= y*y
    return r


def contribution(x,y):
    # For a center z=(x+iy)/S the clipped point z/max(1, |z|^2)
    # equals (a+ib)/c. Evaluate the finite Fourier formula rounding down.
    a,b,c = x*S, y*S, max(S*S,x*x+y*y)
    val = log_lower(c,S*S)
    u,v,w = 1,0,1
    for k in range(1,D+1):
        u,v,w = a*u-b*v,a*v+b*u,c*w
        val += (-2*F[D+k]*u*S)//(N*k*w)
    # log^+ |z|^2 has Lipschitz constant 2 and the clipped point has
    # constant 1. Each of the D remaining terms has constant at most 2.
    return val-(2+2*D)*R


def divide(p,q):
    rem = list(map(Fraction,p))
    quo = [Fraction(0)]*max(0,len(p)-len(q)+1)
    while len(rem) >= len(q):
        k = len(rem)-len(q)
        t = rem[-1]/q[-1]
        quo[k] = t
        for i,x in enumerate(q):
            rem[k+i] -= x*t
        while rem and not rem[-1]:
            rem.pop()
    return quo, rem


def split(p):
    # A repeated-root polynomial splits over Q via the polynomial gcd.
    # The explicit multiplication check is all that is needed here.
    a,b = p,[k*p[k] for k in range(1,len(p))]
    while b:
        a,b = b,divide(a,b)[1]
    assert 1 < len(a) < len(p), p
    a = [x/a[-1] for x in a]
    m = lcm(*(x.denominator for x in a))
    h = [int(m*x) for x in a]
    g = list(map(int,divide(p,h)[0]))
    assert tuple(convolve(g,h)) == p
    return tuple(g),tuple(h)


@lru_cache(None)
def lower(p):
    try:
        g = centers(p)
    except ArithmeticError:
        a,b = split(p)
        return lower(a)+lower(b)
    return 2*log_lower(abs(p[-1]),1)+sum(contribution(x,y) for x,y in g)


def check(row):
    name,e,_,v,j = row
    assert e == sum(x*x for x in v)
    # Either orientation has the same boundary modulus.
    p = min(tuple(v),tuple(reversed(v)))
    l = lower(p)
    single = False
    for i in range(12):
        mass = sum(x*x for x in j)
        scale = 2**(i+1)
        single |= mass <= e**scale
        # log M(J) <= log mass/scale <= bit_length(mass) log(2)/scale.
        if single and mass.bit_length()*693148*(S//10**6) <= (l-STEP)*scale:
            return i
        j = graeffe(j)
    raise AssertionError(('Insufficient margin',name,l))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O.')
    print('Entropy upper bound', check_entropy(), flush=True)
    path = argv[1] if len(argv)>1 else 'extended.jsonl'
    workers = int(argv[2]) if len(argv)>2 else 1
    with open(path) as src:
        data = list(map(json.loads, src))
    assert len({k[0] for k in data}) == len(data) > 0
    with Pool(workers) as pool:
        counts = Counter(pool.imap(check, data, chunksize=32))
    print('Checked', sum(counts.values()), 'rows. Counts by last Graeffe step', sorted(counts.items()))
