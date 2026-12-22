"""Finite check of the marking identity for contiguous Gauss-word blocks.

Use a test class closed under insertion and deletion of connected components.
The components are the shadows of a curl, a trefoil, and a (2,5) torus knot,
with one fixed rooted word for each. Mark the latter two as test patterns.
They stand in for an arbitrary set of witnesses. This is a combinatorial
check only. No nontrivial Jones unit is assumed or constructed.
"""

from collections import Counter
from math import comb, prod


def paired_words(n):
    """Every word on n pairs, canonically labelled by first appearance."""
    if n == 0:
        yield ()
        return
    for tail in paired_words(n - 1):
        shifted = tuple(i + 1 for i in tail)
        for gap in range(len(shifted) + 1):
            yield (0,) + shifted[:gap] + (0,) + shifted[gap:]


def accepted(word):
    """Return whether each interlacement component is a permitted word."""
    n = len(word) // 2
    starts = [word.index(i) for i in range(n)]
    ends = [word.index(i, starts[i] + 1) for i in range(n)]
    # Every allowed component has even degrees.
    if any((l - r) % 2 == 0 for l, r in zip(starts, ends)):
        return False
    neighbors = [set() for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            if starts[j] < ends[i] < ends[j]:
                neighbors[i].add(j)
                neighbors[j].add(i)
    seen = set()
    for i in range(n):
        if i in seen:
            continue
        component = {i}
        stack = [i]
        while stack:
            new = neighbors[stack.pop()] - component
            component.update(new)
            stack.extend(new)
        if len(component) not in (1, 3, 5):
            return False
        if [j for j in word if j in component] != sorted(component) * 2:
            return False
        seen.update(component)
    return True


def scan(word, k):
    """Read consecutive windows directly, independently of accepted()."""
    return sum(
        len(set(word[i:i + k])) == k
        and word[i:i + k] == word[i + k:i + 2 * k]
        for i in range(len(word) - 2 * k + 1)
    )


def check(limit=8):
    counts = []
    checked = 0
    for n in range(limit + 1):
        histogram = Counter()
        total = 0
        for word in paired_words(n):
            total += 1
            if accepted(word):
                histogram[scan(word, 3), scan(word, 5)] += 1
        assert total == prod(range(1, 2 * n, 2))
        counts.append(sum(histogram.values()))
        # [v^a w^b] B(z / L^2)/L, where L=1-v z^3-w z^5.
        for a in range(n // 3 + 1):
            for b in range((n - 3 * a) // 5 + 1):
                m = n - 3 * a - 5 * b
                observed = sum(
                    count * comb(x, a) * comb(y, b)
                    for (x, y), count in histogram.items()
                )
                expected = counts[m] * comb(2 * m + a + b, a + b) * comb(a + b, a)
                assert observed == expected, (n, a, b, observed, expected)
                checked += 1
    print("Accepted word counts:", counts)
    print("Mixed coefficients checked:", checked)


if __name__ == "__main__":
    check()
