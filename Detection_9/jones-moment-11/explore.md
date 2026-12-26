# Explorer 11

Baseline 9886e08473f894aaa4a4941c458e15037a510631 and Notes 08–10 per target.md. For all oriented knots in S³ with normalized Jones polynomial 1, is every such knot trivial and, if not, can there be only finitely many nontrivial prime ones?

## Independent ideas before the archive

One way to reach a distribution theorem would be to turn arbitrary connected sums of a putative unit into primes. Cut a unit into a two-string tangle with cap closure the given knot. With writhe accounted for, its TL₂ element has the form P₀ + a P₂ with P₀=e/δ, P₂=1−P₀. Can a network of many copies have constant evaluated closure for every a and evade all two-point decompositions? At a=0 all blocks are cap-cup pairs, contributing δ^(−n). Their smoothed link must have bracket δ^n up to a monomial. Evaluation at A=1 should force n+1 components and hence a tree of blocks. A topologically nontrivial environment with this behavior could be an obstacle. A second possibility is genus-two hyperelliptic mutation of a composite, though essential decomposing annuli may survive by cutting along their intersection circles. Check both against prior work. For descent, exploit many cuts from a *single* unit jointly, as opposed to independent one-parameter identities.

## Comparison and a different direction

This independent fixed-reconnection idea is covered by [Note 10](../jones-moment-10/README.md). A universal exterior that works on all cuts of fixed knots must already work on unknot cuts, and thus provides the missing example when nonsplitting. No inference to such an exterior from an arbitrary unit is known. The genus-two route likewise overlaps the preceding exploration. I therefore switched to improving a global bound on actual knot types. My first operator estimate rediscovered [Note 01](../../Detection_7/jones-moment-01/moment.tex). The relevant all-knot baseline is [Note 04](../../Detection_7/jones-moment-04/analytic.md), with base 9.19. The following additional local constraints are the change.

## A move across a tangle

Use the [Note 04 hierarchy](../../Detection_7/jones-moment-04/analytic.md), including single crossings, designated rational children and polyhedral slots with their inherited checkerboard colors. In each knot type choose a crossing-minimum drawing with a checkerboard coloring maximizing the number of black regions, then maximizing the number of white bigons. If it splits diagrammatically, choose afresh for each positive-cost summand and recurse. Each cost is minimal for that summand by replacement, and their sum is the exact parent cost at each split. They are strictly smaller positive integers. This avoids needing the tie rule to survive a splitting. Ultimately we need descriptions only for diagrammatically prime pieces with both maxima. No topological primeness of the original knot or crossing additivity is assumed.

Mark a degree-three vertex in the white Tait graph of a polyhedral template avoiding the deleted edge. Use axes on each slot in which the white ends are the ends of a horizontal sum. An **exposed** slot has a free crossing facing either white end after suitable flypes, as in Note 04. Single crossings count as exposed. In addition to the Note 04 rule that three exposed signs must be equal, impose both rules below.

1. When two slots are single crossings and the third a vertical two-crossing twist of either sign, the single crossings have equal checkerboard signs.
2. When two slots are exposed and the third a designated vertical rational of magnitude \(2/3\) in these coordinates, the exposed signs agree.

Here the vertical double twist has a single black bigon and the two white sectors are its long sides. The rational of magnitude \(2/3\) consists of one vertical free crossing and a horizontal two-crossing twist, with one internal region of each color. These descriptions follow from the sum rules and continued fractions, with \(|2/3|=1/(1+1/2)\).

**Move.** In a neighborhood of the vertex let \(A,B\) be the two end crossings and \(C\) the third slot. The end crossings are joined by an edge, and their two neighboring leads run to consecutive ends of \(C\). If the signs differ then the arc following that edge through \(A,B\) is over at both crossings or under at both. Indeed equal checkerboard signs would make these two consecutive comparisons alternate. Redraw this arc over the entire tangle (respectively under it), crossing just the two opposite leads of \(C\). This is an isotopy relative to the six outer ends. One may first raise the interior arc into an empty upper half-ball, then move its simple projection to the new simple path and lower it to crossing height. For the underpass use the lower half-ball. This is the [overpass argument](../../Detection_7/jones-moment-02/overpass.md) in a disk.

