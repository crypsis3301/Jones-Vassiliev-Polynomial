# Three colorings per disk and lower bounds for the last differential

Developer report from the [target](target.md) at sibling revision 1cef0bf, after reading [pairing §§16–21](../jones-moment-05/pairing.tex) and [geometric](../jones-moment-05/geometric.md). The open table comes from [cuts §§1–4](../jones-moment-04/cuts.tex). I found no corresponding three-sector formula or rank lower bounds there. These are proposed proofs with computational checks, without a claim of literature priority.

The global target is $\log h=o(c)$ uniformly for oriented classical knots with $V=1$, for reduced mod-two rank $h$ and minimum crossing number $c$. Even the little-oh estimate on powers of each fixed unit gives detection by multiplicativity and rank-one detection. This report does **not** prove such an estimate. The local results work for every four-end disk cut of any knot. Any diagram with a crossing admits one by taking a small crossing disk. Nothing here ensures an advantageous cut.

## Exact gluing over the polynomial ring

Use $\mathbb F_2$, $H=u^2$, full quantum degree $q$, $\deg u=-1$. Number endpoints cyclically, mark 1 and identify the two matchings $P=12|34$, $Q=14|23$ across the disks. On each side take the three open complexes with pins

$$
0000,\qquad 0011,\qquad 0110.
$$

The latter two restrict to $P,Q$ respectively, with color one on the arc away from the mark. Their direct sum has the same state basis as the first upon ignoring the arc colors. Its differential agrees with the first modulo $u$, and contains only even powers. In the first complex a coefficient of $u^j$ preserves matching for even $j$ and switches it for odd $j$. Indeed the only odd terms are arc reconnections at a crossing. An exterior path between opposite ports would cut off an adjacent port from the outer boundary, precluding a single-arc reconnection. Two distinct arcs therefore exchange matching.

Take the tensor of the two zero-pin sides. Use $M,W$ for its equal and unequal matching parts. Also tensor the mixed sides matching by matching, taking the direct sum of the two equal products on $M$. Write their differentials as

$$
d_0=\begin{pmatrix}A&uB\\ uC&D\end{pmatrix},
\qquad d_m=R,\qquad A\equiv R\pmod H,
$$

with entries of $A,B,C,D,R$ in $\mathbb F_2[H]$. On $M\{1\},W,M\{-1\}$ the closed reduced differential over $\mathbb F_2[H]$ is

$$
\boxed{d=\begin{pmatrix}
A&HB&0\\
C&D&0\\
(A+R)/H&B&R
\end{pmatrix}.} \tag{1}
$$

**Proof.** Identify a matched exposed label $m+Xn$ with its evaluations $m,m+Hn$. Send an unmatched vector $w$ to $uw$ on the zero-pin side. This embeds the three layers by

$$
(m,w,n)\longmapsto ((m,uw),\,m+Hn).
$$

Internal circle saddles agree under both evaluations. A merge into an exposed circle evaluates the contributing label at that color, and a split inserts $X+H$ or $X$ for colors zero or one. A switch from matched to unmatched evaluates the exposed label at zero and contributes $u$ on the right. The reverse switch inserts $X+H$ on the exposed circle, whose two evaluations are $H,0$. This agrees with multiplying $uw$ by $u$ in the zero sector. This exhausts the saddles. The embedding is injective by freeness. Pulling the direct sum differential back gives (1).

**The same formula holds after reducing each side separately.** Cancel constant pairs in the zero-pin complex and the mixed direct sum with the same pivots. At every step their constant differentials agree. The contraction maps, including the homotopy, also agree at constant order and preserve the matching parity rule for each coefficient. To see this, for a unit pivot $x\mapsto y$ eliminate the pair with the reverse elementary map $y\mapsto x$. The pivot has no positive powers by homogeneity. The correction to a remaining entry is the product through the pivot. Projection, inclusion and homotopy use the same reverse map and differential entries, so their constant terms depend only on the old constant maps. The reverse map preserves matching. Iteration proves both assertions.

