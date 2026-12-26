# Verification of the genus bound

I reviewed [genus.md](genus.md) at SHA-256
`03e6a33d42d5c3473b23565aeee266e93fabd7dbd9f428be68ac536ccddae935`
against [target.md](target.md). I read those two supplied notes and reconstructed the proof independently of other project arguments.

**Verdict.** The bound survives verification. For each diagram of a nontrivial oriented classical knot of Seifert genus $g$, the indicated simultaneously drawable arcs include at least $\lceil\log_6(4g-2)\rceil$ nonperipheral classes, even after quotienting by orientation-preserving homeomorphisms preserving the knot orientation and allowing individual arc reversal. The proof below supplies some details in the draft, including the passage from singular cochains to boundary planes, the action of symmetries, and the treatment of repeated diagram corners. It gives a shorter verification of the Seifert norm computation. I found no outstanding gap in this auxiliary theorem.

Two conventions matter. Use tame arcs with ordinary end collars, as for the arcs in the construction. A **representative** gives a double coset up to inversion. On passage to a homeomorphism class one must also allow the induced action of the pair symmetries on double cosets. We only need the forward implication from equivalence to this orbit condition. Also the crossing cost uses fixed diagrams of replacements in the displayed markings of the balls. An arbitrary change of boundary marking has no such cost estimate here.

## The relative classes and the symmetry group

Let $X$ be the compact exterior, $T=\partial X$, $G=\pi_1(X,*)$ with $*\in T$, and $P=\pi_1(T,*)=\langle m,\lambda\rangle$. Use the positive meridian $m$ and oriented preferred longitude $\lambda$. The knot is nontrivial, so $T$ is incompressible. The exterior is irreducible and aspherical. For instance the sphere theorem gives $\pi_2=0$, and the simply connected noncompact universal cover then has trivial reduced homology and is contractible. Alexander duality gives $H_2(X)=0$ and $G_{\mathrm{ab}}=\mathbb Z\langle m\rangle$. The boundary map on relative $H_2$ is injective, taking the oriented Seifert class $z$ to $[\lambda]$. Thus every oriented pair symmetry preserves $z$, and after isotopy to respect the JSJ tori, it transports each restriction $z_v$ to the corresponding restriction. These restrictions are dual to the restricted character $\mathrm{PD}(z)$.

