"""Exact checks for sixteen-review.md, with no third-party algebra dependency."""

from fractions import Fraction
from itertools import permutations


class Poly:
    """Integer polynomials in X and Y in coefficient form."""

    def __init__(self, items=()):
        self.terms = {}
        for ij, v in items:
            self.terms[ij] = self.terms.get(ij, 0) + v
        self.terms = {ij: v for ij, v in self.terms.items() if v}

    @staticmethod
    def coerce(a):
        return a if isinstance(a, Poly) else Poly([((0, 0), a)])

    def __add__(self, a):
        return Poly([*self.terms.items(), *self.coerce(a).terms.items()])

    __radd__ = __add__

    def __mul__(self, a):
        return Poly((((i+k, j+l), u*v)
                     for (i, j), u in self.terms.items()
                     for (k, l), v in self.coerce(a).terms.items()))

    __rmul__ = __mul__

    def __neg__(self):
        return self * (-1)

    def __sub__(self, a):
        return self + (-a)

    def __rsub__(self, a):
        return a + (-self)

    def __eq__(self, a):
        return self.terms == self.coerce(a).terms


def determinant(matrix):
    n = len(matrix)
    result = Poly()
    for perm in permutations(range(n)):
        inversions = sum(perm[i] > perm[j] for i in range(n) for j in range(i+1, n))
        term = (-1)**inversions
        for i, j in enumerate(perm):
            term *= matrix[i][j]
        result += term
    return result


X, Y = Poly([((1, 0), 1)]), Poly([((0, 1), 1)])
C, D = X*(X-1), Y*(Y-1)
U, V = 3-4*Y, 3-4*X
S, P, delta = X+Y, X*Y, X-Y
G = (X-1)*(Y-1)*(4*P-S)
a, b = G*V-delta*C*U, -G*U-delta*D*V


# The ordered pair (p,r) stands for p + i sqrt(CD) r.
def times(z, w):
    p, r = z
    h, k = w
    return p*h-C*D*r*k, p*k+r*h


# Multiply c, N1, N2, N3 after positive real rescalings.
# sqrt(C)*D*c, sqrt(C)*D*N1, sqrt(D)*N2, sqrt(C)*N3.
w = times((D*(2*X-1), 2*Y-1), (D*X, Y))
w = times(w, (D*V, U))
factor = D*D*C
assert (X-1)*(Y-1)*times(w, (C, 0))[1] == factor*a
assert (X-1)*(Y-1)*times(w, (0, 1))[1] == factor*b
print("Normal-product coefficients verified.")

M = [[X-1, 1-Y, 0, 0, 0],
     [0, 0, C*U, -D*V, 0],
     [X, Y, -X, -Y, -3*S],
     [1, -1, -1, 1, delta],
     [a, b, a, b, 0]]
F = 48*P*P-110*P*S+43*S*S+18*P-21*S
det = determinant(M)
assert det == -2*delta*delta*P*(X-1)*(Y-1)*F
print("5x5 determinant verified by coefficient expansion,", len(det.terms), "terms.")


# A separate numerical check derives Taylor coefficients from power series,
# without substituting the log-derivative identities to build the input.
def mul(x, y):
    return [sum(x[j]*y[k-j] for j in range(k+1)) for k in range(4)]


def add(*series):
    return [sum(values) for values in zip(*series)]


def scale(x, c):
    return [c*v for v in x]


def exponential(a):
    return [1, a, Fraction(a*a, 2), Fraction(a*a*a, 6)]


def inverse(x):
    y = [Fraction(1, x[0])]
    for i in range(1, 4):
        y.append(-y[0]*sum(x[j]*y[i-j] for j in range(1, i+1)))
    return y


one = [1, 0, 0, 0]


def logcoeffs(x):
    r = add(scale(x, Fraction(1, x[0])), scale(one, -1))
    return add(r, scale(mul(r, r), Fraction(-1, 2)),
               scale(mul(mul(r, r), r), Fraction(1, 3)))


def bracket(sign, z, w, a, b):
    q = scale(exponential(1), sign)
    h = mul(q, inverse(add(one, scale(q, -1), mul(q, q))))
    p = scale(mul(z, exponential(a)), sign**(a % 2))
    r = scale(mul(w, exponential(b)), sign**(b % 2))
    return add(one, p, r, mul(h, mul(p, r)))


def check_jets(x, y, a, b):
    c, d = x*(x-1), y*(y-1)
    t, u = Fraction(-5, 3), Fraction(7, 2)
    xi, eta = a+t, b+u
    z = scale(mul(exponential(t), [1, 0, -3, 2]), Fraction(x, 1-x))
    w = scale(mul(exponential(u), [1, 0, 4, 7]), Fraction(y, 1-y))
    r = logcoeffs(bracket(1, z, w, a, b))
    assert r[1] == x*xi+y*eta
    assert 2*r[2] == -c*xi*xi-d*eta*eta-6*x+8*y-2*x*y
    assert 6*r[3] == (c*(2*x-1)*xi**3 + d*(2*y-1)*eta**3
                      + 6*(3+y)*c*xi + 6*(x-4)*d*eta + 12*x+42*y)

    alpha = Fraction(9, 2)
    z = scale([0, 1, t, 5], alpha*x)
    w = scale([0, 1, u, -7], alpha*y)
    s, v = (-1)**(a % 2), (-1)**(b % 2)
    g = bracket(-1, z, w, a, b)
    r = logcoeffs(g)
    assert r[1] == alpha*(s*x+v*y)
    assert r[2] == (alpha*(s*x*xi+v*y*eta)-alpha**2*(x*x+y*y)/2
                    - Fraction(4, 3)*s*v*alpha**2*x*y)
    if s == v:
        da, db = 2*y, -2*x
        f = bracket(-1, z, w, a+da, b+db)
        assert f[3]-g[3] == s*alpha*x*da*(
            xi+da//2-eta-db//2-s*alpha*(y-x)/3)


cases = 0
for x in (-8, -4, 4, 8):
    for y in (-12, -4, 4, 12):
        for a in range(-3, 4):
            for b in range(-3, 4):
                check_jets(x, y, a, b)
                cases += 1
print("Exact Taylor tests at both specializations passed on", cases, "inputs.")
