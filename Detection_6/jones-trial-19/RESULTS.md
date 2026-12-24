# Trial 19 — exact Jones unity and prime divisors of the icosahedral count

**Finite prime support remains open.** For a classical knot $K$ put
```math
        a(K)=|\mathrm{Hom}(\pi_1Y_2(K),A_5)|,
```
where $Y_2$ is the double branched cover and $A_5$ the alternating group. Does a fixed finite set of rational primes contain every prime divisor of $a(P)$ for all nontrivial prime knots $P$ with ordinary normalized Jones polynomial **identically** one? Call this assertion **F**. It is necessary for finiteness of prime units. A bound for this one target does not establish the [uniform criterion of Trial 18](../jones-trial-18/RESULTS.md).

The input was [ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76c90e6d98f90120aca6980a79e43abd7a) plus Trial 18. The investigation focused on what exact unity propagates through tangle substitutions. No nontrivial unit was constructed or assumed to exist in concluding the global alternatives.

## A short test that would refute finite support

Let $V_K=1$. Color its arcs by elements of $A_5$, updating the undercolor $x$ at an overcolor $y$ to $yx^{-1}y$. Fixing one arc at the identity gives exactly $a(K)$ colorings. Choose two oppositely oriented parallel arcs in a disk with **different colors**.

**If a nonzero full-twist change at that site also gives a unit, infinitely many rational primes occur on prime Jones units.** The twisted knot need not be the same knot or have the same coloring. In particular finite support forces uniqueness of the unit index at every such marked pair, on every knot. For $k$ disjoint oppositely oriented pairs, even one unequal pair suffices to limit the number of successful common twist indices to $k$ under finite support. Zero is included.

The [twist proof](twists.md) uses the complete Laurent polynomial. Two successful indices at one oppositely oriented pair make the evaluation constant in the variable measuring the two bracket channels. Insert the zero-framed two-strand parallel of a long $(2,15)$ torus knot there, repeated $j$ times. Each resulting knot has Jones polynomial exactly one. The [parallel calculation](diagonal.md) gives counts
```math
                 a_j=A+B\,169^j+C\,121^j,\qquad A>0,\quad B+C>0
```
with nonnegative integer coefficients counting the original colorings by order of the color difference. For any finite list of primes there is an infinite arithmetic progression along which their valuations stay bounded while $a_j$ tends to infinity. A new divisor must occur, and by connected sum multiplicativity it occurs on a prime unit. This short proof needs no rank estimate. The same reasoning works with the several-pair polynomial in the proof. The missing witness is a knot satisfying both exact identities with the specified coloring.

## Global reduction

Write $r(X)$ for the multiplicative rank of the counts on prime exact units through crossing number $X$. We use the weaker condition
```math
                 \mathrm{L}\qquad \liminf_{X\to\infty} r(X)/\log X=0.
```
Here **F** is equivalent to bounded $r(X)$ by taking a finite rational basis of valuation vectors. The [global alternative](global.md) and [simultaneous substitution theorem](diagonal.md), including the [different-tangle extension](distinct.md), give the following equivalence.

**F holds if and only if L holds and finite support holds on exact units with crossing-minimal diagrams admitting none of the following reductions.** The reduced diagrams may represent composite knots. This is a reduction for the full population, with no family or genus bound.

1. In a $c$-crossing diagram take a disk containing $0<r<c$ crossings. If fewer than $\min(r,c-r)$ adjacent boundary crossings turn its bracket into a single matching term, the [boundary theorem](matching.md) under **L** and nonempty support factors the count into two cheaper unit counts. The empty support case is automatic. With no added boundary crossings, this excludes *every* proper disk with a single nonzero coefficient from a crossing-minimal realization of any prime divisor among all units.
2. Suppose $k$ slots contain the same horizontal tangle $T$ with unit closure by the side caps, and the exterior satisfies the [common-variable identity](diagonal.md). Under **L** the exact count is $a(K_0)a(C_0(T))^k$, with $K_0$ the diagram with straight wires. This descends whenever both knots on the right have smaller diagrams. One successful index alone proves the required identities for repeated reflected pairs when the through and cap degrees are [sufficiently separated](strategy.md). This case does not require unit status of the cap closure as a preliminary assumption.
3. Different tangles can also be used. The [weighted substitution theorem](distinct.md) requires unit cap closures and checks at most $2^k+1$ exact Jones identities, or one assembled identity with a degree-separation condition. The required positive integer weights are automatic when every normalized through coefficient has positive span. The count then factors as the straight count times the product of the individual cap counts, and the same strict cost comparison gives descent.

