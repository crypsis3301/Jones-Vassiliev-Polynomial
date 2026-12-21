#!/usr/bin/env python3
"""Exact checks for Finite Jones data at a traversal cut. Python 3.10+.
Brackets are Laurent dictionaries in v. Braids are read in time order.
"""
from collections import Counter
from math import comb

ONE = {0: 1}
RHO = {0: 1, -4: -1}


def add(*args):
    z = Counter()
    for p in args:
        z.update(p)
    return {i: a for i, a in z.items() if a}


def shift(p, k, s=1):
    return {i+k: s*a for i, a in p.items()}


def mul(p, q):
    return add(*(shift(p, k, a) for k, a in q.items()))


def evolve(initial, word):
    state = {initial: ONE}
    for letter in word:
        k, s = abs(letter), 1 if letter > 0 else -1
        out = {}
        for p, poly in state.items():
            a, b = p[k:k+2]
            if a == k+1:
                out[p] = add(out.get(p, {}), shift(poly, -3*s, -1))
            else:
                w = list(p)
                w[a], w[b] = b, a
                w[k], w[k+1] = k+1, k
                w = tuple(w)
                out[p] = add(out.get(p, {}), shift(poly, s))
                out[w] = add(out.get(w, {}), shift(poly, -s))
        state = {p: f for p, f in out.items() if f}
    return state


def matchings(start, stop):
    if start == stop:
        yield []
    for k in range(start+1, stop, 2):
        for a in matchings(start+1, k):
            for b in matchings(k+1, stop):
                yield [(start, k)]+a+b


