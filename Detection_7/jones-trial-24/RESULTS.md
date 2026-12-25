# Trial 24. Combining quantum invariants with the earlier interval count

**The [two questions](CONJECTURE.md) remain open.** We found a way to use the third Jones color without assuming that the colored Jones polynomials detect the unknot. It gives an exact growth criterion for ordinary detection. The estimate that would establish this criterion is still missing.

## Main result

Write $V_K=J_2(K)$ and use reduced zero-framed colors indexed by dimension. A unit is a knot with $V_K=1$ identically. Use the same weights $w_N(K)$ as in the previous count $Z_N$ of [Trial 16](../../Detection_6/jones-trial-16/interval.md). These weights sample the quantum gradings of reduced Khovanov homology on large connected sums with the mirror. The [full definition](mixed.md#a-single-sequence) uses all unoriented types in the interval and distinguishes distinct mirrors. For $J_3(K;t)=\sum_j a_j(K)t^j$ set
$$
 E_N=\sum_{N<c(K)\le2N} w_N(K)\sum_j |a_j(K)|^2 .
$$
Then
$$
 \boxed{\quad V_K=1\implies K=U\ \text{for all knots}
 \quad\Longleftrightarrow\quad
 \liminf_{N\to\infty} E_N^{1/N}\le1.\quad}
$$
The criterion needs an upper bound along just one unbounded sequence. The sum is finite at each $N$. [Proof](third.md) · [Independent review](mixed-review.md).

There are two possible outcomes for a hypothetical nontrivial ordinary unit $P$.

| Third color | What forces growth | Lower bound on $\liminf E_N^{1/N}$ |
|---|---|---|
| $J_3(P)\ne1$ | One connected power in each interval. The circle integral of the squared magnitude grows exponentially by multiplicativity and Jensen's inequality. | $3^{2/c(P)}$ |
| $J_3(P)=1$ | An untwisted Whitehead double leads to a family of prime ordinary units by the winding-zero satellite construction. | $\sqrt2$ |

The second argument includes a knot with every color one. In fact it works for **any** nontrivial knot with $J_3=1$, regardless of its own ordinary polynomial. It produces at least $2^{X/4-o(X)}$ prime units through crossing number $X$. Padding primes of lower crossing number by a fixed prime unit moves this many types into the interval at $X=2N$. Neither case assumes crossing additivity. The first uses a power immediately before the first crossing above $2N$. Individual unit weights in the interval are bounded below by a constant times $N^{-2}$. If detection holds the sum tends to zero at least as fast as $\exp(-bN^2)$ for some $b>0$.

**Consequence for finiteness.** If the set of nontrivial prime units is finite and nonempty, the second row is impossible and the full limit exists. In that case
$$
  1<\lim_{N\to\infty} E_N^{1/N}
  =\sup_{P\ne U,\ V_P=1}\left(\max_{|t|=1}|J_3(P;t)|\right)^{4/c(P)}
  <\infty .
$$
The supremum allows composites. Failure of convergence would therefore imply infinitely many prime exceptions. The converse has not been obtained.

**Why the proof stops.** The previous [visibility and counting bounds](../jones-trial-21/RESULTS.md) control $Z_N$. They give no subexponential upper estimate on $E_N$, whose multiplier can amplify just one type. A [formal calculation](stress.md) has a bounded $Z_N$, all ordinary Euler polynomials one, multiplicative colors and exponential $E_N$. This calculation assigns the graded ranks and colors separately. It supplies no knot with these data. A step that could decide the question would have to use more than the separate estimates, for example a bound on the two-parallel evaluation using the same diagram that gives the vanishing ordinary coefficients.

## What unmarked covers add

A [second test](mixed.md) replaces the third-color factor by quantum magnitudes of unmarked cyclic covers. It uses all embeddings and can sample just factorial degrees. Let the tested levels and degrees grow arbitrarily slowly. Truncate the squared maximum at $N^N$, keeping it at least one, and denote the modified weighted sum by $M_N$.

* Under detection $M_N^{1/N}\to0$.
* If a nontrivial unit exists but every unit has the sphere magnitudes in every tested cover, all units have all colors one by [Trial 23](../jones-trial-23/spectrum.md). Then $\liminf M_N^{1/N}\ge\sqrt2$ and $\limsup M_N^{1/N}\le9.855^2$.
* If any unit differs from the sphere at even one prime level and degree, $M_N^{1/N}\to\infty$. This case is forced by any finite nonzero number of prime exceptions.

Thus an upper bound strictly below $\sqrt2$ for the lower exponential rate suffices. We also give a version with fixed quantum probes, with the growth limit in $N$ taken first. The [review](mixed-review.md) checks both versions. The third-color criterion is independent of the Trial 23 dichotomy.

## Tests of the other possible combinations

**Finite groups.** If any nontrivial $K$ satisfies $J_3(K)=1$, then for each positive integer $b$ there is **one finite group** $G_b$ such that on genus-one prime ordinary units with trivial Alexander polynomial through $X$ crossings the integers
$$
 |\operatorname{Hom}(\pi_1Y_2(L),G_b)|
$$
have multiplicative rank at least $c_{K,b}X^b$ for all large $X$. Rank is the dimension over the rationals of the span of prime-valuation vectors. The group may depend on $b$ and $K$, and stays fixed as $X$ grows. In the full interval, allowing composites, there are at least $\exp(c'_{K,b} X^{b/(b+1)})$ different counts for this same group. This gives a quantitative obstruction to all-color unity. An actual upper estimate on the exact fiber is required to exploit it. [Construction](growth.md) · [Stronger several-prime bound](growth-review.md#strengthening-with-several-primes) · [Check of the strengthening](mixed-review.md).

## Can finitely many quantum levels supply the missing estimate?

There is a concrete limitation on that approach. Fix in advance any finite-type order, any finite set of roots of unity and any finite set of prime levels $r\ge5$. There are infinitely many **actual prime knots** of genus one and Alexander polynomial one with the following simultaneous properties.

* Every finite-type invariant through that order agrees with the unknot.
* Every reduced colored Jones polynomial evaluates to one at every chosen root.
* Every cyclic branched cover has the sphere's normalized quantum magnitude in every embedding at every chosen level, at **all** cover degrees.
* The ordinary Jones polynomial is nonconstant.

Moreover for any preassigned $b$ one finite group, fixed as $X$ increases, still gives the rank lower bound $cX^b$ above on knots satisfying these tests. The group and the knots may depend on the finite data and $b$. The construction uses two opposite cable turns to cancel the first derivative before taking a further cable. This preserves the required reduced evaluations even for colors whose quantum dimension vanishes. Winding zero gives separate copies of the companion exterior in every cyclic cover, allowing an exact comparison by torus gluing. [Construction](strategy.md) · [Independent check](strategy-review.md).

The quantifiers matter. Each new finite list admits examples. No one example is claimed to pass all lists. Thus these hypotheses together cannot replace the identity $V=1$ in a growth estimate on the finite-group counts.

**A sufficient pair of bounds.** The [fixed-probe version](mixed.md#an-equivalent-formulation-with-fixed-quantum-probes) gives one way to separate the two obstacles. First bound $\liminf_N M_N(r,j!)^{1/N}$ by one finite constant for every fixed prime level and factorial degree, summing over exact units. This would exclude case 3. For case 2 it would suffice to bound the rank on genus-one prime units with Alexander polynomial one by $O_G(X^D)$ along a subsequence for each finite group $G$, with one finite $D$ independent of $G$. Choosing $b>D$ contradicts the satellite lower bound. Neither of these upper estimates is proved. In particular they are stronger than bounds available separately for each probe with arbitrary dependence of the exponential rate or polynomial degree on the probe.

## Additional tests

**Surgery cores.** For $1/n$ surgery take the quantum invariant with the signed core inserted and subtract the unknot scalar times the empty invariant. At prime level $r$ its vanishing is periodic in $n$ modulo $r$. For a fixed knot either every color equals one or the number of zero residues is bounded as $r$ grows. Under finite prime exceptions a common bound and threshold work for every nontrivial unit, even connected sums depending on $r$. Ordinary unity guarantees residue zero. No argument forces many more. For all colors one there would also be at least $|n|$ independent classical core differences with zero quantum evaluation on each nonzero filling. The generic version for hyperbolic exteriors depends on [Detcherry's preprint](https://arxiv.org/abs/2612.22281). There is no upper bound on the relevant kernel here. [Opening](unity-opening.md) · [Proof](unity.md) · [Review and normalization check](unity-review.md).

**Fibonacci invariants.** A universal polynomial identity combining fixed finite-degree expressions in Jones coefficients with any fixed finite list of the admitted higher cover invariants cannot give a nonzero constraint by specializing the ordinary polynomial to one. The admitted degrees are powers of two at least four and odd degrees greater than one coprime to five. The double cover itself is already determined by an ordinary evaluation. Actual prime nonunits can match the unknot through any prescribed finite-type order and at the stated roots while their higher dyadic magnitudes are unbounded. The theorem leaves room for estimates specific to the exact identity. [Scope and proof](direct.md) · [Review](direct-review.md).

## Research record

The [checkpoint](STATE.json) records the input revision and review status. Three fresh contexts investigated satellite amplification, surgery cores, and identities involving unmarked covers. The coordinator combined the interval counts and the two types of quantum data. Separate model contexts reconstructed the arguments. These notes have no external peer review or formal proof verification. No literature priority is claimed.

Run `python3 -IB checks.py` in this folder for [the arithmetic replay](replay.txt). It covers 3,708 interpolation cases, 1,080 divisibility tests and the formal third-color example. The finite tests supplement the proofs.
