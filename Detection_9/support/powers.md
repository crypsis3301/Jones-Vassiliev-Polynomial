# Connected powers and affine twist families, round 01

## Independent plan before reading the archive

The target is $V_K=1\Rightarrow K=U$ for classical knots. Multiplicativity and $V_K(1)=1$ imply that equality at any two distinct positive powers is equivalent to unity. Because the same argument works for any fixed polynomial via ratios, I will check two possible additional effects. First, independent connected sums turn many prime types in a genus-$g$ family into many types in genus $hg$ via unique factorization, possibly amplifying losses in absolute upper bounds. Second, bounded genus bounds the number of prime summands. Thus finiteness of all prime factors across a family is equivalent to finiteness of knot types. Generic Dehn filling of the augmented link might give a converse finiteness criterion using its JSJ decomposition. I will test these implications against the earlier estimates.

## A proposed theorem for the frozen snapshot

I compared the plan against revision a6bda07394ab30e386011d409861e4bd8871be66, especially §§2–3, 6–8 of [Detection 3](../../Detection_3/jones-unit-counts.tex). Powers, prime multiplicities, the two-edge transfer and a lower bound from third-color failure are already there. The following combines a topological calculation for an arbitrary fixed family with multiplicity bounds for sums of composite types. It is my argument, pending independent review.

Let $F$ be a nonempty affine family in a template, with integral points of prescribed parity. This includes an affine line through a specified solution. Count types attained with $\sum |x_i|\le N$. Denote the all-type and prime-output counts by $A_F(N)$ and $P_F(N)$. Mirrors are distinguished and knot orientations forgotten. The calculation uses no polynomial hypothesis.

**Claim.** The reduction below produces a rank $d(F)$ with
\[
 A_F(N)=\Theta_F(N^{d(F)}).
\]
Rank zero means the knot is constant on the whole family. Otherwise generic fillings have bounded multiplicity in the reduced parameters. There is a finite recursive criterion for finitely many *prime outputs*. For finitely many *prime factors* of the outputs the criterion is just $d(F)=0$, since the fixed diagram genus bounds prime length.

### Reduce the crossing circles

