"""Check the corrected companion construction. Run with python3 -IB word11_check.py."""
from itertools import product

L, R = 'L', 'R'


def inverse(word):
    return [(x, -n) for x, n in reversed(word)]


def comm(u, v):
    return u + v + inverse(u) + inverse(v)


def runs(word):
    out = []
    for x, n in word:
        if not n:
            continue
        if out and out[-1][0] == x:
            n += out.pop()[1]
        if n:
            out.append((x, n))
    return out


def tree(k, delete=None):
    def leaf(x, i, a):
        return [(x, 8*i*a)] if i != delete else []

    def node(x, i, size, a):
        y = R if x == L else L
        if size == 2:
            u, v = leaf(y, i, a), leaf(x, i+1, a)
        else:
            u = node(y, i, size//2, a)
            v = node(y, i+size//2, size//2, -a)
        return [(x, 4*a)] + comm(u, v) + [(x, -4*a)]

    assert k >= 4 and k & (k-1) == 0
    return comm(node(R, 1, k//2, 1), node(R, k//2+1, k//2, -1))


def matrix(word):
    a, b, c, d = 1, 0, 0, 1
    for x, n in word:
        if x == L:
            a, c = a+n*b, c+n*d
        else:
            b, d = b+n*a, d+n*c
    return a, b, c, d


def euclidean(x, y):
    """Recover positive runs from the primitive vector, independently of braid rewriting."""
    out = []
    assert 0 < x < y and y % 2
    while x:
        if x < y:
            n = (y-1)//x
            out.append((L, n))
            y -= n*x
        else:
            n = x//y
            out.append((R, n))
            x -= n*y
    assert y == 1 and out[0][0] == L and out[-1][0] == R
    return out


def writhe(word):
    # Directions at the top (12)(34) are constrained also by bottom (14)(23).
    directions = [1, -1, 1, -1]
    order = list(range(4))
    total = 0
    for x, n in word:
        i = 0 if x == R else 1
        a, b = order[i:i+2]
        total += (n if x == R else -n) * directions[a] * directions[b]
        if n % 2:
            order[i:i+2] = b, a
    assert order == list(range(4))
    return total


def length(word):
    return sum(abs(n) for _, n in word)


def verify(k, max_m):
    raw = tree(k)
    word = runs(raw)
    w = length(word)
    s = sum(a*b < 0 for (_, a), (_, b) in zip(word, word[1:])) + 1
    assert word[0] == word[-1] == (R, 4)
    assert min(abs(n) for _, n in word) >= 4
    assert w == length(raw) == 4*k*k*(k+1) + 8*(k*k-4)//3
    assert s == (k*k-1)//3
    assert all(not runs(tree(k, delete=j)) for j in range(1, k+1))
    total = 0
    for m in range(8, max_m+1):
        seen = set()
        for bits in product('LR', repeat=m-8):
            g = runs((x, 1) for x in 'LRRR' + ''.join(bits) + 'LLLL')
            full = g + word + inverse(g)
            a, x, b, y = matrix(full)
            p = euclidean(x, y)
            assert p[:len(g)] == g
            assert length(p) == 2*m-1+w-s
            assert writhe(full) == 0 and writhe(p) == 2
            assert matrix(p + [(L, -2)]) == (a, x, b, y)
            assert (x, y) not in seen
            seen.add((x, y))
        assert len(seen) == 2**(m-8)
        total += len(seen)
    print(f'k={k} w={w} s={s} m=8..{max_m} verified {total} choices')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('run with assertions enabled')
    for k, m in [(4, 15), (8, 14), (16, 12), (32, 9)]:
        verify(k, m)
