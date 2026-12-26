# Independent review of directed switches

I checked [minimum.md](minimum.md) (the 12,003-byte draft) against [the target](target.md), with the supplied baseline `9886e08473f894aaa4a4941c458e15037a510631` and Notes 08–11. **The conditional claims pass.** The path estimate can be sharpened by one for every walk. Write $c(K)$ for minimum crossing number and $r(K)=\lfloor c(K)/3\rfloor$. For nontrivial knots $K_0,\ldots,K_d$ with normalized ordinary Jones polynomial one, connected by negative-to-positive switches with unknot nonoriented smoothing and zero-linking oriented smoothing, I obtain
\[
 d\le r(K_0)+r(K_d)-1.
\]
In particular the bound for switches in arbitrary minimum diagrams of least-crossing nontrivial units of crossing number $C$ is $2\lfloor C/3\rfloor-1$. The proof below includes the equality check. The result restricts paths even if each intermediate vertex can be replaced by any knot with the same bigraded reduced Khovanov homology over $\mathbb F_2$.

## Why minimum switches meet the hypotheses

Here is a direct check of the crossing case of [the equal-cost result](transport-review.md). Use $w$ for exterior writhe with the crossing strands oriented as in the knots, and denote the oriented and other smoothings by $L,U$ respectively. Tracing a single oriented component shows $L$ has two components and $U$ has one. Put $W=(-A^3)^w$. The two unit brackets give
\[
 A\langle L\rangle+A^{-1}\langle U\rangle=-A^3W,\qquad
 A^{-1}\langle L\rangle+A\langle U\rangle=-A^{-3}W.
\]
The determinant $A^2-A^{-2}$ is nonzero, so $\langle L\rangle=(-A^2-A^{-2})W$ and $\langle U\rangle=W$. In $U$ one exterior strand reverses, changing $w$ to $w-4\operatorname{lk}(L)$. Thus $V_U(t)=t^{-3\operatorname{lk}(L)}$ for $t=A^{-4}$. Every normalized knot Jones polynomial has zero derivative at one. Indeed differentiation of the Jones skein relation makes the derivative invariant under crossing change, using $V_L(1)=-2$ for two components. This proves $\operatorname{lk}(L)=0$ and $V_U=1$. Also $\det L=0$. If one endpoint is a least-crossing nontrivial unit in a minimum diagram, $U$ has a diagram with $C-1$ crossings, so it is the unknot.