Tensor one such contraction with the identity on the other side, in both sectors. The resulting maps preserve the displayed embedding's image. Indeed the $W$ component stays divisible by $u$ with odd powers, the $M$ component has even powers, and its constant term agrees with that in the mixed sum. These conditions characterize the image. All contraction identities restrict, so each local cancellation gives a homotopy equivalence after gluing. This proves (1) on locally reduced bases and recovers the entire closed bar decomposition if desired. Unrelated Smith bases on the two colorings would discard the common identification.

## The last map from local coefficients

On the reduced side $j=1,2$ write the zero and mixed differentials as

$$
uS_j+u^2G_j+O(u^3),\qquad u^2F_j+O(u^4).
$$

Use $S,G,F$ for the tensor sums, restricting the last to $M$. Thus $S^2=0$, $SG=GS$, $F^2=0$, by the local square-zero identities. A mixed assignment inconsistent along a strand has acyclic $F_j$ on that matching. Indeed summing the reverse saddle homotopies along the strand gives $H\,\mathrm{id}\simeq0$ there, and after constant cancellations its coefficient of $u^2$ gives a contraction of $F_j$.

Put $S_M=S|_M$, $S_W=S|_W$ and define

$$
I=\operatorname{im} S_W\subset K=\ker S_M\subset M,\qquad
V=K/I\subset L=M/I,\qquad
\pi:M\to L,\quad \rho:L\to M/K.
$$

In this section $V$ denotes a vector space. Reduction of (1) at $H=0$ gives the two switches $S_M,S_W$ and the direct top-to-bottom map $G+F$. In particular the last differential of pairing §21 has local formula

$$
\boxed{T=\pi(G+F)|_K,\qquad
h=\dim M+\dim H(S_1)\dim H(S_2)-2\operatorname{rank}T.} \tag{2}
$$

The reduction maps preserve the three layers' filtration and induce the chosen constant homology identifications, by (1) applied to the maps. Hence this computes the same $T$. Directly, a cycle with top $v$ requires $v\in K$ and $(G+F)v\in I$, and pure bottom boundaries are precisely the preimage of $\operatorname{im}T$ under $\pi$. The middle group $\ker S_W/\operatorname{im} S_M$ survives. Counting gives (2).

The term from $G$ factors through $V$ into $V$, because $G$ commutes with $S$. Its action on $V$ is the equal-matching part of the tensor sum of the induced local $G_j$ on $H(S_j)$. Only this much second-order zero-pin data is needed for the rank. In fact the induced $G_j$ square to zero by the fourth-order identity. This removes the need to fix representatives for $G_j$ once $S_j,F_j$ and the action on $H(S_j)$ are known.

## A bound using only switches and knot connectivity

Use unshifted bidegrees $z=(i,q)$ on $M,W$, with $s=(1,1)$ and $e=(1,2)$. Set $t_z=\operatorname{rank}(T:K_z\to L_{z+e})$. Let $P$ also denote the projection onto $P\otimes P$ in $M$. The endpoint dots at 2 and 4 on the closed reduced complex at $H=0$ act from top to bottom by the two complementary projections, and the dot at 3 acts by their sum. They vanish on other layers. Each is null-homotopic by transport to the mark along the knot. The local reductions above intertwine these dot maps. For instance the map on the top and bottom diagonal layers at $H=0$ is the same constant map preserving both matching sectors. Equivalently apply the dot to a cycle with specified top before cancellation. Therefore

$$
\pi(\ker T)\subseteq\operatorname{im} T,\qquad
\pi P(\ker T)\subseteq\operatorname{im} T. \tag{3}
$$

Over the rational function field in $\lambda$, the map $\pi(1+\lambda P)|_{K_z}$ has rank

$$
r_z=\dim V_z+
\operatorname{rank}\big((S_1\otimes S_2)|_{W_{z-s}}\big).
$$

