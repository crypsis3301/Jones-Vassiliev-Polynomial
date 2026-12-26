"""Exact finite checks in Notes 14A and 14B. Standard library only."""
from collections import Counter
from itertools import permutations
from math import isqrt, lcm


def multiply(p, q):
    result = Counter()
    for i, a in p.items():
        for j, b in q.items():
            result[i + j] += a * b
    return {i: a for i, a in result.items() if a}


def formal_sequence(n, first):
    # Construct D_n as a Laurent coefficient dictionary. Retain negative entries.
    result = Counter({0: 1})
    term = {0: 1}
    for j in range(1, n):
        term = multiply(term, {1: 1, 0: -1})
        term = multiply(term, {n: 1, -n: 1, j: -1, -j: -1})
        if j >= first:
            result.update(term)
    return {i: a for i, a in result.items() if a}


def reciprocal(n, first):
    # Independent product formula in the final Jensen estimate.
    result = Counter({n*n - 1: 1})
    term = {0: 1}
    for k in range(1, n):
        for index in (1, n - k, n + k):
            term = multiply(term, {0: 1, index: -1})
        if k >= first:
            shift = (n+1)*(n-1-k)
            result.update({i+shift: a for i, a in term.items()})
    return {i: a for i, a in result.items() if a}


def check_models():
    for first in range(2, 7):
        for n in range(1, 26):
            f = formal_sequence(n, first)
            assert sum(f.values()) == 1
            assert all(sum(i**p * a for i, a in f.items()) == 0
                       for p in range(1, 3 * first))
            if n <= first:
                assert f == {0: 1}
            else:
                assert (min(f), max(f)) == (-n*(n-1), n*n-1)
                assert f[max(f)] == 1 and abs(f[min(f)]) == 1
            assert reciprocal(n, first) == {n*n-1-i: a for i, a in f.items()}
            for j in range(1, first+1):
                for m in (n+j, n-j):
                    if m <= 0:
                        continue
                    grid = [0] * m
                    for i, a in f.items():
                        grid[i % m] += a
                    assert grid == [1]+[0]*(m-1)
    print("125 formal polynomials passed the endpoint, moment, grid and reciprocal checks.")


def compose(a, b):
    return tuple(a[i] for i in b)


identity = tuple(range(5))


def power(a, n):
    result = identity
    for _ in range(n):
        result = compose(a, result)
    return result


def check_trefoil():
    group = [p for p in permutations(identity)
             if sum(x > y for i, x in enumerate(p) for y in p[i+1:]) % 2 == 0]
    assert len(group) == 60
    orders = [next(i for i in range(1, 61) if power(g, i) == identity)
              for g in group]
    assert lcm(*orders) == 30
    x = (1, 2, 3, 4, 0)
    centralizer = {g for g in group if compose(g, x) == compose(x, g)}
    assert centralizer == {power(x, j) for j in range(5)}
    longitudes = Counter()
    for b in group:
        a = compose(x, b)
        if power(a, 2) == power(b, 3):
            longitudes[compose(power(a, 2), power(x, (-6) % 5))] += 1
    assert longitudes == {identity: 1, power(x, 4): 5}
    p = 521
    assert all(p % i for i in range(2, isqrt(p)+1))
    z = -5
    assert pow(z, 5, p) == 1
    assert (1+5*pow(z, 4, p)) % p == 0 and (1+5*z) % p == p-24
    print("The A5 trefoil check recovered six maps, the two longitude sums and exponent 30.")


def check_twists():
    for n in range(1, 33):
        for w in range(-16, 17):
            for j in range(w*(n-1) % 2, 64, 2):
                assert (j-w*w*(n-1)) % 2 == 0
                assert (j*(j+2)-w*w*(n*n-1)) % 4 == 0
    print("The sampled twist exponents and signs agree with the proof.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable the checks.")
    check_models()
    check_twists()
    check_trefoil()
