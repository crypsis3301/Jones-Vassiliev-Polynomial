#!/usr/bin/env python3
"""Finite check for Proposition A of JVP_detection.tex (Python 3.10+).

At t=3/5, tabulate exact targets on the u_2=0 line and traverse all trimmed
words of at most --depth syllables with exponents +/-1, +/-2. The default
search covers -20 <= k_A <= 20. The equation fixes k_B without a cutoff.
The program tests the matrix step, not the geometric presentation lemma.
No packages, network access, files or knot tables are needed.
"""
from argparse import ArgumentParser
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm


def canonical(n, d):
    h = gcd(n, d)
    return n // h, d // h  # all input denominators are positive


def expected(e, word, s, r, a, b):
    """The trimmed words from the unit list in sections 4 and 5."""
    q = len(word)
    if not q:
        if e == 0:
            return a == b == 0
        if s == r:
            return {a, b} == {0, -s}
        return abs(a + b) == 1 and a - b == s
    if s == r or abs(word[0]) != 1 or any(j != word[0] for j in word):
        return False
    return a + b == word[0] * (q + 1) and a - b == e * s


def check(depth, bound):
    z = F(5, 3)
    c = -z / (z*z + z + 1)
    g = {1: (1 + z*z) / (z**3 - 1)}
    g[-1] = -z * g[1]
    targets = [defaultdict(set), defaultdict(set)]
    for e, s, r, a in product((0, 1), (-1, 1), (-1, 1), range(-bound, bound+1)):
        b = -s * (e + r*a)
        value = z**(2*(a+b)) * (1 + g[r]*(1-z**(-2*a)) + g[s]*(1-z**(-2*b)))
        targets[e][value.as_integer_ratio()].add((s, r, a, b))

    # Store <v_A,x>, <v_B,x> using a common positive denominator.
    # A^j fixes the first coordinate. Its action on the second is
    # z^(3j) times the second plus c*(1-z^(3j)) times the first.
    # B^j fixes the second coordinate instead.
    steps = []
    for j in (-2, -1, 1, 2):
        a = z**(3*j)
        b = c*(1-a)
        d = lcm(a.denominator, b.denominator)
        steps.append((j, int(d*a), int(d*b), d))

    hits = [0] * (depth+1)
    words = [0] * (depth+1)

    def visit(word, x, y, d):
        q = len(word)
        # Nonempty words are generated from the right, beginning at A.
        for e in ((0, 1) if q == 0 else ((q+1) % 2,)):
            words[q] += 1
            found = targets[e].get(canonical(x if e else y, d), ())
            for s, r, a, b in found:
                if not expected(e, word, s, r, a, b):
                    raise AssertionError((e, word, s, r, a, b))
                hits[q] += 1
        if q < depth:
            for j, u, v, scale in steps:
                if q % 2 == 0:
                    visit((j,) + word, scale*x, u*y+v*x, scale*d)
                else:
                    visit((j,) + word, u*x+v*y, scale*y, scale*d)

    visit((), c.numerator, c.denominator, c.denominator)
    # With ample winding range the complete list has twelve empty
    # presentations and four for each positive syllable count.
    if bound >= (depth+2)//2 and hits != [12] + [4]*depth:
        raise AssertionError(hits)
    print(f"Trimmed words with topology: {sum(words):,}")
    print(f"Parameter tuples covered: {sum(words)*4*(2*bound+1):,}")
    print(f"Matches at t=3/5 by syllable count: {hits}")
    print(f"All {sum(hits)} matches are on the unit list.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--depth", type=int, default=10)
    parser.add_argument("--bound", type=int, default=20)
    args = parser.parse_args()
    if args.depth < 0 or args.bound < 0:
        parser.error("Both bounds must be nonnegative.")
    check(args.depth, args.bound)

