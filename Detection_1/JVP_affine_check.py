#!/usr/bin/env python3
"""Exact matrix checks for the affine obstruction on a post-center disk.

Run with Python 3, SymPy, and assertions enabled. The orbit and geometric
arguments for arbitrary words are in the accompanying proof.
"""
from sympy import I, Matrix, cancel, diag, eye, symbols


def check():
    t = symbols("t")
    X = Matrix([[-t, t+1, 0, 0], [0, 1/t, 0, 0],
                [-t, t, t**2, 0], [0, 1, 0, -t]])
    Y = X.extract([0, 2, 1, 3], [0, 2, 1, 3])
    Z = Matrix([[t**2, 1-t**2, 0, 1-t**2], [0, 1/t, 0, 0],
                [0, 0, t**2, 1-t], [0, 0, 0, 1/t]])
    simplify = lambda M: M.applyfunc(cancel)
    assert simplify(X*Y*X - Y*X*Y).is_zero_matrix
    assert Z.subs(t, 1) == eye(4)
    A, B, D = X**2, Y**2, (X*Y*X)**2
    assert simplify(A*Y*A*Y - D).is_zero_matrix
    assert simplify(B*X*B*X - D).is_zero_matrix
    for L, index in [(A, 2), (B, 1), (D, 3)]:
        assert L.subs(t, 1) == eye(4)
        assert L.diff(t).subs(t, 1)[1:, 0] == -eye(4)[1:, index]

    basis = Matrix([[1+I, -1+I, 1], [0, I, 0], [1, 0, 0]])
    basis4 = diag(basis, 1)
    h = basis4.inv()[2, :]
    assert simplify(h) == Matrix([[1, -1-I, -1-I, 0]])
    for L in (X, Y, Z):
        assert simplify(h*L.subs(t, I) + h).is_zero_matrix
        assert cancel(L.det()).subs(t, 1) in [1, -1]
        assert cancel(L.det()).as_coeff_exponent(t)[0] in [1, -1]

    scaled = basis * diag(I-1, I-1, 1)
    for L, expected in [(A, [[-1, 2, 1], [0, -1, 0], [0, 0, 1]]),
                        (B, [[-1, 0, 0], [-2, -1, -I], [0, 0, 1]])]:
        assert L[:3, 3].is_zero_matrix
        assert simplify(scaled.inv()*L[:3, :3].subs(t, I)*scaled) == Matrix(expected)

    fixed = Matrix([(-1+I)/2, (1+I)/2])
    for L, linear, offset in [
        (A**2, Matrix([[1, -4], [0, 1]]), Matrix([2+2*I, 0])),
        (B**2, Matrix([[1, 0], [4, 1]]), Matrix([0, 2-2*I])),
    ]:
        M = basis.inv()*L[:3, :3]*basis
        assert simplify(M.subs(t, I)) == diag(linear, 1)
        assert simplify(M.diff(t).subs(t, I)[:2, 2]) == offset
        assert simplify(linear*fixed + offset - fixed).is_zero_matrix
    print("Post-center derivatives at 1, Gaussian affine maps at i, and derivative obstruction passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check()
