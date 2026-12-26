"""Exact folded and reduced Burau traces, then a finite-field third-color test.

The word pairs are CIA-40 / CIA-45 of the local B4 manuscript.
Run with Python 3.8 or later. No dependencies.
"""
from itertools import product


def expand(sequence):
    word = []
    for token in sequence.split():
        a = int(token[1:])
        word += [3, 2] + [-1]*a if token[0] == 'X' else [-1, -2] + [3]*a
    return word


def writhe(word):
    return sum(1 if i > 0 else -1 for i in word)


def is_knot(word):
    pi = list(range(4))
    for i in map(abs, word):
        pi[i-1], pi[i] = pi[i], pi[i-1]
    i = 0
    for _ in range(3):
        i = pi[i]
        if i == 0:
            return False
    return pi[i] == 0


def burau(word, t, size):
    """Return t^number_of_negative_letters times the trace at integer t."""
    m = [[int(i == j) for i in range(size)] for j in range(size)]
    for s in reversed(word):
        i = (abs(s)-1) % size
        r = [-t*x if s > 0 else -x for x in m[i]]
        if i:
            r = [x+t*y for x, y in zip(r, m[i-1])]
        if i+1 < size:
            r = [x+y for x, y in zip(r, m[i+1])]
        if s < 0:
            m = [[t*x for x in row] for row in m]
        m[i] = r
    return sum(row[i] for i, row in enumerate(m))


p, v = 101, 2


def vp(n):
    return pow(v, n, p)


def apply(state, matrix, i):
    out = {}
    for w, value in state.items():
        for pair, a in matrix[w[i:i+2]].items():
            z = w[:i] + pair + w[i+2:]
            out[z] = (out.get(z, 0) + a*value) % p
    return out


def fused(sign):
    # Note 15A, fundamental R and inverse. Binary strings give tensor bases.
    a, b = vp(-sign), vp(1)-vp(-3)
    r = {
        '00': {'00': vp(sign)}, '11': {'11': vp(sign)},
        '01': {'10': a, '01': b if sign > 0 else 0},
        '10': {'01': a, '10': 0 if sign > 0 else vp(-1)-vp(3)}
    }
    sym = {'0': {'00': 1}, '1': {'01': 1, '10': vp(-2)}, '2': {'11': 1}}
    for col in sym.values():
        col2 = apply(col, r, 0)
        assert all(col2.get(w, 0) == vp(sign)*x % p for w, x in col.items())
    lift = {i+j: {a+b: x*y % p for a,x in sym[i].items()
                  for b,y in sym[j].items()} for i,j in product(sym, repeat=2)}
    g = {}
    for k, col in lift.items():
        for i in (1, 0, 2, 1):
            col = apply(col, r, i)
        g[k] = {}
        for j, basis in lift.items():
            c = col.get(next(iter(basis)), 0)
            if c:
                g[k][j] = c
            assert all(col.get(w, 0) == c*x % p for w,x in basis.items())
    return g


cross = {s: fused(s) for s in (1, -1)}


def third(word):
    total = 0
    for digits in product('012', repeat=4):
        w = ''.join(digits)
        state = {w: 1}
        for i in reversed(word):
            state = apply(state, cross[1 if i > 0 else -1], abs(i)-1)
        total += vp(16-4*sum(map(int, w))) * state.get(w, 0)
    return total * vp(-8*writhe(word)) * pow(vp(4)+1+vp(-4), -1, p) % p


def second(word):
    t = vp(-4)
    e = writhe(word)
    n = sum(i < 0 for i in word)
    A, B = [burau(word, t, d) * pow(t, -n, p) % p for d in (2,3)]
    c = (1+t+t*t)*B+t*A+pow(t,-1,p)+1+t+t*t+t**3
    return pow(t, (e-1)//2, p)*c*pow(1+t,-1,p) % p


if __name__ == '__main__':
    for signs in product((1,-1),repeat=3):
        u = [i*s for i, s in enumerate(signs, start=1)]
        assert second(u) == third(u) == 1
    print("v=2 modulo 101, t=v^(-4) =", vp(-4), "  Eight signed stabilizations give V=J3=1.")
    for x, y in [
        ('X0 X0 Y2 Y1 X1 Y0 X1 Y0', 'X0 X0 Y2 X2 X2 Y1 Y0'),
        ('Y0 Y0 X2 X1 Y1 X1', 'X0 Y0 Y0 X2 Y0 Y2 X1')
    ]:
        a, b = expand(x), expand(y)
        assert is_knot(a) and is_knot(b) and writhe(a) == writhe(b)
        m = max(sum(i < 0 for i in w) for w in (a,b))
        D = m + max(sum(i > 0 for i in w) for w in (a,b))
        for d in (2,3):
            for t in range(1, D+2):
                z = [burau(w,t,d)*t**(m-sum(i < 0 for i in w)) for w in (a,b)]
                assert z[0] == z[1]
        assert second(a) == second(b) != 1
        values = [third(w) for w in (a,b)]
        print(x,'versus',y,'  e =',writhe(a),' D =',D,' V =',second(a),' J3 =',values)
        assert values[0] != values[1]
