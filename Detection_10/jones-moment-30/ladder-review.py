"""Independent planar verification for ladder-review.md.

Run python3 -I jones-moment-30/ladder-review.py, with assertions enabled.
No imported data or tensor operations. The trace is on partial matchings
with k defects, hence gives the e_k coefficient of an annular closure.
"""
from functools import lru_cache
from itertools import combinations


def inverse(word):
    return [-i for i in reversed(word)]


# Note 08, Section 3, with the added gap at the incoming end.
x = [-3, 2, 1, 1, 2, 4, 4, 4, 3, 2]
y = [-4, 3, 2, -1, -1, 2, 1, 1, 2, 2, 1, 4, 4, 4, 4, 4]
u = x + inverse(y)
B = u + [4, 3, 2, 1, 1, 2, 3, 4] + inverse(u)
word = [1, 1, 1] + B


def writhe():
    eps = [1, -1, 1, -1, 1]
    w = 0
    for i in word:
        j = abs(i) - 1
        w += (1 if i > 0 else -1) * eps[j] * eps[j + 1]
        eps[j], eps[j + 1] = eps[j + 1], eps[j]
    assert eps == [-1, 1, 1, -1, 1]
    return w


def matchings(n, k):
    """A closing bracket matches the most recent opening bracket."""
    for closes in combinations(range(n), (n-k)//2):
        stack = []
        m = [-1] * n
        for j in range(n):
            if j in closes:
                if not stack:
                    break
                i = stack.pop()
                m[i], m[j] = j, i
            else:
                stack.append(j)
        else:
            assert len(stack) == k
            yield tuple(m)


@lru_cache(None)
def reconnect(m, j):
    """Act by the TL generator. A closed circle is handled by the caller."""
    l, r = m[j], m[j+1]
    if l == r == -1:
        return None
    if l == j+1:
        return m
    b = list(m)
    if l >= 0:
        b[l] = r
    if r >= 0:
        b[r] = l
    b[j], b[j+1] = j+1, j
    return tuple(b)


def cable(m):
    for letter in word:
        # Move strands of the left bundle across the right, rightmost first.
        start = (abs(letter)-1)*m
        for i in reversed(range(m)):
            for j in range(start+i, start+i+m):
                yield j, (1 if letter > 0 else -1)


def close(state, m):
    loops = 0
    for j in reversed(range(m)):
        loops += state[j] == j+1
        state = reconnect(state, j)
        if state is None:
            return None, 0
        state = tuple(i-2 if i > j else i for i in state[:j]+state[j+2:])
    return state, loops


zero = (0, 0, 0, 0)
unit = (1, 0, 0, 0)


def add(p, q):
    return p[0]+q[0], p[1]+q[1], p[2]+q[2], p[3]+q[3]


def power(p, e, sign=1):
    """Multiply by sign * (1+h)^e modulo h^4."""
    a, b, c, d = p
    f = e*(e-1)//2
    g = f*(e-2)//3
    return sign*a, sign*(b+e*a), sign*(c+e*b+f*a), sign*(d+e*c+f*b+g*a)


def planar(m, k):
    """Uncolored blackboard G_m, divided by A^(11m^2), then times (-1)^m."""
    result = zero
    for basis in matchings(3*m, k):
        cup = tuple(reversed(range(3*m, 5*m)))
        v = {basis+cup: unit}
        for j, s in cable(m):
            t = {}
            for state, p in v.items():
                if p == zero:
                    continue
                target = reconnect(state, j)
                if target == state:
                    # 1 + x^s * (-x-x^-1) = -x^(2s).
                    t[state] = add(t.get(state, zero), power(p, 2*s, -1))
                else:
                    t[state] = add(t.get(state, zero), p)
                    if target:
                        t[target] = add(t.get(target, zero), power(p, s))
            v = t
        for state, p in v.items():
            out, n = close(state, m)
            if out == basis:
                for _ in range(n):
                    p = add(power(p, 1, -1), power(p, -1, -1))
                result = add(result, p)
    return tuple((-1)**m * a for a in result)


def single(k):
    """Exact Laurent trace in x, stripped by A^11 only, m=1."""
    ans = {}
    for basis in matchings(3, k):
        v = {(basis+(4, 3), 0): 1}
        for j, s in cable(1):
            t = {}
            for (state, e), p in v.items():
                target = reconnect(state, j)
                if target == state:
                    key = state, e+2*s
                    t[key] = t.get(key, 0)-p
                else:
                    key = state, e
                    t[key] = t.get(key, 0)+p
                    if target:
                        key = target, e+s
                        t[key] = t.get(key, 0)+p
            v = t
        for (state, e), p in v.items():
            out, n = close(state, 1)
            if out == basis:
                if n:
                    ans[e-1] = ans.get(e-1, 0)-p
                    ans[e+1] = ans.get(e+1, 0)-p
                else:
                    ans[e] = ans.get(e, 0)+p
    return {k: v for k, v in ans.items() if v}


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert sum(1 if j > 0 else -1 for j in word) == 11
    assert writhe() == -3
    assert single(3) == {}
    f = single(1)
    assert all(e % 2 == 0 for e in f)
    W = {e//2-5: -a for e, a in f.items()}
    assert (min(W), max(W)) == (-19, 18)
    assert sum(W.values()) == 1
    assert sum(e*a for e, a in W.items()) == 0
    assert sum((-a if e % 2 else a) for e, a in W.items()) == 1
    print("W ascending from -19", [W.get(i, 0) for i in range(-19, 19)], flush=True)
    for m in range(1, 4):
        for k in range(3*m, m, -2):
            p = planar(m, k)
            print("m, k, coefficients", m, k, p, flush=True)
            assert p == (0, 0, 0, -96*m*(m-1)*(m+4) if k == m+2 else 0)
