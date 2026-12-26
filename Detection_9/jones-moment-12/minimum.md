# Directed paths of switches between minimum units

I use [the target](target.md) at revision <code>9886e08473f894aaa4a4941c458e15037a510631</code> with Notes 08–11 and the equal-cost conclusion in [transport-review.md](transport-review.md). The target is to prove every classical knot in the three-sphere with normalized ordinary Jones polynomial one is the unknot, or to produce a counterexample. I give conditional restrictions on minimum counterexamples. They imply neither unrestricted descent nor a strict global exclusion relative to C2 and the additional Note 05 tests.

## Main statement

A unit is a knot with Jones polynomial one. Suppose $C$ is the smallest crossing number of a nontrivial unit. Use nontrivial units of crossing number $C$ as vertices, identifying orientations of the knot but distinguishing mirrors when different. In **any** minimum diagram of such a knot mark every crossing whose switch still gives a unit. Direct each switch from a negative crossing to a positive crossing. By the equal-cost result each edge has two minimum nontrivial endpoints, the nonoriented smoothing is the unknot and the oriented smoothing has two components with linking number zero.

**Theorem.** Every directed walk has length at most $2\lfloor C/3\rfloor$. This allows changing to a different minimum presentation at every step. More generally, let $K_0,\ldots,K_d$ be nontrivial units joined successively by negative-to-positive crossing changes, each with unknot nonoriented smoothing and linking-zero oriented smoothing. Regardless of the crossing costs used for these moves,
\[
 d\le \lfloor c(K_0)/3\rfloor+\lfloor c(K_d)/3\rfloor .
\]
In fact, a nonzero group in homological degree $|i|\ge2$ at any vertex of a connected component of the undirected graph gives an integer grading of that component increasing by exactly one along every directed edge.

### The diagonal bound

Write $H^{i,j}$ for reduced Khovanov cohomology over $\mathbb F_2$, with the unknot in $(0,0)$. In the normalized cube the $0$-resolution is $A$, the $1$-resolution is $B$, and the oriented resolution is $0$ at a positive crossing. At a vertex with $b$ one-resolutions, $p$ positive and $m$ negative original crossings and $u$ the sum of the unmarked circle labels $\pm1$, the degrees are
\[
 i=b-m,\qquad j=b+p-2m+u,\qquad 2\delta=j-2i=p-b+u.
\]
Use a marked point outside each skein disk. For knots $j$ is even, by comparison with the oriented state (whose number of circles has parity $p+m+1$), and the graded Euler characteristic is the normalized Jones polynomial in the squared quantum variable. For a unit this means
\[
 \sum_i(-1)^i\dim H^{i,j}=\mathbf 1_{j=0}.
\]

For any connected projection, with $s_A,s_B$ the all-$A$, all-$B$ circle counts, the reduced homology satisfies
\[
 s_B-1-m\ \le\ 2\delta\ \le\ p-s_A+1. \tag{1}
\]
Here is a direct cube proof to keep the shifts explicit. In unnormalized degrees bound $u-b$ between $s_B-1-c$ and $1-s_A$ for $c=p+m$. Induct on the crossings. If both resolutions of a crossing have connected projection, the $B$-subcomplex and $A$-quotient suffice by the long exact sequence in each quantum degree. For the $A$-quotient the all-$A$ count is unchanged and the all-$B$ count differs by one from $s_B$, while there is one fewer crossing. For the $B$-subcomplex the all-$B$ count is unchanged, the all-$A$ count differs by one from $s_A$, and $u-b$ is shifted down by one. This gives both bounds.

Otherwise, if no crossing has both resolutions connected, every crossing is nugatory. Indeed a disconnecting smoothing partitions the four ends into adjacent pairs in disjoint outside subprojections, separable by a curve through the crossing. A diagram made entirely of such crossings has a removable curl if it has any crossings. To see this, split at a separating crossing and choose a side with the least possible number of internal crossings over all such splits. If it contained a crossing, its separating split on the side away from the original crossing would give a smaller choice. Thus there is an empty loop. A positive curl adds one to both $p$ and $s_A$, a negative curl one to both $m$ and $s_B$. Removing either preserves (1) by normalized Reidemeister invariance. The crossingless circle starts the induction.

On a unit the bracket is $(-A^3)^{p-m}$. The all-$A$ state gives the upper degree bound $3(p-m)\le c+2s_A-2$ since each change costs two powers of $A$ and can add at most one circle. Thus
\[
 2\delta\le p-s_A+1\le \min(p,2m)\le 2c/3.
\]
Reflection gives the opposite bound. In particular every diagonal of a unit $K$ is integral and lies in $[-r(K),r(K)]$ where $r(K)=\lfloor c(K)/3\rfloor$, using any minimum presentation.

### What one switch does

Write $L$ for the oriented smoothing and $U$ for the other smoothing. Both exterior writhes agree, since passing from $L$ to $U$ reverses one outside string, and all mixed crossing signs sum to $2\operatorname{lk}(L)=0$. Consequently the counts of negative crossings agree too. For a shift $(a,b)$ increasing the homological and quantum degrees by $a,b$, the two reduced cube short exact sequences have the form
\[
\begin{aligned}
0&\to C(U)[1,2]\to C(K_+)\to C(L)[0,1]\to0,\\
0&\to C(L)[0,-1]\to C(K_-)\to C(U)[-1,-2]\to0 .
\end{aligned}
\]
These follow by taking the $1$-resolution subcomplex in both cubes and substituting the displayed degree formula. The connecting morphism increases homological degree by one and fixes quantum degree. Since $H(U)$ consists of one generator in $(0,0)$, at nonzero homological degrees the following rule is exact for the multiset of pairs $(i,\delta)$ counted with multiplicities.

