"""Exact finite checks for jets.md and Part I of transfer.tex. Python 3.10+."""

from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations_with_replacement, product
from math import comb, factorial, prod


def adjacency(word):
    """Interlacements of the double occurrence word, with bit masks for rows."""
    pairs = [[i for i, v in enumerate(word) if v == j] for j in range(len(word)//2)]
    return tuple(sum(1 << j for j, (s, t) in enumerate(pairs)
                     if (a < s < b) != (a < t < b)) for a, b in pairs)


def nullity(rows, mask):
    basis = {}
    for i, row in enumerate(rows):
        if mask >> i & 1:
            v = row & mask
            while v and v.bit_length() in basis:
                v ^= basis[v.bit_length()]
            if v:
                basis[v.bit_length()] = v
    return mask.bit_count() - len(basis)


@cache
def weight(rows, support):
    """2^s times the sum of the factors (-2)^nu(T)/2^|T| for T in a support of size s."""
    total = 0
    mask = support
    while True:
        total += (-2)**nullity(rows, mask) * 2**(support.bit_count()-mask.bit_count())
        if not mask:
            return total
        mask = (mask-1) & support


def bracket_states(word, lengths):
    """Expand each chord antiparallelly. Count loops directly at all bracket states."""
    visits = []
    start = 0
    for i, length in enumerate(lengths):
        a, b = [j for j, letter in enumerate(word) if letter == i]
        visits.extend((a, b, t) for t in range(start, start+length))
        start += length
    order = [(a, t) for a, b, t in visits]
    order += [(b, -t) for a, b, t in visits]
    labels = [abs(t) for _, t in sorted(order)]
    n = len(visits)
    pairs = [[i for i, t in enumerate(labels) if t == j] for j in range(n)]
    # Arc i enters visit i and leaves visit i-1. Set bits give oriented smoothings.
    for state in range(1 << n):
        part = list(range(2*n))
        for i, (a, b) in enumerate(pairs):
            c, d = (a+1) % (2*n), (b+1) % (2*n)
            joins = ((a, d), (b, c)) if state >> i & 1 else ((a, b), (c, d))
            for v, w in joins:
                old, new = part[v], part[w]
                part = [new if x == old else x for x in part]
        yield state, len(set(part))-1


def jones(states, lengths, positive):
    """Derivatives at zero of V(exp(u)) via the normalized bracket at each crossing."""
    signs = [1 if t < p else -1 for size, p in zip(lengths, positive) for t in range(size)]
    n = len(signs)
    poly = Counter()
    for state, loops in states:
        # In powers of t^(1/2), the two normalized weights are -t^(sign/2), -t^sign.
        exponent = sum(s * (2-((state >> i) & 1)) for i, s in enumerate(signs))
        for j in range(loops+1):
            power = exponent + 2*j - loops
            assert power % 2 == 0
            poly[power//2] += (-1)**(n+loops) * comb(loops, j)
    return [sum(c*m**j for m, c in poly.items()) for j in range(n+1)]


def check_differences():
    # Trefoil and figure-eight shadows, with odd and even strip lengths respectively.
    # The last example joins the two shadows along arcs.
    cases = [([0, 1, 2]*2, (3, 3, 3)), ([0, 1]*2, (4, 4)),
             ([0, 1, 2]*2 + [3, 4]*2, (1, 1, 3, 2, 2))]
    count = repeated = 0
    for word, lengths in cases:
        rows = adjacency(word)
        states = list(bracket_states(word, lengths))
        corners = product(*(range(size+1) for size in lengths))
        table = {p: jones(states, lengths, p) for p in corners}
        # After cancelling opposite twists these have polynomials t+t^3-t^4
        # and t^2-t+1-t^-1+t^-2. Check the normalization before differencing.
        if lengths == (3, 3, 3):
            assert table[2, 2, 2] == [1+3**j-4**j for j in range(10)]
        if lengths == (4, 4):
            assert table[1, 3] == [int(j == 0) + (1+(-1)**j)*(2**j-1) for j in range(9)]
        # In-place forward differences at the all-negative corner. A step in X is 2.
        for i, length in enumerate(lengths):
            for order in range(1, length+1):
                for p in reversed(table):
                    if p[i] >= order:
                        prev = p[:i] + (p[i]-1,) + p[i+1:]
                        table[p] = [a-b for a, b in zip(table[p], table[prev])]
        for alpha, jet in table.items():
            j = sum(alpha)
            support = sum(1 << i for i, a in enumerate(alpha) if a)
            # 2^j alpha! j! [X^alpha u^j]G
            expected = factorial(j) * 2**(j-support.bit_count()) * weight(rows, support)
            assert jet[:j+1] == [0]*j + [expected], (word, alpha, jet, expected)
            count += 1
            repeated += max(alpha) >= 2
    print(f"Bracket differences agree at {count} multi-indices ({repeated} with repetitions).")


# Monomials store variable indices in decreasing order, so max gives the lex leader
# within a homogeneous part. All polynomials below are exact sparse dictionaries.
def add(*terms):
    out = defaultdict(int)
    for scalar, poly in terms:
        for m, value in poly.items():
            out[m] += scalar*value
    return {m: value for m, value in out.items() if value}


def multiply(*polys):
    answer = {(): 1}
    for poly in polys:
        out = defaultdict(int)
        for m, a in answer.items():
            for n, b in poly.items():
                out[tuple(sorted(m+n, reverse=True))] += a*b
        answer = {m: v for m, v in out.items() if v}
    return answer


def substitute(poly, coordinates):
    return add(*((v, multiply(*(coordinates[i] for i in m))) for m, v in poly.items()))


def symbol(rows, j):
    """2^j j! [u^j]G, by collecting the support of each monomial."""
    result = {}
    for m in combinations_with_replacement(reversed(range(len(rows))), j):
        counts = Counter(m)
        multinomial = factorial(j) // prod(factorial(a) for a in counts.values())
        support = sum(1 << i for i in counts)
        c = multinomial * 2**(j-len(counts)) * weight(rows, support)
        if c:
            result[m] = c
    return result


def check_independent():
    leaders = 0
    for k in range(1, 5):
        # Nested chords. Outside chords see successive prefixes, plus one suffix.
        word = []
        for i in range(k):
            word += [i, 2*k-i]
            if i == 0:
                word.append(k)
        word += [k] + list(reversed(range(k))) + list(range(k+1, 2*k+1))
        rows = adjacency(word)
        u = [{(i,): 1} for i in range(k)]
        coords = u[:1] + [add((1, u[i]), (-1, u[i-1])) for i in range(1, k)]
        coords += [{(i,): 1} for i in range(k, 2*k+1)]
        forms = u + [add((1, u[-1]), (-1, u[0]))]
        equations = {}
        for j in range(1, k+1):
            poly = substitute(symbol(rows, j+1), coords)
            scale = -3*(j+1)*2**(j-1)
            expected = add(*((scale, multiply(coords[2*k-i], *([L]*j)))
                             for i, L in enumerate(forms)))
            high = {m: c for m, c in poly.items() if sum(t < k for t in m) >= j}
            assert high == expected, (k, j)
            equations[j] = add((Fraction(1, scale), poly))
        # Multiply the polynomial D by each new factor (z-u_a) in turn.
        D = {1: {(): 1}}
        for a in range(1, k+1):
            row = add(*((1, multiply(v, equations[j])) for j, v in D.items()))
            leader = max(row, key=lambda m: (sum(t < k for t in m), m))
            assert leader == (2*k-a+1,) + (a-1,)*a and row[leader] == 1
            leaders += 1
            D = {j: add((1, D.get(j-1, {})), (-1, multiply(u[a-1], D.get(j, {}))))
                 for j in range(1, a+2)}
    print(f"Independent-set derivatives and {leaders} leading monomials agree for k=1..4.")


def cumulants(p, limit):
    """2^j times the Bernoulli cumulants at p/2, via the logarithmic derivative."""
    out = [0]
    for j in range(1, limit+1):
        out.append(p*2**(j-1) - sum(comb(j-1, i-1)*out[i]*p*2**(j-i-1)
                                    for i in range(1, j)))
    return out


def check_clique():
    half, three = (cumulants(p, 64) for p in (1, 3))
    for j in range(2, 65):
        assert 3*half[j] != three[j]
        if j >= 3:
            assert abs(half[j]) <= factorial(j-1)
            assert abs(three[j]) >= (1+j)*factorial(j-1)
    leaders = 0
    for d in range(2, 6):
        rows = adjacency(list(range(d))*2)
        for s in range(d+1):
            # Product formula on any support of size s, with denominators cleared.
            assert 2*weight(rows, (1 << s)-1) == 3-3**s
        G = [symbol(rows, j) for j in range(d+1)]
        log = [{}]
        coords = [{(i,): 1} for i in range(d)]
        coords[0] = {(i,): -1 if i else 1 for i in range(d)}  # x_1 = p_1 - sum x_i
        pivots = {}
        for j in range(1, d+1):
            row = add((1, G[j]), *((-comb(j-1, i-1), multiply(log[i], G[j-i]))
                                   for i in range(1, j)))
            log.append(row)
            # Evaluate at t ones followed by zeros. Each p_i becomes t, so the
            # derivative at zero of this polynomial in t isolates the p_j term.
            coeff = sum(Fraction((-1)**(t-1)*comb(j, t), t)
                        * sum(c for m, c in row.items() if max(m) < t)
                        for t in range(1, j+1))
            assert 2*coeff == 3*half[j]-three[j]
            # Independently recover the leading terms in degree d by row reduction
            # of all monomial multiples of the actual homogeneous log jets.
            transformed = substitute(row, coords)
            for m in combinations_with_replacement(range(d), d-j):
                v = multiply(transformed, {m: 1})
                while v:
                    lead = max(v)
                    if lead not in pivots:
                        pivots[lead] = add((Fraction(1, v[lead]), v))
                        break
                    v = add((1, v), (-v[lead], pivots[lead]))
        for i in range(1, d):
            assert (i,)*d in pivots, (d, i)
            leaders += 1
    print(f"Clique products, log jets and {leaders} leading powers agree for d=2..5.")
    print("Cumulant inequalities agree through order 64.")


def check_grid():
    comparisons = bounds = 0
    for r in range(1, 5):
        for N in range(1, 5):
            norm = lambda x: sum(map(abs, x))
            points = sorted((x for x in product(range(-N, N+1), repeat=r)
                             if norm(x) <= N), key=norm)
            for index, a in enumerate(points):
                factors = [(i, t) for i, v in enumerate(a)
                           for t in range(-abs(v), abs(v)+1) if t != v]
                assert len(factors) <= 2*N
                for b in points[:index+1]:
                    assert bool(prod(b[i]-t for i, t in factors)) == (a == b)
                    comparisons += 1
    for d, N, clique in product(range(2, 5), range(1, 5), (True, False)):
        r = d+1 if clique else 2*d-1
        survivors = 0
        for order in range(2*N+1):
            for m in combinations_with_replacement(range(r), order):
                if clique:
                    survivors += all(m.count(i) < d for i in range(1, d))
                else:
                    survivors += all(m.count(i) < i or i+d-1 not in m for i in range(1, d))
        factor = d**(d-1) if clique else factorial(d)
        assert survivors <= factor*comb(2*N+r-d+1, r-d+1)
        assert factor <= d**d
        bounds += 1
    print(f"Verified {comparisons} interpolation entries and {bounds} monomial bounds.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions to run the checks.")
    check_differences()
    check_independent()
    check_clique()
    check_grid()
