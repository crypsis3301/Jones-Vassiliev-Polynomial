"""Finite checks for the corner rule and the arm construction in enumerate.md.

Run python3 -IB jones-moment-03/check_arm.py. Only the standard library is used.
The paths, crossing signs and Fox equations are built without enumerate.py.
"""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import count, groupby, product
from pathlib import Path
import runpy


@cache
def contours(n):
    """Binary trees with the enter/return traversals of their parent edge."""
    if not n:
        return ('S',)
    return tuple('E'+a+b+'E' for i in range(n)
                 for a in contours(i) for b in contours(n-1-i))


@cache
def landings(word):
    """Indices after which a half-edge can land, over every cyclic closure order."""
    n = len(word)
    doubled = word*2
    hits = set()
    for i in range(n):
        if doubled[i:i+4] == 'SEEE':
            # Retain the final E as the replacement, now at index zero.
            hits.add((i+3) % n)
            hits.update((i+3+j) % n for j in landings(doubled[i+3:i+n]))
    return frozenset(hits)


def check_corners():
    total = extra = 0
    for n in range(1, 11):
        for contour in contours(n):
            total += 1
            word = 'S'+contour[1:-1]  # Replace the parent edge by the root stem.
            for i in range(len(word)):
                prefix = word+word[:i+1]
                if prefix.endswith(('S', 'SE', 'SEE', 'SSEEEE')):
                    assert i not in landings(word), (word, i)
                    extra += prefix.endswith('SSEEEE')
    print(f'All cyclic closure orders on {total} trees through size 10, '
          f'{extra} SSEEEE corners protected.')


def mark_counts(contour):
    """Direct contour walk with the paper's artificial initial traversal."""
    pos = 0
    marks = [0, 0]

    def protected():
        return ('S'+contour[:pos]).endswith(('S', 'SE', 'SEE', 'SSEEEE'))

    def walk(color):
        nonlocal pos
        pos += 1
        if contour[pos-1] == 'S':
            return
        tests = [protected()]
        for _ in range(2):
            walk(1-color)
            tests.append(protected())
        marks[color] += all(tests)
        assert contour[pos] == 'E'
        pos += 1

    walk(0)
    assert pos == len(contour)
    return marks


def check_coefficients():
    # Only this comparison imports the recurrence under test.
    recurrence = runpy.run_path(str(Path(__file__).with_name('enumerate.py')))
    w, z = Fraction('.27395'), Fraction('.6168')
    values = recurrence['coefficients'](w, z, 9)
    for n in range(1, 10):
        direct = sum(z**k for contour in contours(n) for k in mark_counts(contour))
        assert values[n] == direct*w**n
    print('Direct traversal in both colors agrees with the recurrence through size 9.')


# Each tangle has ports 0,1,2,3 = NW,NE,SE,SW. Each entry gives the exit
# port and the list of visits when starting at that port. A visit records
# a crossing key, a sign factor and whether this is the overpassing strand.
# The product of the two sign factors is the oriented crossing sign.
serial = count()


def crossing(sign, tag=None):
    key = tag, next(serial)
    return {0: (2, [(key, sign, sign > 0)]), 2: (0, [(key, -sign, sign > 0)]),
            3: (1, [(key, 1, sign < 0)]), 1: (3, [(key, -1, sign < 0)])}


def turn(tangle):
    return {(i+1) % 4: ((j+1) % 4, path) for i, (j, path) in tangle.items()}


def assemble(parts, exterior, wires):
    """Glue the given ports. A wire end is a (part index, port index) pair."""
    links = dict(wires+[(b, a) for a, b in wires])
    assert len(links) == 2*len(wires) == 4*len(parts)-4
    assert not set(links).intersection(exterior)
    result = {}
    for i, (p, j) in enumerate(exterior):
        visits = []
        while True:
            j, seq = parts[p][j]
            visits.extend(seq)
            if (p, j) not in links:
                break
            p, j = links[p, j]
        result[i] = exterior.index((p, j)), visits
    # Every strand used here has visits. A closed strand loses some of them.
    assert sum(len(seq) for _, seq in result.values()) == sum(
        len(seq) for part in parts for _, seq in part.values())
    return result


def join(first, *others):
    for other in others:
        first = assemble([first, other], [(0, 0), (1, 1), (1, 2), (0, 3)],
                         [((0, 1), (1, 0)), ((0, 2), (1, 3))])
    return first


def rational(a, p, sign, tag):
    q, r = divmod(a, p)
    child = [turn(rational(p, r, -sign, tag))] if r else []
    return join(*child, *(crossing(sign, tag) for _ in range(q)))


def turned_sum(a, p, b, q, sign, tag):
    return turn(join(rational(a, p, sign, tag), rational(b, q, -sign, tag)))


