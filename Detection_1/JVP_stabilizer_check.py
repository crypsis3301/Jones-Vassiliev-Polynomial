#!/usr/bin/env python3
"""Exact calculation for the meridian estimate in JVP_stabilizer.tex.
Requires Python 3 and SymPy. Run without -O to enable all assertions.
"""
from itertools import combinations, product
from pathlib import Path
from ast import literal_eval
import sympy as sp

x = sp.Symbol("x")   # v^(-2)
t = x*x
delta = -x-1/x


def matchings(i, j):
    """Noncrossing perfect matchings of i,...,j-1, in increasing order."""
    if i == j:
        yield ()
        return
    for k in range(i+1, j, 2):
        for left, right in product(matchings(i+1, k), matchings(k+1, j)):
            yield ((i, k),)+left+right


def cancel(matrix):
    return matrix.applyfunc(sp.cancel)


def blocks(q):
    """Fully active meridians, exchanges, and normalized gluing row."""
    n = 2*q+2
    basis = list(matchings(0, n))
    cups = [(i, i+1) for i in range(1, n-1, 2)]
    active = [i for i, m in enumerate(basis) if not set(m).intersection(cups)]
    assert len(active) == 2**(q-1)
    assert basis[active[0]] == tuple((i, i+1) for i in range(0, n, 2))
    identity = sp.eye(len(basis))
    e = {}
    for i in range(1, n-1):
        e[i] = sp.zeros(len(basis))
        for j, mating in enumerate(basis):
            if (i, i+1) in mating:
                e[i][j, j] = delta
            else:
                pair = {i, i+1}
                others = [p for p in mating if not pair.intersection(p)]
                freed = [z for p in mating if pair.intersection(p) for z in p
                         if z not in pair]
                new = tuple(sorted(others+[(i, i+1), tuple(sorted(freed))]))
                e[i][basis.index(new), j] = 1
    f = sp.prod(identity-e[i]/delta for i, _ in cups)[:, active]
    change = sp.diag(1, *([x]*(len(active)-1)))
    columns = f*change

    def cable(word):
        motion = columns
        for i in reversed(word):
            motion = cancel((identity+x*e[i])*motion)
        motion = cancel(motion/x**2)
        block = cancel(change.inv()*motion[active, :])
        assert cancel(motion-columns*block).is_zero_matrix
        return block

    def glue(mating):
        # The projected cups on the other side need no second projection.
        parts = list(range(n))
        for a, b in basis[active[0]]+mating:
            parts = [parts[a] if i == parts[b] else i for i in parts]
        return delta**(len(set(parts))-1)

    norm = (delta-1/delta)**q
    row = cancel(sp.Matrix([[glue(m) for m in basis]])*columns/norm)
    assert row[0] == 1
    exchanges = [cable([i, i-1, i+1, i]) for i in range(2, n-2, 2)]
    matrices = [cable([n-2, n-3, n-3, n-2])]
    for exchange in reversed(exchanges):
        matrices.insert(0, cancel(exchange*matrices[0]*exchange.inv()))
    return matrices, exchanges, row


def specialization(m, d):
    """Assert pole order at most d at zero, return leading coefficient."""
    z = cancel(t**d*m).subs(x, 0)
    assert all(a.is_finite for a in z)
    return z


