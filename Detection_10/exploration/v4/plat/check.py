"""Exact integer Laurent checks for the six-end vector. No dependencies."""

from collections import defaultdict
from itertools import product


def polynomial(*coeffs):
    return {i: c for i, c in enumerate(coeffs) if c}


def add(*args):
    result = defaultdict(int)
    for p in args:
        for k, v in p.items():
            result[k] += v
    return {i: c for i, c in result.items() if c}


def neg(p):
    return {i: -c for i, c in p.items()}


def times(*args):
    result = {0: 1}
    for p in args:
        result = add(*({i+j: a*b} for i, a in result.items()
                       for j, b in p.items()))
    return result


def bar(p):
    return {-i: c for i, c in p.items()}


def quotient(p, q):
    """Divide a Laurent polynomial by a monic one and check zero remainder."""
    r = {}
    lower = min(p, default=0) - min(q)
    assert q[max(q)] == 1
    while p:
        k = max(p) - max(q)
        assert k >= lower
        r[k] = p[max(p)]
        p = add(p, neg(times({k: r[k]}, q)))
    return r


def evaluate(p, t):
    assert not p or min(p) >= 0
    return sum(c * t**i for i, c in p.items())


def in_x(p):
    return {2*i: c for i, c in p.items()}


def transpose_star(matrix):
    return [[bar(p) for p in row] for row in zip(*matrix)]


def matmul(left, right):
    return [[add(*(times(p, q) for p, q in zip(row, col)))
             for col in zip(*right)] for row in left]


one, zero = {0: 1}, {}
h = polynomial(1, -3, 3, 0, -3, 3)
f = polynomial(0, 0, 1, -2, 2, 0, -1, 2, -1)
g = polynomial(-1, 4, -6, 4, 1, -4, 3, -1)
a = polynomial(0, 3, -12, 24, -30, 24, -12, 3)
L = {-1: 1, 1: 1}
assert times(polynomial(1, 1), g) == add(f, neg(h))
assert times(add(L, {0: 2}), a) == add(one, h, h, neg(f), neg(f), neg(f))
assert add(times(L, h, bar(h)), times({0: 3}, f, bar(f))) == add(L, {0: 3})

v = [zero, one, zero, zero, zero]
u = [one, zero, zero, zero, zero]
target = [a, h, g, g, g]
assert [evaluate(p, 1) for p in target] == [0, 1, 0, 0, 0]
assert [evaluate(p, 2) % 11 for p in target] == [10, 0, 0, 0, 0]
print("Laurent identities and the obstruction modulo 11 pass")

# Change variables from t to x and return to the ordinary matching basis.
I = range(5)
z = times({1: 1}, in_x(g))
w = [in_x(a), in_x(h), z, z, z]
d = L
D = times(d, d)
G = [[D if i == j else d if (i < 2) != (j < 2) else one
      for j in I] for i in I]
column = [[p] for p in w]
assert matmul(G, column)[0][0] == one
assert matmul(transpose_star(column), matmul(G, column)) == [[D]]
q = [[add(p, neg(r))] for p, r in zip(u, w)]
row = [quotient(p, add(D, neg(one))) for p in matmul(transpose_star(q), G)[0]]
R = [[add(one if i == j else zero, neg(times(q[i][0], row[j])))
      for j in I] for i in I]
M = [[r[1], r[0], *r[2:]] for r in R]
assert matmul(transpose_star(M), matmul(G, M)) == G
assert [r[1] for r in M] == w
for i, j in product(I, repeat=2):
    assert sum(M[i][j].values()) == (i == j)
    assert all(k % 2 == ((i < 2) != (j < 2)) for k in M[i][j])
print("The reflection product is an integral isometry with the stated column")


def move(vector, letter):
    """Use t coordinates (a,h,g1,g2,g3). Apply letters left to right."""
    k = "abcdefghijkl".index(letter)
    i = 2 + k % 3
    b = int(k % 6 >= 3)
    s = add(*(vector[j] for j in range(2, 5) if j != i))
    x = list(vector)
    if k < 6:
        x[b] = times({1: -1}, add(vector[b], s))
        x[i] = add(times({1: -1}, vector[i]), neg(vector[1-b]))
    else:
        x[b] = add(times({-1: -1}, vector[b]), neg(s))
        x[i] = times({-1: -1}, add(vector[i], vector[1-b]))
    return x


def apply_word(vector, word):
    for letter in word:
        vector = move(vector, letter)
    return vector


def check_congruence(left, right, modulus):
    # Laurent divisibility, including negative exponents.
    for p, q in zip(left, right):
        quotient(add(p, neg(q)), modulus)


for letter, inverse in zip("abcdef", "ghijkl"):
    for vector in (u, v, target):
        assert apply_word(vector, letter + inverse) == vector
        assert apply_word(vector, inverse + letter) == vector

tests = [
    (2, polynomial(1, 1), "gghhiigghhiigghhii", one),
    (4, polynomial(1, 0, 1), "aabbffaaeeaacc", {0: -1}),
    (6, polynomial(1, -1, 1), "", one),
]
for order, modulus, word, phase in tests:
    check_congruence(apply_word(target, word), [times(p, phase) for p in v], modulus)
    print(f"Order {order} passes with {len(word)} signed half twists")

check_congruence(apply_word(target, "gghhiidefgbijbdd"),
                 [zero, {0:-1}, zero, {0:3}, {0:-2}], polynomial(1, 1, 1))
print("The order-three reduction to (0,-1,0,3,-2) passes")

check_congruence(apply_word(target, "aabbcc"), [times(p, {6: 1}) for p in v],
                 polynomial(-1, 3, -3, 1))
print("Agreement with a braid through degree two at t=1 passes")

height = lambda x: sum(abs(c) for p in x for c in p.values())
assert height(target) == 193
assert height(apply_word(target, "gghhiig")) == 76
print("The seven-letter height reduction passes")
