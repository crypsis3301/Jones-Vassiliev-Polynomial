# Connectivity at every rational length

I checked [unroll.md](unroll.md) against the local copy of [Kotelskiy, Watson and Zibrowius, *On mutation invariance in Khovanov homology*](https://arxiv.org/pdf/2602.23442) (KWZ), including the arrows and signs on page 17. The starting material included the proposed determinant argument. The signed deformation works over any field. The following proof stays in the marked cobordism category until after moving the dot.

## Statement and scope

Let $T$ be a classical pointed Conway tangle, possibly with closed components, over a field $k$. If a component of either $\widetilde{\mathrm{Kh}}(T;k)$ or $\widetilde{\mathrm{BN}}(T;k)$ has underlying rational curve $r_n(s)$, then $x(T)=x(s)$ for every $n\ge1$, allowing any positive finite rank local system. This strengthens the odd-length implication of [KWZ, Theorem 3.22](https://arxiv.org/pdf/2602.23442#page=19). It does not guarantee that such a component exists. In the Kh case KWZ Theorem 3.19 and Remark 3.20 already reduce to the prescribed rank-one systems after separating multiplicities. Nothing about the BN argument assumes a classification of its other components.

By KWZ Corollary 3.7 and Definitions 3.14–15, apply the inverse boundary reparametrization taking $s$ to zero. This acts on both endpoint matchings by the same permutation. Now $Q_0$ is the black object $B$ pairing $*$ with $e_3$. Suppose $T$ pairs $*$ with $e_1$ or $e_2$.

## Moving a dot over the polynomial ring

Specialize $G=0$ in the **diagram** cube of KWZ §§2.1–2.2. Let $X_a$ mean a dot at $a$, and $J|_{C^i}=(-1)^i$. Keep the original cohomological degrees to define $J$, then take the total direct sum over $k[t]$, with ordinary commuting parameter $t$. The endomorphism
\[
 \partial_a(u)=d+uJX_a,\qquad u\in\{t,-t\},
\]
squares to zero since $X_a^2=0$, $dX_a=X_ad$ and $dJ=-Jd$.

For points $a,b$ on opposite ports of a strand at a crossing, let $h$ reverse the cube edge at that crossing with its original edge sign, zero on the other half. The original square signs also cancel the mixed terms with a reversed edge. The two-saddle neck cut and dot slide give
\[
 h^2=0,\qquad dh+hd=X_a+X_b,\qquad hX_a=X_bh .
\]
The first dot identity is [KWZ Lemma 6.2 at $G=0$](https://arxiv.org/pdf/2602.23442#page=33). The second follows since both ports meet the same saddle surface. Both survive the relation killing dots adjacent to $*$. Compare [Lipshitz–Sarkar, Definition 1.2 and Theorem 4.2, especially equation (4.5)](https://arxiv.org/pdf/1910.04246#page=20) for the mod-two construction and basepoint move. Here the polynomial coefficient ring retains torsion lost upon passing to Laurent series.

Using $Jh=-hJ$ gives
\[
 (1-uJh)\partial_a(u)=\partial_b(-u)(1-uJh).
\]
Indeed the linear terms agree by $X_a-hd=dh-X_b$ and the quadratic terms are $hX_a$ and $X_bh$. The inverse is $1+uJh$. Starting at the end joined to $*$ and walking the strand back to $*$ gives a polynomial isomorphism to the undeformed differential, since $X_*=0$. This works even if a crossing is met more than once. Plain null-homotopy of $X_a$ alone would be insufficient.

## Evaluation and homotopy

Apply $E=\operatorname{Hom}(B,-)$ in the additive marked category at $G=0$, using all quantum degrees. Delooping gives the same functor on the two-object algebra $A=\mathcal B/(G)$ by [KWZ Lemma 2.5 and Theorem 2.8](https://arxiv.org/pdf/2602.23442#page=6). Here $D=S^2$, $S^3=0$, and
\[
 E(B)=k\{1,X\},\quad X=D_\bullet,\quad X^2=0,\qquad E(W)=k\{S\}.
\]
The dot at either candidate end on $B$ is $D_\bullet$. On $W$ it is zero or $D_\circ$, both acting as zero on $E(W)$. Delooping acts on disjoint circles and commutes with the endpoint dot. Thus **after evaluation** this dot is precomposition by $D_\bullet$ throughout. This proves the needed identification directly, with no compatibility of an abstract gluing isomorphism required.

Equivalently, close with $Q_0$ and quotient the marked circle by its dot. Then $B$ leaves one free circle and $W$ none. The merge sends $1\mapsto1,\ X\mapsto0$, and the split sends $1\mapsto X$ by the Frobenius coproduct followed by the marked quotient. These are exactly the two postcompositions by $S$. They and the dot and identities generate $A$. This also checks the closed interpretation of [unroll.md](unroll.md).

Write $X$ for the precomposition operator. All evaluated maps commute with $X$. A degree-zero chain map respects $J$, and for a homotopy $H$ of degree $-1$, $JH=-HJ$, so
\[
 (d'+tJ'X)H+H(d+tJX)=d'H+Hd .
\]
Thus original graded chain homotopy equivalences, first reduced modulo $G$, remain homotopy equivalences of the differential modules. This uses reduction of actual homotopies, with no flatness assumption on reduction. By the dot move the deformed evaluation of $\Delta(T)/G$ has free homology. The same holds for $\Delta_1(T)/G$, a direct sum of two shifted copies since the cone map vanishes. The usual odd shift negates both $d$ and $J$. Hence every individual curve summand has torsion-free deformed homology by KWZ Theorem 2.30 and Notation 2.31.

## The contradiction, including even lengths

By [KWZ Definitions 2.24 and 3.12](https://arxiv.org/pdf/2602.23442#page=17), the horizontal rational summand has $N=2nm>0$ black generators for a rank-$m$ local system. Every arrow is a matrix times $D$ or $S^2$. After reduction and evaluation the differential is $XU$ where $U$ strictly raises original cohomological degree. Order by this degree. The deformed differential is zero on the $X$ terms, and from the $1$ terms to the $X$ terms its matrix is
\[
 U+tJ,\qquad \det(U+tJ)=\pm t^N .
\]
It has zero kernel and nonzero torsion cokernel. Matrix monodromy cannot change the diagonal. This contradicts torsion-freeness and proves the statement.

For the prescribed Kh system the top row $a_j$ and bottom row $b_j$ of Definition 3.12 split modulo $G$ by replacing $a_j$ with $a_j-b_{j-1}$ for $j>1$. The two end coefficients are $-1,+1$ and cancel under this change. For $n=1$ the two arrows already cancel. Each length-$n$ path has deformed matrix with unit subdiagonal and alternating $\pm t$ on the diagonal, giving $k[t]/(t^n)$. At $n=2$ the undeformed dot on one path is null-homotopic by the reverse identity, yet the deformed cokernel is $k[t]/(t^2)$. This tests precisely the limitation of using only the first dot action.

## Additional check on the filling formula

For a rational filling of slope $v$, in coordinates where it is horizontal, let $N(v)=\sum_\eta \ell_\eta |\det(v,s_\eta)|$ using primitive vectors and counting standard Kh components with multiplicity. Reduce at a point on the filling arc incident to $*$ and use the dot on the other filling arc in the deformation. The deformed marked closure has total homology
\[
 k[t]^{N(v)} \oplus
 \bigoplus_{\eta\ \mathrm{rational},\ s_\eta=v} k[t]/(t^{\ell_\eta}).
\]
Here are details allowing the formula even over fields other than $\mathbb F_2$.

* First work over $\mathbb F_2$ with a standard individual curve $\eta$. Put $M=\operatorname{Mor}_{\mathcal B}(B,C(\eta))$. Its terms are free over $k[G]$. By the two-term resolution $r_1(0)=\operatorname{Cone}(G:B\to B)$ with shifts, $M/GM=E(C(\eta)/G)$ computes $\operatorname{Mor}(r_1(0),\eta)$ up to a common grading shift. [KWZ, *Thin links and Conway spheres*, Lemmas 6.7 and 6.10](https://arxiv.org/pdf/2105.06308#page=32) give thin homology for a transverse component and zero for a horizontal special.
* In the transverse case $H(M)$ has dimension $\ell_\eta|\det(v,s_\eta)|$ by [KLMWZ Lemma 2.10](https://arxiv.org/pdf/2109.14049#page=8). With $\delta=q/2-i$, both $G$ and $d$ lower $\delta$ by one. Thus $H(M)/GH(M)$ injects into $H(M/GM)$ and the latter surjects onto $\ker G$ on $H(M)$, preserving $\delta$ since $dy=Gz$ implies $\delta(y)=\delta(z)$. The highest and lowest occupied $\delta$ in $H(M)$ therefore occur in $H(M/GM)$. Thinness forces them equal and $G$ acts by zero. Consequently $H(M/GM)$ has twice the displayed dimension. This reasoning also handles standard curves without needing their realization by a mod-two tangle.
* The standard signed curve over any field has the same integral model by KWZ Definitions 2.16, 2.24 and 3.11–14. In the $1,X,S$ bases each edge after evaluation contributes at most one entry $\pm1$. Every row and column has at most two contributions counting multiplicities. A minor invertible modulo two has determinant $\pm1$ over the integers. Indeed the bipartite graph of its contributions consists of paths and even cycles, including possible double edges. An odd number of perfect matchings requires a unique matching. Thus differential ranks in each degree are at least their mod-two values. Thinness or vanishing persists and the Euler sum in $\delta$ gives the same dimension.
* For these thin or acyclic terms, $d+tJX$ also lowers $\delta$ by one. The absolute Euler sum bounds total homology dimension from below at every scalar value of $t$, with equality at zero. Generic differential rank is at least its rank at zero, so generic homology has that same dimension. All nonzero fibers over an algebraic closure have generic rank, since conjugation by $\lambda^i$ on degree $i$ takes $d+\lambda JX$ to $\lambda(d+JX)$. Thus the matrix has constant rank and its nonzero Smith factors over $k[t]$ are units. The homology is free. Finally the two shifted cone copies double each multiplicity, including each elementary divisor. Cancelling this duplication gives the formula.

For a knot gluing the two endpoint matchings differ, so no rational pair can be parallel once coordinates are aligned. Parallel special pairs and unbounded numbers of transverse components remain possible under this argument. The global Jones detection and uniform rank questions in [target.md](target.md) remain open here. The literature check establishes the comparison with the cited results, without a priority claim.
