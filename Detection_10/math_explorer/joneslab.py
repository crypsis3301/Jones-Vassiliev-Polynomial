"""Finite tests on closed three-strand braid shadows.

Vertices are numbered from zero in word order. A bit set at i means the
positive generator at i (left strand over). The Jones variable is t=A^-4.
"""

from collections import defaultdict


def _check_shadow(shadow):
    if len(shadow) > 10 or any(type(i) is not int or i not in (1, 2) for i in shadow):
        raise ValueError("Use at most ten crossings with generators 1 and 2")


def _walk(shadow):
    """Follow the oriented closure, recording (vertex, incoming from left)."""
    _check_shadow(shadow)
    position = 1
    walk = []
    for strands in range(1, 4):
        for i, generator in enumerate(shadow):
            if position in (generator, generator + 1):
                walk.append((i, position == generator))
                position = 2 * generator + 1 - position
        if position == 1:
            break
    if strands != 3:
        raise ValueError("The closed braid must have exactly one component")
    return walk


def _multiply(state, crossing):
    """Right multiply in TL_3. Keys are (basis word, exponent of A)."""
    j = abs(crossing)
    sign = 1 if crossing > 0 else -1
    result = defaultdict(int)
    for (basis, power), coeff in state.items():
        # sigma_j^sign = A^sign I + A^-sign e_j.
        if basis and basis[-1] == j:
            # e_j^2 = delta e_j, A^sign + A^-sign delta = -A^(-3 sign).
            result[basis, power - 3 * sign] -= coeff
        else:
            result[basis, power + sign] += coeff
            # e_i e_j e_i = e_i for the two distinct generators.
            product = basis[:1] if len(basis) == 2 else basis + (j,)
            result[product, power - sign] += coeff
    return {key: value for key, value in result.items() if value}


