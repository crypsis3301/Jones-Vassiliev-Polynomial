#!/usr/bin/env python3
"""Exact matrix checks for all three remaining types of separating curve."""
from sympy import Matrix, cancel, eye, symbols


def verify():
    t = symbols("t")
    X = Matrix([[-t, t+1, 0, 0], [0, 1/t, 0, 0],
                [-t, t, t**2, 0], [0, 1, 0, -t]])
    Y = X.extract([0, 2, 1, 3], [0, 2, 1, 3])
    Z = Matrix([[t**2, 1-t**2, 0, 1-t**2], [0, 1/t, 0, 0],
                [0, 0, t**2, 1-t], [0, 0, 0, 1/t]])
    U = Matrix([[-t, 0], [-t, t**2]])
    W = Matrix([[t**2, 1-t**2], [0, 1/t]])
    zero = lambda M: M.applyfunc(cancel).is_zero_matrix
    assert zero(W*U*W*U - t**4*eye(2))
    P = (W - eye(2)/t)/(t**2 - 1/t)
    Q = U*P*U.inv()
    assert zero(P*P - P) and cancel(P.trace()) == 1
    assert cancel((P*Q).trace() - t**2/(1+t+t**2)**2) == 0

    D, J = (X*Y*X)**2, Z*Y*Z*Y
    e, f, g, h = [eye(4)[:, j] for j in range(4)]
    for left, right, basis in [
        (Y**2, Z, e.row_join(f)),
        (X**2, J*Z.inv(), e.row_join(g)),
        (D*X**-2, Z, ((1+t)*e+g).row_join((1+t)*h)),
    ]:
        assert zero(left*basis - basis*U**2)
        assert zero(right*basis - basis*W)
        assert basis.subs(t, 1).rank() == 2

    gram9 = Matrix([[9, -6, -6, -4], [-6, 12, 4, 0],
                    [-6, 4, 12, 0], [-4, 0, 0, 8]])
    perms = [eye(4), X, Y, X*Y, Y*X, X*Y*X]
    columns = [gram9*L.subs(t, 1)*e for L in perms]
    assert [v[0] for v in columns] == [9, -3, -3, 1, 1, 5]
    assert [v[3] for v in columns] == [-4, 4, 4, -4, -4, 4]
    traveler_b = Y*Z*Y.inv()
    traveler_a = X*traveler_b*X.inv()
    assert zero(D*Z*traveler_b*traveler_a - t**6*eye(4))
    pairs = "AB AC BC AM BM CM AE BE CE ME".split()
    table = []
    for pair in pairs:
        side = set(pair) if "E" not in pair else set("ABCM") - set(pair)
        link = lambda x, y: int(x in side and y in side)
        table.append([link(x,"M") - link(x,y) for x,y in ("AB","AC","BC")])
    assert Matrix(table).T == Matrix([
        [-1,0,0,1,0,0,0,1,0,-1],
        [0,-1,0,1,0,0,0,0,1,-1],
        [0,0,-1,0,1,0,0,0,1,-1],
    ])
    for j, row in enumerate(table):
        if not any(row):
            assert pairs[j] in ("AE", "CM")
            continue
        for k in range(j):
            if any(table[k]) and set(pairs[j]).isdisjoint(pairs[k]):
                assert Matrix([row, table[k]]).rank() == 2
    print("Two-plane identities, packet twists, and all six projection tests passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    verify()
