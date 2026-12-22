#!/usr/bin/env python3
"""Exact checks for JVP_path.tex using Python 3 and SymPy.

Run with python3 JVP_path_check.py. Symbolic identities apply to the
indicated variables. The factor and autocorrelation loops are finite
cross-checks. This script makes no test of tangle isotopy or realization.
"""

from itertools import combinations, product

import sympy as sp

t, u, x, y, w, h1, h2 = sp.symbols("t u x y w h1 h2")
R = sp.Rational


def equal(left, right):
    delta = sp.cancel(left - right)
    if delta != 0:
        raise AssertionError(delta)


def b(sign):
    return (1 - t ** (3 * sign)) / (1 + t**sign)


def jet(expr):
    """Discard degrees four and higher from a polynomial in u."""
    return sp.Poly(expr, u).rem(sp.Poly(u**4, u)).as_expr().expand()


def exponential(k):
    return 1 + k * u + k**2 * u**2 / 2 + k**3 * u**3 / 6


def coefficients():
    bjet = {}
    for sign in (-1, 1):
        bjet[sign] = b(sign).subs(t, sp.exp(u)).series(u, 0, 4).removeO()
        equal(jet(bjet[sign]).coeff(u, 1), -3 * R(1, 2) * sign)
        equal(jet(bjet[sign]).coeff(u, 2), -3 * R(1, 2))

    for r, s in product((-1, 1), repeat=2):
        f, g = [], []
        for sign, var, h in ((r, x, h1), (s, y, h2)):
            power = exponential(2 * sign * var)
            leaf = jet(1 + bjet[sign] * (power - 1))
            active = jet(1 + bjet[sign] * (power * (-R(1, 3) + h * u**2) - 1))
            equal(leaf, 1 - 3 * var * u**2 - 3 * sign * var * (var + 1) * u**3)
            equal(active.coeff(u, 1), 2 * sign)
            equal(active.coeff(u, 2), 2 + var)
            f.append(leaf)
            g.append(active)

        poly = jet(f[0] * f[1] + bjet[1] *
                   (exponential(2 * w) * jet(g[0] * g[1]) - jet(f[0] * f[1])))
        equal(poly.coeff(u, 2), -3 * (x + y + w + r + s))
        cubic = poly.coeff(u, 3).subs(w, -x - y - r - s)
        eq = (x + y)**2 + r * x**2 + (r + 1) * x + s * y**2 + (s + 1) * y
        equal(cubic, -3 * eq)
        table = {(1, 1): x*x + x*y + y*y + x + y,
                 (1, -1): x * (x + y + 1),
                 (-1, 1): y * (x + y + 1),
                 (-1, -1): x * y}
        equal(eq, 2 * table[r, s])
    equal(4 * table[1, 1], (x - y)**2 + 3 * (x + y)**2 + 4 * (x + y))
    print("Taylor coefficients and all four sign choices passed.")


def disk():
    a = 1 - b(1)
    equal(b(-1), -b(1) / t**2)
    equal(b(-1), b(1).subs(t, 1 / t))
    f1, f2 = 1 + b(1) * (-1/t - 1), 1 + b(-1) * (-t - 1)
    equal(f1, 1 - (1/t - t**2))
    equal(f2, 1 + (1/t**2 - t))
    c = (t + 1/t) / 2
    sine = (t - 1/t) / (2*sp.I)
    equal(f1 * f2 - 1, 4*c*(1-c)*(1+2*c))
    g = t**-2 - 4*c**2*(1-t**-3)/(1+2*c)
    equal(t**-2 * (1 - a * f1 * f2) / b(1), g)
    equal((g - g.subs(t, 1/t)) / (2*sp.I), -2*c*(4*c**2 - 2*c + 1)*sine)
    aa = a * a.subs(t, 1/t)
    bb = b(1) * b(-1)
    equal(aa, 2*c**2 / (1+c))
    equal(bb, ((1 + 2*c)*sine / (1+c))**2)
    # pi/3. Real matrix coefficients make the product real.
    t0 = (1 + sp.I * sp.sqrt(3)) / 2
    equal(t0**-3, -1)
    equal(a.subs(t, t0), sp.I / sp.sqrt(3))
    equal((b(1)/t).subs(t, t0), -2*sp.I / sp.sqrt(3))
    equal(g.subs(t, t0), (-3 - sp.I*sp.sqrt(3))/2)
    # pi/5. Reduce the disk inequalities modulo the tenth cyclotomic.
    root5 = 4*c - 1
    phi = sp.cyclotomic_poly(10, t)
    def reduce_at_tenth(expr):
        num, den = sp.cancel(expr).as_numer_denom()
        equal(sp.rem(num, phi, t), 0)
        if sp.rem(den, phi, t) == 0:
            raise AssertionError("Pole at tenth root")
    reduce_at_tenth(root5**2 - 5)
    reduce_at_tenth(aa - bb)
    reduce_at_tenth((g - aa) * (g.subs(t, 1/t) - aa) - (24 + 4*root5)/5)
    reduce_at_tenth(9 * aa**2 - (27 + 9*root5)/10)
    # The remaining angles satisfy 0 < theta <= pi/7 < 0.45.
    bound = R(45, 100)
    v = sp.Symbol("v")
    equal((1+v)/(1+2*v) - R(2, 3), (1-v)/(3*(1+2*v)))
    ratio = 2*v*(4*v**2 - 2*v + 1) * R(2, 3)
    if not (R(22, 49) < bound and 1 - bound**2/2 > R(89, 100)
            and 1 - bound**2/8 > R(97, 100)
            and R(3, 2)*bound / R(97, 100) < R(7, 10)
            and ratio.subs(v, R(89, 100)) > R(28, 10)):
        raise AssertionError("Short-arc bounds failed")
    print("Disk identities, pi/3 and pi/5 cases and short-arc constants passed.")


