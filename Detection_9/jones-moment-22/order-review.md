# Independent check of ordered recovery

I checked the version of [stack.md](stack.md) with SHA-256
5106f4eed2ede7adfbffa6185962b46a14cbdeb280a48a64c1bc0993424ec46e against
[target.md](target.md). The TeX sources of I, II and III agree with
their manifests. The new order and diagram assertions hold, including
for oriented noninvertible prime summands. The following argument
replaces the based product calculation and the tentative alternative
using disjoint interval balls. It also gives a direct test for local
knots in the stack.

## Statement

For each oriented nontrivial prime type choose a minimum diagram and
a planar nonperipheral tether site. More generally the letter may
record a **directed** choice of such a tether, modulo homotopy of the
truncated path with ends free on the peripheral torus and oriented
knot-pair homeomorphisms. Use one realization of each such letter.
Given a word of length \(l\ge 2\), one can display the oriented sum
and a single site in a diagram with \(\sum_i c(K_i)\) crossings. The
oriented knot pair with the site tether, forgotten down to the
unoriented free-end homotopy class, determines the word up to reversal
with all tether directions simultaneously reversed. The orientations
of the prime knots are retained. This holds for any choice of
alphabet in the candidate.

## Geometry of the word

II §2 supplies sites. The relative generators together with the
peripheral group generate the knot group. If all were peripheral the
group would be abelian, impossible already because the peripheral
\(\mathbb Z^2\) injects for a nontrivial knot and the abelianization
is cyclic. The displacement preserves the needed homotopy class.

Remove each site disk on its projection sphere. Place the remaining
disk in a rectangle by an orientation-preserving change of coordinates
on the sphere, taking the initial cap of the directed tether to the
left and the other to the right. Each side has two adjacent ends.
Neither strand can return to the same side, since then the two caps
would close two components. There is one incoming and one outgoing
end on each side. There is no requirement on the top right end once
the top left is fixed. Proceed from left to right, at each new joint
using the box in its given position or turning it through \(\pi\)
about the horizontal axis in the projection plane. The latter
interchanges top and bottom at both sides and switches height,
preserving ambient orientation, the transported knot orientation,
and left and right cap identities. The map extends across the two
caps and their connector. Thus both junctions at each interface
are compatible without any crossing. The two outside caps close
one oriented knot. A directed connector \(a\) from left cap to right
cap in the complementary disk is a single site. A planar marking
of this disk realizes I's replacement after turning the matching.
No simultaneous prescription of the two top end directions is used.

To make the decomposition literal, take a band \(S^2\times I\) in
\(S^3\) between two balls, and use its equatorial cylinder
\(S^1\times I\) together with the end disks as projection sphere.
The interval coordinate is the horizontal coordinate of the row.
Put the row near angle zero, with diagram heights in a normal
collar, and the returning outside part of the connector near the
opposite angle. Bend its ends around the row ends. Every joint
level sphere meets the knot twice and \(a\) once. Cutting at the
levels and capping each new sphere by a trivial one-string ball
gives exactly the corresponding oriented letter knot in each slab.
Indeed the projected capping disk joins the two nearby points by
a short cap. Continue the cut connector from the opposite angle in
this disk to the cap midpoint, disjoint from the cap elsewhere.
In the sphere complementary to that letter's rectangle this
recovers two disjoint caps and their planar connector. Their union
is the original planar tree up to isotopy relative to its four
outer ends, as follows by cutting the disk along the caps and then
the connector. This also applies to an end slab with one old cap.

## Seeing the actual child tori

In the sum exterior \(X\), the joint spheres become annuli \(A_j\)
with meridional ends on \(T=\partial X\). Take a thin regular
neighborhood \(C\) of \(T\cup\bigcup_j A_j\). It has a circle
fibration extending the meridian circles on \(T\). The two positive
meridians at either end of an annulus agree along it, since they
are homologous up to sign there and both give \(+1\) in \(H_1(X)\).
Thus the circle direction extends coherently. More explicitly, in
a collar of \(T\) use the meridional circle product and along each
annulus use its circle product times a normal interval. The two
boundary parametrizations agree up to circle isotopy and can be
matched. The base is an annulus with \(l-1\) bands attached on its
inner boundary. Following the knot traverses the joints in order
and then in reverse, independently of the permutations within
boxes. The attaching pairs are nested. The oriented bands can
therefore be drawn disjointly in the inner disk. The base is a
disk with \(l\) holes and the oriented circle bundle is trivial.

Each component \(X_i\) outside \(C\) is a copy of the whole exterior
of \(K_i\). Before trimming the collars it is the exterior of the
strands in that slab. To get the letter exterior one merely adds
the exterior of a trivial arc at every cut end. Such an exterior
is an annulus times an interval, attached along the annulus on
the cutting sphere. This is just a boundary collar, also when
two are added. Hence there is one inner torus \(T_i\) for each
slab. A fiber on it is the positive meridian of \(K_i\), as can be
seen on the uncut strand tubes. The portion of \(a\) in \(X_i\)
has precisely the free-end homotopy class of the chosen tether.
The extensions to the new cap midpoints, truncated off the knot,
are paths in the added collars and can be pushed to the boundary.
The original cuts and the collars can be taken so thin that this
portion is one segment per slab and all intervening segments lie
in \(C\).

