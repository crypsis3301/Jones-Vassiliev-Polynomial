"""Independently measure torsion in tensor powers via truncation modulo W^q."""
from itertools import product


def truncated_dimension(bars, n, q):
    # Vertex 0 is free, and pair 2j+1 -> 2j+2 has exponent bars[j].
    size = 1 + 2 * len(bars)
    dimension = q * size**n
    strides = [size**i for i in range(n)]
    pivots = {}
    for word in product(range(size), repeat=n):
        index = sum(v * s for v, s in zip(word, strides))
        image = 0
        for v, s in zip(word, strides):
            if v % 2 and bars[v // 2] < q:
                image ^= 1 << ((index + s) * q + bars[v // 2])
        # Truncate each summand before shifting, avoiding overflow into
        # the next vertex.
        mask = sum(1 << ((index + s + 1) * q - 1) for s in strides
                   if index + s < size**n)
        for _ in range(q):
            col = image
            while col:
                i = col.bit_length() - 1
                if i not in pivots:
                    pivots[i] = col
                    break
                col ^= pivots[i]
            image = (image & ~mask) << 1
    return dimension - 2 * len(pivots)


if __name__ == "__main__":
    tests = 0
    for bars in [(), (0,), (1,), (2, 1), (0, 2, 4), (3, 3, 5), (1,) * 8]:
        for n in range(1, 4):
            last = 0
            for q in range(1, max(bars, default=0) + 2):
                h = truncated_dimension(bars, n, q)
                assert h - last == (1 + 2 * sum(e >= q for e in bars))**n
                last = h
                tests += 1
    print(tests, "truncation checks passed")
