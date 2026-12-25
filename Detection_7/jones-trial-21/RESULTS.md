# Trial 21 — Can the weighted interval have polynomial growth?

**Open.** We seek a finite $D$ for which $Z_N=O(N^D)$ along at least one unbounded sequence. The [original definition](CONJECTURE.md) uses all unoriented classical knot types in the interval, retaining distinct mirrors. The [interval theorem](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/1cef0bf04425265b9c0c4023190469d831350e9f/Detection_6/jones-intervals.tex) makes this equivalent to finiteness of the set of oriented nontrivial prime knots with ordinary Jones polynomial identically one. We call knots with this polynomial units.

## The upper bound obtained

The [diagram count](growth.md) gives
$$
\sum_{K\ \mathrm{oriented},\ V_K=1}9.855^{-c(K)}<\infty,
\qquad
\sum_{N\ge1}9.855^{-2N}Z_N<\infty.
$$
Thus $Z_N=o(9.855^{2N})$. Previously the available base here was $9.95$ from a count of all knot types. In a crossing-minimal diagram with as many black regions as possible, a white triangular region cannot support a third Reidemeister move. The improved count applies this observation also to the exposed ends of pure twists. It uses a denominator-three exclusion from the determinant-one condition inside sums of tangles. With the displayed numerical parameters the convergence test fails if that exclusion is dropped.

A second argument exhibits a signed twelve-edge configuration in a checkerboard graph forcing a factor of three in the determinant. A weighted insertion argument shows strictly smaller exponential growth of the permitted **diagram descriptions** when this pattern is excluded. This comparison concerns the enumeration method. No comparison of actual knot-type growth constants follows. The method still allows exponentially many descriptions, including assignments with all checkerboard signs equal. Their presence in the overcount says nothing positive about the existence of nontrivial units.

## Why a polynomial bound must control the number of types

Let $U_N$ denote the number of unoriented units in the interval. For all sufficiently large $N$,
$$
 \frac{81 e^{-4}}{6400 N^2}\, U_N
 \ \le Z_N \le \frac{1}{e} U_N+O(e^{-bN^2}),\qquad b>0.
$$
Indeed, on any unit in the interval the only visible row is zero. The collision probability of two independent sums of $n$ rank-sampled half-quantum rows is at least $(3/4)^2/(4N\sqrt n+1)\ge 9/(80N\sqrt n)$ by Chebyshev and Cauchy–Schwarz, as detailed in the [precision proof](precision.md). The zero-atom bound gives $y_K\le4$. The upper estimate uses the maximum of $ye^{-y}$ and the uniform suppression of nonunits from Trial 15. The polynomial cost of replacing $Z_N$ by $U_N$ means that improved bounds on single weights alone cannot settle the question.

The [uniform visibility estimate](positive.md) does sharpen this calculation for every unit, even when all prime factors vary. In particular for $K$ having $m$ prime factors with repetitions,
$$
 n p_n(K)^2\le (1+o(1))\frac{9}{8\pi m}.
$$
The proof also controls the sum by the reciprocal of an additive quantity measuring how spread out the homology rows of the factors are. It keeps track of frequencies where the characteristic function is close to one. With row variance $s_K$, lattice step $G_K$ and total reduced mod-two Khovanov rank $h_K=o(B^4)$, the following holds uniformly for nontrivial units through $B$ crossings with the prescribed power index:
$$
 n p_n(K)^2=(1+o(1))\frac{G_K^2}{4\pi s_K}.
$$
For faster-growing rank a finite sum over residues describes the correction. Formal graded examples show why the lattice step alone can miss this correction. No realization of these examples as knots is claimed.

## Linear precision still permits exponentially many false positives

The [construction and proof](precision.md) give the following limitation on attempts to estimate the sum with a modular replacement. Let $L=\lfloor N/64\rfloor$. For every sufficiently large $N$ there are at least a constant times $2^{13N/64}/N^2$ distinct **prime** knots in the original interval with $\Delta_K=1$ and
$$
 0\ne V_K-1\in 2^L(t-1)^{6L-2}(t+1)^{3L-2}\mathbb Z[t^{\pm1}].
$$
The power of two dividing every coefficient is exactly $2^L$. An operation on two tangles multiplies their nonconstant bracket coefficients by a fixed Laurent polynomial and costs 56 additional crossings. Iterating it on a tree makes both precision and crossing cost linear in the number of leaves. A zero-framed two-parallel of the companion provides many distinct prime knots. The span of the resulting Jones polynomial places them inside the required interval and certifies that they are nonunits.