def pole_test(matrices, exchanges, row):
    """Terminal rows and limiting matrices for all six visit orders."""
    H = sp.diag(1, 1, 1, 1/t)
    letters = "ABCabc"
    values = matrices + [m.inv() for m in matrices]
    limits = {}
    for i, (letter, m) in enumerate(zip(letters, values)):
        z = specialization(H*m*H.inv(), 1 if i < 3 else 2)
        M = z[:2, :2]
        assert z == sp.diag(M, M) and M.rank() == 1 and M*M == M
        limits[letter] = M
    expected = [(1,0,1,0), (1,-1,0,0), (0,0,0,1),
                (0,0,-1,1), (0,1,0,1), (1,0,0,0)]
    assert [tuple(m) for m in limits.values()] == expected
    forbidden = {a+b for a,b in product(letters, repeat=2)
                 if a.lower() != b.lower() and
                 (limits[a]*limits[b]).is_zero_matrix}
    assert forbidden == set(("CB", "BA", "AC", "ab", "bc", "ca"))
    assert {a for a in letters if limits[a][:,0].is_zero_matrix} == set("Cb")
    for j, forbidden in enumerate(("Ca", "Bc")):
        assert {a for a in letters if limits[a][j,:].is_zero_matrix} == set(forbidden)

    lifts = [("", "CBA", 0, [1,0,0,0]),
             ("X", "CAB", -1, [-1,0,0,0]),
             ("y", "BCA", 1, [0,-1,0,0]),
             ("Xy", "BAC", 0, [0,1,0,0]),
             ("yX", "ACB", 2, [0,-1,0,0]),
             ("xYx", "ABC", 4, [1,0,-1,0])]
    X, Y = exchanges
    for word, order, pole, target in lifts:
        v = row
        for a in word:
            v = cancel(v*dict(X=X, x=X.inv(), Y=Y, y=Y.inv())[a])
        assert specialization(v*H.inv(), pole) == sp.Matrix([target])
        labels = list("ABC")
        crossings = {}
        for a in reversed(word):
            j = "XY".index(a.upper())
            pair = frozenset(labels[j:j+2])
            assert pair not in crossings
            crossings[pair] = -1 if a.isupper() else 1
            labels[j], labels[j+1] = labels[j+1], labels[j]
        assert ''.join(reversed(labels)) == order
        assert max([0]+list(crossings.values())) < pole+2
    for q in (1,2):
        mer, ex, r = blocks(q)
        specialization(r, 0)
        for m in mer:
            specialization(m, 1)
            specialization(m.inv(), 2)
        if q == 2:
            assert specialization(r*ex[0], -1) == sp.Matrix([[-1,0]])
            assert specialization(r*ex[0].inv(), 1) == sp.Matrix([[0,-1]])
    print("Checked six leading matrices, all terminal lifts and proper restrictions.")


def separation(R, Q):
    """Project onto im R along ker Q. Use an invertible minor of QR."""
    QR = cancel(Q*R)
    pairs = list(combinations(range(4), 2))
    for rows, cols in product(pairs, repeat=2):
        minor = QR.extract(rows, cols)
        if sp.cancel(minor.det()):
            return cancel(R[:, cols]*minor.inv()*Q[rows, :])
    raise ArithmeticError("rank below two")


def weight(L, at_zero=False):
    """Three times the base-2 log of the weighted matrix norm."""
    p = [0, 0, 0, 3] if at_zero else [0, 1, 2, 0]

    def term(i, j):
        f = L[i, j]
        if at_zero:
            f = sp.cancel(f.subs(x, 1/x))
        a, b = f.as_numer_denom()
        return sp.Rational(3, 2)*(sp.degree(a, x)-sp.degree(b, x))+p[i]-p[j]

    return max(term(i, j) for i, j in product(range(4), repeat=2) if L[i, j])


def verify():
    I = sp.eye(4)
    matrices, exchanges, row = blocks(3)
    pole_test(matrices, exchanges, row)
    # Check the integral specialization entered in the C++ verifier.
    cpp = Path(__file__).with_name('JVP_stabilizer_search.cpp').read_text()
    array = cpp.split('positive[3][4][4] =', 1)[1].split(';', 1)[0]
    data = literal_eval(array.strip().replace('{', '[').replace('}', ']'))
    assert len(data) == len(matrices)
    for m, a in zip(matrices, data):
        assert cancel((2*t*m).subs(x, sp.sqrt(2))) == sp.Matrix(a)
    print("Checked the three integral matrices used by the finite search.")
    P = [cancel((t*R-I)/(t**3-1)) for R in matrices]
    P += [I-R for R in P]
    for R in P:
        assert cancel(R*R-R).is_zero_matrix and sp.cancel(R.trace()) == 2
    assert P[2][:, [0, 2]] == I[:, [0, 2]]
    order = ('A', 'B', 'C', 'a', 'b', 'c')
    print('row R, column Q, entries 3 log2 ||projection onto im R along ker Q||')
    print(' ', *order)
    for r, R in enumerate(P):
        row = []
        for q, Q in enumerate(P):
            if r % 3 == q % 3:
                row.append('-')
                continue
            L = separation(R, Q)
            assert cancel(L*R-R).is_zero_matrix
            assert cancel(L*(I-Q)).is_zero_matrix
            m = weight(L)
            high = (q == (r+1) % 3 if r < 3 else q == 3+(r-1) % 3)
            assert m == 7 if high else 0 <= m <= 1
            # At zero the two dominant eigenprojections are interchanged.
            rr, qq = (r+3) % 6, (q+3) % 6
            high_zero = (qq == (rr+1) % 3 if rr < 3 else qq == 3+(rr-1) % 3)
            assert weight(L, at_zero=True) == (6 if high_zero else 0)
            row.append(str(m))
        print(order[r], *row)
    print('Checked all 24 dual projection norms at zero.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run Python without -O")
    verify()
