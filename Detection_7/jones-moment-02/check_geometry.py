"""Finite examples and exact threshold checks in shadows.tex. Python 3.10+."""

from collections import Counter
from fractions import Fraction


def check_threshold():
    # w = log_2 M. All powers used at w = 1000 below are integers.
    w = 1000
    M = 2**w
    assert 2**(w//4) > 40*w
    assert 2**(w//20) >= 5                 # m >= M^(1/5)
    assert 2**(2*w//5) >= w*w
    assert 2**(32*w//1000) >= 8*w          # shortcut tail
    assert 4*2**(90*w//1000) >= w         # character bias
    max_L = 68*w//1000
    max_R = 17*w//1000
    assert 2*(2*max_L+1) <= w
    assert 8*(w//1000) <= w
    assert 40*w*M-3 >= max_R*(38*3*M+1)
    assert 1+2*(2*max_L+1)**2 < M
    # All powers 2^(a w)/w^j needed above increase for w >= 1000.
    # 2/3 < ln(2) < 3/4 follows from the series for 2 atanh(1/3).
    lo, hi = Fraction(2, 3), Fraction(3, 4)
    for a, j in [(250, 1), (400, 2), (32, 1), (90, 1)]:
        assert a*lo > j
    assert 100**2 >= 4*3000*hi
    assert (2500*lo)**3 >= (6000*hi)**2   # absorbing 2 in Theorem 1
    # For n>=2^2500, M>=n^(2/5)/2. Compare to n^(1/3) and n^(10/27).
    assert (Fraction(2, 5)-Fraction(10, 27))*2500 >= 1
    assert (Fraction(2, 5)-Fraction(1, 3))*2500 >= 1
    print("Threshold inequalities pass at w=1000 and n=2^2500.")


def second_circle(q):
    d = q*q+1
    word = []
    x = 0
    for j in range(d):
        assert x == (2*q*j) % (2*d)
        word.append(x)
        x = (-1-x) % (2*d)
        assert x == (-1-2*q*j) % (2*d)
        word.append(x)
        x = (2*q-1-x) % (2*d)
    assert x == 0 and len(set(word)) == 2*d
    return word


def check_examples():
    assert second_circle(2) == [0, 9, 4, 5, 8, 1, 2, 7, 6, 3]
    cases = stars = contacts = 0
    for q in list(range(4, 65)) + [73, 101, 128, 157, 200]:
        circle = second_circle(q)
        pos = {x: i for i, x in enumerate(circle)}
        n = len(circle)-1
        # First list is indexed by the equator labels 1,...,n.
        # In the second list the index of label x is n + pos[x].
        for t in range(1, q//4+1):
            intervals = []
            centers = []
            batches = 0
            for a in range(1, q//2-2*t+2, 2*t):
                arms = [circle[2*j] for j in range(a, a+2*t)]
                assert arms == sorted(arms)
                center = arms[t-1]+1
                assert arms[t-1] < center < arms[t]
                intervals.append((arms[0], arms[-1]))
                intervals.append((n+pos[arms[0]], n+pos[arms[-1]]))
                centers.append((n+pos[center], n+pos[center]))
                batches += 1
            supports = sorted(intervals+centers)
            assert all(left[1] < right[0] for left, right in zip(supports, supports[1:]))
            assert batches == q//(4*t)
            cases += 1
            stars += batches
        for L in (2, 3, 5, 10, 20, 40):
            if q <= 2*L:
                continue
            equator_blocks = n//L
            # Count all unordered label pairs in common pure full blocks.
            counts = Counter()
            for x in range(1, n+1):
                u = (x-1)//L
                v = (n+pos[x]-1)//L
                if u < equator_blocks and (v+1)*L <= 2*n and v*L >= n:
                    counts[u, v] += 1
            assert sum(c*(c-1)//2 for c in counts.values()) <= 2*(2*L+1)**2
            contacts += 1
    print(f"Equatorial example passes for {cases} (q,t) choices, {stars} disjoint-star instances.")
    print(f"Pure-block contact bounds pass for {contacts} (q,L) choices.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run the checks.")
    check_threshold()
    check_examples()
