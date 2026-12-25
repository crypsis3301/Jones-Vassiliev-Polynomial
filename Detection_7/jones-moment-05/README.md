# Pairing torsion bars in connected powers

[Proof note](pairing.pdf) · [LaTeX](pairing.tex) · [Exact tests](verification.txt) · [Research state](STATE.json)

For every oriented classical knot with ordinary Jones polynomial one, write $h$ for total reduced mod-two Khovanov rank and $c$ for minimum crossing number. A torsion bar is one positive-length two-term summand in the reduced Bar–Natan normal form, with a starting cohomological degree and a starting quantum row. Match bars of the same length and starting row whose starting cohomological degrees differ by an odd number at most $D$. Count the **individual bars left over**, minimizing over such pairings.

**Jones unknot detection and finiteness of the prime exceptions remain open.** The original target is a sublinear bound on log rank in crossing number for units. The paper computes the part missed by matching. The part that can be matched still allows exponential multiplicity.

## Main results

* [Theorem 1, page 4](pairing.pdf#page=4) takes $D=c$ for a nontrivial unit. Of the $(h^n-1)/2$ bars in the connected sum of $n$ copies, at most $((h+1)/2)^n-1$ remain unmatched. The full Jones coefficient identity enters the proof. A parity refinement is sharp at every odd rank in the formal model. Neither sharpness nor any nontrivial unit is asserted for knots.
* [Theorems 2 and 5, pages 6–13](pairing.pdf#page=6) give the exact exponential rate of the larger of one and the unmatched count for **every knot and every fixed cap**. The rate is the largest among the maximum moduli of signed polynomials on the unit circle and masses of faces with no allowed replacement, over all length cutoffs. A separate formula covers one prescribed odd distance.
* [Corollary 6, page 14](pairing.pdf#page=14) computes the least cap giving rate at most $(h+1)/2$ on units. Compute the least positive horizontal lattice step in each cutoff with more than $(h+1)/2$ surviving indices. Their largest step is the answer when $h>1$.
* [Theorem 7, pages 15–18](pairing.pdf#page=15) gives a finite criterion for complete pairing on powers of the sum with the mirror. Success at one positive power implies success at all sufficiently large powers. Every signed cutoff polynomial must be a monomial. Each vertex of each nonsingleton doubled cutoff must admit an allowed substitution. Section 9 gives a finite search. The criterion does not predict the first successful exponent.
* [Theorem 9 and Proposition 10, pages 19–24](pairing.pdf#page=19) compare every ordered torsion length with the corresponding length on one coloring of an arbitrary cut. The cost is controlled by a set of edges meeting every directed cycle of the graph of pieces. On actual unknot diagrams a four-point cut can leave exponentially many bars in the last possible length. The final gluing map has maximal rank in the example. This obstruction concerns intermediate data on drawings, with no inference about the complexity of minimum diagrams.
* [Section 22, page 25](pairing.pdf#page=25) tests the algebraic limitations using the formal blocks of [the earlier width study](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/1cef0bf04425265b9c0c4023190469d831350e9f/Detection_5/jones-widths.tex). Arbitrarily many additions preserve the separate comparison up to contractible terms and allow complete adjacent pairing in every power. No simultaneous realization by a knot is claimed.

## Where to go next

For four glued endpoints, compute $E$ using the two matching spaces on each side and the first differential. On page 24 the remaining rank is $\dim E-2\,\mathrm{rank}(T)$. The test to pursue is whether the Jones identity forces a lower estimate on the rank of this specific map, using the local saddle maps and the compatibility of the two pieces. The examples in [the geometric review](geometric-review.md) and [the obstruction review](adversary-review.md) test which intermediate quantities can safely be discarded. The cut and the coloring both matter. An estimate for one kind of diagram would need a further argument covering every knot.

## Evidence and reproducibility

The PDF is the controlling statement. The working notes sometimes use weaker inequalities or tentative extensions. Read the independent model checks [of the first fifteen sections](final-review.md), [of the cut sections](appendix-review.md), [of the final calculation](last-review.md), and [of the formal completion](box-review.md). The other checks cover [finite bounds](pair-review.md), [one distance](distance-review.md), [arbitrary caps](caps-review.md), [complete bar matching](bars-review.md), [cuts](geometric-review.md), and [adversarial examples](adversary-review.md). These internal reviews and finite calculations are distinct from formal proof verification and external peer review. No priority claim is made.

The main earlier inputs are [the normal form, Theorem 3.16](https://arxiv.org/pdf/2208.13612), [the project mirror-double note](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/1cef0bf04425265b9c0c4023190469d831350e9f/Detection/17-mirror/JVP_mirror.tex), and [the previous cut paper](../jones-moment-04/cuts.tex). The proof of the main rate theorem is self-contained. The separate spanning-tree attempt in trees.md was set aside after finding [a preprint reporting a stronger numerical bound](https://aixiv.online/abs/2612.05730). It is unreviewed and unused.

Keep the two sibling folders when extracting. From jones-moment-05 run

    python3 -IB check_pairing.py
    python3 -IB algebra_check.py
    python3 -IB geometric_check.py
    python3 -IB adversary.py
    pdflatex -halt-on-error -interaction=nonstopmode pairing.tex
    pdflatex -halt-on-error -interaction=nonstopmode pairing.tex

The Python programs require only the standard library and the supplied earlier check_cuts.py. The TeX build uses mathpazo, TikZ and the other packages listed in the preamble. The example in Section 15 is formal. The checks of small cubical diagrams do not extrapolate to arbitrary knots.