For clarity arrange \(A,B\) above \(C\), the moving arc horizontal, with all four leads of \(C\) running to top and bottom. Label the six exterior ends in cyclic order upper left, upper right, right end of moving arc, lower right, lower left, left end of moving arc. Before and after, the six exterior sectors are locally separate, so their identifications outside and their colors do not change. For example, ignore the overpass data and observe that on either side the tangle projection is connected and meets all six ends. A subtree reaching all ends separates these sectors. Inside, the middle region between the moving arc and \(C\) changes from white to black. All regions inside \(C\) reverse colors, since the arc has crossed the disk. Hence the gain in black regions is
\[
   1+\#\{\text{internal white regions of }C\}
      -\#\{\text{internal black regions of }C\}.
\]
For rule 2 this is one, a contradiction. The two exposed ends can be prepared independently first, since free-crossing collection preserves the black count by Note 04 §1.

For rule 1 the gain is zero. The central white quadrilateral is replaced by a black quadrilateral. The black bigon inside \(C\) is now white. In the six sectors in cyclic order, starting between the upper ends, the local corner counts change from
\[
 (2,1,2,2,2,1)\quad\text{to}\quad(2,2,1,2,1,2).
\]
The white sectors are numbers 2, 4, 6. The only potential white bigon losses are in sectors 2 and 6. They are the opposite white sectors at the two single crossings. Neither is a bigon. Each belongs to a neighbor in the original white map with degree at least three, and each incident slot contributes at least one corner. This includes the deleted edge when incident, as its exterior comes from a positive-cost portion of the diagram. To justify this last point, every complementary four-ended piece of positive cost in a diagrammatically prime projection is connected. If disconnected, its two components each have two boundary ends and at least one has crossings. That component can be enclosed by a two-point cut with crossings on both sides. Indeed the two pairs cannot interlace, and the other component lies on the outside of a regular neighborhood of the first since it too reaches the boundary. One can close the neighborhood across collars of the two ends and fill bounded complementary holes. A connected four-ended piece with crossings cannot have a zero-corner boundary sector, as that requires a standalone arc between adjacent ends. Thus substitution cannot shorten the incident white region to a bigon. Consequently the tie move strictly increases the white bigon count at fixed black count.

For rule 1 use the **original** maximizing picture of this piece, before any normalization. A slot counted as a single is a single in it, and a designated slot of cost two is already a pure double twist in it. Collection or sign redistribution at ancestor sums may turn an entire polyhedral child, preserving the colors, the two slot kinds and equality versus inequality of the two checkerboard signs. Collection internal to the tested slots is unnecessary. Rational normalization across the other slots does not enter the bigon argument. Thus loss of the secondary maximum during a general collection would not affect the rule.

## Numerical transfer

The only change to the [Note 04 argument](../../Detection_7/jones-moment-04/analytic.md) §§3–7 is the local indicator at a marked vertex, including the five-slot calculation. Use seven states. States 0,1 are the positive and negative single. States 2,3 are the other exposed choices of the corresponding sign. State 4 is an unexposed double twist, 5 the unexposed fraction of magnitude \(2/3\), and 6 all remaining choices. With the notation \(x,w,R,E,O,H,X,P\) from that note, the padded weights are
\[
 a=(x,x,R+H/2,R+H/2,2x^2,2x^3,w-2x-2R-H-2x^2-2x^3).
\]
The designated diagonal masses including singles are \(d=(x,x,O/2,O/2,0,0,O)\). Each entry is padded separately as in the original proof. Both additional states are nondiagonal by the parity rule. Write \(I(i,j,k)\) for the symmetric indicator of passing the three rules. The five-slot weight is at most
\[
  \sum_i a_i\bigl( m_i(a)^2-m_i(d)^2\bigr),\qquad
  m_i(b)=\sum_{j,k} b_j b_k I(i,j,k).
\]
Indeed the two eligible white vertices of the tetrahedral map share only the central slot, leaving disjoint equatorial pairs after it is fixed. The subtraction excludes an equator made entirely of diagonal designated slots including singles, which would leave a closed component.

