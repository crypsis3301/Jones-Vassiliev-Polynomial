# Verification of the separated scales

This records the independent calculation for Section 9 of [the draft](../jones-matchings.tex). The reviewer took the single-scale theorem as a hypothesis. Its [proof](middle.md) has a [separate review](middle-review.md).

For ratio $M\ge8$ let $h$ be the largest index of a nonconstant choice from factors with parameters $M^i k$. Its absolute contribution after all lower indices are included is at least
$$
48kM^h-12-\sum_{i<h}(288kM^i+12)
=48k-12+48k(M-7)\sum_{i<h}M^i-12h
\ge48k-12+36h .
$$
This also works at $k=1$. The congruence descends from each factor because $q^{48k}-1$ divides $q^{48kM^i}-1$. The coefficient norm is submultiplicative, and the outer terms cannot all disappear since breadth adds.

With $M=10$, $d=\lfloor\sqrt{\log k}\rfloor$ and $k$ sufficiently large, the diagram uses $64k(10^d-1)$ crossings. The norm is at most $377^d$. Graded Künneth with degree $J$ in factor zero and zero elsewhere gives at least $64^d k^{5d}10^{5d(d-1)/2}$ dimensions for each even $|J|\le k$. Taking logarithms proves the superpolynomial claim. The crossing count refers to the displayed diagram. No additivity of minimal crossings is used.