* From the negative endpoint one may lose at most one occurrence of $(-1,0)$.
* Increase every remaining $\delta$ by one, preserving $i$.
* One may gain at most one occurrence of $(1,0)$.

Indeed $H(K_-)$ agrees with the shifted $H(L)$ outside $i=-1,0$, with the entire shifted $H^{-1}(L)$ injecting at $-1$ and cokernel at most the single $U$ generator. At $+1$, $H(K_+)$ surjects onto the shifted $H^1(L)$ with possible kernel from $U$, and the other nonzero degrees agree. No assumption on either connecting map enters.

In particular positive homological groups persist forward and negative homological groups persist backward, with this diagonal shift. For any fixed $|i|\ge2$ with a nonempty group, the maximum $\delta$ in that degree gives the grading claimed in the theorem. These assertions concern dimensions, so the diagram choices and identifications of individual classes along a walk need not be canonical.

### Proof of the length bound

Every vertex has some homology in a nonzero homological degree. Otherwise the unit Euler characteristic would force reduced rank one, impossible for a nontrivial knot by [Kronheimer and Mrowka, Corollary 1.3 and Proposition 1.4](https://arxiv.org/pdf/1005.4346#page=2) and universal coefficients. Their proof gives rational rank greater than one, which lower-bounds the mod-two dimension. Write $r_0=r(K_0)$ and $r_d=r(K_d)$. Any positive homological degree present at the start, or negative one present at the end, gives a diagonal translated upwards by $d$ between the two endpoints. This yields $d\le r_0+r_d$.

In the remaining case every negative degree occurring on the walk must disappear before the end. Hence it is $-1$, with $\delta\le0$, since it can disappear only at zero before a shift. Similarly every positive degree is $1$ with $\delta\ge0$. Let $a$ be the first index with a positive degree. Then $1\le a\le d$ and index $a-1$ has a negative degree. Follow one negative occurrence there backward to the start. Its starting diagonal is at most $-(a-1)$. Since the start has only degrees $-1,0$, the Euler identity forces a degree-zero class in the same quantum grading, one diagonal lower. Therefore $a\le r_0$. Follow a positive occurrence at index $a$ to the end. Its final diagonal is at least $d-a$. The same Euler identity on final degrees $0,1$ gives a degree-zero class one diagonal higher, so $d-a+1\le r_d$. This even saves one in this case.

Thus no directed cycle exists, including after identifying knots with identical bigraded reduced homology. The path estimate also holds under this identification if the endpoint costs are taken from any representatives.

## Counting marked sites at an extremum

If the graph contains an edge, its component has a source and a sink incident with edges. At a sink **every** minimum diagram has only positive marked crossings, possibly none. At a source the sign is negative. For either endpoint, in any minimum diagram the number $s$ of marked sites obeys
\[
 10s\le 9C-3 .
\]
To prove this, mirror if necessary so that every mark is positive. No projection bigon can touch a mark. Otherwise one of the original and switched diagrams there admits a cancelling second move, contradicting minimum cost at that endpoint. There is no projection loop by minimality. An all-$A$ state circle therefore has at least two crossing visits, and if incident with a mark it has at least three. Indeed two visits would use two edges forming a simple closed curve. At each vertex the other two half-edges are on the same side of the curve as each other. If both vertices put them on the same side, the other side is empty by connectedness and gives a bigon. If the vertices put them on opposite sides, each is nugatory because the projection entering one of those disks meets its boundary only at that vertex. Untwisting a nugatory crossing reduces cost. Distribute each circle's unit count equally over its visits. Since there are two visits per crossing,
\[
 s_A\le 2s/3+(C-s)=C-s/3 .
\]
Now $3(C-2m)\le C+2s_A-2$ and $m\le C-s$ prove the bound. More generally the same count gives $s\le9\min(p,m)-3$ even at mixed vertices, by applying it for both extreme states. The latter bound need not be smaller than $C$.

## Independent ordering on branched covers

The acyclicity conclusion also holds if vertices are identified by oriented diffeomorphism of their double branched covers. The length bound above is stated for the Khovanov comparison only. For a switch between minima, fill the exterior cover by the nonoriented smoothing, obtaining $S^3$. The removed filling core is a nontrivial knot $J$, by the [equal-cost argument](transport-review.md). The nonoriented smoothing gives its meridian $\mu$ and the determinant-zero oriented smoothing its longitude $\lambda$. The two crossings are $\mu\pm\lambda$, so their covers are the two surgeries $S^3_{\pm1}(J)$. The association between crossing sign and surgery sign is uniform up to one overall convention. Indeed put the incident arrows in the two-strand downward chart by rotating the projection disk and simultaneously reversing arrows if needed. This identifies the ordered smoothing pair and the positive crossing in every local chart by orientation-preserving maps. On the oriented boundary torus the two basis curves are then determined up to simultaneous negation once their intersection sign is fixed. This determines the same choice of sum or difference everywhere.

By [Daemi, Lidman and Miller Eismeier, Theorem 4.4](https://arxiv.org/pdf/2410.21248#page=14) the filtered instanton invariant $\ell$ of the positive surgery exceeds that of the negative surgery by more than $1/8$. Thus a single choice of $\ell$ or $-\ell$ strictly increases along every edge. In particular even the graph after the cover identification has one-sided extrema.

## Remaining gap

A successful switch on a minimum presentation supplies a distinct nontrivial unit of the same crossing number. The path estimate blocks indefinitely continuing the same sign of move even with free changes of presentation. It leaves single edges, other finite directed configurations and isolated knots possible. I have no proof forcing an edge in the required direction from every nontrivial minimum, or forcing a smaller nontrivial unit at a terminal vertex. Detection and the finiteness of prime exceptions remain open here.
