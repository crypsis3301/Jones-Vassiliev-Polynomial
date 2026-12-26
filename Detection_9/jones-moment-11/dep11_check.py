"""Independent tests of depth.md. Run with python3 -IB jones-moment-11/dep11_check.py.

R=1, L=2. Signed runs (letter, exponent) can have either sign.
"""
from itertools import product

R, L = 1, 2


def reduce_runs(word):
    result = []
    for x, a in word:
        if result and result[-1][0] == x:
            a += result.pop()[1]
        if a:
            result.append((x, a))
    return result


def inv(word):
    return [(x, -a) for x, a in word[::-1]]


def comm(u, v):
    return reduce_runs(u + v + inv(u) + inv(v))


def wrap(word, x, n):
    return reduce_runs([(x, n)] + word + [(x, -n)])


def node(start, size, x=R, s=1, omit=0):
    y = 3-x
    m = size // 2
    if m == 1:
        a = [] if start == omit else [(y, 8*start*s)]
        b = [] if start+1 == omit else [(x, 8*(start+1)*s)]
    else:
        a = node(start, m, y, s, omit)
        b = node(start+m, m, y, -s, omit)
    return wrap(comm(a, b), x, 4*s)


def elkasapy(n):
    a, b = [(R, 1)], [(L, 1)]
    for _ in range(n):
        a, b = reduce_runs(a+b), reduce_runs(inv(a)+inv(b))
        assert comm(a, b) and len_word(a) <= 2**n
    assert all(sum(r for x, r in a if x == y) == 0 for y in (R, L))
    return a


def len_word(word):
    return sum(abs(a) for x, a in word)


def check_magnus(a, d):
    # Substitute x->1+X and y->1+Y with noncommuting X,Y modulo degree d.
    poly = {(): 1}
    for x, r in a:
        out = {}
        for u, value in poly.items():
            b = 1
            for j in range(d-len(u)):
                key = u+(x,)*j
                out[key] = out.get(key, 0) + b*value
                b = b*(r-j)//(j+1)
                if not b:
                    break
        poly = {u: v for u, v in out.items() if v}
    assert poly == {(): 1}


def candidates(a):
    scaled = [(x, 4*e) for x, e in a]
    valid = []
    for b in (4, 8, 12):
        w = wrap(scaled, L, b)
        if w[0][0] == w[-1][0] == L:
            valid.append(wrap(w, R, -4))
    assert valid
    return valid


def check_word(w):
    assert w[0] == w[-1] == (R, 4)
    assert min(abs(a) for x, a in w) >= 4
    weights = [(3-2*x)*(1 if a > 0 else -1)
               for (x, a), (y, b) in zip(w, w[1:]) if a*b < 0]
    assert sum(weights) == 0
    return len(weights)+1


def invariant(word):
    # The shear matrix, B3 exponent sum, oriented writhe and permutation.
    m, n, p, q = 1, 0, 0, 1
    e = wr = 0
    perm = [0, 1, 2]
    for x, r in word:
        if x == R:
            n += m*r
            q += p*r
        else:
            m += n*r
            p += q*r
        i = x-1
        a, b = perm[i:i+2]
        e += (3-2*x)*r
        wr += (3-2*x)*r*(-1)**(a+b)
        if r % 2:
            perm[i:i+2] = b, a
    assert perm == [0, 1, 2]
    return (m, n, p, q), e, wr


def subtract(x, y):
    assert 0 < x < y and y % 2
    word = []
    while x:
        if x < y:
            r = (y-1)//x
            word.append((L, r))
            y -= r*x
        else:
            r = x//y
            word.append((R, r))
            x -= r*y
    assert y == 1
    return word


def examples(k, n, length):
    deep = elkasapy(n)
    f, d = 0, 1
    for _ in range(n):
        f, d = d, f+d
    if d <= 13:
        check_magnus(deep, d)
    u = node(1, k)
    assert len_word(u) == 4*k*k*(k+1) + 8*(k*k-1)//3
    for j in range(1, k+1):
        assert not node(1, k, omit=j)
    count = 0
    for v in candidates(deep):
        w = comm(u, v)
        s = check_word(w)
        assert len_word(w) == 2*(len_word(u)+len_word(v))
        assert len_word(v) <= 4*(2**n)+32
        seen = set()
        for bits in product((R, L), repeat=length-8):
            g = reduce_runs((x, 1) for x in (L, R, R, R)+bits+(L,)*4)
            t = g+w+inv(g)
            mat, exp, wr = invariant(t)
            assert exp == wr == 0
            _, x, _, y = mat
            p = subtract(x, y)
            assert p[:len(g)] == g
            assert len_word(p) == 2*length-1+len_word(w)-s
            assert invariant(p)[2] == 2
            assert invariant(p+[(L, -2)]) == (mat, exp, wr)
            assert (x, y) not in seen
            seen.add((x, y))
            count += 1
    print('k', k, 'n', n, 'm', length, 'depth', d, 'checks', count)
    return count


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('run with assertions enabled')
    print('total', sum(examples(k, n, m) for k, n, m in [
        (2, 2, 13), (4, 3, 13), (8, 4, 12), (4, 5, 11), (8, 6, 11),
        (16, 7, 9), (4, 8, 11), (8, 9, 10), (16, 10, 9), (16, 11, 8)]))