To verify the rank, split each $S_j$ into homogeneous singletons and two-term pairs, with bases respecting matching. Two singletons in equal matchings give the first term. A pair and singleton give only an isolated source or target in $M$, hence zero projected rank. With two pairs starting in equal matchings, $K$ on that square is the common target contained in $I$ and preserved by $P$. With two pairs starting in unequal matchings the two corners in $M$ are the intermediate terms, one of each matching. Here $K=I$ is their diagonal, carried by $1+\lambda P$ to a nonzero class modulo that diagonal. Each such square contributes one, exactly the second term.

Restricting this map to $\ker T_z$ costs at most $t_z$ in rank. By (3) its image then has dimension at most $t_{z-e}$. Thus

$$
\boxed{t_z+t_{z-e}\ge r_z.} \tag{4}
$$

For a nonnegative weight function $w$ of finite support write $\alpha(w)$ for the maximum total weight of a subset with no two points differing by $e$. This is computed along paths by taking the larger of skipping a vertex and including it plus the optimum two vertices earlier. Summing disjoint inequalities gives $\operatorname{rank} T\ge\alpha(r)$. In particular $2\operatorname{rank}T\ge\sum_z r_z$ by separating alternating vertices. This bound requires only the bigraded matching dimensions and switch ranks in both directions on each side.

## A second bound using the mixed maps

The following bound dispenses with all $G_j$ data. Put $y=z+e$ and form

$$
A_z=T_z|_{I_z},\qquad B_z=\rho T_z,\qquad C_z=\rho A_z,\qquad
f_z=\operatorname{rank}A_z+\operatorname{rank}B_z-\operatorname{rank}C_z .
$$

Here $A_z,B_z,C_z$ are new block maps. They are unchanged when $T$ is replaced by $\pi F|_K$. Set

$$
U_z=(\ker B_z+I_z)/I_z\subset V_z,\qquad
D_y=\operatorname{im}A_z\cap V_y,\qquad
w_z=\dim U_z-\dim(U_z\cap D_z).
$$

Then

$$
\boxed{t_z\ge f_z,\qquad
(t_z-f_z)+(t_{z-e}-f_{z-e})\ge w_z,\qquad
\operatorname{rank}T\ge\sum_z f_z+\alpha(w).} \tag{5}
$$

**Proof.** On $\ker B_z$ take $T_z$ modulo $D_y$. This defines a map $T'_z:U_z\to V_y/D_y$ since two lifts differ by $I_z\cap\ker B_z$. The image of this intersection is all of $D_y$. Counting the image of $T_z$ outside $V_y$, in $D_y$, and in the remaining quotient gives

$$
t_z=\operatorname{rank}B_z+\dim D_y+\operatorname{rank}T'_z
=f_z+\operatorname{rank}T'_z .
$$

Each class in $\ker T'_z$ lifts to $\ker T_z$ by altering its lift by an element of $I_z$. By (3) the projection of that class in $V_z/D_z$ belongs to $\operatorname{im} T'_{z-e}$. The projection on $U_z$ has rank $w_z$, proving the second inequality. Summing proves the last.

**Comparison.** The mixed bound always dominates the switch bound. Write $a_z,b_z,l_z$ for the ranks of $A_z,B_z,C_z$. The map $\rho\pi P|_{I_z}$ has rank $r_z-\dim V_z$ by the same square decomposition as in (4). Restricting to $\ker A_z$ costs at most $a_z$, and by (3) the remaining image is in $\operatorname{im} B_{z-e}$. Hence $r_z-\dim V_z\le a_z+b_{z-e}$. The codimension of $U_z$ in $V_z$ is $b_z-l_z$, whereas $D_z$ has dimension $a_{z-e}-l_{z-e}$. Consequently

$$
w_z+f_z+f_{z-e}\ge\dim V_z+a_z+b_{z-e}\ge r_z .
$$

Summing this over any nonadjacent set gives $\alpha(r)\le\sum_z f_z+\alpha(w)$. The switch bound remains useful when only ranks of the first maps are available. Both give upper bounds for actual $h$ via (2).

## Including the ranks of the local second maps

One can sharpen (5) while still discarding the relative bases of the induced $G_j$. Write $\gamma_z$ for the rank of the induced $G:V_z\to V_y$. This uses only the bigraded dimensions and ranks of the induced $G_j$ on $H(S_j)$ by matching. Indeed the equal-matching Künneth summands split into homogeneous singletons and pairs for those differentials, so the tensor ranks are fixed.

