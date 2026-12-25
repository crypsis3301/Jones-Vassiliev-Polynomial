#!/usr/bin/env python3
"""Exact small-diagram checks for cuts.tex §§1–4. Run with python3 check_cuts.py.

A port is numbered clockwise from NW at each ordered crossing. States record
the smoothing bits and one label per port, constant along each component.
A closed component carries a 1/X bit (a color in the localized calculation).
Arcs always carry their prescribed color. Matrices map (target, source, u-power)
to a coefficient modulo p. No evaluations of u or numerical ranks are used.
"""
from collections import Counter, defaultdict
from functools import lru_cache, reduce
from itertools import product

if not __debug__:
    raise RuntimeError("Run without -O to enable assertions")


def bits(n):
    return product((0, 1), repeat=n)


def compose(a, b):
    by_source = defaultdict(list)
    for (y, x, k), c in a.items():
        by_source[x].append((y, k, c))
    out = Counter()
    for (x, w, h), d in b.items():
        for y, k, c in by_source[x]:
            out[y, w, h + k] += c * d
    return {key: c % p for key, c in out.items() if c % p}


def exponent(d):
    """Largest u-valuation among nonzero Smith entries of the total d.

    For d^2=0 the torsion of coker d equals that of homology (the quotient
    is im d, free). Homogeneity keeps each entry monomial during elimination.
    """
    a = {(y, x): (k, c) for (y, x, k), c in d.items()}
    assert len(a) == len(d)
    last = 0
    while a:
        i, j = min(a, key=a.get)
        k, c = a[i, j]
        assert k >= last
        last = k
        row = [(x, h, b) for (y, x), (h, b) in a.items() if y == i and x != j]
        col = [(y, h, b) for (y, x), (h, b) in a.items() if x == j and y != i]
        a = {ij: val for ij, val in a.items() if ij[0] != i and ij[1] != j}
        for y, g, b in col:
            for x, h, e in row:
                deg = g + h - k
                old, f = a.pop((y, x), (deg, 0))
                assert old == deg
                new = (f - b * e * pow(c, -1, p)) % p
                if new:
                    a[y, x] = deg, new
    return last


def smoothing(s, edges, pins):
    """Trace components of the resolved diagram by joining port sets."""
    parts = [{j} for j in range(4 * len(s))]
    pairs = list(edges)
    for j, bit in enumerate(s):
        a = 4 * j
        pairs.extend([(a, a + 1), (a + 2, a + 3)] if not bit else
                     [(a, a + 3), (a + 1, a + 2)])
    for j, k in pairs:
        union = parts[j] | parts[k]
        for h in union:
            parts[h] = union
    closed, arcs = [], []
    labels = [None] * len(parts)
    for j, component in enumerate(parts):
        if j != min(component):
            continue
        ends = [pins[h] for h in component if h in pins]
        if ends:
            assert len(ends) == 2
            if ends[0] != ends[1]:
                return [], [], []
            arcs.append(component)
            for h in component:
                labels[h] = ends[0]
        else:
            closed.append(component)
    basis = []
    for word in bits(len(closed)):
        for component, label in zip(closed, word):
            for h in component:
                labels[h] = label
        basis.append((s, tuple(labels)))
    return closed, arcs, basis


def saddle(left, right, j):
    """Build the integral table directly, independently of the v_i basis."""
    ports = set(range(4 * j, 4 * j + 4))
    src, dst = [[c for c in side[0] if c & ports] for side in (left, right)]
    arcs = [a for a in left[1] if a & ports]
    affected = set().union(*src, *arcs)
    cases.add((len(src), len(dst), len(arcs)))
    for x, y in product(left[2], right[2]):
        s, a = x
        _, b = y
        if any(a[h] != b[h] for h in range(len(a)) if h not in affected):
            continue
        i = sum(a[min(c)] for c in src)
        r = sum(b[min(c)] for c in dst)
        if not arcs:
            assert (len(src), len(dst)) in ((1, 2), (2, 1))
            if len(src) == 2:  # multiplication
                c, k = int(r == min(1, i)), 2 * (i == 2)
            elif not i:  # Delta(1)
                c, k = (-1, 2) if not r else (int(r == 1), 0)
            else:  # Delta(X)
                c, k = int(r == 2), 0
        else:
            color = a[min(arcs[0])]
            if src:  # evaluation
                c, k = color ** i, 2 * i
            elif dst:  # X-H or X
                c, k = (1, 0) if r else (color - 1, 2)
            else:
                assert all(a[h] == b[h] == color for h in ports)
                c, k = scale[color], 1
        if c % p:
            yield (y, x, k), (c * (-1) ** sum(s[:j])) % p


