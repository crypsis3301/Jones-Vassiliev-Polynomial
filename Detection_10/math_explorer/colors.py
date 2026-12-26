"""A5 meridian colors for signed braids, read from top to bottom.

Positive sigma_i acts by (a,b) -> (aba^-1,a), with permutations composed
right to left. Trace closure identifies the two boundary tuples. By the
Wirtinger presentation, a fixed tuple with a noncommuting pair gives a
nonabelian image of the knot group. The unknot group is cyclic. Absence of
this particular finite image gives no certificate of unknottedness.
"""

from functools import cache
from itertools import combinations, permutations


def _mul(a, b):
    return tuple(a[i] for i in b)


def _inv(a):
    return tuple(a.index(i) for i in range(5))


def _even(a):
    return sum(x > y for x, y in combinations(a, 2)) % 2 == 0


_S5 = tuple(permutations(range(5)))
_A5 = tuple(p for p in _S5 if _even(p))
_INDEX = {p: i for i, p in enumerate(_A5)}


def _validate(n, word, *, knot):
    if type(n) is not int or n < 1:
        raise ValueError("Expected a positive number of strands")
    word = tuple(word)
    if any(type(g) is not int or not 1 <= abs(g) < n for g in word):
        raise ValueError("Expected signed braid generators from 1 to n-1")
    if knot:
        ends = list(range(n))
        for g in word:
            i = abs(g) - 1
            ends[i], ends[i+1] = ends[i+1], ends[i]
        i = 0
        for step in range(n):
            i = ends[i]
            if not i and step < n - 1:
                raise ValueError("The trace closure must be a knot")
    return word


def _colors(meridians):
    try:
        top = tuple(tuple(p) for p in meridians)
    except TypeError as exc:
        raise ValueError("Expected a sequence of permutations") from exc
    if any(any(type(x) is not int for x in p) or p not in _INDEX for p in top):
        raise ValueError("Expected even permutations of 0 through 4")
    return top


def _act(word, top):
    """Direct evaluation, independent of the search tables and pruning."""
    state = list(top)
    for g in word:
        i = abs(g) - 1
        a, b = state[i], state[i+1]
        if g > 0:
            state[i], state[i+1] = _mul(_mul(a, b), _inv(a)), a
        else:
            state[i], state[i+1] = b, _mul(_mul(_inv(b), a), b)
    return tuple(state)


def braid_action(word, meridians):
    """Return bottom colors as lists in zero-based one-line notation."""
    top = _colors(meridians)
    word = _validate(len(top), word, knot=False)
    return [list(p) for p in _act(word, top)]


def verify_witness(n, word, meridians):
    """Check a full top tuple. Raise ValueError outside the knot domain."""
    word = _validate(n, word, knot=True)
    try:
        top = _colors(meridians)
    except ValueError:
        return False
    return (len(top) == n and _act(word, top) == top
            and any(_mul(a, b) != _mul(b, a) for a, b in combinations(top, 2)))


@cache
def _conjugation(p):
    """Table for conjugation of all A5 elements by a relabeling in S5."""
    inv = _inv(p)
    return tuple(_INDEX[_mul(_mul(p, a), inv)] for a in _A5)


@cache
def _extensions(choices, stabilizer):
    """One color per orbit, with its stabilizer for the next position."""
    rows = []
    seen = set()
    for i in choices:
        if i in seen:
            continue
        seen.update(_conjugation(p)[i] for p in stabilizer)
        rows.append((i, tuple(p for p in stabilizer if _conjugation(p)[i] == i)))
    return tuple(rows)


def _representatives(n):
    def extend(prefix, choices, stabilizer):
        if len(prefix) == n:
            if any(_conjugation(_A5[a])[b] != b for a, b in combinations(prefix, 2)):
                yield prefix
            return
        for i, subgroup in _extensions(choices, stabilizer):
            yield from extend(prefix + (i,), choices, subgroup)

    # Identity at index zero forces every meridian to be trivial.
    for i, stabilizer in _extensions(tuple(range(1, len(_A5))), _S5):
        choices = tuple(sorted({_conjugation(p)[i] for p in _A5}))
        yield from extend((i,), choices, stabilizer)


def orbit_representatives(n):
    """Yield noncommuting top tuples within one A5 class, up to S5.

    Following the knot, each underpass conjugates by an A5 element. Thus
    after choosing the first color, require the same A5 class even for
    5-cycles, which split into two classes. Simultaneous S5 conjugation
    preserves every crossing and the trace condition. Once a prefix is
    fixed, two extensions are equivalent precisely under its stabilizer.
    This yields one representative per orbit before testing the word.
    """
    _validate(n, (), knot=False)
    for state in _representatives(n):
        yield tuple(_A5[i] for i in state)


def find_witness(n, word):
    """Search all A5 images of a braid knot. Return a JSON-ready tuple or None.

    Cost is exponential in the strand count. A negative result rules out
    nonabelian A5 images only, including images in proper subgroups.
    """
    word = _validate(n, word, knot=True)
    positive = [_conjugation(p) for p in _A5]
    negative = [_conjugation(_inv(p)) for p in _A5]
    for top in _representatives(n):
        state = list(top)
        for g in word:
            i = abs(g) - 1
            a, b = state[i], state[i+1]
            if g > 0:
                state[i], state[i+1] = positive[a][b], a
            else:
                state[i], state[i+1] = b, negative[b][a]
        if tuple(state) == top:
            witness = [list(_A5[i]) for i in top]
            if not verify_witness(n, word, witness):
                raise ArithmeticError("A5 witness failed direct replay")
            return witness
    return None
