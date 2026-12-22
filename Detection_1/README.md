# Jones–Vassiliev polynomial and unknot detection

**Research assessment of [revision 3bbde7a](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/3bbde7a8988a853daaf85730e807c51cf8d2f578) · 22 December 2026**

[Assessment and proofs (PDF)](JVP_detection.pdf) · [LaTeX source](JVP_detection.tex) · [Exact arithmetic verifier](JVP_rational_check.py)

## The single-knot problem

The main detection result in the [ascending-number paper](../Novel/01-ascending-number-two/) covers every knot of ascending number at most two. Its key input is a simultaneous presentation of all four resolutions of the two switches. This gives access to winding numbers, a two-dimensional calculation, and ultimately a short list of presentations with cyclic knot group. The geometric transport in Lemma 2.1 warrants independent scrutiny. A finite test of the matrix identities cannot verify that transport.

**The general implication remains open.** The ascending number bounds both the unknotting number and the bridge number minus one from above. An upper bound on either of the latter quantities does not give the upper bound on ascending number needed for this theorem.

## Further deductions in this note

The following claims use lemmas of the working manuscripts. They are supplied for review, without a claim of priority.

| Pages | Result | Input |
| --- | --- | --- |
| 2–3 | A quadratic coefficient and one exact rational evaluation detect the unknot at ascending number at most two. One may instead use that integral coefficient and the polynomial reduced modulo any odd prime. | The original knot, subject to the ascending-number hypothesis |
| 4 | A width-one cut can be applied successively when deleting one switch leaves pairwise disjoint intervals and the deletion is Jones trivial. | The diagram and the additional deletion condition |
| 5 | Arbitrarily many prescribed finite jets at roots of unity can fail simultaneously, even for hyperbolic ascending-number-two knots with determinant one in the unknot's 4-move class. | A construction of false positives for fixed finite tests |
| 6 | Labelled second coefficients modulo four on the radius-two switch neighborhood suffice to recover unknot status. | Additional diagrams on the shadow |

### What the quadratic symbol does and does not give

For a labelled diagram let $f(S)=u_2(D^S)$. The mixed difference on a pair is $-3\varepsilon_i\varepsilon_j A_{ij}$, where $A$ is the interlacement matrix. The component count after smoothing both crossings gives this formula. A zero entry says the pair does not interlace. An entire zero row means an isolated chord, hence a nugatory crossing on a classical knot shadow. One zero entry does not imply a zero row.

Proposition D uses the **values** of the mixed differences, including the nonzero entries, to reconstruct the signed graph. An unknot diagram can have many nonzero entries. For example, the closure of the two-strand braid with exponents $(1,1,-1)$ is the unknot and has the same three pairwise interlacing chords as the standard trefoil shadow. The identity $V_K=1$ gives $f(\varnothing)=0$ but supplies no such neighborhood. Thus Proposition D is a reconstruction result, and offers no direct passage from a single Jones polynomial to unknot detection.

## Other contributions worth separating

- The [shadow paper](../Novel/02-extremal-knot-shadows/) proves that the first two informative coefficients already yield at least as many different values as crossings on a reduced shadow. It answers [Medina and Salazar, §6](https://arxiv.org/abs/1903.01971), gives sharp concentration bounds, and improves the exponent in the lower bound for unknot assignments from a cube root to a square root.
- The [quantitative paper](../Novel/03-quantitative-realization/) gives sharp orders four and eight on specified families, a uniform crossing cost for realizing finite data, and a growth-rate criterion equivalent to full detection. The equality of the two relevant growth constants remains open.
- The [arithmetic paper](../Novel/04-arithmetic-and-complexity/) treats compatible finite Jones data, double-cover homology and linking form in every 4-move class, builds modular examples, and distinguishes the complexity of fixed-order derivatives at minus one and primitive cube roots.
- [Detection 17–20](../Detection/README.md) develop a rank formulation. A uniform upper bound on reduced mod-two Khovanov rank for all Jones units would suffice by multiplicativity under connected sums. The proposed interval estimate can grow on presentations of the unknot itself.

## Reproducing the check

Run `python3 JVP_rational_check.py` from this directory with Python 3.10 or later. Only the standard library is needed. The default range covers 1,398,102 trimmed words with topology and 229,288,728 parameter tuples. All 52 matches fall on the unit list. The code uses exact arithmetic and includes both empty-word topologies. It checks Proposition A on a finite parameter range. To build the note run `pdflatex JVP_detection.tex` twice.

