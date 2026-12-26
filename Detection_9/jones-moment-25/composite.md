# Composite units and crossing cost

## Independent starting point

Round 25, with the revision and manifests of [target.md](target.md).
I read the target before the previous attempts. My initial idea was to cut
the minimal projection into bounded cells by a planar separator, then to
add prime tangle gadgets only along cell boundaries. If every local knot
of the result belongs to a single cell, the multiset of those knots costs
very little to encode since its alphabet is finite. Removing local knots
while retaining the crossing budget can still be difficult. An alternative
is to keep them and seek an exponential gap directly against all types.

## Growth theorem for all knot types

Here is a candidate proof using [IV](../jones-moment-22/order.tex)
and [V](../jones-moment-23/exponential-gap.tex), consulted after the
initial approach. It concerns oriented knot types in the oriented
three-sphere, with the unknot omitted. Use any one population

* all such knots,
* all such knots of determinant one, optionally with \(V_K(a)=1\)
  at each member of a fixed finite list \(S\) as in IV.

Write \(A_N\) for its count through **minimum** crossing number \(N\),
including composites. Then
\[
                 1<\lim_{N\to\infty} A_N^{1/N}<\infty .             \tag{1}
\]
The limit need not a priori agree with the prime limit. This argument
does not give equality, a supremum formula or critical summability.
The finite lists do not include the requirement \(V_K=1\) identically.

