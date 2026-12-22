#!/usr/bin/env python3
"""Check the finite identities in JVP_meridian.tex with exact SymPy arithmetic.

The optional parity_components routine implements the shift test of Theorem 3.
Syllables are supplied in traversal order, starting at the upper cups.
"""
from itertools import product
from functools import lru_cache
import sympy as s

x, t = s.symbols('x t')
delta = -x - 1/x
S = 1 + t + 1/t
phi3 = t**2 + t + 1


def clean(m):
    return m.applyfunc(s.cancel)


def matchings(i, end):
    if i == end:
        yield ()
        return
    for j in range(i+1, end, 2):
        for a, b in product(matchings(i+1, j), matchings(j+1, end)):
            yield ((i, j),) + a + b


def glue(p, q):
    groups = [set(pair) for pair in p]
    for i, j in q:
        a, b = [next(g for g in groups if k in g) for k in (i, j)]
        if a != b:
            groups.remove(b)
            a.update(b)
    return delta**(len(groups) - 1)


def laurent(m):
    """Express a matrix Laurent in even powers of x as a matrix in t."""
    def convert(entry):
        entry = s.cancel(entry)
        result = s.expand(entry).subs(x**2, t)
        assert x not in result.free_symbols
        assert s.cancel(result.subs(t, x**2)-entry) == 0
        return result
    return m.applyfunc(convert)


