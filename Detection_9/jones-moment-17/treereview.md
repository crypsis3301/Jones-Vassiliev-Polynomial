# Verification of the fixed-order tree argument

I reviewed [the target](target.md), [the candidate](branch.md) and [the definitions](free.md) at the supplied snapshot 9886e08473f894aaa4a4941c458e15037a510631 plus local Notes 08–16. I independently reconstructed the proof after seeing the candidate. **The fixed-order theorem, the general negative-piece obstruction and the move-class implication pass review.** The original implication \(V_K=1\Rightarrow K=U\) for all oriented classical knots and the possibility of a finite positive number of nontrivial prime exceptions remain open in this argument.

## Statement and move convention

Fix one even \(k\) from \(12\) through \(26\), with \(x=e^{2\pi i/k}\). Allow ambient isotopies and local replacements of a trivial pair of strands in a parametrized ball by a two-braid of exponent \(\pm k\), and the inverse replacements. Either relative orientation of the strands is allowed. The replacement has the same endpoint matching as the original, so orientations extend uniquely from the exterior and a knot stays a knot. The claim checked is
\[
 |V_J(-x)|\ge 1,\qquad |V_J(-x)|=1\ \Longleftrightarrow\ J\sim_k U
\]
for every arborescent knot \(J\), including composite trees. No arborescence restriction is imposed on the move sequence. For **any** knot \(K\) with \(V_K=1\), if its class under these moves contains such a \(J\), the class contains \(U\). Each order is separate.

## Algebra without a hypothesis on tangle type

Choose \(|A|=1\), \(0<d=-A^2-A^{-2}<1\), \(s=d^2,\ v=1-s\). For \(T=aI+bE\), let \(c=a+db,\ Y=|a|^2,\ Z=|c|^2\). Vertical stacking multiplies \(a\) and \(c\) separately by \(E^2=dE\). With the reduced bracket, equal matchings glue to two circles and different matchings to one, giving \(G=\left(\begin{smallmatrix}d&1\\1&d\end{smallmatrix}\right)\). For a column \(t=(a,b)^t\), \(H=t^*Gt\) and \(sP=dH=Z-vY\). A vertical half twist after ignoring a unit phase multiplies by \(I+A^{-2}E\), so it fixes \(a\) and multiplies \(c\) by \(1+dA^{-2}=-A^{-4}\). Interchange of \(a,b\) also preserves \(H\). Adjacent twists on the four boundary points generate changes of marking, by moving the points on the sphere along a braid and decomposing it into adjacent exchanges. Any extra mirror conjugates the bracket coefficients and leaves \(H\) unchanged. Hence \(P\) is marking invariant, with \(P=1\) on rational pieces. At \(A^{-4}=-x\), \(k\) half twists act by a scalar of modulus one on the whole two-dimensional skein module. Writhe factors have modulus one too. This proves move invariance of the modulus on arbitrary knots.

For compatible markings on two sides giving the bilinear gluing \(t_1^tGt_2\), the Gram matrix on \(\bar t_1,t_2\) has determinant \(-v|\det(\bar t_1,t_2)|^2\). Its diagonal is \(H_1,H_2\), so
\[
 |V_K(A^{-4})|^2=sP_1P_2+v|\det(\bar t_1,t_2)|^2.
\]
If each \(P_i=-u_i<0\), substitution of \(vY_i=Z_i+su_i\) in \(sP_{\rm stack}=Z_1Z_2-vY_1Y_2\) gives
\[
 -vP_{\rm stack}= Z_1Z_2+u_1 Z_2+u_2 Z_1+s u_1u_2.
\]
Consequently \(u_i\ge C>0,\ sC\ge v\) propagate the same bound through every binary stack. With one rational child of \(Y=y\ge1\), the negative magnitude becomes \(u(s+vy)+vY(y-1)\ge u\). These tests on \(y\) are made in the actual stacking marking. The condition \(sC^2>1\) therefore gives strictness for every gluing of two such outputs, even with arbitrary intervening changes of marking. All pieces must use the same parameter. This argument uses no rationality of the negative inputs and no finite-order specialization.

