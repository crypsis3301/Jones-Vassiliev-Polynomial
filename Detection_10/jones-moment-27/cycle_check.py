"""Local checks of cycle.md. Run python3 -IB jones-moment-27/cycle_check.py.

Build a closed Morse diagram, trace its physical components, then sum both
smoothings at every crossing. Use no twist eigenvalue or trace decomposition
in the computation of the left side. All polynomial keys are powers of A.
"""

from functools import cache

ONE = {0: 1}
D = {2: -1, -2: -1}


def shift_into(out, p, e, c=1, period=0):
    for a, b in p.items():
        i = (a + e) % period if period else a + e
        out[i] = out.get(i, 0) + c * b
        if not out[i]:
            del out[i]


def add(p, q, sign=1):
    out = dict(p)
    shift_into(out, q, 0, sign)
    return out


def mul(p, q):
    out = {}
    for a, b in q.items():
        shift_into(out, p, a, b)
    return out


def normalize(p, writhe, period=0):
    out = {}
    shift_into(out, p, -3 * writhe, -1 if writhe % 2 else 1, period)
    return out


# A state pairs the live points, recording the partner of each in order.
@cache
def cup(state, i):
    row = [x + 2 * (x >= i) for x in state]
    row[i:i] = [i + 1, i]
    return tuple(row)


@cache
def cap(state, i):
    x, y = state[i:i + 2]
    loop = x == i + 1
    row = list(state)
    if not loop:
        row[x], row[y] = y, x
    del row[i:i + 2]
    return tuple(a - 2 * (a > i) for a in row), loop


def smooth(ops, period=0):
    """Read from bottom to top. For a closed diagram omit its last loop."""
    states = {(): ONE}
    for index, (op, i) in enumerate(ops):
        new = {}
        for row, p in states.items():
            if op == 'cup':
                new[cup(row, i)] = p
                continue
            out, loop = cap(row, i)
            if op == 'cap':
                e = 0
            else:
                shift_into(new.setdefault(row, {}), p, op, period=period)
                out = cup(out, i)
                e = -op
            target = new.setdefault(out, {})
            if loop and (out or index + 1 != len(ops)):
                shift_into(target, p, e + 2, -1, period)
                shift_into(target, p, e - 2, -1, period)
            else:
                shift_into(target, p, e, period=period)
        states = {s: p for s, p in new.items() if p}
    return states


def topology(ops):
    """Each cup has two legs of opposite direction. Propagate across caps."""
    row, edges, crossings = [], {}, []
    for op, i in ops:
        if op == 'cup':
            a = len(edges) + 1
            edges[a], edges[a + 1] = [a + 1], [a]
            row[i:i] = [a, a + 1]
            continue
        x, y = row[i:i + 2]
        if op == 'cap':
            edges[x].append(y)
            edges[y].append(x)
            del row[i:i + 2]
        else:
            crossings.append((op, x, y))
            row[i], row[i + 1] = y, x
    assert not row
    signs = {}
    count = 0
    for v in edges:
        if v in signs:
            continue
        count += 1
        signs[v] = 1
        stack = [v]
        while stack:
            a = stack.pop()
            for b in edges[a]:
                if b in signs:
                    assert signs[a] == -signs[b]
                else:
                    signs[b] = -signs[a]
                    stack.append(b)
    return count, sum(op * signs[x] * signs[y] for op, x, y in crossings)


def jones(ops, components=1, period=0):
    count, w = topology(ops)
    assert count == components
    p = normalize(smooth(ops, period).get((), {}), w, period)
    if count == 1:
        assert all(a % 4 == 0 for a in p)
    return p


def start(width):
    return [('cup', i) for i in range(width)]


def finish(width):
    return [('cap', i) for i in reversed(range(width))]


def bend(inside):
    return [('cup', 0)] + [(op, i + 1) for op, i in inside] + [('cap', 3)]


def turn(i):
    return [('cap', i), ('cup', i)]


def check_bend():
    # Products of operators act rightmost first.
    i, x, y = [], turn(0), turn(1)
    for before, after in zip([i, x, y, y + x, x + y], [y + x, y, x, x + y, i]):
        assert smooth(start(3) + bend(before)) == smooth(start(3) + after)


