# Fixed ranks in Jones polynomial fibers

[Research draft, 21 pages](jones-moment-07/detours.pdf) · [TeX](jones-moment-07/detours.tex) · [Checks](jones-moment-07/verification.txt) · [Research record](jones-moment-07/STATE.json)

**One fixed rank suffices for divergence.** Assume that two distinct integer full twists on the same nonnugatory antiparallel pair of strands give knots with ordinary normalized Jones polynomial identically one. Under this hypothesis, infinitely many distinct prime knots with Jones polynomial one have **the same** total reduced Khovanov dimension over the field of two elements.

Calling this dimension $h$ and a knot with $V=1$ a *unit*, the conclusion is

$$
\sum_{P\ \mathrm{prime},\ V_P=1} h(P)^{-s}=\infty
\qquad \text{for every real }s.
$$

The [previous result](../Detection_7/jones-moment-06/unrolling.pdf#page=31) proved divergence at $s=1$ under the same hypothesis. Here an infinite set of equal positive summands already forces divergence. Only prime types are counted. No connected sums enter this lower bound.

**What stays open.** No example satisfying the two-filling hypothesis is known to us. A single nontrivial unit would supply only one filling. Neither ordinary Jones detection nor finiteness of prime units is settled. The unrestricted reciprocal sum remains open.

## Why the band cannot be separated

The [two excursions](jones-moment-07/detours.pdf#page=5) visit the far knot first and the near knot second. Both disappear after substituting the horizontal matching in the bracket. In the actual complement, their order gives the reduced word $w=g_2g_1$ in a free product. A separating sphere meeting the band once would force the first factor and the second factor conjugated by $w$ to generate the entire group. [Lemma 4](jones-moment-07/detours.pdf#page=6) shows they miss every nonidentity element of the second factor.

This gives [a prime tangle with split closure](jones-moment-07/detours.pdf#page=7). Cutting the band still gives a split link inside an arbitrary knot diagram. [Lemma 6](jones-moment-07/detours.pdf#page=8) explains how [Wang’s band theorems](https://arxiv.org/pdf/2006.01070#page=5) preserve the total rank and the graded knot Floer and instanton knot homology groups under these full twists. The stronger lower bound for the rank uses the [earlier gluing formula](../Detection_7/jones-moment-06/unrolling.pdf#page=22).

## What follows for every knot

Under the same two-filling hypothesis, fix **any** knot $J$, including a composite knot or the unknot. For each integer $k\ge2$, [Theorem 1](jones-moment-07/detours.pdf#page=2) gives a rank $R$ and a positive constant $C$, both allowed to depend on $J$ and $k$. For all sufficiently large $N$, at least $C N^k$ different unoriented prime knots satisfy

$$
V_K=V_J,\qquad h(K)=R,\qquad c(K)\le N,
$$

where $c$ is the minimum crossing number. The rank is fixed as $N$ increases. The [covering argument](jones-moment-07/detours.pdf#page=11) controls repeated knot types. For units, [Proposition 8](jones-moment-07/detours.pdf#page=14) reduces the ambiguity to a possible swap of the last two indices. The ranks obtained as $k$ grows are unbounded.

[Corollary 2](jones-moment-07/detours.pdf#page=13) gives exponential growth in $N$ for the sum weighted by $h^{-s}$ at any fixed real $s$. A single rank can supply that exponential lower bound, with the rank now allowed to vary with $N$. A subexponential upper bound along any unbounded sequence for even one realized polynomial would therefore exclude the two-filling hypothesis.

## A separate unconditional construction

[Theorem 9](jones-moment-07/detours.pdf#page=16) gives an explicit sequence of prime tangles. Gluing them to any **fixed prime tangle** with a fixed marking that produces a knot gives infinitely many prime knot types. They have the same Jones polynomial, bigraded Khovanov homology over the field of two elements and the same two graded Floer invariants. [Opposite twists](jones-moment-07/detours.pdf#page=18) cancel the grading shifts because either cut gives the same split link. The computation distinguishing the crossing closures uses a framed two-parallel.

Applying this theorem to units requires a gluing with polynomial one and a prime complementary tangle. The explicit unknot filling has a rational complement. The crossing filling has determinant one and a nonunit Jones polynomial.

## Reproduction and review

From `Detection_8/jones-moment-07/` run

```sh
sha256sum -c SHA256SUMS
pdflatex -halt-on-error -interaction=nonstopmode detours.tex
pdflatex -halt-on-error -interaction=nonstopmode detours.tex
python3 -IB check_counts.py
python3 -IB force.py
```

The hashes describe the **distributed** files. Check them before compiling, or put the rebuilt PDF in a separate directory. The scripts need only Python 3.8 or later. [The first script](jones-moment-07/check_counts.py) checks the Fox color differences, small word counts and the twist calculation. [The second](jones-moment-07/force.py) computes both rows of the modular bracket table and may take a few minutes. These finite tests do not verify the topological proofs.

The [band](jones-moment-07/growth.md), [nested count](jones-moment-07/growth-counts.md), [prescribed closure](jones-moment-07/explore-meander.md) and [single insertion](jones-moment-07/force.md) notes record the separate arguments before integration. The paper supersedes them, including the weaker rank estimate in the single-insertion note. The [band review](jones-moment-07/band-review.md), [count review](jones-moment-07/count-review.md), [braid review](jones-moment-07/force-review.md) and [main text audit](jones-moment-07/main-review.md) are independent model checks. The manuscript is a research draft without formal verification or external peer review.