In the proof of (5), $T'_z=F'_z+G'_z$ on $U_z\to V_y/D_y$. Here $F'_z$ is obtained by applying that same construction to $\pi F|_K$ and $G'_z$ is the restriction and projection of the induced $G$. Therefore
$$
m_z=\operatorname{rank}F'_z=\operatorname{rank}(\pi F|_{K_z})-f_z,\qquad
\gamma_z-\operatorname{codim}_{V_z} U_z-\dim D_y
\ \le\ \operatorname{rank}G'_z
\ \le\ \min(\gamma_z,\dim U_z,\dim(V_y/D_y)).
$$
Let $p_z$ be the distance from $m_z$ to the displayed interval. The triangle inequality gives $\operatorname{rank}T'_z\ge p_z$. Applying the same disjoint path estimate to $t_z-f_z-p_z$ yields
$$
\operatorname{rank}T\ge
\sum_z(f_z+p_z)+\alpha\big((w_z-p_z-p_{z-e})_+\big). \tag{6}
$$
This dominates (5) since each $p_z$ is subtracted at most once on a nonadjacent set.

## Exact Jones information and the limitation

For fixed local constant data, neither $T$ nor its rank affects the graded Euler characteristic. All its cancellations join consecutive homological degrees in the same shifted quantum degree. Thus imposing $V_K=1$ on that characteristic alone adds no inequality for $T$ at fixed data. It may restrict which data can occur.

One direct use of exact unity combines the bounds with [geometric, (4)](../jones-moment-05/geometric.md). For example write $c_z=\min(\dim K_z,\dim L_{z+e})$. Take
$$
\ell_z=\max(0,f_z,r_z-c_{z-e},r_{z+e}-c_{z+e},
 f_z+w_z+f_{z-e}-c_{z-e},f_z+w_{z+e}+f_{z+e}-c_{z+e}).
$$
By (4) and (5) each $t_z\ge\ell_z$. From the previous page $E$ remove $\ell_z$ at each of $(i,q+1),(i+1,q+1)$ for every $z=(i,q)$ to obtain capacities $E'$. They dominate actual homology bidegree by bidegree. In the cited unit estimate one may therefore replace $P_E$ by $P_{E'}$. Indeed the signed interval identity bounds the imbalance in the two parities of length-one sources, and the opposite-parity overlap only needs an upper bound on available endpoints. The long-bar and free-degree data stay unchanged.

These estimates leave an uncontrolled residual rank and potentially large middle and outer multiplicities. In particular, tying a fixed knot into the strand immediately adjacent to endpoint 1 tensors every local complex with the same marked reduced complex, since that strand belongs to the marked arc in every smoothing. Closed connected sum multiplies $h$, and inserting a hypothetical unit leaves the Jones identity unchanged. There is no argument here that every unit has a cut with subexponential residual multiplicity, or that there are only finitely many prime exceptions.

## Checks

Run `python3 -IB jones-moment-06/local_check.py` from the workspace. The script uses the earlier cube table, performs common local eliminations in all three colorings, and independently compares (1) with the closed cube, including the free degree and the multiset of positive bar lengths and endpoint degrees. It compares (2) in every bidegree and tests (3)–(5).

On the 123 knot gluings of the earlier suite, 93 with Jones polynomial one, exactly 44 have positive $T$ rank. Bound (4) is positive on all 44. Bound (5) improves the path bound (4) on 18 and its residual term is positive on 10. The larger of the two total bounds attains the rank in all 123 tests. A further six-crossing unit using words $(0,0)$ and $(0,0,5,5)$ in the script's convention gives rank 7 against bounds 3 and 6, with $h=1$. Bound (6) restores 7 in that example. A seven-crossing unit with words $(0,0,0)$ and $(0,0,5,5)$ has $h=1$, rank 11, and lower bounds 4, 9 and 9 from (4), (5) and (6). Thus even the refinement can lose rank on a unit.
