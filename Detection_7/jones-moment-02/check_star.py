"""Finite exact checks for star.md. Run with Python 3.10+ and assertions on."""

from collections import defaultdict
from itertools import product
from math import comb


def adjacency(chords):
    """Rows of the interlacement matrix, encoded as integers."""
    return tuple(sum(1 << j for j, (x, y) in enumerate(chords)
                     if (a < x < b) != (a < y < b)) for a, b in chords)


def nullity(rows, mask):
    pivots = {}
    for i, row in enumerate(rows):
        if mask >> i & 1:
            v = row & mask
            while v:
                k = v.bit_length()
                if k not in pivots:
                    pivots[k] = v
                    break
                v ^= pivots[k]
    return mask.bit_count() - len(pivots)


def components(edges):
    graph = defaultdict(list)
    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)
    count = 0
    while graph:
        count += 1
        stack = [next(iter(graph))]
        while stack:
            stack.extend(graph.pop(stack.pop(), ()))
    return count


def matchings(points):
    if not points:
        yield ()
    for j in range(1, len(points)):
        for rest in matchings(points[1:j] + points[j+1:]):
            yield ((points[0], points[j]),) + rest


def check_smoothing():
    count = 0
    # Deleting the unmarked visits leaves a complete matching.
    for n in range(1, 7):
        for chords in matchings(tuple(range(2*n))):
            edges = []
            for a, b in chords:
                edges.extend([(a, (b+1) % (2*n)), (b, (a+1) % (2*n))])
            assert components(edges) == 1 + nullity(adjacency(chords), (1 << n)-1)
            count += 1
    print(f"Smoothing counts agree on {count} matchings with 1 to 6 chords.")


def weights(chords):
    """Equation (2) for every subset, by a weighted subset sum."""
    rows = adjacency(chords)
    w = [(-2)**nullity(rows, s) for s in range(1 << len(rows))]
    for i in range(len(rows)):
        bit = 1 << i
        for s in range(len(w)):
            if s & bit:
                w[s] += 2*w[s ^ bit]
    return w


def endpoints(word, label):
    return tuple(i for i, x in enumerate(word) if x == label)


def check_stars():
    count = 0
    for d in (2, 4, 6):
        # Two interleaved stars. The first has independent arms, the second a clique.
        k = d-1
        centers = [(b, k, 0) for b in (0, 1)]
        arms = [[(b, i, x) for x in (0, 1) for i in range(k)] for b in (0, 1)]
        word = []
        for b in (0, 1):
            word += arms[b][:k] + [centers[b]] + arms[b][k:]
        word += arms[0][::-1] + arms[1] + centers
        chords = {x: endpoints(word, x) for x in word}
        for stars in product((0, 1), repeat=d):
            total = 0
            for bits in product((0, 1), repeat=k):
                chosen = [chords[stars[i], i, x] for i, x in enumerate(bits + (0,))]
                total += (-1)**sum(bits) * weights(chosen)[-1]
            expected = 3 * 2**(d-2) if len(set(stars)) == 1 else 0
            assert abs(total) == expected, (d, stars, total)
            count += 1
    print(f"All {count} diagonal and mixed contrasts agree in degrees 2, 4, 6.")


def braid_chords(word):
    """Trace the closed three-braid, skipping closures with multiple components."""
    strand = 0
    visits = []
    for lap in range(3):
        for i, g in enumerate(word):
            if strand in (g, g+1):
                visits.append(i)
                strand = 2*g + 1 - strand
        if strand == 0 and lap < 2:
            return None
    return [endpoints(visits, i) for i in range(len(word))]


def extra_loops(word, state):
    """Bracket states have vertical strands at set bits and a cup-cap elsewhere."""
    edges = []
    for i, g in enumerate(word):
        top = [(i, j) for j in range(3)]
        bottom = [((i+1) % len(word), j) for j in range(3)]
        if state >> i & 1:
            edges.extend(zip(top, bottom))
        else:
            edges.extend([top[g:g+2], bottom[g:g+2], (top[2-2*g], bottom[2-2*g])])
    return components(edges) - 1


def jones_coefficients(n, loops, positive):
    # Bracket times (-A^3)^(-writhe), with even writhe and t = A^(-4).
    writhe = 2*positive.bit_count() - n
    poly = defaultdict(int)
    for state, m in enumerate(loops):
        # Expand the m factors of -A^2-A^(-2).
        power = n - 2*(state ^ positive).bit_count() - 3*writhe + 2*m
        assert power % 4 == 0
        for j in range(m+1):
            poly[j - power//4] += (-1)**m * comb(m, j)
    coeffs = [0] * (n+1)
    for exponent, c in poly.items():
        for j in range(n+1):
            coeffs[j] += c
            c = c * (exponent-j) // (j+1)
    return coeffs


def check_braids():
    shadows = resolutions = 0
    words = [w for n in (2, 4, 6) for w in product((0, 1), repeat=n)]
    words += [(0, 1)*4, (0, 0, 0, 1, 1, 1, 0, 1)]
    for word in words:
        chords = braid_chords(word)
        if chords is None:
            continue
        n = len(word)
        masks = range(1 << n)
        loops = [extra_loops(word, s) for s in masks]
        table = [jones_coefficients(n, loops, s) for s in masks]
        # Boolean finite differences at the all-negative resolution.
        for i in range(n):
            bit = 1 << i
            for s in masks:
                if s & bit:
                    table[s] = [a-b for a, b in zip(table[s], table[s ^ bit])]
        for s, w in enumerate(weights(chords)):
            d = s.bit_count()
            assert table[s][:d+1] == [0]*d + [w], (word, s, table[s], w)
        shadows += 1
        resolutions += len(masks)
    print(f"Degree bounds and top differences agree on {shadows} three-braid words"
          f" ({resolutions} resolutions).")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run the checks.")
    check_smoothing()
    check_stars()
    check_braids()
