"""Cross-check joint12check using integer pairs and Fox differences.

Run python3 -IB cj12exact.py. Only the braid words and the original values
being tested are taken from joint12check. The determinant below uses the
action on adjacent color differences and a division-free subset expansion.
"""
from itertools import product
from pathlib import Path
import runpy

candidate = runpy.run_path(str(Path(__file__).with_name("joint12check.py")))


def fox_determinant(word, n):
    # Quotient colors by constants. For (a,b)->(b,2b-a), both colors
    # increase by (b-a). Inverse transport subtracts the same amount.
    d = n - 1
    rows = [[int(r == c) for c in range(d)] for r in range(d)]
    for letter in reversed(word):
        i = abs(letter) - 1
        sign = 1 if letter > 0 else -1
        for j, scalar in ((i - 1, sign), (i + 1, -sign)):
            if 0 <= j < d:
                rows[j] = [x + scalar * y for x, y in zip(rows[j], rows[i])]
    totals = {0: 1}
    for r in range(d):
        new = {}
        for mask, value in totals.items():
            for c in range(d):
                bit = 1 << c
                if mask & bit:
                    continue
                parity = (mask >> (c + 1)).bit_count() % 2
                entry = (int(r == c) - rows[r][c]) * (-1)**parity
                if entry:
                    new[mask | bit] = new.get(mask | bit, 0) + entry * value
        totals = new
    return totals.get((1 << d) - 1, 0)


def root_bracket(word, n):
    # Root-of-unity TL calculation by multiplying at the top, from the
    # last crossing to the first. All Gaussian integers are pairs of ints.
    straight = tuple(range(n, 2*n)) + tuple(range(n))
    states = {straight: (1, 0)}
    peak = 1
    for letter in reversed(word):
        i = abs(letter) - 1
        sign = 1 if letter > 0 else -1
        temp = states.copy()
        for mate, (re, im) in states.items():
            left, right = mate[i:i+2]
            if left == i + 1:
                continue
            image = list(mate)
            image[left], image[right] = right, left
            image[i], image[i+1] = i + 1, i
            image = tuple(image)
            x, y = temp.get(image, (0, 0))
            x, y = x + sign*im, y - sign*re
            peak = max(peak, abs(x), abs(y))
            if x or y:
                temp[image] = (x, y)
            else:
                temp.pop(image, None)
        states = temp
    a = b = 0
    for mate, (re, im) in states.items():
        vertex = 0
        for step in range(1, n + 1):
            vertex = straight[mate[vertex]]
            if vertex == 0:
                break
        if step == n:
            a, b = a + re, b + im
    assert b == 0
    return a * (-1)**((n-1)//2), peak


def compare(word, n):
    signed = fox_determinant(word, n)
    actual, peak = root_bracket(word, n)
    assert signed == actual == candidate["D"](word, n - 1)
    return peak


def main():
    total = peak = 0
    for n, length in [(3, 5), (5, 4)]:
        alphabet = [i for i in range(1 - n, n) if i]
        for word in product(alphabet, repeat=length):
            peak = max(peak, compare(word, n))
            total += 1
    word = candidate["shortened"](candidate["construction"](2, [])[1])
    for j in range(len(word) + 1):
        peak = max(peak, compare(word[:j] + word[j+1:], 7))
        total += 1
    print(total, "integer TL and Fox comparisons, peak intermediate entry", peak)
    for k, old, b, prime in [(12, [], 1, False), (3, [], 1, True),
                              (3, [1, -2, 1, -2], 3, True),
                              (3, [1, 2, -3, -4], 5, True)]:
        n = b + 6
        if prime:
            word = candidate["prime_word"](k, b, old)
        else:
            word = candidate["shortened"](candidate["construction"](k, old)[1])
        signed = fox_determinant(word, n)
        assert signed == fox_determinant(old, b)
        values = []
        for j, letter in enumerate(word):
            left, right = word[:j], word[j+1:]
            deletion = fox_determinant(left + right, n)
            switch = fox_determinant(left + [-letter] + right, n)
            assert signed + switch == 2*deletion
            values.append((abs(deletion), abs(deletion-signed), abs(switch)))
        minima = tuple(map(min, zip(*values)))
        print(n, "strands,", len(word), "letters, minima", minima)
        if k == 12:
            assert minima == (627337152, 627337153, 1254674305)


if __name__ == "__main__":
    main()