def jones(word):
    """Normalized Jones polynomial of a closed three-braid knot, as power -> coefficient."""
    word = list(word)
    if any(type(x) is not int for x in word):
        raise ValueError("Use signed integer generators")
    _walk([abs(x) for x in word])
    state = {((), 0): 1}
    writhe = 0
    for crossing in word:
        state = _multiply(state, crossing)
        writhe += 1 if crossing > 0 else -1

    # Closing I, e_i, e_i e_j gives respectively delta^2, delta, 1.
    trace = ({4: 1, 0: 2, -4: 1}, {2: -1, -2: -1}, {0: 1})
    result = defaultdict(int)
    for (basis, power), coeff in state.items():
        for shift, scalar in trace[len(basis)].items():
            exponent = power + shift - 3 * writhe
            if exponent % 4:
                raise ArithmeticError("Expected integral Jones powers for a knot")
            result[-exponent // 4] += coeff * scalar * (-1 if writhe % 2 else 1)
    return {power: coeff for power, coeff in result.items() if coeff}


def _signed(shadow, mask):
    return [g if mask & (1 << i) else -g for i, g in enumerate(shadow)]


def _descending(walk):
    """Generate all assignments with a first-over traversal, in either direction."""
    certificates = {}
    for step in (1, -1):
        for start in range(len(walk)):
            signs = {}
            for k in range(len(walk)):
                vertex, left = walk[(start + k * step) % len(walk)]
                signs.setdefault(vertex, left)
            mask = sum(1 << i for i, positive in signs.items() if positive)
            certificates.setdefault(mask, (start, step))
    return certificates


def _cuts(walk):
    """Count graph edges crossing each proper bipartition, keeping vertex 0 inside."""
    n = len(walk) // 2
    edges = [(walk[k - 1][0], vertex) for k, (vertex, _) in enumerate(walk)]
    minimum, minimizing_side, count = None, [], 0
    for side in range(1, 1 << n, 2):
        if not 2 <= side.bit_count() <= n - 2:
            continue
        count += 1
        size = sum(((side >> a) ^ (side >> b)) & 1 for a, b in edges)
        if minimum is None or size < minimum:
            minimum = size
            minimizing_side = [i for i in range(n) if side & (1 << i)]
    return {
        "partition_count": count,
        "min_edges": minimum,
        "minimizing_side": minimizing_side,
        # Each edge between sides must cross any separating circle at least once.
        "possible_four_point_cut": minimum is not None and minimum <= 4,
    }


def _set_bits(bits):
    while bits:
        low = bits & -bits
        yield low.bit_length() - 1
        bits ^= low


def _support(n, units):
    """First degree allowing nonzero F2 support inside units, with a witness.

    Column m is the value vector of product(x_i for i in m) on the complement
    of units. Monomials are independent on the full cube, so a dependency
    on the complement gives a nonzero polynomial supported inside units.
    """
    size = 1 << n
    full = (1 << size) - 1
    outside = full ^ sum(1 << a for a in units)
    truth = [full]
    for i in range(n):
        coordinate = sum(1 << a for a in range(size) if a & (1 << i))
        truth.extend([values & coordinate for values in truth])

    pivots = {}
    ranks = []
    witness = 0
    columns = 0
    for degree in range(n + 1):
        for m, values in enumerate(truth):
            if m.bit_count() != degree:
                continue
            columns += 1
            column, combination = values & outside, 1 << m
            while column:
                p = column.bit_length() - 1
                if p not in pivots:
                    pivots[p] = (column, combination)
                    break
                vector, relation = pivots[p]
                column ^= vector
                combination ^= relation
            else:
                witness = witness or combination
        ranks.append({"degree": degree, "columns": columns, "rank": len(pivots)})
        if witness:
            monomials = list(_set_bits(witness))
            values = 0
            for m in monomials:
                values ^= truth[m]
            if not values or values & outside:
                raise ArithmeticError("Invalid support witness")
            return {"minimum_degree": degree, "ranks": ranks,
                    "monomial_masks": monomials, "support_masks": list(_set_bits(values))}
    raise ValueError("The empty set admits no nonzero support")


def analyze(shadow):
    """Exhaust all signs on a knot shadow such as [1, 2] * 4."""
    shadow = list(shadow)
    walk = _walk(shadow)
    n = len(shadow)
    units = [a for a in range(1 << n) if jones(_signed(shadow, a)) == {0: 1}]
    descending = _descending(walk)
    if not descending.keys() <= set(units):
        raise ArithmeticError("A descending diagram failed the Jones normalization check")
    mask = next(iter(descending))
    start, step = descending[mask]
    braid = _signed(shadow, mask)
    encounters = []
    for k in range(len(walk)):
        vertex, left = walk[(start + k * step) % len(walk)]
        encounters.append({"vertex": vertex, "over": left == (braid[vertex] > 0)})
    return {
        "shadow": shadow, "crossings": n, "assignments": 1 << n,
        "unit_count": len(units), "unit_masks": units,
        "descending_count": len(descending), "descending_masks": sorted(descending),
        "witness": {"mask": mask, "braid": braid, "start": start, "step": step,
                    "encounters": encounters, "jones": {str(k): v for k, v in jones(braid).items()}},
        "cuts": _cuts(walk),
        "support": _support(n, units),
        "scope": (
            "Bit i means positive crossing i, numbered from zero. Each monomial mask "
            "selects variables in one product over F2. The minimum degree is for any "
            "nonzero function supported inside the Jones-one set on this shadow. "
            "Descending assignments certify unknots. Other units remain unclassified "
            "by this test. A cut of at most four edges is only a necessary condition "
            "for a four-point circle with at least two crossings on each side. "
            "These tests do not decide Jones detection or minimality."
        ),
    }


def run(h: int = 4) -> dict:
    """Test the closure of (sigma_1 sigma_2)^h with all choices of signs."""
    if type(h) is not int or h not in (1, 2, 4, 5):
        raise ValueError("Use h in {1, 2, 4, 5} for a knot with at most ten crossings")
    return {"h": h, **analyze([1, 2] * h)}
