# Planar cuts and Jones visibility

[Research draft](cuts.pdf) · [LaTeX](cuts.tex) · [Checks](verification.txt) · [Research state](STATE.json)

We study the ordinary Jones polynomial of classical knots in the three-sphere. The unknot has polynomial one. All counts are of distinct oriented types unless a representation is specified. **Both ordinary Jones unknot detection and finiteness of the prime exceptions are open.** The work is a research draft with independent model reviews and finite computations. No external peer review or priority claim is implied.

## Headline results

* **Theorem 1, pages 1–5.** For every coefficient field, a diagram with N crossings has Bar–Natan H-torsion exponent at most 24√N, also for the marked quotient. The homogeneous Lee T-torsion exponent of the unreduced complex in characteristic different from two is at most 12√N. The proof cuts a planar diagram and bounds the denominators incurred when changing basis on the circles opened by each cut. It applies to all classical links. The bound need not be sharp.
* **Theorem 3, pages 6–17.** Take the all-knot weight y exp(−y), with y = n p_n(K)² and the same n ≥ 10⁷ N³ in both sums. Add one for the unknot. Multiply the fraction entering the last s crossings by N/s to get R. For every growing sublinear window, the lower limit of R is max(q−1,0), where q counts oriented prime units. Multiplying R by log N gives lower limits 0, 1 and infinity for zero, one and at least two primes respectively. Theorem 7 bounds the contribution of all nonunits by O(exp(−n/(16N²))). No additivity or monotonicity under deletion of prime factors is assumed.
* **Theorem 8, pages 18–22.** The distinct-type Taylor estimate survives conditioning on any union of equivalence classes under p antiparallel half twists, for even p. In particular it holds after fixing the Jones evaluations at every pth root except −1. With one diagram of at most N crossings and Seifert-algorithm genus at most g, take g tending to infinity with g log g = o(log² N) and p ≤ N^(1−δ) for fixed δ > 0. The conditional proportion with any prescribed polynomial decays faster than every fixed inverse power. This result uses both budgets.

## Companion results

* [The counting argument](analytic.md) and [independent reconstruction](count-review.md) give convergence of the sum of 9.19 raised to minus the crossing number over **all** oriented types. This improves the previous 9.4 upper estimate for units and applies to nonunits too. It gives no frequency comparison by itself.
* [Prime diagrams and bounded disk tests](geometry.md) and [independent review](geometry-review.md) show a strict exponential gap at each fixed comparison radius. There are exponentially many unknot diagrams passing the four-point disk tests through cost N−2. This separates counts of presentations from counts of types. The refinements in the review are recorded separately.
* Earlier stages are included as dependencies. The new paper controls the statements of Theorems 1, 3, 7 and 8. The preliminary notes sometimes use larger constants or stronger size hypotheses. The original flype argument in conditioning.md must be read with the partner and orientation corrections in the appendix.

## Evidence and reproduction

See the [final manuscript review](final-review.md) for the integrated proof. Read [cut-review.md](cut-review.md) for the field extension and planar cut maps, [ratio-review.md](ratio-review.md) for cubic sampling and the logarithmic endpoint, and [conditioning-review.md](conditioning-review.md) and [flypes.md](flypes.md) for the alternating denominator. The published planar separator bound is [Alon, Seymour and Thomas, Planar Separators](https://doi.org/10.1137/S0895480191198768). References in the paper link to the project at 1cef0bf04425265b9c0c4023190469d831350e9f. Some working notes refer to a sibling checkout of this repository. None of the programs needs that checkout.

Keep the sibling directories when extracting. From jones-moment-04, run the following with Python 3 and a TeX installation with mathpazo and TikZ.

    python3 -IB check_cuts.py
    python3 -IB quantum_check.py
    python3 -IB analytic.py
    python3 -IB count-review.py
    python3 -IB count-review-contour.py
    python3 -IB geometry_check.py
    pdflatex -halt-on-error -interaction=nonstopmode cuts.tex
    pdflatex -halt-on-error -interaction=nonstopmode cuts.tex

The tests exercise signed complexes and cut maps in characteristics two and five, coefficient blocks and weighted progressions, exact rational and independent interval certificates, contour closure and bipyramid constructions. They cannot certify an asymptotic theorem or decide whether a nontrivial unit exists.

## What remains

The gain from the separator estimate is the uniform bound y ≪ N/S on a nontrivial unit with row variance S through cost N. This suffices to count arrivals in arbitrarily short growing windows using the original weight. It leaves the number of units uncontrolled. At s = ceil(log N), a bounded subsequence of R would prove prime finiteness. A lower limit of (log N)R strictly below one would prove detection. A distinct-type argument comparing the interval directly with the preceding population is still required.