The branched double cover of the exterior tangle is then the exterior of a knot $J$ in $S^3$, the core of the $U$ filling. The meridian is the slope of $U$. The slope of $L$ is the longitude since its filling has infinite first homology. In the double cover of the four-pointed sphere the smoothing slopes have distance one and the crossing slopes meet each of those once. Thus the two crossing slopes are $\mu\pm\lambda$. If $J$ were trivial, both surgeries would give $S^3$, contrary to the [branched covering theorem, Sakuma, Theorem 4.8](https://arxiv.org/pdf/2002.00564#page=29). For nontrivial $J$, [Daemi, Lidman and Miller Eismeier, Corollary 4.3 and Theorem 4.4](https://arxiv.org/pdf/2410.21248#page=14) give nonzero irreducible instanton homology for both surgeries and distinct values of the oriented invariant $\ell$. Since $S^3$ has no irreducible generators, neither surgery is $S^3$. Both branches are therefore nontrivial units, and the switched diagram has exactly the minimum cost $C$. This verifies the input without an assumption of primality.

## Gradings and the width argument

Use the reduced cube with the marked circle labelled $X$ of degree $-1$ and the corresponding $+1$ quantum shift, so the unmarked labels alone contribute $u$. In a diagram with $p$ positive and $m$ negative crossings and $b$ one-resolutions,
\[
 i=b-m,\quad j=b+p-2m+u,\quad 2\delta=j-2i=p+u-b.
\]
These are the usual reduced gradings with the unknot at the origin. The marked point may be placed outside the local disk. The same point on $L$ is used in both sequences, so invariance under moving it between distinct components of $L$ is unnecessary. For reduced invariance and the Euler characteristic see [Shumakovitch, Theorem 2.3.B](https://arxiv.org/pdf/1101.5614#page=9).

For a knot the Seifert state has $b=m$ and $s\equiv p+m+1\bmod 2$ circles by the Euler characteristic of the Seifert surface. Changing a resolution toggles both $b$ and the parity of $u$, so $j$ is even. One may check the Euler convention directly. For a state with $s$ circles its Euler contribution is
\[
 (-1)^{b-m}q^{b+p-2m}(q+q^{-1})^{s-1}.
\]
At $q=-A^{-2}$ this is precisely the normalized bracket term $(-A^3)^{m-p}A^{p+m-2b}(-A^2-A^{-2})^{s-1}$. Hence in each quantum grading of a unit the integer alternating dimension sum is $\mathbf1_{j=0}$.

For a connected projection set $c=p+m$, and write $a=s_A$, $z=s_B$. In unnormalized gradings $(b,b+u)$ the desired support interval for $u-b$ is $[z-1-c,1-a]$. Suppose a crossing has two connected resolutions. The $A$ quotient has interval
\[
 [s_B(D_A)-c,1-a]\subseteq[z-1-c,1-a].
\]
The $B$ subcomplex has $b$ increased by one and therefore has interval
\[
 [z-1-c,-s_A(D_B)]\subseteq[z-1-c,1-a].
\]
Each inclusion uses the change of one in the complementary state count. At a fixed bidegree, vanishing on both sides forces vanishing in the middle. The connecting map need not preserve $u-b$.

If no crossing has this property, a disconnecting resolution at each vertex separates the adjacent pairs into distinct connected pieces outside that vertex. A separating curve through the vertex follows the boundary of a small regular neighborhood of one piece, using the boundary component facing the other. Choose the side of such a separation with the fewest interior crossings. An interior vertex would itself separate off a strictly smaller piece away from the original vertex. Thus there is an empty curl. Its deletion keeps the projection connected. A positive curl adds one to $p,a$ and a negative one to $m,z$. Both leave the normalized interval $[z-1-m,p-a+1]$ unchanged, so normalized Reidemeister invariance completes induction from the crossingless circle. This also handles resolutions that change the number of components.

For a unit the bracket has only degree $3(p-m)$. Bounding it from above and below by state expansion gives
\[
 -c-2z+2\le3(p-m)\le c+2a-2.
\]
Inserting these inequalities in the support interval yields
\[
 -2c/3\le-\min(m,2p)\le 2\delta\le\min(p,2m)\le2c/3 .
\]
Integrality of $\delta$ on knots and a minimum diagram now give the stated radius $r(K)$. No adequacy assumption enters.

## Exact sequences and multiplicities

Zero linking makes the exterior counts $p,m$ the same for both smoothings. Relative to the smoothing cube the four possibilities are
\[
\begin{array}{c|c|c|c}
\text{knot}&\text{local bit}&\text{smoothing}&(\Delta i,\Delta j)\\\hline
 K_+&1&U&(1,2)\\
 K_+&0&L&(0,1)\\
 K_-&1&L&(0,-1)\\
 K_-&0&U&(-1,-2)
\end{array}
\]
Indeed adding the crossing changes $(b,p,m)$ by $(e,1,0)$ or $(e,0,1)$ for bit $e$. The one-resolution is a subcomplex, and fixing the marked label commutes with splitting the cube at that crossing. With shifts increasing the indicated degrees, this gives
\[
\begin{aligned}
0&\longrightarrow C(U)[1,2]\longrightarrow C(K_+)\longrightarrow C(L)[0,1]\longrightarrow0,\\
0&\longrightarrow C(L)[0,-1]\longrightarrow C(K_-)\longrightarrow C(U)[-1,-2]\longrightarrow0.
\end{aligned}
\]

Write $L_\pm=H(L)[0,\pm1]$, $H_\pm=H(K_\pm)$ and use a superscript for the homological degree. The entire exceptional parts of the two long exact sequences, retaining the quantum grading in each term, are
\[
\begin{aligned}
0&\to L_-^{-1}\to H_-^{-1}\to\mathbb F_{2,j=-2}
   \to L_-^{0}\to H_-^{0}\to0,\\
0&\to H_+^{0}\to L_+^{0}\to\mathbb F_{2,j=2}
   \to H_+^{1}\to L_+^{1}\to0 .
\end{aligned}
\]
Every other degree agrees with the corresponding shifted $L$ group. Thus, outside degree zero, moving forward deletes at most one copy of $(i,j)=(-1,-2)$, translates $j$ by $2$, and adds at most one copy of $(1,2)$. The two exceptions have $\delta=0$ at their respective endpoints. No rank assumption on either map involving the unknot is needed. In fixed $|i|\ge2$ one gets literal translation of the multiplicities in both directions. A nonempty such degree therefore propagates across an undirected component and its largest $\delta$ gives the integer grading.

## Path length with strict improvement

By [Kronheimer and Mrowka, Corollary 1.3 and Proposition 1.4](https://arxiv.org/pdf/1005.4346#page=2), a nontrivial knot has rational reduced rank greater than one. Reduction modulo two cannot decrease this rank by universal coefficients for the free integral cube. A unit supported only at $i=0$ would have rank one by its Euler identities. Thus at every vertex some nonzero homological degree occurs.

Put $r_0=r(K_0)$ and $r_d=r(K_d)$. There are three cases.

1. If some $i>0$ occurs at the start, it persists to the end, so $d\le r_0+r_d$. Equality would put this occurrence at $\delta=r_d$ at the end. Its quantum degree is $j=2(i+r_d)>0$. Euler cancellation gives an opposite-parity occurrence at the same $j$. Its homological degree $i'$ satisfies $i'\ge i$ by the upper diagonal bound. Parity forces $i'>i$, hence $i'\ge2$. It therefore persists backward through the whole walk. Its starting diagonal would be $r_d-(i'-i)-d<-r_0$, a contradiction.
2. If some $i<0$ occurs at the end, it persists backward. Equality would put it at $\delta=-r_0$ initially with $j=2(i-r_0)<0$. An opposite-parity occurrence there must have $i'<i$ by the lower diagonal bound. Thus $i'\le-2$, so it persists forward and exceeds $r_d$ at the end.
3. Otherwise all negative occurrences must eventually be deleted and all positive ones must have been added. They have respectively $i=-1,\delta\le0$ and $i=1,\delta\ge0$. Let $a$ be the first vertex index with positive degree. It exists since the last vertex has no negative degree, and $1\le a\le d$. Vertex $a-1$ has a negative occurrence. Tracing it backward gives $\delta\le1-a$ at the start, where the only possible degrees are $-1,0$. Euler cancellation at its negative $j$ supplies degree zero one diagonal lower, so $a\le r_0$. A positive occurrence at $a$ reaches the end at $\delta\ge d-a$. The final degrees are $0,1$, so cancellation at this positive $j$ gives a degree-zero occurrence one diagonal higher. Thus $d-a+1\le r_d$.

This proves $d\le r_0+r_d-1$ in all cases. The translation argument concerns multiplicities, so the bound still holds after the stated Khovanov identifications. Repeating any directed cycle arbitrarily often with fixed endpoint representatives now contradicts the estimate.

## Marked sites and branched covers

Let $s$ count marked crossings in a minimum diagram, meaning those whose switch gives a unit. Such a diagram has no loop edge. A facial bigon incident with a mark would permit a second Reidemeister cancellation before or after the switch, contradicting minimality of one endpoint. For a state circle of length two the two edges join distinct crossings and form a Jordan curve. At each crossing the unused ends are on one side because the used ends are adjacent. If both pairs lie on the same side, connectedness makes the other disk empty. If they lie on opposite sides, each disk attaches its remaining diagram to the curve at just one vertex. This makes each such vertex nugatory, again impossible. Hence every circle meeting a mark has at least three visits. Both extreme states satisfy $s_A,s_B\le C-s/3$ by weighting visits, giving $s\le9m-3$ and $s\le9p-3$ by the two bracket inequalities. At an extremum all marks have one sign across all minimum presentations, so one of $p,m$ is at most $C-s$. This proves $10s\le9C-3$. A component with an edge has incident source and sink by finiteness and acyclicity.

The surgery signs in the first section can be assigned consistently. Incoming ends are adjacent, so the local picture always rotates to two downward strands. The induced identification of oriented boundary covers preserves oriented intersection of lifts. Once the order $(\mu,\lambda)$ and their intersection sign are fixed, any ambiguity in the two representatives is simultaneous reversal, which preserves the distinction between the sum and difference slopes. Thus one choice of $\ell$ or $-\ell$ increases by more than $1/8$ at every edge by [Theorem 4.4](https://arxiv.org/pdf/2410.21248#page=14). This gives acyclicity after identifying oriented branched covers, separately from the Khovanov quotient. The crossing-number path estimate has only been justified for the Khovanov comparison.

## Scope

The switches retain unity and nontriviality at exactly the same crossing cost. The cheaper smoothing is the unknot. No argument here produces an outgoing switch from every possible minimum, rules out an isolated vertex, or descends at a terminal vertex. This leaves both unknot detection and prime finiteness open and makes no claim of a strict global exclusion under the tests in [the target](target.md).