Choose a base knot $K$ on the template. Full twists are surgeries on disjoint crossing circles $C_i$, with slopes $\mu_i+n_i\lambda_i$ for meridian and preferred longitude, choosing the signs of full-twist counts accordingly. This follows by twisting the exterior of each circle along a spanning disk, as in [Purcell, §2](https://arxiv.org/pdf/0709.2919#page=4). The circles form an unlink, with zero linking to $K$ because the strands are antiparallel. The counts $n_i$ are integral affine functions on the prescribed lattice.

Repeat the following operations, recomputing the exterior when a circle disappears.

1. Perform any constant surgery. Discard any split part away from $K$, since this is a split-off unlink with surgeries giving $S^3$. The remaining circles still form an unlink with pairwise linkings and linking to the updated $K$ zero. Indeed surgery twists in a ball about one disk disjoint from the other circles. Their preferred bases and the knot meridian persist.
2. In the nonsplit exterior, if two crossing boundaries on one Seifert JSJ piece both have longitude as fiber, transfer one parameter to the other. A vertical annulus joining them gives a homeomorphism twisting on the two boundary tori and fixed elsewhere. One twist adds a signed unit to each coefficient because each meridian intersects its fiber once. Use the power setting one coefficient to zero. The other becomes a signed sum, and meridional filling deletes the first circle. These identifications preserve the knot meridian and ambient orientation, hence preserve knot type.

Every operation removes a circle. Let $d(F)$ be the affine rank of the remaining count vector $n$. Each coordinate is a signed sum on a disjoint block of original counts, possibly plus a constant. In particular $d=0$ leaves no circle. The difficult direction of the claim is that the surviving counts are visible for all sufficiently large $\min_i |n_i|$.

### The pieces for large fillings

Suppose some circles remain. Use [Budney, §§2–4](https://arxiv.org/pdf/math/0506523), in particular Propositions 2.4, 3.3, 3.7–3.8, Corollary 3.4, Theorem 4.18 and Corollary 4.19. The nonsplit exterior is irreducible with incompressible boundary. It cannot be a Hopf exterior by linking. Its JSJ graph is a tree since every torus separates in $S^3$. Its pieces are finite-volume hyperbolic in their interiors or Seifert with unique fibration. No solid torus or torus product occurs. The Seifert bases are planar, with boundary count plus number of cone points at least three, and neighboring Seifert fibers are transverse on their gluing torus.

At an actual link boundary the untwisted re-embedding preserves meridian and longitude slopes (external and internal peripheral curves). The Seifert link classification and fiber slopes show that a longitudinal fiber at $C_i$ forces a keychain piece $S^1\times F_0$, where $F_0$ is planar. Indeed the non-keychain list has finite nonzero fiber slopes. For a keychain, removing its central component gives a solid torus with the keys as parallel product cores. The fiber is the central meridian and a preferred longitude on each key.

Such a piece carrying $C_i$ has no other actual link boundary. The common fiber class vanishes in the full exterior's $H_1$ since $\lambda_i$ does, so the central boundary cannot be any actual meridian. Another crossing key was removed in reduction. If $K$ is a key, a vertical annulus extended across the two neighborhoods exhibits $K$ and $C_i$ as parallel copies with linking zero, disjoint from all other circles. This would be the unlink since the crossing circles are an unlink. Indeed the annulus puts $K$ into an arbitrarily small neighborhood as a zero-framed push-off. This contradicts nonsplitting.

For large absolute counts we now have three possibilities.

* Hyperbolic pieces remain hyperbolic. In each, the filling cores are exactly the shortest $k$ geodesics as a set, where $k$ is the number of filled cusps, by [Futer–Purcell–Schleimer, Theorems 7.28–7.29](https://arxiv.org/pdf/1907.13502#page=49). Total normalized length tends to infinity since there are finitely many slopes and each length tends to infinity.
* On a Seifert piece with no crossing longitude as fiber, filling each crossing cusp adds a cone point of order $\Delta(\mu_i+n_i\lambda_i,f_i)=|a_i+b_i n_i|$ with $b_i\ne0$, by extending the fibration across a fibered solid torus. These orders exceed two for large parameters. Boundary count plus cone count is preserved and at least one boundary remains. Thus the piece remains incompressible at its boundary and has unique fibration. In particular the disk with two order-two cones cannot arise.
* The keychain case with one longitudinal crossing fiber gives an ordinary product over a planar surface with $b\ge2$ remaining boundary curves, all internal. In product coordinates write $s_j$ for coherently oriented section boundaries and $f$ for the fiber. The filled boundary relation is $s_0+(a+\epsilon n_i)f=0$, $\epsilon=\pm1$. Hence
\[
 \sum_{j=1}^b s_j=(a+\epsilon n_i)f.
\]
For $b\ge3$ the piece survives. For $b=2$ it is a torus product, to be absorbed into the gluing between neighbors. Its transport identifies fibers and sends $s_1$ to $-s_2+(a+\epsilon n_i)f$. In fixed bases this is a fixed transport followed by a power of a Dehn twist about the fiber.

### Chains of torus products

The knot boundary is on a surviving piece. Contract each chain of absorbed products. On one common slope space, obtained by identifying along the fixed transports, the variable part of the gluing from right to left is
\[
 W=T_{f_1}^{m_1}\cdots T_{f_l}^{m_l},\qquad m_j=\pm n_{i_j},
\]
where $T_f$ is a primitive Dehn twist. Fixed offsets can be included in the transports. Consecutive fiber lines are distinct by original JSJ minimality, since each intervening product identifies its two fiber lines. At a Seifert endpoint take its fiber line as $f_0$ or $f_{l+1}$, also transverse to the neighboring line. At a hyperbolic endpoint choose any line transverse to its neighbor.

On $\mathbb{RP}^1$ take small closed neighborhoods $I_j$ of $f_j$ with consecutive ones disjoint. They can be made so small that
\[
 T_{f_j}^p I_{j+1}\cap T_{f_j}^q I_{j+1}=\varnothing \qquad(p\ne q,\ 0\le j\le l).
\]
Here choose rational endpoint lines. In coordinates putting $f_j$ at infinity, this twist translates by one, so an interval of length less than one suffices. For $1\le j\le l$ and $|m_j|$ sufficiently large, $T_{f_j}^{m_j}I_{j+1}\subset I_j$ uniformly in both signs. Consequently $W f_{l+1}\in I_1$ for a nonempty chain, and its value determines all powers successively by disjointness. It even determines them modulo the left endpoint ambiguity $T_{f_0}^\mathbb Z$, since $I_1$ misses every nontrivial such translate of itself.

In particular no new adjacency of Seifert pieces matches fibers. Uncontracted direct adjacencies already had this property. The remaining pieces give the JSJ decomposition by the usual minimality criterion. Indeed gluing irreducible pieces at incompressible tori preserves incompressibility and irreducibility, none of the pieces is a product, and no torus can be removed to amalgamate two Seifert fibrations. The filled exterior has incompressible knot boundary.

### Why the multiplicity is uniformly bounded

Compare all long tuples giving one unoriented knot type, using orientation-preserving maps of exteriors to one reference exterior. Partition by the induced JSJ tree identifications. There are boundedly many choices depending only on the template with its fixed family. Comparisons within a class preserve each labeled vertex and boundary. The following further partitions all have bounded size.

1. On a hyperbolic vertex compare to a representative of the class. With the same number of fillings on that vertex, Mostow rigidity identifies the shortest core sets by an isometry. Drilling therefore gives a self-map of the original piece carrying the filling slopes to the representative slopes. The peripheral actions, including cusp permutations, belong to a fixed finite set by Mostow rigidity on the drilled piece. The isometry and original map have the same peripheral actions, as homotopic maps induce the same actions on cusp subgroups up to conjugacy and cusp subgroups are self-normalizing. Partition by these finite actions, including on unfilled hyperbolic pieces. Within a subclass all hyperbolic counts are equal and comparisons act trivially on their labeled boundary homologies.
2. Each Seifert vertex determines its cone orders as a multiset by uniqueness of fibration. There are boundedly many assignments to crossing boundaries and at most two choices of each corresponding count by the nonconstant absolute linear formula. Partition by those choices.
3. For a contracted chain compare two tuples in a subclass. On each Seifert endpoint the comparison preserves a primitive fiber line and has determinant $+1$ on the boundary in its fixed marking, hence projectively is a power of the fiber twist. On a hyperbolic endpoint it is the identity. The gluing compatibility therefore gives equality of $W f_{l+1}$ modulo the left ambiguity above, since the right ambiguity fixes the test line. This recovers every absorbed count.
4. All gluing maps now agree on homology. On a Seifert–Seifert torus the comparison fixes both transverse lines, so acts by $\pm I$ since it is orientation preserving and integral. On a Seifert–hyperbolic torus the hyperbolic side fixes the action. Every surviving keychain carrying one longitudinal crossing fiber has only these internal boundaries. The signs are coherent there because all boundary fibers give the same nonzero class in the product piece. Comparing the displayed section relation in the two filled pieces now forces identical $n_i$ as well.

This proves bounded multiplicity. The argument only needs the threshold for a fixed topological model. No uniform bound in genus is asserted for it.

### Counts and prime outputs

Projection onto $d$ independent counts gives $A_F(N)=O_F(N^d)$, even for exceptional fillings. For $d>0$, choose $d$ directions in the prescribed lattice with independent reduced images. A box of side $c_F N$ in their coefficients about a fixed point fits the cutoff for small $c_F>0$ and large $N$. Each remaining count is nonconstant on that box's affine span, so only $O_F(N^{d-1})$ choices violate any fixed largeness threshold. This proves the lower bound and also shows rank is independent of reduction order.

For prime outputs mark the JSJ vertex at the knot boundary. With some surviving counts, all sufficiently long fillings give nontrivial knots. They are composite precisely when the marked vertex is Seifert with meridional fiber, by Budney's knot classification cited above. That property is fixed since the marked vertex survives with its hyperbolic structure type or boundary fiber slope unchanged. If generic fillings are prime, $P_F(N)=\Theta_F(N^d)$. If generic fillings are composite, restrict in turn to each of the finitely many exceptions $n_i=c$ with $|c|$ below the threshold. Discard empty intersections, reduce each remaining family anew and repeat. Each reduces the rank by at least one since the new parameters factor through the previous counts with one nonconstant coordinate fixed. At rank zero only a constant knot occurs. Thus infinitely many prime outputs occur exactly when some positive-rank stage has generic prime fillings. In that case the prime exponent is the maximum such rank. In particular on a line, either every output is the same knot, or the long outputs have bounded multiplicity and are eventually all prime or eventually all composite.

## From fixed families to the absolute count

For each $h\ge1$ let $d_h$ be the largest reduced rank among the finitely many families covering all unit diagrams of genus at most $h$, including the constant unknot. For clarity, [Detection 3, §§3 and 6](../../Detection_3/jones-unit-counts.tex) supplies enough even without its refined cost analysis. There are $2^{O(h\log(h+1))}$ templates with $r\le6h-3$ strips. In the cleared expansion the number of monomials is $O(h2^r)$. Group by identical affine exponents, branching from any nonzero group to equality with some other group. This costs dimension one per proper step. Every solution follows some branch, since its nonzero group must merge. After at most $r$ steps the retained cancellation spaces give at most $2^{O(h^2)}$ families. Use only spaces meeting the prescribed lattice.

All these lattice points give unit diagrams with genus at most $h$ and crossing cost at most $\sum |x_i|+2r$ by keeping a cancelling pair at each zero strip. The genus is preserved by the interlacement rank formula. Conversely the templates cover the target with $\sum |x_i|\le N$. On each family each reduced parameter ranges over at most $N+1$ consecutive possibilities in the sense of interval width, since differences are signed sums of half-differences of the strip totals. Thus
\[
 B(N,h)=\Theta_h(N^{d_h}),\qquad B(N,h)\le 2^{O(h^2)}(N+1)^{d_h}.
\]
This uniform upper bound uses no geometric threshold. The snapshot's upper estimate also gives $d_h\le4h-4$ for $h\ge2$.

For the reverse asymptotic inequality, choose one orientation per counted type. By oriented prime decomposition and additivity of ordinary genus as in [Detection 3, §2](../../Detection_3/jones-unit-counts.tex), any ordered $k$-tuple contributing to a specified unoriented sum assigns at most $hk$ prime factors of one of at most two oriented outputs to $k$ boxes. Labeling repeated factors only overcounts. Consequently
\[
 B(kn,kh)\ \ge\ B(n,h)^k/(2k^{hk}).
\]
The same proof with two different genera shows $d_{h+h'}\ge d_h+d_{h'}$ by sending the fixed crossing budget in each box to infinity. In particular $\rho=\sup_{h\ge1}d_h/h=\lim_{h\to\infty}d_h/h\le4$. For fixed $h$, take $k=\lfloor g/h\rfloor$, $n=\lfloor N/k\rfloor$. The logarithmic losses $O_h(k+hk\log k)$ are $o(g\log N)$ in the requested regime. Taking the supremum in the resulting lower bound, and using the uniform upper bound, gives
\[
 \boxed{\displaystyle\lim_{\substack{g\to\infty\\ g=o(\log N)}}\frac{\log B(N,g)}{g\log N}=\rho .}
\]
Thus the limit is positive exactly when some bounded diagram genus supports infinitely many unit types, equivalently some cancellation family changes knot type. Prime *outputs* are unnecessary here. This argument makes no claim that the prime factors of a bounded diagram genus population themselves have bounded diagram genus.

**Remaining gap.** No nonconstant family of Jones units has been produced or excluded in general. Even $\rho=0$ permits isolated nontrivial prime examples and their sums. To deduce detection one must still exclude all nontrivial unit knots. The powers identity alone restates unity, and the passage to tuple counts does not resolve that last implication.


### Separate provisional strengthening for review

There may also be an equivalence with infinitely many **prime outputs** at some bounded diagram genus. Only the case of a positive-rank family with generic composite outputs needs argument.

The reduced root then already has meridional fiber at $K$, hence is a keychain with $K$ central. No crossing key can be present by the $H_1$ argument above. In its planar base take disjoint arcs from the outer boundary to itself, cutting off an annulus around each inner boundary separately. Their vertical annuli cap by disjoint meridian disks in $N(K)$ to spheres meeting $K$ twice, separating the branches. The exterior on a branch side, after closing the arc by a trivial arc, is the branch with a product collar. Indeed the cut-off annulus times the fiber is a torus collar, and the exterior of a trivial closing arc adds an annulus collar. Its knot meridian is the root fiber transported across that collar. Thus for long fillings each branch yields a nontrivial prime, since the first surviving piece has incompressible boundary and cannot have fiber matching that meridian by the JSJ calculation. Some branch varies infinitely, since the central remainder is fixed.

The reduced crossing circles retain disjoint twice-punctured disks by using the original disks after each deletion or constant twist. Make these disks transverse to the spheres. Whenever intersections remain, take an innermost cap on one sphere with at most one puncture. There are at least two disjoint innermost caps to choose from. Replace the crossing subdisk it bounds by this cap pushed slightly off the sphere. The old subdisk had at least as many punctures by mod-two intersection of the resulting sphere with $K$. This removes intersections without increasing punctures or disturbing other disks. At the end, each disk on a branch has zero or two punctures of opposite total sign. Ignore zero-puncture disks. The others have disjoint ball neighborhoods giving local antiparallel twist sites on the closed branch knot. Choosing a fixed diagram exposing these balls gives bounded diagram genus under all twists. This would prove the stronger equivalence by multiplicativity of ordinary unity and the unit-factor argument of Detection 3, §2. It is not used in the main calculation.
