# Simplicial volume of all the cyclic branched covers

Starting with [the Note 17 target](target.md) at 9886e084 plus Notes 08–16, I take as input the [double-cover conclusion](topreview.md) that every nontrivial prime ordinary Jones unit has a hyperbolic piece in its double branched cover. The argument below is a separate deduction. It uses no other restriction on the knot from the Jones polynomial.

Write $E(J)$ for the compact exterior, $\Sigma_n(J)$ for the cyclic branched cover of the three-sphere, $\|\cdot\|$ for real simplicial volume relative to the boundary when present, and $v_3$ for the regular ideal tetrahedron volume. A closed hyperbolic manifold counts as one hyperbolic piece.

**Proposition.** Let $K$ have $s$ nontrivial prime factors with multiplicity. Suppose each prime factor $J$ satisfies $\|\Sigma_2(J)\|>0$. For every integer $n\ge2$,
\[
 \boxed{\quad \frac{0.9427}{3v_3}\,s
       \ \le\ \frac{\|\Sigma_n(K)\|}{n}
       \ \le\ \|E(K)\| .\quad}
\]
Thus this holds for every $K$ with $V_K=1$. For $n\ge7$ there is also the uniform estimate
\[
 \left(1-\frac{4\pi^2}{n^2}\right)^{3/2}\|E(K)\|
 \ \le\ \frac{\|\Sigma_n(K)\|}{n}\ \le\ \|E(K)\|,
\]
valid for arbitrary knots. In particular the normalized volumes converge to the exterior volume, with relative error $O(n^{-2})$ whenever the latter is positive.

## Volume conventions and the exterior

