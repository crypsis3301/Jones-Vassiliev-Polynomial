# Note 11. How closely can prime knots imitate a given knot?

[Research draft](approximation.pdf) · [LaTeX](approximation.tex) · [Goal and baseline](target.md) · [Checkpoint](STATE.json) · [Computation log](verification.txt)

The motivating question is whether the ordinary Jones polynomial detects the unknot among all oriented classical knots. A unit means a knot with $V=1$, including the unknot. The existence of a nontrivial unit and finiteness of the prime ones are both open in this work. The results below are local research drafts with model reviews. They have no external referee certification.

## What can pass the tests together?

For **every** knot $K$ and every sufficiently large integer $N$, at least $\exp(0.08N)$ prime knots $J$ have $N<c(J)\le N+B_K$, for a constant independent of $N$. Each has Jones span within $B_K$ of $3N/4$ and total reduced mod-two Khovanov rank greater than $\exp(0.16N)$. One may require a ribbon concordance from $K$ to $J$ with the two rates replaced by $0.038$ and $0.157$.

* [Theorem 1](approximation.pdf#page=2) gives simultaneous tests on each individual knot. Every satellite pattern gives the target Jones evaluations through root order $\lfloor N^{1/3}/100\rfloor$ and all finite type invariants through degree $\lfloor N^{\log_2((1+\sqrt5)/2)}/1000\rfloor$. The surfaces have the same Seifert matrix. Bridge number, genus and unknotting number stay bounded.
* [Corollary 7](approximation.pdf#page=20) compares homomorphisms to all finite groups of exponent at most the root cutoff, for the exteriors and **every** cyclic branched cover. All cover degrees are allowed at once. With $K=U$ the branched-cover homomorphisms are trivial, and every such image of the knot group is cyclic.
* [Theorem 8 and Lemma 9](approximation.pdf#page=23) give the rank bounds. [Proposition 10](approximation.pdf#page=26) also lower-bounds the coefficient mass of the difference of Jones polynomials.
* [Proposition 11](approximation.pdf#page=27) bounds how many knot types have any presentation violating the earlier long-power test. When $K=U$ both exponential lower counts survive all tests defining the project class $C_2$. This uses the Trial 26 estimate. The first three results are independent of that estimate.

At $K=U$ the ribbon version gives prime ribbon knots with Alexander polynomial one. They are **nonunits**. The earlier strategy of bounding log rank sublinearly on all actual units would still give detection by connected sums. These examples rule out deriving that bound from just the indicated tests, even with their growing cutoffs.

The proof uses a commutator with two branches. One branch handles all tested group exponents and all tested roots of order at least three, even under arbitrary parallel cabling. The other gives high finite type agreement. Winding zero handles order two and all cover degrees. A nonzero first derivative in a two-string bracket controls the top coefficient in every color. This is what changes a doubling interval for the crossing number to a constant-width interval.

## What does exact unity force?

[Theorem 12](approximation.pdf#page=29) concerns every pair of fixed two-string tangles and **all** ways to identify the four ends by a boundary map. If more than 16 unoriented unit types or more than four classes up to Conway mutation occur for any one pair, the [earlier two-filling result](../../Detection_8/jones-moment-07/detours.tex) forces exponential prime-unit counts through all large crossing budgets and divergence of every positive reciprocal-rank moment on prime units. It also gives an arbitrarily high polynomial lower bound at a rank fixed for each polynomial degree. The exponential statement allows the rank to change with the budget. The proof produces the two fillings in the exceptional case. Neither the hypothesis of that earlier result nor a special form of a hypothetical unit is assumed globally.

For [descent](approximation.pdf#page=38), one cut controls a fixed pair. The number of different pairs across all knots is uncontrolled. Try several intersecting cuts on the same diagram, retaining their common exterior in the bracket equations. A candidate reduction must give a strict crossing decrease, preserve equality on enough roots to force full equality for the smaller output, and preserve nontriviality on **that same output**. No argument yet produces such a reduction. A nontrivial unit of least crossing number cannot be assumed prime.

## Other results and the comparison class

[Counting proof](explore.md) · [independent verification and refinements](count-review.md) · [earlier proof relied upon](../../Detection_7/jones-moment-04/analytic.md)

In the earlier oriented minimum-crossing count the base was 9.19. The new argument yields $o(8.998^N)$ for all types through $N$ and $o(8.997^N)$ for units, including composites. The unit estimate uses a determinant-one exclusion. The separate longer calculation in the review reaches 8.995 and 8.993 respectively. The last two constants use the reviewer's additional five-slot argument and are recorded separately pending another review of that refinement. Negative margins in the log are unsuccessful parameter choices and do not support bounds. The estimates use the earlier projection hierarchy and tree bounds. Even one prime at every positive cost would be consistent with this sort of convergence.

[Descent criteria](geometry.md) · [independent review](geometry-review.md)

These give tests for a proposed shortening, including specialization of a nonabelian traceless representation, and bounds on the crossing cost of the output. A particular root test requires only those values on the input. The specialization lemma uses determinant one. Neither forces the shortening. There is **zero verified forward progress on strict global object exclusion** relative to the [frozen comparison](target.md). The attainable rank values on actual units remain unknown. The gains are quantitative approximation, a restriction for each fixed pair, and an absolute upper count. No density or finiteness conclusion follows.

## Reading and reproducing the checks

* The [integrated review](manuscript-review.md) covers Theorem 1. The [word review](word-review.md) corrects the final continued-fraction letter in the initial proposal. The [depth review](depth-review.md) incorporates the second branch, and the [pattern review](pattern-review.md) proves the top coefficient formula. Use the three possible stack lengths in the [rank review](rank-review.md) when asking for the rank bound. The typeset manuscript takes priority over the working proposals.
* [Rarity](rarity-review.md) reconstructs the Wronskian estimate and sharpens the count. [Gluing](algebra.md), its [first review](algebra-review.md), the [determinant check](sixteen-review.md) and the [final text review](cut-review.md) trace the change from 32 to 16 and the mutation assertion.
* In the source archive, run `sha256sum -c SHA256SUMS` at the top level. From `jones-moment-11`, run `pdflatex -halt-on-error approximation.tex` twice. No image assets are needed. The standard-library Python scripts are listed in order in [verification.txt](verification.txt). Run each command beginning with `python3 -IB` in this directory. Leave the sibling folders in place for the tree calculations. The three counting programs take several minutes together. Finite checks support identities and numerical bounds. The general claims rest on the proofs.
