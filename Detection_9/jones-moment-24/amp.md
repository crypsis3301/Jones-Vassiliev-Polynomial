# From an ordinary Jones unit to prime knots

## Independent starting point

I read the target of Round 23 and the preamble of its paper before opening
any earlier strategy. The input is any nontrivial knot with ordinary
Jones polynomial one. The aim is to produce many different prime knots
of Jones polynomial one or small coefficient mass.

Cut the knot twice, obtaining a four-ended tangle \(T=xI+yE\) over the
Kauffman bracket ring with \(E^2=\delta E\), \(\delta=-A^2-A^{-2}\).
Choose the cut and basis so the known closure is \(x+\delta y=1\)
after framing correction. I considered two ways to close it.

* A nonlocal tangle with bracket \(c E\) would turn the known scalar
  directly into \(c\). For small coefficient mass we can allow \(c\)
  to be a nonunit, potentially escaping unknot detection in the search
  for such a tangle. One could then put any number of copies of \(T\)
  in series before closing. Primeness and distinctness need separate
  proofs.
* In a double using reflection, the trace of \(TT^*\) is
  \(\delta(xx^*+yy^*)+xy^*+yx^*\), with \(A^*=A^{-1}\).
  The other closure has value one. A series of twists may therefore
  give bounded coefficient mass even when the complementary closure
  differs from the unlink. The test will be whether its trace is
  divisible by \(\delta\), how equality with \(\delta\) fails, and
  whether the resulting knots are prime.

## Comparison and change of route

The frozen source is Jones–Vassiliev–Polynomial
9886e08473f894aaa4a4941c458e15037a510631. [Round 10](../jones-moment-10/composition.tex)
already treats the universal multiplication law, including an arbitrary
fixed factor. I do not know a nonsplit tangle realizing the proposed
scalar. [Round 15B](../jones-moment-15/satellite15.tex) uses a doubled
strand of a single knot, whose missing eigenvalue is the third color.
The reflected stack of cuts is instead already analyzed in
[Round 19](../jones-moment-19/cross.md). In the notation above the trace
of the double satisfies
\[
 \delta\,\operatorname{tr}(TT^*)=1+(\delta^2-1)xx^* .
\]
It equals the unlink value precisely when \(xx^*=1\). Hence a
nonmonomial \(x\) fails the test. Divisibility by \(\delta\) does
hold, from \(x(-1)=1\) in the Jones variable and the double zero of
\(xx^*-1\) at \(-1\). This suggested combining the reflections
with a large alphabet of tangles of **identical** bracket. Unlike
[Round 23](../jones-moment-23/amp.md), the number of independently
chosen sites below can grow with the crossing budget and there is no
successful reconnection assumption.

## A bounded cost for each independent choice in the logarithm of the mass

