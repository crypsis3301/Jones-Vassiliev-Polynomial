"""Finite checks for the original and refined gap bounds and binomial weights.

For Q=V(z)V(1/z), sample Q^n in [-bn,bn] at multiples of d and,
for the refined bound, in every admissible residue class modulo d.
Translating V or negating it leaves Q unchanged. All arithmetic is integral.
"""

from itertools import product
from math import comb, gcd


def multiply(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] += x * y
    return out


def examples():
    # Exhaust {0,1,-1} through span 6, modulo sign and translation.
    for b in range(1, 7):
        for middle in product((-1, 0, 1), repeat=b - 1):
            for last in (-1, 1):
                yield (1, *middle, last)
    yield (2, -1, 0, 0, 3, 0, -2)
    yield (1,) + (0,) * 10 + (-1,)
    yield (2, 0, -3) + (0,) * 9 + (1,)


def binomial_checks(row, length):
    # Each positive superlevel set of these weights is an interval.
    # At least floor(size / length) of its indices must have nonzero entries.
    trials = 0
    for m in (7, 32, 128):
        weights = [comb(m, j) for j in range(m + 1)]
        for shift in range(-m, len(row)):
            total = hit = peak = 0
            for j in range(max(0, -shift), min(m + 1, len(row) - shift)):
                total += weights[j]
                peak = max(peak, weights[j])
                if row[shift + j]:
                    hit += weights[j]
            if length * hit < total - (length - 1) * peak:
                raise AssertionError((row, length, m, shift))
            trials += 1
    return trials


def main():
    cases = blocks = weighted = zeros = longest = 0
    refined_cases = classes = refined_blocks = 0
    for v in examples():
        b = len(v) - 1
        q = multiply(v, v[::-1])
        g = gcd(*(i - b for i, x in enumerate(q) if x))
        power = [1]
        for n in range(1, 26):
            power = multiply(power, q)
            radius = b * n
            for d in range(1, 6):
                m = gcd(g, d)
                r = d // m
                if n >= r * r:
                    refined_cases += 1
                    k = 2 * (b // m) * r  # m divides b since q has degree b
                    for a in range(0, d, m):
                        start = (radius + a) % d
                        residue = power[start::d]
                        if not any(residue):
                            raise AssertionError(("empty class", v, n, d, a))
                        classes += 1
                        # Each index from k-1 on ends exactly one full block.
                        run = 0
                        for i, x in enumerate(residue):
                            run = 0 if x else run + 1
                            if run >= k:
                                end = start + i * d - radius
                                raise AssertionError(("zero block", v, n, d, a, k, end))
                        refined_blocks += max(0, len(residue) - k + 1)

                length = 2 * b * d
                row = power[radius % d::d]  # index i represents z^(i-bn)
                windows = len(row) - length + 1
                if windows <= 0:
                    continue
                cases += 1
                blocks += windows
                run = 0
                for i, x in enumerate(row):
                    run = 0 if x else run + 1
                    zeros += int(x == 0)
                    longest = max(longest, run)
                    if run >= length:
                        raise AssertionError((v, n, d, (i - len(row) // 2) * d))
                if n == 25 and v in ((1, 1, 1, -1), (1, 0, 0, -1)):
                    weighted += binomial_checks(row, length)
    print(f"{cases} nonvacuous cases, {blocks} blocks, {zeros} sampled zeros, "
          f"longest zero run {longest}, {weighted} binomial shifts passed")
    print(f"Refined bound passed for {refined_cases} cases, "
          f"{classes} nonempty classes, {refined_blocks} blocks")


if __name__ == "__main__":
    main()
