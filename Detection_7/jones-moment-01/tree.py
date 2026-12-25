"""Exact checks for tree.md, standard library only. All displayed decimals are diagnostic."""
from fractions import Fraction as F
from itertools import product

# A nonempty tree has two colors, three possible input states (1,2,3)
# and three output states after its return edge. Store in this order.
def index(color, entry, exit_state):
    return 9 * color + 3 * (entry - 1) + exit_state - 1


def rules(z):
    # Column 18 holds the weight of an empty child. The other columns
    # describe nonempty children of the opposite color.
    def child(color, previous, result):
        if result == 0:
            return 18
        return index(1 - color, min(previous + 1, 3), result)

    for color, entry, left, right in product(range(2), range(1, 4), range(4), range(4)):
        mark = color == 0 and max(entry, left, right) <= 2
        yield (index(color, entry, min(3, right + 1)),
               child(color, entry, left), child(color, left, right),
               z.numerator if mark else z.denominator)


def mass(row):
    return sum(row[:3]) + sum(row[9:12])


def tree_cap(w, z, scale=10**12):
    """Rounded-up iteration yields a rational supersolution. Check it directly."""
    choices = list(rules(z))
    den = scale * w.denominator * z.denominator
    row = [0] * 18 + [scale]
    for _ in range(100000):
        terms = [0] * 18
        for out, i, j, factor in choices:
            terms[out] += w.numerator * factor * row[i] * row[j]
        updated = [(t + den - 1) // den for t in terms] + [scale]
        if updated == row:
            assert all(t <= den * u for t, u in zip(terms, row))
            return F(mass(row), scale), row[:18]
        if max(updated) > 10 * scale:
            break
        row = updated
    raise ArithmeticError("No tree supersolution found with the given iteration budget")


def tree_coefficients(w, z, count):
    """Entry m equals w^m times the marked-tree coefficient of size m."""
    choices = list(rules(z))
    rows = [[0] * 18 + [1]]
    values = [F(0)]
    for m in range(1, count + 1):
        # Integer entries retain a factor z.denominator ** m.
        row = [0] * 19
        for l, r in zip(rows, reversed(rows)):
            for out, i, j, factor in choices:
                row[out] += factor * l[i] * r[j]
        rows.append(row)
        values.append(mass(row) * (w / z.denominator)**m)
    return values


def template_counts(M):
    q = {-3: F(0), -2: F(0), -1: F(0)}
    r = F(1)
    for i in range(M + 1):
        q[i] = (r + {0: -1, 1: -10, 2: 2}.get(i, 0)
                - 24*q[i-1] - 12*q[i-2] - 2*q[i-3]) / 16
        r *= F(4*i - 6, i + 1)
        if i >= 5:
            yield q[i] - 2 * (-1)**i


def small_template_factor(m, z):
    """Average over root edges and over the map paired with its dual."""
    b = 1/z - 1

    def weight(v, a):
        h = min(a*(a-1)//2, (3*a - (3 if 0 < a < v else 0))//2)
        return z**a * (1 + F(3*a, m)*b + F(h, m)*b*b)

    def upper(v):
        return max(weight(v, a) for a in range(max(4*v-2*m, 0), v+1))

    return max((upper(v) + upper(m+2-v))/2
               for v in range((m+8)//3, (m+2)//2+1))


def check(d, w, z, M=180, details=False):
    """Check the majorant for a supplied triangle factor. Verify z separately."""
    x, w, z = 1/F(d), F(w), F(z)
    assert 0 < x < F(1, 2) and 0 < z <= 1 and M >= 18
    p = 2*x/(1-x)
    R = x*x/(1-2*x)
    E = x*x*(1-x)/(1-x-2*x*x)
    O = R-E
    D = 2*x+2*O
    assert max(p, D) <= w
    cap, row = tree_cap(w, z)
    values = tree_coefficients(w, z, M-3)
    tail = 3*w**3*(cap-sum(values))/M
    assert tail >= 0
    five = (w-p)*(w**4-D**4) + p*((w*w-3*p*p/4)**2-D**4/16)
    assert five > 0
    small = F(0)
    for k, q in enumerate(template_counts(18), 5):
        if k >= 7:
            small += q*w**k * small_template_factor(k+1, z)
    middle = sum(3*w**3*values[k-3]/(k-1) for k in range(19, M+1))
    P = five + small + middle + tail
    X = (w-2*x-4*R-P)/2
    Y = X+P
    assert min(P, X) > 0 and Y+2*O < 1

    def gap(T):
        assert 0 <= T <= O
        def seq(j):
            a, e, t = Y+j*(O-T), j*E, j*T
            return a*a/(1-a) + (e+t)*((1-a)**-2-1) + 2*e*t/(1-a)**3
        return X - seq(2) - p*(Y+seq(1))

    slack = gap(2*x**3)
    print("tree cap", float(cap), "row / 10^12", row)
    print("five, small, middle, tail", *(float(t) for t in (five, small, middle, tail)))
    print("P, X, sum slack, no Fox", *(float(t) for t in (P, X, slack, gap(0))))
    assert slack > 0
    return (P, X, slack, gap(0)) if details else slack


if __name__ == "__main__":
    d, w, z = map(F, ("9.52", ".26944", ".64914"))
    p = 2/(d-1)
    assert z*z >= 1 - F(7, 8)*(p/w)**3
    assert check(d, w, z, M=120) > F(15, 10**6)
