"""Check (1) in pattern-review.md on the five-crossing tangle S.

All calculations are over Z[x]/(x^(j+1)), x=A-1.  The horizontal join
is evaluated between (+...+,-...-) below and (-...-,+...+) above.
Bending the upper left and lower right endpoints to rotate the diagram
makes these precisely the all-plus boundary conditions. The exterior
cap and cup factors cancel in pairs. No blackboard framing adjustment
is needed to test (1) on the raw returning tangle.
"""

from collections import defaultdict
from itertools import product
from math import factorial


def shift_polynomial(poly, power, sign=1):
    """Multiply by sign*A^power with A=1+x, including negative power."""
    out = [0] * len(poly)
    choose = sign
    for k in range(len(poly)):
        for r in range(len(poly)-k):
            out[r+k] += choose*poly[r]
        choose = choose*(power-k)//(k+1)
    return tuple(out)


def add(poly, other):
    return tuple(a+b for a, b in zip(poly, other))


def braid_generator(vector, index, sign, zero):
    out = defaultdict(lambda: zero)
    for word, value in vector.items():
        pair = word[index:index+2]
        out[word] = add(out[word], shift_polynomial(value, sign))
        if pair[0] != pair[1]:
            swapped = word[:index] + pair[::-1] + word[index+2:]
            out[swapped] = add(out[swapped], shift_polynomial(value, -sign))
            exponent = -sign + (2 if pair == '-+' else -2)
            out[word] = add(out[word], shift_polynomial(value, exponent, -1))
    return {word: p for word, p in out.items() if any(p)}


def evaluate(parallels):
    j = parallels
    zero = (0,)*(j+1)
    one = (1,) + (0,)*j
    vector = {}
    for labels in product('+-', repeat=j):
        left = ''.join(labels)
        right = left[::-1].translate(str.maketrans('+-', '-+'))
        word = '+'*j + left + right + '-'*j
        count = left.count('-')
        vector[word] = shift_polynomial(one, 2*count, (-1)**count)
    for offset, n in [(0, 2), (2*j, -3)]:
        for _ in range(abs(n)):
            for r in range(j):
                for i in range(j-1, -1, -1):
                    vector = braid_generator(vector, offset+r+i, 1 if n > 0 else -1, zero)
    out = zero
    for word, value in vector.items():
        if word[:j] != '-'*j or word[3*j:] != '+'*j:
            continue
        left = word[j:2*j]
        right = word[2*j:3*j]
        if any(a == b for a, b in zip(left, right[::-1])):
            continue
        count = left.count('+')
        out = add(out, shift_polynomial(value, -2*count, (-1)**count))
    return out


if __name__ == '__main__':
    for j in range(1, 5):
        values = evaluate(j)
        print(j, values)
        assert values == (0,)*j + (factorial(j)*4**j,)
