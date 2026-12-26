"""Infer identities from parameterized TL tangles with an a priori degree bound.

A family has two twist sites with opposite exponents, and no other k terms.
We recover all common *integer* roots of the through-coordinate matrix at
u=A^2=i. At each root try to express the turnback coordinate by a single
multiple of the derivative of the through-coordinate on all 25 basis pairs.
No modulus, prime, special parameter, or dependence is given to the search.
"""
from math import gcd, isqrt
from itertools import product
from .rencheck import BASIS, IDENTITY, TURNBACK, _block, _expand

# Gaussian integers as pairs. No floating point arithmetic.
ZERO = (0, 0)
ONE = (1, 0)
I = (0, 1)


def mul(a, b):
    x, y = a
    u, v = b
    return x*u - y*v, x*v + y*u


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def jet(poly, order=0):
    value = ZERO
    for a, c in poly.items():
        if a % 2:
            raise ValueError("Odd bracket exponent in basis matrix")
        j = a // 2
        unit = (ONE, I, (-1, 0), (0, -1))[j % 4]
        value = add(value, mul((c * j**order, 0), unit))
    return value


def instantiate(template, k):
    # ±a means one fixed braid crossing. A list [a] means the power a^k.
    def chunk(s):
        if type(s) is int:
            return (s,)
        return (s[0] if k >= 0 else -s[0],) * abs(k)
    return sum((chunk(s) for s in template), ())


DEFAULT = [-2, [1], -2, 4, [-5], 4]


def validate(template):
    if not isinstance(template, list) or len(template) > 18:
        raise ValueError("Use at most 18 template entries")
    power = []
    fixed = []
    for s in template:
        if type(s) is int and 1 <= abs(s) <= 5:
            fixed.append(s)
        elif isinstance(s, list) and len(s) == 1 and type(s[0]) is int and 1 <= abs(s[0]) <= 5:
            power.append(s[0])
        else:
            raise ValueError("Expected signed generators 1..5 or a singleton list")
    if len(power) != 2 or power[0]*power[1] >= 0 or len(fixed) % 2:
        raise ValueError("Use two oppositely signed variable sites and an even number of fixed crossings")


def sample(template, k):
    word = instantiate(template, k)
    columns = [_block(x, word) for x in BASIS]
    result = {"F": [], "G": [], "DF": []}
    for r, c in product(range(5), repeat=2):
        polynomials = _expand(columns[c], r)
        f, g = polynomials.get(IDENTITY, {}), polynomials.get(TURNBACK, {})
        result["F"].append(jet(f))
        result["G"].append(jet(g))
        result["DF"].append(jet(f, 1))
    return result


def interpolate(values):
    """Four samples at 0..3. Return ascending coefficients, checked integral."""
    a, b, c, d = values
    out = [a, -11*a + 18*b - 9*c + 2*d, 6*a - 15*b + 12*c - 3*d, -a + 3*b - 3*c + d]
    if any(x % 6 for x in out[1:]):
        raise ValueError("Nonintegral coefficients require a denominator argument")
    return [a] + [x // 6 for x in out[1:]]


def evaluate(poly, k):
    ans = ZERO
    for c in reversed(poly):
        ans = add(mul(ans, (k, 0)), c)
    return ans


def roots(a, b, c, d):
    if d:
        raise ValueError("Expected a quadratic through coordinate")
    if not c:
        return {-a//b} if b and a % b == 0 else set()
    delta = b*b - 4*c*a
    if delta < 0 or isqrt(delta)**2 != delta:
        return set()
    return {t//(2*c) for t in (-b + isqrt(delta), -b - isqrt(delta)) if t % (2*c) == 0}


def relation(g, df):
    # Find an integral scalar a>0 and Gaussian b with a G + b DF = 0.
    if not any(x != ZERO for x in g):
        return 1, ZERO
    j = next((j for j, x in enumerate(df) if x != ZERO), None)
    if j is None:
        return None
    x, y = df[j]
    a = x*x + y*y
    b = mul(g[j], (-x, y))
    divisor = gcd(a, *b)
    a, b = a//divisor, (b[0]//divisor, b[1]//divisor)
    if all(add(mul((a, 0), z), mul(b, w)) == ZERO for z, w in zip(g, df)):
        return a, b
    return None


def discover(template=None):
    template = DEFAULT if template is None else template
    validate(template)
    samples = [sample(template, k) for k in range(4)]
    matrices = {}
    for name in ("F", "G", "DF"):
        matrix = []
        for j in range(25):
            coefs = [interpolate([s[name][j][part] for s in samples]) for part in range(2)]
            if name != "DF" and any(c[3] for c in coefs):
                raise ArithmeticError("Broken degree bound")
            matrix.append(list(zip(*coefs)))
        matrices[name] = matrix
    # Out of sample code checks. The proof of the degree bound is in PROOFS.md.
    for k in (-3, 5):
        if {n: [evaluate(poly, k) for poly in matrix] for n, matrix in matrices.items()} != sample(template, k):
            raise ArithmeticError("Independent sample mismatch")
    pivot = next((list(p) for f in matrices["F"] for p in zip(*f) if any(p)), None)
    if pivot is None:
        raise ValueError("Through matrix identically zero at i. Integer-root search is not finite.")
    laws = []
    for root in sorted(roots(*pivot)):
        if any(evaluate(poly, root) != ZERO for poly in matrices["F"]):
            continue
        a = relation(*[[evaluate(poly, root) for poly in matrices[name]] for name in ("G", "DF")])
        if a:
            laws.append({"root": root, "G_multiplier": a[0], "DF_multiplier": a[1],
                         "consequence": f"If F vanishes identically, (k − ({root})) divides {a[0]} times the knot determinant."})
    return {"template": template, "samples": [0, 1, 2, 3], "holdout": [-3, 5], "laws": laws,
            "matrix_encoding": "25 entries in row-major order, ascending coefficients [real, imaginary].",
            "polynomials": matrices}
