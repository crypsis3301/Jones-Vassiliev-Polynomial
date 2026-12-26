# Round 25 independent review of the ordered construction

I read [the target](target.md) first and then [the candidate](composite.md),
SHA-256 `732fd748b48d5e0c7c373644feb8270acce8726c5f719ec85de78f120d9e2dfa`.
The six local manifest digests agree with the target. I used no other
Round 25 argument. I find the deductions of (1) and (6) valid, subject
to the cited earlier results. The main extra step is a variant of
[IV, Theorem 4](../jones-moment-22/ordered-products.tex). Its stated
definition of a letter requires a minimum diagram, so the justification
below uses its proof.

For oriented nontrivial knots in the oriented three-sphere take either
all types or determinant-one types passing a fixed list \(S\) from IV,
including the empty list. The tests are at complex roots of unity or
units of finite commutative rings with identity. Let \(A_N\) count all
such types through minimum crossing number \(N\), and let \(\lambda_p\)
denote their prime rate. The conclusions checked are existence of the
all-type rate in \((1,\infty)\) and convergence to \(\lambda_p\) of
the upper rates restricted to at most \(\lfloor\delta N\rfloor\)
summands as \(\delta\downarrow0\). There is no genus restriction.

## Producing the blocks

Take a minimum diagram of \(n\le N\) crossings and fix the patch
size bound \(L\). As in the candidate, a positive capped part has
a tether or a nontrivial underlying knot.

* A two-edge cut of a connected four-valent shadow is a bond since
  every nonempty proper vertex set has positive even edge boundary.
  The dual circle realizes the visible split. On each remaining large
  shadow the bounded-degree separator recursion of
  [V, §5](../jones-moment-23/exponential-gap.tex) charges a vertex
  \(O(1/\sqrt m)\) in an ancestor of size \(m>L\). Summing up the
  geometrically increasing sizes and then over the diagrams gives
  \(B=O(n/\sqrt L)\) cut edges. Restoring edges inside patches ensures
  every used boundary circle has at least four stubs. Its outside
  endpoints lie beyond that circle, so the incident edges give an
  actual cut. The four rows cost \(2d\) tethers per \(d\) stubs,
  totaling \(4B\).
* A split separating row-2 tethers cuts both neighboring cycles twice
  on disjoint intervals. Row 3 has the same protection. Separating
  these two intact rows costs \(d\) hits. Thus all their feet are
  together, and any hit on the central cycle forces both hits into
  one interval by parity. The opposite arc is a summand of that
  crossingless cycle, hence trivial and without feet. A positive
  system cannot contain such a sphere, even with further cuts, by
  additivity of tether count plus number of prime summands.
* For an innermost circle on a spanning disk, the two hits on the
  split sphere lie on one side of the circle by parity after closing
  with the innermost disk. The other disk on the split sphere and
  the innermost disk bound a ball away from the connected graph.
  Its interior misses all the other split spheres since each meets
  the graph. Replacement across this ball removes intersections and
  accommodates previously fixed split spheres. In a complementary
  region the far-side vertex sets partition the original vertices.
  A cut of the contracted graph therefore lifts with the same size.
  The split cannot separate cycles. Its two hits lie on one segment,
  whose opposite arc has no row-4 tether since those join distinct
  segments. A simple cycle through the edge exists since it is not
  a bridge. Joining at each visited boundary along its central cycle
  gives a planar unknot, again excluding a positive split.
* The patch data are finite for fixed \(L\), including marked collars,
  since at most \(4L\) stubs are involved. Boundary disks above and
  below extend the equatorial identifications. In a realized type
  a local region touching the interface belongs to a part carrying
  its central tethers. A region touching no interface is already a
  whole part. This proves that the local positivity test suffices
  in every realization. The additive weight bounds local system size
  in one realization. A further split of a capped part lifts off all
  the caps by shrinking their trivial balls along their core arcs
  away from the sphere, then pulling back. Clearing the interfaces
  would enlarge a chosen local maximum. This also explains why all
  parts without central cycles have only finitely many knot types.

