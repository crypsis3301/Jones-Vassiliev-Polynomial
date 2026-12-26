"""Independent finite checks for FOUR.md and INSERTIONS.md (Python 3.10+).

Run python3 -B exploration/v3/check_independent.py from the project root.
The only input file is jet9.json. Compute in the full Temperley--Lieb
diagram basis with integer Taylor coefficients in u = x - 1, x = A**-2.
No Burau, link-state or synthesis code is used.
"""
from collections import Counter
from functools import cache
from itertools import product
import json
from math import comb, gcd
from pathlib import Path


def check(condition, what):
    if not condition:
        raise ArithmeticError(what)


def inverse(word):
    return [-g for g in word[::-1]]


def comm(a, b):
    return a + b + inverse(a) + inverse(b)


def identity(n):
    # Output points 0,...,n-1 and input points n,...,2n-1.
    return tuple(range(n, 2*n)) + tuple(range(n))


@cache
def smooth(m, i):
    """Append e_(i+1). None means a loop and no diagram change."""
    a, b = m[i:i+2]
    if a == i+1:
        return None
    out = list(m)
    out[a], out[b], out[i], out[i+1] = b, a, i+1, i
    return tuple(out)


def shift(a, positive):
    """Multiply a by 1+u or its inverse, preserving truncation."""
    if positive:
        return [a[0]] + [a[i]+a[i-1] for i in range(1, len(a))]
    out = [a[0]]
    for c in a[1:]:
        out.append(c-out[-1])
    return out


def append(state, word):
    """Multiply by consecutive normalized crossings 1 + x**sign e_i."""
    for g in word:
        nxt = {}
        for diagram, a in state.items():
            b = shift(a, g > 0)
            other = smooth(diagram, abs(g)-1)
            if other is None:
                # 1 + x**sign * (-x - x**-1) = -x**(2*sign)
                terms = [(diagram, [-v for v in shift(b, g > 0)])]
            else:
                terms = [(diagram, a), (other, b)]
            for m, coefficients in terms:
                row = nxt.setdefault(m, [0]*len(a))
                for i, value in enumerate(coefficients):
                    row[i] += value
        state = nxt
    return state


def evaluate(n, word, degree):
    return append({identity(n): [1]+[0]*degree}, word)


@cache
def loops(m):
    """Count circles after identifying corresponding inputs and outputs."""
    n = len(m)//2
    left = set(range(2*n))
    count = 0
    while left:
        i = min(left)
        count += 1
        while i in left:
            left.remove(i)
            left.remove(m[i])
            i = (m[i]+n) % (2*n)
    return count


def trace(state):
    out = [0]*len(next(iter(state.values())))
    for m, a in state.items():
        for _ in range(loops(m)-1):
            a = [-p-r for p, r in zip(shift(a, True), shift(a, False))]
        for i, v in enumerate(a):
            out[i] += v
    return out


def leading(n, word, degree, extra=0):
    """Check the lower terms of rho(word)-1 on every diagram."""
    state = evaluate(n, word, degree+extra)
    state[identity(n)][0] -= 1
    check(all(not any(a[:degree]) for a in state.values()), "lower terms")
    return {m: a[degree:] for m, a in state.items() if any(a)}


def nested(seq):
    bands = ([1, 1], [2, 1, 1, -2], [3, 2, 1, 1, -2, -3])
    word = bands[seq[0]]
    for j in seq[1:]:
        word = comm(word, bands[j])
    return word


def mod_four(seq):
    """Expand all signed monomials of the transposition commutator."""
    terms = Counter()
    for sides in product((0, 1), repeat=len(seq)-1):
        letters = [seq[0]]
        for left, letter in zip(sides, seq[1:]):
            letters.insert(0 if left else len(letters), letter)
        labels = list(range(4))
        for j in letters:
            labels[0], labels[j+1] = labels[j+1], labels[0]
        terms["".join(map(str, labels))] += (-1)**sum(sides)
    return {p: v % 4 for p, v in terms.items() if v % 4}