def verify_maps(basis, d, other, delta, circles, cost):
    """Convert exactly the indicated circles and check both directions."""
    forward, reverse = {}, {}
    assert set(basis) == set(other)
    for x in basis:
        s, a = x
        assert len(circles[s]) <= cost
        for word in bits(len(circles[s])):
            labels = list(a)
            f = g = 1
            degree = 0
            for circle, color in zip(circles[s], word):
                for h in circle:
                    labels[h] = color
                bit = a[min(circle)]
                degree += 2 * bit - 1
                f *= color if bit else pow(scale[color], -1, p)
                g *= ((-iota, 1) if bit else (iota, 0))[color]
            y = s, tuple(labels)
            if f % p:
                forward[y, x, cost + degree] = f % p
            if g % p:
                reverse[x, y, cost - degree] = g % p
    assert compose(forward, d) == compose(delta, forward)
    assert compose(reverse, delta) == compose(d, reverse)
    assert compose(reverse, forward) == {(x, x, 2 * cost): 1 for x in basis}
    assert compose(forward, reverse) == {(x, x, 2 * cost): 1 for x in other}


def tensor(first, second):
    """Tensor two signed cubes in crossing order, including Koszul signs."""
    a, d = first
    b, e = second

    def join(x, y):
        return x[0] + y[0], x[1] + y[1]

    basis = {join(x, y) for x, y in product(a, b)}
    delta = {(join(y, z), join(x, z), k): c
             for (y, x, k), c in d.items() for z in b}
    delta.update({(join(z, y), join(z, x), k): c * (-1) ** sum(z[0]) % p
                  for (y, x, k), c in e.items() for z in a})
    return basis, delta