def boxes(a, b):
    """Join inner ends of two adjacent two-braids as in Note 11."""
    assert a % 2 == 0 and b % 2 == 1
    return ([('cup', 1)] + [(1 if a > 0 else -1, 0)] * abs(a)
            + [(1 if b > 0 else -1, 2)] * abs(b) + [('cap', 1)])


def cycle(ns, insertion):
    ops = start(3) + insertion
    for n in ns:
        ops += bend([(-1, 0), (-1, 1)] * (3 * n))
    return ops + finish(3)


def expected(ns, vk, a):
    # This is the only place using the proposed formula.
    u = {-4: 1, 4: 1}
    m = ONE
    for n in ns:
        m = mul(m, {-4: -1, 4: -1})
        p = {}
        for j in range(n):
            p[-4 * (3 * j + 2)] = 1
            p[-4 * (3 * j + 1)] = -1
        a = mul(a, p)
    return add(vk, mul(add(m, u), a))


def moment(p, r, sign):
    return sum(b * (a // -4) ** r * (sign if (a // -4) % 2 else 1)
               for a, b in p.items())


def check_cycle():
    lists = [(0, 1), (2, 0, 3), (0, 0), (1, 2), (2, 1, 3), (2, 4, 8, 12, 16, 20)]
    for ns in lists:
        assert jones(cycle(ns, turn(0)), 2) == D
    insertions = [[], boxes(2, -3), boxes(2, 1), boxes(2, 1) + boxes(2, -3)]
    for s in insertions:
        closure = [('cup', 0)] + s + [('cap', 0)]
        vk = jones(closure)
        w = topology(closure)[1]
        # Bottom points are bent to the right in reverse order.
        a = normalize(smooth(start(2) + s)[(3, 2, 1, 0)], w)
        if s == boxes(2, -3):
            assert vk == ONE and a == {-4: 1, 8: 1, 12: -1}
        if s == boxes(2, 1):
            assert vk == {-4: 1, -12: 1, -16: -1}
        for ns in lists:
            ops = cycle(ns, s)
            assert topology(ops) == (1, w + 2 * sum(ns))
            v = jones(ops)
            assert v == expected(ns, vk, a)
            delta = add(v, vk, -1)
            if not all(ns):
                assert not delta
                continue
            for sign in (1, -1):
                k = len(ns) if sign == 1 else sum(n % 2 == 0 for n in ns)
                assert all(moment(delta, i, sign) == 0 for i in range(k))
                assert moment(delta, k, sign) != 0
            for j in range(1, 6):
                if 4 * j in ns:
                    reduced = {}
                    shift_into(reduced, delta, 0, period=4 * j)
                    assert not reduced
    print('5 bends, 6 cup-cap closures and 24 ordinary cycles passed')


def cable(ops):
    """Blackboard double. Each crossing is expanded into four crossings."""
    out = []
    for op, i in ops:
        if op == 'cup':
            offsets = [0, 1]
        elif op == 'cap':
            offsets = [1, 0]
        else:
            offsets = [1, 0, 2, 1]
        out += [(op, 2 * i + j) for j in offsets]
    return out


def satellite(ns):
    # A (2,1) pattern. Compensate the writhe by individual negative curls.
    w = 2 * sum(ns)
    curls = [('cup', 1), (-1, 0), ('cap', 1)] * w
    ops = cycle(ns, curls)
    assert topology(ops) == (1, 0)
    result = cable(start(3)) + [(1, 0)] + cable(ops[3:])
    assert topology(result) == (1, 1)
    return result


def check_cable():
    for j in (3, 4, 5):
        # Exact equality in Z[A,A^-1]/(A^(4j)-1), at all lifts at once.
        assert jones(satellite((2, 4 * j)), period=4 * j) == ONE
    print('zero-framed (2,1) satellite passed for orders 3, 4, 5')
    p = jones(satellite((2, 2, 2, 2)))
    values = [moment(p, i, 1) for i in range(5)]
    assert values == [1, 0, 0, 0, 73728]
    print('four-block satellite Jones moments:', values)


if __name__ == '__main__':
    check_bend()
    check_cycle()
    check_cable()
