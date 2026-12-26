"""Verify the listed DT examples or the determinant-one PD rows from census.cpp."""
from ast import literal_eval
from collections import Counter
from math import gcd
from pathlib import Path
from runpy import run_path
import re
import sys

here = Path(__file__).resolve().parent
c = run_path(str(here / "check_cuts.py"))
cc = c["cc"]
join = run_path(str(here.parent / "jones-moment-15" / "table.py"))["join"]


def pd_from_dt(dt, mask):
    """A set bit reverses the cyclic order at that crossing."""
    n = len(dt)
    pd = []
    for j, letter in enumerate(dt):
        u, v = 2*j, 2*(ord(letter.lower()) - ord('a')) + 1
        if letter.isupper():
            u, v = v, u
        start, end = v, (v+1) % (2*n)
        if mask >> j & 1:
            start, end = end, start
        pd.append((u, start, (u+1) % (2*n), end))
    cc["check_pd"](pd)
    return pd


def cut(pd, index):
    """Note 15's packed smoothing sum, retaining the open matching at index."""
    n = len(pd)
    rows = [tuple(x+1 for x in row) for j, row in enumerate(pd) if j != index]
    masks = {row: sum(1 << i for i in row) for row in rows}
    assert len(masks) == n-1 and all(len(set(row)) == 4 for row in pd)
    width = 2*n+6
    base = 1 << width
    states = {bytes(2*n+1): 1 << (width*(n+1))}
    exposed = 0
    while masks:
        row = min(masks, key=lambda k: (masks[k] ^ exposed).bit_count())
        exposed ^= masks.pop(row)
        result = {}
        for key, val in states.items():
            for j in (0, 1):
                s = bytearray(key)
                loops = join(s, row[j], row[1+j]) + join(s, row[2+j], row[(3+j) % 4])
                y = val << (j*width)
                for _ in range(loops):
                    assert y % base == 0
                    y = -((y << width) + (y >> width))
                t = bytes(s)
                result[t] = result.get(t, 0) + y
        states = result
    piece = [cc["Poly"](), cc["Poly"]()]
    a, b, d, e = (x+1 for x in pd[index])
    assert len(states) == 2
    for k, y in states.items():
        assert k[a] in (b, e) and k[d] in (b, e)
        r = k[a] == e
        i = -n-1
        while y:
            val = y % base
            if val >= base//2:
                val -= base
            if val:
                piece[r][i] = val
            y = (y-val) >> width
            i += 1
    return tuple(piece)


def classify(tangle):
    """A sufficient test plus a definitive miss. Fail closed for undecided cuts."""
    f, g = map(c["coefficients"], tangle)
    if len(f) == len(g) == 1:
        assert gcd(f[0], g[0]) == 1
        return False
    r = c["abs_resultant"](f, g)
    if r == 1:
        return False
    if not r:
        return None
    bad = gcd(f[0], g[0])*gcd(f[-1], g[-1])
    while (k := gcd(r, bad)) != 1:
        r //= k
    return True if r > 1 else None


def closure(tangle):
    return cc["glue"](tangle, cc["twist"](cc["I"], 1))


def verify_pd(path):
    missed = {}
    by_size = Counter()
    for line in Path(path).read_text().splitlines():
        curvature, text = line.split(" ", 1)
        _, name, pd = literal_eval(text)
        first = min(min(row) for row in pd)
        pd = [tuple(x-first for x in row) for row in pd]
        cc["check_pd"](pd)
        by_size[len(pd)] += 1
        unresolved = False
        for i in range(len(pd)):
            t = cut(pd, i)
            if i == 0:
                assert closure(t).curvature() == int(curvature) != 0
            result = classify(t)
            if result:
                break
            unresolved |= result is None
        else:
            assert not unresolved
            missed[name] = int(curvature)
    print("Determinant one by crossing number", dict(by_size))
    print("All cuts miss, with curvatures", missed)
    assert by_size == {10: 2, 11: 4, 12: 11, 13: 44, 14: 162, 15: 724, 16: 3122}
    assert len(missed) == 12 and min(missed.values()) == 48


def read_jones(text):
    """Convert the Dartmouth x polynomial into consecutive powers of t=x^2."""
    terms = re.findall(r'([+-]?)([0-9]*)(x\^-?[0-9]+)?', text)
    assert ''.join(sign+a+x for sign, a, x in terms) == text
    f = cc["Poly"]()
    for sign, a, x in terms:
        if sign or a or x:
            j = int(x[2:] or '0')
            assert j not in f and j % 2 == 0
            f[j] = (-1 if sign == '-' else 1)*int(a or '1')
    assert f.curvature() == 0
    return f.reduced()


def verify_dt():
    lines = (here / "census.tsv").read_text().splitlines()
    stats = {}
    for line in lines:
        index, dt, mask, text = line.split()
        pd = pd_from_dt(dt, int(mask))
        n = len(pd)
        ref = read_jones(text)
        with_root = []
        for i in range(n):
            t = cut(pd, i)
            v = closure(t)
            assert v.curvature() == 0 and v.reduced() in (ref, ref[::-1])
            result = classify(t)
            assert result is not None
            if result:
                with_root.append(i+1)
        assert with_root
        stats.setdefault(n, []).append(len(with_root))
        print(index, dt, len(with_root), "of", n)
    assert [len(stats[n]) for n in (17, 18, 19)] == [2, 9, 41]
    for n, counts in stats.items():
        print(n, "crossings, count by successful cuts", dict(sorted(Counter(counts).items())))


if __name__ == "__main__":
    assert __debug__
    # Independent state enumeration at the two Note 17 cuts.
    for pd in (cc["NEG"], cc["POS"]):
        assert cut(pd, 3) == cc["crossing_complement"](pd, 3)
    if len(sys.argv) > 1:
        verify_pd(sys.argv[1])
    else:
        verify_dt()
