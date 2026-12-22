#!/usr/bin/env python3
"""Checks for the non-reconstruction examples in the single-layer note.

Python 3.10+, standard library only. All crossing labels start at zero.
A sign is the exponent of the indicated positive braid generator. The bracket
calculation is independent of both the signed graph and the Jones cut formula.
Every constructed baseline is an unknot. No candidate counterexample to Jones
unknot detection is assumed or produced here.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import comb

SIGNS = (-1, 1)
BLOCKS = tuple((x, y, z, -x, -y, -z) for x, y, z in product(SIGNS, repeat=3)
               if x == -z or x == y == z)


def require(ok, *info):
    if not ok:
        raise AssertionError(info)


def sign_tuple(word):
    require(set(word) <= set("+-"), "invalid sign")
    return tuple(1 if c == "+" else -1 for c in word)


def gauss(n):
    """Trace the closed three-braid (12)^(n/2), ignoring overpasses."""
    lanes = [0, 1, 2]
    paths = [[], [], []]
    for i in range(n):
        left = i % 2
        right = left + 1
        paths[lanes[left]].append(i)
        paths[lanes[right]].append(i)
        lanes[left], lanes[right] = lanes[right], lanes[left]
    j, visits = 0, []
    for _ in range(3):
        visits.extend(paths[j])
        j = lanes.index(j)
    require(j == 0 and Counter(visits) == Counter({i: 2 for i in range(n)}),
            "closure is not one circuit", n)
    return visits


def graph(n):
    """Interlace labels if exactly one visit to one lies between the other's visits."""
    word = gauss(n)
    rows = []
    for i in range(n):
        p = word.index(i)
        q = word.index(i, p + 1)
        rows.append({j for j, count in Counter(word[p + 1:q]).items() if count == 1})
    return rows


def check_cycle_power(r):
    n, t = 6*r + 2, 2*r + 1
    relabelled = [t*i % n for i in gauss(n)]
    require(relabelled == [x for j in range(n) for x in (j, (j+t) % n)],
            "cyclic word", n)
    complements = [set() for _ in range(n)]
    for i, row in enumerate(graph(n)):
        a = t*i % n
        neighbors = {t*b % n for b in row}
        require(neighbors == {(a+d) % n for d in range(-2*r, 2*r+1) if d},
                "cycle power", n, i)
        complements[a] = set(range(n)) - neighbors - {a}
    for a in range(n):
        counts = {b: len(complements[a] & complements[b]) for b in range(n) if b != a}
        require({b for b, x in counts.items() if x == max(counts.values())}
                == {(a-1) % n, (a+1) % n}, "cycle not recovered", n, a)


def check_blocks():
    """Evaluate the braid action on the three generators of a free group."""
    def inverse(w):
        return tuple(-x for x in w[::-1])

    def reduced(word):
        stack = []
        for x in word:
            if stack and x == -stack[-1]:
                stack.pop()
            else:
                stack.append(x)
        return tuple(stack)

    identity = [(1,), (2,), (3,)]
    for signs in BLOCKS:
        images = identity.copy()
        for pos, sign in enumerate(signs):
            i = pos % 2
            u, v = images[i:i+2]
            if sign == 1:
                images[i:i+2] = [reduced(u + v + inverse(u)), u]
            else:
                images[i:i+2] = [v, reduced(inverse(v) + u + v)]
        require(images == identity, "nontrivial block", signs)
    require(len(BLOCKS) == 6, "block count")


