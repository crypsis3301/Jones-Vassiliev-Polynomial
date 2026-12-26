# Round 25. Packing under restoration and the exponential gap

I checked the packing and counting steps of [reduction.md](reduction.md)
at digest `7121eb7ad8e68fbbc8b6dca60c41bb4c5c3248072f5575bb22e3cbf0035cea98`
against [the fixed baseline](target.md). I read the candidate and its
dependencies directly. I assume the projected counting theorem with
\(\delta\) independent of \(H\), and the [filler property](shield.md).
I use the localized cuts and redrawing of [composite.md](composite.md),
equations (2)–(5), and its growth limit (1). Below I check their use
in preparation and the part of the splitting argument needed for
packing. This review does not certify the projected presentation or
the volume estimate independently.

**Verdict.** Under these hypotheses the claimed eventual strict gap
follows, even for the additive statistic \(F\) of the candidate.
The compatibility argument in its last section suffices. The same
proof gives a gap for actual packing number if the general marker
construction of III is used, by the single-ball argument below.
Neither result establishes that the unknot is the only Jones unit
or produces another prime unit.

## The two packing bounds

Take any one population \(\mathcal A\) from (1) of composite.md, all
oriented nontrivial types or the determinant-one types with a fixed
list of tests as in IV, including the empty list. Fix an eligible
ideal \(\mathfrak m=(p,\widetilde g)\) of [V](../jones-moment-23/exponential-gap.tex)
and the **same** two markers of [III, §5](../jones-moment-21/fixed-fields.tex)
for preparation, the end of the row and charging. Write \(d=\deg g\).
Count disjoint closed marker balls up to orientation-preserving
equivalence of each model ball, forgetting its markings and string
orientations. Let \(m(A)\) be the maximum for a knot \(A\).
By III, §6.1 and the span estimate of [IV, §2.3](../jones-moment-22/order.tex),
\[
           m(A)\le \nu(A)\le c(A)/d .
\]
Indeed the simultaneous bracket expansion gives divisibility by
\(\mathfrak m^m\), even after arbitrary changes of boundary marking.
Reduction modulo \(p\) gives divisibility by \(g^m\), with nonzero
reduction since \(V_A(1)=1\). Define \(F\) by adding
\(\max(m(P),\mathbf 1_{\nu(P)>0})\) over prime occurrences \(P\) of
\(A\), using zero on the unknot. Superadditivity of \(\nu\) suffices
for \(F(A)\le\nu(A)\).

### Splitting with balls present

To prove \(m(A)\le F(A)\) fix a packing. Split along spheres meeting
the knot twice and missing the closed balls. Cap with trivial
one-string balls. Require each final part to have positive weight,
the sum of the number of markers and the number of prime occurrences
of its capped knot. Both counts are additive for these splits, so a
system of maximum size exists. A further positive split of a capped
part could be lifted by shrinking its capping balls about interior
points of their trivial strings off the new sphere, then pulling back
the sphere. The shrinkings use disjoint collars missing the marker
balls. Hence the capped parts admit no further such split.

Every part with a marker has nontrivial knot by III. For a part
with \(s\ge 2\) markers remove their interiors and give the strands
order two. A sphere missing the knot has an empty side, since each
removed ball meets the knot. A sphere meeting it twice has a trivial
one-string side with no removed ball by maximality. As in
[I, §§6.1–6.2](../prime-jones-distribution/prime-jones-distribution.tex),
these are the spherical tests for irreducibility. The connected
manifold double cover excludes bad suborbifolds and is irreducible.
It has \(s\) boundary tori. A compressible one would make this cover
a solid torus by irreducibility, impossible. Gluing the irreducible
marker covers along their injective tori gives an irreducible closed
cover. This argument includes a common exterior \(T^2\times I\).
A connected sum of two nontrivial knots would give a sum of two
nontrivial double covers by the branched covering theorem used in I.
Thus this part is prime and contributes at least \(s\) to \(F\). For \(s=1\),
the product of the Jones polynomials of its primes vanishes in the
residue field. At least one prime therefore contributes to \(F\).
Adding proves the bound. No uniqueness of the system was used.

### Alignment and restoration