These are precisely the tori incident to the root of the JSJ
tree. This is the key-chain gluing of [Budney, Proposition 4.17,
Theorem 4.18 and Corollary 4.19](https://arxiv.org/pdf/math/0506523#page=19).
One can also see minimality by adjoining the JSJ systems within
the \(X_i\). The new tori inject on both sides, and the composing
piece has at least three boundary tori. A prime child has no
composing root. At a cable or torus-knot root the fiber on the
knot boundary is nonmeridional, excluding a Seifert merger.
Consequently the partial splitting with the whole \(X_i\) retained
is intrinsic up to isotopy. This reasoning applies equally to
any prime decomposition made by two-point spheres. In the latter
case the paired ends on the knot are noninterlacing because every
sphere separates and the other spheres are disjoint.

## Reading the path, including its signs

Use the dual tree in the universal cover for just those root tori.
A lift of the truncated \(a\) starts and ends in lifts of \(C\).
The unique geodesic between these vertices is invariant under
homotopy with endpoints on \(T\), up to changing the lift by a deck
transformation. Indeed a moving endpoint stays in the same lift
of \(C\). Thus the path needs no preferred longitude basing or
framing. Aligning two JSJ systems by isotopy may move the tether
but preserves this invariant.

The actual lifted walk makes one excursion through each child
in succession. At a lift of \(X_i\) it enters and exits by distinct
boundary planes. Otherwise the segment could be homotoped into
that plane within the simply connected lifted child, contradicting
nonperipherality. At a lift of \(C\) two consecutive child edges
project to different tori, even when the prime labels coincide.
There is no backtracking, so this is already the geodesic.
Projecting it to the star records all \(l\) visits in order.
Moreover the ordered pair of boundary planes at a child, modulo
the child's deck group, gives its directed double coset
\(P_i x_i P_i\), where \(P_i=\pi_1(T_i)\). This follows by
translating the entering plane to a fixed one and using its
stabilizer \(P_i\). It records exactly the directed path class
with endpoints free on \(T_i\).

An oriented pair map fixes the sign of the outer meridian. This
specifies the generator of the center of \(\pi_1(C)\), since the
other factor is free of rank \(l\ge2\). Its sign therefore agrees
on all corresponding child tori. Filling each child meridian
extends the child map to an oriented sphere map carrying the
oriented knot to its counterpart. In particular the sign is forced
by linking number \(+1\) with that meridian. The restrictions
identify the directed turns as well. Permutations of children
under the map identify the labels at corresponding positions of
the geodesic. Neither permutations nor twists in the root permit
any further rearrangement of the word. Reversing the direction
of \(a\) reverses every turn and the order together.

## Local knots and insertion

Here is a second proof of the common exterior assertion, independent
of the row calculation in the branched cover. If a sphere in the
stack cuts off a knotted one-string ball \(B\) on the side missing
the site, the other side contains \(a\). Should this other arc be
trivial, \(a\) would be peripheral, contradicting the geodesic.
Otherwise refine this decomposition to prime factors on both
sides, leaving the given sphere in place. Both capped knots are
nontrivial. If a cap closure were unknotted, a spanning disk in
general position with the cutting sphere would have one intersection
arc and possibly circles. Remove circles by surgery on innermost
disks of the sphere disjoint from the intersection arc, retaining
the component with the original boundary. The remaining arc would
cut off a disk exhibiting the original string as boundary parallel.
To refine the decomposition, cap each side,
take prime decomposition spheres, and arrange them off the added
trivial cap ball. The cap ball can be carried to a tiny ball on a
strand away from the spheres by an ambient isotopy preserving the
knot setwise, using the product model of a trivial one-string ball
to shrink it and then sliding along the strand. Pull the spheres
back. The root tori from this refined system include at least one
child lying wholly in \(B\). The actual tether avoids it, so even
the reduced path avoids it, contrary to the intrinsic visit to
every child. Hence no such local knot exists.

The sphere test in I §6.1 now gives irreducibility of the stack
orbifold and then its manifold cover \(Y\) by the same covering
theorem. If the sole boundary torus compressed, \(Y\) would be a
solid torus. Cap filling would give a genus-one splitting of
\(\Sigma_2(K_1\#\cdots\#K_l)\). Its first homology is finite, so
the result would be \(S^3\) or a lens space, irreducible by
[Hatcher, Proposition 1.6 and its corollary](https://pi.math.cornell.edu/~hatcher/3M/3M.pdf#page=10).
But the lifted first decomposing sphere separates the covers of
two nontrivial knots with a ball removed from each. Neither side
is a ball by the Smith consequence used in I §6.1. This proves
boundary incompressibility without distinguishing the individual
rational letters.

I §§6.2–6.4 and III §§5–6 then apply with this common exterior.
The Mayer–Vietoris identification preserves the old first homology
even for arbitrary determinant. The separation arguments in I §6.3
use only vanishing of mod-two first homology, valid for any knot
cover. The inserted terminal piece determines the restoring
meridian and its core connector as in I §6.4. Selecting it among
all qualifying pieces costs \(O(n)\) choices for an output of
crossing number at most \(n\), by III's ideal divisibility and
the nonzero reduction of \(V\) at \(1\). All positions together
therefore cost just the single marker allowance and at most twice
that number of choices. This verifies the input needed for the
critical series argument. It alone gives no conclusion about the
equal-budget ratio \(U_N/P_N\).
