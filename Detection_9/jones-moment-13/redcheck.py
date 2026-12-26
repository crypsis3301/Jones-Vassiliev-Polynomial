"""Six-plat checks from the word, using integer smoothing and Fox matrices."""

from collections import defaultdict
from math import comb


def inverse(word):
    return [-letter for letter in word[::-1]]


U, W = [2, 2, 4, 4], [-3, -3]
G = U + W + inverse(U) + inverse(W)
D = [1, 2] * 3
E = [2, 4]
CAPS = (1, 0, 3, 2, 5, 4)
SIGNS = [1, -1, -1, 1, 1, -1]


def word_for(a):
    return G + (D if a >= 0 else inverse(D)) * abs(a) + inverse(G) + E


def components(first, second):
    """Circle count after gluing two matchings."""
    left = set(range(6))
    count = 0
    while left:
        count += 1
        start = x = min(left)
        while True:
            left.remove(x)
            left.remove(first[x])
            x = second[first[x]]
            if x == start:
                break
    return count


def topology(word):
    labels = list(range(6))
    writhe = 0
    for letter in word:
        i = abs(letter) - 1
        x, y = labels[i:i+2]
        writhe += (1 if letter > 0 else -1) * SIGNS[x] * SIGNS[y]
        labels[i:i+2] = y, x
    assert labels == [0, 2, 1, 4, 3, 5]
    bottom = [labels[CAPS[labels.index(k)]] for k in range(6)]
    assert all(SIGNS[k] == -SIGNS[bottom[k]] for k in range(6))
    assert components(CAPS, bottom) == 1
    return writhe


def turnback(matching, i):
    j = i + 1
    x, y = matching[i], matching[j]
    if x == j:
        return matching, True
    out = list(matching)
    out[x], out[y] = y, x
    out[i], out[j] = j, i
    return tuple(out), False


def jones(word, writhe):
    # Carry (current pairing, A degree) -> coefficient. Each new loop
    # contributes -A^2-A^(-2). No interpolation is used here.
    states = {(CAPS, 0): 1}
    for letter in word:
        sign = 1 if letter > 0 else -1
        i = abs(letter) - 1
        nxt = defaultdict(int)
        for (pair, d), coeff in states.items():
            if not coeff:
                continue
            nxt[pair, d + sign] += coeff
            changed, loop = turnback(pair, i)
            if loop:
                for shift in [-2, 2]:
                    nxt[changed, d - sign + shift] -= coeff
            else:
                nxt[changed, d - sign] += coeff
        states = nxt
    result = defaultdict(int)
    for (pair, d), coeff in states.items():
        circles = components(pair, CAPS) - 1
        for r in range(circles + 1):
            degree = d - 3*writhe + 4*r - 2*circles
            result[degree] += coeff * comb(circles, r) * (-1 if (circles+writhe) % 2 else 1)
    assert all(d % 4 == 0 for d in result if result[d])
    return {(-d)//4: b for d, b in result.items() if b}


def fox(word):
    columns = []
    for initial in range(3):
        row = [int(k//2 == initial) for k in range(6)]
        for letter in word:
            i = abs(letter) - 1
            x, y = row[i:i+2]
            row[i:i+2] = (2*x-y, x) if letter > 0 else (y, 2*y-x)
        columns.append([row[k]-row[k+1] for k in [0, 2, 4]])
    assert all(sum(column) == 0 for column in columns)
    assert all(sum(row) == 0 for row in zip(*columns))
    x, y = columns[:2]
    return abs(x[0]*y[1]-x[1]*y[0])


def primitive_twentieth_remainder(polynomial):
    # t^20=1. Then reduce by t^8-t^6+t^4-t^2+1.
    terms = [0]*20
    for d, b in polynomial.items():
        terms[d % 20] += b
    for d in range(19, 7, -1):
        for shift in range(2, 9, 2):
            terms[d-shift] -= (-1)**(shift//2) * terms[d]
        terms[d] = 0
    return terms[:8]


def main():
    values = {}
    for a in [-10, -1, 0, 1, 2, 10, 20, 30, 40, 50]:
        word = word_for(a)
        writhe = topology(word)
        assert writhe == 2 - 2*a
        polynomial = jones(word, writhe)
        values[a] = polynomial
        determinant = abs(sum(b if d % 2 == 0 else -b for d, b in polynomial.items()))
        assert determinant == fox(word) == (513 if a % 2 else 1)
        print(a, len(word), writhe, determinant, min(polynomial), max(polynomial))
    assert values[0] == {0: 1}
    knot = values[10]
    r = [knot[d] for d in range(-37, -18)]
    print("R", r)
    assert sum(b if i % 2 == 0 else -b for i, b in enumerate(r)) == 256
    for a, p in values.items():
        pred = defaultdict(int, {0: 1})
        for i, b in enumerate(r):
            pred[i-7-3*a] += b
            pred[i-7] -= b
        assert {d: b for d, b in pred.items() if b} == p
    print("mass", sum(map(abs, knot.values())), "constant", knot[0])
    assert sum(map(abs, knot.values())) == 3275
    assert max(knot)-min(knot) == 48
    moments = [sum(i**j * b for i, b in enumerate(r)) for j in range(6)]
    print("moments", moments)
    assert moments == [0, 0, 0, 0, 0, 480]
    remainder = primitive_twentieth_remainder(knot)
    assert remainder != [1] + [0]*7
    print("V mod Phi_20", remainder)
    for a in [10, 20, 30, 40, 50]:
        p = values[a]
        assert sum(map(abs, p.values())) == 3275
        assert 4*max(map(abs, p)) <= 720
        assert (primitive_twentieth_remainder(p) == [1] + [0]*7) == (a % 20 == 0)


if __name__ == "__main__":
    main()
