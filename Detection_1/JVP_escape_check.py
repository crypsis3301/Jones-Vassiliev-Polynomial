#!/usr/bin/env python3
"""Checks for the asymptotic and binary Whitehead arguments.

Run with Python 3.10+ beside JVP_Whitehead_check.py. No dependencies beyond
the standard library. The signed rows and the fixed-depth matrices are tested
over the rationals. Formal Taylor vectors are tested modulo 1,000,000,007.
The synthetic vectors test algebra only and need not be realized by knots.
"""
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import factorial, prod
from JVP_Whitehead_check import (P, N, add, mul, scale, zero, one, order,
                                 transfer, require, leading, det)


def X0(n, j):
    return prod(n*n-a*a for a in range(1, j+1))


def signed_nodes(s, a):
    """a positive rows and s-a negative rows, evaluated on the first odd nodes."""
    return [[F(sign**i*X0(2*m+1, i)) for i in range(1, s+1)]
            for sign, count in ((1, a), (-1, s-a)) for m in range(1, count+1)]


def potential(s):
    return max(2*s-3, 0)


def check_signs():
    ranks = vectors = 0
    for s in range(1, 17):
        require(leading(s, s) == 4**s*factorial(s), "diagonal", s)
        for a in range(s+1):
            require(det(signed_nodes(s, a)) != 0, "signed nodes", s, a)
            ranks += 1
    for s in range(1, 10):
        x = [[X0(2*m+1, i) for i in range(1, s+1)] for m in range(1, s+1)]
        for lower in product((-1, 0, 1), repeat=s-1):
            coeffs = lower+(1,)
            def first(sign):
                c = [z*sign**i for i, z in enumerate(coeffs, 1)]
                return next(m for m, row in enumerate(x, 1)
                            if sum(a*b for a, b in zip(c, row)))
            a, b = first(1), first(-1)
            require(a+b <= s+1, "first odd nodes", coeffs, a, b)
            remaining = potential(a)+potential(b)
            require(remaining <= potential(s), "tree potential", s, a, b)
            if not coeffs[0] or max(a, b) < s:
                require(remaining < potential(s), "strict spending", s, a, b)
            vectors += 1
    print(f"Signed nodes: {ranks} exact determinants, {vectors} sign pairs and potentials.")


def check_jet_dynamics():
    t = transfer()
    # The Taylor cutoff in the companion checker permits rows 1 through 8.
    # Omitting any row >8 incurs order at least r_initial+9, followed
    # by an increase of at least one for every subsequent step.
    def apply(c, sign):
        out = {}
        for i, row in t.items():
            value = zero
            for j, a in row.items():
                if j in c:
                    signed = a if sign == 1 else tuple(x*(-1)**l for l, x in enumerate(a))
                    value = add(value, mul(signed, c[j]))
            out[i] = value
        return out

    def state(c):
        r = min(map(order, c.values()))
        require(r <= N, "raise Taylor cutoff")
        d = max(i for i, v in c.items() if order(v) == r)
        return r, d

    def initial(r, values):
        return {i: zero[:r]+scale(one, x)[:N+1-r] for i, x in enumerate(values, 1)}

    # Two order-four polynomials, then a formal two-step plateau at s=2.
    cases = [(initial(4, [4, 4]), 288),      # Q(x)=4 x^2 (5 x^2-2)
             (initial(4, [0, 4]), 240),      # hypothetical a_4=-4 and V=1
             (initial(2, [-1]), -12),        # leading trefoil term
             (initial(6, [0, 0, 1]), None),
             (initial(8, [0, 0, 0, 1]), None)]
    plateau = initial(4, [-5, 1])
    plateau[1] = add(plateau[1], initial(5, [-40])[1])
    cases.append((plateau, None))
    transitions = equal = 0
    for seed, expected in cases:
        start, _ = state(seed)
        layer = [seed]
        for k in range(1, 6):
            nxt = []
            budget = sum(state(c)[1]-1 for c in layer)
            for c in layer:
                r, d = state(c)
                both = [apply(c, sign) for sign in (1, -1)]
                require(state(both[0]) == state(both[1]), "clasp independence")
                for sign, child in zip((1, -1), both):
                    rr, dd = state(child)
                    require(rr < start+8+k, "omitted rows may matter")
                    require(1 <= dd <= rr-r <= d, "order inequalities", k, r, d, rr, dd)
                    if dd == d:
                        equal += 1
                        for n in range(1, 2*d+3):
                            lhs = sum(c[i][r]*X0(n, i) for i in c)
                            rhs = c[d][r]*prod(n*n-(2*a-1)**2 for a in range(1, d+1))
                            require((lhs-rhs) % P == 0, "odd roots", k, d, n)
                        require(child[d][rr] == c[d][r]*sign**d*4**d*factorial(d) % P,
                                "leading ratio", d, k)
                    if k == 1 and expected is not None:
                        require(3*child[1][start+1] % P == sign*expected % P,
                                "first ordinary term", expected, sign)
                    transitions += 1
                for i in both[0]:
                    val = order(both[0][i])
                    require(val == order(both[1][i]), "row orders")
                    if val < start+8+k and val <= N:
                        require(both[1][i][val] == (-1)**i*both[0][i][val] % P,
                                "row sign", i)
                nxt.extend(both)
            # The two siblings have equal d, so sum over one from each pair.
            if k > 1:
                require(2*sum(state(c)[1]-1 for c in nxt[::2]) <= budget,
                        "aggregate weight", k)
            layer = nxt
    require(state(apply(apply(plateau, 1), 1)) == (8, 2), "plateau")
    require(state(apply(apply(plateau, -1), 1)) == (7, 1), "exit")
    print(f"Taylor dynamics modulo {P}: {transitions} steps, {equal} equal-degree cases.")


