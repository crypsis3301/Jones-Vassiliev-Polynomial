# Finite-type invariants and extremal knot shadows

**[Read the combined paper (PDF)](JVP_extremal_shadows.pdf)** · [AMS LaTeX source](JVP_extremal_shadows.tex) · [Python verifier](JVP_extremal_check.py)

A shadow with $n$ crossings has $2^n$ overpass assignments. The paper bounds both the number of knot types that must occur and the probability of any one type. This 26-page manuscript combines *Sharp bounds for the Jones polynomial on a shadow cube* and D04 with the result on coordinate faces from D03. It counts assignments related by symmetries separately. The theorem numbers below refer to the combined paper.

## At least as many knot types as crossings

[Medina and Salazar, §6](https://arxiv.org/abs/1903.01971) asked whether every reduced shadow with $n\ge 3$ crossings realizes at least $n$ knot types. Theorem 1.1 proves the stronger statement that just the pair

$$
\left([h^2]V_K(e^h),\ [h^3]V_K(e^h)\right)
$$

takes at least $n$ distinct values. Consequently there are at least $n$ distinct Jones polynomials and knot types. Identifying each polynomial with its mirror still leaves at least $\lfloor n/2\rfloor+1$ classes. Odd two-strand braid shadows attain both bounds.

## The largest possible unknot probability

Give the crossing choices independent fair signs. For $n\ge 3$, write

$$
B_n=\frac{1}{2}\left(1+2^{2-n}\binom{n-2}{\lfloor(n-2)/2\rfloor}\right).
$$

Theorem 1.2 gives the exact maxima and characterizes all shadows that attain them. Sections 4–5 prove the bounds using the graph whose vertices are crossings and whose edges join crossings with alternating preimages on the circle.

| Class of shadows | Maximum unknot probability | Extremal examples |
| --- | --- | --- |
| Reduced, excluding all nugatory crossings | $B_n$ | Twist shadows |
| Monogon-free, excluding only empty loops | $\max(B_n,9/16)$ | Twist shadows through 42 crossings, then two trefoil shadows separated by nested nugatory crossings |

The distinction resolves the twist proposal in [Ducharme and Peters, Definition 3.5 and Conjecture 5.6](https://arxiv.org/abs/1912.06286). At 43 crossings their condition permits two trefoil shadows and 37 nested nugatory crossings. The unknot probability is $(3/4)^2=9/16>B_{43}$. The same sharp maxima hold for $V_K=1$. Equality of maxima across shadows leaves open equality of the events on each individual shadow.

## Unknot assignments on every shadow

[Medina, Ramírez-Alfonsín and Salazar, Theorem 2](https://arxiv.org/abs/1710.06470) proved a lower bound of $2^{n^{1/3}}$ unknot assignments. Theorem 1.3 constructs at least $2^{\lceil\sqrt n\rceil}$ on every shadow. For $n\ge4$ the same proof gives the stronger bound

$$
|\mathcal U(S)|\ge 2^{\lceil\sqrt n+3/4\rceil}.
$$

Sections 6–8 partition the crossings into blocks that can be switched independently while preserving the unknot. A single block may contain several crossings. Whether every shadow has exponentially many unknot assignments in $n$ remains open.

## What the coordinate faces miss

Section 9 considers all unknot faces whose freely variable crossings form an inclusion-maximal independent set in the graph. In the six-crossing example of Lemma 9.1, the union covers 32 of the 36 unknot assignments. For a connected sum of $m$ copies, the fraction covered is exactly $(8/9)^m$. Theorem 9.2 proves that this fraction also decays exponentially when counting over all rooted shadows of a given size. Section 12 explains the implications for Jones unknot detection.

## Verifying Theorem 1.4

On every shadow, each fixed nontrivial knot, even grouped with its mirror, has probability strictly below one half. This answers [Ducharme and Peters, Conjecture 3.24](https://arxiv.org/abs/1912.06286). Sections 10–11 reduce the computer-assisted part of the proof to binary ranks four and six. Theorems 1.1–1.3 are independent of the computation.

The [standalone verifier](JVP_extremal_check.py) is identical to the listing in Appendix A. From this directory, run it with Python 3, NumPy and assertions enabled.

~~~sh
python3 JVP_extremal_check.py
~~~

The script requires no input files. For each rank it prints the following summary, then the counts of surviving nodes by depth. A large level contains at least half the assignments. The margin measures how far the certified upper bound for nontrivial assignments on that level falls below half the cube.

| Binary rank | Basis types | Histograms | Large levels | Minimum margin |
| --- | ---: | ---: | ---: | ---: |
| 4 | 4 | 1,273 | 442 | 2 |
| 6 | 47 | 21 | 9 | 2 |

## Original drafts and checks

The table uses the numbering of the original drafts.

| Manuscript | Main statements | Files |
| --- | --- | --- |
| Sharp bounds for the Jones polynomial on a shadow cube | Theorems 1.1, 1.2 and 6.1 | [PDF](JVP_shadow_bounds.pdf) · [TeX](JVP_shadow_bounds.tex) |
| D04 · A square-root exponent for counting unknot diagrams | Theorem 1.1 | [PDF](Shadow_unknot_count.pdf) · [TeX](Shadow_unknot_count.tex) |
| D03 · Unknot faces and the critical Jones series | Section 2 | [PDF](../../Detection/03-critical-series/JVP_critical.pdf) · [TeX](../../Detection/03-critical-series/JVP_critical.tex) |

The original [sieve](../../02-shadow-bounds/JVP_sieve.py) and [descent](../../02-shadow-bounds/JVP_descent.py) programs share an enumeration and use different geometric tests. Further checks cover the [graph and braid calculations](../../02-shadow-bounds/JVP_checks.py), [plane trees](../../Detection/04-shadow-count/shadow_count_check.py) and [coordinate-face examples](../../Detection/03-critical-series/JVP_critical_check.py).

[Research review](../JVP_review.pdf) · [All four collections](../README.md)
