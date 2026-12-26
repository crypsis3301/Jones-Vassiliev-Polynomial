# Independent audit of the frame construction and the two rates

I checked [the target](target.md) first, then [the candidate](composite.md)
at SHA-256 `732fd748b48d5e0c7c373644feb8270acce8726c5f719ec85de78f120d9e2dfa`.
I used the local papers at the target revision, in particular
[III, §§5–6](../jones-moment-21/fixed-fields.tex),
[IV, §§1–2](../jones-moment-22/ordered-products.tex),
[V, §§5–6](../jones-moment-23/exponential-gap.tex) and the
[Lackenby bound used in VI](../jones-moment-24/jones-jets.tex).
The IV and V manifest digests and V source digest match the target.
I checked the applications of the earlier insertion, recovery and row
arguments, taking their underlying topological results as given.

**Verdict.** Both rate claims follow. I found no unresolved inference
in the frame construction. The order of choosing parallel surfaces and
thin sites, the boundary identifications in a redrawing, and the use of
IV outside its minimum-diagram definition of a letter merit explicit
explanations. I give them below.

Let \(A_N\) count nontrivial oriented knot types in the oriented
three-sphere with minimum crossing number at most \(N\), either
unrestricted or of determinant one satisfying \(V_K(a)=1\) for all
\(a\) in a fixed finite list of complex roots of unity and units of
finite commutative rings with identity. The list may be empty. Let
\(A_N^{\le r}\) impose in addition at most \(r\) prime summands with
multiplicity. Write \(\lambda_{\rm p}\) for the prime rate in this
population. The checked conclusions are
\[
  1<\lim_N A_N^{1/N}<\infty,\qquad
  \lim_{\delta\downarrow0}\limsup_N
  (A_N^{\le\lfloor\delta N\rfloor})^{1/N}=\lambda_{\rm p}.
\]
All arguments below take place in the tame category.

## Splitting and the cost of surrounding the patches

Mark the knot by pairwise disjoint arcs, the tethers, meeting it only
at their distinct feet. A splitting sphere avoids the tethers and
meets the knot transversely twice. Cutting and adding trivial
one-string balls gives two knots. Repetition along disjoint spheres
gives a single capped knot at each vertex of the dual tree, by induction
on the number of cuts. The original oriented knot is their connected
sum. The number of tethers plus the prime multiplicity of a knot is
additive under these cuts by oriented prime decomposition. Require
positive weight at every final vertex. Each edge then gives a positive
split even when used alone.

A positive split of a capped vertex can be lifted to an additional
sphere in the original system. In each capping ball choose an interior
point of its string off the new sphere. Using the trivial ball pair
and a short outer collar free of feet, shrink the ball to a tiny
string ball about that point by an ambient isotopy preserving the knot
setwise. The isotopy is performed on the balls, with the proposed
sphere kept as reference. Pull the sphere back by the final map.
It misses the original balls and the capped split retains the same
weights. Thus maximality under adjoining one more sphere suffices
for indecomposability of each capped vertex.

Use a minimum \(n\)-crossing diagram. Make visible two-point cuts
separating nonempty crossing sets until exhausted. The sum of the
drawing costs is \(n\). Every resulting shadow on more than \(L\)
vertices is four-edge-connected. Cuts in the connected four-valent
graph are even, and a two-edge cut is a bond whose dual circle makes
a further visible cut. For each such shadow recursively isolate a
planar separator of \(O(\sqrt m)\) vertices on components of order
\(m>L\), using the underlying simple graph. At most four edges per
separator vertex are charged. Successive component orders decrease
by a factor at most \(2/3\), so the charges \(O(1/\sqrt m)\) per
vertex sum to \(O(1/\sqrt L)\) along each chain. Restoring edges
internal to each final connected patch leaves at most
\(B=O(n/\sqrt L)\) cut edges in total, with an absolute constant.

Disjoint planar regular neighborhoods of these patches contain
only the two end stubs of each cut edge in the respective patches.
Fill complementary disks with no incident stubs that are empty of
the diagram. A remaining boundary circle meets \(d\) strands where
\(d\) is even and at least four. Indeed each incident edge leaves
the patch for a different patch, meeting the given circle only
once, and the circle gives a nontrivial edge cut. A side with
vertices but no stubs is impossible by connectivity. The sum of
the \(d\)'s is \(2B\), and the sum at a single patch is at most
\(4L\). The pieces of at most \(L\) crossings set aside before
taking separators receive no frames.

## Why the central cycles confine every further split