@lru_cache(None)
def check(n, edges, ends=()):
    pins = dict(ends)
    assert sorted([h for edge in edges for h in edge] + list(pins)) == list(range(4*n))
    smooth = {s: smoothing(s, edges, pins) for s in bits(n)}
    basis = {x for _, _, states in smooth.values() for x in states}
    d, localized = {}, {}
    for s, left in smooth.items():
        for j, bit in enumerate(s):
            if bit:
                continue
            t = s[:j] + (1,) + s[j+1:]
            right = smooth[t]
            if left[2] and right[2]:
                d.update(saddle(left, right, j))
            for x in left[2]:
                colors = x[1][4*j:4*j+4]
                if len(set(colors)) == 1:
                    y = t, x[1]
                    assert y in basis
                    localized[y, x, 1] = (-1) ** sum(s[:j]) * scale[colors[0]] % p
    assert not compose(d, d)
    assert not compose(localized, localized)
    closed = {s: data[0] for s, data in smooth.items()}
    verify_maps(basis, d, basis, localized, closed, max(map(len, closed.values())))
    tau = exponent(d)
    assert tau**2 <= 48**2 * n
    if n == 1 and not edges:
        assert tau <= 1
        return basis, d, tau

    # Use three singleton groups on the trefoil, bisect elsewhere, and
    # cut remaining loops at leaves. This exercises odd and even cut sizes.
    bounds = [0, 4, 8, 12] if n == 3 else [0, 4*(n//2), 4*n]
    intervals = [(0, 4)] if n == 1 else list(zip(bounds, bounds[1:]))
    group = {h: lo for lo, hi in intervals for h in range(lo, hi)}
    cuts = [(a, b) for a, b in edges if n == 1 or group[a] != group[b]]
    cost = len(cuts) if n == 1 else len(cuts) // 2
    stats[n, len(cuts), cost] += 1
    other, delta, worst = set(), {}, 0
    for word in bits(len(cuts)):
        colors = dict(pins)
        colors.update({v: c for e, c in zip(cuts, word) for v in e})
        children = []
        for lo, hi in intervals:
            internal = tuple((a-lo, b-lo) for a, b in edges
                             if a not in colors and lo <= a < hi)
            boundary = tuple(sorted((a-lo, c) for a, c in colors.items() if lo <= a < hi))
            child = check((hi-lo)//4, internal, boundary)
            worst = max(worst, child[2])
            children.append(child[:2])
        states, diff = reduce(tensor, children)
        assert other.isdisjoint(states)
        other.update(states)
        delta.update(diff)
    cut_ports = {h for e in cuts for h in e}
    opened = {s: [c for c in circles if c & cut_ports] for s, circles in closed.items()}
    verify_maps(basis, d, other, delta, opened, cost)
    assert not compose(delta, delta)
    assert tau <= 2 * cost + exponent(delta) <= 2 * cost + worst
    return basis, d, tau


def braid(width, word):
    """Close a braid, cyclically shifting ports at each negative crossing."""
    strands = list(range(-width, 0))
    edges = []
    for k, letter in enumerate(word):
        j = abs(letter) - 1
        nw, ne, se, sw = [4*k + (i + (letter < 0)) % 4 for i in range(4)]
        edges.extend(zip(strands[j:j+2], [nw, ne]))
        strands[j:j+2] = sw, se
    assert min(strands) >= 0  # no crossingless strands in these fixtures
    return tuple((strands[a] if a < 0 else a, b) for a, b in edges)


if __name__ == "__main__":
    for p, iota in [(2, 1), (5, 2)]:
        assert (iota**2 + 1) % p == 0
        scale = iota, 1
        check.cache_clear()
        cases, stats = set(), Counter()
        for name, width, word in [
                ("curl", 2, [1]), ("Hopf", 2, [1, 1]), ("trefoil", 2, [1]*3),
                ("figure-eight", 3, [1, -2, 1, -2]),
                ("split curls", 4, [1, 3])]:
            n = len(word)
            edges = braid(width, word)
            basis, d, tau = check(n, edges)
            assert tau % (2 if p == 2 else 4) == 0
            reduced = set()
            for j, (a, b) in enumerate(edges):
                unmarked = edges[:j] + edges[j+1:]
                states, diff, t = check(n, unmarked, tuple(sorted([(a, 0), (b, 0)])))
                # Compare independently with the quotient by the marked X.
                assert states == {x for x in basis if x[1][a] == 0}
                assert diff == {key: c for key, c in d.items()
                                if key[0] in states and key[1] in states}
                assert not any(y in states and x not in states for y, x, _ in d)
                assert t % 2 == 0
                reduced.add(t // 2)
            # Regression values for these fixtures, in H-length.
            positive = int(name in ("trefoil", "figure-eight"))
            assert reduced == {positive} and tau == (2 if p == 2 else 4) * positive
            print(f"F_{p} {name}: H-exponents {tau//2}, marked {sorted(reduced)}")
        for word in bits(4):
            check(1, (), tuple(enumerate(word)))
            # A two-crossing braid tangle with arbitrary external colors.
            check(2, ((3, 4), (2, 5)), tuple(zip((0, 1, 6, 7), word)))
        # Opposite ports joined outside a crossing, ends on different faces.
        for a, b in bits(2):
            check(1, ((0, 2),), ((1, a), (3, b)))
        assert cases == {(2, 1, 0), (1, 2, 0), (1, 0, 1), (0, 1, 1),
                         (0, 0, 1), (0, 0, 2)}
        assert stats[3, 5, 2] and stats[3, 6, 3]
        assert {m for n, m, _ in stats if n > 1} == set(range(7))
        print(f"F_{p}: {check.cache_info().currsize} cubes, {sum(stats.values())} cuts passed")
