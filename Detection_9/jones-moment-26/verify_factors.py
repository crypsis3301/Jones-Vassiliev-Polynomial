"""Finite checks for Paper VIII. No packages or project imports.

Work in Z[z,z^-1] with z=A^-2 and omit A from a positive crossing.
The tests expand from diagrams. They do not test topological recognition
or asymptotic counting. Run with python3 -I verify_factors.py.
"""
from collections import Counter
from math import gcd


class Laurent(dict):
    def __add__(self, other):
        result = Counter(self)
        result.update(other)
        return Laurent((i, c) for i, c in result.items() if c)

    def __mul__(self, other):
        result = Counter()
        for i, a in self.items():
            for j, b in other.items():
                result[i+j] += a*b
        return Laurent((i, c) for i, c in result.items() if c)


def z(power, coeff=1):
    return Laurent({power: coeff})


ONE, ZERO = z(0), Laurent()
D = z(1, -1) + z(-1, -1)
I = (ONE, ZERO)


def stack(left, right):
    a, b = left
    u, v = right
    return a*u, a*v + b*u + D*b*v


def twist(t, count):
    for _ in range(abs(count)):
        t = stack((ONE, z(1 if count > 0 else -1)), t)
    return t


def cap(t):
    return t[0] + D*t[1]


def TL3_cross(algebra, letter):
    """Multiply on the right by 1+z*e_letter."""
    out = algebra.copy()
    for word, f in algebra.items():
        w, g = word + letter, f*z(1)
        if w.endswith(letter*2):
            w, g = w[:-1], g*D
        elif len(w) == 3:
            assert w[0] == w[2]
            w = w[:1]
        out[w] = out.get(w, ZERO) + g
    return out


def partial_closure(n):
    v = {"": ONE}
    for _ in range(n):
        v = TL3_cross(TL3_cross(v, "1"), "2")
    assert set(v) <= {"", "1", "2", "12", "21"}
    return (v[""]*D + v["2"],
            v["1"]*D + v.get("12", ZERO) + v.get("21", ZERO))


def remainder(f, monic):
    """Clear a Laurent unit in the dividend, then divide exactly in Z[z]."""
    if not f:
        return {}
    w = Counter({i-min(f): c for i, c in f.items()})
    d = max(monic)
    assert monic[d] == 1 and abs(monic[0]) == 1
    for j in range(max(w), d-1, -1):
        c = w[j]
        for i, a in monic.items():
            w[j-d+i] -= c*a
    return {i: a for i, a in w.items() if a}


def check(n):
    eps = 1 if n % 6 == 1 else -1
    P = ONE + z(4) + z(2*n+2, -1)
    C = partial_closure(n)
    assert cap(C[::-1]) == z(-2)*P
    assert cap(C) == z(eps + 2*(n-eps))
    X = twist(C[::-1], eps)
    assert cap(X) == z(2*eps-2, -1)*P
    Z = twist(X, 1)[::-1]
    Y = stack(Z, twist(I, n)[::-1])[::-1]
    B = stack(Y, X)
    H = twist(twist(B, -1)[::-1], -(n+1))
    Hp = twist(H[::-1], 2)[::-1]
    divisor = P*z(0, -1)
    assert not remainder(Y[0], divisor)
    for T in B, H, Hp:
        assert all(not remainder(p, divisor) for p in T)
    for T in H, Hp:
        assert not remainder(T[0] + z(0, -1), ONE + z(2))
        assert not remainder(T[1], ONE + z(2))
    return max(max(p) - min(p) for p in H if p)


if __name__ == "__main__":
    assert __debug__
    values = [(n, check(n)) for n in range(5, 50) if gcd(n, 6) == 1]
    assert len(values) == 16
    print("All partial traces, closure identities, both divisibilities and determinant checks passed.")
    print("n and maximum span in z of the two marked coefficients")
    for n, span in values:
        print(n, span)
    # Isolate the positive root using integer arithmetic.
    def sign(u, v):
        return v**6 + u**2 * v**4 - u**6
    assert sign(115096, 100000) > 0 > sign(115097, 100000)
    print("1.15096 < positive root of 1+t^2-t^6 < 1.15097")