For \(\pi=a/w\) the operator argument of §3 uses the scalar \(\sum\pi_i m_i(\pi)\), the squared one-leg norm \(\sum\pi_i m_i(\pi)^2\), and two matrices similar to \(P_2,G_3\) there. In coordinates with square roots absorbed by diagonal conjugation the latter become
\[
 P_{ij}=\pi_j\sum_k\pi_k I(i,j,k),\qquad
 G_{ij}=\pi_j\sum_{k,l}\pi_k\pi_l I(i,k,l)I(j,k,l).
\]
The same trace checks work in this basis. For any nonnegative matrix \(M\), a positive \(v\) with \(Mv<rv\) bounds spectral radius by \(r\) via the row sums after diagonal conjugation. Thus the exact rational checks in [exp11_count.py](exp11_count.py) bound both required symmetric operator norms. The boundary-edge argument, contour profiles, template bounds, and sequence recursions in §§4–7 are unchanged.


## Bound and scope

Run `python3 -IB jones-moment-11/exp11_count.py` from the project root. Here
\(x=1/9,\ w=.28986,\ z=.51934,\ c=.92041,\ H=.000775\);
the letter \(c\) here is the boundary discount, distinct from the crossing number \(c(K)\). Use profile length 6 through template size 78 and in the tail, with length 4 through size 45 for the squared bound. Exact rational arithmetic gives the following values displayed rounded.

* The tree cap is 1.29246117628661. The order-five contribution is 0.0002838245870030, the tail 0.0001077092385953, and the full polyhedral budget 0.0016002930726989.
* The two all-knot sequence slacks of Note 04 §7 are 0.0000088014075841 and 0.0000300711721013. Including the unit-only Fox restriction gives 0.0000107800110942 and 0.0000541385567915.

Consequently the total crossing weight of the selected diagrammatically prime pieces is at most \(8xw\). Every oriented knot arises from a multiset of those pieces, with exact cost by the recursive choice above. Since each nonempty piece has weight at most \(x\), the multiset series is bounded by \(\exp(8xw/(1-x))\). Thus the candidate theorem is
\[
  \sum_{K\text{ oriented classical}}9^{-c(K)}<\infty.
\]
This improves **9.19 for all types in Note 04** to **9 for all types**. In particular the number of oriented nontrivial prime Jones units through crossing number \(N\), including any further restriction on reduced Khovanov ranks, is \(o(9^N)\) by dominated convergence. The same holds allowing composites. This is an absolute upper estimate and requires no special presentation. There is no resulting frequency comparison or new individual Jones-unit exclusion relative to Trial 26 C2. The strict Jones input is unnecessary for the base 9. No bound on the rank of an individual unit follows. This argument does not supply a smaller nontrivial unit from any given one. Even a free commutative monoid with one generator at each positive integer cost has finite weight series at this argument, so a deduction of prime finiteness from this alone would be invalid. The detection and prime-finiteness questions remain open.

**Slightly stronger exact certificates.** [exp11_count_plus.py](exp11_count_plus.py) reruns the argument at all three budgets sharing the same tree computation. Keep \(w,z,c\) and both profile lengths unchanged. With \(H=.00076\), \(x=1/8.998\) gives all-knot slacks \(4.2575\cdot10^{-6},7.0696\cdot10^{-6}\). At \(x=1/8.997\) the unit slacks are \(1.1481\cdot10^{-5},1.2209\cdot10^{-5}\), using the denominator-three exclusion of Note 04. Thus the strongest checked versions here replace 9 by 8.998 for all oriented knots and 8.997 for units, including prime units. The same all-knot budget fails one inequality at 8.997 without the denominator-three exclusion. This compares specific certificates only.
