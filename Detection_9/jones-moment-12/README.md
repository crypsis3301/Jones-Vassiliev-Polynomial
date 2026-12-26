# Note 12. What can one crossing change?

[Manuscript](descent.pdf) · [LaTeX](descent.tex) · [Target](target.md) · [Proof search](plan-notes.md) · [Research record](STATE.json) · [Reproducible checks](verification.txt)

A unit means a knot in the three-sphere with ordinary normalized Jones polynomial one. **Jones detection and finiteness of prime nontrivial units remain open.** The results here are local research drafts with independent model checks. They have not been formally verified or externally refereed.

## A decreasing integer that allows the diagram to grow

If there is any nontrivial unit, some prime unit or its mirror has a nonzero reduced mod-two Khovanov group in positive homological degree. Write $z_+$ for the largest $(j-2i)/2$ in those degrees. Use minimum crossing number $c$ and set

$$
H(K)=c(K)-3z_+(K).
$$

[Sections 21–26](descent.pdf#page=22) prove that $H$ is nonnegative where defined. Switch a negative crossing for which the one-component smoothing is an unknot and the oriented two-component smoothing has linking number zero. The skein calculation preserves unity, the positive-degree class persists one diagonal higher and the output is again a nontrivial prime. Thus **even two extra crossings in the output are compatible with strict decrease of $H$**.

* [Theorem 10, page 27](descent.pdf#page=27) takes a global minimizer of this integer on the prime units where it is defined. At every eligible crossing in any diagram of this prime, the switched knot has minimum crossing number at least $c+3$. No diagram through $c+2$ has such a crossing. This prime need not minimize crossing number.
* [Section 27, page 28](descent.pdf#page=28) rules out an unknotted cup-cap at every crossing-free disk of two coherent strands in a minimum diagram of this prime when the two outside arcs have signed mixed crossing sum $-1$. The same section treats rational disks. The [Farey review](farey-review.md) includes a direct drawing.
* [Theorem 8, page 22](descent.pdf#page=22) bounds directed paths between nontrivial units for the indicated smoothing conditions, allowing unrestricted intermediate drawings. The bound is $\lfloor c(K_0)/3\rfloor+\lfloor c(K_d)/3\rfloor-1$. At the least nontrivial crossing number $C$, every Jones-preserving negative-to-positive switch on a minimum drawing has these conditions already. Such paths have at most $2\lfloor C/3\rfloor-1$ steps.
* [Theorem 7, page 19](descent.pdf#page=19) handles a cheaper rational filling of the same endpoint pairing. If its output is a unit, a strictly smaller nontrivial unit exists, even if the first output was the unknot. There is no proof that the required change exists.

The new research question is whether the simultaneous restrictions at a minimum of $H$ are possible. In particular the proofs do not force a second unit filling, or any unknot smoothing. The archived tests defining C2 with the extra Note 05 tests are unchanged. There is **zero verified forward progress on strict object exclusion** in that comparison. There is no new estimate on the population of all units or its attainable ranks.

## A limitation applying to every knot

[Theorems 1 and 2, page 2](descent.pdf#page=2) use the determinant of an ordinary smoothing on an arbitrary drawing. At fixed input determinant and bounded output crossing number, any replacement at the crossing except tying local knots into the original strands forces both smoothing determinants to be at most linear in the input drawing size. There is **no bound on the inserted tangle**. The proof uses rational tangle brackets, decomposition along incompressible tori, and a lens space signature comparison.

For each knot there are diagrams on prime reduced projections where even the smallest smoothing determinant over both choices at all sites grows exponentially. Every one-site replacement producing a bounded knot on sufficiently late diagrams has to be the old crossing with local knots. For a rational replacement of different slope, even a prescribed Jones polynomial with unbounded output crossing number is eventually impossible by [Corollary 3](descent.pdf#page=6).

[Theorem 11, page 29](descent.pdf#page=29) gives a different construction. One fixed crossing diagram per input determinant rules out both single smoothings and all 17 cheaper replacements at every adjacent pair, at the determinant alone. It suffices to use 141,376,284 crossings per original crossing for determinant one. The proof certifies the construction without drawing the expanded diagram. These examples are very far from minimum.

## Proofs and checks

The manuscript supersedes preliminary arguments. The [geometric review](geometry-review.md) and [independent linear bound check](limit-review.md) give the two parts of Theorem 1. The [braid check](braid-review.md) covers Theorem 2. The [terminal review](terminal-review.md) records the correction incorporated in Section 16 and the proof for the prime extremum. The [minimum review](minimum-review.md) and [path review](path-review.md) include the one-step improvement over the initial estimate. The [fixed diagram check](fixed-review.md) and [first review](barrier-review.md) cover the determinant computations.

Supplemental work includes the [two-sided gluing proof](transport.md) and [review](transport-review.md), [bounded-cost insertions](joint.md) and [review](joint-review.md), [a long protected block](local.md) and [review](local-review.md), and [overlapping cuts on the unknot](adverse.md). The block example uses an additive crossing excess. The initial [switch argument](minimum.md) also gives bounds on the number of eligible sites and [the strategy note](strategy.md) discusses remaining questions. Conditional proliferation statements in these supplements use earlier notes. Section numbering in some checks predates new sections.

From the archive root run `sha256sum -c SHA256SUMS`. From this directory run each `python3 -IB` command in [verification.txt](verification.txt), then run `pdflatex -interaction=nonstopmode -halt-on-error descent.tex` twice. No external graphics are needed. The optional search program is provenance only. The two numerical tables in the proof use verified integer inverses. Examples and finite checks support exactly the indicated computations.
