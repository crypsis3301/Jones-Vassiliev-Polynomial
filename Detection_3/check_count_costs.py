#!/usr/bin/env python3
"""Finite checks for the counting proof. Use Python 3.10 or later."""


def check(ok, message):
    if not ok:
        raise ValueError(message)


def check_costs():
    """Stress tests for the quotient encoding and the exponent in the count."""
    # Write the shortest target as the sum of the first q-u basis vectors.
    # Include all q basis vectors as generators. Enumerate additional generators.
    # Discard systems that shorten this expression. Check that deleting at
    # most 3u coordinates leaves every generator of Hamming weight at most 1.
    from itertools import combinations
    tests = 0
    for q in range(1, 5):
        basis = [1 << i for i in range(q)]
        extra = [x for x in range(1, 1 << q) if x not in basis]
        for size in range(len(extra) + 1):
            for chosen in combinations(extra, size):
                distances = [i.bit_count() for i in range(1 << q)]
                for x in chosen:
                    distances = [min(d, distances[i ^ x] + 1) for i, d in enumerate(distances)]
                for u in range(q + 1):
                    if distances[(1 << (q-u)) - 1] != q-u:
                        continue
                    tests += 1
                    check(any(mask.bit_count() >= q - 3*u
                              and all((x & mask).bit_count() <= 1 for x in chosen)
                              for mask in range(1 << q)), "exceptional coordinates")
    # Leading quadratic cost with y = k/h, 0 <= k <= h.
    tight = 0
    for h in range(1, 501):
        for k in range(h+1):
            bits = h*k + k*k + h*min(k, 3*(h-k))
            check(16*bits <= 33*h*h, "leading cost")
            if 16*bits == 33*h*h:
                check(4*k == 3*h, "unexpected peak")
                tight += 1
    check(tight == 125, "missing peak")
    print(f"Checked {tests} generator systems with targets and the cost peak through genus 500.")

    # At c=ell the two upper bounds on the combined bit costs are maximal.
    # Check integer parameters, including the case D>h.
    cases = 0
    for h in range(1, 25):
        for deficit in range(4*h - 2):
            r = 6*h - 3 - deficit
            for j in range(h, r + 1):
                excess = j - 2*h + deficit
                for ell in range(max(0, h - excess), h + 1):
                    s = j - 2*h + ell
                    if not 0 <= s <= r - 2*h:
                        continue
                    z = h-ell
                    star = 3*(excess-z)*(r-2*h-s)
                    lift = ell*s
                    edge = 3*(deficit+excess)*ell
                    branch = j*(j-ell)
                    if excess <= h:
                        bits = star + (lift if deficit > h else min(lift, edge)) + branch
                    else:
                        bits = s*(r-j) + branch
                    check(16*bits <= 33*h*h + 16*15*h*excess, "excess cost")
                    cases += 1
    print(f"Checked the cutoff accounting for {cases} admissible parameter tuples.")


def check_joint():
    # Integer exponent accounting. One power is saved by transfer at e=0
    # when h>1. At e>=1 the first 15h bits are included in the O(h) term.
    for h in range(2, 501):
        for e in range(4*h - 2):
            for log_n in (15*h, 15*h + 1, 50*h, 100*h*h):
                used = 15*h*e + (4*h - 3 - max(1, e))*log_n
                check(used <= 15*h + (4*h - 4)*log_n, "joint power accounting")
        check(4*h - 4 - (6*h - 3) == -2*h - 1, "probability exponent")
    print("Joint exponent calculations checked through genus 500.")


def check_all_cutoffs():
    for h in range(2, 501):
        for r in range(2*h, 6*h-2):
            depth = max(0, r-4*h+4)
            check(depth <= 2*h+1, "depth")
            check(r-depth <= 4*h-4, "dimension")
            check(r*depth <= 12*h*h, "branch count")
    print("All-cutoff branch bounds checked through genus 500.")


if __name__ == "__main__":
    check_costs()
    check_joint()
    check_all_cutoffs()
