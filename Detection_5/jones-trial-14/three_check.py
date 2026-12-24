"""Finite checks of the algebraic examples in three.md, no knot realization."""
from collections import Counter
from itertools import product


def sign(i):
    return 1 - 2 * (i % 2)


def profile(blocks, g, w, jspan=3, extend=True):
    c = 4 - g if g % 2 == 0 else g - 1
    vertices, minus, bn = [(0, 0)], [], []
    floer, arrows = [(0, 0)], []
    for b in blocks:
        for eps in (1, -1):
            base = len(vertices)
            # Coordinates in order A0..3, B2..3, C0..1, D0..3.
            for j, levels in enumerate((range(4), (2, 3), (0, 1), range(4))):
                vertices.extend((j, b + d) for d in levels)
            minus.extend((base + x, base + y) for x, y in
                         [(1, 6), (2, 7), (4, 9), (5, 10), (0, 8), (3, 11)])
            bn.extend((base + x, base + y) for x, y in
                      [(0, 10), (1, 11), (2, 4), (3, 5), (6, 8), (7, 9)])
            f = len(floer)
            floer.extend((eps * a, d) for a, d in
                         [(c, b), (c+1, b), (c-4, b+3), (c-3, b+3)])
            for x, y, u, v in [(0, 1, 1, 0), (0, 2, 0, 4),
                               (1, 3, 0, 4), (2, 3, 1, 0)]:
                if eps == -1:
                    u, v = v, u
                arrows.append((f+x, f+y, u, v))
    if extend:
        for d in (w-1, w):
            k = len(vertices)
            vertices.extend((j+jspan-3, d-j//2) for j in range(4))
            minus.extend([(k, k+2), (k+1, k+3)])
            bn.extend([(k, k+1), (k+2, k+3)])
    assert len(vertices) == 49 + 8 * extend and len(floer) == 17
    for points in (vertices, floer):
        counts = Counter()
        for a, d in points:
            counts[a] += sign(a-d)
        assert {a: r for a, r in counts.items() if r} == {0: 1}
    assert min(floer)[0] == -g and max(floer)[0] == g
    for coord, span in zip(zip(*vertices), (jspan, w)):
        assert min(coord) == 0 and max(coord) == span
    cube_linear, knot_linear = Counter(), Counter()
    for match, step in [(minus, 3), (bn, 1)]:
        assert sorted(z for edge in match for z in edge) == list(range(1, len(vertices)))
        for x, y in match:
            j, d = vertices[x]
            k, e = vertices[y]
            assert k > j and k-e-(j-d) == step
            if step == 3:
                assert k-j in (2, 3)
                if k-j == 3:
                    cube_linear[d, j % 2, k % 2] += 1
    square = Counter()
    for x, y, u, v in arrows:
        a, d = floer[x]
        h, e = floer[y]
        assert (h-a, e-d) == (u-v, u+v-1)
        if u+v == 1:
            knot_linear[d, a % 2, h % 2] += 1
        for z, t, p, q in arrows:
            if z == y:
                square[x, t, u+p, v+q] += 1
                assert (u*q) % 2 == (v*p) % 2 == 0
    assert all(v % 2 == 0 for v in square.values())
    assert cube_linear == knot_linear
    if blocks == (0, 3):
        assert len(knot_linear) == 3
    for axis in (2, 3):
        pairs = [edge[:2] for edge in arrows if edge[axis] == 0]
        assert sorted(z for edge in pairs for z in edge) == list(range(1, len(floer)))
    linear = [(x, y) for x, y, u, v in arrows if u+v == 1]
    assert sorted(z for edge in linear for z in edge) == list(range(1, len(floer)))
    for idx, (a, d) in enumerate(floer):
        if abs(a) == g:
            other, = [x+y-idx for x, y in linear if idx in (x, y)]
            assert floer[other] == (a - (1 if a > 0 else -1), d)


if __name__ == "__main__":
    for genus in range(3, 21):
        profile((0, 3), genus, 6, extend=False)
    for genus, width, rows in product(range(3, 21), range(4, 17), range(3, 13)):
        profile((0, 1), genus, width, rows)
    print("Three-level controls: 18. Extended controls: 2340. All passed.")
