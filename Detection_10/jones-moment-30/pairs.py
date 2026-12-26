"""Check the base cases and examples of pairs.md from the Detection_10 directory."""
from collections import Counter
from fractions import Fraction
from math import gcd
from pathlib import Path
from runpy import run_path


base = Path(__file__).resolve().parents[1]
old = run_path(str(base/'jones-moment-29'/'adverse.py'))
profile = old['profile']
cc = old['lib']['cc']
cut = profile['cut']


def standard(m):
    """Closed form for the standard (12)^m in the proof."""
    k, r = divmod(m, 3)
    assert k >= 1 and r in (1, 2)
    a = {1: 1, 2*m-1: -1}
    b = {2*m: -1}
    for j in range(k):
        s = 2*r+6*j
        a[s+1] = -1
        a[s+3] = 1
        b[s-2] = 1
        b[s] = -1
    return a, b


def braid(word):
    """PD with first pairing E, second pairing I, for each positive letter."""
    top = [0, 1, 2]
    rows = []
    for j, letter in enumerate(word):
        h, i = 3+2*j, int(letter)-1
        a, b = top[i:i+2]
        rows.append((a, b, h+1, h))
        top[i:i+2] = h, h+1
    cap = dict(zip(top, range(3)))
    labels = [cap.get(e, e) for row in rows for e in row]
    rank = {e:j for j,e in enumerate(sorted(set(labels)))}
    pd = [tuple(rank[cap.get(e, e)] for e in row) for row in rows]
    cc['check_pd'](pd)
    return pd


def torus(m):
    k, r = divmod(m, 3)
    block, marked = ('212212', 1) if r == 1 else ('221221', 2)
    for j in sorted({0, 1, k}):
        pd = braid(block*j + '12'*(m-3*j))
        d = []
        for i in range(2*m):
            a, b = cut(pd, i)
            assert a + cc['Poly']({3:1})*b == {1:1, 2*m-1:-1, 2*m+3:-1}
            if i >= 6*j:
                assert (a, b) == standard(m)
            special = i < 6*j and i%6 == marked
            assert profile['sorted_distance'](a, b) == (3 if special else 1)
            d.append(profile['obstruction'](a, b))
            assert d[-1] == (-2 if special else 0)
            v = profile['closure']((a, b))
            if m%2:
                assert v.norm0() == 1 and v.curvature() == 2*(m*m-1)
            if k == 1 and i < 6*j:
                assert cc['crossing_complement'](pd, i) == (a, b)
                print('base', m, i, a, b)
        assert sum(d) == -2*j
    print('torus m', m, 'j checked', sorted({0, 1, k}))


def incidence(code, hits, exceptional, triangles, anchored):
    name, pd, text = next(x for x in profile['dt']() if x[0] == code)
    ref = old['lib']['read_jones'](text)
    mate = old['mates'](pd)
    faces = list(old['faces'](mate))
    old['check_no_shortening'](pd)
    assert [f for f in faces if len(f) == 3] == triangles
    assert all((i+mate[i])%2 for f in triangles for i in f)
    assert [13, 25, 42, 30] in faces and [29, 43] in faces
    face = [3, 6, 10, 7]
    assert [len(set(pd[i]) & set(pd[j])) for i,j in zip(face, face[1:]+face[:1])] == [1, 1, 2, 1]
    for label, i in enumerate([6, 10, 7, 3], start=12):
        assert pd[i][(pd[i].index(label)+2)%4] == label+1
    all_pairs = [cut(pd, i) for i in range(len(pd))]
    assert [i for i,p in enumerate(all_pairs) if profile['sorted_distance'](*p) == 1] == sorted(hits)
    pairs = [all_pairs[i] for i in hits]
    v = profile['closure'](pairs[0])
    assert v.reduced() in (ref, ref[::-1]) and len(v)>1
    assert v.norm0() == 1 and v.curvature() == 0
    assert all(profile['closure'](p) == v for p in all_pairs)
    indices = sorted(set().union(*(set(a) | {i+3 for i in b} for a,b in pairs)))
    x = {i:tuple(a.get(i, 0) for a,b in pairs) for i in indices}
    y = {i:tuple(-b.get(i-3, 0) for a,b in pairs) for i in indices}
    w = {i:x[i][0]-y[i][0] for i in indices}
    s = sum(w.values())
    h = Fraction(sum(i*c for i,c in w.items()), s)
    assert s == -1
    first, second = exceptional
    assert Counter(x.values())-Counter(y.values()) == Counter([first])
    assert Counter(y.values())-Counter(x.values()) == Counter([second])
    assert tuple(c+s for c in second) == first
    if anchored:
        assert h == 10 and x[h] == first and y[h] == second
        zero = (0,)*len(hits)
        for i in set(indices) | {20-j for j in indices}:
            if i != 10:
                assert x.get(i, zero) == y.get(20-i, zero)
    else:
        assert w.get(h, 0) == 0
    print(name, hits, first, second, 'predicted index', h)


if __name__ == '__main__':
    assert __debug__
    for m in range(4, 21):
        if gcd(m, 3) == 1:
            torus(m)
    incidence('fIPHNaDkRmgqoEjBlC', [3, 6, 10, 7], ((4,)*4, (5,)*4),
              [[15, 71, 33], [39, 51, 59]], False)
    incidence('fIPHNaDkRmgoqEjClB', [6, 10, 7], ((-8,-7,-7), (-7,-6,-6)),
              [[4, 32, 68]], True)
