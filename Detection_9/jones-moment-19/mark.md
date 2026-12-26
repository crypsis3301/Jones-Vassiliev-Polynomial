# Recovering a prime knot and all marked tethers

Developer argument for the [Note 19 target](target.md), starting from Jones-Vassiliev-Polynomial 9886e08473f894aaa4a4941c458e15037a510631 and Notes 08–18. The construction uses [Note 18, §§7 and 13](../jones-moment-18/fillings18.tex#L353). The new steps are simultaneous drilling, a filling with torsion, and recognition in the orbifold of the **output knot**. This is a candidate proof with self-review.

## Statement

Fix an odd prime $p$. Use oriented knot types in oriented $S^3$. A tether is an unoriented embedded arc with distinct endpoints on $K$ and interior disjoint from $K$. Assume tame embeddings and the usual local model at the endpoints. Call a tether peripheral if, after truncation at a tubular neighborhood, it is homotopic into the peripheral torus with endpoints allowed to move on the torus.

Let $K$ be a nontrivial prime knot of determinant one. Given **any** unordered system $A$ of $k\ge1$ pairwise disjoint nonperipheral tethers with distinct endpoints, replace a neighborhood of each by a copy of one fixed marked two-string tangle. There is a choice of the tangle such that

* the output $J$ inherits the orientation on the unchanged strands and is prime,
* $H_1(\Sigma_2(J);\mathbb Z)\cong (\mathbb Z/p)^k$, in particular $\det J=p^k$,
* the oriented knot type of $J$ determines $(S^3,K,A)$ up to an orientation-preserving homeomorphism preserving the orientation of $K$.

The recovered tethers are simultaneous embedded arcs. Their initial order, parametrizations and diagram data are not part of the claim. No inequivalence hypothesis on different members of $A$ is needed. For the short tethers of [the diagram construction](genus.md), the crossing cost is at most $C_p k$ above the given diagram, with $C_p$ independent of $K$ and $A$. We choose no marking that depends on a Seifert surface in the original cover.

## One fixed tangle

Take the Whitehead link $A_0\cup A_1$ with its simultaneous strong inversion as in [Note 18, §13](../jones-moment-18/fillings18.tex#L614) and [the topology review](../jones-moment-18/coverreview.md#the-uniform-alternative). In the two-bridge picture the two cap directions have determinant eight, so half-translation along either is the same pillowcase map. It reverses each cap and extends across both balls by half turns. The quotient is a sphere $S^3$ and each invariant component has image an arc ending on the branch circle. Neighborhoods of the two components descend to disjoint balls, each with two trivial strands. Thus the link exterior $Z$ descends to a shell between two four-point spheres.

Use the preferred meridian and longitude $\mu_i,\lambda_i$ on each cusp. Fill cusp 1 by $p\mu_1+2\lambda_1$, leaving cusp 0 open. Denote the result by $H$. It has finite-volume hyperbolic interior by [Sakuma, Example 7.3(2)](https://arxiv.org/pdf/2002.00564#page=45), since the second coefficient has absolute value greater than one. The inversion extends over this filling by the standard inversion of a solid torus. Indeed, in the coordinates of an invariant tube its boundary map is $-I$ on the torus, commuting with integral linear changes of marking. Downstairs this simply attaches a rational two-string ball at the inner boundary, leaving a ball $B$ with branch set $T$.

The linking number is zero, so in $H_1(Z)$ both longitudes vanish. Consequently
$$
 H_1(H)=\mathbb Z\langle\mu_0\rangle\oplus
          (\mathbb Z/p)\langle\mu_1\rangle,\qquad
 \ker\big(H_1(\partial H)\longrightarrow H_1(H)\big)=\mathbb Z\lambda_0.
 \tag{1}
$$
The image of the boundary misses the torsion summand. By contrast the old filling of cusp 1 by $\mu_1$ gives the solid torus exterior of the unknot $A_0$ with meridian $\lambda_0$.

For the pairing, recall that the double branched cover of a nonempty link has mod-two first Betti number one less than the number of components, and the order of integral first homology gives absolute determinant when finite. See [Lickorish–Millett, p. 350](https://web.math.ucsb.edu/~millett/Papers/1986Millett6LickorishCommMathHelv.pdf#page=2). Closing $T$ by a rational tangle of slope $\mu_0$ yields first homology $\mathbb Z/p$, hence a knot. This excludes internal circles in $T$. Closing instead by the rational tangle of slope $\lambda_0$ gives mod-two first Betti number one, hence two components. This means $T$ pairs its ends exactly as that rational tangle does.

Each old tether ball consists of two small endpoint balls joined by a tube. Its knot strands are two trivial caps, and its lift is a solid torus $V$ with the lifted tether as core. Mark $B$ so that $\lambda_0$ goes to the meridian of $V$, using the same boundary identification for the rational tangle of slope $\lambda_0$ that models the old caps. The pairing calculation shows that all replacements preserve the oriented outside connection. In particular the result is a single knot.

## The simultaneous exterior

Put $M=\Sigma_2(K)$ and remove the interiors of all the $V_i$ over the chosen tether balls. Write $Y$ for the resulting connected manifold and $\mathcal Y$ for its quotient orbifold with branch strands of order two. We use the orientable suborbifold convention in [Boileau–Maillot–Porti, Chapter 3](https://mat.uab.cat/~porti/main.pdf#page=49), abbreviated BMP.

**Irreducibility.** The orbifold $\mathcal Y$ is good, with manifold double cover $Y$. Its spherical suborbifolds are ordinary spheres disjoint from $K$ or spheres transverse to $K$ at two points. Indeed all cone orders are two and the intersection number is even. There are no bad suborbifolds. A disjoint sphere bounds a ball missing $K$, which misses every tether ball since each such ball is connected, disjoint from the sphere and meets $K$. A twice-punctured sphere cuts off some ball with one trivial arc of $K$ by primeness. If this ball contained any tether ball, the corresponding tether would be peripheral. In product coordinates $(D^2\times I,\{0\}\times I)$ for the trivial arc, the truncated exterior retracts onto the small meridional annulus on the peripheral torus. This works even for a knotted tether in that ball. Hence the trivial-arc ball contains none of the drilled balls. In both cases the sphere bounds a discal orbifold in $\mathcal Y$.

Irreducibility passes to $Y$ by [BMP, Theorem 3.23 and its following remark](https://mat.uab.cat/~porti/main.pdf#page=63), since the universal cover is the same. This avoids any assumption that an individual lifted tether represents a nonidentity element of $\pi_1(M)$.

**Boundary.** If some boundary torus compresses, the compression sphere and irreducibility imply that $Y$ is a solid torus. Also $Y$ cannot be $T^2\times I$. In either case restoring the old solid tori presents $M$ as a union of two solid tori. An integral homology sphere of this form is $S^3$, since the two meridians have distance one. This contradicts the [branched covering theorem, Sakuma 4.8](https://arxiv.org/pdf/2002.00564#page=29) for $K\ne U$. Thus every boundary is incompressible and the product case is excluded.

## The output cover

The double cover $N$ over $J$ is $Y$ with one $H$ attached at each boundary. One may glue the branched covers along the connected pillowcase covers. The result is the standard double cover since the meridians of the branch knot map to the nontrivial element of $\mathbb Z/2$. In the Mayer–Vietoris calculation each $\lambda_0$ gives the same relation on $H_1(Y)$ as the old meridian of $V_i$. Each $\mu_0$ eliminates just the new free generator, regardless of its image in $Y$. No torsion generator occurs, by (1). The gluing graph is a star. Hence
$$
 H_1(N)\cong H_1(M)\oplus(\mathbb Z/p)^k.
 \tag{2}
$$
No condition on the linking numbers of the lifted tethers enters this computation. All pieces are irreducible with incompressible boundaries, so $N$ is irreducible and the seams remain incompressible. A decomposition of $J$ as a connected sum of nontrivial knots would give a connected sum of two double covers different from $S^3$, by the same branched covering theorem. Thus $J$ is prime and $\det J=p^k$.

## Why all the marked balls are intrinsic

Work in the orbifold $\mathcal O=(S^3,J,2)$ itself. It is irreducible by primeness, using the same analysis of spheres as above. Let $\mathcal H=(B,T,2)$ and call the separating pillows $\partial\mathcal H$ seams. We show that these copies of $\mathcal H$ are entire pieces of the toric splitting of $\mathcal O$. This gives the isotopy needed downstairs in the knot pair.

1. **The marker orbifold is atoroidal.** It is irreducible since its manifold cover $H$ is, by BMP Theorem 3.23 and the converse in its remark. Any incompressible toric suborbifold in its interior is $\pi_1$-injective by [BMP, Corollary 3.20](https://mat.uab.cat/~porti/main.pdf#page=62). Its lifts are incompressible tori in $H$, so are parallel to the unique boundary by hyperbolicity. Two disjoint such tori are nested in order from that boundary. Indeed, if the second torus is on the far side of the first, then the first lies on the boundary side of the second. If the second lies in the product collar from $\partial H$ to the first, then by BMP Proposition 3.12 it is parallel to a level inside this collar, so separates its ends. In either case exactly one torus separates the other from $\partial H$. The deck map preserves the order, so cannot exchange two lifts. For a single invariant lift the collar between it and $\partial H$ is invariant, with both ends preserved. By [Meeks–Scott, Theorem 8.1, as recalled by Dinkelbach–Leeb](https://msp.org/gt/2009/13-2/gt-v13-n2-p15-s.pdf#page=42) the action on $T^2\times I$ is conjugate to a product action, necessarily trivial on $I$. The projected collar is therefore also a product. The proposed toric suborbifold is boundary-parallel.
2. **An essential splitting system.** Choose a minimal toric splitting system $\mathcal C$ of $\mathcal Y$ by [BMP, Theorem 3.3](https://mat.uab.cat/~porti/main.pdf#page=51). Append all seams to $\mathcal C$ in $\mathcal O$. Each surface is incompressible. For the seams this follows from the injectivity of their lifted tori in $N$. For $\mathcal C$ use BMP Corollary 3.20 in $\mathcal Y$ and injectivity of $\pi_1Y$ in $\pi_1N$. These injections imply orbifold injectivity because an element of the kernel has trivial monodromy in the double cover, hence lifts. A compression would contradict injectivity, since the boundary of a compression disk on a torus or pillow has infinite order, while a discal orbifold has finite fundamental group. All the surfaces are closed in the closed orbifold. There are no parallel pairs by [BMP, Corollary 3.13](https://mat.uab.cat/~porti/main.pdf#page=58). Indeed a product component between two cuts from $\mathcal C$ contradicts essentiality there, and a product between a seam and a cut from $\mathcal C$ contradicts the latter's boundary essentiality in $\mathcal Y$. A product between two seams would have to be all of $\mathcal Y$ by connectedness, lifting to the already excluded $Y=T^2\times I$. Each $\mathcal H$ has just one boundary. The combined system cuts $\mathcal O$ into Seifert or atoroidal components by construction and step 1.
3. **Minimality.** If a subsystem omits a seam $S$, then $S$ remains essential in the piece $W$ containing it. A boundary parallelism would give parallel members of the original system. Hence $W$ is not atoroidal. It also cannot be Seifert fibered. In the manifold cover of $W$ containing the corresponding $H$, cutting at the lifted seam splits off $H$ along an incompressible torus. The other boundaries, if any, are tori. By [Gromov additivity, Bucher et al., Theorem 3](https://people.math.ethz.ch/~iozzi/BBFIPP_revised1021.pdf#page=4), the relative simplicial volume is at least that of $H$, which is positive. The gluing is compatible since both boundary kernels are zero. A Seifert fibration of $W$ would lift to a Seifert manifold, of zero simplicial volume. Thus every sufficient subsystem contains all seams, after which minimality reduces to that of $\mathcal C$ in $\mathcal Y$.

By uniqueness in BMP Theorem 3.3 this system is intrinsic up to orbifold isotopy. In particular a homeomorphism between two oriented outputs can be adjusted by a pair isotopy to identify the two systems. We invoke no implication from ordinary uniqueness of tori upstairs to equivariant uniqueness.

To recognize exactly the marker pieces, restrict the canonical double branched cover to each piece and test for torsion in the first homology of any component. Every component over the old side embeds as a compact codimension-zero submanifold $Q$ of $M$. One may take the cuts with collars removed. Mayer–Vietoris gives an isomorphism
$$
 H_1(\partial Q)\longrightarrow
 H_1(Q)\oplus H_1(\overline{M\setminus Q})
$$
since $H_2(M)=H_1(M)=0$. The left group is free, so $H_1(Q)$ is torsion-free. Each marker has connected lift with torsion of order $p$ by (1). Thus the pieces selected by this test are precisely the inserted balls, including when the knot has symmetries or the old exterior contains other hyperbolic pieces.

## Restoring the arcs

On each identified seam the kernel in (1) recovers the old meridian as an unoriented slope. Replace that marker by the rational tangle of the recovered slope and keep the image of the solid torus core as a tether. The following extension check proves independence of the choices even for the embedded tether.

Use $V=S^1\times D^2$ with involution $(z,w)\mapsto(\bar z,\bar w)$. The quotient is the two-cap ball with a standard connecting arc, the image of $S^1\times\{0\}$. This is the model for a regular neighborhood of a tether and its two short endpoint strands. For instance, writing the disk as a rectangle with one coordinate reflected, the quotient is the product of an interval with the disk obtained by quotienting the reflected annulus. The two branch points in the disk are joined by the image of its central circle. A boundary identification preserving the old meridian has, up to four-pointed sphere isotopy, an affine pillowcase representative by Farb–Margalit, Proposition 2.7, also [the affine description of the pillowcase modular group](https://amj.math.stonybrook.edu/html-articles/Files-2015-2024/17-71/index.html). Its linear part on the covering torus preserves the meridian up to sign and its translation is a half-lattice vector. Hence it has an extension
$$
 (z,w)\longmapsto
 (\delta z^\epsilon,\ \delta' z^a w_*),\qquad
 a\in\mathbb Z,\quad \delta,\delta',\epsilon\in\{1,-1\},\quad
 w_*\in\{w,\bar w\}.
$$
This commutes with the involution and preserves the core. Absorb the boundary isotopy on a collar with four product strands, away from that core. Thus the boundary map extends downstairs carrying the recovered arc. Doing this in all balls simultaneously carries the entire unordered system. The orientation of the restored knot is fixed by the orientation of the unchanged strands. This proves the recovery assertion.

## Cost and counting

For a region diagonal, take a narrow disk about its projection including short terminal strand segments. The caps are standard in this disk. A fixed tangle drawing transfers to the disk with no crossings outside it. Such neighborhoods can be disjoint since the interiors lie in the faces and all endpoints are separate. A vertical crossing tether may instead be represented just inside one adjacent sector. In a small crossing box straighten the two strands along perpendicular coordinate axes in projection at constant distinct heights. Slide the upper end a small distance along its strand and the lower end a small distance along the other strand, keeping the segment between them straight in space. Its interior stays strictly between strand heights. Its projection now cuts off a corner, and shrinking the box first avoids all other tethers. This is an isotopy of the tether with ends sliding on the knot. Thus this case too admits the narrow-disk construction, keeping the old crossing. Only fixed cap markings are used. These constructions allow arbitrarily many close parallel copies in each disk with distinct endpoints, realized by disjoint narrow subdisks. Each copy taken individually is equivalent to its original tether. There is an absolute bound $C_p$ per copy for fixed $p$.

Choose one minimum diagram and one system of $s(K)$ pairwise inequivalent such short tethers for each oriented prime $K$ of determinant one, taking equivalence under all orientation-preserving self-homeomorphisms of the oriented pair. If $P_{p,k}(N)$ counts oriented primes with at most $N$ crossings and double-cover homology $(\mathbb Z/p)^k$, then for $k\ge1$
$$
 P_{p,k}(N)\ \ge\
 \sum_{\substack{K\ {\rm prime},\ \det K=1\\c(K)+C_pk\le N}}
 \binom{s(K)+k-1}{k}.
$$
Indeed insert at one parallel copy per occurrence of each site in an arbitrary multiset of size $k$. Recovery identifies the input type and then the multiplicity of every site, since different sites are in different individual tether orbits. For subsets one gets $\binom{s(K)}k$ with the same cost. The multiplicity loss for this counting map is one. Counting arbitrary ordered lists of sites would require remembering additional information. The output also has reduced mod-two Khovanov rank at least $p^k$ by the graded Euler characteristic evaluated for the determinant. This gives no upper bound on the input rank.

**Scope check.** The same proof applies with $p\nmid\det K$ for any nontrivial prime input provided $k\ge3$. Indeed this number of boundaries alone excludes a solid torus and $T^2\times I$. In the recognition argument $H_2(M)=0$ still holds for a rational homology sphere and the torsion of $H_1(Q)$ injects into $H_1(M)$ by exactness. Use specifically $p$-torsion to detect the inserted pieces. Equation (2) then gives determinant $\det(K)p^k$.

The argument assumes nonperipherality. It makes no claim for inserting into arbitrary balls that cut off local pieces of the knot. The counting inequality by itself neither supplies a lower bound for $s(K)$ nor resolves detection or positive finite exception count. The genus bound on $s(K)$ is a separate argument. For positive $k$ the constructed outputs are never Jones units.