Suppose \(P\) is a prime obtained from any capped knot \(A\), possibly
trivial or composite, by inserting \(u\ge1\) marker balls which are
terminal pieces of the intrinsic minimal toric splitting. I obtain
\[
                 F(P)\le F(A)+\max(u,2).                         \tag{8}
\]
The case \(m(P)\le2\) is immediate. Otherwise fix a maximizing packing.
By [V, proof of Corollary 10](../jones-moment-23/geometric.tex),
its lifted boundaries are incompressible and pairwise nonparallel.
Indeed no trivial one-string ball can contain a marker, by closing
to the unknot and using III. Thus the common exterior argument above
applies to the prime \(P\). Between any two lifted tori a third
bounds its marker cover. In a torus product such a torus cannot
inject on fundamental groups and be null homologous, since projection
to a factor torus would have nonzero degree.

Work downstairs to retain control of the knot. Adjoin the packing
pillows to a minimal toric splitting of the common exterior orbifold,
leaving each packing ball whole. These balls are Seifert orbifolds.
As in I, §6.3 the old cuts and seams inject after gluing. A kernel
element downstairs would lift by its trivial covering character.
There is no product between successive cuts. An old cut would be
parallel to another or to a boundary in the common exterior, a
packing ball has just one boundary, and a product between two
packing pillows occupying the common exterior is excluded by the
third boundary. The [product test of BMP, Corollary 3.13](https://mat.uab.cat/~porti/main.pdf#page=59)
therefore gives a nonparallel system. Drop cuts until the system is
minimal among subfamilies giving Seifert or atoroidal components.
By [BMP, Theorem 3.3](https://mat.uab.es/~porti/main.pdf#page=52)
and the ambient isotopy extension of I, §6.4, carry the canonical
system with its inserted balls to this subfamily. In particular
**every inserted seam misses every packing ball interior**.

Discard any packing ball with a boundary equal to an inserted seam.
This accounts for at most one per such seam, irrespective of the side
chosen. Every other packing ball meeting an inserted ball lies wholly
in its interior. This follows from connectedness and disjointness
from its seam, and also excludes balls covering the sphere together.
The torus over a strictly internal packing boundary injects in the
inserted cover \(W\), since it injects in the closed cover. It must be
parallel to \(\partial W\). Indeed [the vertical or horizontal theorem](https://pi.math.cornell.edu/~hatcher/3M/3Mfds.pdf#page=21)
applies if it is essential. A closed horizontal surface cannot cover
the base disk with boundary. A vertical torus encloses at most one
cone and compresses, or encloses both cones and is boundary parallel.
The product from that torus toward \(\partial W\) is on the side
away from its packing ball. A second disjoint ball inside would give
an injective torus bounding its own cover in this product, impossible
by the same degree argument. A coincidence with the outer seam also
excludes such an internal torus by nonparallelism of the packing lifts.

Hence at most \(u\) balls need be discarded. Shrink away from collars
if necessary. The rest survive simultaneously in \(A\) because
restoration changes only the inserted interiors. In particular
\(m(P)-u\le m(A)\le F(A)\), proving (8). This step only uses parallelism
upstairs for a count. There is no need to descend a torus isotopy.

## Preparation from the drawing

The indecomposable tether parts used in the frame conversions and
later in charging have the same spherical tests. Take the site balls
to be sufficiently thin regular neighborhoods of the tether trees,
missing the splitting spheres. A sphere avoiding the sites and
meeting the knot twice has a trivial one-string side without sites,
since otherwise it splits the capped decorated part positively.
A sphere missing the knot and sites has an empty side by connectedness.
With at least three sites the common cover is neither a solid torus
nor a torus product. [V, §6](../jones-moment-23/end.tex) now applies
through the gluing and slope choices. Only odd determinant is needed
for the separation argument. In particular the capped underlying
knot may have been composite. Changes to the old evaluations away
from complex \(-1\) are excluded for every replacement by III, and
the determinant is preserved. At determinant one the value at complex
\(-1\) is one. Apply multiplicativity to the whole product even when
the individual factors fail some list tests.

Write \(K'\) for the sum after the frame conversions, with
\(k\le c_0N/\sqrt L\) insertions. Each converted part uses at least
four, so (8) gives \(F(K')\le F(K)+k\). Fix \(L\) and then take \(H\)
above every prime size in an unconverted bounded part. By Lackenby's
inequality as in [VI](../jones-moment-24/jones-jets.tex), at most
\(152(N+Ck)/H\) occurrences of \(K'\) exceed \(H\). The selected
cuts of (4) separate these large occurrences at total cost
\(O_L(N/H)\). On each distinguished marker box the short tether
between adjacent ends is nonperipheral on the capped prime. Otherwise
the two order-two meridians joined by it would agree, contradicting
injection of the seam pillow, where they already differ in the
abelianization. The branch spheres detaching all other factors miss
this site. Consequently the capped row is IV applied to the large
primes, and the displayed row still includes the small factors.

Add three copies of the fixed filler \(W_H\) in fixed positions,
including when there are no large occurrences. Let \(R\) be the sum
of the small occurrences and \(B=J\#R\) the displayed result. Apply
(8) to the single end insertion in the capped row. With all constants
for fixed marker data, the bounds are
\[
\begin{split}
 n_B&\le (1+\epsilon)N+C_H,\qquad
       \epsilon=D_0/\sqrt L+D_L/H,\\
 F(B)&\le F(K)+k+3F(W_H)+2 .
\end{split}                                                       \tag{9}
\]
Here \(n_B\) counts the actual drawing and \(D_0,c_0\) are independent
of \(L,H\). The second estimate uses additivity for the unchanged
multiset \(R\). Its multiplicities contribute no new error.

Choose the filler volume above the finite maximum for primes through
\(H\), as well as any threshold in the projected theorem. Then \(J\)
is the unique prime of \(B\) beyond \(H\). Its row has at most
\(2c(J)/d=O_H(N)\) readings by IV and \(c(J)\le152n_B\).
The reading proof uses only the directed nonperipheral visits,
and deletion of the prescribed fillers determines the large
multiset. Along with \(R\) this determines \(K'\). For each \(K'\),
index its occurrences and take its \(q_0\) terminal marker pieces,
with \(d q_0\le c(K')\le N+Ck\) by simultaneous divisibility.
Every original \(K\) is obtained by restoring some subset of at most
\(c_0N/\sqrt L\) of these pieces, by I, §6.4. The binomial sum in an
ambient set of \(\lceil(1+Cc_0/\sqrt L)N/d\rceil\) positions gives
total multiplicity for \(K\mapsto B\) bounded by
\[
      \exp(\beta(L)N+o_{L,H}(N)),\qquad
      \beta(L)=O((1+\log L)/\sqrt L).
\]
The extra polynomial for fixed \(H\) is harmless. This uses no
minimum diagram of a capped large factor and no crossing monotonicity.

## Charging and rates

Let \(\Lambda\) be the growth limit of the chosen population,
\(\ell=\log\Lambda>0\), \(C\) the fixed marker crossing cost and
\(x=(2\Lambda)^{-C}/2\). Select one drawing for each distinct
prepared \(B\). For \(e^{-\ell}/2\le y<e^{-\ell}\), I get
\[
   \sum_B y^{n_B} 2^{-F(B)}W_B^*(x)
           \le \sum_{T\in\mathcal A}y^{c(T)}=:S(y)<\infty .       \tag{10}
\]
Take one representative per record of size \(j\ge3\). All its tethers
are in the one marked part by the projected hypothesis. Replace there
using V as above. This makes one prime occurrence, and all other parts
are unchanged. The output \(T\) belongs to the population, and
\(c(T)\le n_B+Cj\) by working directly in the diagram.

For fixed \(T\), label all prime occurrences and count the \(q\)
terminal marker pieces over them. A valid choice of \(j\) inserted
pieces occurs entirely within one occurrence. The homology kernels
and simultaneous affine extensions of I, §6.4 recover the entire
oriented decorated part with its unordered tethers, even if restoration
makes it composite. Combining with the other occurrences gives \(B\).
Thus at most one input record uses a specified subset, even with
repeated prime types. The \(q-j\) unchosen balls persist, using collar
shrinkings and connected sums away from these balls. In particular
\(q-j\le F(B)\). Each record therefore costs at most
\[
 y^{n_B} 2^{-F(B)} x^j
 \le y^{n_B+Cj}2^{-F(B)-j}
 \le y^{c(T)}2^{-q}.
\]
All sizes together use at most \(2^q\) subsets. The right series of
(10) converges by the growth limit and strict inequality for \(y\).

Here is one direct choice of margins. Take \(\eta=\ell/4\), and
decrease the projected \(\delta\) if needed to \(0<\delta\le
\min(1,\ell/4)\). Put \(s=\delta/32\), \(\tau=s/\log 2\).
Choose \(L\) and then \(H\) large enough that
\[
 \beta(L)<s,\qquad c_0\log(2)/\sqrt L<s,\qquad \epsilon\ell<s.
\]
This order uses the uniformity in \(H\). Fix all fillers and put
\(y=\exp(-\ell-s)\). Start only with types through \(N\) having
\(F(K)<\tau N\). Distinct prepared images with \(n_B\le N/2\)
number at most \(\exp(\ell N/2+o(N))\). The remaining images with
\(\log W_B(x)\le\delta n_B\) number at most
\(\exp((1+\epsilon)\eta N+o_{L,H}(N))\) after summing over drawings'
crossing counts. Both rates are at most \(\ell/2\) in logarithms.
For all other images the omitted terms of sizes zero to two cost
\(O(n_B^2)\) by V, so \(W_B^*(x)\ge e^{\delta N/2}/2\) eventually.
By (9) each of these terms of (10) has logarithm at least
\[
  \big[-(\ell+s)(1+\epsilon)-2s+16s\big]N-O_H(1)
              \ \ge\ (-\ell+11s)N-O_H(1).
\]
Use (10), then the preparation multiplicity and \(A_N=e^{\ell N+o(N)}\).
For all sufficiently large \(N\),
\[
 \#\{K\in\mathcal A:c(K)\le N,\ F(K)<\tau N\}
                  \le A_N e^{-8sN}.                               \tag{11}
\]
The valuation claim follows by \(F\le\nu\). To get the norm claim
choose the ideal in V, §6 from a prime \(r>\max(D,6)\), where \(D\)
is the common even test period. At a primitive \(r\)-th root the
Jones polynomial cannot vanish because \(V_K(1)=1\). The index
calculation there gives \(2^{\nu(K)}\le\|V_K\|_1^{r-1}\) on all
knots. Thus \(a=\tau\log(2)/(r-1)\) works in the small norm estimate.
This applies to all nontrivial Jones units including composite powers.

## Stronger variant for the general markers of III

Choose the general pair of III, §5, omitting the optional smaller
pairs. The cone orders there are \(P_0,q\) with \(P_0\) divisible
by the even test period \(D\). In the infinite cyclic homology
of either marker cover a regular fiber represents \(P_0q\) times
a generator, up to sign, by III's calculation before the boundary
reparametrizations.

Return to a capped indecomposable part with **one** marker. Its
common exterior cover is still irreducible by the same sphere tests.
If the boundary injects, gluing again proves primeness. Otherwise
the exterior cover is a solid torus. Filling the marker cover along
the regular fiber would give first homology of order \(P_0q\), even,
impossible for the double cover of a knot. Along every other slope
the Seifert fibration extends over the filling solid torus, the core
having multiplicity the distance to the fiber. The closed manifold
is irreducible by [Hatcher, Proposition 1.12](https://pi.math.cornell.edu/~hatcher/3M/3M.pdf#page=19),
since all three exceptions have nonzero mod-two first homology.
Thus even this part is prime. At determinant one the same proof
works for either small pair since the fiber filling has order \(>1\).

Consequently \(m(A)=\sum_{P\mid A}m(P)\), with occurrences counted.
The upper bound follows by splitting the packing and the lower by
taking connected sums away from maximizing systems. Replace \(F\)
throughout (8)–(11) by this actual maximum. This proves linear
abundance of disjoint marker balls outside an exponentially small
fraction in every population under the same hypotheses. A single
marker in a prime need not have incompressible boundary, so this
variant alone gives no corresponding linear count of incompressible
tori in the whole double cover.