@cache
def arm(sign, tag):
    # Each tag occurs once per diagram, so the crossing keys are distinct.
    return join(*(turned_sum(1, 3, 2, 7, sign, tag) for _ in range(3)),
                turned_sum(4, 7, 5, 9, -sign, tag))


def side(bits, name):
    blocks = [arm(bit, (name, i)) for i, bit in enumerate(bits)]
    row = turn(join(*blocks, crossing(-1)))
    return join(row, crossing(-1))


def octahedron(t, bits, middle=2):
    top = join(arm(bits[t], 'center'), crossing(1))
    right = side(bits[t+1:], 'R')
    foot = crossing(1)
    left = side(bits[:t], 'L')
    # The T and F twists are +1 along the row. At C the row goes down
    # from its top two ports, so rotate the opposite horizontal twist.
    central = turn(join(*(crossing(-1) for _ in range(middle))))
    # The exterior ports are in cyclic order T,R,F,L.
    return assemble([top, right, foot, left, central],
                    [(0, 0), (1, 2), (2, 2), (3, 0)],
                    [((0, 1), (1, 1)), ((0, 2), (4, 0)), ((0, 3), (3, 1)),
                     ((1, 0), (4, 1)), ((1, 3), (2, 1)), ((2, 0), (4, 2)),
                     ((2, 3), (3, 3)), ((3, 2), (4, 3))])


def fox_shift(tangle):
    """Solve over the integers using unimodular row operations.

    Variables 0 and 1 are the two left colors. Introduce a new variable at
    every underpass. Unit pivots imply uniqueness over every residue ring.
    """
    over, under, output = {}, {}, {}
    for arc, start in enumerate((0, 3)):
        end, visits = tangle[start]
        for key, _, above in visits:
            if above:
                assert key not in over
                over[key] = arc
            else:
                assert key not in under
                new = len(under)+2
                under[key] = arc, new
                arc = new
        output[end] = arc
    assert over.keys() == under.keys() and output.keys() == {1, 2}
    basis = {}
    for key, pair in under.items():
        row = Counter(pair)
        row[over[key]] -= 2
        row = {i: v for i, v in row.items() if v}
        while row:
            i = max(row)
            if i not in basis:
                basis[i] = row
                break
            # Euclidean elimination, with a possible row exchange.
            if abs(row[i]) < abs(basis[i][i]):
                basis[i], row = row, basis[i]
            q = row[i] // basis[i][i]
            for j, v in basis[i].items():
                row[j] = row.get(j, 0)-q*v
                if not row[j]:
                    del row[j]
    assert set(basis) == set(range(2, len(under)+2))
    # The constant solution and left colors (1,0) span all left inputs.
    colors = [1, 0]
    for i in sorted(basis):
        row = basis[i]
        assert abs(row[i]) == 1
        colors.append(-sum(v*colors[j] for j, v in row.items() if j != i)//row[i])
    k = colors[output[1]]-1
    assert colors[output[2]] == k
    return k


def blocks(visits):
    return [tag for tag, _ in groupby(key[0] for key, _, _ in visits if key[0] is not None)]


def check_paths(t, bits):
    diagram = octahedron(t, bits)
    assert [diagram[i][0] for i in range(4)] == [1, 0, 3, 2]
    upper, lower = diagram[3][1], diagram[0][1]
    assert len(upper)+len(lower) == 2*(70*t+43)
    left = [('L', i) for i in range(t)]
    right = [('R', i) for i in reversed(range(t))]
    tags = left+['center']+right
    assert blocks(upper) == tags
    assert blocks(lower) == ['center']+left+right
    # A key appearing on both paths contributes its signed interstrand crossing.
    x, y = ({key: sign for key, sign, _ in path} for path in (upper, lower))
    totals = Counter()
    for key in x.keys() & y.keys():
        totals[key[0]] += x[key]*y[key]
    assert all(abs(totals[tag]) == 16 for tag in tags)
    return tuple(totals[tag]*bit for tag, bit in zip(left+['center']+right[::-1], bits))


def check_arms():
    for sign in (-1, 1):
        assert fox_shift(arm(sign, 'sample')) == 0
    for t in (1, 3, 5):
        results = {check_paths(t, bits) for bits in product((-1, 1), repeat=2*t+1)}
        assert len(results) == 1  # Each bit reverses just its own signed total.
        for sample in [(1,)*(2*t+1), (-1,)*(2*t+1),
                       tuple((-1)**i for i in range(2*t+1))]:
            assert fox_shift(octahedron(t, sample)) == 0
            assert fox_shift(octahedron(t, sample, middle=1)) == 1
        print(f't={t}, {70*t+43} crossings, {2**(2*t+1)} bit assignments, '
              f'ordered passes and interstrand sums of magnitude 16.')
    print('Integral Fox checks passed for both arms and sample identity and +1 tangles.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    check_corners()
    check_coefficients()
    check_arms()
