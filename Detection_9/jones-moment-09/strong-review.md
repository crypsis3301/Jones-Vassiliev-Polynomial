# Review of arbitrary marked cuts and an explicit two-twist bound

I checked [strong.md](strong.md) and [many.md](many.md) against the [target](target.md), the [two-string argument](topology.md), and [Note 07, Theorem 9 and appendices](../../Detection_8/jones-moment-07/detours.tex) at `9886e08473f894aaa4a4941c458e15037a510631`. I read the proposed arguments before the existing [many-cut review](many-review.md). The claims hold with the marking and orientation conventions below. I use the archived insertion theorem as an input. The extra annular bound uses Gabai's classification.

## What a single test detects

Fix the marked sphere, the two-point patches and the shallow caps $H$ on them. Let $Z_k$ be the protected test with $H(Z_k)=U$. For an exterior $F$ write $R=F(Z_k)$. Unless infinitely many prime Jones units have one common reduced mod-two Khovanov rank, the following are equivalent.

1. $R$ is a knot with $V_R=1$.
2. Relative to the full boundary marking, $F$ is $H$ with local Jones units tied individually into its arcs.

There is also an unconditional equivalence
\[
 F(Z_k)=U\quad\Longleftrightarrow\quad F\simeq H\ \text{relative to the marked boundary}.
\]
In particular, if $F$ differs from the designated tangle and the polynomial test succeeds, $R$ itself is a nontrivial Jones unit. If $F$ differs even after allowing local knots, the fixed-rank proliferation conclusion follows. For $k=1$ these assertions reduce to closing a single arc.

Here is the check of necessity. The identity and crossing closures in the archived theorem concern the excised initial letter. The sequence producing infinitely many primes varies the *other* two twist boxes. In the initial box the outside strands pair within the upper and lower rows, by the terminal matching $(1,4)(3,5)(6,7)(8,10)(9,12)(11,2)$ below the pure braid. Reversing the short lower strand changes no outside writhe, since all pairwise crossing sums in that braid vanish and the last four letters miss 6 and 7. The normalized eigenvalues at the initial letter are therefore $1,-A^4$ for each parity. With $q=-A^4$ the two initial evaluations give
\[
 V_{J_n}-1=(1+q+\cdots+q^{n-1})(V_{J_1}-1)
\]
for positive $n$, with multiplier $(q^n-1)/(q-1)$ for every integer $n$. Note 07 gives $V_{J_1}\ne1$ and determinant one. The congruence $V(-1)\equiv1\bmod 4$ follows by Taylor expansion at one. Consequently $V_{J_1}(-1)=1$ and every twist has determinant one. In the knot exterior upstairs, the slopes are $\mu+n(a\mu\pm\lambda)$, so $|1+na|=1$ for all $n$ forces $a=0$. This exhausts the determinant-one slopes. Rational tangle classification now singles out the marked cap as the unique rational unit filling, including the separating curve's full isotopy class.

If a small probe has a nonrational complement after stripping local knots, Note 07 supplies the exceptional prime family. Otherwise each probe admits an outside separating disk. Restoring local knots in small strand neighborhoods misses such a disk. Every outside separating disk has the prescribed boundary class by the rational closure calculation and Jones multiplicativity. In the unknot case, an essential complementary side is already impossible by injection of the four-punctured sphere group into the unknot group.

The disk argument uses two successive minima. First restrict to the small balls selected on unfinished spheres. Replace along innermost empty sphere disks. Every surviving loop cuts two endpoints off a small sphere by parity. An innermost loop on the moving disk gives an outside disk by essentiality. If no loop survived, the original disk works. Move its boundary to the corresponding rim, avoiding the others. Second, minimize against the growing regions' boundary spheres while missing the active rims. An unpunctured replacement disk contains no active rim, since each active rim has punctures on both sides. A surviving innermost loop thus separates whole patches, allowing a push across an empty annulus if it lies inside one patch. Parity here can be computed using the closed mod-two cycle made from a moving subdisk and a sphere disk, even if they meet elsewhere. A completed sphere admits no surviving loop. The boundary rim itself gives the same division when there are no intersections.

A dividing disk inside a growing region would separate a punctured ball and disconnect the cycle made of the original strands joined across the patches. Thus each division is exterior. This is the only use of the internal strands in the division step. It proves the assertion for arbitrary $G(X)$, since adding the little probes preserves the cap closure and the endpoint pairing. With one slot each division cuts a complementary ball into two balls. At termination each ball contains exactly one arc at one original patch. In a ball an arc with these ends can be drawn as the shallow cap with the entire knotting confined to a subball, by shrinking the part away from endpoint collars. This can be done relative to the whole boundary in each ball. Capping recovers the individual summands, which have polynomial one, and are all trivial for an unknot output. Conversely these marked caps with local knots give the connected sum directly.

