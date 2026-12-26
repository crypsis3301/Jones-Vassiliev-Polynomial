"""Exact planar state checks for Sections 13–14 of closures.tex and the earlier cable test."""
from fractions import Fraction
from pathlib import Path
from runpy import run_path

F = run_path(str(Path(__file__).parents[1] / "jones-moment-08" / "fresh.py"))
pair, join, add, exact, B, T, u, inv = (F[k] for k in "pair join add exact B T u inv".split())


def matrix(word):
    """Stripped one-through transfer with each A shift removed, in q=-A^-4."""
    m = [[{} for _ in range(2)] for _ in range(2)]
    g = [pair(3, i) for i in (1, 2)]
    for j in range(2):
        v = exact({(g[j] + (4, 3), 0): 1}, word)
        for (s, k), c in v.items():
            t, r = join(s, 0)
            if t is None:
                continue
            out = tuple(b-2 if b >= 2 else b for b in t[2:])
            i = g.index(out)
            for e in ((k-2, k+2) if r else (k,)):
                shift = 2*(i-j)
                assert (e-shift) % 4 == 0
                power = (shift-e)//4
                add(m[i][j], power, (-1 if (r+power) % 2 else 1)*c)
    return tuple(z for row in m for z in row)


def mul(a, b):
    x, y, z, w = a
    r, s, t, u0 = b
    return x*r+y*t, x*s+y*u0, z*r+w*t, z*s+w*u0


def first_checks():
    v4 = pair(5, 4)
    assert exact({(v4, 0): 1}, B) == {(v4, -4): 1}
    m0, m1 = matrix([]), matrix(B)
    assert m0 == ({}, {}, {0: -1, 1: 1}, {0: 1})
    assert tuple(sum(z.values()) for z in m1) == (0, 0, 98, -293)
    assert tuple(sum(i*c for i,c in z.items()) for z in m1) == (117600, -329280, 80984, -226729)
    # On the one-free-end five-site space the stripped T satisfies
    # (T-A^-8)(T-A^-16)=0.
    for s in {(-1, 2, 1, 4, 3), (-1, 4, 3, 2, 1), (1, 0, -1, 4, 3),
              (1, 0, 3, 2, -1), (3, 2, 1, 0, -1)}:
        total = {}
        for n, shift, sign in [(2, 0, 1), (1, -8, -1), (1, -16, -1), (0, -24, 1)]:
            for (t, k), c in exact({(s, 0): 1}, T*n).items():
                add(total, (t, k+shift), sign*c)
        assert not total
    print("Single transfer, moments at q=1, three-through vanishing, T recurrence passed.")


def check_cable():
    """At A=2, use the unstripped doubled braid on six-through states."""
    a = Fraction(2)
    d = -a*a-a**-2

    def act(v, word):
        for j in F["double"](word):
            sign = 1 if j > 0 else -1
            out = {}
            for g, c in v.items():
                add(out, g, a**sign*c)
                t, r = join(g, abs(j)-1)
                if t:
                    add(out, t, a**-sign*d**r*c)
            v = out
        return v

    def cap(v, i):
        out = {}
        for g, c in v.items():
            t, r = join(g, i-1)
            if t:
                h = tuple(k-2 if k >= i+1 else k for k in t[:i-1]+t[i+1:])
                add(out, h, d**r*c)
        return out

    def minus(v, lam):
        out = act(v, T)
        for g, c in v.items():
            add(out, g, -lam*c)
        return out

    v = act({(-1,)*6+(9, 8, 7, 6): Fraction(1)}, u)
    bounds = {0: None, 16: (-19, -18), -8: (19, 20), -40: (-2, -1)}
    z = v
    for power in bounds:
        z = minus(z, a**power)
    assert not z
    for f, interval in bounds.items():
        z = v
        for e in bounds:
            if e != f:
                z = {g: c/(a**f-a**e) for g,c in minus(z,a**e).items()}
        value = cap(cap(act(z, inv(u)), 2), 1).get((-1,)*6, 0)
        if interval:
            assert interval[0]*10**30 < value < interval[1]*10**30
        else:
            assert value == 0
    print("Double at A=2 passed. Exponents and bounds in units of 10^30", bounds)


if __name__ == "__main__":
    assert __debug__
    first_checks()
    check_cable()
