#!/usr/bin/env python3
"""Exact checks for JVP_residual.tex. Run beside JVP_conductor12_check.py.

The normal forms and theorems for unbounded words are proved in the note.
Finite word checks here are regression tests for the conventions.
"""
from itertools import product
import sympy as sp
from JVP_conductor12_check import t, X, Y, A, B, C, I


def simple(matrix):
    return matrix.applyfunc(sp.cancel)


def equal(matrix, other):
    assert simple(matrix-other) == sp.zeros(*matrix.shape)


def inv(w):
    return w[::-1].swapcase()


def reduce_free(w):
    stack = []
    for a in w:
        if stack and stack[-1] == a.swapcase():
            stack.pop()
        else:
            stack.append(a)
    return ''.join(stack)


def replace(w, **rules):
    return reduce_free(''.join(rules.get(a, a) if a.isupper()
                               else inv(rules.get(a.upper(), a.upper()))
                               for a in w))


def comm(x, y):
    return reduce_free(x+y+inv(x)+inv(y))


def check_cosets():
    # B,R,L are a free basis. A reduced word belongs to VU exactly
    # when no occurrence of B precedes an occurrence of L.
    count = 0
    for n in range(7):
        for word in product('BRLbrl', repeat=n):
            g = ''.join(word)
            if reduce_free(g) != g:
                continue
            vu = 'L' not in g.upper().partition('B')[2]
            for m, n0 in ((1, 1), (-2, 3)):
                a, b = 'R'*abs(m), 'R'*abs(n0)
                if m < 0:
                    a = inv(a)
                inner = reduce_free(replace(g, L=b+'L'+inv(b))+inv(g))
                outer = reduce_free(replace(inner, B=inv(a)+'B'+a)+inv(inner))
                assert vu == (not outer), g
            count += 1
    print(f"Partial conjugations and cosets checked on {count:,} reduced words.")


def check_matrices():
    D = simple(C*B*A)
    R = simple(B*Y**2)
    J = simple(C*R)
    L = simple(X**2)
    equal((X*Y)**3*D, t**6*I)
    equal(C*L, L*C)
    equal(C*R, R*C)
    equal(J*B, B*J)
    u, f = I[:, 0], I[:, 3]
    phi = sp.Matrix([[-1/(1+t), 0, 0, 1]])
    equal(D, t**2*I+(1-t**2)*f*phi)
    equal(J*u, t**4*u)
    equal(C*u, t**2*u)
    plus = simple((J-t*I)*f/(t**4-t))
    minus = f-plus
    assert plus != sp.zeros(4, 1) and minus != sp.zeros(4, 1)
    for v, j, cb in ((plus, t**4, t**2), (minus, t, 1/t)):
        equal(J*v, j*v)
        equal(C*B*v, cb*v)
    for g in (B, C):
        equal(g.subs(t, 1), I)
        equal(g.subs(t, -1)[0, :], u.T)
    equal(D.subs(t, -1), I-2*f*u.T)
    for G, middle in ((C, t**-2), (B, 1)):
        group = [I, G, simple(C*B)]
        rows = [simple(phi*g.inv()) for g in group]
        for i, row in enumerate(rows):
            assert sp.cancel(-(1+t)*(row*u)[0]-[1, middle, t**-2][i]) == 0
            for j, g in enumerate(group):
                target = 1 if i == j else t+1/t-1
                assert sp.cancel((row*g*f)[0]-target) == 0
    print("Full twist, projections, eigenlines, both triples and t=-1 verified.")


def check_jets():
    # Translate x,y,z to traveler words for a finite jet example.
    base = comm(comm('Xy', 'Yz'), 'Zx')
    example = base
    for _ in range(4):
        assert example
        assert not replace(example, X='Z')
        assert not replace(example, Y='Z')
        assert not replace(example, X='Y')
        assert not any(example.count(a)-example.count(a.lower()) for a in 'XYZ')
        example = comm(example, 'X'+example+'x')
    # Check the full matrix modulo (t^10-1)^4 over Q. In this finite
    # ring t is invertible. Precompute powers and use short convolution.
    m = (t**10-1)**4

    def red(x):
        p, q = sp.cancel(x).as_numer_denom()
        return sp.rem(p*sp.invert(q, m, t), m, t)

    def mult(a, b):
        return (a*b).applyfunc(lambda x: sp.rem(sp.expand(x), m, t))

    def mod_pow(conjugator, power):
        # D**power in matching coordinates, including its removable
        # specialization at t=-1 before passage to the quotient ring.
        scale = t**(2*power)
        row = sp.Matrix([[(scale-1)/(1+t), 0, 0, 1-scale]])
        matrix = (scale*I + I[:, 3]*row).applyfunc(red)
        left = conjugator.applyfunc(red)
        right = conjugator.inv().applyfunc(red)
        return mult(mult(left, matrix), right)

    images = {}
    for a, g in zip('XYZ', [I, C, simple(C*B)]):
        images[a] = mod_pow(g, 10)
        images[a.lower()] = mod_pow(g, -10)
        assert mult(images[a], images[a.lower()]) == I

    def evaluate(w):
        matrix = I
        for a in w:
            matrix = mult(matrix, images[a])
        return matrix

    def cpair(p, q):
        a, ai = p
        b, bi = q
        return mult(mult(a, b), mult(ai, bi)), mult(mult(b, a), mult(bi, ai))

    pair = evaluate(base), evaluate(inv(base))
    for _ in range(2):
        pair = cpair(pair, tuple(mult(mult(images['X'], h), images['x']) for h in pair))
    assert pair == (I, I)
    print("Five-deletion family checked. w_2 is identity modulo (t^10-1)^4.")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check_matrices()
    check_cosets()
    check_jets()