For a converted part the common exterior satisfies precisely the
sphere tests of [I, §6.1](../prime-jones-distribution/prime-jones-distribution.tex).
A sphere with two hits outside the site balls has a trivial side
free of sites by indecomposability. A sphere with no hits has an
empty side. The branched covering character is unique since the
underlying punctured three-sphere is simply connected and the strand
meridians normally generate. The irreducible cover has at least four
torus boundaries, ruling out both a compression and a torus product.
Thus [III, §§5–6](../jones-moment-21/fixed-fields.tex) and V, §6
apply for a fixed eligible ideal. In particular the homology kernels
preserve the determinant, the lifted seams inject, and distinct
slopes allow avoidance of the neighboring Seifert slope at every
seam. Odd determinant suffices for the separation argument upstairs.
The resulting capped knot is a nontrivial prime with the chosen
balls terminal. These checks work also for trivial or composite
underlying knots before conversion.

For an image \(J'\) index repeated prime copies once. A valid subset
of inserted terminal balls determines all original capped knots by
the kernel extensions in I, §6.4. Their oriented sum determines the
input regardless of placement of the summands. By III, §6.1 and
multiplication, \(g^q\) divides the reduction of \(V_{J'}\), where
\(q\) counts all qualifying terminal balls across the factors.
Evaluation at one excludes zero reduction, so \(qe\le c(J')\) for
\(e=\deg g\). With \(k\le aN/\sqrt L\), \(q\le bN\) for fixed
\(a,b\), summing the binomial coefficients up to \(k\) gives log
loss \(O(N(1+\log L)/\sqrt L)+o_L(N)\), including \(k=0\).

For (4) one may first take the parallel patch boundary close enough
to avoid the finite fixed sphere system, then thin the site balls.
Along each column the inward parallel crosses just before the row-2
foot. Row 1 is on the patch side and the central boxes remain outside.
After the selected cuts each modified piece is a punctured
three-sphere with finitely specified boundary maps. These maps can
be imposed by collar isotopies before projecting. Any twists this
introduces are paid within that fixed model. Shrinking the balls
with radial extensions after avoiding the center fibers gives clean
projection disks. This applies also to retained marker boxes.
Unselected spheres are carried along topologically and need no
planar display. The tree of separating spheres gives a sphere
projection after the diagram joins. Only patches with a selected
cut need redrawing, giving the extra \(C_Lu\) for \(u\) selected
cuts. The estimate depends on using the fixed models.

## A row with attached summands

In a block with one distinguished large converted prime \(P\), take
adjacent ends of a displayed marker. Short collars let a planar arc
run just inside the boundary between them. A thin neighborhood gives
the site disk with two short caps, and the site ball is inside the
marker. In \(P\) the seam group injects into the order-two orbifold
group by the torus injection just checked. Indeed any kernel loop
has trivial covering character and lifts to a kernel loop upstairs.
Base the two end meridians using the arc, pushed to the seam. In
the pillow abelianization they are distinct generators in
\((\mathbb Z/2)^4/\langle(1,1,1,1)\rangle\). A peripheral path
would identify them by transport in the boundary torus, where
meridians commute with boundary loops. Taking the order-two quotient
also removes any sign choice. This proves nonperipherality on \(P\).

The unselected spheres adjacent to the distinguished vertex cut off
disjoint branch balls away from the whole site ball. After deleting
the open site ball these branch balls lie inside the complementary
box, even if the projections overlap. They persist under the oriented
box joins and the end replacement. Capping them by trivial strings
commutes with both operations. This gives the exact oriented sum of
the marked capped row \(R\) and the residual factors. The choice of
end marker is made on the capped row. It need only work there.

Here are the details of the use of IV, §§2.1–2.3.

1. Each complementary box has two through strings since the
   two-cap closure is a knot. Turning a box as in IV reverses both
   vertical order and crossing height, preserving ambient orientation.
   Joins cost zero crossings. The cut and recapped boxes recover the
   directed connectors by isotopy in the complementary disks. The
   capped boxes can have arbitrary interior tangles with the prescribed
   boundary data. Their planar crossing counts play no role here.
2. For each capped box, irreducibility follows from primeness of
   \(P\) and nonperipherality. A local knotted string would leave
   the connector in a trivial one-string complement. A solid torus
   cover forces cap distance \(\det P\ge3\) by oddness and the
   branched-cover characterization of the unknot. Thus the wiring
   cover after these fillings has base Euler characteristic at most
   \(1-2\ell/3<0\) for \(\ell\ge3\). The other box boundaries inject.
   The open capped row has irreducible cover with incompressible
   boundary. IV's slope choice gives a prime \(R\) and terminal end
   marker.
3. A valid end ball restores the oriented sum and its undirected
   connector. The composing piece has one child per prime occurrence.
   At each child the connector enters and leaves on distinct lifted
   boundary planes by nonperipherality. Consecutive visits use
   different child tori, so the walk in the dual tree is reduced.
   The directed visits recover the ordered primes, with orientations
   fixed by the positive meridional fiber. Even repeated types give
   no extra permutations. There are at most two orders per ball.

The actual output \(F\) uses the block diagrams with every residual
factor retained. Marker choices preserve determinant and all tests
away from complex \(-1\). At determinant one every prime factor has
determinant one and its value at \(-1\) is \(1\) by the congruence
modulo four. The other evaluations multiply over all factors, so
individual letters need not pass the list. Once the residual multiset
is fixed, ordinary prime cancellation determines \(R\) even if a
residual prime equals \(R\). In fact the reading bound follows directly
from
\[
 q(R)e\le\operatorname{span}(V_R\bmod p)
 \le\operatorname{span}(V_F\bmod p)\le c(F).
\]
All Laurent factors are nonzero at one, so reduced spans add. The
candidate's alternative bound via Lackenby also works.

## Cost and limits

Fix \(L\) first. For \(H=\lfloor\sqrt{\log N}\rfloor\) eventually
all unconverted prime factors are small. By Lackenby's inequality as
used in [VI](../jones-moment-24/jones-jets.tex), the large count is
\(O(N/H)\). Separating those vertices uses at most that many cuts,
so one image costs at most
\(b_N=\lceil N(1+D/\sqrt L)+D_LN/H\rceil\) with \(D\) independent
of \(L\). The small multiset and large count have log complexity
\(O(\exp(O(H))\log N)=o(N)\). Along a subsequence attaining the upper
rate \(\Lambda\), IV's positive prime growth gives exponentially many
remaining images for sufficiently large \(L\). Hence the fixed large
count \(t\) is positive. Each ordered list of \(t\) primes identifies
its image already as a multiset.

For fixed \(N\), \(m\) choices from the \(M\) images give \(mt\ge3\)
letters eventually. One end marker costs \(C\) independent of \(m\).
Grouping a reading into consecutive lists of length \(t\) recovers
the word. Thus \(A_{mb_N+C}\ge M^m e/[2(mb_N+C)]\). Using the floor
choice of \(m\) in the candidate yields a lower log rate at least
\((\log\Lambda-\beta(L))/(1+D/\sqrt L)\) after passing along the
subsequence. Then \(L\to\infty\) proves (1).

For (6) skipping trivial underlying parts leaves at most \(r\)
nontrivial vertices, counting small visible pieces. Separating these
costs at most \(C_Lr\). Each converted block now represents just its
prime. All remaining nontrivial blocks represent members of a finite
list, so individual prime diagrams cost at most another \(C'_Lr\).
The resulting number of primes lies between one and \(r\). Freezing
it costs at most a factor \(r\). Minimum prime letters now satisfy
IV literally. Taking the word length to infinity first gives
\[
 \limsup_N N^{-1}\log A_N^{\le\lfloor\delta N\rfloor}
 \le \beta(L)+(1+D/\sqrt L+D_L\delta)\log\lambda_p .
\]
Taking \(\delta\downarrow0\) before \(L\to\infty\) removes the
uncontrolled local constants. Primes give the reverse bound and
the squeeze for \(1\le r_N=o(N)\). A strict rate gap would therefore
force linearly many summands with exponentially small exceptions.
The \(152N\) bound on total prime costs gives the stated repetition
consequence by the threshold \(304/\delta\) and finite pigeonholing.

The remaining comparison with the prime rate cannot be inferred by
deleting the residual factors from a drawing. The cancellation above
is solely for recovering words. Neither the prime rate equality for
all types nor any new implication producing Jones units follows here.
