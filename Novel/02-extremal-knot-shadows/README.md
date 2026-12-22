# Finite-type invariants and extremal knot shadows

A knot shadow records the immersed circle before an overpass is chosen at each crossing. An $n$-crossing shadow has $2^n$ assignments. The first paper bounds the number of distinct knot types and the largest possible unknot probability. The second gives a lower bound on the number of unknot assignments on every shadow, counting assignments related by symmetries separately.

| Manuscript | Main statements | Files |
| --- | --- | --- |
| Sharp bounds for the Jones polynomial on a shadow cube | Theorems 1.1, 1.2 and 6.1 | [PDF](JVP_shadow_bounds.pdf) · [TeX](JVP_shadow_bounds.tex) |
| D04 · A square-root exponent for counting unknot diagrams | Theorem 1.1 | [PDF](Shadow_unknot_count.pdf) · [TeX](Shadow_unknot_count.tex) |

## At least as many knot types as crossings

[Medina and Salazar, §6](https://arxiv.org/abs/1903.01971) asked whether every reduced shadow with $n\ge 3$ crossings realizes at least $n$ knot types. Theorem 1.1 of *Sharp bounds* proves the stronger statement that just the pair

$$
\left([h^2]V_K(e^h),\ [h^3]V_K(e^h)\right)
$$

takes at least $n$ distinct values. Consequently there are at least $n$ distinct Jones polynomials and knot types. Identifying each polynomial with its mirror still leaves at least $\lfloor n/2\rfloor+1$ classes. Odd two-strand braid shadows attain both bounds.

## The largest possible unknot probability

Give the crossing choices independent fair signs. For $n\ge 3$, write

$$
B_n=\frac{1}{2}\left(1+2^{2-n}\binom{n-2}{\lfloor(n-2)/2\rfloor}\right).
$$

Theorem 1.2 of *Sharp bounds* gives the exact maxima over two classes of shadows.

| Class of shadows | Maximum unknot probability | Extremal examples |
| --- | --- | --- |
| Reduced, excluding all nugatory crossings | $B_n$ | Twist shadows |
| Monogon-free, excluding only empty loops | $\max(B_n,9/16)$ | Twist shadows through 42 crossings, then two trefoil shadows separated by nested nugatory crossings |

The distinction resolves the twist proposal in [Ducharme and Peters, Definition 3.5 and Conjecture 5.6](https://arxiv.org/abs/1912.06286). At 43 crossings their condition permits two trefoil shadows and 37 nested nugatory crossings. The unknot probability is $(3/4)^2=9/16>B_{43}$. The same sharp maxima hold for $V_K=1$. Equality of maxima across shadows leaves open equality of the events on each individual shadow.

## A lower bound on every shadow

[Medina, Ramírez-Alfonsín and Salazar, Theorem 2](https://arxiv.org/abs/1710.06470) proved a lower bound of $2^{n^{1/3}}$ unknot assignments. D04 improves this to

$$
\#\{\text{unknot assignments on }S\}\ge 2^{\lceil\sqrt n\rceil}.
$$

The construction independently switches disjoint blocks, each of which can contain several crossings. Whether every shadow admits exponentially many unknot assignments in $n$ remains open.

## Computations

Theorem 6.1 of *Sharp bounds* separately answers [Ducharme and Peters, Conjecture 3.24](https://arxiv.org/abs/1912.06286). Every fixed nontrivial knot, even grouped with its mirror, has probability strictly below one half on any shadow. The [sieve](../../02-shadow-bounds/JVP_sieve.py) and [descent](../../02-shadow-bounds/JVP_descent.py) programs share an enumeration and check the remaining finite cases by different geometric tests. Theorems 1.1 and 1.2 are independent of this search.

Additional programs check the [graph and braid calculations](../../02-shadow-bounds/JVP_checks.py) and the [plane tree construction](../../Detection/04-shadow-count/shadow_count_check.py).

[All four collections](../README.md)
