# Round 23 · Positive simultaneous twists

Explorer, frozen project 9886e084. The target is whether every knot in
the three-sphere with normalized Jones polynomial one is the unknot.
The assignment asks for an amplification from an arbitrary hypothetical
nontrivial unit to prime units or a contradiction.

## Independent route, recorded before archive comparison

Cut the knot as a two-string tangle T whose fixed cap closure is K.
With bracket loop value d and cup-cap E in TL₂, put e = E/d and
f = 1 − e. Divide the skein class by the writhe monomial of that
closure so it has form e + x f. The cap detects only e. Try to wire
m copies together in a way that uses their **common** unknown x,
allowing cancellation of coefficients only after diagonal substitution.
This would avoid needing any second closure or higher color.

First test. If the normalized output is 1 as an identity in x, replace
every box by the same n full twists. Their cap closure is an unknot
and the normalized f eigenvalue runs through distinct monomials.
Hence this template yields infinitely many specializations with Jones
one. If they are unknots for unbounded n, can we show the original
template merely forms connected sums? The crossing circles of these
twists have **same-sign** surgery slopes 1/n. A split crossing circle
has a disjoint spanning disk which, combined with its twice punctured
disk, should isolate a connected-sum factor. For nonsplit circles try
JSJ induction. A hyperbolic end retains incompressible boundary.
A Seifert end can collapse for arbitrarily large n only if the filling
slopes meet a fiber once. Then the longitude is a fiber, and the
induced twists should propagate with positive multiplicities, preventing
cancellation. The propagation and sphere extraction require proof.

## Comparison and direct twist test

The diagonal idea overlaps [Round 16](../jones-moment-16/operation.md)
and [Round 19](../jones-moment-19/explore.md). The same-sign
determinant and linking tests are already in
[Detection 4](../../Detection_4/02a-directions.tex).
[Round 10](../jones-moment-10/composition.tex) gives a much more
general classification of compositions over all cuts. Papers
[I](../prime-jones-distribution/README.md),
[II](../jones-moment-20/README.md),
[III](../jones-moment-21/README.md),
[IV](../jones-moment-22/README.md) concern relative counts. Their
comparison populations and IV's ordered sums do not give a
unit-preserving nonsplitting reconnection.

For the specific same-handed two-string diagonal there is a direct
geometric test using only rational fillings. Assume the reduced bracket
of the exterior on identical inputs \(e+x f\) equals a fixed signed
monomial for formal \(x\). Take through pairing for the inputs,
absorbing a fixed braid into the marking if needed. At \(x=1\) the
output is a knot, and at \(x=0\) clearing \(d^m\) gives an
\((m+1)\)-component link. Indeed the absolute reduced bracket at
\(A=1\) is \(2^{c-1}\) for \(c\) components. Changing a single
through matching to the two caps changes component count by at most
one, hence each single change splits the knot. Thus the through
strands at each slot are antiparallel. After full twists the output
remains a knot with bracket a signed monomial, hence Jones one by its
value and derivative at one.

Apply the reduction and rank theorem of
[Detection 4, §2](../../Detection_4/02-filling.tex)
to the simultaneous twists. After discarding all split components
away from the knot, any nonempty nonsplit link of sites stays
nonempty and nonsplit. A longitudinal annulus makes the removed
circle a zero-framed parallel of the retained one. A splitting sphere
after removal would persist after placing that parallel in a small
collar. Also the counts add with the same sign, so no surviving
count becomes constant. The rank is one in this case. Hence the
diagonal itself gives order \(N\) distinct units through \(N\)
crossings, with a uniform bound on diagram genus. Their varying
prime factors include a line of prime units at bounded diagram
genus, by the same source's branch decomposition.