[Budney, Theorem 4.18](https://arxiv.org/pdf/math/0506523#page=20) gives the stated piece list, with the unknot excluded. [Hatcher, Theorem 1.9](https://pi.math.cornell.edu/~hatcher/3M/3M.pdf#page=15) gives the isotopy uniqueness of the minimal torus family. A symmetry of the knot pair gives a map of exteriors after identifying tubular neighborhoods. Changes of base path on $T$, including paths traced by the basepoint during an isotopy of exteriors, give conjugations by elements of $P$. We use only the resulting based actions. There is no need for a simultaneous choice of JSJ-preserving representatives compatible with composition.

Write $x$ for the Thurston norm. We first need just
$$
2g-1=x(z)\ \le\ \sum_v x(z_v).
$$
On each torus cap innermost trivial boundary circles in a collar, then join adjacent oppositely oriented parallel circles by annuli pushed into the collar. These operations preserve relative homology and do not raise the sum of negative Euler characteristics. For a representative of $z$ this leaves one longitude. Its component extends to a Seifert surface, giving the lower bound $2g-1$, attained by a minimal Seifert surface. For minimizing representatives of the $z_v$, apply the same operations to all boundaries. The two sides of each cutting torus now have matching multiplicities and slopes with opposite orientations, since their total homology classes cancel. Zero total class leaves no curves. Glue along the circles. The outside boundary is a longitude, hence the glued class is $z$ by injectivity. Gluing cannot increase the summed complexity. The reverse inequality follows below from the bounded cocycle, so there is no need to assume that cutting an arbitrary representative preserves complexity.

I use [Gabai, Corollary 6.18, p. 484](https://projecteuclid.org/journals/journal-of-differential-geometry/volume-18/issue-3/Foliations-and-the-topology-of-3-manifolds/10.4310/jdg/1214437784.pdf#page=40) in its relative, real form $\|a\|_1=2x(a)$ for compact oriented 3-manifolds. In particular this applies both to $X$ and to each compact piece.

## Cochains on boundary planes

For a piece $M$ let $S$ be the boundary components of $\widetilde M$, and $\Gamma$ its deck group. A $\Gamma$-invariant alternating cocycle $f$ on $S^3$ determines a relative singular cocycle of the same or smaller sup norm. Assign each boundary point its plane, and assign every remaining point equivariantly to a plane, using freeness on points. On a lifted simplex evaluate $f$ on its vertex labels. This construction is natural on relative cohomology under maps permuting the planes.

Here is a common formula proving independence of the assignments and justifying the averages below. For a cocycle $C$ on ordered triples and old and new labels $a,a'$ and $b,b'$ put
$$
H(a,b)= C(a,a',b')-C(a,b,b').
$$
The four-point identity gives
$$
C(a',b',c')-C(a,b,c)=H(b,c)-H(a,c)+H(a,b).
$$
For two choices of plane assignment, $H$ vanishes on boundary edges. This proves the claimed relative independence, including for evaluations on surfaces triangulated with interior vertices.

### Hyperbolic pieces

Let $a=z_v$. There is a norm-at-most-one functional on relative cycles taking the value $\|a\|_1$ on $a$ and annihilating relative boundaries. Indeed prescribe that value on a representative and zero on boundaries. The quotient norm bounds the prescription, and Hahn–Banach extends it to all relative 2-chains. Use zero if the seminorm vanishes. The extension is a cocycle $c$.

Construct a chain map $J$ from the ordered tuple complex of points in $\widetilde M$ to singular chains upstairs. In degree zero use each point itself. Extend the already prescribed faces over each simplex equivariantly, using contractibility, and use its common plane whenever all vertices lie there. There are no tuple stabilizers. Write $V$ for the vertex map on singular simplices and $\mathrm{Alt}$ for normalized signed permutation averaging on tuples. The cochain $C=cJ\mathrm{Alt}$ on point triples (using the lift of $c$) is alternating and bounded by one. Its pullback by $V$ represents $c$. Indeed $J\mathrm{Alt}V$ and the identity are relatively chain homotopic upstairs by filling the difference inductively on deck orbits of singular simplices, inside the relevant plane on boundary simplices. Both maps agree in degree zero, and normalized alternation commutes with boundary.

For one plane in each orbit choose an invariant mean on a point orbit under its $\mathbb Z^2$ stabilizer, and transport it equivariantly. For $s_i\in S$ define $f(s_0,s_1,s_2)$ by averaging $C(a'_0,a'_1,a'_2)$ with $a'_i$ in $s_i$ under these means, then taking the arithmetic average over the six orders of iteration. Each occurrence gets its own variable, even when planes repeat. Permuting slots permutes these orders, so $f$ is alternating. On four variables the average over all orders restricts on each face to the uniform average over the six orders. This proves $\delta f=0$ without a Fubini assumption on means.

For each point $a$ let $a'$ be sampled from the mean of its assigned plane. Apply the displayed formula for $H$, now with $C$ on points, and average in all orders. Every term in $H(a,b)$ has precisely the same two-slot marginal in each incident triangle. On a boundary edge all four points are in one plane and $C$ vanishes there. Thus the averaged $H$ is a relative deck-invariant cochain witnessing that the plane cocycle still evaluates to $\|a\|_1$ on the prescribed class. This also handles identifications of vertices in a singular chain.

The symmetry averaging is finite for a specific reason. In the truncated hyperbolic model each lifted cusp is determined by its stabilizer, since the parabolic subgroup fixes a unique point at infinity and the chosen disjoint horoballs have distinct centers. For a lifted homeomorphism the image stabilizer is the image under the induced automorphism of $\Gamma$. Hence two lifts inducing the same outer automorphism give the same plane permutation after a deck adjustment. By [Mostow–Prasad rigidity](https://zentner.app.uni-regensburg.de/3-manifold-groups-new-version-032613.pdf#page=11) the outer automorphism group is finite here. Indeed the isometry normalizer of the lattice is discrete, since a sequence tending to the identity would eventually centralize a finite generating set and hence fix at least three distinct parabolic points, and the orientation-preserving part fixing them is trivial. Discreteness and finite covolume give finite index over the lattice. Average the plane cochain over the finite image of the piece stabilizer acting on deck-invariant cochains. Naturality and preservation of $a$ keep the pairing fixed. Choose one piece per symmetry orbit and transport this averaged cochain to the others.

### Seifert pieces

Orient the base orbifold $B$ and regular fiber $h$ compatibly with $M$, and write $d=\langle\mathrm{PD}(z_v),h\rangle$. The bases are a disk with two cone orders $p,q\ge2$ coprime, an annulus with one cone order $n\ge2$, or a planar surface with at least three boundary components. All have $\chi_{\rm orb}<0$. A torsion-free base cover $B'\to B$ of finite degree $D$ exists directly. In the first two cases take the kernels of $C_p*C_q\to C_p\times C_q$ and $\mathbb Z*C_n\to C_n$ respectively, using injectivity on finite factors. In the third case use the identity.

Boundary planes correspond to lifts of base boundary circles, since the kernel of the quotient to the orbifold group is the regular fiber group and lies in every boundary subgroup. Attach cylindrical ends and regard the lifts as ideal cusps. In the oriented universal disk their cyclic order defines $o(s_0,s_1,s_2)=\pm1$, zero for a repetition. Its four-point identity follows by putting the four points in cyclic order. Equivalently it is signed ideal area divided by $\pi$. The cyclic order is intrinsic. For example use a complete cusped metric on the interior of $B'$ and a triod of rays to the three parabolic points. A lifted base homeomorphism extended over the cylinders sends each ray eventually into the corresponding lifted end, hence to the corresponding ideal point. The order of the three arms in the disk determines the order of their ends. Thus the order changes by precisely the base orientation sign. This also proves invariance under the orbifold deck group.

Here is a verification of the pairing and norm avoiding any smoothness assumption about a classifying circle map. Pull back the Seifert bundle along $B'\to B$. The induced **ordinary** covering $\pi:M'\to M$ has degree $D$ and preserves regular fiber degree one. The oriented circle bundle $M'$ is $B'\times S^1$ because $H^2(B')=0$. The transferred class has the relative Künneth decomposition
$$
\operatorname{tr}(z_v)=d[B'\times\{*\}]+u,\qquad
u\in H_1(B',\partial B')\otimes H_1(S^1).
$$
The coefficient follows by intersection with a regular fiber. The vertical term has zero relative simplicial seminorm, by self-covers along the circle factor on representative annuli or tori. The lifted $o$ pairs to $-2\chi(B')$ on the section. In a truncated ideal triangulation each oriented ideal triangle contributes one, since triangulating the truncated hexagon gives one triangle on three distinct cusp labels and the others have repeated labels. There are $-2\chi(B')$ ideal triangles. The product cover gives the same value on $u$ as any bounded cocycle, namely zero.

Since $\pi_*\operatorname{tr}(z_v)=D z_v$, the pairing downstairs is $-2d\chi_{\rm orb}(B)$. Conversely the relative simplicial seminorm of the section is at most $-2\chi(B')$ by the surface norm formula, so pushing the decomposition down gives $\|z_v\|_1\le -2|d|\chi_{\rm orb}(B)$. The pairing supplies the reverse inequality. Thus $f_v=\operatorname{sgn}(d)o$, taken zero for $d=0$, is norming by Gabai.

The original circle-map argument also works if one starts with a smooth representative $F$. Write $D_x(t)$ for the real lift of $F(t\cdot x)-F(x)$ starting at zero, and $E_x(t)=D_x(t)-dt$. Then $E_x$ is periodic and $E_{s\cdot x}(t)=E_x(s+t)-E_x(s)$. Adding $\int_0^1 E_x(t)\,dt$ to $F(x)$ gives a smooth map of weight $d$. When $d\ne0$ its derivative along the action is nonzero even over exceptional fibers and on the boundary, so a level surface is horizontal and has orbifold degree $|d|$ in absolute value. For $d=0$ the integral character factors through the base group and kills cone torsion, giving a vertical representative. The transfer proof covers both cases at once.

[Jiang–Wang–Wu, Theorem 3.1 and the paragraph following it](https://arxiv.org/pdf/math/9610220#page=14) give isotopy to a fiber-preserving homeomorphism for these pieces. The boundary and negative base characteristic exclude their exceptions. A lifted isotopy does not change which plane maps to which. Under an orientation-preserving piece map the signs on base and fiber agree. Preservation of the restricted class makes the change in $d$ precisely the fiber sign. Hence $\operatorname{sgn}(d)o$ is transported exactly. This handles infinite mapping class groups of composing pieces as well.

## Gluing and normalizing

In the universal cover use the dual tree of the lifted JSJ pieces, adding a leaf for each lifted outer boundary. The tree description follows from incompressibility and van Kampen, or the Bass–Serre construction. Let $\mathcal S$ consist of the edge midpoints, including those for leaves. For each piece vertex $v$ let $r_v$ take a midpoint to the first edge midpoint on the path to it from $v$. Transport $f_v$ to that vertex and put
$$
F(s_0,s_1,s_2)=\sum_v f_v(r_v s_0,r_v s_1,r_v s_2).
$$
Three distinct directions occur at most at the median, and a median which is a midpoint gives no nonzero term. Thus the sum has norm at most one. At most four vertices can contribute to the four faces in the cocycle identity, so that identity holds termwise. The restriction to incident planes is exactly the local cocycle. The construction commutes with deck transformations and JSJ-preserving symmetries. This is the relevant cochain argument of [Bucher et al., Theorem 4.1](https://arxiv.org/pdf/1305.2612#page=11). Their qualification about degree-two coboundaries in Remark 4.2 causes no issue, since we glue fixed cocycles.

Label all points on the chosen planes by those planes and extend equivariantly elsewhere. The resulting singular cocycle evaluates on $z$ to $\sum_v 2x(z_v)$, by cutting a Seifert surface transversely along the tori and triangulating each resulting surface with vertices on its boundary, matching subdivisions. Every component has boundary since the original surface was connected with nonempty boundary. Another assignment can use only outer planes, agreeing on outer boundary points. The prism formula for $F$ gives a relative coboundary between the two assignments. Hence the restriction $f$ to the outer planes $G/P$ realizes the same pairing. Since $\|z\|_1=2x(z)$, the preceding gluing inequality is an equality and
$$
\langle f,z\rangle=2x(z)=4g-2=:L.
$$

With the convention of multiplying paths in traversal order, $c(u,v)=f(P,uP,uvP)$ is an ordinary group cocycle. Asphericity and $H^2(X;\mathbb R)=0$ give a primitive for $\delta b(u,v)=b(u)+b(v)-b(uv)$. There is exactly one such primitive with $b(m)=0$ since the abelianization is generated by $m$. The repeated-plane cases $(1,1),(u,u^{-1}),(p,v),(u,p)$ for $p\in P$ give the asserted vanishing, oddness and exact peripheral additivity. A lift defined by a boundary base path fixes the plane $P$. Its induced automorphism preserves $c$ and fixes $m$, hence preserves $b$. Conjugation by $P$ also preserves $b$ directly.

For a triangulation of an oriented Seifert surface with vertices on $T$, choose one boundary base path per vertex. The based edges around a triangle read $u,v,(uv)^{-1}$. Its lifted plane labels are $P,uP,uvP$ up to a common deck motion, so its pairing is the sum of the three oriented $b$-values. Interior edges cancel and the exterior sum is $b(\lambda)$ by additivity on $P$. Thus $b(\lambda)=L$ with the indicated orientation and $b(P)=L\mathbb Z$.

## The diagram and determinant

Regard faces as abstract polygons, allowing repeated visits to crossings. Here is a local check of truncation. In a crossing chart put the horizontal overstrand at height $1$ and the vertical understrand at $-1$. In each quadrant use coordinates
$$
(|x|,|y|,z)=(r(1-t),rt,1-2t),\qquad 0\le t\le1.
$$
The side $r=0$ is the entire crossing interval. Deleting tubes of radius $\epsilon$ leaves
$$
\epsilon/\sqrt{4+r^2}\le t\le1-\epsilon/\sqrt{4+r^2}.
$$
All four corners therefore retain exactly the same crossing arc. Away from crossing charts extend the prescribed heights across abstract faces as graphs with regular collars at strands. Such an extension is obtained by interpolation on edge collars and extension of the remaining real boundary data across disks. A sufficiently thin tube leaves polygonal disks with alternating peripheral and crossing sides. Repeated corners use separate copies in the abstract face.

Choose face indices after selecting a point off the diagram to have index zero. Orient and weight faces so the left-minus-right jump across an oriented strand equals one. Opposite corner sums at a crossing are equal, while the vertical edge signs alternate. Hence the original weighted boundary is precisely $K$. After truncation it is a cycle on $T$ mapping to $[K]$ in the solid tube, because the removed collars give the homology there. In particular its longitude coefficient is one.

Triangulate the polygon of peripheral sides by disjoint diagonals. Expand each ideal vertex back into a peripheral interval, separating incident diagonal endpoints in their cyclic order and choosing distinct feet also on opposite sides of strands. This splits the truncated disks into disks with at most three tether edges and intervening boundary paths. Keep monogons and bigons as single disks. Each diagonal extends through the collar to a tether in the open face except for its feet. Small planar disks about crossings, and narrow regular neighborhoods of the projected diagonals including their feet, can be chosen pairwise disjoint since the family is finite. Thicken in height to balls. Each diagonal disk meets the diagram only in two short strand arcs, and each crossing disk in the displayed crossing. A fixed replacement in these projected markings fits by a disk homeomorphism, so the sum of the individual crossing bounds works for every subset.

Let $s$ count the nonperipheral classes among these edges and let $y_i$ be the value of $b$ on one oriented, based representative of class $i$. Choose one orientation, one pair of endpoint basings, and one comparison to a class representative **per physical edge**. For a nonperipheral edge this gives $b(e)=\sigma_e y_{i(e)}+Lk_e$ with $\sigma_e=\pm1$, $k_e\in\mathbb Z$, by symmetry and the peripheral rule. For a peripheral edge retain only $Lk_e$. Reverse all signs on reversing traversal, even if the edge admits a reversing symmetry. Include each peripheral corner path with its endpoint basings. In a disk relation absorb the peripheral paths into neighboring factors using exact additivity and pad to three factors $U,V,W$ with $UVW=1$. Then
$$
|b(U)+b(V)+b(W)|=|\delta b(U,V)|\le1.
$$
Thus $\|Ay+Lw\|_\infty\le1$ with $A,w$ integral and row $\ell^1$ norms of $A$ at most three. Give the disks their parent face weights $n$. Every diagonal cancels within its face and each crossing edge cancels by the opposite corner sums. Consequently $n^t A=0$ and the $k_e$ terms cancel as well. Only the peripheral boundary cycle remains, so $n^t w=1$. Basing paths cancel on this cycle in $H_1(T)$.

Now $w\notin\operatorname{col}(A)$. Take $r=\operatorname{rank}A$ independent columns and $r+1$ rows on which those columns together with $w$ have nonzero determinant. The integer determinant has absolute value at least one. Replacing the last column by the restriction of $Ay+Lw$ multiplies it by $L$. Expanding there gives
$$
4g-2=L\le(r+1)3^r\le6^r\le6^s,
$$
since each cofactor has row Euclidean norms at most three and $r+1\le2^r$. This includes $r=0$ with the empty determinant equal to one, contradicting $L\ge2$ in that case. This proves the claimed count.

## Scope

The argument gives a statement for every nontrivial classical knot. An exception with $V_K=1$ would obey the same bound. The argument alone establishes neither a Jones-preserving replacement nor primeness or distinctness of resulting knots. It does not decide detection, whether $0<q<\infty$ is possible, or growth of prime exceptions by crossing number or reduced mod-two Khovanov rank.
