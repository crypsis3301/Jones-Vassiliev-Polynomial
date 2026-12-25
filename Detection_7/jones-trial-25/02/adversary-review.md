# Verification of the six-plat witness

I started with [the baseline](../BASELINE.md), [target](../CONJECTURE.md), [C1](../01/VERDICT.md) and [round question](QUESTION.md), then read the [candidate](adversary.md), its [script](adversary.py) and [forward statement](forward.md). The witness passes. This review checks separation from C1 for the universal kernel claim, conditional on the separate verification of the forward theorem. Width five has even genus, so the extra odd-genus spectral condition is outside this example.

## Comparison tests and signs

With the candidate's notation the top matching and the transported bottom matching give the cycle $1,2,5,6,4,3,1$. The block is pure. At exponent zero the two-crossing knot is an unknot. The orientation $+--++-$ is opposite on each matched pair. Each triple twist crosses every pair twice with signed count $2(1-1-1)=-2$. The conjugating words have opposite writhe since the intervening twist is pure. This gives $-22$ per block and $+2$ on the exterior.

Here is a check of the triple-twist relation. On the left ideal with basis $e_1,e_2e_1$, the matrix of $\sigma_1\sigma_2$ in the bracket algebra, with columns for images, is
$$
 \begin{pmatrix}0&-A^{-4}\\1&-A^{-2}\end{pmatrix}.
$$
Its cube is $A^{-6}I$. Symmetry and the braid relation give the same scalar on the other turnback and hence on the whole turnback ideal by right multiplication. The quotient has scalar $A^6$. The actual writhe correction is $A^6$, so the normalized twist has annihilator $(X-1)(X-t^{-3})$. The roots at any nontrivial tenth root of unity are distinct and both have tenth power one. The second normalized factor disappears there, and ten copies of the remaining conjugate act trivially. The value at one is automatic.

In the bracket representation modulo $A-1$, the pure words $a,b$ act trivially. The two inner factors of the outer commutator for $g$ thus have orders of agreement with the identity at least two and three. Indeed $[x,y]-I=(xy-yx)x^{-1}y^{-1}$. This gives order at least five for $g$. On deleting $g,g^{-1}$ modulo that power, the two normalized twists both fix the initial state, using caps $12$ and $34$ respectively. The closure therefore agrees with the unknot through degree four in $A-1$ and in $t-1$, giving $a_2=0$ by the Jones second derivative formula. The tenth roots include $-1$, so the determinant is one. Finally the plat has at most three maxima. For a nontrivial companion summand $L$ the eligible presentation in F1 would give bridge number at least $2(s+1)\ge4$ by the inequalities in the first verdict. For $L=U$ the quotient vanishes. Thus $K_{10k}$ passes C1 for every positive integer $k$.

## Independent determinant checks

I recomputed the Fox map in column convention by multiplying the full-twist maps directly. The pair map adds $2(x-y)$ to both entries. A triple twist sends $v$ to $2(v_1-v_2+v_3)\mathbf1-v$. After the block, before $E$, the coefficients of the two top colors on strands one through five are
$$
\begin{pmatrix}
63743&-16382\\63743&-203582\\-59136&-250943\\128064&-250943\\187200&-187200
\end{pmatrix}.
$$
The sixth color is zero. For rows $r_i$ the independent bottom differences are $r_1-2r_2+r_3$ and $r_2-2r_4+r_5$. Their determinant is $-12927283201$.

I also evaluated the bracket independently at $A^2=i$, so loops vanish. Use the following ordered states, scaled respectively by $1,-i,-i,-1,i$.
$$
 (12)(34)(56),\ (14)(23)(56),\ (12)(36)(45),\
 (16)(23)(45),\ (16)(25)(34).
$$
Strip $A^\epsilon$ from a crossing of braid sign $\epsilon$. Its action adds $\epsilon$ times the following increment to the current column $(t,u,v,r,x)$, by joining the adjacent sites with coefficient $-i\epsilon$.
$$
\begin{array}{c|rrrrr}
1&x-u&0&-r&0&0\\
2&0&t&0&v-x&0\\
3&-u-v&0&0&0&r\\
4&0&0&t&u-x&0
\end{array}
$$
Starting at the first basis vector I obtain after one block
$$
 (-5031936001,11932689600,-8865979200,35043840000,23002948800).
$$
After $E$ only the fourth coordinate contributes to closure, with multiplier $-1$. The stripped scalar with normalization is $A^{68}(-A^3)^{20}=1$. Hence $V_{K_1}(-1)=12927283201$, confirming the absolute minor with the Jones sign fixed.

## Threshold and topological failure

The rectangle omits the straight sixth strand. Its exterior has $h=2$, and the written block length is $2\cdot88+6+60=242$. In the forward bound use $d=43$, $q=903$, $p=1452$ and $C_R=1311168$ at $R=0$. Since $42!$ divides $B_0$, one explicit successful comparison exponent is $s=B_0+10$, with infinitely many larger multiples of ten available.

Let $H$ be boundary homology and $A_E,A_u$ the two piece homologies. At zero the glued cover is $S^3$, so Mayer–Vietoris gives $H\simeq A_E\oplus A_0$ via inclusion. In particular both projections are surjective. Remarking the braid ball preserves this property for every $u$. Therefore the cokernel of the two inclusions together is $H/(L_E+L_u)$ by identifying the targets with the two quotients of $H$ and taking their difference. The boundary is connected, so this cokernel is the first homology of the glued cover. At $u=1$ its order is $12927283201$. The sum of kernels is proper, as required for separation.

Forgetting all but $1,2,4$ kills $a$ and hence $g$. The two triples leave the adjacent full twists $\sigma_1^2,\sigma_2^{20}$. The consecutive Fox differences transform by opposite shears, giving trace $2-2\cdot20=-38$ and determinant one. No positive power has absolute trace two. Every multitwist projects to disjoint twists, including possible boundary twists. On a disk with three marked points disjoint essential nonperipheral curves are parallel, and the boundary twist acts by $-I$. The absolute trace of such a product is two. This rules out central and multitwist powers of the marked braid, including conjugates. It says nothing about other diagrams of the knots.

I reran `python3 -I jones-trial-25/02/adversary.py`. The asserted recurrence and inequalities pass. At $A=2$ the ratio of the scaled to normalized block is $8^{242-22}$, and the exterior and closure cost $16\cdot8^4$. The inequalities imply $|d_{j+2}|>3|d_{j+1}|$ from $|d_{j+1}|>3|d_j|$ by the reverse triangle inequality. Thus the separate growth certificate also works. Neither this separation nor growth settles detection, finiteness or a fourth-cover rank bound.