The plan is to add \(o(N)\) crossings in the iterated limit described
below, making all large prime factors accessible for the ordered
construction of IV. Small factors can stay in the diagram even when
they are invisible there. Every occurrence of crossing cost below
is paid for by a drawing or by the inequalities
\[
 c(\# K_i)\le \sum_i c(K_i),\qquad
 \sum_i c(K_i)\le 152\, c(\# K_i)
\]
for prime summands in the second inequality, by Lackenby's Theorem 1.1
as used in [VI](../jones-moment-24/jones-jets.tex).

### Marked pairs and splitting

Work first with an oriented knot and a finite set of disjoint tame
tethers with distinct feet on the knot. A split uses a sphere missing
the tethers and meeting the knot transversely twice. Cut and add a
trivial one-string cap to each side. Call a capped part positive if
it has a tether or its underlying knot is nontrivial. Use a split only
when both parts are positive. For systems of disjoint spheres we require
every final part positive. The number of parts is bounded by the
number of tethers plus the number of prime factors of the underlying
knot with multiplicity. Indeed each part contributes a positive
integer to this additive weight.

A system admitting no further sphere has indecomposable parts. If
a capped part could split again, the new sphere could avoid every
capping ball. To see this, first arrange its two intersection points
with the knot off the short caps by sliding along the knot away from
the tether feet. Equivalently shrink each of the disjoint trivial
capping balls by a pair isotopy to a tiny ball about an interior point
of its string missing the sphere, then pull the sphere back. The
triviality gives the product model for this shrinking, using a small
extra collar free of tethers. Thus the sphere can be lifted disjointly
to the original pair. Conversely any further sphere giving positive
parts there gives a split of a capped part.

We will construct a system admitting no further sphere with **bounded
local drawing cost per selected cut**. Arbitrary splitting spheres in
the knot need not have this property.

### Frames in the projection

Fix a large integer \(L\). Take a minimum diagram with \(n\le N\)
crossings. First split visibly along circles meeting the projection
twice and separating nonempty crossing sets, capping in the plane.
The resulting diagrams together have \(n\) crossings and display a
connected sum. Pieces of at most \(L\) crossings stay as they are.
Each larger shadow is a connected plane four-valent multigraph with
edge connectivity at least four. Indeed all edge cuts have even size,
and a two-edge bond gives a separating circle by plane duality
(equivalently trace the boundary of a thin neighborhood of one
connected side and fill the faces away from the other connected side).

In every larger shadow delete edges to obtain connected patches of
at most \(L\) vertices. The planar separator calculation of V, §5,
applied to the shadow, gives, after restoring all deleted edges
whose endpoints belong to the same patch, altogether
\[
               B=O(n/\sqrt L)
\]
deleted edges. Use pairwise disjoint small regular neighborhoods of the
patches on the projection sphere, absorbing empty complementary
disks with no incident edges. The remaining boundary circles are
disjoint. Each meets \(d\ge4\) knot strands, with \(d\) even, and
the sum of the \(d\)'s is \(2B\). Indeed each remaining circle
separates a nonempty patch from vertices at the other ends of its
incident cut edges. Each edge between patches has only its two end
stubs inside patch neighborhoods. No cut edges return to the same
patch. The total number of stubs at any patch is at most \(4L\).

Make four rows of short tethers around each such circle. In an
annular collar think of the \(d\) strands as vertical columns.
Number the rows from the patch toward the complement. Rows 1 and 3
pair columns \(1,2\), then \(3,4\), and so on. Rows 2 and 4 pair
\(2,3\), then \(4,5\), ending with \(d,1\). Draw each tether across
the appropriate gap at its row height. They have disjoint planar
site disks, each disk meeting the knot in two short caps. There are
\(2d\) tethers per circle. We call this configuration a frame.

The union of the tethers in two consecutive rows and the vertical
intervals between them is a simple planar cycle. In particular the
cycle \(C\) from rows 2 and 3 is an unknotted zigzag going once
around the collar. It separates rows 1 and 4. All crossing and height
changes of the original diagram can be taken away from the collars.

For any splitting sphere putting some of the tethers of row 2 on
opposite sides, both cycles from rows 1–2 and 2–3 must be cut at
least twice. The available vertical intervals in these cycles are
disjoint, which is impossible. The same applies to row 3. If the two
whole rows 2 and 3 were on opposite sides, all \(d\) connecting
intervals would have to be cut. Consequently the two rows belong
together. If the sphere intersects \(C\), both hits lie on one
vertical interval. On the side away from the two rows the arc is
then a subarc of the unknotted \(C\) and is trivial, by prime
decomposition of the unknot. It carries no tether feet. Such a
sphere cannot occur in a system with all parts positive. Thus every
relevant sphere misses every \(C\).

### Localizing all splits

Span each \(C\) by an upper and a lower disk, their interiors
disjoint from the marked graph, and use them to form a separating
sphere through \(C\). These surfaces for different frames are
disjoint. One model is to extend the curves vertically in the
crossing-height collar of the projection sphere, then use disjoint
disks in the two outside balls, nesting disks as necessary. The
surfaces cut the three-sphere into regions corresponding to the
patches and the complementary regions of the planar picture.
The marked graph meets the interfaces along the cycles themselves.

Any system of splitting spheres with positive parts can be made
disjoint from these surfaces. The intersections are circles in the
open disks. Take a circle innermost on one disk. The disk it bounds
there misses the marked graph and all other splitting spheres.
It cuts off on the splitting sphere a disk missing the graph, since
the two hits must lie on one side by parity of intersection with
the knot. The union bounds a ball on the side missing the connected
graph. The remaining part of that splitting sphere lies outside
the ball since it meets the graph, and other splitting spheres
cannot be inside for the same reason. Isotope across the ball and
just past the disk, decreasing the total number of intersections.
This also works for one new sphere with all previously localized
spheres kept fixed.

No further split is needed in a complementary region. Here are
details, including arbitrary numbers of boundary circles. Contract
the far side of each boundary circle in the projection to a vertex.
The graph with these vertices and the crossingless edges of the
region is connected and has edge connectivity at least four.
Indeed the far sides partition the original crossing vertices into
nonempty sets, and any edge cut from a vertex partition in the contracted
graph lifts to an edge cut of the same size in the original shadow.
An edge of this graph corresponds to a knot segment from a central
cycle to another central cycle, possibly passing the feet of row 4.
A sphere inside the region putting two cycles on opposite sides
must therefore meet the knot at least four times. If all cycles
are on one side, both hits must be on the same segment. No tether
can be on the opposite side, since each row-4 tether joins two
different segments, and these are the only tether interiors there.
The segment lies on an unknotted cycle in the marked graph. In fact
choose a simple cycle in the contracted plane graph through that
edge, possible since it is not a bridge. At each vertex join the two
corresponding ends by an arc of its central cycle. The resulting
cycle has a simple crossingless projection. Thus the arc on the
opposite side of the sphere is trivial and the split is inessential.

Inside a patch region the local picture, including its boundary
cycles, has bounded complexity depending only on \(L\). There are
finitely many types with orientations, labeled boundary components,
marked collars and cyclically ordered stubs. This follows by listing
the plane graphs and crossing data on at most \(L\) vertices, with
at most \(4L\) stubs and the fixed rows at the stubs. Use the
corresponding ball with holes and its equatorial planar model. To
be explicit about the upper and lower caps, cutting a ball along
disjoint proper disks produces balls. The portion over one planar
region is a ball bounded by that planar region and one disk per
boundary component. The model below is identical, and the height
collar carries the diagram. Boundary identifications between these
models extend over the balls.

For each realized patch type choose **once** a disjoint system of
splitting spheres strictly inside, of maximum size subject to the
following local condition. Each resulting region either meets an
original boundary cycle, contains a tether, or gives a nontrivial
knot after capping all its splitting boundaries. The last test is
needed only in a region with no original boundary. Such a region
is a sphere with balls removed in dimension three, and capping
the twice-punctured boundaries gives a single knot, just as for
connected-sum cuts. The condition does not refer to the outside.
In any realization regions touching original boundary carry tethers
of their central cycles. Thus a local system satisfying the test
gives positive parts in any realization, and the additive weight
bound in one realization ensures a finite maximum. No uniqueness
of sphere systems is needed.

Unite these fixed systems. All parts are positive by the same
test. If a further split were possible, lift it off the caps and
clear it from the upper and lower disks without disturbing the
systems. It is impossible in a complementary region. In a patch it
would enlarge the local system while passing the local test, since
a part with no original boundary is confined there. This proves
indecomposability. Every part without a central cycle is confined
to a bounded patch, since traversing the interface puts its cycle
in that part. In particular the underlying knots of these parts
belong to a fixed finite set. Parts containing a central cycle have
at least \(d\ge4\) tethers each.

### Replacement, recovery and redrawing

In each indecomposable part containing a central cycle replace all
its sites by the two options of III with the choice of slopes from
V, §6. Use one fixed eligible ideal for the given list, with the
empty list in the unrestricted case. Do nothing to the other parts.
The site balls can be taken thin enough to miss the chosen splitting
spheres, since the tethers miss them. The hypotheses for the
common exterior and seam proof of V hold on each part separately.
Indeed a sphere meeting the strands twice away from the sites bounds
a trivial one-string ball containing no site on one side, by
indecomposability. A sphere missing the strands and sites has
an empty side by connectedness of the original marked graph.
These are exactly the sphere tests used for orbifold irreducibility.
The double cover of the common exterior is then irreducible with
at least four torus boundaries, so there is neither a solid torus
nor a torus product. This works even if the capped underlying knot
was trivial or composite. The rest of the proof of V, §6, gives
one nontrivial prime, with the inserted balls terminal in its
intrinsic toric splitting and their lifted boundaries incompressible.
The original capped knot can be recovered from these balls by the
homology kernels. The determinant is unchanged. The evaluations
are unchanged away from complex \(-1\), which is automatic at
determinant one. We impose the tests only on the original and final
**products**. Individual prime factors need not pass the list.

Let \(J'\) be the resulting connected sum. By making the replacements
in the original visible diagrams we get a drawing of cost at most
\[
              n+Ck,\qquad k\le 4B=O(n/\sqrt L),                 \tag{2}
\]
where \(k\) is the number of replacements and \(C\) depends only
on the fixed marker data. For a given \(J'\), index its prime
copies arbitrarily, and take the union of the terminal balls of
either marker type in the intrinsic splittings of its prime factors.
As in IV, §2.3, and V, §6, shrink representatives in collars.
These balls can be realized simultaneously in the connected sum
by choosing the joining ends away from them. In particular their
number \(q\) satisfies \(qe\le c(J')\), for \(e\) the degree of the
fixed irreducible factor, by simultaneous bracket divisibility and
the span bound. Equivalently add the divisibilities over factors
and apply span to the product. Even if copies coincide, each input
is recovered by some subset of these \(q\) balls, by restoring the
indicated fillings in their factors and taking connected sum.
Across all sizes allowed in (2) this costs at most
\[
                \exp\big(\beta(L)N+o(N)\big),\qquad
          \beta(L)=O((1+\log L)/\sqrt L),                         \tag{3}
\]
possibilities, by the binomial estimate.

One additional property of the drawings will be important. Given a
selection of \(u\) of the splitting spheres from the fixed systems,
the connected-sum blocks obtained by cutting **just those spheres**
and capping them have drawings of total cost at most
\[
                   n+Ck+C_L u.                                   \tag{4}
\]
Every marker can still be displayed as a standard box. For the
verification, change only patch regions containing a selected sphere.
Use a parallel copy of each interface surface just toward its patch,
meeting the columns transversely between rows 1 and 2 and missing
all splitting spheres. This is possible by taking the copy very
close to the central cycle and smoothing the zigzags. In the
projection such a parallel curve crosses a column on its inward
continuation from the row-2 foot, and is disjoint from all tethers.
Leave the central and exterior rows with the neighboring diagram.
The modified patch has only finitely many models, including the
selected subcollection of its fixed sphere system and the finitely
many possible replacements on its patch side. Cut, cap and draw
these fixed models anew with the same marked boundary data.

For clarity, after capping the pieces here are three-spheres with
balls removed, whose boundary spheres retain their parametrizations.
Draw each as a sphere diagram with holes for these balls. One can
do this by identifying the balls with small round balls at disjoint
disks on a projection sphere, respecting the boundary markings.
Any orientation-compatible correction on an individual boundary
sphere extends in its collar by isotopy, before choosing a diagram
of the strands. To justify projection with these markings, work in
the suspension model of the three-sphere and put the balls about
distinct points of the equator. Extend the strands inside each ball
by equatorial radii meeting at its center. Keep these radii fixed
and perturb the exterior strands away from the suspension points
and the vertical fibers of the centers. This is possible by general
position in dimension three. Now shrink each ball concentrically,
leaving the new radial extensions outside it as part of the strands.
This only adds a marked product collar. By compactness of the
original exterior strands the new disk in projection can be taken
so small that no other strand projects into it. Project the outside
strands generically relative to the short radial ends. The holes of
this diagram retain the original boundary parametrizations up to
the indicated collars. Marker balls on this side can be
treated as additional holes and filled by their standard box
diagrams. Only finiteness of the redraw cost per fixed model is
used. Glue the diagram surfaces along matching circles. The dual
graph of disjoint separating spheres in each capped three-sphere
is a tree, so the planar surfaces glue to spheres, with no
projection crossings in the joins. All other regions have their
original drawings. This proves (4), increasing the finite constant
per changed patch if necessary. Visible cuts at the beginning
already have zero additional cost.

### Ordering the large factors

Put \(H=\lfloor\sqrt{\log N}\rfloor\). Fix \(L\) first and take \(N\)
so large that every prime in any unconverted bounded part, including
the original small visible pieces, has crossing number at most \(H\).
Every prime of \(J'\) larger than \(H\) is then one converted part.
There are \(t=O(N/H)\) such occurrences by (2) and Lackenby. In
the tree dual to a fixed system, select enough splitting edges to
put these distinguished vertices in separate connected components,
each containing one. With \(t_i>0\) distinguished vertices in one
tree this takes \(t_i-1\) edges, by successively cutting off a leaf
of their minimal spanning subtree. Apply (4). We have blocks each
with one large prime and possibly many small ones, and other
diagrams with only small factors. The total drawing cost is at most
\[
                     N(1+D/\sqrt L)+O_L(N/H)                    \tag{5}
\]
with \(D\) independent of \(L\). No small summand has been deleted.

In each block containing a large prime choose a directed planar
tether immediately inside the boundary of one of its marker boxes,
joining two adjacent ends. The short end collars make this a planar
site. In the capped large prime this tether is nonperipheral.
Indeed on the order-two seam pillow the two order-two meridians
based via this short arc are distinct, as is seen already in the
abelianization of the four-point sphere orbifold group. The group
injects into the knot orbifold by the seam proof. A peripheral
path would identify these meridians, since on the exterior torus
the meridian commutes with every boundary path after basing.

Topologically the block is the large prime with this site and a
collection of connected summands inserted away from the site.
This follows by using the remaining splitting spheres in the
block and the fact that the site lies in the marker ball of the
distinguished part. Thus an IV row made using these accessible
sites is the IV row on the large primes, with the small summands
still attached. One can check this by cutting and capping the
small summands off the open boxes before placing the end marker.
In a tree of summands take the spheres adjacent to the distinguished
part to detach all the other branches. They miss the site disk ball.
Hence the topological row on the capped large primes has all the
properties of IV, Theorem 4. Minimality of a letter drawing is
used there only for the cost estimate and the initial supply of
letters. The visit and recovery proofs use the nonperipheral
directed tether on the prime, the two caps and the oriented box
joins. These apply here to the capped topological boxes. The actual
row is drawn by the original block diagrams, retaining the small
summands for the cost (5). Use the IV choice of end marker for
the capped row. Additional diagrams with only small factors are
joined by ordinary connected sum. The determinant and test values
of the whole output are consequently the products for the whole
inputs, including the small factors, with the usual determinant-one
qualification at \(-1\).

### Limit

Write \(\Lambda=\limsup A_N^{1/N}\). This is finite by the
exponential bound for plane diagrams and exceeds one by IV applied
to primes. Take an unbounded subsequence realizing this upper rate.
For fixed sufficiently large \(L\), map all inputs through \(N\)
to the \(J'\) of (2). Keep distinct images, losing at most (3)
in multiplicity. The number of possible multisets of prime factors
of size at most \(H\) in these images is \(\exp(o(N))\). Indeed
there are at most \(\exp(O(H))\) types by the plane diagram bound
and each multiplicity is \(O(N)\) by Lackenby. Fix the most frequent
such multiset and the number \(t\) of remaining factors at this same
subexponential loss. We have a family of \(M\) images with
\[
              \log M\ge \log A_N-\beta(L)N-o_L(N).
\]
For \(L\) sufficiently large this is exponential along the subsequence,
so \(t>0\). Each image now corresponds to a distinct multiset
of its \(t\) large primes. Choose one order for each.

Fix this \(N\) and let \(m\) grow without bound. For any ordered
word of \(m\) images concatenate their chosen ordered lists into
one IV row of \(mt\ge3\) boxes as above. Write \(b_N\) for the
integer ceiling of a common upper bound (5). The whole connected
sum lies in the chosen population with cost at most \(mb_N+C\).
Its small multiset to be removed is known, namely \(m\) copies of
the fixed one. Cancel it abstractly by prime decomposition. The
remaining prime is the capped IV row. The reading bound of IV
is at most twice the crossing number of this prime, hence
\(O(mb_N+C)\) by Lackenby on the whole output. The bound uses
only its intrinsic marker count and recovery of the directed visits,
and remains valid for the present nonminimal letter realizations.
Breaking a reading into groups of \(t\) recovers the word since
even the unordered large multisets distinguish the selected images.
Consequently
\[
             A_{mb_N+C}\ \ge\ M^m/O(mb_N+C).
\]
Monotonicity of the **cumulative count** and
\(m=\lfloor(X-C)/b_N\rfloor\) give
\(\liminf_X X^{-1}\log A_X\ge b_N^{-1}\log M\).
Let \(N\) tend to infinity on the chosen subsequence and then let
\(L\) increase. The lower bound tends to \(\log\Lambda\), proving
(1).

### The prime rate with few summands

Write \(\lambda_{\rm p}\) for the rate of the primes in the
chosen population, given by IV. Write \(A_N^{\le r}\) for its
all-type count restricted to knots having at most \(r\) prime
summands with multiplicity. Then
\[
    \lim_{\delta\downarrow0}\limsup_{N\to\infty}
              \big(A_N^{\le\lfloor\delta N\rfloor}\big)^{1/N}
                =\lambda_{\rm p}.                                 \tag{6}
\]
In particular for every integer sequence \(1\le r_N=o(N)\) the
corresponding \(N\)-th roots converge to the prime rate.

For the upper bound change the replacement rule. Among the parts
with central cycles skip all those whose capped underlying knot is
trivial. Leave them and all bounded parts unconverted. The other
conversions work exactly as before. At most \(r\) parts now have
nontrivial underlying knot, because these parts before conversion
already contributed at least one prime each to the original
decomposition. This count includes any nontrivial original small
visible piece. Bounds (2)–(4) continue to hold. In each visible
diagram with nontrivial parts select splitting edges separating
all such parts, using at most \(r\) selections in total. Any other
parts attached to those blocks are now trivial as knots.
The converted parts are consequently primes with individual
drawings in the joint budget (4). The remaining nontrivial
unconverted parts come from a finite list depending on \(L\).
Replace each of their blocks by minimum diagrams of its individual
prime summands, at additional cost at most \(C'_L r\). This step
uses only a finite maximum. The total number of primes in the
result is at most \(r\). Their ordinary sum is the image \(J'\)
and they have individual diagrams of total cost at most
\[
            N(1+D/\sqrt L)+D_L r.                                 \tag{7}
\]

For \(r=\lfloor\delta N\rfloor\), retain distinct images as in (3)
and freeze the positive number of primes in each at an additional
factor loss at most \(r\). Order each image's list of primes once
and for all. Use **minimum** diagrams for the corresponding IV
letters, which still satisfy (7). Concatenating \(m\) choices into
one IV row now gives a single prime with the required tests on
the product and cost at most \(m\) times (7) plus the fixed marker
cost. The polynomial reading bound, as in the proof of (1), gives
the same lower estimate on the prime rate from this alphabet.
Equivalently
\[
 \limsup_N N^{-1}\log A_N^{\le\lfloor\delta N\rfloor}
 \le \beta(L)+(1+D/\sqrt L+D_L\delta)\log\lambda_{\rm p}.
\]
Take \(\delta\) to zero first, then \(L\) to infinity. Primes alone
give the other inequality.

If the rate in (1) strictly exceeds the prime rate, (6) implies
that outside an exponentially small fraction of the full
population through \(N\), the number of summands exceeds some
\(\delta N\). By Lackenby's inequality at least \(\delta N/2\)
of these have size at most \(304/\delta\), so some member of a
fixed finite set occurs with multiplicity at least \(\epsilon N\)
for a fixed \(\epsilon>0\). The member can depend on the knot.
This is a necessary condition for a strict rate difference.

### Scope

This construction addresses the loss of ordering and hidden
crossing costs in the growth limit. In the more restrictive
comparison with prime counts, the unresolved issue is the cost of
the capped large primes after deleting the small summands. In (5)
the drawing budget includes those summands. The proof cancels them
only for counting, after counting the whole output in the population
of all types. Exponential suppression of low ideal order also
needs the extension of the entropy and charging steps of V to
composites, a separate part of Round 25. The inserted markers do
not preserve the polynomial identity. No additional prime Jones
unit is deduced.
