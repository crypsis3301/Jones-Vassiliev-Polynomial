# Independent review of the four-row completion test

**Verdict.** I verified both directions of the corrected [criterion](strip.md) using $S_p$. The original test with $T_p$ in its place fails in both directions for a prescribed off-origin Bar–Natan singleton. The correction leaves the unbounded-interval conclusion intact. This review uses the dcdfcce1 baseline and assumes the graded input of [Trial 13](../jones-trial-13/levels-review.md). It does not establish the comparison itself or decide whether every classical knot in $S^3$ with ordinary Jones polynomial one is the unknot.

## What survives cancellation

I use a finite free complex over $\mathbb F_2[W]$ with $\deg W=(-1,1)$ and differential of degree $(-1,0)$ in $(d,j\bmod 2)$. The [transfer hypothesis](../marked-grading.md) additionally requires $\Delta i$ odd and at least three, $\Delta j=\Delta i-1+e$ for an entry $W^e$. In the four consecutive rows this forces $\Delta i=3$. The constant blocks are $M:A_d\to C_{d-1}$ and $N:B_{d+1}\to D_d$, and the only remaining block is $WJ:A_d\to D_d$. Reduce $M,N$ over the field in each degree. Clearing $WJ$ on the pivot columns of $M$ by row operations and on the pivot rows of $N$ by column operations leaves precisely
$$
W\bar J_d:\ker M\longrightarrow \operatorname{coker}N.
$$
The operations respect the two retained gradings. The pivot rows used in the first operation and pivot columns used in the second have no other entries, so no higher powers arise. Thus the original population minus the constant pairs contains $r_d=\operatorname{rank}\bar J_d$ copies each of $A_d,D_d$. Over the fraction field the homology has dimension one. Consequently the total excess over these copies is exactly one, with every cell's excess nonnegative. This proves necessity of the population form even if the remaining copy is in an inner row.

For the converse, consider any reduced complex with differential $D$ divisible by $W$, free homology rank one and only length-one torsion. The nonzero Smith factors of $D$ are all $W$, since $\operatorname{coker}D$ is an extension of the free module $\operatorname{im}D$ by homology. Thus $F=D/W$ is square-zero of degree $(0,1)$ and has the same rank $r$ over the fraction field and modulo $W$. Choose homogeneous $x_1,\ldots,x_r$ lifting a source basis complementary to $\ker(F\bmod W)$. Their images $Fx_i$ and the $x_i$ are independent modulo $W$. Complete them there by a homogeneous singleton and lift it to $y$. These vectors form a polynomial basis. Indeed any nonzero term of their change-of-basis determinant has the same total exponent by homogeneity, and the determinant has nonzero constant term. Over the fraction field the $Fx_i$ span the image, so $Fy=\sum h_iFx_i$ with polynomial coefficients by the basis property. Replace $y$ by $y-\sum h_ix_i$, preserving its grading and making it a cycle. This gives the asserted graded split into $W$ pairs and one free generator, including the case $r=0$.

If $r>0$, all source parities must equal $j_A\bmod 2$ under the fixed comparison. The mod-$W$ homology and its linear map recover the multiplicities $r_d$ and the singleton's level and parity. The comparison alone does not fix its full row. For a prescribed row the test applies to that placement. If only parity is known, take the union over compatible placements. For example, in rows $0,1,2,3$ and levels $[0,3]$ with $Y=A_0$, the placement $H=A_0$ works. The placement $H=C_0$ has the same retained grades and fails because $K_A(0)=-1$. Two squares at consecutive indices make the first example occupy all four rows.

## Why the shift matters

Use rows $0,1,2,3$, levels $[0,3]$ and $Y=C_2$ in both examples. Each $H$ has the required two Euler totals. The row targets after removing $Y$ are $(1,0,-1,0)$, so $\eta=1$.

* With $H=C_2$ one has $K=0$. The original test passes with both capacities zero. In fact $S_1=1$ forces an odd-indexed $c$ pair, impossible since $D_3$ has zero capacity.
* With $H=A_0$ one has $T=1-z+z^2$. The original even demand two exceeds capacity one. Yet $P_2,Q_2,P_3,Q_3$ give a completion with Bar–Natan pairs $c_0,u_2,u_3,v_1$ and singleton $C_2$. The four full row alternating sums are $(1,0,0,0)$.

## Rechecking the corrected test

Write all row sums using $(-1)^d$. The factor converting them to cohomological signs on row $r$ is $(-1)^{j_r}$. Since $i_Y=0$, the target after removing $Y$ is
$$
E_r=\mathbf1_{j_r=0}-(-1)^{j_Y}\mathbf1_{r=\mathrm{row}(Y)}.
$$
For $f$ as in the candidate, $f(-1)$ is the total cohomological sign of $K$ times $(-1)^{j_A}$, hence zero. The contributions of $a,b,c,m$ to $f$ are respectively $(1-z^2)a,-(1-z^2)b,(1+z^3)c,-(1+z)m$. The other four types vanish. Therefore
$$
T(1)=c(1)-m(1),\qquad
T(-1)=2(a-b+c-m)(-1)+c(-1)+m(-1).
$$
The parenthesis at $-1$ is the row difference $E_A-E_B=\eta$. Taking the two parity components gives exactly $S_p=c_p^{\rm tot}-m_{1-p}^{\rm tot}$, where the superscript denotes summation over indices of that parity. The four corner signs and bounds on $c_L,c_{U-2}$ follow from the missing constant arrows there.

Conversely choose $c,m$ as prescribed using $S_p$. Both parities occur strictly inside the level interval, even at $U-L=3$. The two evaluations ensure that the polynomial for $a-b$ is integral and supported on $[L,U-1]$, and that $(a-b+c-m)(-1)=\eta$. Splitting by coefficient signs gives nonnegative endpoint minima because $m_L=m_U=0$ and the endpoint capacities hold. At any interior index set
$$
(P_d,Q_d,u_d,v_{d-1})=(t,t+R_1-R_2,t+R_1,t+R_3).
$$
The fourth equation follows from $R_1-R_2-R_3+R_4=0$. A sufficiently large integer $t$ makes all counts nonnegative.

Finally write $X$ for the deviations of the four resulting row sums from $E$. The Euler totals give $\sum X_r=0$ and $X_A-X_B+X_C-X_D=0$. The imposed difference gives $X_A=X_B$, hence $X=(x,x,-x,-x)$. Increasing $t$ at index $d$ adds $(-1)^d(1,1,-1,-1)$. Both parities occur, so the correction never requires decreasing a multiplicity. Restoring $Y$ now gives exactly the Jones Euler polynomial one. The two differentials can be realized independently by the specified disjoint pairs. With $U-L\ge5$, the indices strictly between $L$ and $U-2$ include both parities, verifying the unbounded-interval conclusion. This is a formal completion result only. Knot realization and further compatibility of the two maps remain outside its scope.