def blocks(arcs):
    """Boundary positions 2i = R_i, 2i-1 = L_i, with L_0 last."""
    n = len(arcs)
    perm = {}
    for i, j in arcs:
        a, b = (i, j) if i % 2 == 0 else (j, i)
        perm[a//2] = ((b+1)//2) % n
    parts = []
    while perm:
        x = min(perm)
        cycle = []
        while x in perm:
            cycle.append(x)
            x = perm.pop(x)
        assert cycle == sorted(cycle) and x == cycle[0]
        parts.append(tuple(cycle))
    return parts


def pairing(parts):
    p = [-1]*(2*sum(map(len, parts)))
    for cycle in parts:
        c = sorted(cycle)
        for a, b in zip(c, c[1:]+c[:1]):
            p[2*a], p[2*b-1] = (2*b-1) % len(p), 2*a
    return tuple(p)


def move(q, i, j):
    """Cable the negative exchange, middle full turn, positive exchange."""
    a, b, c = 2*(j-i), 2, 2*(q-j)+1
    word = []
    def swap(start, u, v, sign):
        for h in range(v):
            word.extend(sign*w for w in range(start+u+h-1, start+h-1, -1))
    start = 2*i-1
    swap(start, a, b, -1)
    swap(start+b, a, c, 1)
    swap(start+b, c, a, 1)
    swap(start, b, a, 1)
    return word


def weight(parts):
    sizes = [len(p) for p in parts if 0 not in p and len(p) > 1]
    return len(sizes), sum(sizes)


def check_opening(q, parts, B):
    i, j = B[0], B[-1]
    O = parts[0]
    other = [p for p in parts if p != B and p != O]
    opened = other+[O+B]
    left = other+[O+B[:-1], (j,)]
    right = other+[O+(j,), B[:-1]]
    both = other+[O, B[:-1], (j,)]
    assert weight(opened)[0] == weight(parts)[0]-1
    assert all(weight(x) < weight(parts) for x in (left, right, both))
    expected = {
        pairing(opened): {4: 1, -4: -1, -8: 1},
        pairing(left): shift(RHO, 2),
        pairing(right): shift(mul(RHO, RHO), 2),
        pairing(both): mul(RHO, RHO),
        pairing(parts): shift(RHO, -6, -1),
    }
    assert evolve(pairing(opened), move(q, i, j)) == expected


def check_pairings(limit=5):
    for q in range(1, limit+1):
        count = cases = 0
        for arcs in matchings(0, 2*q+2):
            parts = blocks(arcs)
            assert {tuple(sorted((i, j))) for i, j in enumerate(pairing(parts))} == set(arcs)
            outer = [p for p in parts[1:] if len(p) > 1 and
                     not any(a[0] < p[0] < a[-1] for a in parts[1:])]
            assert bool(outer) == bool(weight(parts)[0])
            for B in outer:
                check_opening(q, parts, B)
                cases += 1
            count += 1
        assert count == comb(2*q+2, q+1)//(q+2)
        print(f"q={q}  verified {count} planar matchings and {cases} openings")


def jones(word):
    start = tuple(reversed(range(6)))
    total = {}
    for p, f in evolve(start, [abs(i)+2 if i > 0 else i-2 for i in word]).items():
        left = set(range(6))
        loops = 0
        while left:
            k = next(iter(left))
            loops += 1
            while k in left:
                left.remove(k)
                left.remove(p[k])
                k = start[p[k]]
        for _ in range(loops-1):
            f = mul(f, {2: -1, -2: -1})
        total = add(total, f)
    w = sum(1 if i > 0 else -1 for i in word)
    assert all((3*w-i) % 4 == 0 for i in total)
    return {(3*w-i)//4: (-1)**(w % 2)*a for i, a in total.items()}


def traversal(w):
    path = []
    x = 1
    for _ in range(3):
        for k, i in enumerate(w):
            if x in (abs(i), abs(i)+1):
                path.append((k, (x == abs(i)) == (i > 0)))
                x = 2*abs(i)+1-x
        if x == 1:
            break
    assert len(path) == 2*len(w)
    return path


def data(path, r):
    over, pos = {}, {}
    for j, (i, high) in enumerate(path[r:]+path[:r]):
        over.setdefault(i, high)
        pos.setdefault(i, []).append(j)
    return {i for i in over if not over[i]}, pos


def gaps(F, pos):
    out = []
    for k in range(1, 2*len(pos)):
        I = {i for i in F if pos[i][1] < k}
        J = {i for i in F if pos[i][0] >= k}
        K = F-I-J
        if I and J and K:
            out.append((k, I, K, J))
    return out


def connected(pos):
    def inter(i, j):
        a, b = pos[i]
        c, d = pos[j]
        return (a < c < b) != (a < d < b)
    seen = {0}
    while True:
        new = seen | {i for i in pos if any(inter(i, j) for j in seen)}
        if new == seen:
            return len(seen) == len(pos)
        seen = new


def check_examples():
    f = {1: 1, 3: 1, 4: -1}
    g = {2: 1, 4: 1, 5: -1, 6: 1, 7: -1}
    base = (2, 2, -1, 2, -1, -1, 2, -1, -1, -2, 1, 2, 1, 1)
    block = (2, -1, -2, -1, 2, 1, 2, 1, -2, -1, -2, 1)
    for k in range(-1, 9):
        w = (1, 2)*5 if k < 0 else block*k+base
        path = traversal(w)
        root = 0 if k < 0 else 8+8*k
        F, pos = data(path, root)
        assert connected(pos)
        def val(T):
            return jones([v*(-1 if i in (F ^ T) else 1) for i, v in enumerate(w)])
        assert val(set()) == ONE
        if k < 0:
            assert gaps(F, pos) == [(10, {3}, {4, 9}, {5})]
            assert val(F) == {4: 1, 6: 1, 10: -1}
            assert val({3}) == val({5}) == f and val({3, 4}) == g
            assert add(g, shift(f, 1, -1)) == {6: 1, 7: -1}
            continue
        counts = [len(data(path, a)[0]) for a in range(len(path))]
        assert counts.count(4+2*k) == 1 and counts[root] == min(counts) == 4+2*k
        assert len(w)-max(counts) > min(counts)
        if k == 0:
            print("Forward counts", counts)
        n0 = 12*k
        new = [j+12*b for b in range(k) for j in (7, 10)]
        expected = [n0+1, n0+4, n0+7]+new+[n0+1, n0+3, n0+4]+new+[n0+3, n0+7]
        assert [i for i, h in path[root:]+path[:root] if i in F] == expected
        cut, = gaps(F, pos)
        _, I, K, J = cut
        assert I == {n0+1} and J == {n0+3} and len(K) == 2*k+2
        assert val(F) == ONE and val(I) == val(J) == f
    print("T(3,5) and all nine unknot diagrams verified.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    check_pairings(6)
    check_examples()
