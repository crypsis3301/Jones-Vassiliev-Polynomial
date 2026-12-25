# Independent check of the three-color gluing argument

I checked [local.md](local.md) against the [round target](target.md), starting from the stated sibling baseline 1cef0bf. I used the open saddle table in [cuts §§1–2](../jones-moment-04/cuts.tex), the filtration and representative formula in [pairing §§20–21](../jones-moment-05/pairing.tex), and the interval estimate in [geometric.md](../jones-moment-05/geometric.md). I found no failed inference in (1)–(6). Below I also give a strengthening using the same input as (6).

The global question is whether every classical oriented knot with Jones polynomial one is trivial, in particular whether its reduced mod-two Khovanov rank satisfies $\log h=o(c)$ uniformly as minimum crossing number $c$ tends to infinity on these knots. The results checked here apply to each four-end disk cut. The dot argument uses a single knot component. The estimates through (6) require no Jones hypothesis.

## Reconstruction of the chain model

Use $R=\mathbb F_2[H]$, $H=u^2$. In an annulus around a crossing, a path between opposite inner ports cuts off a disk disjoint from the outer boundary containing one remaining port. That port cannot leave. Thus the case with two paths escaping and the other two opposite ports joined cannot occur. A saddle without internal circle change must switch the two through arcs, hence the matching. It has coefficient $u$ and is absent in the mixed sectors. The constant differential is consequently common in the bases identifying internal labels. The two admissible mixed words distinguish the matching and put color one on the unmarked arc.

For equal matchings, evaluation at $0,H$ identifies the exposed algebra with the pairs of polynomials congruent modulo $H$. The unequal summand embeds as $uW[H]$ in the zero-color sector. This is integral over $R$. On a merge into an exposed circle multiplication becomes evaluation. On a split the evaluated factors are $X+H$ and $X$ by the coproduct formula. A switch out of equal matchings retains just the constant exposed label and introduces $u$ in the image. The reverse inserts $X+H$, which evaluates to $(H,0)$. Thus on the image of $(m,w,n)$ the two outputs are

$$
((Am+HBw,u(Cm+Dw)),R_m(m+Hn)),
$$

where $R_m$ is the mixed differential. Recovering the lower coordinate by adding the two equal-matching outputs and dividing by $H$ gives exactly (1). This division works before any specialization. One should specialize the pulled-back model, since the evaluation embedding itself need not stay injective after specialization.

For a homogeneous pivot $x\to y$ with constant coefficient one the whole coefficient is one. The elementary reverse map is $h(y)=x$ with all other values zero. With inclusion and projection of the surviving coordinates $i,p$, use $(1+hd)i,\ p(1+dh),\ h$ for the contraction and $p(d+dhd)i$ for the new differential. All products have matching parity equal to their $u$-exponent parity in the zero sector, and the mixed and zero constant terms agree. Tensoring with the other side preserves these properties. They suffice to preserve the divisibility and congruence defining the image, also for the homotopy. Restriction gives a chain contraction over $R$. At $H=0$ the maps are triangular in the three layers with the same constant diagonal map on both outer copies, so they identify the original filtration pages.

