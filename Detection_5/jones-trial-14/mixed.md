# A rank discrepancy forced at span three

At dcdfcce1 the goal is ordinary Jones detection for all classical knots in $S^3$. Here is a test for **joint** data, conditional for knots on [Trial 13's minus transfer](../jones-trial-13/flow.md). It needs neither an absolute Floer shift nor the connecting-map comparison. A further compatibility that would exclude span three is open.

Use [the four-row notation](strip.md) with $d=j-i$, rows $A,B,C,D$ in increasing half-quantum order, and record multiplicities by Laurent polynomials in $z$ with exponent $d$. Assume the Jones Euler polynomial is one. After accounting for constant transfer pairs $P_d:A_d\to C_{d-1}$ and $Q_d:B_d\to D_{d-1}$, the remaining population is $X_d$ copies of each of $A_d,D_d$ plus a single vertex $N$. Thus $R=1+2X(1)$ is the mod-two hat Floer rank under the transfer hypothesis. Write $N_A,\ldots,N_D$ for the four components of $N$. Exactly one is a monomial of coefficient one. Write $Y$ similarly for the Bar–Natan singleton. Use the following Bar–Natan bar counts indexed by source level.
$$
 u:A_d\to B_d,\quad v:C_d\to D_d,\quad m:B_d\to C_d,\quad
 a:A_d\to C_{d+1},\quad b:B_d\to D_{d+1},\quad c:A_d\to D_{d+2}.
$$

**Proposition.** If the coefficientwise inequalities
$$
 -zN_C\ \le\ u-zv\ \le\ N_B \tag{1}
$$
hold, then $R\le3$. In particular for a hypothetical nontrivial unit at span three, at least one inequality fails. The last step uses [Trial 13's exclusion of ranks one and three in the strip](../jones-trial-13/flow.md), including the knot Floer input there.

**Proof.** Subtract $z$ times the population of $C$ from that of $A$. Separately subtract $z^{-1}$ times that of $B$ from that of $D$. This eliminates the constant pairs. With $w=u-zv$, the two expressions for $X$ are
$$
\begin{aligned}
 X&=(1-z^2)a+c-zm+L,\\
 X&=(z-z^{-1})b+z^2c-z^{-1}m+J,\\
 L&=w+Y_A-N_A-zY_C+zN_C,\\
 J&=-z^{-1}w+Y_D-N_D-z^{-1}Y_B+z^{-1}N_B .
\end{aligned}
$$
By (1), either $w=0$, or $w=N_B\ne0$, or $w=-zN_C\ne0$. In the second case $w$ moves the $N$ term from $J$ to $L$, and in the third it moves that term from $L$ to $J$. Thus across $L,J$ there are exactly two signed monomial contributions before cancellation, one from each singleton.

Subtracting the two formulas gives
$$
 (1-z^2)S=J-L,\qquad S=a+z^{-1}b+c+z^{-1}m .
$$
The two contributions to $J-L$ have opposite signs by evaluation at one, and equal exponent parity by evaluation at minus one. This includes cancellation at the same exponent. Thus $L,J$ are supported in one common parity. So is $S$, since multiplication by $1-z^2$ is injective on each parity of finite Laurent polynomials. Nonnegativity of the four summands of $S$ puts $a,c,zm$ in that very parity too. The first formula for $X$ puts every nonzero $X_d$ there.

The Euler identity at $t=-1$ is the total signed level count one. Constant pairs cancel, so $2X(-1)\pm1=1$. Since $|X(-1)|=X(1)$, we get $X(1)\le1$, proving the proposition.

## What commutation would imply

On the same reduced Khovanov space let $P_d,Q_d$ now denote actual constant transfer blocks, and $U_d:A_d\to B_d$, $V_{d-1}:C_{d-1}\to D_{d-1}$ the corresponding blocks of the first Bar–Natan differential. Their ranks are $u_d,v_{d-1}$ by reduction of the deformation modulo the square of its parameter, equivalently the length-one bar counts. The ranks of $P_d,Q_d$ give the constant pair counts. The strip reduction makes $\dim\ker Q_d=(N_B)_d$ and $\dim\operatorname{coker}P_d=(N_C)_{d-1}$.

If $Q_dU_d=V_{d-1}P_d$ for all $d$, the common rank is at least $u_d-(N_B)_d$ and at most $v_{d-1}$. It is also at least $v_{d-1}-(N_C)_{d-1}$ and at most $u_d$. These are (1). More generally the rank of $Q_dU_d-V_{d-1}P_d$ is at least
$$
 \max\{0,\ u_d-v_{d-1}-(N_B)_d,\ v_{d-1}-u_d-(N_C)_{d-1}\}.
$$
This bound holds under **any** bidegree-preserving identification of the two reduced spaces. It needs no simultaneous normal form. In particular changing bases separately cannot restore commutation if (1) fails. The implication from commutation is one-way. Separate square-zero equations do not give the mixed equation. A homotopy of maps on a common complex inducing this equality on reduced homology would suffice if both induced blocks are identified as above.

In one untranslated table of [three.md](three.md) one has $u=z^2+z^3$, $v=1+z$. Hence $u-zv=z^3-z$. Doubling this table and doubling its translate by one with a common origin gives $2(1+z)(z^3-z)$, violating (1) as required. Conversely, the [earlier five-row example](../../Detection_4/05-colors.tex#L687) already admits commuting maps with genuine Floer input and formal Euler polynomial one. The argument here depends on the four-row shapes. It neither asserts commutation for actual knots nor settles the larger spans.
