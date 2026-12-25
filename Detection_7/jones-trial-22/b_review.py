"""Independent trace and Wirtinger checks for the two words in b.md."""
from collections import defaultdict
from fractions import Fraction
from itertools import product


def check_trace(word):
    # Use a two-state tensor representation of each TL generator. Store
    # the trace as integer coefficients indexed by powers of A.
    w = sum(1 if x > 0 else -1 for x in word)
    trace = defaultdict(int)
    for start in product((0, 1), repeat=4):
        states = {(start, 0): 1}
        for x in word:
            i, s = abs(x) - 1, 1 if x > 0 else -1
            tmp = defaultdict(int)
            for (bits, k), c in states.items():
                tmp[bits, k+s] += c
                a, b = bits[i:i+2]
                if a != b:
                    swap = bits[:i] + (b, a) + bits[i+2:]
                    tmp[swap, k-s] += c
                    tmp[bits, k-s+2*(b-a)] -= c
            states = {key:v for key,v in tmp.items() if v}
        for (bits, k), c in states.items():
            if bits == start:
                trace[k + 8 - 4*sum(bits)] += c
    # Compare unnormalized trace with delta*(-A^3)^w*P(A^-4).
    for i, c in enumerate([1,-2,2,-2,1,0,0,2,-2,2,-1], -6):
        for j in (-2, 2):
            trace[-4*i + 3*w + j] += c * (-1 if w % 2 else 1)
    assert not any(trace.values())
    return w


def crossings(word):
    # Follow the single component. At each underpass begin a new arc.
    events, positions = [], []
    pos = 0
    while pos not in positions:
        positions.append(pos)
        for j, x in enumerate(word):
            i = abs(x) - 1
            if pos in (i, i+1):
                over = (pos == i) == (x > 0)
                events.append((j, over))
                pos = 2*i + 1 - pos
    assert len(positions) == 4 and pos == 0
    arc = next(j for j, over in reversed(events) if not over)
    above, incoming = {}, {}
    for j, over in events:
        if over:
            above[j] = arc
        else:
            incoming[j], arc = arc, j
    return positions, [(incoming[j], above[j], j, x > 0)
                       for j, x in enumerate(word)]


def det(matrix):
    # Fraction-free elimination.
    n = len(matrix)
    last, sign = 1, 1
    for j in range(n-1):
        if not matrix[j][j]:
            row = next((i for i in range(j+1, n) if matrix[i][j]), None)
            if row is None:
                return 0
            matrix[row], matrix[j] = matrix[j], matrix[row]
            sign = -sign
        pivot = matrix[j][j]
        for i in range(j+1, n):
            for k in range(j+1, n):
                z = pivot * matrix[i][k] - matrix[i][j] * matrix[j][k]
                assert z % last == 0
                matrix[i][k] = z // last
        last = pivot
    return sign * matrix[-1][-1]


def minor(data, t):
    # Rows are t^s*incoming + (1-t^s)*over - outgoing.
    # Multiply each negative row by t so that every row is linear.
    sub = []
    for incoming, above, outgoing, positive in data[:-1]:
        r = [0] * len(data)
        a, b = (t, 1) if positive else (1, t)
        r[incoming] += a
        r[above] += b - a
        r[outgoing] -= b
        sub.append(r[:-1])
    return det(sub)


def check_alexander(word, is_left):
    positions, data = crossings(word)
    half_span = 5 if is_left else 0
    candidates = set(range(half_span, len(word)-half_span))
    sign = minor(data, 1)
    assert sign in (-1, 1)
    # Degree <= number of crossings - 1 on both sides after shifting.
    for t in range(1, len(word)+1):
        u = t + Fraction(1, t) - 2
        value = 1 - 8*u**2 - 14*u**3 - 7*u**4 - u**5 if is_left else 1
        actual = minor(data, t)
        candidates = {k for k in candidates if actual == sign * t**k * value}
    assert len(candidates) == 1 and abs(minor(data, -1)) == 1
    return positions, sign, candidates.pop()


for name, word in [
    ("L", [3,3,2,3,2,-1,-1,3,-2,-3,-3,2,-3,-2,-1,-2,3,3,2]),
    ("R", [-2,3,3,-2,-1,2,-1,-3,-3,-3,2,1,3]),
]:
    cycle, sign, power = check_alexander(word, name == "L")
    print(name, "cycle", cycle, "writhe", check_trace(word),
          "trace OK, Alexander minor multiplier", sign, "* t^", power)