On the reduced basis the specialized differential sends $(m,w,n)$ to $(0,S_Mm,(G+F)m+S_W w)$. This proves the claimed formula for $T$ by lifting cycles. The dimension before $T$ is $2\dim M+\dim W-2\operatorname{rank}S$, which gives (2) by Künneth. Writing $J_j$ for the third coefficient, one has $G_j^2=S_jJ_j+J_jS_j$ by degree four, so the induced $G_j$ are differentials. They preserve matching. The inconsistent-strand assertion also follows from the reverse saddle. After localization its anticommutator at opposite ports is $H+X_p+X_{p'}$, and the reverse table is integral, so the equality descends. Summing along a strand with inconsistent endpoint colors gives $H$ times identity. Projecting this homotopy to the reduced mixed complex and comparing order $H$ contracts $F_j$.

## Reconstruction of the lower bounds

At $H=0$ the same transport from the mark kills all endpoint dots up to homotopy. On the two matched summands the dots at 4 and 2 act respectively by $P$ and $1+P$ from top to bottom, and the dot at 3 acts by identity there. The triangular maps above intertwine these actions because the outer diagonals agree and preserve matching. A lift of $m\in\ker T$ therefore has all three bottom dot images in the boundary space, which modulo $I$ is precisely $\operatorname{im}T$. This proves (3).

Choose homogeneous pairs and singletons for $S_j$ respecting matching. On a singleton product in $M$, $1+\lambda P$ acts by a nonzero scalar over $\mathbb F_2(\lambda)$. A pair with a singleton has either zero kernel on $M$ or zero quotient. A pair product starting in $M$ has only the terminal corner in $K$, already killed in $L$ even after $P$. A product starting in $W$ has intermediate equal-matching corners $v,v'$ with $K=I=\langle v+v'\rangle$ there. The projector sends this vector outside $K$, contributing one both to the projected pencil rank and to $\operatorname{rank}(\rho\pi P|_I)$. Such squares are counted by the product of the two switch maps starting at degree $z-s$ in $W$. This proves the two rank computations. Restricting the pencil to $\ker T_z$ loses at most $t_z$ and its remaining image has rank at most $t_{z-e}$ by (3), proving (4).

For (5) the contribution from $G$ kills $I$ modulo $I$ and lands in $V$. Thus $A,B,C$ indeed use only $F$. Decompose the rank first by projecting the image modulo $V_y$, then by quotienting the part inside $V_y$ by $D_y$. Those ranks are $b_z$, $a_z-l_z$ and $\operatorname{rank}T'_z$, respectively. The equality $T_z(I_z\cap\ker B_z)=D_y$ gives both independence of lifts and lifting of every kernel class of $T'_z$ to $\ker T_z$. By (3) each such lift projects to an incoming image. Its preimage under $T_{z-e}$ lies in $\ker B_{z-e}$ because the image belongs to $V_z$. This is the key additional condition for descent to the residual quotient. The map $U_z\to V_z/D_z$ has rank $w_z$, giving the claimed two-edge inequality.

For dominance, restricting $\rho\pi P|_{I_z}$ to $\ker A_z$ loses at most $a_z$ and the surviving image belongs to $\operatorname{im} B_{z-e}$. Also
$$
w_z\ge \dim V_z-(b_z-l_z)-(a_{z-e}-l_{z-e}).
$$
Adding $f_z+f_{z-e}$ proves the stated pointwise comparison. Nonadjacent vertices use disjoint edge pairs, so the global comparison follows. In (6) restriction to $U$ and projection by $D$ cost at most their codimension and dimension, respectively. The absolute rank difference bound and subtraction of both incident floors before taking the positive part give (6). The use of the path maximum is valid even with holes in the support.

The short-bar capacity replacement is sound. Each outgoing cancellation consumes one top class and one bottom class in consecutive cohomological degrees at the same shifted quantum degree. Different arrows consume independent classes even at coincidences of degrees. Thus $\ell_z$ can also be replaced by $\max(\ell_z,f_z+p_z)$, by the pointwise argument for (6). Normalize the resulting degrees before using the parity minima of [geometric (4)](../jones-moment-05/geometric.md). Its signed interval identity and long-bar comparison are unchanged.

## Retaining determined blocks improves (6)

Here is a further consequence using only the stated rank input for the induced $G_j$. In each local matching and bidegree, retain the block of the induced differential if its source and target both have dimension one. Its rank specifies the exact map over $\mathbb F_2$. Write the retained differential as $Q_j$ and the rest as $N_j$. Both square to zero since any two-step composition is either the original zero composition or has an omitted factor. The ranks by matching and bidegree of $N_j$ are known. Form the induced tensor sums $Q,N$ on $V$. In the proof of (6) replace
$$
m_z\ \text{by}\ \operatorname{rank}(F'_z+Q'_z),\qquad
\gamma_z\ \text{by}\ \operatorname{rank} N_z ,
$$
where the prime denotes the same restriction and projection as for $G'$. All $f,w,U,D$ stay fixed. The remaining rank is known by pair decomposition for $N_j$, so the same proof applies. Take the larger of the new and old pointwise floors $p_z$ before the disjoint path step. When all local graded matching pieces of $H(S_j)$ have dimension at most one, the remaining differential vanishes and the bound is exact.

This explains the seven-crossing strict example. In the script's unnormalized $(i,q,\text{matching})$ convention the left homology has $(0,-2,0)\to(1,0,0)$, and the right has isolated $(2,2,1)$ plus $(3,4,1)\to(4,6,1)$. These lists come from calling `geo.cancel(g,d,2)` on the first two outputs of `reduced(word)` and reading the surviving exponent-two entries. The opposite matching indices account for the reversed boundary order. The retained-block rule recovers rank 11 even though (6) gives 9.

## Checks and scope

Running `python3 -IB jones-moment-06/local_check.py` reproduced 123 knots, 93 units, 44 with positive rank, 18 strict mixed improvements, 10 positive residual contributions and total rank 76. The two extra outputs were $(7,3,6,1,7)$ and $(11,4,9,1,9)$. The routine compares direct closed cubes with locally reduced gluing using a shared saddle implementation. It checks the bar multiset and bidegrees. The chain-level comparison rests on the proof above.

I also ran an in-memory stress test with Python `Random(405406)`. For each total crossing count 2 through 7 I drew 28 pairs, choosing the split uniformly from 1 through $n-1$, then generating the left and right words in order with first entry uniform in 0 through 3 and subsequent entries in 0 through 7. Including the two displayed examples gave 111 knot cases. Reversing the constant pivot selection from minimum to maximum preserved all graded ranks and bounds. Both capacity floors dominated the direct homology in every degree. The extra $f_z+p_z$ floor improved the capacities in the two displayed examples.

There is still no estimate controlling the local dimensions or residual multiplicities for favorable cuts of arbitrary units, even along powers. These results do not give detection or finiteness of prime exceptions.
