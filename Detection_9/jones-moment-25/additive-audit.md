# Round 25. Additivity and restoration of arbitrary marker packings

**Verdict.** Yes. Fix a list and eligible ideal as in
[V](../jones-moment-23/exponential-gap.tex), and use the same general
pair of [III, §5](../jones-moment-21/fixed-fields.tex) throughout.
For every oriented knot \(A\) let \(m(A)\) maximize the number of
pairwise disjoint **closed** model balls. Equivalence preserves
ambient orientation and forgets boundary markings and string
orientations. There is no requirement that the balls be canonical.
For every pair of oriented knots and every prime output \(P\) of
the simultaneous terminal insertions in the proposed reduction,
\[
 m(A\#B)=m(A)+m(B),\qquad
 m(P)\le m(A)+\max\{u,2\},
\]
where \(u\ge1\) balls are inserted in \(A\) to form \(P\).
These claims hold without a determinant restriction. They justify
using \(m\) in place of \(F\) in the proof, with a change to the
one-marker argument and to the starting exceptional set.

I checked the [target](target.md) at the stated Papers I–VI baseline
and reconstructed the final variant of [pack-audit.md](pack-audit.md)
(SHA-256 prefix `21db18c477b4`) against [reduction.md](reduction.md)
(`7121eb7ad8e6`). The candidate and earlier review were supplied.
The check concerns packing, terminal compatibility and the use of
these facts in counting. The projected presentation theorem,
geometric filler and drawing estimates are separate inputs.

## Additivity

Write \(d=\deg g\) for the residue polynomial of the ideal
\(\mathfrak m=(p,\widetilde g)\). The simultaneous bracket calculation
of III, §6.1 gives \(V_A\in\mathfrak m^s\) for any such packing of
size \(s\). The reduction modulo \(p\) has value one at one, and its
Laurent span is at least \(sd\) since \(g(0)\ne0\). Thus
\(m(A)\le\nu(A)\le c(A)/d\) by [IV, §2.3](../jones-moment-22/order.tex).
The maximum exists and \(m\) vanishes on the unknot.

For the lower bound, every nonempty packing leaves a free open
interval on its knot. At an endpoint of either proper string of
any ball, follow the knot out of that ball. A short interval there
misses every other ball, by finiteness, closedness and disjointness.
When two terminal pieces initially share a pillow, first shorten
both balls in their inward product collars, cutting off only four
straight end segments in each. This preserves both model types and
opens up free intervals even if the two pieces together covered
the entire knot. Small trivial one-string neighborhoods on free
intervals allow the oriented connected sum with both packings intact.

For the upper bound start with any packing. Recursively split a
capped knot along a sphere missing all its balls and meeting its
knot twice, capping by trivial one-string pairs. Do this only if
both children have positive weight, the number of balls plus the
number of nontrivial prime occurrences. Weight is additive, so this
recursion stops. Working successively on capped knots suffices for
this bound. Each child retains all the balls on its side and the
final knots sum to the original one.

Take a final knot \(L\) with \(s\ge1\) balls. Divisibility makes
\(L\) nontrivial. In the order-two orbifold exterior of their open
interiors, a sphere meeting the strings twice has a trivial
one-string side free of balls, since otherwise the recursion could
continue. Here a capped unknot means a trivial one-string pair,
as one sees by cutting its spanning disk along the capping sphere
after eliminating interior circles. A sphere missing the strings
has an empty side by connectedness, since every ball meets \(L\).
Parity and orbifold Euler characteristic exhaust the orientable
spherical cases. The manifold double cover excludes bad suborbifolds
and is connected by the strand meridian character. It is irreducible
by [BMP, Theorem 3.23 and remark](https://mat.uab.cat/~porti/main.pdf#page=63)
applied to the common universal cover.

If every boundary torus injects, gluing the irreducible marker
covers with injective boundary gives an irreducible closed double
cover as in [I, §§6.1–6.2](../prime-jones-distribution/prime-jones-distribution.tex).
This includes a two-boundary torus product. A compression would
make the connected exterior cover a solid torus, by compressing
an inner collar level and capping the resulting sphere. This leaves
only \(s=1\) to check.

In that case the closed cover is a Dehn filling of the marker
cover \(W\). In III's general construction, \(D\) is even also for
the empty list, \(P_0\equiv0\bmod D\), and the regular fiber has
class \(f=\pm P_0q_0\) in \(H_1(W)=\mathbb Z\). Indeed the relations
\(P_0x_1=f,\ q_0 x_2=-vf\) give the primitive vector
\((q_0,-P_0 v,P_0q_0)\) since
\(\gcd(P_0,q_0)=\gcd(v,q_0)=1\). Boundary reparametrization
transports this fiber and leaves its divisibility unchanged.
Filling kills the meridian image in \(H_1(W)\), so fiber filling
would give order \(P_0q_0\), even. The double cover of a knot has
odd determinant, excluding this slope. Every remaining meridian
has positive distance from the fiber and extends the fibration
over the solid torus, with that distance the core multiplicity.
Each reducible exception in
[Hatcher, Proposition 1.12](https://pi.math.cornell.edu/~hatcher/3M/3M.pdf#page=19)
has nonzero mod-two first homology. Thus the cover is irreducible.

Any nontrivial sum for \(L\) would split this cover into two
nontrivial summands by the branched cover characterization of the
unknot used in I, §6.2. Hence each final knot carrying balls is
prime. Their counts are bounded by the respective maxima and the
prime occurrences belong to the original multiset. This proves
the upper bound. The parity check specifically uses the general
construction. The optional \(3,5\) example would have fiber order
15 and oddness alone would leave that slope undecided.

## Compatibility with the canonical terminals

The inserted balls must be terminal pieces of **one** minimal
system, as furnished simultaneously by [V, §6](../jones-moment-23/end.tex)
for conversion and by IV for the single end insertion. Suppose
\(m(P)\ge3\). In a maximizing packing the lifted boundaries are
injective, pairwise nonparallel tori by the proof of
[V, Corollary 10](../jones-moment-23/geometric.tex). The exterior
sphere test here follows from primeness because closing a trivial
one-string ball containing a marker would give the unknot with
a marker. For nonparallelism, a third torus between two others
bounds its marker cover there. A null-homologous injective torus
cannot lie in \(T^2\times I\), since projection to \(T^2\) would
have nonzero degree by its injective integral matrix on \(\pi_1\).

Downstairs split the common exterior minimally and adjoin the
packing pillows. The packing orbifolds are already Seifert by
III's involution. The old cuts inject in the exterior by
[BMP, Corollary 3.20](https://mat.uab.cat/~porti/main.pdf#page=63).
Their lifts and the boundary tori still inject after gluing by
amalgam normal form. A kernel loop downstairs would have trivial
covering character and lift to such a kernel upstairs. No adjacent
cuts bound a product piece. An old cut would be parallel in the
exterior to a boundary or another cut, and a product between
packing pillows would exhaust the connected exterior despite
its third boundary. Each packing piece has just one boundary.
Thus [BMP, Corollary 3.13](https://mat.uab.cat/~porti/main.pdf#page=59)
gives a nonparallel system. Choose an inclusion-minimal subfamily
still cutting into Seifert or atoroidal components. By
[BMP, Theorem 3.3](https://mat.uab.cat/~porti/main.pdf#page=52)
and isotopy extension in I, §6.4, move the prescribed system with
its inserted pieces to this subfamily. The packing is held fixed
as the reference configuration. Every moved seam now misses
**all packing interiors**, and meets a packing boundary only by
coincidence.

For an inserted ball, count any coincident packing boundary once,
regardless of which side the packing ball occupies. Any other
packing ball meeting the inserted ball lies strictly inside it,
by connectedness and avoidance of its seam. This also rules out
the possibility of two balls covering the sphere with overlapping
interiors and disjoint boundaries. An internal lifted torus injects
in \(W\) since it injects in the closed cover. It is parallel to
\(\partial W\). Indeed, if essential it would be vertical or
horizontal by [Hatcher, Proposition 1.12 in the expanded edition](https://pi.math.cornell.edu/~hatcher/3M/3Mfds.pdf#page=21).
A closed horizontal torus cannot cover a disk with boundary.
A vertical torus enclosing at most one cone compresses and one
enclosing both is boundary parallel.

The product between this internal torus and the seam is on the
side opposite its packing cover. Any other strictly internal
disjoint packing ball would lift inside this product, again giving
a null-homologous injective torus there. A coincident packing
boundary would instead contradict nonparallelism with the internal
torus. Thus at most one ball per inserted piece is lost. All others
survive simultaneous restoration in \(A\). This gives
\(m(P)\le m(A)+u\) when \(m(P)\ge3\), and the bound for smaller
packings follows from \(m(A)\ge0\).

## Consequence for the reduction

For the \(k\) initial insertions each converted part uses at least
four. Additivity and the bound above give \(m(K')\le m(K)+k\).
Write \(K'=G\#R\) with \(G\) the sum of the large factors. The
capped row before the end insertion is \(G\#W_H^{\#3}\), including
the case \(G\) is trivial. Thus
\[
 m(B)=m(J)+m(R)\le m(K)+k+3m(W_H)+2 .
\]
In charging, index terminal pieces over indexed prime occurrences
of the output \(T\). Each valid subset of \(j\) chosen pieces lies
in one occurrence, and the simultaneous extensions of I, §6.4
recover its decorated input. The other \(q-j\) terminals persist
after collar shortening, including the opposite side of a selected
pillow. The free-interval argument places them all in \(B\).
Hence \(q-j\le m(B)\), as required for the \(2^{-q}\) charge.

Start with \(m(K)<\tau N\) and use the displayed preparation bound
in place of the weaker estimate using \(\nu(K)\). With the other
inputs of [pack-audit.md](pack-audit.md), equations (10)–(11)
then give, for each fixed population and eligible ideal, some
\(b,\tau>0\) and all sufficiently large \(N\),
\[
 \#\{K\in\mathcal A:c(K)\le N,\ m(K)<\tau N\}\le A_N e^{-bN}.
\]
This implies the valuation estimate since \(m\le\nu\), and covers
all nontrivial Jones units including composite powers. The argument
does not establish a linear number of nonparallel incompressible
tori for arbitrary composites, since many prime occurrences could
each supply only one ball. It leaves unknot detection and the
production of further prime units open.
