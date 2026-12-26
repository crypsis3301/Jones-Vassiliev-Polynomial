"""Exact Laurent checks for exact.md. Python 3, no dependencies."""

from collections import defaultdict
from itertools import product


def add(*terms):
    out = defaultdict(int)
    for term in terms:
        for k, c in term.items():
            out[k] += c
    return {k: c for k, c in out.items() if c}


def mul(*terms):
    out = {0: 1}
    for term in terms:
        out = add(*({i + j: a * b} for (i, a), (j, b)
                    in product(out.items(), term.items())))
    return out


def bar(f):
    return {-k: a for k, a in f.items()}


def minus(f):
    return {k: -a for k, a in f.items()}


def y(k):
    return {2*k: (-1 if k % 2 else 1)}


one = y(0)
d = {1: 1, -1: 1}
D = mul(d, d)
Dminus = add(D, minus(one))
G = [[D if i == j else one if (i < 2) == (j < 2) else d
      for i in range(5)] for j in range(5)]
u = [one, {}, {}, {}, {}]
v = [{}, one, {}, {}, {}]


def form(left, right):
    return add(*(mul(bar(left[i]), G[i][j], right[j])
                 for i in range(5) for j in range(5)))


def difference(k):
    return add(one, minus(y(k)))


t = mul(difference(2), difference(3))
a = mul({-1: -1}, add(*(y(k) for k in range(6))))
b = mul({-1: 1}, y(1), add(one, y(1)), difference(3))
p = [t, add(t, minus(difference(6))), a, b, b]
assert form(u, p) == {}
assert form(v, p) == mul(Dminus, minus(difference(6)))
assert form(p, p) == mul(Dminus, difference(6), bar(difference(6)))

for n in [1, 2, 3, 7, 19]:
    series = add(*(y(6*k) for k in range(n)))
    w = [add(z, mul(series, f)) for z, f in zip(v, p)]
    assert form(u, w) == one
    assert form(w, w) == D
    assert [sum(f.values()) for f in w] == [0, 1, 0, 0, 0]
    assert sum(k*c for k, c in w[0].items()) == -8*n
    print('verified n =', n, 'derivative =', -8*n)

# The 4 vectors in the augmentation kernel at d=1 are mutually
# orthogonal for the restriction of G'(1).
directions = [[1, -1, 0, 0, 0], [0, 0, 1, -1, 0],
              [0, 0, 1, 1, -2], [3, 3, -2, -2, -2]]
Gp = [[2 if i == j else int((i < 2) != (j < 2))
       for i in range(5)] for j in range(5)]
derivative = [[sum(s[i]*Gp[i][j]*z[j] for i in range(5)
                   for j in range(5)) for z in directions] for s in directions]
assert derivative == [[4, 0, 0, 0], [0, 4, 0, 0],
                      [0, 0, 12, 0], [0, 0, 0, -12]]
print('verified derivative restriction', derivative)
