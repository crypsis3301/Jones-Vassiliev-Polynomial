"""Exact independent verification. Run python3 -I -B check_roots.py in trial 09."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb
from pathlib import Path
from runpy import run_path


def sign(j):
    return -1 if j % 2 else 1


def clean(p):
    return {j: a for j, a in p.items() if a}


def sixth(p, shift=0):
    w = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))
    return tuple(sum(a * w[(j + shift) % 6][k] for j, a in p.items()) for k in (0, 1))


def norm(p, shift):
    a, b = sixth(p, shift)
    u, v = 1 + 2*a, 2*b
    return u*u + u*v + v*v


def slope(p):
    return sum(sign(j)*j*a for j, a in p.items())


def small():
    counts = Counter()
    shapes = set()
    for a, b in product(range(-2, 3), repeat=2):
        if a*a + a*b + b*b > 3:
            continue
        k = a+b
        for r in range(4*k-5, 4*k+1):
            p = Counter({4*k: 1})
            for j, z in ((r, a), (r+1, b)):
                p[j] += z
                p[j+4] -= z
            p = clean(p)
            if norm(p, 0) in (3, 9):
                assert slope(p) == 4*(k-sign(r)*(a-b))
                counts[slope(p)] += 1
                if norm(p, 2) in (3, 9):
                    assert p == {0: 1} or abs(slope(p)) == 8
                    shapes.add(tuple(sorted(p.items())))
    assert counts == {-8: 4, 0: 14, 8: 4}
    assert len(shapes) == 5
    print('Triples', counts, 'distinct after second filling', sorted(shapes))


def inverse(L):
    n = len(L)
    rows = [list(map(Fraction, row + [int(i == j) for j in range(n)]))
            for i, row in enumerate(L)]
    det = 1
    for i in range(n):
        k = next(j for j in range(i, n) if rows[j][i])
        rows[k], rows[i] = rows[i], rows[k]
        x = rows[i][i]
        det *= x if k == i else -x
        rows[i] = [z/x for z in rows[i]]
        for j in range(n):
            if i != j:
                rows[j] = [z-rows[j][i]*w for z, w in zip(rows[j], rows[i])]
    assert abs(det) == 1
    return [row[n:] + [0] for row in rows] + [[0]*(n+1)]


def faces_and_forms(word, signs, faces):
    N = len(word)
    side = [set() for _ in word]
    corners = defaultdict(list)
    for f, row in enumerate(faces):
        edges = [i if (j-i) % N == 1 else j for i, j in row]
        for h, (i, j) in enumerate(row):
            side[edges[h]].add(f)
            orient = ((j-i) % N == 1) == ((row[(h+1) % len(row)][1] -
                                           row[(h+1) % len(row)][0]) % N == 1)
            corners[abs(word[j])].append((f, orient))
    color = {0: 0}
    for _ in faces:
        for a, b in side:
            if b in color:
                color[a] = 1-color[b]
            if a in color:
                color[b] = 1-color[a]
    assert len(color) == len(faces) and all(color[a] != color[b] for a, b in side)
    d = {}
    for black in (0, 1):
        index = {f: i for i, f in enumerate(f for f in color if color[f] == black)}
        n = len(index)
        lap = [[0]*n for _ in range(n)]
        for e, s in enumerate(signs, 1):
            (a, o), (b, oo) = [(index[f], o) for f, o in corners[e] if f in index]
            assert o == oo
            # Black sectors paired means white regions joined.
            sigma = s if o else -s
            for i, j in ((a, b), (b, a)):
                lap[i][i] += sigma
                lap[i][j] -= sigma
        inv = inverse([row[:-1] for row in lap[:-1]])
        for i, j in combinations(range(N), 2):
            if (side[i] & side[j]) - index.keys():
                a, = [index[f] for f in side[i] if f in index]
                b, = [index[f] for f in side[j] if f in index]
                x = inv[a][a] + inv[b][b] - 2*inv[a][b]
                assert d.setdefault((i, j), x) == x
    return d


def replay(number, word, signs, faces):
    n, N = len(signs), len(word)
    D = faces_and_forms(word, signs, faces)
    events = [(word.index(i), word.index(-i), s) for i, s in enumerate(signs, 1)]
    hist = {k: defaultdict(int) for k in D}
    total = defaultdict(int)
    for state in range(1 << n):
        # Repeatedly glue the marked edge labels along the chosen smoothings.
        labels = bytes(range(N))
        exp = sum(signs)
        for a, b, s in events:
            if state & 1:
                labels = labels.replace(labels[a:a+1], labels[b:b+1])
                x, y = (a-1) % N, (b-1) % N
                exp += s
            else:
                x, y = (b-1) % N, a
                z = (a-1) % N
                labels = labels.replace(labels[z:z+1], labels[b:b+1])
            labels = labels.replace(labels[x:x+1], labels[y:y+1])
            state >>= 1
        key = (exp, len(set(labels))-1)
        total[key] += 1
        for (i, j), h in hist.items():
            if labels[i] == labels[j]:
                h[key] += 1

    def expand(h):
        p = Counter()
        for (e, c), a in h.items():
            assert (e-c) % 2 == 0
            for k in range(c+1):
                p[(e-c)//2 + k] += sign(n+c)*a*comb(c, k)
        return clean(p)

    assert expand(total) == {0: 1}
    count = Counter()
    exceptions = {}
    for (i, j), h in hist.items():
        R = expand(h)
        M = sum(s for a, b, s in events if (i < a <= j) != (i < b <= j))
        d = slope(R)
        assert D[i, j] == d
        P = {k-M: sign(M)*z for k, z in R.items()}
        assert sum(k*z for k, z in P.items()) == 0
        assert [sum(z for k, z in P.items() if k % 4 == j0) for j0 in range(4)] == [1, 0, 0, 0]
        assert slope(P) == d-M and (d-M) % 8 == 0
        assert sixth(R) == sixth({d: sign(d)})
        span = max(P)-min(P)
        assert not span or span >= (4 if abs(d-M) == 8 else 6)
        count['plain'] += int(R == {0: 1})
        count['even'] += int(M % 2 == 0)
        count['hit'] += int(span == 0)
        count['zero'] += int(d == M)
        count['large'] += int(abs(d-M) > 8)
        if d == M and span:
            exceptions[word[i], word[j]] = (M, span)
        if number == 1 and (word[i], word[j]) == (14, 6):
            assert M == 0 and len(R) == 11
    print(number, len(D), dict(count), exceptions)
    assert (len(D), count['hit'], count['plain'], count['even']) == [
        (106, 27, 2, 59), (110, 26, 2, 64), (133, 15, 0, 72), (136, 22, 3, 77)][number-1]
    if number == 3:
        assert count['large'] == 88 and count['zero'] == 17
        assert exceptions == {(-8, -18): (-1, 9), (-18, -13): (-4, 9)}


if __name__ == '__main__':
    small()
    # The portable certificate includes the original Trial 7 braid routines.
    lib = run_path(str(Path(__file__).resolve().parent / 'check_no_hits.py'))
    braid = lib['capped_braid']
    v, s = braid([2,3,-1,2,-3,1,1,2,2,3,3,-1,2,1,-2,-2,-2])
    u = next(t for f, t in lib['moves'](v, s) if f == [12,14,13])
    examples = [(v, s), (u, s),
                braid([-2,1,-3,-3,-2,-3,-3,-3,-2,-2,-2,3,3,2,2,1,3,-2]),
                braid([-2,1,-3,-3,-3,-2,-3,-3,-2,-2,3,3,2,2,3,1,3,-2])]
    for idx, (v, s) in enumerate(examples, 1):
        replay(idx, v, s, lib['faces'](v, s))