At each circle arrange the columns in cyclic order in a flat collar.
Rows 1 and 3 pair consecutive columns starting with \(1,2\), while
2 and 4 do so starting with \(2,3\), including \(d,1\). The short
arcs joining each pair have disjoint planar site disks. There are
\(2d\) tethers, hence \(4B\) altogether. Two consecutive rows and
their intervening column intervals form a simple planar cycle going
once around the collar. Let \(C\) denote the cycle of rows 2 and 3.

If a splitting sphere separates two tethers of row 2, the cycles
of rows 1–2 and 2–3 each need at least two hits. All their shared
tethers and feet are forbidden and the available intervals are
disjoint. The same argument applies to row 3. Separating those
whole rows requires at least \(d\) hits. Therefore both rows lie
on one side. Any hits on \(C\) occur twice on one column interval
because its endpoints are on that side. The arc on the other side
has no feet and lies on the planar unknot \(C\). Capping gives
the unknot by prime decomposition of \(C\), so its weight is zero.
This excludes even a sphere of a multi-sphere positive system.
Consequently the entire system avoids every \(C\).

Use vertical annuli over the central cycles through the crossing
height range, and cap above and below by disjoint disk systems
in the two outside balls. This gives pairwise disjoint interface
spheres meeting the marked graph precisely in the cycles. The
two open hemispheres at each cycle miss the graph. Disjoint disk
systems with the required boundaries exist by successively pushing
planar disks into the outside balls, with nested disks at different
depths.