def check_binary():
    """Build the full ordinary observation matrix from the Habiro formula."""
    blocks = matrices = recursions = iterations = 0
    for v in map(F, (2, F(1, 2), 3)):
        q = v*v
        @cache
        def linear(i):
            # Expand H_i(x+x^-1), then change to odd quantum characters.
            c = {0: F(1)}
            for a in range(1, i+1):
                c = {l: c.get(l-1, 0)+c.get(l+1, 0)-(q**a+q**(-a))*c.get(l, 0)
                     for l in range(-a, a+1)}
            return [(c[j]-c.get(j+1, 0))*sum(q**b for b in range(-j, j+1))
                    for j in range(1, i+1)]

        def weight(n, i, sign):
            z = q**sign
            return ((-1)**i*z**(i*(i+1)//2)*(1-z)
                    *prod(z**n+z**(-n)-z**a-z**(-a) for a in range(1, i+1))
                    /prod(1-z**a for a in range(i+1, 2*i+2)))

        @cache
        def row(n, sign):
            return [sum(weight(n, i, sign)*linear(i)[j-1] for i in range(j, n))
                    for j in range(1, n)]

        # Test the two-clasp elimination on each of the odd input colors.
        plus, minus = row(3, 1), row(3, -1)
        D = (1+q**3)*(q**4-1)
        require([q**6*x-q*y for x, y in zip(plus, minus)] == [D, 0],
                "third-color recursion", v)
        for sign, factor in ((1, q**2*(1+q)), (-1, -(1+q))):
            require(factor*row(2, sign)[0] == q**3-1, "last clasp", sign, v)
        recursions += 1

        obs = [row(2, 1)]
        for k in range(1, 5):
            D = 2**(k-1)
            require(len(obs) == D and all(len(x) == D for x in obs), "size", k)
            require(det(obs) != 0, "full binary inverse", k, v)
            # Lexicographic signs + then - in each bit, with final +.
            weights = [prod(q**6 if e == 1 else -q for e in word)
                       for word in product((1, -1), repeat=k-1)]
            projection = [sum(x*y for x, y in zip(weights, col)) for col in zip(*obs)]
            require(projection == [row(2, 1)[0]*((1+q**3)*(q**4-1))**(k-1)]
                    + [F(0)]*(D-1), "iterated monomial identity", v, k)
            iterations += 1
            matrices += 1
            if k == 4:
                break
            for m in range(1, D+1):
                pair = [[weight(2*m+1, i, sign) for i in (2*m-1, 2*m)]
                        for sign in (1, -1)]
                require(det(pair) != 0, "exact block", v, m)
                reduced = [[F(X0(2*m+1, i)*factorial(i)*sign**i, factorial(2*i+1))
                            for i in (2*m-1, 2*m)] for sign in (1, -1)]
                require(det(reduced) != 0, "reduced block", m)
                blocks += 1
            obs = [[sum(a*row(2*m+1, sign)[j-1] for m, a in enumerate(old, 1)
                        if j <= 2*m) for j in range(1, 2*D+1)]
                   for sign in (1, -1) for old in obs]
    print(f"Two-clasp recursion and both last signs checked at {recursions} values.")
    print(f"Iterated monomial identities: {iterations} full row checks.")
    print(f"Binary inversion: {blocks} exact and reduced block pairs, "
          f"{matrices} full rational matrices at depths 1 to 4.")


def check_uniform():
    """Obtain the ordinary row by Newton interpolation, not the path formula."""
    from JVP_Whitehead_check import X, inverse
    t = transfer()
    def row(signs):
        a = {1: X(2, 1)}
        for sign in reversed(signs):
            b = {}
            for i, weight in a.items():
                for j, coeff in t[i].items():
                    z = tuple(x*sign**l for l, x in enumerate(coeff))
                    b[j] = add(b.get(j, zero), mul(weight, z))
            a = b
        # Convert the coefficient row on c_i to a row on the color values.
        answer = {}
        for j in range(max(a), 0, -1):
            z = mul(a[j], inverse(X(j+1, j)))
            if j % 2:
                require(z == zero, "even input color", signs, j+1)
            else:
                answer[j//2] = z
            for i in range(1, j):
                a[i] = add(a[i], scale(mul(z, X(j+1, i)), -1))
        return answer

    def expected(signs, m):
        value = F(1)
        cost = 0
        for j, sign in enumerate(signs, 1):
            parent = (m+1)//2
            n = 2*parent+1 if j < len(signs) else 2
            cost += m
            value *= F(sign**m*factorial(m)*X0(n, m), factorial(2*m))
            m = parent
        return cost, value.numerator*pow(value.denominator, -1, P) % P

    def exponential(g):
        z, term = one, one
        for i in range(1, N//2+1):
            term = scale(mul(term, g), pow(i, -1, P))
            z = add(z, term)
        return z

    checked = witnesses = 0
    for k in range(1, 5):
        for signs in product((1, -1), repeat=k):
            w = row(signs)
            for m, z in w.items():
                cost, lead = expected(signs, m)
                require(order(z) == cost and z[cost] == lead, "path", signs, m)
                checked += 1

            # Formal models with first minimizing index 1 and 2, respectively.
            for target, L, C in ((1, 1, 2), (2, 2, 11)):
                values = [zero]*(C//2+2)
                for m, weight in w.items():
                    x = (2*m+1)**2
                    g = list(zero)
                    if target == 1:
                        g[2] = x-1
                    else:
                        g[4], g[5] = (x-1)*(x-9), x-1
                    step = exponential(g)
                    seed = exponential([0, 0, -3*(x-1)]+[0]*(N-2))
                    for j in range(len(values)):
                        values[j] = add(values[j], mul(weight, add(seed, scale(one, -1))))
                        seed = mul(seed, step)
                    if m == min(target, 2**(k-1)):
                        cost, lead = expected(signs, m)
                        power = cost+L*order(g)
                        top = lead*pow(g[order(g)], L, P) % P
                require(power <= k+C <= N, "cutoff", k, C)
                # The Lth forward difference has the same first order as the
                # coefficient of j^L, multiplied by L! at that order.
                for a in range(1, C//2+2):
                    values = [add(y, scale(x, -1)) for x, y in zip(values, values[1:])]
                    if a == L:
                        require(order(values[0]) == power and values[0][power] == top,
                                "power witness", signs, target)
                require(order(values[0]) > k+C, "degree cutoff", signs, target)
                witnesses += 1
    print(f"Uniform comparison: {checked} path coefficients and {witnesses} "
          "finite-difference witnesses passed.")


if __name__ == "__main__":
    check_signs()
    check_jet_dynamics()
    check_binary()
    check_uniform()
