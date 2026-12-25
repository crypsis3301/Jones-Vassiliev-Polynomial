"""Exact check of the six-plat used in seifert-witness.md. Python standard library."""
from collections import defaultdict
from itertools import product
from fractions import Fraction
from math import factorial

def inverse(word):
    return tuple(-letter for letter in reversed(word))

def jones(n):
    """Evaluate the bracket in the two-dimensional tensor representation."""
    g = (4, 3, 2, 2, -3, -4, 3)
    twist = (1, 2) * 3
    word = g + (twist if n >= 0 else inverse(twist)) * abs(n) + inverse(g) + (2, 4)
    directions = (1, -1, -1, 1, 1, -1)
    permutation = list(range(6))
    writhe = 0
    # Each pair maps its two bit strings to (sign, exponent of A).
    cup = {"01": (1, 0), "10": (-1, 2)}
    cap = {"01": (-1, -2), "10": (1, 0)}
    state = {}
    for triple in product(cup, repeat=3):
        count = triple.count("10")
        state["".join(triple), 2*count] = (-1)**count
    for letter in word:
        i, sign = abs(letter)-1, 1 if letter > 0 else -1
        a, b = permutation[i:i+2]
        writhe += sign*directions[a]*directions[b]
        permutation[i:i+2] = b, a
        out = defaultdict(int)
        for (bits, power), value in state.items():
            out[bits, power+sign] += value
            if bits[i:i+2] in cap:
                c, s = cap[bits[i:i+2]]
                for replacement, (d, t) in cup.items():
                    new = bits[:i]+replacement+bits[i+2:]
                    out[new, power+s+t-sign] += value*c*d
        state = {key: value for key, value in out.items() if value}
    assert permutation == [0, 2, 1, 4, 3, 5] and writhe == 2-2*n
    closed = defaultdict(int)
    for (bits, power), value in state.items():
        for j in (0, 2, 4):
            c, s = cap.get(bits[j:j+2], (0, 0))
            power += s
            value *= c
        closed[power-3*writhe] += value*(-1)**abs(writhe)
    # Divide by the one-circle bracket -A^2-A^-2, then use t=A^-4.
    poly = {}
    lower = min(j for j, v in closed.items() if v)
    while any(closed.values()):
        j = max(j for j, v in closed.items() if v)
        assert j >= lower+4 and (j-2) % 4 == 0
        poly[(2-j)//4] = -closed[j]
        closed[j-4] -= closed[j]
        closed[j] = 0
    return poly

base = jones(1)
assert jones(0) == {0: 1}
assert base == {i: (-3, 4, -3, 2, -1)[abs(i)] for i in range(-4,5)}
print("Six-plat at n=1, exponents -4 to 4:", [base[i] for i in range(-4,5)])
for n in range(-5, 6):
    poly = jones(n)
    moments = [sum(c*i**h for i, c in poly.items()) for h in range(5)]
    assert moments[:3] == [1, 0, -12*n]
    assert moments[4] - 3*moments[2]**2 == -216*n**3-108*n**2-384*n
    if n % 2 == 0:
        assert sum(c*(-1)**abs(i) for i, c in poly.items()) == 1
print("Even cumulants checked for -5 <= n <= 5.")

def coefficients(B, A):
    """Taylor coefficients of the log after factoring the simple zero."""
    def log_deriv(c):
        h = [Fraction(0)] * 5
        for j in range(1,5):
            h[j] = c[j] - sum(Fraction(i,j)*h[i]*c[j-i] for i in range(1,j))
        return [v*factorial(i) for i,v in enumerate(h)]
    N = [Fraction((B+1)**k+(A+1)**k-(B+A)**k, 2*factorial(k)) for k in range(1,6)]
    D = [Fraction(2**(k-1), factorial(k)) for k in range(1,6)]
    assert N[0] == D[0] == 1
    return [x-y for x,y in zip(log_deriv(N), log_deriv(D))]

denominator = 12*240**4
for r in (7, 11, 13, 17, 19):
    B, M = r-2, 20
    # Small arithmetic checks. No requirement on the lower bound for p here.
    p = (r+1)//2
    step = 216*denominator*B*M*M*p*p
    A = 1 + step*((-pow(step, -1, r)) % r)
    assert A % r == 0 and (A-1) % step == 0
    n0 = r*M*p
    w = coefficients(B,A)
    K = w[2]*r**2 / (12*n0)
    H = (w[4]-32*w[2])/(108*M**2*p**2)
    assert K % 2 == H % 2 == 0
    k = int(K)
    nums = {1: max(k,0), -1:max(-k,0), -2:0}
    diff = int(H) - sum(v*(i*i+2*n0*i**3) for i,v in nums.items())
    triples = max(0, (-diff+12*n0-7)//(12*n0-6))
    pairs = (diff+triples*(12*n0-6))//2
    assert pairs >= 0 and triples >= 0
    nums[1] += 2*triples+pairs
    nums[-1] += pairs
    nums[-2] += triples
    assert r**2*w[2] == 12*sum(v*n0*i for i,v in nums.items())
    assert r**2*w[4] == sum(v*(384*n0*i+108*(n0*i)**2+216*(n0*i)**3) for i,v in nums.items())
print("Five exact checks of the jet cancellation arithmetic.")