def diagrams(posts):
    """Return the full projection, its scaled columns, braid evaluator and row."""
    points = 2*posts + 2
    pairs = list(matchings(0, points))
    legs = list(range(1, 2*posts, 2))
    keep = [j for j, p in enumerate(pairs)
            if all((k, k+1) not in p for k in legs)]
    assert keep == ([0, 4] if posts == 2 else [0, 4, 8, 12])
    identity = s.eye(len(pairs))

    @lru_cache(None)
    def e(k):
        matrix = s.zeros(len(pairs))
        for j, p in enumerate(pairs):
            if (k, k+1) in p:
                matrix[j, j] = delta
            else:
                untouched = [a for a in p if k not in a and k+1 not in a]
                partners = {i for pair in p if pair not in untouched for i in pair}
                new = untouched + [(k, k+1), tuple(sorted(partners - {k, k+1}))]
                matrix[pairs.index(tuple(sorted(new))), j] = 1
        return matrix

    projection = clean(s.prod(identity - e(k)/delta for k in legs))
    scale = s.diag(1, *([x]*(len(keep)-1)))
    basis = clean(projection[:, keep]*scale)

    def braid(*word):
        image = basis
        for k in reversed(word):
            image = clean((identity + x*e(k))*image)
        image = clean(image / x**(len(word)//2))
        coords = clean(scale.inv()*image[keep, :])
        assert clean(basis*coords - image).is_zero_matrix
        return laurent(coords)

    N = (1 + x**2 + x**(-2))/delta
    row = s.Matrix([[glue(pairs[0], p) for p in pairs]])
    # Clear the row denominator before converting to Laurent coordinates.
    scaled = laurent(row*basis*(1+x**2+x**(-2))**(posts-1)/N**posts)
    return pairs, projection, basis, braid, scaled/S**(posts-1)


def support(m, low, high):
    for entry in m:
        if entry == 0:
            continue
        f = s.Poly(s.cancel(entry*t**(-low)), t, domain=s.ZZ)
        assert f.degree() <= high-low


def at_root(m):
    """Reduce a Laurent matrix modulo t^2+t+1 using exact rational arithmetic."""
    def reduce(entry):
        n, d = s.fraction(s.cancel(entry))
        return s.rem(n*s.invert(d, phi3, t), phi3, t)
    return m.applyfunc(reduce)


def adj(m):
    return at_root(m.T.subs(t, t**2))


def check():
    pairs2, _, basis2, braid2, lam = diagrams(2)
    pairs3, f3, basis3, braid3, row = diagrams(3)
    inc = s.zeros(14, 5)
    for j, p in enumerate(pairs2):
        inc[pairs3.index(p + ((6, 7),)), j] = 1
    assert clean(f3*inc*basis2 - basis3[:, [0, 2]]).is_zero_matrix
    X2 = braid2(2, 1, 3, 2)
    right = braid2(4, 3, 3, 4)/t**2
    left = clean(X2*right*X2.inv())
    assert clean(X2 - s.Matrix([[-t, 0], [-t, t**2]])).is_zero_matrix
    assert clean(lam - s.Matrix([[1, -(1+t)/S]])).is_zero_matrix
    assert clean(right - s.Matrix([[1, t**(-2)-1], [0, t**(-3)]])).is_zero_matrix
    assert clean(left - s.Matrix([[1-t**(-1)+t**(-3), t**(-1)-t**(-3)],
                                  [1-t**(-1), t**(-1)]])).is_zero_matrix
    for gluing in (lam, lam*X2.inv()):
        support(S*gluing, -2, 1)
    for M in (left, right):
        support(M, -3, 3)
        support(M.inv(), -3, 3)
        p = clean((t**2*M-s.eye(2)/t)/(t**2-1/t))
        assert clean(p*p-p).is_zero_matrix
        for branch in (p, s.eye(2)-p):
            support(S*branch, -1, 1)

    expected = [s.Matrix([[1, -1], [1, -1]]), s.Matrix([[0, t], [0, 0]])]
    for M, value in zip((left, right), expected):
        p = clean((t**2*M-s.eye(2)/t)/(t**2-1/t))
        assert at_root(t**2*S*p) == value
        assert at_root(M).subs(t, 1).applyfunc(lambda n: n % 3) == s.eye(2)
    assert at_root(t**4*S*lam) == s.Matrix([[0, 1]])
    assert at_root(t**4*S*lam*X2.inv()) == s.Matrix([[-t, t]])
    for sign, target in ((1, -t), (-1, 1)):
        b = (1-t**(3*sign))/(1+t**sign)
        assert at_root(s.Matrix([S*(1-t)*(1-b)/b]))[0] == target
    print('Checked the pair residues and inactive factors for both signs.')

    X = braid3(2, 1, 3, 2)
    Y = braid3(4, 3, 5, 4)
    C = braid3(6, 5, 5, 6)
    I = s.eye(4)
    assert X == s.Matrix([[-t, t+1, 0, 0], [0, 1/t, 0, 0],
                          [-t, t, t**2, 0], [0, 1, 0, -t]])
    assert Y == X.extract((0, 2, 1, 3), (0, 2, 1, 3))
    assert C == s.Matrix([[t**2, 1-t**2, 0, 1-t**2], [0, 1/t, 0, 0],
                          [0, 0, t**2, 1-t], [0, 0, 0, 1/t]])
    assert clean(S**2*row - s.Matrix([[S**2, -(1+t)*S, -(1+t)*S,
                                        -t**2-t-1-1/t]])).is_zero_matrix
    B = clean(Y*C*Y.inv())
    A = clean(X*B*X.inv())
    residues = []
    for z, width in zip((A, B, C), (1, 2, 1)):
        p = clean((z - I/t)/(t**2-1/t))
        assert clean(p*p-p).is_zero_matrix and p.rank() == 2
        for branch in (p, I-p):
            support(S*branch, -width, width)
        residues.append(at_root(t**2*S*p))
        assert at_root(t**2*S*(I-p)) == -residues[-1]
    for sign in (-1, 1):
        b = (1-t**(3*sign))/(1+t**sign)
        support([S*(1-t)/b, S*(1-t)*(1-b)/b], -1, 2)
    print('Checked matching actions, lift inclusion, projectors and degree bounds.')

    E = [s.Matrix([[1, 0], [0, t**2], [0, 0], [1, 0]]),
         s.Matrix([[1, t], [1, 0], [0, 1], [0, t]]), I[:, [0, 2]]]
    H = [s.Matrix([[0, t], [t**2, 1]]), s.Matrix([[0, -t], [-t**2, 0]]),
         s.Matrix([[0, t**2], [t, 1]])]
    for M in (left, right):
        assert at_root(adj(M)*H[2]*M-H[2]).is_zero_matrix
        assert at_root(M).det().subs(t, (-1+s.I*s.sqrt(3))/2).simplify() == 1
    a, b, d = s.Matrix([[1, 0]]), s.Matrix([[0, 1]]), s.Matrix([[1, -1]])
    toward_A = s.Matrix([[1, t], [-t**2, 0]])
    transition = {(2, 0): (toward_A, d), (0, 2): (t*s.Matrix([[1, t**2], [-t, 0]]), d),
                  (2, 1): (s.diag(1, -t), b),
                  (1, 2): (t*s.Matrix([[1, t], [0, -t**2]]), b),
                  (1, 0): (toward_A, a),
                  (0, 1): (-t**2*s.Matrix([[0, 1], [-t, 0]]), b)}
    for (i, j), (M, loss) in transition.items():
        assert at_root(residues[j]*E[i]-E[j]*M).is_zero_matrix
        assert at_root(H[i]-adj(M)*H[j]*M-loss.T*loss).is_zero_matrix
        assert not at_root(s.Matrix([M.det()])).is_zero_matrix
        assert at_root(transition[j, i][1]*M*loss.nullspace()[0]).is_zero_matrix
        assert loss != transition[i, 3-i-j][1]
    print('Checked all six transitions, exact Hermitian losses and reverse lines.')

    kernels = [[a, d, a, None, b, None], [b, d, None, d, None, a],
               [None, None, b, d, a, a]]
    for index, R in enumerate((I, X, Y, X*Y, Y*X, X*Y*X)):
        final = clean(S**2*row*R.inv())
        support(final, -4, 2)
        D = [C, C, B, A, B, A][index]
        assert clean(R*C*R.inv()-D).is_zero_matrix
        for i in range(3):
            value = at_root(t**4*final*E[i])
            kernel = kernels[i][index]
            assert (value == s.zeros(1, 2)) == (kernel is None)
            if kernel is not None:
                line = kernel.nullspace()[0]
                assert (value*line).is_zero_matrix
                assert at_root(line.T*H[i]*line)[0] in (0, 1)
    print('Checked all 18 terminal kernels, labels and line values.')


def parity_components(word, windings, upper_length=0):
    """Return (min shift, max shift, even count - odd count) in each component.

    For example use word=[('A',12), ('C',12), ('B',12)], windings=(0,0,0).
    Input must satisfy the trimming hypotheses for the intended terminal order.
    A nonzero third entry rules out a Jones unit for those data.
    """
    assert set(i for i, j in word) == set('ABC') and all(j for i, j in word)
    assert word[0][0] != 'C' and all(word[r][0] != word[r-1][0] for r in range(1, len(word)))
    L = 2*len(word) + 2*sum(i == 'B' for i, j in word) + 9 + 6*upper_length
    shifts = [(0, 0)]
    for bits in product((0, 1), repeat=3):
        active = {i for i, bit in zip('ABC', bits) if bit}
        offset = 2*sum(b*k for b, k in zip(bits, windings))
        powers = [j for i, j in word if i in active] if len(active) >= 2 else []
        for choices in product((0, 1), repeat=len(powers)):
            shift = offset - 3*sum(c*j for c, j in zip(choices, powers))
            weight = (-1)**sum(choices) if len(active) == 3 else 0
            shifts.append((shift, weight))
    groups = []
    for shift, weight in sorted(shifts):
        if not groups or shift - groups[-1][1] > L:
            groups.append((shift, shift, weight))
        else:
            first, _, total = groups[-1]
            groups[-1] = (first, shift, total+weight)
    return groups


if __name__ == '__main__':
    check()
    sample = [('A', 12), ('C', 12), ('B', 12)]
    assert [row[-1] for row in parity_components(sample, (0, 0, 0))] == [-1, 3, -3, 1]
    print('Checked sample parity obstruction.')
