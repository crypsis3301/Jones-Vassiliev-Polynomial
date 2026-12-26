"""Exact small Euler counts testing the finite inequalities in strategy.md."""

from itertools import product
from math import e, log, log1p


def euler_counts(multiplicities, budget):
    counts = [1] + [0] * budget
    for cost, number in enumerate(multiplicities, start=1):
        for _ in range(number):
            for value in range(cost, budget + 1):
                counts[value] += counts[value - cost]
    return counts


def verify(multiplicities, budget):
    costs = [j for j, n in enumerate(multiplicities, 1) for _ in range(n)]
    counts = euler_counts(multiplicities, budget)
    cumulative = 0
    for n, count in enumerate(counts[1:], start=1):
        if n == 1:
            cumulative = 1
        cumulative += count
        prices = [x for x in costs if x <= n]
        if not prices:
            assert cumulative == 1
            continue
        m = max(log1p(x * sum(y <= x for y in prices) / n) / x
                for x in set(prices))
        integral = sum(max(0.0, -log(m * x)) for x in prices)
        entropy = log(cumulative)
        lower = sum(max(0.0, log(n / (x * (1 + len(prices)))))
                    for x in prices)
        upper = sum(log(2 * n / x) for x in prices)
        assert lower <= entropy + 1e-9 and entropy <= upper + 1e-9
        assert entropy + 1e-9 >= max(n * m / 2,
                                      integral - (e - 1) * log(2) * n * m)
        # Euler bound with s=2m and a coarse absolute constant in (8).
        upper = 2 * n * m - sum(log1p(-e ** (-2 * m * x)) for x in prices)
        assert entropy <= upper + 1e-9
        assert upper <= integral + 6 * n * m + 1e-9


if __name__ == "__main__":
    tables = 0
    for row in product(range(3), repeat=7):
        verify(row, 40)
        tables += 1
    print(f"{tables} price tables x 40 budgets checked")