## Geometric orbit and its lifting to moves

Take \(A=\exp(i(\pi/4-\pi/(2k)))\) times \(i\) so \(A^{-4}=-x\) and \(d=2\sin(\pi/k)>0\). In the positive disk use \(z=\sqrt v\,a/c\). The vertical twist \(T\) and quarter turn \(S\) send \(z\) to \(x^{-1}z\) and \((\sqrt v-z)/(1-\sqrt v z)\). The latter is an orientation-preserving involution interchanging \(0,\sqrt v\), hence the half turn around their midpoint. Their distance \(D\) satisfies \(\cosh(D/2)=1/d\). An equilateral triangle of side \(D\) has angle \(2\pi/k\), by \(\cosh D/(1+\cosh D)=1-s/2\). The small triangle at \(0\), the midpoint and the center has angles \(\pi/k,\pi/2,\pi/3\). Take the side reflections with the shared side between the first two vertices, choosing the triangle on the side giving the desired rotation sign. Their pair products generate the orientation-preserving group, so its presentation is
\[
 \langle S,T\mid S^2=(ST)^3=T^k=1\rangle.
\]
The reflection tiling has one orbit of equilateral vertices also under this index-two group, since a reflection fixes the initial vertex \(E=0\). The \(2k\) small triangles incident there give stabilizer \(\langle T\rangle\) in the orientation-preserving group. This uses the general reflection presentation and fundamental domain in [Funar–Kohno, p. 13](https://arxiv.org/pdf/0907.0568#page=13). Their Proposition 3.4 concerns the subgroup from squared braid generators. The disk computation here directly identifies the full rotations used in the proof.

Every marked rational piece is a word in \(S,T\) on \(E\). Adjacent half twists at any side are conjugated by a quarter turn or its powers. See [Kauffman–Lambropoulou, Note 1](https://arxiv.org/pdf/math/0311499#page=8) and [Lemma 3](https://arxiv.org/pdf/math/0311499#page=15) for the boundary-image and twist descriptions. At \(A=e^{\pi i/4}\) the projective pair \((p,r)=(a,A^2b)\) transforms by
\[
 S(p,r)=(-r,p),\qquad T(p,r)=(p,r+p).
\]
Thus \(S^2,(ST)^3\) preserve each rational slope, including infinity. The slope ratio is \(A^{-2}a/b\) at this parameter by [Sikora, §6 and Corollary 19](https://arxiv.org/pdf/2005.08162#page=14), whose \(q=-A^4=x^{-1}\) equals one here. [His §2.1](https://arxiv.org/pdf/2005.08162#page=4) identifies equal slopes with isotopy rel boundary for unframed rational tangles. These two relators therefore act by isotopies on all rational inputs.

If two words have the same vertex, their quotient fixes \(E\), hence equals a power of \(T\) modulo the displayed relators. A power of \(T\) on \(E\) only adds curls. Inserting or deleting any conjugate of a relator is legitimate on rational tangles. For \(T^{\pm k}\) the local strands in a boundary collar realize a single move, with the outer word carrying the ball along. This argument proves equivalence of the actual tangles associated to the same vertex. Evenness ensures their endpoint pairings agree. No classification by the Jones specialization on general tangles is being assumed.

## The two distance thresholds

For a rational vertex at distance \(L\) from \(E\), \(\sinh^2(L/2)=vY/s\). The first neighbors have \(Y=1\), represented by \(T^j I\). Every vertex has an open disk of radius \(D/2\) inside its union of incident small triangles, since the opposite sides lie on perpendicular bisectors of incident edges. These disks are disjoint, so distinct vertices have distance at least \(D\). For a vertex with \(L\ge D\), take the outgoing edge nearest the direction to \(E\). Its angular error \(\alpha\) is at most \(\pi/k\). The cosine law gives a strictly closer neighbor because
\[
 \cos\alpha\ge\cos(\pi/k)>1-s/2=\tanh(D/2)\coth D\ge\tanh(D/2)\coth L .
\]
In particular points at distance \(D\) really are first neighbors. Minima in nonempty residual vertex sets exist by local finiteness.

After a rotation about \(E\), a step out of a first neighbor \(I\) leads to \(S T^m I\) at angle \(2m\pi/k\) from the back edge. Directly rotating the braid column \((1,(x^m-1)/d)\) gives
\[
 Y=\sin^2(m\pi/k)/\sin^2(\pi/k).
\]
The residues \(0,\pm1\) return to the first two levels. The smallest further value is \(a_*=4-s\) at \(\pm2\). Its representatives pair like \(E\), since a rotated even braid does and twists about \(E\) preserve that matching. For the next minimum, the closer neighbor must be a first neighbor or one of these \(\pm2\) vertices. In the first case the smallest possible value is \(b_*=(3-s)^2\) at \(\pm3\). In the second case the \(\pm2\) vertex is the opposite tip of the rhombus made from two adjacent equilateral triangles, one with tip \(E\). The common edge joins two first neighbors. From the opposite tip these directions are at \(\pm\pi/k\) about the ray to \(E\). The next two rays, at \(\pm3\pi/k\), cross into the next equilateral triangles on the two sides. Their endpoints are reached by taking three angular steps from the back edge at the corresponding first neighbor. This gives \(b_*\) again, and the cosine law orders all remaining directions at least as far away. The proof works for every even \(k\ge12\).

## Topology and induction

The tree can be understood via [Futer–Guéritaud, Definitions 1.2–1.4](https://arxiv.org/pdf/math/0610775#page=2), who use *generalized arborescent* when composites are included. A band with \(d'>0\) holes gives a cyclic chain of \(d'\) ports with two parallel arcs between successive ports. Twists can be moved into the port markings. A chain with \(d'>3\) splits into trivalent chains by enclosing two consecutive ports and their joining strands in a sphere meeting the remaining strands four times, then iterating. A bivalent piece is a collar and a univalent piece a rational matching. The isolated band boundary is a two-braid closure and admits two rational leaves. Equivalently ordinary sums, rotations and closures give these trees by taking each binary stack as a trivalent port and the closing matching as a leaf. Rerooting at any internal edge just groups the cyclic connections as a stack in the corresponding marking.

At a vertex each incident branch consists of two arcs, since a circle already inside a branch would be a separate component. Two \(E\)-pairings would close a component using the seam between them, separate from the third branch. Thus at most one is possible, and the \(E\)-closure of a branch is a knot precisely for either of the other two pairings. The distinction between *pairing like* \(E\) and *being* \(E\) is essential.

For two rational leaves re-mark the first as \(E\) and transfer the map to the second. Its pairing differs from \(E\), so \(Z=s+vY\ge1\), with equality precisely for the braid alternative. Its \(E\)-closure is a plat of a two-braid, removable by successive curls. For more leaves replace a \(Y=1\) leaf by its braid, which joins the adjacent strands through a collar. This is absorbed in the marking, removing a leaf and a vertex. For \(Y=0\), replace the leaf by \(E\). It caps one end of each other branch. A sphere across their remaining seam meets the knot twice, and capping each cut yields the two \(E\)-closures. These are knots with leaf counts \(n_1+1,n_2+1<n_1+n_2+1\). This also follows from [Futer–Guéritaud, §3, steps (1)–(3)](https://arxiv.org/pdf/math/0610775#page=16). Jones moduli multiply. If both become unknotted by moves, their sum does too. At each move on one summand take the connected sum along a small arc outside its move ball, possible by isotopy of the summing site along the oriented knot. This gives the same move on the sum and allows rechoosing the site at each step. Thus equality lifts through the reductions.

For three remaining large leaves the ordered lower bounds on \(y_i=Y_i\) are \(a_*,b_*,b_*\). The reduced vertical trace sends \(I,E\) to \(d,1\) and hence equals \((\prod c_i-v\prod a_i)/d\). The reverse triangle inequality gives a lower bound
\[
 \frac{\sqrt{\prod y_i}}{d}
 \left[v-\prod_i\sqrt{v+s/y_i}\right].
\]
Both factors are increasing in each \(y_i\) once positivity at the three minima is verified. For at least four leaves an internal cut has at least two leaves on each side. At every pair of leaf children direct substitution gives
\[
 -P=v(y_1-1)(y_2-1)-1\ge C=v(a_*-1)(b_*-1)-1 .
\]
Every further stack uses two negative outputs or one negative output and a rational factor of \(Y\ge1\). The general obstruction proves strictness. The converse to the equality implication follows from move invariance alone.

## Interval checks and scope

I recomputed rational intervals with integer arithmetic. For \(t=31415926/(10^7 k)\), \(T=31415927/(10^7 k)\) take \(l=4(t-t^3/6)^2,\ h=4(T-T^3/6+T^5/120)^2\) using the alternating sine bounds. Set \(a=4-h,\ b=(3-h)^2,\ C_0=(1-h)(a-1)(b-1)-1\). For a nonnegative rational \(p/q\) use \(R(p/q)=j/10^9\) with \(j\) the least nonnegative integer satisfying \(qj^2\ge10^{18}p\). The columns below are downward truncations of
\[
 \frac{b[1-h-R(1-l+h/a)(1-l+h/b)]}{R(h/a)},\qquad
 \frac{l C_0}{1-l},\qquad l C_0^2 .
\]
All numerators are positive and each column bounds the corresponding expression from below.

| \(k\) | Three leaves | \(sC/v\) | \(sC^2\) |
|---|---:|---:|---:|
|12|1.211705|4.365553|38.121331|
|14|1.290223|3.554769|41.032691|
|16|1.284214|2.902726|39.777761|
|18|1.241391|2.394888|36.773678|
|20|1.183974|1.999977|33.254665|
|22|1.122431|1.690265|29.783168|
|24|1.061673|1.444498|26.587329|
|26|1.003912|1.247025|23.738242|

For arbitrary \(K\) with \(V_K=1\) and \(K\sim_k J\) arborescent, move invariance gives \(|V_J(-x)|=1\), hence \(J\sim_k U\) and \(K\sim_k U\). In fact only \(|V_K(-x)|=1\) is needed. The usual summand claim also holds. Every factor of a Laurent product equal to one is a monomial up to sign. The knot identities \(V(1)=1,\ V'(1)=0\) fix sign and exponent. The latter follows by differentiating the oriented skein relation at one at a knot crossing, using that its smoothing has two components and value \(-2\). Thus the derivative is unchanged by crossing changes.

The conditional large-order propagation in the candidate is sound. For two negative children with at least two leaves each, one has a knot as its \(E\)-closure. Adding its closing leaf gives a smaller tree, so an inductive modulus bound gives \(Z_1\ge1\) after numbering the children appropriately. Then \(u\ge u_2/v\). This conditional step alone leaves the small-tree and final-cut bounds for large orders unresolved. [Stoimenow, Corollary 4.1 and Example 4.1](https://stoimenov.net/stoimeno/homepage/progs/ntrivodd.pdf#page=16) concern ordinary Montesinos nontriviality and the limits of extending coefficient arguments. Neither is used as a premise here.

The finite list cannot detect all nontrivial knots. A two-braid of exponent \(1+\operatorname{lcm}(12,14,\ldots,26)\) closes to a knot and reduces to exponent one at each listed order, while its determinant is the exponent by evaluating the trace at \(d=0\). This example fails the ordinary unit condition. I verified no strict exclusion against the entire frozen comparison class and infer no change in attainable crossing numbers, reduced mod-two Khovanov ranks or the count of oriented prime units through \(N\) crossings.