@lru_cache(maxsize=None)
def states(n):
    """All unweighted grid resolutions. A set bit joins the two top endpoints."""
    result = []
    for mask in range(1 << n):
        parent = list(range(3*n))

        def root(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def join(a, b):
            parent[root(a)] = root(b)

        for i in range(n):
            top, bottom = 3*i, (3*i + 3) % (3*n)
            left = i % 2
            if mask >> i & 1:
                join(top + left, top + left + 1)
                join(bottom + left, bottom + left + 1)
                join(top + 2*(1-left), bottom + 2*(1-left))
            else:
                for j in range(3):
                    join(top + j, bottom + j)
        d = len({root(x) for x in range(3*n)}) - 1
        # delta^d, delta=-A^2-A^-2
        result.append((mask, tuple((2*d-4*i, (-1)**d * comb(d, i))
                                   for i in range(d+1))))
    return result


@lru_cache(maxsize=None)
def jones(signs):
    """Direct Kauffman bracket, writhe normalized, q=A^-4, unknot=1."""
    w = sum(signs)
    polynomial = Counter()
    for mask, terms in states(len(signs)):
        weight = sum(s if not mask >> i & 1 else -s for i, s in enumerate(signs))
        for shift, coefficient in terms:
            exponent = weight - 3*w + shift
            require(exponent % 4 == 0, "fractional exponent", exponent)
            polynomial[-exponent // 4] += (-1)**(w % 2) * coefficient
    return {e: c for e, c in polynomial.items() if c}


def direct_u2(signs):
    twice = sum(c*e**2 for e, c in jones(signs).items())
    require(twice % 2 == 0, "nonintegral quadratic coefficient")
    return twice // 2


@lru_cache(maxsize=None)
def layer(signs):
    n = len(signs)
    rows = graph(n)
    require(jones(signs) == {0: 1}, "nonunit center", signs)
    answers = []
    for indices in combinations(range(n), (n-1)//2):
        S = set(indices)
        switched = tuple(-s if i in S else s for i, s in enumerate(signs))
        cut = sum(signs[i]*signs[j] for i in S for j in rows[i] - S)
        u2 = direct_u2(switched)
        require(2*u2 == 3*cut, "cut formula", signs, indices)
        answers.append(u2)
    return tuple(answers)


def canonical(signs):
    """Minimize under cycle automorphisms and global sign reversal."""
    n = len(signs)
    # On the original labels the reindexing i -> t*i just conjugates the
    # dihedral group to itself, since t is a unit modulo n.
    return min(tuple(s*signs[(start + step*j) % n] for j in range(n))
               for start in range(n) for s in SIGNS for step in SIGNS)


def signings(r):
    for blocks in product(BLOCKS, repeat=r):
        prefix = sum(blocks, ())
        for tail in product(SIGNS, repeat=2):
            yield prefix + tail


def check_examples():
    labels = ("---+++++", "--+++-++")
    expected = ((16, 0, 19, 2, 19), (18, 0, 18, 1, 19))
    for word, target, ss in zip(labels, expected, (1098, 1080)):
        s = sign_tuple(word)
        require(s in set(signings(1)) and sum(s) == 2, "example", word)
        values = layer(s)
        require((sum(values), sum(x*x for x in values)) == (-180, ss),
                "integer moments", word)
        hist = Counter(x % 5 for x in values)
        counts = tuple(hist[i] for i in range(5))
        require(counts == target, "histogram", word, counts)
        print("8-crossing unknot", word, "mod-five layer counts", counts,
              "integer sums", (sum(values), ss))
    profiles = {tuple(x % 5 for x in layer(s)) for s in signings(1)}
    require(len(profiles) == 12, "expected 12 distinct labelled profiles")
    print("8 crossings: checked all 24 centers and 24 x 56 switched brackets.")


def check_orbits():
    for r in range(1, 5):
        n = 6*r + 2
        orbits = Counter(canonical(s) for s in signings(r))
        require(sum(orbits.values()) == 4*6**r, "assignment count", n)
        require(max(orbits.values()) <= 4*n, "orbit size", n)
        require(n*len(orbits) >= 6**r, "orbit bound", n)
        print(f"{n:2d} crossings: {4*6**r} unknot assignments, "
              f"{len(orbits)} orbits modulo relabelling and reversal.")


if __name__ == "__main__":
    check_blocks()
    for r in range(1, 21):
        check_cycle_power(r)
    print("Six braid actions and 20 cyclic interlacement graphs checked.")
    check_examples()
    check_orbits()
