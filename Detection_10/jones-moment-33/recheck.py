"""Independent check of J3([W30^N, (sigma1 sigma3^-1)^2]P) at t=x^2.

Run python3 -IB recheck.py [path/to/Jones-Vassiliev-Polynomial].
Uses only modular.py and its dependencies, with JVP_check.py at 86ed3865.
The base-p digits of a field element are its coefficients, constant first.
"""
from itertools import product
from math import gcd, lcm
from pathlib import Path
from runpy import run_path

source = run_path(str(Path(__file__).with_name("modular.py")))
MOVES, BITS = source["MOVES"], source["BITS"]
W, P = source["JVP"]["W30"], source["JVP"]["P"]
B = [1, -3] * 2
N = 678974400
# (p, coefficients of x^d, expressed in 1, x, ..., x^(d-1))
fields = [(2, (-1, 0, -1, 0, 0)), (3, (1, 1, 0)), (5, (-1, -1, 0))]


def check_exponent():
    E = 1
    for p, relation in fields:
        q = p**len(relation)
        unipotent = p
        while unipotent < 19:
            unipotent *= p
        E = lcm(E, unipotent, *(q**j - 1 for j in range(1, 20)))
    assert N == 2**6 * 3**4 * 5**2 * 13**2 * 31
    assert E % N == 0 and gcd(E // N, N) == 1
    print("N =", N, "digits of E/N =", len(str(E // N)))


def tables(p, relation):
    d = len(relation)
    q = p**d
    digits = [tuple(z // p**j % p for j in range(d)) for z in range(q)]

    def encode(coeffs):
        return sum((c % p) * p**j for j, c in enumerate(coeffs))

    add = [[encode(i + j for i, j in zip(u, v)) for v in digits] for u in digits]
    times_x = [encode(i + u[-1]*c for i, c in zip((0,) + u[:-1], relation))
               for u in digits]

    def multiply(a, b):
        z = 0
        for digit in reversed(digits[b]):
            z = times_x[z]
            for _ in range(digit):
                z = add[z][a]
        return z

    mul = [[multiply(i, j) for j in range(q)] for i in range(q)]
    assert all(len(set(row)) == q for row in mul[1:])
    powers = [1]
    for _ in range(q - 1):
        powers.append(times_x[times_x[powers[-1]]])
    assert powers[-1] == 1
    return add, mul, powers


def check(p, relation):
    q = p**len(relation)
    add, mul, powers = tables(p, relation)
    trace = [0, 0, 0]
    control = [0, 0, 0]
    order = 1
    basis = list(map("".join, product("012", repeat=4)))
    for wt in range(9):
        states = [s for s in basis if sum(map(int, s)) == wt]
        m = len(states)
        assert m <= 19
        identity = [[int(i == j) for j in range(m)] for i in range(m)]
        # Remove the t^2 shift in each integral move. Row = output state.
        generators = {}
        for letter, paths in MOVES.items():
            matrix = [[0]*m for _ in range(m)]
            for j, s in enumerate(states):
                for target, shift, sign in paths[s]:
                    exponent, rem = divmod(shift, BITS)
                    assert rem == 0
                    v = mul[sign % p][powers[(exponent - 2) % (q - 1)]]
                    row = matrix[states.index(target)]
                    row[j] = add[row[j]][v]
            generators[letter] = matrix

        def compose(a, b):
            result = [[0]*m for _ in range(m)]
            for dest, row in zip(result, a):
                for c, src in zip(row, b):
                    if c:
                        times = mul[c]
                        for j, v in enumerate(src):
                            dest[j] = add[dest[j]][times[v]]
            return result

        def word(letters):
            matrix = identity
            for letter in reversed(letters):
                matrix = compose(generators[letter], matrix)
            return matrix

        def power(matrix, n):
            result = identity
            for bit in bin(n)[2:]:
                result = compose(result, result)
                if bit == "1":
                    result = compose(result, matrix)
            return result

        def inverse(matrix):
            rows = [a + b for a, b in zip(matrix, identity)]
            for i in range(m):
                pivot = next(j for j in range(i, m) if rows[j][i])
                rows[pivot], rows[i] = rows[i], rows[pivot]
                scale = mul[mul[rows[i][i]].index(1)]
                rows[i] = [scale[v] for v in rows[i]]
                for j, row in enumerate(rows):
                    if j != i and row[i]:
                        scale = mul[mul[p - 1][row[i]]]
                        rows[j] = [add[a][scale[b]] for a, b in zip(row, rows[i])]
            result = [row[m:] for row in rows]
            assert compose(matrix, result) == identity
            return result

        u, b, end = power(word(W), N), word(B), word(P)
        assert power(b, q - 1) == identity
        # Compute the exact order across all blocks as an additional check.
        block_order = next(r for r in range(1, q) if (q - 1) % r == 0
                           and power(b, r) == identity)
        order = lcm(order, block_order)
        comm = compose(compose(u, b), compose(inverse(u), inverse(b)))
        knot = compose(comm, end)
        for i, state in enumerate(states):
            k = int(state[-1])
            # Partial quantum trace over the first three strands.
            # Writhe is 3 for both words. The last strand is fixed at k.
            factor = powers[(wt - k - 3 + 2*3) % (q - 1)]
            for tr, mat in ((trace, knot), (control, end)):
                tr[k] = add[tr[k]][mul[factor][mat[i][i]]]
    assert control == [1]*3
    assert trace[0] == trace[1] == trace[2] != 1
    assert (order, trace[0]) == {32: (31, 22), 27: (13, 11), 125: (31, 80)}[q]
    print("q =", q, "order(B) =", order, "J3(P) =", control, "J3 =", trace)


if __name__ == "__main__":
    assert __debug__
    assert P == [1, 2, 3]
    assert source["JVP"]["strands"](W)[0] == list(range(4))
    assert source["JVP"]["strands"](B)[0] == list(range(4))
    check_exponent()
    for field in fields:
        check(*field)