def four():
    closer = [1, 2, -3]
    path = list(map(int, "012102020"))
    expected = {"0213": 2, "1230": 3, "1302": 1, "2031": 1, "2103": 2, "3012": 3}
    check(mod_four(path[:7]) == mod_four(path) == expected, "S4 cycle")

    def step(seq, word, target):
        d = len(seq)
        top = leading(4, word, d)
        # The writhe correction after normalization is -x. At u=0 it is -1.
        # The leading coefficient in u gains a factor 2**d since q=x**2.
        check(-trace(append(top, closer))[0] == target * 2**d, ("step", seq))

    for d, target in enumerate((3, -6, 6, -6, -6, 6, 6, -18), 2):
        step(path[:d], nested(path[:d]), target)
    data = json.loads(Path(__file__).with_name("jet9.json").read_text())
    check(data["closer"] == closer, "closer")
    braid = closer.copy()
    for row in data["right_factors"]:
        seq = row["commutator"]
        word = nested(seq)
        step(seq, word, row["step"])
        z = row["power"]
        braid.extend((word if z > 0 else inverse(word))*abs(z))
    check(len(braid) == 61107 and sum(1 if g > 0 else -1 for g in braid) == 1,
          "degree-nine length and writhe")
    target = data["coefficients"]
    check(target == [1]+[0]*8+[6], "degree-nine target")
    # Substitute q-1=2u+u**2 in the target, including all lower orders.
    want = [sum(comb(i, k-i)*2**(2*i-k)*target[i] for i in range((k+1)//2, k+1))
            for k in range(10)]
    got = [-c for c in shift(trace(evaluate(4, braid, 9)), True)]
    check(got == want, "degree-nine full closure")
    print("Four strands: S4 residues, signed steps and 61,107-letter closure verified.")


def inputs():
    # Literal braid data of compatibility.words(), included to keep this standalone.
    a = [-1, 2, 1, 3, -2, -3] * 4
    b = [2,2,1,-2,-2,-3,-3,2,-1,-1,-1,-2,3,-2,1,2,2,-3,-3,-1,-2,-2,
         1,-2,-2,1,3,-2,3,2,2,2,1,-2,3,-2,1,-2,-2,1,3,3,2,-3]
    alpha = ('1213221313222131221312213131232112322131232213132221312213'
             '1222131232213123221312321131313221312213122213221313212131'
             '3212131232113221332213322131232113212131321213132213222131')
    c = inverse([1,2,3,1,2,1])*29 + list(map(int, alpha))
    w = comm(comm(comm(a, [1, -3]), b), c + [-s for s in c])
    x = [-3,2,1,1,2,4,4,4,3,2]
    y = [-4,3,2,-1,-1,2,1,1,2,2,1,4,4,4,4,4]
    half = x + inverse(y) + [4,3,2,1,1,2,3,4] + y + inverse(x)
    return w, comm([4], half)


def matchings(left):
    if not left:
        yield []
        return
    i = min(left)
    for j in sorted(left-{i}):
        for tail in matchings(left-{i, j}):
            yield [(i, j)] + tail


def permutation(order):
    base = list(range(5))
    word = []
    for j, g in enumerate(order):
        i = base.index(g)
        while j < i:
            base[i], base[i-1] = base[i-1], base[i]
            word.append(i)
            i -= 1
    return word


def exterior(edges):
    top, bottom, through = [], [], []
    matching = [None]*10
    for i, j in edges:
        matching[j], matching[i] = i, j
        if j < 5:
            top.extend((i, j))
        elif i >= 5:
            bottom.extend((i-5, j-5))
        else:
            through.append((i, j-5))
    caps = len(top)//2
    for i, j in through:
        top.append(i)
        bottom.append(j)
    return permutation(top), caps, inverse(permutation(bottom)), loops(tuple(matching)) == 1


def pair(top, reference):
    """Attach the representative, including each factor R_(2i+1) - 1."""
    a, caps, b, knot = reference
    state = append(top, a)
    for i in range(caps):
        nxt = append(state, [2*i+1])
        for m, (p, r) in state.items():
            row = nxt.setdefault(m, [0, 0])
            row[0] -= p
            row[1] -= r
        state = nxt
    return caps, knot, *trace(append(state, b))


def five():
    w, z = inputs()
    refs = [exterior(e) for e in matchings(set(range(10)))]
    check(len(refs) == 945 and sum(e[-1] for e in refs) == 384, "matching count")
    cases = [
        ("Z", z, 3, 72, [(24, 8, {24: 16}), (240, 112, {12: 40, 24: 64, 36: 24}),
                         (120, 88, {36: 32})]),
        ("D", comm(w, z), 10, 276480, [(24, 22, {138240: 2}), (240, 234, {46080: 6}),
                                      (120, 118, {138240: 2})]),
    ]
    for name, word, d, modulus, expected in cases:
        top = leading(5, word, d, 1)
        check(all(sum(i >= 5 for i in m[:5]) == 1 for m in top), "one through strand")
        rows = [pair(top, ref) for ref in refs]
        check(gcd(*(p for _, _, p, _ in rows)) == modulus*2**d, (name, "modulus"))
        for k, (total, first, want) in enumerate(expected):
            row = [(p, r) for caps, knot, p, r in rows if knot and caps == k]
            check(len(row) == total and sum(p != 0 for p, _ in row) == first,
                  (name, k, "counts"))
            residues = Counter()
            for p, r in row:
                if not p:
                    # When the degree-d term is zero, only the leading
                    # 2**(d+1) of (q-1)**(d+1) enters this conversion.
                    v, rem = divmod(r, 2**(d+1))
                    check(rem == 0, "integral next coefficient")
                    residues[min(v % modulus, -v % modulus)] += 1
            check(residues == want, (name, k, "residues", residues))
        print(f"{name}: degree {d}, modulus {modulus}, all 945 pairings and residues verified.")


if __name__ == "__main__":
    four()
    five()