After transversality all intersections of splitting spheres with
interfaces are circles in these open hemispheres. Take an innermost
one on a hemisphere over the entire system, bounding a disk \(D\).
Each disk on its splitting sphere bounded by that circle has even
intersection with the knot, by adjoining \(D\) and using separation.
One of them, \(D'\), misses the whole marked graph. The connected
marked graph lies on one side of \(D\cup D'\). The other ball
misses every other splitting sphere and the remainder of the
given sphere, since each meets the graph and avoids the interior
of \(D\). Push \(D'\) through this ball to just beyond \(D\).
The new disk avoids all interfaces, decreasing the total number
of intersection circles. Other interface disks inside the ball
create no new final intersections. This also localizes one new
sphere while keeping previously localized spheres fixed.

Consider a complementary region between the patch neighborhoods.
Contract the far side of each of its boundary cycles to a vertex
in projection. The far sides partition the original crossing
vertices into nonempty sets. Edges between the new vertices are
exactly the crossingless segments across this region. Each cut of
the new graph lifts with the same size, because cut edges run
directly from one patch to another with only the two end stubs
inside the neighborhoods. Thus the region graph is connected and
has edge connectivity at least four. A sphere here separating
boundary cycles would cut at least four distinct segments. If the
cycles all lie on one side, each segment has even intersection and
the two hits are on a single segment. The opposite side contains
no row-4 tether, since each joins two different segments. All
other tethers lie on the cycles' side. The segment occurs in a
simple cycle of the region graph since it is no bridge. This
includes a possible two-edge cycle. Join consecutive segment
ends by subarcs of the central cycles at the distinct visited
vertices. The resulting simple closed curve is crossingless,
so again the two hits cut off a trivial arc of weight zero.
No positive splitting sphere can be localized here.

## Finite local choices

Each patch and its inner collar up to the cycles has a model with
at most \(L\) original crossings, at most \(4L\) stubs and the
specified rows. There are finitely many such planar diagrams up
to orientation-preserving maps, with boundary labels, stub orders,
orientations and crossing data. One can include the boundary
circles as subdivided graph edges and list rotation systems with
the holes indicated. The upper half over a planar region is a ball
bounded by that region and one disk per boundary circle, by cutting
the original upper ball along the proper disks. The lower half has
the same description. Maps of the planar models extend over the
hemisphere disks and then the balls, with the diagram in a height
collar. This identifies the three-dimensional models as well.

Choose a maximum disjoint system strictly in each realized patch
model requiring every resulting region either to meet an original
boundary, to contain a tether, or to have nontrivial capped knot.
The last test is needed only away from all original boundaries,
where the knot is intrinsic to the model. Contact with an original
boundary includes its entire central cycle and supplies positive
weight in every realization. Hence any such system is positive
in one fixed realization, bounding its size by the additive
weight there. The maximum is attained since the sizes are
nonnegative integers and the empty choice works.

Take the union of the chosen systems. A piece touching any
interface carries the corresponding cycle, and a piece away from
all interfaces lies inside a patch and passes the local test.
A further positive split could be lifted off the caps and localized
as above. It cannot lie in a complementary region. In a patch it
would enlarge the chosen system while still satisfying the local
test, since any new region away from the original boundaries is
a whole capped part. This proves indecomposability. Every part
without a central cycle now belongs to a finite set of capped
models depending on \(L\). Every part with a cycle carries at least
\(d\ge4\) tethers from its two central rows alone.

## Simultaneous replacement and recovery

Fix the finite tests and one eligible ideal \(\mathfrak m\) of
III–V, with irreducible factor of degree \(e\). Use the empty list
when unrestricted. Start by converting every indecomposable part
carrying a central cycle. In each such part use all its tethers.
After the fixed systems have been chosen, take the site balls thin
enough to miss them and the inward interface copies described below.

The common exterior argument of V §6 applies to these capped
parts even when a capped underlying knot is trivial or composite.
In fact a sphere in the exterior missing the strands has a side
missing the entire connected marked graph and therefore all the
balls. A sphere meeting the strands twice has a side of weight
zero by indecomposability. Its arc is trivial, since capping gives
the unknot, and it contains no site. These give precisely the
spherical tests of V. The branched cover is connected by the
branching meridians and is irreducible by that argument. There
are at least four torus boundaries, excluding both a solid torus
and a torus product. In particular the boundaries inject. The
exterior cover stays fixed since the underlying sphere with holes
is simply connected and the strand meridians normally generate
the complement group.

The III options preserve cap pairing, the stated evaluations away
from complex \(-1\), and the surjection in boundary homology with
the cap meridian as kernel. Consequently the closed cover has
unchanged first homology by elimination of the new generators.
The determinant, and thus the required value at complex \(-1\)
in determinant one, is unchanged. As in V the closed cover is
irreducible with injective seam tori, giving a nontrivial prime.
The slope choices of V apply simultaneously. Each adjacent old
piece is determined before gluing, with the product and solid torus
exceptions excluded as in IV §2.3 and V §6. Odd determinant gives
vanishing mod-two first homology of the closed cover, the separation
hypothesis used there. Choosing a different fiber slope at each
Seifert adjacency keeps every new ball terminal in the intrinsic
orbifold splitting. This argument uses the local common exterior
and puts no test conditions on individual pre-conversion factors.

Performing the same replacements in the visible diagrams displays
their connected sum \(J'\) at total cost
\[
   n+Ck\le N(1+D/\sqrt L),\qquad k\le4B,
\]
for fixed \(C,D\) independent of \(L,N\). Indeed the old cutting
spheres miss all sites, so cutting and capping commute with the
replacements. The statements also hold when a chosen subset of
whole convertible parts is skipped. Evaluations are imposed on
the product.

For each oriented \(J'\) index its prime occurrences once, and
count all \(q\) terminal balls of the qualifying types across
their intrinsic splittings. For a specified subset representing
insertions, the filling kernels and simultaneous extensions of
IV–V restore the corresponding oriented capped knots uniquely.
The unmodified factors and restored knots determine the original
oriented sum, including when some restorations are trivial.
Indexing equal copies once still covers all possible histories
by subsets. The disjoint-ball bracket calculation of III applied
in each factor gives divisibility of \(V_{J'}\bmod p\) by \(g^q\)
using multiplicativity. The reduction is nonzero at 1, \(g(0)\ne0\),
and the Jones span bound on the whole knot yields
\(qe\le c(J')\). This avoids an additive cost estimate for the
prime decomposition. For constants \(a,b\) independent of large
\(L\) there are at most
\[
 \sum_{j\le aN/\sqrt L}\binom{\lceil bN\rceil}{j}
 \le \exp\{\beta(L)N+o_L(N)\},\qquad
 \beta(L)=O((1+\log L)/\sqrt L)
\]
histories needed to cover all inputs per image. Here \(o_L(N)/N\)
tends to zero at fixed \(L\).

## Redrawing after selected cuts

For any \(u\) chosen edges of the fixed splitting systems we can
draw all blocks after just those cuts and caps at cost
\[
                          n+Ck+C_Lu.                         \tag{A}
\]
The order of construction makes the needed disjointness explicit.
In every fixed patch model take a parallel copy of each interface
a little inward, disjoint from the entire fixed sphere system by
compactness. It can be chosen vertical near its projection circle,
a smoothed inward offset of the zigzag, meeting each column on
its continuation inward from row 2 between rows 1 and 2. Indeed
the continuations at row 3 leave toward the other side. The
offset misses all tethers. Now size the thin site balls as above.
Rows 2, 3 and 4 and their markers stay on the unchanged side,
while any row-1 markers are wholly in the patch. These choices
can be made in the finite models and transported, with arbitrarily
small outer balls on the central tethers if needed.

Redraw only patches containing a selected sphere. Their truncated
models, the subsets of selected spheres, and the choices of
unchanged sites or either marker on the patch side give finitely
many possibilities at fixed \(L\). Cutting and capping gives
three-spheres with balls removed. The holes carry specified
boundary data. Treat each marker ball as an extra hole. It is
important that the original inward interfaces come with an
equator, upper and lower disks and an ordered set of strand ends.
Transport the model respecting these data. Two boundary
identifications agreeing on these data differ, after the cyclic
labels are aligned, by isotopy relative to the ends. Isotope first
on the intervals between successive ends, then on the two disks
relative to their common boundary. Thus varying the rest of the
knot cannot introduce a braid of unbounded cost on these spheres.

For each fixed marked piece choose a sphere drawing with holes
as follows. Identify the missing balls with small round balls
at distinct points of the equator in the suspension model of
\(S^3\). Correct boundary parametrizations in disjoint collars
using isotopy of orientation-preserving sphere maps, allowing
the strands to move with the corrections. These corrections
are per fixed model. Extend the strands radially to the centers
in the equator. Perturb the original exterior strands off the
suspension points and the projection fibers through the centers,
keeping the radii fixed. Disjointness is possible by dimension
and leaves a positive projected distance from the centers by
compactness. Shrinking the balls now adds only product collars
with the exposed radial segments. For sufficiently small new
radii the projected holes contain no exterior strands. Project
generically relative to the radial ends, retaining the marked
equators. The empty height space over the holes allows the usual
vertical boundary collars. Fill marker holes by the corresponding
standard boxes with their specified markings.

The remaining interface spheres in each capped three-sphere are
disjoint and separating. Its dual graph is a tree, so gluing
the punctured projection spheres gives a sphere. The matching
equatorial markings glue without crossings and with the intended
three-dimensional identifications. Unchanged regions keep their
old diagrams. Each changed patch contributes at most a fixed
finite additional cost, and at most \(u\) patches change. This
proves (A). No control of the cost of cutting at an arbitrary
splitting sphere is needed.

## Access to one large prime per block

Put \(H=\lfloor\sqrt{\log N}\rfloor\) after fixing \(L\). For
large \(N\), every prime of crossing number exceeding \(H\) in
\(J'\) must be a converted part. The finitely many unconverted
models and small visible pieces have bounded prime constituents.
Lackenby's inequality
\(\sum c(P_i)\le152c(J')\) gives \(t=O(N/H)\) large occurrences.
In any tree with \(t_i>0\) distinguished vertices, cut off one
leaf of their minimal spanning subtree at a time, using \(t_i-1\)
edges to separate them into blocks containing one each. By (A)
the total cost of all blocks, including those with only small
primes, is bounded by an integer
\[
 b_N=\left\lceil N(1+D/\sqrt L)+D_L N/H\right\rceil .          \tag{B}
\]

In each large block take a short directed tether between adjacent
ends just inside a displayed marker box. Its site ball is inside
that box. In the capped distinguished prime it is nonperipheral.
Push it to the seam via the product collar. In the abelianization
of the order-two four-point sphere group the four meridians
are the four basis vectors modulo their sum over \(\mathbb F_2\),
so any two are distinct. The pillow group injects into the
order-two knot orbifold group by the seam argument. If the tether
were peripheral, transporting the meridians along it would identify
them, since a path in the boundary torus transports the meridian
to the same meridian. This is impossible even after imposing
branch order two.

In the tree of a large block the unselected spheres adjacent to
the distinguished vertex detach all other branches. Those branch
balls are disjoint from the chosen site ball. After opening the
site, they lie inside the open box. Consequently they can be
capped off either before forming a row or after joining and
closing it, giving the same row on the distinguished primes.
In particular the drawing retains the small summands throughout,
and the final knot is the capped prime row in connected sum
with all those summands and all separate small-only diagrams.

IV defines letters with a minimum drawing. To justify its use
here, apply the proof of IV §2 to the *capped* boxes. They are
prime knot pairs cut at two caps with a directed nonperipheral
connector. A topological box admits a diagram with these caps by
the relative projection argument above. Both strings run across
the box since capping produces a knot. IV's orientation-preserving
box turns and joins recover the given caps and connector on
re-cutting the row. Its visits in the composing space do not
backtrack by nonperipherality and successive distinct child tori.
The box-cover proof uses primeness and nonperipherality to rule
out a local knot, and the solid torus case uses only nontriviality
and odd determinant. For row length at least three the same
open-cover and end-marker proof therefore gives a prime with
at most \(2c(\mathrm{row})/e\) directed readings, including
repetitions. This bound counts recovered sequences of oriented
prime types as well. Minimality enters IV's supply of letters
and its drawing cost estimate. Here the sites are supplied by
the seams, and the actual cost is paid by (B) on the untrimmed
blocks plus one end marker. The required end marker can be
chosen on the capped row and used on the full drawing, because
the detached branch balls miss all joins and that marker.

## Passing to the limits

Let \(\Lambda=\limsup_N A_N^{1/N}\), finite by exponential
plane diagram counting and at least \(\lambda_{\rm p}>1\) by
IV. Along a subsequence realizing this rate, keep distinct
images under conversion, losing at most the history count above.
There are \(\exp(O(H))\) prime types through \(H\), each with
multiplicity \(O(N)\) by Lackenby. The logarithm of the number
of small multisets is at most \(\exp(O(H))O(\log N)=o(N)\).
Fix a most frequent such multiset and large count \(t\), costing
only this additional subexponential factor and a polynomial.
The retained \(M\) images satisfy
\[
   \log M\ge\log A_N-\beta(L)N-o_L(N).
\]
For large fixed \(L\) the right side grows linearly along the
subsequence. Thus \(t>0\) since the small multiset is fixed.
Their large multisets are distinct by prime decomposition.

Choose one order per image. For fixed \(N\), concatenate \(m\)
such lists into a row of \(mt\ge3\) boxes with the retained small
summands. The final cost is at most \(mb_N+C\). The determinant
and evaluations are those of the product of the \(m\) inputs.
In the tested population every factor has determinant one by
multiplicativity and positivity. IV allows the individual
evaluations to vary. The known small multiset repeated \(m\)
times can be canceled by prime decomposition even if the row
prime itself coincides with one of those factors. The remaining
prime costs at most \(152(mb_N+C)\) by Lackenby on the full
output. Its \(O(mb_N+C)\) readings recover the word by grouping
in consecutive runs of length \(t\). Hence
\[
     A_{mb_N+C}\ \ge\ M^m/O(mb_N+C).
\]
For \(m=\lfloor(X-C)/b_N\rfloor\) monotonicity of cumulative
counts gives \(\liminf_X X^{-1}\log A_X\ge b_N^{-1}\log M\).
Let \(N\) grow along the subsequence at fixed \(L\), obtaining
the lower bound \((\log\Lambda-\beta(L))/(1+D/\sqrt L)\).
Then let \(L\) grow to prove the limit.

For the second claim skip conversions of all parts whose underlying
knots are trivial. With at most \(r\) original primes, at most \(r\)
parts have nontrivial underlying knot, including isolated small
visible pieces, by additivity of prime multiplicity. Separate
these vertices in each tree using at most \(r\) selected edges.
Every other attached part is now trivial as a knot. Thus (A)
already supplies individual drawings for the converted primes.
Each remaining nontrivial unconverted block is equivalent to
one of finitely many knots. Drawing its individual prime factors
at minimum cost adds at most \(C'_L\) per block by finiteness.
The result has between one and \(r\) prime occurrences with
total minimum costs at most
\[
                N(1+D/\sqrt L)+D'_L r .
\]
The same subset recovery bound applies. Fix the positive prime
count among distinct images at loss at most \(r\), choose orders
and concatenate using IV on minimum drawings of *all* their
prime occurrences. Now the output is a single prime, with
the tests satisfied on the product. Taking the word length to
infinity first at each fixed \(N\) bounds the logarithm of this
alphabet's size by the displayed cost times \(\log\lambda_{\rm p}\).
With \(r=\lfloor\delta N\rfloor\) this yields
\[
 \limsup_N N^{-1}\log A_N^{\le\lfloor\delta N\rfloor}
 \le \beta(L)+(1+D/\sqrt L+D'_L\delta)\log\lambda_{\rm p}.
\]
Take \(\delta\downarrow0\) before \(L\to\infty\). Primes supply
the matching lower bound and also the lower bound for every
integer sequence \(1\le r_N=o(N)\), whose upper bound follows
by inclusion.

If the all-type rate exceeds the prime rate, the last result
gives some \(\delta>0\) for which all but an exponentially
small fraction have more than \(\delta N\) summands. Fewer than \(\delta N/2\)
summands can have crossing number above \(304/\delta\) by
Lackenby. Thus some prime from a fixed finite set occurs
linearly often, with the choice allowed to depend on the knot.

The audit establishes no equality of the unrestricted all-type
and prime rates. In (B) deleting the small factors before counting
would require a further drawing estimate. The marker substitutions
preserve only the indicated tests and determinant, so these rate
arguments give no new prime with Jones polynomial identically one.