If all crossing circles split away, the augmented link is the split
union of the knot and an unlink. Here is the disk check for arbitrary
replacements. Let \(D_j\) be the disjoint twice-punctured slot disks
in the through filling. Span one crossing circle by a disk \(E'\)
missing the knot and the other circles. Put a collar on one side of
its own disk and minimize interior intersection circles with the
\(D_j\). The collar exists since both disks specify zero framing.
A loop bounding an unpunctured disk in some \(D_j\) is removable
by taking such a disk innermost there and replacing the corresponding
subdisk of \(E'\). Any innermost remaining loop on \(E'\) encloses
two punctures on \(D_j\), by sphere parity. This gives a sphere
through that subdisk and disjoint from the other slots. With no loops
use \(E'\) and its own slot disk instead. Shrink the slot to the
two punctures inside the spherical patch. After any replacement,
parallel copies on the two sides cut off the capped replacement as a
connected-sum factor. Indeed the remaining part of the intervening
spherical shell outside the slot is a ball carrying no strands, and
the two trivial closing arcs are the specified caps.

The remaining circles still split off in each trivially closed side.
To see this for a retained circle, take its spanning disk missing the
knot and the other circles, then clear its intersection loops with
the splitting sphere. Each loop separates an even number of knot
punctures on each side by parity using the subdisk of the spanning
disk. An innermost empty spherical cap therefore permits disk
replacement. The resulting disk misses the trivial closure placed
close to the sphere. Induction now gives a connected sum of all
capped inputs and fixed knots. This proves the proposed rational
test, without any inverse assertion that a general unity line supplies
a diagonal operation.

## A conditional refinement with arbitrarily many parameters

The useful extra conclusion concerns a **single prepared cut**. For
each prescribed positive integer \(r\), prepare any tuple of marked
cuts as in Round 10, preserving every capped knot and endpoint
pairing. If any nonsplitting reconnection of these prepared cuts
gives a Jones unit, then for some constants depending on the prepared
data and reconnection there are
\[
                   \gg_r N^r
\]
distinct nontrivial prime units of minimum crossing number at most
\(N\), with one common bigraded reduced mod-two Khovanov homology
and uniform bounds on bridge number and diagram genus. Here and below
the constants and common homology may depend on \(r\) as well.
The estimates hold for every sufficiently large \(N\). The varying
prime knots need not be outputs of the original synchronized operation.

1. Under each eligible cap use a stack of three fixed probes from
   [Round 10, §§ on stacks and prescribed pieces](../jones-moment-10/composition.tex)
   and \(r\) further copies of \(S_0\) from
   [Round 07, Theorem 9](../../Detection_8/jones-moment-07/detours.tex). Each cap
   closure is unknotted, so this changes no capped input. For a
   nonsplitting exterior the disk lemma of Round 10 selects a stack
   without the prescribed exterior disk. Strip local knots from its
   opposite side. This gives an initial unit summand by span
   additivity and normalization. Freeze that stripped side and all
   other stacks. Independently change its \(r\) extra probes to
   \(S_{n_i}=S(n_i,-n_i)\), now allowing **all signed integers**.
   The pairing is unchanged. The branched cover of the stack is a
   planar product with one outer boundary and \(r+3\) leaf tori
   before attaching the leaf exteriors. The stripped side either has
   irreducible cover with incompressible boundary or fills along a
   nonfiber slope. In the latter case the remaining planar base still
   has \(r+3\) boundaries and at most one cone point. Thus the closed
   cover is irreducible and all leaf tori inject. Every resulting
   knot is nontrivial and prime by the same branched-cover argument
   as in Round 10. Changing one probe at a time preserves the stated
   homology and the Jones polynomial by Round 07.

2. The signed extension used here follows from the proof in Round 07.
   The braid pairing, overpass slides, Fox coloring and graded shift
   \(M^{a+b}\) there apply to all integers \(a,b\). The crossing
   filling has determinant one and a fixed nonunit Jones polynomial,
   hence the tangle covers \(X_n\) are still nontrivial knot exteriors.
   The two given double-parallel bracket residues \(814530,268467\)
   for \(n=0,1\) are used as the computational input of that note.
   In its Taylor argument a matrix \(I+O(z)\) has every coefficient
   of its \(n\)th power polynomial in \(n\) also for negative \(n\),
   by the truncated binomial expansion. Thus a nonconstant coefficient
   still gives finite fibers on all of \(\mathbb Z\). The recovery
   argument there gives finitely many signed indices for any one
   exterior \(X_n\). A fixed closed cover allows only finitely many
   types on one side of an incompressible torus by the last paragraph
   of that proof. Each \(X_{n_i}\) is such a side. Therefore any fixed
   prime knot occurs at only finitely many parameter tuples in
   \(\mathbb Z^r\). There is no uniformity assertion in this step.

3. These diagrams vary by \(2r\) antiparallel full-twist sites, two
   per parameter with counts \(n_i,-n_i\), as checked by the strand
   directions in Round 07. The fixed connector can be projected with
   the twist boxes in disjoint rectangles. Diagram cost is at most
   \(C+4\sum_i |n_i|\) and bridge number is bounded by using monotone
   braid boxes. Retaining a cancelling pair for a zero block keeps
   diagram genus bounded as in Detection 4. Apply its affine filling
   reduction to this signed lattice. The linear part of the reduced
   count map must have rank \(r\). Otherwise its rational kernel
   contains a nonzero integral vector, and all integral multiples of
   this vector give the same reduced counts and hence one knot type,
   contradicting step 2. Finiteness on the positive orthant alone
   would not suffice for this inference. A sum of two positive
   coordinates already has finite fibers there. Finally the rank
   theorem gives order \(R^r\) types on \(\max_i|n_i|\le R\), or
   directly use bounded multiplicity away from the finitely many
   slabs of short reduced counts. Taking \(R=\lfloor(N-C)/(4r)\rfloor\)
   proves the claim.

### A restriction on a single prime unit

The same reasoning gives a version with no assumed composition law.
Suppose a nontrivial prime Jones unit \(J\) contains \(r\) pairwise
disjoint balls carrying copies of \(S_0\), with the lift of each
boundary sphere incompressible in its double branched cover. Then
the preceding polynomial lower bound holds with **the homology of
\(J\) itself**. Indeed the branched cover is irreducible by the
equivariant sphere criterion used in Round 10. Cutting it on those
disjoint incompressible tori leaves irreducible pieces with
incompressible boundary. Replace all \(r\) pieces \(X_0\) by
the \(X_{n_i}\). This gives exactly the prime gluing of step 1
without a stack. Steps 2–3 apply unchanged. Thus if the total prime
unit count is \(o(N^r)\), no such prime unit admits that configuration.
The incompressibility requirement matters. A ball inserted under a
trivial cap may have a compressible opposite side regardless of the
ambient unit. I have no proof forcing even one incompressible copy in
an arbitrary prime unit.

This is a conditional strengthening of the one-parameter construction
in Round 10, assuming the cited local mathematical and computational
inputs. It does not use a second unit filling of the original knot.
It does require a successful nonsplitting reconnection on the prepared
cuts. **The first unsupported inference** would be that a single
nontrivial unit admits such a reconnection. The given caps recover
that knot but give precisely the splitting case. The one cap equation
on \(T\) also leaves \(x\) free and supplies no diagonal exterior.
There is no unconditional new object exclusion, prime growth estimate
or change to the relative counts of Papers I–IV from this route.

### Arithmetic status

Using [force.py](../../Detection_8/jones-moment-07/force.py)'s definitions before
its final loop, I evaluated the ordinary bracket modulo \(1000003\)
at \(A=2\) for every \(-5\le n\le5\). I inserted \(2|n|\)
copies each of \(2\,\mathrm{sgn}(n)\) and
\(-10\,\mathrm{sgn}(n)\) after the first generator of
the word for zero. All eleven residues equal \(327349\). The use of
signed words is important because Python's list multiplication by a
negative index would give no twists. My full double-parallel replay
hit a 52-second timeout. The distinct double-parallel residues in
step 2 are supported by the [archived transcript](../../Detection_8/jones-moment-07/verification.txt)
and [earlier review](../../Detection_8/jones-moment-07/force-review.md).