def q(m):
    return sp.cancel((1 + t**2 + (t - 1)*t**(2*m)) / (t*(1 + t)))


def divisors(bound):
    z = sp.Symbol("z")  # z represents t^(2m).
    a = 1 - b(1)
    equal((1 - a * (1 + b(-1) * (1/z - 1))) / b(1),
          (1 + t**2 + (t - 1)*z) / (z*t*(1 + t)))
    positive = (1 - a * (1 + b(1) * (t**-2 - 1))) / b(1)
    equal(t * positive, t**3 - t**2 + 2*t - 1)
    equal((1 + t**2)**2 + t*(t-1)**2, (1+t)**2 * (t**2 - t + 1))
    equal(q(0), 1)
    equal(q(1), (t**2 - t + 1)/t)
    for m in range(-bound, bound + 1):
        value = q(m)
        equal(value.subs(t, -1), 1 - 4*m)
        numerator, denominator = value.as_numer_denom()
        if denominator != t**denominator.as_powers_dict().get(t, 0):
            raise AssertionError((m, denominator))
        content, factors = sp.factor_list(numerator, t)
        if abs(content) != 1:
            raise AssertionError((m, content))
        for factor, _ in factors:
            if factor != t and abs(factor.subs(t, -1)) <= 1:
                raise AssertionError((m, factor))
    if not sp.Poly(t**3 - t**2 + 2*t - 1, t).is_irreducible:
        raise AssertionError("Unexpected cubic factor")
    print(f"Divisor identities and all irreducible factors for |m| <= {bound} passed.")


def correlation(terms):
    values = {}
    for (p, a), (q, b_) in combinations(terms, 2):
        gap = abs(p-q)
        values[gap] = values.get(gap, 0) + a*b_
    return {i: v for i, v in values.items() if v}


def four_terms(bound):
    count = 0
    for n in range(4, bound+1):
        p = ((0, 1), (2, 1), (n-1, -1), (n, 1)) if n % 2 else (
            (0, -1), (1, 1), (n-2, 1), (n, 1))
        reverse = tuple((n-i, v) for i, v in reversed(p))
        hits = set()
        for i, j in combinations(range(1, n), 2):
            for negative in (0, i, j, n):
                h = tuple((k, -1 if k == negative else 1) for k in (0, i, j, n))
                count += 1
                if correlation(h) == correlation(p):
                    hits.add(h)
        if hits != {p, reverse}:
            raise AssertionError((n, hits))
    print(f"All {count} four-term autocorrelation candidates for 4 <= n <= {bound} passed.")


def positive_leaf():
    """Check the positive-sign Laurent divisor proof, including both tails."""
    z = sp.Symbol("z")  # t^(2m)
    c, d = 1 + 2*t + t**3, 1 + t**2
    beta = (1 - t**3)/(1 + t)
    alpha = 1 - beta
    r = (c - t*z*d)/(1 + t)
    equal(r, (1 - alpha*(alpha + beta*z))/beta)
    equal(r.subs(z, 1), 1)
    quartic = t**4 - t**3 + 3*t**2 - t + 1
    equal(t**3 * (c*c.subs(t, 1/t) - d*d.subs(t, 1/t)), (1+t)**2 * quartic)
    if not sp.Poly(quartic, t, modulus=2).is_irreducible or quartic.subs(t, 1) != 3:
        raise AssertionError("Quartic check failed")
    for m, residue in [(1, t**4 + t**3 + t**2 + t + 1), (-1, t**3 + t**2 + 1),
                       (-2, t**5 + t**4 + t**3 + t + 1)]:
        val = sp.cancel(r.subs(z, t**(2*m)))
        equal(val.subs(t, -1), 1-4*m)
        poly = sp.Poly(val.as_numer_denom()[0], t)
        red = poly.set_modulus(2)
        if (red != sp.Poly(residue, t, modulus=2) or red.degree() != poly.degree()
                or not red.is_irreducible):
            raise AssertionError((m, red))
    # In each range the first four coefficients at either end do
    # not change with the gap between the two blocks.
    tails = [
        (c, -t**2*d.subs(t, 1/t), (-2, -1, -3), [3, 7, 4]),
        (-d, t**3*c.subs(t, 1/t), (0, -3, -1), [3, 2, 4]),
    ]
    for left, right, corr, expected in tails:
        def low(poly):
            return tuple(int(sp.expand(poly).coeff(t, j)) for j in range(4))
        start, end = low(left), low(right)
        if low(left * right) != (-1,) + corr or sum(i*i for i in start + end) != 8:
            raise AssertionError((start, end, corr))
        states = [((start[0],), (end[0],))]
        counts = []
        for j, target in enumerate(corr, 1):
            next_states = []
            for l, h in states:
                for x in range(-2, 3):
                    ll = l + (x,)
                    y = l[0] * (target - sum(ll[i]*h[j-i] for i in range(1, j+1)))
                    hh = h + (y,)
                    if sum(i*i for i in ll + hh) <= 8:
                        next_states.append((ll, hh))
            states = next_states
            counts.append(len(states))
        if (counts != expected or any(sum(i*i for i in l+h) != 8 for l, h in states)
                or sorted(sum(l+h) for l, h in states) != [-2, 0, 0, 2]
                or [(l, h) for l, h in states if sum(l+h) == 2] != [(start, end)]):
            raise AssertionError((counts, states))
    print("Positive leaf identities, small reductions and both coefficient tables passed.")


if __name__ == "__main__":
    coefficients()
    disk()
    divisors(32)
    four_terms(32)
    positive_leaf()
