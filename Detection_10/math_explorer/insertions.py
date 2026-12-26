"""Five-strand local insertions. Exact jets and arbitrary exterior wirings.

Take x=A^-2, q=x^2, t=q-1. Conjugate the one-defect link module
on the left by diag(x^p) for p=PARITY. Each generator then has only
constant, q and q^-1 entries. All operations in this file are integral.
"""
from collections import Counter
from functools import lru_cache
from math import gcd
from .compatibility import words, comm, inverse, verify, burau_kernel


BASIS = ((0,3,2,5,4), (0,5,4,3,2), (2,1,0,5,4),
         (2,1,4,3,0), (4,3,2,1,0))
PARITY = (0,1,1,0,1)
EYE = tuple(int(i == j) for i in range(5) for j in range(5))
ZERO = (0,) * 25


def product(a, b):
    out = [0]*25
    for i, v in enumerate(a):
        if v:
            row, k = divmod(i, 5)
            for j in range(5):
                out[5*row+j] += v*b[5*k+j]
    return tuple(out)


def pair(a, b):
    """Trace of ab. Matrices always use row-major order."""
    return sum(a[i*5+j]*b[j*5+i] for i in range(5) for j in range(5))


def add(a, b, coefficient=1):
    return tuple(x+coefficient*y for x, y in zip(a, b))


@lru_cache(None)
def generator(letter):
    """Sparse rows of the generator as (column, sign, q exponent)."""
    i, sign = abs(letter), 1 if letter > 0 else -1
    if not 1 <= i <= 4:
        raise ValueError("B5 needs generator indices 1 to 4")
    rows = []
    for j, state in enumerate(BASIS):
        a, b = state[i-1:i+1]
        if a == i+1:
            rows.append(((j, -1, sign),))
            continue
        target = list(state)
        if a:
            target[a-1] = b
        if b:
            target[b-1] = a
        target[i-1:i+1] = [i+1, i]
        k = BASIS.index(tuple(target))
        power = sign + PARITY[j] - PARITY[k]
        verify(power in (0, 2*sign), "parity")
        rows.append(((j, 1, 0), (k, 1, power//2)))
    return tuple(rows)


def jets(word, degree):
    if degree < 0:
        raise ValueError("Taylor order must be nonnegative")
    coeff = [EYE]+[ZERO]*degree
    for letter in word:
        nxt = [[0]*25 for _ in coeff]
        for k, entries in enumerate(generator(letter)):
            for j, sign, power in entries:
                for a in range(0, 25, 5):
                    prev = 0
                    for r, mat in enumerate(coeff):
                        v = mat[a+k]
                        if power == -1:
                            # Solve (1+t)B=A recursively.
                            w = v-prev
                            prev = w
                        elif power == 1:
                            w, prev = v+prev, v
                        else:
                            w = v
                        nxt[r][a+j] += sign*w
        coeff = nxt
    return tuple(map(tuple, coeff))


def wirings(ends=tuple(range(10))):
    """Each perfect matching once, including those closing to links."""
    if not ends:
        yield ()
        return
    for j in range(1, len(ends)):
        for tail in wirings(ends[1:j]+ends[j+1:]):
            yield ((ends[0], ends[j]),)+tail


def is_knot(edges):
    mates = dict(edges)
    mates.update((b, a) for a, b in edges)
    point = 0
    for i in range(5):
        point = mates[(point+5) % 10]
        if point == 0:
            return i == 4
    raise ValueError("Invalid endpoint matching")


def permword(order):
    current = list(range(5))
    word = []
    for pos, target in enumerate(order):
        i = current.index(target)
        word.extend(range(i, pos, -1))
        current.insert(pos, current.pop(i))
    return word


def compose(left, right):
    a, b = left
    c, d = right
    return product(a, c), add(product(a, d), product(b, c))


@lru_cache(None)
def short_jet(word):
    return jets(word, 1)


def exterior(edges):
    """A reference realization up to a scalar unit, using x e_i = R_i-I."""
    upper, lower, through = [], [], []
    for a, b in edges:
        if b < 5:
            upper.extend([a,b])
        elif a >= 5:
            lower.extend([a-5,b-5])
        else:
            through.append((a,b-5))
    count = len(upper)
    for a, b in through:
        upper.append(a)
        lower.append(b)
    jet = short_jet(tuple(permword(upper)))
    for i in range(1, count+1, 2):
        a, b = short_jet((i,))
        jet = compose(jet, (add(a, EYE, -1), b))
    end = short_jet(tuple(inverse(permword(lower))))
    return count//2, compose(jet, end)


@lru_cache(None)
def table():
    return tuple((is_knot(edges), *exterior(edges)) for edges in wirings())


def analyze(j, k):
    """Return all finite certificate data for the two-coefficient obstruction."""
    modulus = gcd(*(pair(a,j) for _, _, (a, _) in table()))
    verify(modulus > 0, "nonzero leading ideal")
    counts = Counter()
    second = Counter()
    for knot, caps, (a, b) in table():
        if not knot:
            continue
        counts[caps, "total"] += 1
        if pair(a, j):
            counts[caps, "first"] += 1
        else:
            residue = (pair(a, k)+pair(b, j)) % modulus
            second[residue] += 1
    return dict(modulus=modulus,
                by_caps=[dict(caps=i, total=counts[i, "total"],
                              first=counts[i, "first"]) for i in range(3)],
                second_residues={str(r): n for r, n in sorted(second.items())},
                unresolved=second[0])


def linking(word):
    labels = list(range(5))
    crossings = Counter()
    for g in word:
        i = abs(g)-1
        crossings[tuple(sorted(labels[i:i+2]))] += 1 if g>0 else -1
        labels[i], labels[i+1] = labels[i+1], labels[i]
    verify(labels == list(range(5)), "purity")
    return {k: v for k, v in crossings.items() if v}


def run():
    w, z = words()
    verify(burau_kernel(z), "Z Burau kernel")
    verify(len(table()) == 945 and sum(row[0] for row in table()) == 384,
           "endpoint enumeration")
    out = dict(matchings=945, knot_matchings=384)
    for key, word, d in (("Z", z, 3), ("D", comm(w,z), 10)):
        verify(not linking(word), "signed pair crossings")
        matrices = jets(word, d+1)
        verify(matrices[0] == EYE and all(m == ZERO for m in matrices[1:d]),
               "first degree")
        j, k = matrices[-2:]
        result = analyze(j, k)
        verify(result["unresolved"] == 0, "exterior residue")
        out[key] = dict(length=len(word), order=d, J=j, K=k, **result)
    return out
