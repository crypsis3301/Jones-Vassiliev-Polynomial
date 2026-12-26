"""Exact certificate for the two identity-block insertions of adverse.md."""
from itertools import combinations
from pathlib import Path
from runpy import run_path

profile = run_path(str(Path(__file__).resolve().parents[1] / 'jones-moment-28' / 'profile.py'))
lib = profile['lib']
cut, closure = profile['cut'], profile['closure']
obstruction, check = profile['obstruction'], lib['cc']['check_pd']
source = lib['pd_from_dt']('fIPHNaDkRmgoqEjClB', 88681)
marks = (26, 56, 37)


def inverse(word):
    return [-x for x in reversed(word)]


X = [1, -2]
Z = [2, 1, 2]*2
B = [1] + inverse(Z) + [-1] + Z


def mates(pd):
    seen = {}
    result = [None]*(4*len(pd))
    for v, row in enumerate(pd):
        for i, edge in enumerate(row):
            j = 4*v+i
            if edge in seen:
                k = seen[edge]
                result[j] = k
                result[k] = j
            else:
                seen[edge] = j
    assert None not in result
    return result


def faces(m):
    seen = set()
    for i in range(len(m)):
        if i in seen:
            continue
        q = []
        while i not in seen:
            seen.add(i)
            q.append(i)
            j = m[i]
            i = 4*(j//4)+(j+1)%4
        yield q


def check_no_shortening(pd):
    m = mates(pd)
    for f in faces(m):
        assert len(f) > 1
        if len(f) == 2:
            assert all((i+m[i])%2 == 1 for i in f)


def check_base():
    check(source)
    check_no_shortening(source)
    m = mates(source)
    assert tuple(m[i] for i in marks) == (17, 18, 53)
    f = list(faces(m))
    assert [18, 57, 41, 26] in f and [19, 53, 38, 56] in f
    # Connected after deleting any two edges. All cut sizes are even.
    for ignored in combinations(range(2*len(source)), 2):
        stack, seen = [0], {0}
        while stack:
            j = stack.pop()
            for i, e in enumerate(source[j]):
                k = m[4*j+i]//4
                if e not in ignored and k not in seen:
                    seen.add(k)
                    stack.append(k)
        assert len(seen) == len(source)


def insert(word):
    m = mates(source)
    rows = [list(r) for r in source]
    h = 2*len(source)
    top = [source[i//4][i%4] for i in marks]
    for letter in word:
        i = abs(letter)-1
        a, b = top[i:i+2]
        rows.append([a, b, h+1, h] if letter > 0 else [b, h+1, h, a])
        top[i:i+2] = h, h+1
        h += 2
    for i, e in zip(marks, top):
        k = m[i]
        rows[k//4][k%4] = e
    pd = [tuple(r) for r in rows]
    check(pd)
    return pd


def scores(pd):
    vals = []
    target = lib['read_jones']('x^14-x^12+x^8-2x^6+x^4-x^2+1+x^-2-x^-4+2x^-6-x^-8+x^-12-x^-14')
    for i in range(len(pd)):
        a, b = cut(pd, i)
        v = closure((a, b))
        assert v.norm0() == 1 and v.curvature() == 0 and v.reduced() in (target, target[::-1])
        vals.append(obstruction(a, b))
    return vals


def verify(r, a, b):
    word = X + B*a + X*(r-1) + B*b + inverse(X*r)
    assert all(x+y != 0 for x, y in zip(word, word[1:]))
    pd = insert(word)
    check_no_shortening(pd)
    d = scores(pd)
    first = d[20:20+14*a]
    start = 18 + 2*r + 14*a
    second = d[start:start+14*b]
    outside = d[:20] + d[20+14*a:start] + d[start+14*b:]
    assert first == first[:14]*a
    assert second == second[:14]*b
    assert all(x < 0 for x in first)
    assert sum(first[:14]) == -117268
    if r == 4:
        assert sum(outside) == -6196954
        assert sum(second[:14]) == 166698355
    if r == 6:
        assert all(x > 0 for x in second)
        assert sum(second[:14]) == 2497804777064
    print('r a b', r, a, b, 'outside', sum(outside), 'sum', sum(d))
    if a == b == 1:
        print('first', first)
        print('second', second)
    return outside


if __name__ == '__main__':
    assert __debug__
    check_base()
    original = scores(source)
    assert sum(original) == -134
    print('original', original)
    for r in (4, 6):
        one = verify(r, 1, 1)
        assert one == verify(r, 2, 2)
        assert one[:18] == original
    import math
    assert math.gcd(117268, 166698355) == 1
    assert -6196954 - 117268*27813332 + 166698355*19566 == 0
