"""Exact finite checks of the Laurent estimates and rational cost rule."""
from math import gcd


def poly_add(*terms):
    p = {}
    for a in terms:
        for i, c in a.items():
            p[i] = p.get(i, 0) + c
    return {i: c for i, c in p.items() if c}


def move(p, j, sign=1):
    return {i+j: sign*c for i, c in p.items()}


def times(p, v):
    return poly_add(*(move(p, j, c) for j, c in v.items()))


def span(p):
    return max(p)-min(p)


def check_laurent():
    one = {0: 1}
    cycl = {2: 1, 1: -1, 0: 1}
    cases = 0
    for m in (1, 5, 7, 11):
        for X in (-24, -12, 12, 24):
            U = X*m
            x = {j*m: 1 for j in range(X)} if X > 0 else {
                j*m: -1 for j in range(X, 0)}
            f = poly_add(one, move(x, 0, -1))
            assert poly_add(f, move(x, m)) == {U: 1}
            W = abs(U)-m
            L, H = ((m, 0) if X > 0 else (0, m))
            for a in range(-m-4, 2*m+6):
                A = (a % 2)*m
                P = poly_add(f, move(x, a))
                N = poly_add({U*(a % 2): 1}, move(P, 0, -1))
                if a == A:
                    assert not N
                    continue
                assert a != L and span(N) == W+abs(A-a)
                for b in range(1, 2*m+5):
                    # cycl*D = cycl*(q^b*f-P) + x*q^(a+b+1).
                    D = poly_add(times(cycl, poly_add(move(f, b), move(P, 0, -1))),
                                 move(x, a+b+1))
                    assert min(D) == min(x)+min(L, a)
                    assert max(D)-2 >= min(x)+W+b-2+max(H, a-1)
                    assert span(N)+2-span(D) <= m+3-b < W-b-2
                    cases += 1
    return cases


def height(p, q):
    p, q = abs(p), abs(q)
    h = 0
    while p and q:
        if p < q:
            p, q = q, p
        h += p//q
        p, q = q, p % q
    return h


def check_fans():
    # lambda adjacent to v. v+j*lambda gives all determinant-one fillings.
    count = 0
    for p in range(-9, 10):
        for q in range(10):
            if gcd(p, q) != 1:
                continue
            u, v = next((u, v) for u in range(-9, 10) for v in range(-9, 10)
                        if u*q - v*p == 1)
            costs = [height(u+j*p, v+j*q) for j in range(-25, 26)]
            for a in range(9, 42):
                less = [b for b, x in enumerate(costs) if x < costs[a]]
                if len(less) != 1:
                    continue
                assert abs(a-less[0]) == 1
                assert (height(p, q) == costs[a]+1 or
                        height(p, q) == 0 and costs[a] == 1)
                count += 1
    return count


if __name__ == '__main__':
    print('Laurent cases', check_laurent())
    print('Unique cheaper fan neighbors', check_fans())