Here is a candidate theorem using the earlier local papers. Put
\(\|V\|_1=\sum_j|[t^j]V|\). Start with any fixed nontrivial
ordinary unit and choose a nontrivial prime factor \(K\). It too is a
unit by span additivity and the value and derivative at one. There
exist \(C_K>1\) and absolute \(c>0,C>1\) with the following property.
For every positive even \(k\), every even \(m\ge2\) and every integer
\(L\ge C\), at least
\[
                         (cL)^k
\]
different prime knot types have one and the same polynomial
\(W=W_{K,k,m}\), independent of \(L\), with
\[
 \begin{gathered}
  1\ne W\equiv1\pmod{(t^m-1)(t-1)^2(t^2+t+1)},\qquad
  \|W\|_1\le C_K C^k,\\
  m\le c(J)\le m+C_K+C k L .
 \end{gathered}
\]
Each contains a fixed four-ended cut of \(K\) and its mirror on
incompressible pillows. Restoring the prescribed caps instead of the
final twist gives \(K\#\overline K\) up to traversal orientations.
**The counting statement also holds unconditionally** with these two
letters omitted, with absolute constants. Thus it cannot by itself
show that nontrivial units exist. No assertion compares the numerical
constants for different inputs.

For example fix \(0<\epsilon<1\), allow even \(2\le m\le(1-\epsilon)N\)
and let \(H(N)\to\infty\) arbitrarily slowly. For every sufficiently
large \(N\) take \(k\) the largest even integer at most
\(\min(\log(H(N)/C_K)/\log C,\sqrt N)\) and take
\(L=\lfloor(N-m-C_K)/(Ck)\rfloor\). A single nonunit polynomial of
mass at most \(H(N)\) then occurs on more than \(N^a\) prime types
through \(N\), for each fixed \(a\) eventually. Polynomial mass
\(H(N)=N^\alpha\), \(\alpha>0\), allows
\(\exp(\Omega_{\epsilon,\alpha}((\log N)^2))\) types. At fixed
\(k,m\) this gives order at least \(N^k\) at a single fixed polynomial.
A fixed finite
list of the tests in Paper V is covered by using any even common
multiple of the multiplicative orders. The distinction from
[Paper IV, Theorem 3 on collisions](../jones-moment-22/ordered-products.tex)
is the simultaneous mass bound.

For an exponential allowance \(\exp(hN)\) with small fixed \(h>0\),
the lower exponential rate of the largest such collision is at least
\[
          \frac{h}{2\log C}\log\!\left(\frac{c_\epsilon}{h}\right)
\]
for a constant \(c_\epsilon>0\), uniformly for those \(m\). Indeed
take \(k\) the largest even integer at most \(hN/(2\log C)\) and
use the same choice of \(L\) as above. For small \(h\) and large
\(N\), \(L\ge\epsilon\log C/(2Ch)\). One can take
\(c_\epsilon=c\epsilon\log C/(2C)\). This remains consistent with
the uniform gap from the full exponential rate in Paper V.

### Letters with a prescribed cap

Use the horizontal row, reflected circle products, and slope
conventions of [Paper IV, Section 5, the closing twist construction](../jones-moment-22/ordered-products.tex).
The vertical caps have slope \(e\), the horizontal matching slope
\(I\). Take \(S_n\), \(1\le n\le L\), from
[Round 07, Appendix](../../Detection_8/jones-moment-07/detours.tex), with cap the
identity filling \(U_n\), rotating charts if necessary. We use:

1. Their cap knots are unknots. Their covers \(X_n\) are nontrivial
   knot exteriors. The endpoint matching is independent of \(n\).
   In every fixed knot closure the ordinary polynomial is independent
   of \(n\). This last assertion also follows directly by resolving the
   two twist blocks. With either block cut and capped one obtains
   a split unknot and the same residual knot, as verified in the
   appendix. The two antiparallel shifts cancel.
2. The crossing closures \(K_n\) are eventually pairwise different,
   even ignoring knot orientation. Indeed the Taylor argument there
   gives a nonconstant polynomial in \(n\) among the coefficients at
   \(A=1\) of the writhe-fixed two-parallel bracket. A nonconstant real
   polynomial is strictly monotone for all sufficiently large positive
   arguments. This uses the two distinct residues in that appendix,
   concerning only the explicit auxiliary tangles.
3. At most two large indices can give one unmarked tangle up to
   orientation-preserving equivalence. Its double cover determines
   the meridian by the knot complement theorem, and the longitude
   is the homology kernel. The crossing slope has distance one from
   the meridian and gives order one in homology, so it is one of
   \(\mu\pm\lambda\). Each determines the rational tangle filling by
   slope classification. Thus there are at most two possible crossing
   closures. This avoids a uniform bound on strong inversions of
   different knots.

We place a fixed adapter around a letter \(T=S_n\), also around a cut
of \(K\) when included. Use a nonperipheral planar site of a minimum
diagram for the latter, as in Paper IV, Section 2. The cover of this
cut is irreducible with incompressible boundary by that section,
since the capped prime has determinant one.

For the adapter take a horizontal sum of \(T\), with a changed boundary
marking, and the rational tangle \(1/p\), then rotate the sum by a
quarter turn. Here \(p=2\) or \(3\). The outer vertical cap becomes
the horizontal closure of the sum. Seen from the \(T\) slot this
fills it by a fixed rational tangle with meridian \(r_p\) at distance
\(p\) from the sum fiber. Indeed in the reflected product of a pair
of pants with a circle, filling the outer section kills \(x_1+x_2\)
and the rational attachment kills \(f+p x_2\), leaving meridian
\(f-px_1\) up to the section sign convention. Choose a fixed chart
for each \(p\) taking the old cap meridian to \(r_p\), possible by
unimodularity and the pillowcase model. Thus the capped result
remains the same knot. In particular the new box has no closed strand
and has two through strings.

The adapter has cover Seifert over an annulus with one cone of order
\(p\). Its inner fiber, pulled back to \(T\), has distance \(p\)
from the old cap, so the two options give distinct slopes. Use a
choice missing the fiber of the adjacent lifted toric piece of \(T\)
if Seifert. There is at most one forbidden slope by the argument of
Paper IV, “Keeping the marker as a terminal piece”, detailed below.
For the \(K\) letter fix either valid option once and for all. The
outer fiber is transverse to the row fiber because of the quarter
turn.

**One choice works for the entire alphabet.** For the \(S_n\) use
\(p=2\) throughout. Indeed the old cap fills \(X_n\) to the
three-sphere. If the adjacent lifted piece is Seifert, its orientable
base is planar because a nonseparating interior circle would give a
nonseparating vertical torus in the three-sphere. Its number of
boundary circles plus cones is at least three by the nonproduct and
nonsolid exclusions below. If the meridian had fiber distance at
least two, filling would replace one boundary by a cone of that
order. When other boundaries remain they still inject. This follows
by the same finite surface cover argument as in Paper IV, including
a disk with two cones of order two, whose finite surface cover is
an annulus. All remaining complementary pieces have incompressible
interfaces as before, so van Kampen gives an injected torus group
in the three-sphere, impossible.

With no other boundary the filled base is a sphere with at least
three cones. Its orbifold group, a quotient of the filled fundamental
group, surjects onto the triangle group of any three orders
\(a,b,d\ge2\) by killing the other cone generators. To see directly
that the latter group is nontrivial take a diagonal matrix \(A\)
of determinant one with entries \(\exp(\pm i\pi/a)\), and a matrix
\(B\) of determinant one with
\(\operatorname{tr}B=2\cos(\pi/b)\),
\(\operatorname{tr}(AB)=2\cos(\pi/d)\).
The two traces specify the diagonal entries of \(B\) by an invertible
linear system, and its off-diagonal entries can realize the required
determinant. In \(\mathrm{PSL}_2(\mathbb C)\) the images of
\(A,B,(AB)^{-1}\) have those three orders and product one. This
also contradicts filling to the three-sphere.

Thus the old fiber cannot match the new inner fiber at distance two.
After discarding repetitions as in item 3, we retain \(\gg L\)
letters with one common adapter for all sufficiently large \(L\).

### The closed row and its polynomial

Place \(k\) adapted variable letters in a row in fixed positions with
half the positions mirrored. Choose the index independently at each
position. Add a fixed adapted pair consisting of a letter and its
mirror from the same alphabet, chosen as specified below. Also use
the adapted \(K\) letter and its mirror when prescribed, and one
fixed pair \(Z(2,3,+),Z(2,3,-)\) of Paper IV, Section 5. Close as
in that section with \(\operatorname{rot}([m])\). Opposite hands of
each kind occur equally often and the matching is fixed within each
kind. Thus the permutation of the two through strings is the identity
and the closing slot has the two-cap pairing. This gives a knot and
the orientations in each letter extend over its vertical caps.

By item 1 replace **just for computing the invariant** all variable
and fixed \(S_n\) by \(S_0\) in the corresponding chart. An arbitrary
exterior is allowed there, and reflection preserves the assertion.
We now have exact mirror pairs. With \(d^2=(1+t)^2/t\), let \(P_i\)
denote the writhe-corrected through coefficient of one box per pair.
The cap polynomial is one, so \(P_i\) is in
\(\mathbb Z[t^{\pm1}]\) by the bracket grading, with \(P_i(-1)=1\).
Indeed the \(I\) coefficient and \(d\) times the cap coefficient
in the skein have one degree class modulo four, and their sum is
one. Put \(\alpha=\prod_i P_i(t)P_i(t^{-1})\). Multiplication in
the horizontal sum and trace against the normalized closing box
\(t^{-m}(e+(t^m-1)I/d)\) as in Paper IV give
\[
       W=1+(1-t^{-m})\frac{d^2-1}{d^2}(\alpha-1).
\]
In particular \(\alpha(-1)=1\), and reciprocity gives a double zero
of \(\alpha-1\) there. Also \(W'(1)=0\) forces \(\alpha(1)=1\),
again a double zero of the difference. This proves the promised
integral congruence, hence determinant one. The fixed ordinary pair
contributes
\(3+t^3+t^{-3}-t-t^{-1}-t^4-t^{-4}\) by Paper IV, so the span
of \(\alpha\) is at least eight. In particular \(W\ne1\).
The reciprocal polynomial \((d^2-1)(\alpha-1)/d^2\) has extreme
degrees of opposite signs equal to those of \(\alpha\). Therefore
\(\operatorname{span}W=m+\operatorname{span}\alpha\), proving the
crossing lower bound.

For a direct uniform mass bound write \(D_i=P_iP_i^*\) and telescope
\[
  (\alpha-1)/d^2
     =\sum_i ((D_i-1)/d^2)\prod_{j<i}D_j .
\]
All quotients are integral by reciprocity at \(-1\). There are
only finitely many auxiliary kinds, including both choices of
adapter, evaluated at \(n=0\), and at most one pair depending on
\(K\). Put that pair last. Submultiplicativity of the mass bounds
the sum by \(C_K C^k\), enlarging the constants to absorb the linear
factor and the closing factors of mass at most six. Each variable
diagram costs \(4n+O(1)\), including the fixed chart and adapter.
This gives the stated upper cost, also for the fixed pair chosen
from the alphabet.

### Why ordered words give distinct types up to a factor of two

The outer filling extends the central Seifert product to a base
sphere with as many holes as letters and one cone of order \(m\).
This uses the section coefficient of absolute value \(m\) as in
Paper IV. Its boundary tori and those of the adapters and ordinary
\(Z\) boxes inject, and the pieces are irreducible, by the finite
surface cover argument there. The attached cut covers have the
same two properties. The closed cover is thus irreducible with
injecting tori. This proves nontriviality and primeness by the
branched-cover argument of Paper IV. In particular all lifted seams
of the input cuts are incompressible.

Use the minimal toric splitting of the knot orbifold with branching
order two, as in Paper IV, Sections 2 and 5. Keep each cut's own
minimal splitting, both seams of every adapter, and the seams of the
ordinary \(Z\) letters. To detail the applicability of that argument:

* Injection upstairs implies injection downstairs by the covering
  character. Every added piece is Seifert in the reflected product
  model and none is a product collar. In particular an annulus with
  a cone of order at least two has base group
  \(\mathbb Z*C_p\). A product between cuts would consist of product
  regions, excluded by these facts and old minimality.
* The old lifted piece next to an adapter cannot be a solid torus
  by injection. It cannot be a torus product by the product action
  argument of Paper IV, Section 2, since its boundary at this seam
  is connected and invariant. The ambient branched cover has no
  mod-two first homology, excluding nonorientable bases in Seifert
  pieces by the Klein bottle argument there. Consequently a Seifert
  piece at this boundary has intrinsic fiber slope from the center
  of its group. These facts apply before choosing between adapters:
  primeness and odd determinant hold with either choice independently
  of whether any seams amalgamate. For an individual candidate one
  can use a temporary mirror-balanced row containing it.
* No smaller subsystem can discard an added seam. Its continued
  essentiality would rule out an atoroidal containing piece. A
  Seifert piece would lift to a Seifert piece and cut vertically on
  the omitted tori, as in Paper IV. A horizontal torus would have
  nonzero intersection with a regular fiber, impossible since every
  closed connected embedded surface separates in the ambient cover.
  Thus the adjacent pieces would have agreeing fibers. Outer seams
  have transverse fibers by rotation, and inner seams were selected
  to avoid this agreement. With added seams kept, deleting old cuts
  contradicts minimality within their original tangles.

Thus uniqueness of the minimal toric splitting applies. In its
dual graph each added seam cuts off a whole branch. Assign to each
available adapted letter the number of pieces on its side, including
the adapter, using the intrinsic splitting just described. This is
independent of the rest of the row and unchanged by reflection.
Choose the extra fixed pair from the alphabet to maximize this
number there. Let \(M\) be the maximum over all letters now allowed,
including the \(K\) and ordinary pairs. Every branch at the center
has size at most \(M\), and at least two have size \(M\).
This identifies the center uniquely. Deleting any other vertex
leaves a connected component containing the center and at least
one intact maximal branch, of size greater than \(M\).

The singular arcs in this central piece join consecutive boundary
pillows twice with a loop at each end, by the same planar wiring as
in Paper IV, Figure 2. They determine the linear order up to reversal.
At an adapted position the adjacent piece has two boundaries, so
its other seam recovers the original unmarked tangle inside it.
After undoing the prescribed handedness, item 3 and the choice of
alphabet determine the index. For each of the two possible orderings
all positions and hands are prescribed. Hence at most two words
produce one type. This proves the count after adjusting \(c\).

### What this leaves open

The output remembers a cut of the original prime unit. It remains
possible to choose that cut even if no second filling gives a unit.
The multiplication of the through coefficients, however, cannot
yield a unit in the construction above. With the ordinary pair
removed and mirror pairs still imposed, unity in the displayed
formula would require **every** through coefficient to be a Laurent
unit. The cap equations do not imply this. No new prime units,
exclusion of a finite positive number of prime units, or positive
exponential rate at subexponential mass follow from this proof.

### Arithmetic replay

I ran `python3 -IB jones-moment-07/force.py` on the local source.
The ordinary and doubled residues at \(A=2\) modulo \(1000003\)
were \((327349,814530)\) for \(n=0\) and
\((327349,268467)\) for \(n=1\), with both assertions passing.
This checks the arithmetic used for the strict distinction of the
explicit closures. The topology and the uniform bounds above are a
candidate proof drawing on the listed drafts, pending separate review.