For the first reduction one can replace **L** by the absence of the two explicit types of finite witness in [global.md](global.md), if only that reduction is used. Any such witness forces
```math
             \liminf_{X\to\infty} \frac{r(X)}{\log X}\ge 36^{-18}.
```
The proof uses the [finite-rank equation theorem](https://arxiv.org/pdf/math/0409604#page=2) on at most six exponentials and [Lackenby's crossing bound](https://arxiv.org/pdf/0805.4706#page=1) for passing from the constructed units to their prime factors. Neither **L** nor a bound on the remaining diagrams has been proved.

## What a single Laurent identity does and what averaging loses

The [one-pair criterion](explore.md) tests $V_K=1$ at any two-strand site. For an explicit $m$ depending only on a Jones span bound, the two twists $K_m,K_{2m}$ have the very same $A_5$ representation sets as $K$. Unity is equivalent to their Jones polynomials generating the whole integral Laurent ring. No inference from a large prime divisor to failure of this Bézout identity has yet been found.

The [convex obstruction](exact.md) gives four distinct prime knots with Alexander polynomial one, a common count $a_n$, and Jones polynomials averaging **exactly** one. The counts start at $601,2805601,5839869001$ and a pairwise coprime subsequence can be chosen. Every individual polynomial is nonconstant. Thus no linear inequality valid on the entire population of knots with each such count can separate the constant polynomial one, even using all coefficients. The [formal linear obstruction](quantum.md) gives a separate integral calculation. Neither averages nor formal sums yield actual units.

## Where the proof stops

The reduction leaves two problems. A coloring change in a qualifying tangle or a multiplicity discrepancy with a colored unit would force positive logarithmic rank growth. We have no proof that these discrepancies are impossible. Even their absence in the two-string test leaves the count of an isolated local knot as a free scalar in the matching argument. For an arbitrary unit we have only one closure identity. We do not know how to deduce a second twist solution, a matching disk or a repeated block with a degree gap. These are the precise missing implications in this approach.

The unresolved case concerns multiple cuts of the **same** diagram. For a minimum realization of a prime divisor under **L**, it suffices to force a cheaper exact-unit count carrying that divisor. The different-tangle result achieves this when a finite sequence of assembled unit identities or separated leading degrees is available. The specific obstacle is cancellation between different through products with overlapping degree intervals. A next test is whether changing the cuts on a crossing-minimal diagram can force an uncancelled leading term or a cheaper unit carrying the same divisor. A bound on the span of each product taken separately would not separate those intervals.

## Evidence

| Argument | Independent model review |
|---|---|
| [Two-string transfer](transfer.md) | [Proof review](transfer-review.md) |
| [Any number of arcs](matching.md) | [Geometry and moments](matching-review.md) |
| [Global descent and rank](global.md) | [Six-base estimate](global-review.md) |
| [One successful repeated index](strategy.md) | [Invertibility and counting](strategy-review.md) |
| [Simultaneous substitution](diagonal.md) | [Probe and factorization](diagonal-review.md) |
| [Different tangles](distinct.md) | [Weights and exact interpolation](distinct-review.md) |
| [Twist test](twists.md) | [Orientation and divisors](twists-review.md) |
| [One-pair criterion](explore.md) and [linear recovery](quantum.md) | [Arithmetic and normalization](aux-review.md) |
| [Exact average](exact.md) | [Independent braid and tensor computations](exact-review.md) |

Run `python3 -IB jones-trial-19/check.py` from the `Detection_6` directory. It checks the finite group tables, the parallel probe, the two methods of evaluating the four-polynomial example, and the torus-knot relation. The mathematical proofs are in the notes. Independent model reviews and finite calculations do not amount to formal verification or external peer review.