**The exceptional rank can be localized.** In case of a successful unit test without splitting, some probe has a prime complementary side after extraction. Gluing that side to $S_0$ gives a prime summand $P$ of $R$ by Note 07. The theorem at index zero identifies the common rank of its infinite family as $h(P)$. In particular
\[
 h(P)\mid h(R),\qquad h(P)\le h(R)\le4^N
\]
for any $N$-crossing diagram of the test knot. The first assertion follows by tensoring the reduced complexes at the connected-sum mark over the field, as in [Moment 06](../../Detection_7/jones-moment-06/count-review.md). The cube has $2^N$ states of at most $N+1$ circles each. Thus one needs finiteness only at divisors of the observed rank for this particular test. This refinement also applies to multiple slots.

## Quantifiers and orientations

* Each marking carries the patches and caps along with the input, also for mirrors. For a fixed labeled endpoint pairing choose $Z_k$ once before choosing any exterior. A different admissible matching can be obtained by transporting the model along the alternating cycle and exchanging labels within patches. No fixed labeled tangle realizes two different endpoint pairings at once.
* The disks and spheres give the same decomposition for every replacement with knot cap closures. After a unit test, a replacement output is a unit exactly when each new cap closure is a unit, under the splitting alternative. The closure of a new input need not have the same knot type as the test closure.
* With several slots the twice-punctured spheres have a tree as dual graph. On rejoining, orient each capped piece by its traversal in the final knot. Changing the pairings can reverse individual exterior factors. One cannot in general reuse a single arbitrarily oriented $R$ as an oriented summand for all pairings. Fixed pairings and one fixed starting direction preserve the traversals.
* A rule successful without splitting on every cut can be tested on $G(X)$ even if its exterior depends on that cut. In contrast, removing locally tied input units to deduce success on a known $Z_k$ retains the exterior from the tied test. A rule choosing the exterior afresh does not have to return that same exterior on $Z_k$. The unit identity on one unprotected cut gives no success statement for its modified cut.

## Two explicit annular diagrams suffice

Suppose the test pattern $P$ has annular bracket $\pm A^d z$ and one substitution in the same exterior has wrapping greater than one. A fixed identity valid on all the marked cuts of one unit knot suffices if it specializes to this expression after locally tying that knot into the known tests and then removing it. The annular specialization at $A=-1$ gives one component and absolute winding one. The disk argument in [many.md](many.md) forces wrapping greater than one on $P$ itself. In that argument a meridian with zero or one puncture can be cleared of the small essential balls and two-ended auxiliary balls. The remaining loops miss patches, so their innermost divisions have even puncture count and hence zero. The same connected-cycle argument puts the handles outside the large balls for $G(X)$ as well.

Let $P_m$ be the embedding on the unknot after $m$ full disk twists. **Any two distinct indices include a nontrivial Jones unit.** All $P_m$ are units by the twist action on $z$ and normalization. Suppose $P_i$ is unknotted, and let $a_i$ be its unknotted axis in the twisted presentation. The solid torus $E(P_i)$ contains $a_i$ with absolute winding $|\operatorname{lk}(a_i,P_i)|=1$. It is not a core, since the pair would then be Hopf and $P_i$ would have wrapping one in $E(a_i)$. Disk twisting preserves geometric wrapping. Nonzero linking also excludes a ball-contained axis.

A second unknot $P_j$ gives a nonmeridional surgery on $a_i$ inside $E(P_i)$ yielding the solid torus $E(P_j)$. In axis coordinates the filling slope is $\mu_{a_i}\pm(j-i)\lambda_{a_i}$, distinct from the meridian. By [Gabai's solid-torus surgery classification as stated by Hom, Lidman and Vafaee, p. 3746](https://msp.org/agt/2014/14-6/agt-v14-n6-p21-s.pdf#page=2), a noncore knot of nonzero winding with such a filling is a torus knot or a one-bridge braid in the solid torus. The braid description has winding $w\ge2$. A torus curve of absolute winding one is itself a core. Both possibilities contradict the properties of $a_i$.

Take indices $0,1$. For a diagram of $P$ with $D$ crossings and a seam meeting $b$ strands, a full twist costs $b(b-1)$ crossings. Thus a nontrivial unit occurs at minimum crossing number at most
\[
 N=D+b(b-1)\le D^2+2D
\]
when the seam is chosen as follows. Regard the diagram as a connected plane graph on the sphere with the hole and infinity marked in complementary faces. For $D>0$ it has $D+2$ faces by Euler's formula. A shortest dual path between the marked faces crosses at most $D+1$ edges and gives an embedded seam after smoothing inside the faces. The case $D=0$ cannot have proper wrapping. By [Lackenby's crossing inequality as used in Moment 03](../../Detection_7/jones-moment-03/amplify.md), some nontrivial prime unit then has crossing number at most $152N$. This does not require crossing additivity.

These estimates depend on a diagram of the successful exterior and tests. They give no universal bound from the genus of a cap closure alone. Proper wrapping is essential, since the core satisfies the annular identity and all its twists are unknots. The existence of a successful proper exterior from an arbitrary single Jones unit remains unresolved.
