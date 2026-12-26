# Checking the JSJ bound from nine tethers

I read [the target](target.md), [the proposal](explore.md) (SHA-256 beginning `09c49868f3a07846`) and the relevant parts of [the standalone paper](../prime-jones-distribution/prime-jones-distribution.tex) at the supplied snapshot `9886e08473f894aaa4a4941c458e15037a510631`. The paper's digest matches the target. I used no previous review.

**Verdict.** The three bounds hold. The hyperbolic bound improves to \(2b_4\) for the oriented pair equivalences in this problem. I give the verification below, in particular a finite-chain proof of the injectivity needed in the determinant argument.

Fix a diagram of a nontrivial oriented prime knot in the oriented \(S^3\). Take the vertical crossing intervals and one simultaneous collection of face diagonals as in the paper. Let \(b_k\) be any integer upper bound on the number of classes of lists of at most \(k\) of these nonperipheral arcs, oriented and ordered, allowing repetitions. Equivalence requires a single oriented pair homeomorphism matching all slots. One can use the displaced sites throughout, since every argument only needs the individual homotopy classes with free ends on the boundary, transported by the same map. For a minimum diagram the paper's simultaneous placement gives
\[
 b_k=1+k(2k)^k a_{Ck}(K).
\]
Indeed each nonempty list has a support of at most \(k\) distinct arcs. After identifying the unordered support with a fixed representative, record the length and for each position its arc and sign. Displacement of the crossing intervals can also be done by a simultaneous isotopy in disjoint crossing boxes missing the diagonals.

