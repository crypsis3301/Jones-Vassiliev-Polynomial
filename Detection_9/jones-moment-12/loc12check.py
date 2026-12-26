"""Small exact checks for the four-strand construction in local.md."""

from itertools import permutations, product
from fractions import Fraction


def compose(p, q):
    return tuple(p[i] for i in q)


def exchange(i, j):
    x = list(range(4))
    x[i], x[j] = x[j], x[i]
    return tuple(x)


def trace(p):
    unseen = set(range(len(p)))
    result = 1
    while unseen:
        i = min(unseen)
        result *= 2
        while i in unseen:
            unseen.remove(i)
            i = p[i]
    return result


def rank(matrix):
    rows = {}
    for original in matrix:
        v = list(map(Fraction, original))
        for i in range(len(v)):
            if not v[i]:
                continue
            if i not in rows:
                rows[i] = [x / v[i] for x in v]
                break
            v = [a - v[i] * b for a, b in zip(v, rows[i])]
    return len(rows)


P = [p + (3,) for p in permutations(range(3))]
trans = [exchange(0, 1), exchange(1, 2), exchange(0, 2)]
active = P[1:] + [(s, t) for s in trans for t in
                   [tuple(range(4)), (1, 2, 0, 3), (2, 0, 1, 3)]]


def pairing(d, p):
    # The nine non-through diagrams are (P_s-I) P_t.
    if len(d) == 4:
        return trace(compose(d, p))
    s, t = d
    u = compose(t, p)
    return trace(compose(s, u)) - trace(u)


def evaluate(word, verbose=False):
    # choices 0,1,2 use identity, conjugation by s and commutator.
    c = (1, 2, 3, 0)
    basis = [[(1, c)]]
    for j in reversed(word):
        s = exchange(j - 1, j)
        basis = basis + [[(k, compose(s, compose(p, s))) for k, p in x]
                         for x in basis] + [
            [(k, compose(s, p)) for k, p in x] +
            [(-k, compose(p, s)) for k, p in x] for x in basis]
    vectors = [[sum(k * pairing(d, p) for k, p in x) for d in P] for x in basis]
    if rank(vectors) != 5:
        return False
    # Wrong matchings. A permutation phase suffices at absolute trace >2.
    # Otherwise put a single angle at pi/4 and the rest at 0 or pi/2.
    maximal = []
    for d in active:
        best = 0
        for x in basis:
            if len(x) == 1:
                z = sum(k * pairing(d, p) for k, p in x)
                best = max(best, 4 * z**2)
        for slot in range(len(word)):
            for bits in product((0, 1), repeat=len(word)):
                if bits[slot]:
                    continue
                base = sum(v * 3**i for i, v in enumerate(reversed(bits)))
                place = 3**(len(word) - 1 - slot)
                values = [sum(k * pairing(d, p) for k, p in basis[base + j * place])
                          for j in range(3)]
                best = max(best, (values[0] + values[1])**2 + values[2]**2)
        if best <= 16:
            return False
        maximal.append(best)
    if verbose:
        print('indices', word, 'trace rank', rank(vectors))
        print('trace rows', vectors)
        print('maximum 4 |Tr|^2 per wrong pairing', maximal)
    return True


if __name__ == '__main__':
    assert evaluate((3, 2), verbose=True)
