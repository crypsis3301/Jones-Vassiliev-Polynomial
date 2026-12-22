#!/usr/bin/env python3
"""Finite circle and sphere checks for the amplified agreement argument.

Run with Python 3.10+ in the directory of JVP_layer_check.py.
These checks do not test the 3-manifold argument or require a hypothetical
nontrivial knot with Jones polynomial one. The copies in the spacer tests
are genuine descending unknots, so that both ambient words can be realized.
"""
from itertools import combinations, product

from JVP_layer_check import check, edges, face_count, signed_edges


def pairings(labels):
    """All chord matchings in canonical first-use order, on numbered points."""
    if not labels:
        yield ()
        return
    for j in range(1, 2*labels):
        for rest in pairings(labels-1):
            tail = tuple(x+1 for x in rest)
            yield (0,) + tail[:j-1] + (0,) + tail[j-1:]


def chord_masks(word):
    """Subsets met by inserting one chord into two gaps of the given word."""
    partial = [0]
    for i in word:
        partial.append(partial[-1] ^ (1 << i))
    check(partial[-1] == 0)
    return {x ^ y for x, y in combinations(partial, 2)} | {0}


def check_independent():
    # A complement of a matching would require each of five 4-subsets.
    needed = {31 ^ (1 << i) for i in range(5)}
    total = independent = 0
    for word in pairings(5):
        total += 1
        if any(signed_edges(word, (1,)*5)):
            continue
        independent += 1
        check(not needed.issubset(chord_masks(word)), word)
    check((total, independent) == (945, 42))
    # Positive control, the complement of a matching between two cliques.
    word = tuple(j for i in range(5) for j in (i, i+5))
    word += tuple(j for i in range(5) for j in (i+5, i))
    data = signed_edges(word, (1,)*10)
    check(data == [int(j-i != 5) for i, j in edges(10)])
    print("Complement of matching: 945 pairings, all 42 independent families, "
          "and one positive control with two cliques.")


def check_clique():
    # Each matching chord encloses exactly one of the two occurrences of its
    # mate in the clique word 0123401234. Enumerate the choice of occurrence
    # and every order of the at most two new endpoints in a gap.
    count = 0
    for choices in product((0, 1), repeat=5):
        gaps = [[] for _ in range(10)]
        for i, side in enumerate(choices):
            p = i + 5*side
            gaps[p].append(i+5)
            gaps[(p+1) % 10].append(i+5)
        orders = [(g, g[::-1]) if len(g) == 2 else (g,) for g in gaps]
        for arrangement in product(*orders):
            word = tuple(t for p, g in enumerate(arrangement) for t in g+[p % 5])
            graph = dict(zip(edges(10), signed_edges(word, (1,)*10), strict=True))
            check(all(graph[i, j+5] == int(i == j)
                      for i in range(5) for j in range(5)), word)
            check(max(sum(v for e, v in graph.items() if i in e and min(e) >= 5)
                      for i in range(5, 10)) <= 2, word)
            new = tuple(i-5 for i in word if i >= 5)
            check(31 not in chord_masks(new), word)
            count += 1
    # Signs along a triangle rule out two or three clique families.
    for cliques in product((0, 1), repeat=3):
        feasible = any(all(h[i]*h[j] == (-1)**(cliques[i]*cliques[j])
                           for i, j in edges(3))
                       for h in product((-1, 1), repeat=3))
        check(feasible == (sum(cliques) <= 1), cliques)
    print(f"Matching: {count} placements about a clique, external chord "
          "bound and all eight clique patterns on a triangle.")


def spacer_words(r, split, left, moved):
    """Five odd cliques, two transversal chords, two occupied spacer pairs.

    Both strings of each pair run from p to q; the lower one is reversed
    in the Gauss word. Include a separate three-chord word inside copy 2,
    then move it next to p and move the second spacer across copy 2.
    """
    groups = [tuple(range(2+r*a, 2+r*(a+1))) for a in range(5)]
    start = 2+5*r
    first = tuple(range(start, start+left))
    second = tuple(range(start+left, start+left+moved))
    extra = tuple(range(start+left+moved, start+left+moved+3))*2
    n = start+left+moved+3

    def make(after):
        upper, lower = [], []
        for a, g in enumerate(groups):
            h = g*2
            up = h[:split]
            if a == 1 and not after:
                up = up[:1]+extra+up[1:]
            upper.extend(up)
            lower.extend(reversed(h[split:]))
            if a == 0:
                upper.extend(first)
                lower.extend(first)
            if a == (0 if after else 1):
                upper.extend(second)
                lower.extend(second)
        return ((0,) + (extra if after else ()) + (1,) + tuple(upper)
                + (1, 0) + tuple(reversed(lower)))

    # Explicit rotation certificates. Verify each by independent face walks.
    def rotation(word):
        return tuple((-1)**(word.index(i) + int(start <= i < n-3))
                     for i in range(n))

    original, result = make(False), make(True)
    check(original != result)
    signs = rotation(original)
    check(rotation(result) == signs)
    check(all(face_count(w, signs) == n+2 for w in (original, result)))
    before = signed_edges(original, signs)
    check(signed_edges(result, signs) == before)
    matrix = dict(zip(edges(n), before, strict=True))

    def entry(i, j):
        return matrix[tuple(sorted((i, j)))]

    for g in groups:
        check(tuple(signs[i] for i in g) == signs[2:2+r])
        check(all(entry(i, j) for i, j in combinations(g, 2)))
        check(any(entry(0, i) for i in g))
        for outside in (0, 1, *range(start, n)):
            check([entry(i, outside) for i in g] ==
                  [entry(i, outside) for i in groups[0]])
    for a, b in combinations(groups, 2):
        check(not any(entry(i, j) for i in a for j in b))
    for i in first+second:
        check({j for j in range(n) if j != i and entry(i, j)} == {0, 1})

    # The projected word on X, Y and the remaining letters has six runs
    # after the moves. Chord 0 has a visit in each remaining run.
    def runs(w):
        seq = []
        for i in w:
            t = 'X' if i in groups[1] else 'Y' if i in groups[2] else 'R'
            if not seq or seq[-1][0] != t:
                seq.append((t, []))
            seq[-1][1].append(i)
        seq[0][1].extend(seq.pop()[1])
        return ''.join(t for t, _ in seq), [v for t, v in seq if t == 'R']

    check(runs(original)[0] != 'RXYRYX')
    types, remainder = runs(result)
    check(types == 'RXYRYX' and all(0 in s for s in remainder))
    return n


def check_spacers():
    sizes = [spacer_words(r, split, a, b)
             for r in (3, 5, 7) for split in range(2, 2*r, 2)
             for a, b in product((2, 4), repeat=2)]
    print(f"Spacer moves: {len(sizes)} examples on {min(sizes)} to {max(sizes)} "
          "crossings. Both face counts, signed matrices, five copies, "
          "outside rows and six final runs checked.")


if __name__ == "__main__":
    check_independent()
    check_clique()
    check_spacers()