Write \(B=b_9\). Counting only pieces and taking the piece incident to the outer boundary as root, an explicit bound is
\[
 \#\{\text{pieces}\}\le\sum_{j=0}^{B-1} D^j,\qquad
 D=\max\left\{1,2B,1+\left\lfloor (B+1)3^B/2\right\rfloor\right\}.
\]
Here \(B\) itself bounds the numbers of list classes at lengths at most three and four. The piece types and rooted tree are given by [Budney, Theorem 4.18](https://arxiv.org/pdf/math/0506523#page=20). A torus knot piece has no children and a cable space has one.

## A relative cocycle seen on the diagram

Put \(X=S^3\setminus\operatorname{int}\nu K\), \(T=\partial X\), \(G=\pi_1X\). In the lifted JSJ tree append a leaf at each plane over \(T\). Fix a vertex \(v\) over a piece \(V\), with stabilizer \(H\). Directions at \(v\) are its incident planes. The projection of any plane is the first incident plane towards it. A lifted outer endpoint determines a leaf. We need an \(H\)-invariant real alternating cocycle \(f\) on triples of directions giving a nonzero class on \((V,\partial V)\). Evaluate on labels of lifted vertices, labeling the boundary by its planes and extending equivariantly.

* For Seifert pieces take cyclic order on the ideal boundary points of the base. Boundary plane stabilizers contain the fiber and project to the base cusp stabilizers. The surface covers in the paper exist by killing torsion in the free products of the cyclic factors as described there. Every base has negative orbifold Euler characteristic. On a surface cover \(F\) the pulled-back oriented bundle has a section since \(H^2(F)=0\). Evaluating on the section gives \(-2\chi(F)>0\) by truncating ideal triangles, each of which contributes one. Thus the downstairs class is nonzero, even when the knot's linking character vanishes on the regular fiber.
* For hyperbolic pieces take a class \(\chi\in H^1(\partial V;\mathbb R)\) outside the image of restriction. That image is isotropic by evaluating cup products on \(\partial[V,\partial V]\), while the boundary pairing is nondegenerate. On representative planes choose heights \(h\) with the prescribed increments under their stabilizers. Translate by a single chosen deck element per remaining plane. Then \(c(g,D)=h(gx)-h(x)\) for \(x\) on \(D\) is constant there and satisfies the action cocycle rule. The action of \(H\) on unordered pairs of distinct planes is free. Indeed distinct parabolic points have trivial common stabilizer in this torsion-free cusp action, and an exchange would have square in the common stabilizer. We can therefore impose
\[
 q(gD,gE)=q(D,E)+c(g,D)-c(g,E)
\]
on an alternating real function, starting with one value per orbit. Put \(f=\delta q\). On vertices represented equivariantly by boundary points the absolute primitive \(h(y)-h(x)+q(D_x,D_y)\) is invariant and restricts to \(\chi\). Thus the relative class is the nonzero connecting image of \(\chi\).

Let \(Y\) consist of \(T\), the off-torus arcs and the truncated face disks, including all subdivisions by the chosen diagonals. Use one finite triangulation of \(X\) respecting this diagram and the cutting tori. For instance the local patches in the paper and a tame drawing admit a piecewise semialgebraic model, so [compatible triangulation](https://indico.ictp.it/event/a04204/session/10/contribution/7/material/0/0.pdf#page=10) applies. Choose PL representatives of the JSJ tori and subdivide. Write \(M=\widetilde X/H\), \(Y_H\) for the full preimage of \(Y\). The chosen piece embeds in \(M\) as a compact copy of \(V\), inducing an isomorphism on \(\pi_1\).

Here are the support details. For a subcomplex \(A\supseteq\partial M\), simplicial cochains of finite support on \((M,A)\) identify via oriented barycentric dual cells with finite cellular chains of complementary degree on a deformation retract of \(M\setminus A\). Indeed the block of each simplex outside \(A\) is a ball since the simplex is interior, with facets indexed by cofaces of codimension one and incidence signs dual to those of the primal complex. The blocks are finite by local finiteness. Their union is the subcomplex spanned by barycentres of simplices outside \(A\). Delete the barycentric coordinates belonging to \(A\) and renormalize the rest to obtain the retraction, with linear homotopy. This is the relative finite-support version of [dual cell calculations in Hatcher, §3.3](https://pi.math.cornell.edu/~hatcher/AT/ATch3.pdf#page=48).

1. Extension by zero from \((V,\partial V)\) to \((M,\partial M)\) keeps each participating dual block unchanged. It acts by inclusion on \(H_1\), an isomorphism by the preceding \(\pi_1\) observation and boundary collars. The new class is nonzero.
2. Restricting to \((Y_H,\partial M)\) is injective in degree two. Its kernel on cochains is the finite-support complex for \((M,Y_H)\), whose degree-two cohomology is \(H_1(M\setminus Y_H;\mathbb R)=0\). To see the vanishing, identify the interior downstairs with \(S^3\setminus K\). Away from the poles, the deleted set in each vertical fiber consists of one graph point except over a crossing, where the whole closed gap is deleted, including the knot endpoints. Thus the upper component contracts to the upper pole by increasing height by \(t/(1-t)\) and fixing that pole, extending at \(t=1\) since heights are bounded below there. The lower component contracts similarly. All lifted components are copies of these. Restriction on finite cochains is onto by extending the coefficients by zero, so the exact sequence applies.

To represent the extension, label lifted vertices on cutting and outer planes by their planes and remaining vertices equivariantly by a plane incident to their own piece. Project labels to \(v\). On other pieces every simplex projects to one direction, giving zero. We may now relabel off \(T\) equivariantly. In particular orient each off-torus arc once and give every interior subdivision vertex the outer plane of its initial endpoint. The prism comparing two systems has finite support modulo \(H\). For each of finitely many edge types modulo \(G\), take the hull of the old and new plane labels in the tree, using edge midpoints. A prism term can be nonzero only if a translate of that finite hull contains \(v\). For each vertex \(u\) in the hull the set of elements taking \(u\) to \(v\) is empty or one left \(H\)-orbit. This argument also applies to triangle values and to alternating edge values vanishing on equal directions. Boundary labels stay fixed.

On each lifted characteristic disk sum over its subdividing triangles. With a fixed direction \(o\) use \(\delta f(o,\cdot,\cdot)=f\) on that disk. The interior edges cancel. Torus sides are constant in labels and only one transition remains per off-torus side. This gives exactly \(f(d_1,d_2,d_3)\) for the three successive projected corner labels, and zero for a bigon or monogon. Repeated boundary incidences are counted in the characteristic disk. If these sums are integrals of a finite-support coboundary on the polygonal complex, the original restricted simplicial cochain is also exact with finite support. Put each prescribed edge value on one subedge and subtract its coboundary. The residual has sum zero on each disk, hence is a relative coboundary on that disk by \(H^2(D^2,S^1;\mathbb R)=\mathbb R\). These primitives vanish on the disk boundaries and are required on only finitely many disks.

In particular some triangle has three distinct directions. Its three outer leaves have median \(v\), and all three arcs are nonperipheral since a peripheral path lifts with both ends in one outer plane. This works separately at every piece.

## Depth and the hyperbolic case

By [JSJ uniqueness, Hatcher, Theorem 1.9](https://pi.math.cornell.edu/~hatcher/3M/3M.pdf#page=15), arrange a pair map to preserve the JSJ family. A homotopy with ends free on \(T\) preserves the ordered pair of outer planes up to simultaneous deck translation, by lifting the homotopy. Thus the geodesic segment of each oriented side is preserved up to a deck translation that may depend on the side. On the first side, ordered from leaf 1 to leaf 2, the distance of the median from leaf 1 equals
\[
 (d_{12}+d_{13}-d_{23})/2,
\]
where \(d_{ij}\) are the three side lengths in the tree. The ordered triple therefore determines the marked position on the first path under any comparison. The quotient position is carried by the induced map of the rooted tree. This bounds the number of depths by \(b_3\).

For hyperbolic \(V\), choose a fixed oriented side through \(v\) from the preceding construction. Append the triple for each child to this same side. For equal list types the child is transported, and after a deck correction the first path is fixed pointwise. Thus \(v\) and two distinct incident planes are fixed. By [Mostow–Prasad rigidity](https://lazarovich.net.technion.ac.il/files/2022/07/minicourse_hyperbolic_3_manifolds-3.pdf#page=4), a lift of an isometry realizes the resulting automorphism of \(H\), choosing the lift to remove any inner discrepancy. Its action on parabolic points agrees with the plane permutation by their stabilizers. Normalize the two fixed points to \(0,\infty\).

In fact the torus \(T_0\) under the fixed plane at \(\infty\) has homology action \(\pm I\). The adjusted map extends to an oriented homeomorphism of \(S^3\) by isotopy extension, fixing \(V\) setwise and hence preserving both sides \(A_1,A_2\) of \(T_0\). By Mayer–Vietoris,
\[
 H_1(T_0;\mathbb Q)\ \simeq\ H_1(A_1;\mathbb Q)\oplus H_1(A_2;\mathbb Q).
\]
Both summands have rank at least one since \(\chi(A_i)=\chi(T_0)/2=0\). The two complementary kernel lines are invariant, so primitive integral generators on them are taken to themselves up to signs. The signs agree since the torus orientation is preserved. Thus the induced action on the cusp translation lattice is \(\pm I\). An isometry fixing \(0,\infty\) acts by a linear or conjugate-linear scalar on \(\mathbb C\), so its action on a real basis forces \(z\mapsto z\) or \(z\mapsto -z\). For a fixed representative of each four-slot type there are at most two images of its child. This proves \(2b_4\), in particular the proposed \(6b_4\).

## The composing case

Let \(V=S^1\times F\) where \(F\) is a disk with \(r\ge2\) holes, and \(L=2r-2\). Write \(D\) for directions at \(v\) and \([d]\) for the incident quotient edge label. The order cocycle \(f\) admits an \(H\)-invariant alternating primitive \(q\) in \(\mathbb R/L\mathbb Z\) on all of \(D^2\). Here is a check of the construction.

Triangulate the punctured sphere by \(L\) positive ideal triangles. One can start with the two triangles of the three-punctured sphere and insert additional punctures inside faces. Choose edge values summing to one per triangle by eliminating leaves of a dual spanning tree, starting with zero outside that tree. The final equation follows by summing, since \(L=0\) in the coefficient group. Lift to the geodesic triangulation in the disk and subtract \(f(o,\cdot,\cdot)\) on edges. Each closed finite walk now has sum zero. It splits into backtracks and simple cycles, and each simple cycle bounds an ideal polygon tiled by finitely many triangles, since each has area \(\pi\) and the polygon has finite area. The lifted edge graph is connected by finite face adjacency paths. Integrate to a vertex potential, use its differences on all pairs, then add the subtracted primitive back. Any two extensions differ by a vertex coboundary vanishing on a connected graph, hence coincide. This proves invariance by uniqueness.

For any two invariant primitives the difference has form \(u(e)-u(d)\) on pairs. Each deck element changes \(u\) by a constant, defining a character vanishing on all boundary stabilizers. Those generate \(H\), since the boundary loops generate the planar base group with appropriate basing paths and the fiber belongs to every stabilizer. So \(u\) factors through the labels. By [Jiang, Wang and Wu, Theorem 3.1 and the following paragraph](https://arxiv.org/pdf/math/9610220#page=14), the piece map is isotopic to a fiber-preserving map. None of the exceptions applies to this product with negative Euler characteristic base. Its base map preserves or reverses order, seen by a lifted triod approaching three cusps. The isotopy keeps the action on boundary planes. For a lift \(\Phi\) of a comparison preserving \(V\) this proves
\[
 q_{\Phi u}(\Phi d,\Phi e)=\epsilon q_u(d,e)+\psi([e])-\psi([d])
\]
at every lift \(u\) of \(V\), where \(\epsilon=\pm1\) and \(q_u\) denotes the deck transport of \(q\). The same \(\psi\) works at all lifts because \(\Phi g\Phi^{-1}\) is a deck transformation for every \(g\in G\).

At a lift of the composing piece, a turn is the ordered pair of incoming and outgoing directions of an oriented tree geodesic. Call it active if it occurs on a side at the median of a lifted diagram triangle. Include both orientations and all deck translates. For each label used at such a turn choose once an oriented side exiting via that label, retaining the triple marking the turn. Let \(p_i\) sum \(q_u\) on all visits over \(V\) along that reference up through its marked turn at label \(i\). Its first visit enters through the parent label 0, using the outer edge at the root. In the quotient tree, every excursion between consecutive visits departs and returns via the same label, even if the lifted directions or the lifted vertices differ. The intermediate terms therefore cancel, giving \(\epsilon p_i+\psi(i)-\psi(0)\) for the transported sum.

For a turn \(d\to e\) of labels \(i,j\) compare the ordered triple marking that turn followed by the two chosen reference triples. Equal lists carry all three marked positions by the distance formula. In particular if the label permutation is \(\sigma\), the transported first reference is the chosen one for \(\sigma(i)\) at the level of the marked tree path, and similarly for \(j\). Hence \(p_{\sigma(i)}=\epsilon p_i+\psi(i)-\psi(0)\) for the compared label, with the analogous identity for \(j\). This is sufficient even when \(i=j\). There is no assertion about references absent from the comparison. Consequently
\[
 q'_u(d,e)=q_u(d,e)+p_i-p_j
\]
is transported up to sign for the compared turns. Arbitrary values on unused labels extend this correction, preserving \(\delta q'=f\bmod L\). There are at most \(b_9\) nonzero residues up to sign on active turns.

Finally choose real representatives \(y_1,\ldots,y_s\) of those classes. Assign each active ordered pair its signed column, or zero for residue zero. For a nonzero self-opposite residue choose one of the two orientations per unordered \(H\)-orbit and negate on reversal. A swapping element would square to a simultaneous stabilizer in the surface group, which is trivial for distinct parabolic points. Torsion-freeness and trivial action of the fiber exclude that swap. This handles in particular \(L=2\).

Use all triangular disks in \(Y_H\) centered at \(v\) as rows of a matrix, now denoted by \(M\). There are finitely many by the hull argument. The cyclic boundary sums satisfy
\[
 My+Lw=f,\qquad w\text{ integral},\qquad \|M_{\mathrm{row}}\|_1\le3.
\]
If \(w\) were in the real column space then \(Mz=f\) for real \(z\). Use the corresponding signed \(z\)-values on all active pairs of projected directions and zero elsewhere. This gives a finite-support edge cochain by the hull argument. Its cyclic sums vanish on repeated directions by alternation, including monogons and bigons. On the remaining disks they equal \(f\). The disk calculation above then contradicts the nonzero restricted class. Therefore \(w\) lies outside the column space. Take \(k=\operatorname{rank}M\) independent columns and append \(w\) on a nonsingular set of \(k+1\) rows. The absolute determinant is at least one, and replacing the last column by \(f\) scales it by \(L\). Expansion in that column and Hadamard's inequality yield
\[
 2r-2=L\le (k+1)3^k\le (b_9+1)3^{b_9}.
\]
The empty-minor convention covers \(k=0\).

This proves the claimed restriction on the tree. For any fixed \(S\), the paper's positive-upper-mean reduction bounds \(a_{9C}\) on its selected positive-share family, so the piece count there is uniformly bounded too. The argument leaves the pieces and gluing maps variable. It supplies no estimate on numbers of types at a crossing cutoff, on crossing numbers themselves, or on reduced mod-two Khovanov ranks. The all-genus mean and detection questions remain open in this argument.
