"""Exact Laurent checks of the geometry.md counterexample, in the variable A.

python3 -IB jones-moment-29/geometry.py [path/to/Jones-Vassiliev-Polynomial]
"""
from math import gcd
from pathlib import Path
from runpy import run_path
from sys import argv

if not __debug__:
    raise SystemExit("Assertions must be enabled.")
sibling = (Path(argv[1]) if len(argv) > 1 else
           Path(__file__).resolve().parents[2])
lib = run_path(str(sibling / "Detection_7/jones-distribution/checks.py"))
add, shift, mul, divide = (lib[k] for k in ("add", "shift", "times", "divide"))
one, d = lib["one"], lib["delta"]


def neg(a):
    return shift(a, 0, -1)


def prod(*args):
    v = one
    for a in args:
        v = mul(v, a)
    return v


def t(k):
    return {-4*k: 1}


def coeff(a):
    assert all(k % 4 == 0 for k in a)
    return {-k//4: c for k, c in a.items()}


def support(a):
    v = coeff(a)
    return min(v), max(v)


def moments(a, m):
    return [sum((-1 if k % 2 else 1)*k**j*c for k, c in coeff(a).items())
            for j in range(m)]


def triple(a, b):
    s, q, r = (sum(c**k for c in a.values()) - sum(c**k for c in b.values())
               for k in [1, 2, 3])
    u = 4*s*r - 3*q*q - 1
    assert s == 1 and u % 24 == 0
    return q, r, u//24


def torus(m):
    """Dimension-three reduced Jones of the positive (2,m) torus knot."""
    five = add(*(t(k) for k in range(-2, 3)))
    return divide(add(mul(t(m), five), neg(mul(t(3*m), three)), t(4*m)), three)


def parallel_torus(m):
    """Independent calculation from the zero-framed blackboard two-parallel."""
    # Four straight strands joined to four stationary return strands.
    p = (7, 6, 5, 4, 3, 2, 1, 0)
    v = {p: one}
    for i in [2, 1, 3, 2]*m + [-1]*(2*m):
        v = lib["move"](v, i, "braid")
    f = {}
    for a, b in v.items():
        # Compute the unreduced trace, counting every circle.
        for c in range(4):
            start = x = c
            seq = set()
            while x not in seq:
                seq.update((x, a[x]))
                x = p[a[x]]
            if start == min(seq):
                b = mul(b, d)
        f = add(f, b)
    # The cable has oriented writhe 4m-2m, using parallel orientation.
    f = shift(f, -6*m)
    return divide(add(f, neg(one)), three)


three = add(t(-1), one, t(1))
H = mul(three, t(1))
assert three == add(mul(d, d), neg(one))
w = lib["setup"]()
assert len(w) == 56
Q = divide(lib["evaluate"](w), neg(three))
G = lib["base"]()
g19 = divide(add(one, neg(t(-38))), d)
g = prod(Q, G, g19)
C = divide(g, mul(d, t(1)))
assert gcd(*C.values()) == 2 and moments(C, 2) == [0, 0]
B = add(one, neg(mul(H, C)))
J = prod(torus(45), torus(73))
assert J == prod(parallel_torus(45), parallel_torus(73))
A = mul(C, J)
L = mul(H, A)
assert support(C) == (-49, 14)
assert support(B) == (-49, 16) and support(L) == (67, 486)
print("C, B, HCJ supports", support(C), support(B), support(L))
X = mul(add(one, t(1)), A)
Y = neg(mul(t(2), A))
q, r, D = triple(X, add(Y, neg(mul(t(1000), B))))
assert (q, r, D) == (-2063169, 75731684280613, 12089864089782)
print("q, r, D", q, r, D)

# Reconstruct the actual cut from the two tangles. Stack operations are
# on the I,E coefficients. The last twist crossing is left unfilled.
def stack(a, b):
    x, y = a
    v, w = b
    return mul(x, v), add(mul(x, w), mul(y, v), prod(d, y, w))


u = g, add(one, neg(mul(d, g)))
v = J, divide(add(one, neg(J)), d)
base = stack(u, v)
crossing = ({4: -1}, {2: -1})
for n in [268, 281]:
    V = add(B, mul(t(-2*n), L))
    assert support(V) == (67-2*n, 16)
    assert moments(V, 3) == [1, 0, 0]
    assert gcd(*add(V, neg(one)).values()) == 2
    # A zero-framed companion followed by n full positive twists gives
    # the same exterior as its blackboard two-parallel and n-118 twists.
    power, sq, m = (one, {}), crossing, 2*n-1
    while m:
        if m % 2:
            power = stack(power, sq)
        sq = stack(sq, sq)
        m //= 2
    a, b = stack(base, power)
    x, y = shift(a, 6), neg(b)
    assert x == mul(t(-2*n), X)
    assert y == add(mul(t(-2*n), Y), neg(B))
    assert add(x, neg(y)) == V and triple(x, y) == (q, r, D)
    print("n, span, drawing, D", n, 2*n-51, 2*n+350, D)
