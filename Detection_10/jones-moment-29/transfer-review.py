"""A two-dimensional tensor check of the three partial braid closures.

Read words in drawing order, bottom to top.  Exponents in the tensor
calculation are powers of x=A^(-2).  Reports use t=x^2 throughout.
No diagram code, Jones routines, or matrices from other scripts are used.
"""
from math import gcd, prod, factorial


def inverse(word):
    return [-i for i in reversed(word)]


def commutator(g, h):
    return g + h + inverse(g) + inverse(h)


a = [-1, 2, 1, 3, -2, -3] * 4
b = [2, 2, 1, -2, -2, -3, -3, 2, -1, -1, -1, -2, 3, -2, 1, 2, 2, -3,
     -3, -1, -2, -2, 1, -2, -2, 1, 3, -2, 3, 2, 2, 2, 1, -2, 3, -2,
     1, -2, -2, 1, 3, 3, 2, -3]
alpha = ('1213221313222131221312213131232112322131232213132221312213'
         '1222131232213123221312321131313221312213122213221313212131'
         '3212131232113221332213322131232113212131321213132213222131')
c = inverse([1, 2, 3, 1, 2, 1])*29 + list(map(int, alpha))
F = [1, -3]


def follow(word, omit=0):
    order = [1, 2, 3, 4]
    reduced, counts = [], {}
    for s in word:
        i, sign = abs(s)-1, 1 if s > 0 else -1
        pair = tuple(sorted(order[i:i+2]))
        counts[pair] = counts.get(pair, 0) + sign
        if omit not in pair:
            reduced.append(sign * (i + 1 - (omit in order[:i])))
        order[i:i+2] = reversed(order[i:i+2])
    assert order == [1, 2, 3, 4]
    return {k: v for k, v in counts.items() if v}, reduced


def push(out, state, p, shift, sign):
    q = out.setdefault(state, {})
    for n, value in p.items():
        q[n+shift] = q.get(n+shift, 0) + sign*value
        if not q[n+shift]:
            del q[n+shift]


def act(vec, word):
    """Use the two local R matrices after dropping the A scalar."""
    for s in word:
        i, sign = abs(s)-1, 1 if s > 0 else -1
        next_vec = {}
        for state, p in vec.items():
            pair = state[i:i+2]
            if pair[0] == pair[1]:
                push(next_vec, state, p, 0, 1)
            else:
                swapped = state[:i] + pair[::-1] + state[i+2:]
                push(next_vec, swapped, p, sign, 1)
                if pair == ('10' if sign == 1 else '01'):
                    push(next_vec, state, p, 0, 1)
                    push(next_vec, state, p, 2*sign, -1)
        vec = {k: v for k, v in next_vec.items() if v}
    return vec


def block(word, vec):
    # C = |01> - x |10>, D = <10| - x^-1 <01|.
    expanded, out = {}, {}
    for state, p in vec.items():
        push(expanded, '01'+state, p, 0, 1)
        push(expanded, '10'+state, p, 1, -1)
    for state, p in act(expanded, word).items():
        if state[3:] == '10':
            push(out, state[:3], p, 0, 1)
        elif state[3:] == '01':
            push(out, state[:3], p, -1, -1)
    return {k: v for k, v in out.items() if v}


def jet(p, r, point=1):
    return sum(v * prod(range(i-r+1, i+1)) // factorial(r)
               * (point if (i-r) % 2 else 1) for i, v in p.items())


def order(p, point):
    for r in range(max(p)-min(p)+1):
        v = jet(p, r, point)
        if v:
            return r, v
    raise AssertionError('nonzero Laurent polynomial expected')


def columns(word):
    return [act({state: {0: 1}}, word) for state in ('100', '010', '001')]


def test_deletions():
    # This rank-one coordinate detects the unique triple bracket.
    test = columns(commutator([1, 1], [2, 2]))[0]['001']
    assert order(test, 1) == (2, 4)
    for i in range(1, 5):
        _, reduced = follow(c, i)
        for index, col in enumerate(columns(reduced)):
            for j, state in enumerate(('100', '010', '001')):
                p = col.get(state, {})
                assert [jet(p, r) for r in range(3)] == [int(j == index), 0, 0]
    print('Four strand deletions of c passed through degree two.')


def channels(w):
    v1 = {'010': {0: 1}, '100': {1: -1}}
    v2 = {'001': {0: 1}, '010': {1: -1}}
    assert block(w, v1) == v1
    mu = block(w, {'000': {0: 1}})['000']
    lam = block(w, v2)['001']
    assert all(n % 2 == 0 for n in (*lam, *mu))
    return [{n//2: v for n, v in q.items()} for q in (lam, mu)]


def main():
    assert not follow(b)[0] and not follow(c)[0]
    test_deletions()
    supports = {2: ((-10, 8), (-9, 8)), 3: ((-25, 24), (-24, 24)),
                5: ((-118, 116), (-117, 116))}
    low = {2: 2**5, 3: -3**3, 5: 2**3 * 5**15}
    exceptional = {2: {2: (-3, -3)}, 3: {3: (-9, -9)},
                   5: {2: (-116, -112), 5: (-15, -14)}}
    at_minus_one = {2: 408, 3: -3249072, 5: 5471849419075845275546419200000000}
    for p, g, degree, lead in [(2, a, 1, 4), (3, b, 2, 12),
                               (5, c + [-s for s in c], 4, -480)]:
        w = commutator(g, F)
        counts, _ = follow(w)
        assert counts == ({(1, 3): 8, (2, 4): -8} if p == 2 else {})
        assert not sum((-1)**(i+j) * v for (i, j), v in counts.items())
        assert not sum(1 if s > 0 else -1 for s in w)
        print('p =', p, 'length =', len(w))
        pair = channels(w)
        for index, (name, q, scale) in enumerate(zip(('lambda', 'mu'), pair, (-2, 1))):
            data = (min(q), max(q), q[min(q)], q[max(q)], gcd(*q.values()),
                    order(q, 1), order(q, -1))
            print(name, data)
            assert data[:2] == supports[p][index]
            assert q[min(q)] == p * low[p] * (-1)**index
            assert order(q, 1) == (degree, scale*lead)
            assert jet(q, 0, -1) == at_minus_one[p]**(2-index)
            assert gcd(*q.values()) == p
        for prime, expected in exceptional[p].items():
            reduced_min = tuple(min(i for i, v in q.items() if (v//p) % prime) for q in pair)
            print('Normalized least exponents modulo', prime, reduced_min)
            assert reduced_min == expected


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O.')
    main()