The norm of a closed orientable three-manifold is the total volume of its hyperbolic pieces divided by $v_3$, additive over connected sums. See [Bessières–Besson–Boileau–Maillot–Porti, §13.2, Theorem 13.2.3 and Corollary 13.2.4](https://www.math.u-bordeaux.fr/~labessie/book.pdf#page=198). For exteriors, including additivity under connected sum of knots, see [Sakuma, §8.4, Theorem 8.3 and preceding discussion](https://arxiv.org/pdf/2002.00564#page=53). Seifert pieces have zero norm. Gluing along boundary tori is subadditive, with equality for incompressible gluings. In particular Dehn filling cannot increase the norm, even though the added solid torus has compressible boundary. See [Bucher et al., Theorem 3 and Corollary 4](https://people.math.ethz.ch/~iozzi/BBFIPP_revised1021.pdf#page=4).

A degree $d$ map of pairs gives $\|X\|\ge |d|\|Y\|$ by pushing forward fundamental cycles. For an unbranched finite cover equality follows by summing all lifts of each simplex. The cyclic exterior cover $E_n(J)$, classified by linking number modulo $n$, has one boundary torus. Filling along the lifted $n$th meridian gives $\Sigma_n(J)$, so
\[
 \|\Sigma_n(J)\|\le \|E_n(J)\|=n\|E(J)\|.
\]
In particular $\|\Sigma_2(J)\|>0$ forces $\|E(J)\|>0$.

## Odd prime degrees

Let $J$ be prime with $\|\Sigma_2(J)\|>0$ and $p$ an odd prime. The exterior already has a hyperbolic piece. Thus $J$ is hyperbolic or a prime satellite. In the hyperbolic case [Sakuma, Theorem 4.9](https://arxiv.org/pdf/2002.00564#page=30) gives a hyperbolic cover with isometric deck action, apart from the figure-eight knot at $p=3$. Its double cover is a lens space by [Cooper–Hodgson–Kerckhoff, Example 2.33](https://web.math.ucsb.edu/~cooper/37.pdf#page=44), so the hypothesis excludes that exception.

For a prime satellite use [Boileau–Paoluzzi, §2, the paragraphs before Lemma 1 and Lemma 1](https://arxiv.org/pdf/math/0702783#page=4). For **every integer** $p>2$ they describe the exterior JSJ tori lifting to the JSJ family of the irreducible branched cover, whose dual graph is a tree. The deck generator $h$ has a single fixed circle $A$, contained in the interior of one piece. The orbifold theorem allows the action to be taken geometric, preserving Seifert fibrations and acting isometrically on hyperbolic interiors. See [Boileau–Paoluzzi, start of §3 and proof of Lemma 6](https://arxiv.org/pdf/math/0702783#page=10) and [Boileau et al., pp. 21–23, including Claim 5](https://arxiv.org/pdf/1506.01895#page=21). This statement concerns the action of the deck group itself and requires no second quotient knot.

For clarity, the reason the fixed circle misses the tori at odd prime degree can also be checked locally. A torus containing a fixed point is invariant by disjointness of the family. The derivative rotates the normal plane to the axis by a nontrivial odd-order rotation, so this plane is the only invariant two-plane. The intersections are transverse. The action on the torus preserves orientation. If there are $r>0$ fixed points and quotient genus $g$, Riemann–Hurwitz gives $0=p(2-2g)-r(p-1)$. The only possibility is $p=3$ and $r=3$, impossible for a circle transverse to a separating torus.

Suppose all pieces are Seifert. The piece containing $A$ is preserved. The fiber through a fixed point is invariant, and the action on this circle has odd order and a fixed point. It preserves orientation and is the identity there, as a nonfixed point would have a strictly monotone orbit on the interval cut at the fixed point. The entire fiber is therefore $A$, since a circle contained in a circle equals it. Removing a fibered solid torus neighborhood leaves a Seifert piece, including when the fiber was exceptional. Hence $E_p(J)$ is glued from Seifert pieces along tori and has norm zero. This contradicts $\|E_p(J)\|=p\|E(J)\|>0$. The argument only drills upstairs, so there is no need to identify any quotient Seifert fibration.

Consequently $\Sigma_p(J)$ has a hyperbolic piece for every odd prime $p$.

## Uniformity, arbitrary degrees and repeated factors

[Atkinson–Futer, Theorem 1.3](https://arxiv.org/pdf/1507.07894#page=3) applies to all orientable finite-volume hyperbolic three-manifolds, closed or cusped. With the trivial group it gives volume at least $0.9427$. With a group of orientation-preserving isometries of prime order $p\ge5$ it gives at least $0.9372p$.

* For $p=2,3$ a single hyperbolic piece therefore contributes at least $0.9427$ in hyperbolic volume, by hypothesis for $2$ and by the preceding argument for $3$.
* For $p\ge5$ a hyperbolic piece has orbit size $p$ or $1$. In the first case the pieces contribute at least $0.9427p$ together. In the second the restriction of the deck group to the piece is faithful, since it acts freely off the branch circle. Thus the isometric action gives at least $0.9372p$.

For any prime divisor $p\mid n$, quotienting by the subgroup of order $n/p$ gives a degree $n/p$ map $\Sigma_n(J)\to\Sigma_p(J)$. Indeed this is reduction modulo $p$ on exterior monodromy and extends by the power map of degree $n/p$ on normal disks to the branch circle. Hence
\[
 \frac{\|\Sigma_n(J)\|}{n}\ge
 \frac{\|\Sigma_p(J)\|}{p}\ge\frac{0.9427}{3v_3}.
\]
This uses only the degree inequality for branched maps. The largest of the bounds from the prime divisors may be used.

A decomposing two-sphere for $K$ lifts to a single sphere, as the cyclic cover of a sphere branched fully over two points is again a sphere. Each side is connected by the meridian monodromy. Capping each side by a ball covering a trivial arc in a ball gives exactly the two summand covers. Thus $\Sigma_n$ commutes with connected sum, and simplicial volume adds with every occurrence of a factor. For $V_K=1$, multiplicativity gives Laurent units for all summands. The identities $V_J(1)=1$ and $V'_J(1)=0$ force each such unit to be $1$. These identities follow by evaluating the usual Jones skein relation at $1$ and differentiating at a knot crossing, using $V_{L_0}(1)=-2$ for the two-component smoothing, so the derivative is invariant under crossing changes. This proves the stated application including $s=0$.

## The large-degree estimate

It suffices by both additivity statements to treat a nontrivial prime $J$. Take the JSJ decomposition of $E(J)$, with root $R$ containing its boundary. By [Boileau–Paoluzzi, §2 just before Lemma 1](https://arxiv.org/pdf/math/0702783#page=4) the lifted cutting tori for $n>2$ remain incompressible after branching. Every piece other than $R$ contributes exactly $n$ times its norm in total, even if it lifts disconnectedly. Only the root is filled. If $R$ is Seifert the contributions already give the full upper bound.

If $R$ is hyperbolic, its lift is connected and degree $n$, since the boundary meridian generates the covering group. Expand the meridian cusp alone to maximal size. Every nonzero translation of its horotorus has length at least one. Indeed normalize its horoball to height one in upper half-space. At self-tangency a translated horoball tangent from below has Euclidean diameter one, and any nonzero cusp translation takes that ball to another with disjoint interior. One can equivalently approach this size by embedded horoballs. In the lifted cusp the primitive filling slope projects to $n$ times the meridian, so its length in the limiting cusp is at least $n$. Primitivity follows from the peripheral kernel generated by $n\mu$ and the preferred longitude.

For $n\ge7$ the length exceeds $2\pi$. Apply [Futer–Kalfagianni–Purcell, Theorem 1.1](https://arxiv.org/pdf/math/0612138#page=2), which permits filling a subset of the cusps, using embedded horoballs tending to the limiting size. Geometrization holds in dimension three. The filled lift is hyperbolic of volume at least $n(1-4\pi^2/n^2)^{3/2}\operatorname{vol}(\operatorname{int}R)$. Adding the unaffected pieces gives the estimate. In particular the coefficient tends to one uniformly in the knot.

## Scope

The new lower bound is a consequence of the double-cover obstruction. Testing all these inequalities including degree two yields no further object exclusion among knots whose prime summands already pass that obstruction. This does not exhibit a loss of any attainable crossing number or total reduced mod-two Khovanov rank, or improve the count of oriented prime exceptions through $N$ crossings against the [Note 16 comparison](../jones-moment-16/target.md). Neither global Jones detection nor the case $0<q<\infty$ is decided by this argument.