If a row is declared visible when its coefficient is nonzero modulo $2^L$, the modified interval sum is at least a constant times $2^{13N/64}/N^4$, even retaining only the prime examples satisfying all the indicated tests. Its polynomial upper bound is false. In the original sum **the same examples have exponentially small total weight**. This is why the exact identity is essential here. The obstruction applies to the specified precision and weaker screens. A sufficiently large linear number of bits on the original polynomial does suffice for exact testing by the elementary coefficient bound in the proof.

## Using the entire identity on a cut

The [cut argument](explore.md) gives a constraint on the two bracket coefficients at every four-ended cut, using only the given gluing. Rotate the complementary row into a column. After normalization the determinant of the two columns must be a signed monomial. For an inside column of span $n>0$, two expansions of a normalized Bézout solution determine a sequence of $2n-1$ coefficients. If its longest zero run has length $L$, the minimum span of any monomial complement over the rationals is $\max(0,n-1-L)$. The proof also gives an integral test when the proposed complement has span below $n$. This is an algebraic necessary condition, without an assertion of topological realizability.

As an example, among $2^n$ binary rational words in the specified convention at most $(d+1)2^{d+2}$ can admit **any** unit exterior of span at most $d<n$. A fixed exterior permits at most two choices at each length. The estimate becomes vacuous when $n-d\le 2+\log_2(d+1)$. A general bound needs simultaneous control of many cuts or different information on diagrams without a large imbalance.

## How much does cancellation determine on a whole projection?

The [spanning-tree argument](strategy.md) applies before summing over projections. With a fixed edge order, exact unity pairs opposite signed tree terms at equal exponents, leaving one survivor. For every such pairing the exponent constraints have rational rank at least half the binary rank of the tree incidence covariance. In particular if the checkerboard graph of an $m$-crossing diagram contains a simple 3-connected plane minor of $k$ edges, a fixed pairing permits at most $2^{m-\lceil k/6\rceil}$ signings. The graph calculation also disproves a proposed rule requiring the trees in each pair to differ by a single exchange.

The [joint polynomial test](grouping.md) asks if different signings can share a pairing. For one ordered graph with 15 edges, at least 977 different pairings are required even though the binary covariance has rank 12. For $r$ copies joined at vertices, at least $977^r$ pairings are necessary whenever the chosen order is retained within each copy. This exceeds the factor $2^{6r}$ saved by the half-rank bound. These examples concern diagrams and they do not represent 977 different knot types.

**Where to concentrate next.** Every shadow of a knot supports a descending unknot assignment. In particular even an estimate of one surviving signing per shadow would still need an argument controlling the distinct knot types represented. A more discriminating test is to impose crossing minimality at the same time as the exact cut constraints, and examine whole systems of cuts when both sides have nearly equal spans. Neither the modular replacement nor a sum of independent estimates per cancellation pairing can supply that step as tested here.

## Record

These investigations started from [1cef0bf](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/1cef0bf04425265b9c0c4023190469d831350e9f). That revision contains the GitHub rendering correction for the previous README. The files in this trial are local research notes.

| Proof | Independent model review | Finite checks |
|---|---|---|
| [Unit count](growth.md) | [Graph and series](growth-review.md) | [Exact arithmetic](growth_check.py) |
| [Visibility](positive.md) | [Fourier and graph bounds](positive-review.md) | [Variance and numerical integrals](positive_check.py) |
| [Linear precision](precision.md) | [Independent tensor evaluation and topology](precision-review.md) | [Bracket and recursion](check.py) |
| [Cuts](explore.md) | [Algebra and coding](explore-review.md) | [Binary words](explore_check.py) |
| [Cancellation rank](strategy.md) | [Tree sums and signs](strategy-review.md) | [Ordered graph](strategy_check.py) |
| [Joint polynomial](grouping.md) | [Multiplicity test](grouping-review.md) | [Incompatible signings](grouping_check.py) |

Run `python3 -IB replay.py` in this directory. The [saved output](replay.txt) includes exact finite calculations and floating-point diagnostics. The general claims rest on the proofs and their cited dependencies. The reviews are model-based. The work has no external peer review or formal proof verification.
