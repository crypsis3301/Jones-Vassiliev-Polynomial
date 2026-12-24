# Independent review of the span-three mixed map

**Verdict.** At dcdfcce1, [mixed.md](mixed.md) passes under the stated [minus transfer](../jones-trial-13/flow.md) and Bar–Natan normal form. The target remains to prove that every classical knot in $S^3$ with Jones polynomial one is the unknot. The conclusion here quantifies a necessary failure of commutation at half-quantum span three. No upper bound on this failure for actual knots has been established here.

## Population and rank checks

Use the notation of [mixed.md](mixed.md). In row order $A,B,C,D$ the four population equations are
$$
\begin{aligned}
 P+X+N_A&=u+a+c+Y_A,\\
 Q+N_B&=u+m+b+Y_B,\\
 z^{-1}P+N_C&=v+m+za+Y_C,\\
 z^{-1}Q+X+N_D&=v+zb+z^2c+Y_D .
\end{aligned}
$$
Here $A_d\to C_{d-1}$ and $B_d\to D_{d-1}$ are the only constant blocks, and projection of the linear block from kernel to cokernel leaves only $A_d\to D_d$. This gives the indicated populations by the localized rank-one condition. All four signs and shifts in the resulting $L,J$ follow by taking the first equation minus $z$ times the third and the fourth minus $z^{-1}$ times the second. In particular the coefficient of $m$ in the difference of the two formulas for $X$ is $z^{-1}-z$. Thus
$$
 (1-z^2)S=J-L,\qquad S=a+z^{-1}b+c+z^{-1}m.
$$

The first deformation map records exactly the length-one bars. Indeed, on mod-parameter homology the connecting map for reduction modulo the parameter squared kills every bar of greater length and has rank one on each length-one bar in the indicated grades. This calculation requires no joint choice of basis with the minus map. The kernel of $Q_d$ has dimension $(N_B)_d$, and the cokernel of $P_d$ has dimension $(N_C)_{d-1}$. Composition therefore loses at most these ranks from $U_d$ and $V_{d-1}$ respectively. With $w=u-zv$, put
$$
 e_d=\max(0,w_d-(N_B)_d,-w_d-(N_C)_{d-1}),\qquad t=\sum_d e_d .
$$
For any grading-preserving identification, the rank inequality for a difference of maps gives
$$
 \rho=\sum_d\operatorname{rank}(Q_dU_d-V_{d-1}P_d)\ \ge\ t .
$$
The targets for different $d$ are distinct graded summands, so this is the rank of the direct sum of the mixed blocks. The characteristic-two signs in the maps do not change the integer population equations.

## Quantitative refinement

For parity $p$, let $M_p=\max_{d\equiv p\bmod2}X_d$, taking zero for empty support. Then
$$
 \boxed{\quad \rho\ \ge\ t\ \ge\ M_0+M_1-1 .\quad}
$$

Clip $w_d$ to the integer interval $[-(N_C)_{d-1},(N_B)_d]$, obtaining $w'_d$. Put $D=w-w'$, so $\sum_d|D_d|=t$. For $w'$ in place of $w$, the two expressions
$$
 L'=w'+Y_A-N_A-zY_C+zN_C,\qquad
 J'=-z^{-1}w'+Y_D-N_D-z^{-1}Y_B+z^{-1}N_B
$$
contain just two signed unit monomials in total before cancellation. Indeed $w'=0$ keeps the two singleton terms in place, $w'=N_B\ne0$ moves the $N$ contribution into $L'$, and $w'=-zN_C\ne0$ moves it into $J'$. For the actual expressions $L=L'+D$ and $J=J'-z^{-1}D$, expand each coefficient of $D$ into signed units. Then $J-L$ has $2+2t$ terms counted **before** cancellation, retaining their origins in $J$ or $-L$.

On each parity the coefficient sum of $J-L$ vanishes by $(1-z^2)S=J-L$. Thus that parity has the same number $T_p$ of positive and negative terms, with $T_0+T_1=1+t$. The nonnegative bar counts give
$$
 S+L-X=z^{-1}b+z^{-1}m+z^2a+zm\ \ge\ 0
$$
coefficientwise. At each $d\equiv p\bmod 2$,
$$
 X_d\le S_d+L_d=S_{d-2}+J_d
 =\sum_{\substack{k<d\\ k\equiv p\bmod2}}(J_k-L_k)+J_d\ \le\ T_p .
$$
The last sum selects a subset of the signed units on that parity, even when equal exponents cancel in $J-L$. This proves the bound. More precisely, if $h_p$ of the two original singleton contributions to $J'-L'$ have exponent parity $p$, then $2T_p=t+h_p$ since each residual unit from $D$ contributes once on each parity. In particular $t\ge 2\max(M_0,M_1)-2$ as well.

## Consequences and scope

When $t=0$, one parity has $T_p=0$, so $X$ lies entirely in the other. The Jones Euler identity evaluated at $-1$ gives $2X(-1)+(-1)^{d_N}=1$ since each constant pair cancels. Hence $X(1)\le1$, recovering $R\le3$. Exclusion of ranks one and three for nontrivial units uses [Trial 13's knot input](../jones-trial-13/flow.md). Obtaining a positive lower bound on $\rho$ in this way needs no relative comparison of the linear direction with Alexander parity.

With the stronger graded comparison of [three.md](three.md), a nontrivial unit at span three must satisfy **$\rho\ge3$**. Indeed each parity occurs among the positive ranks by its signed count and at least three occupied linear levels. The even-level counts are even. The odd-level counts are even except possibly for one odd singleton level, and their total is at least three by the bounds in that note. Thus both maxima are at least two. A common shift of level can interchange the two maxima without affecting the bound.

As a check, the untranslated table has $w=z^3-z$ and $X=1+z^3$. Two copies of each of the translates by zero and one, with a common origin singleton, give $t=8$ and $M_0=M_1=2$. This illustrates that the displayed lower bound can be strict. The open step is to establish a sufficiently small mixed rank from geometric information on the actual maps, or obtain a separate obstruction. Separate square-zero identities do not imply such a rank bound. Neither this conditional four-row obstruction nor the formal controls address detection at larger spans.

## Exact minimum over graded identifications

The rank estimate can also be made exact when arbitrary bidegree-preserving identifications of the two spaces are permitted. In one square abbreviate $u=u_d$, $v=v_{d-1}$, $p=\operatorname{rank}P_d$, $q=\operatorname{rank}Q_d$, $k=\dim\ker Q_d$, $\ell=\dim\operatorname{coker}P_d$. The minimum mixed rank in that square is
$$
 \max\{0,\ u-k-\min(v,p),\ v-\ell-\min(u,q)\}.
$$
Indeed the possible ranks of $Q_dU_d$ are all integers from $\max(0,u-k)$ to $\min(u,q)$, by varying the intersection of the $u$-dimensional image of $U_d$ with the kernel of $Q_d$ in $B_d$. Independently, varying the kernel of $V_{d-1}$ relative to the image of $P_d$ in $C_{d-1}$ gives every rank of $V_{d-1}P_d$ from $\max(0,v-\ell)$ to $\min(v,p)$. The displayed quantity is the distance between these two integer intervals.

Take nearest ranks $r,s$ in the respective intervals. Changing the identification on $A_d$ permits arbitrary precomposition of the first product by an automorphism. Changing the identification on $D_{d-1}$ permits arbitrary postcomposition of the second. Choose a source basis in which the last vectors after the first $s$ span the second kernel, and a target basis whose first $r$ vectors span the first image. The allowed changes put the first product in the form carrying the first $r$ source vectors to their corresponding targets and killing the rest, and the second in the analogous form with $s$. The difference has rank $|r-s|$, the minimum by the rank inequality. These choices do not constrain any other square since each graded space appears in just one. They conjugate the entire first Bar–Natan differential, preserving its square-zero equation automatically. Summing the displayed quantities therefore gives the exact minimum of $\rho$. This describes the flexibility of abstract graded identifications only.

## Sharp formal example at rank three

Take rows $j=0,1,2,3$, minus singleton $N_A=1$ and Bar–Natan singleton $Y_D=z^3$, both at $i=0$. Put
$$
\begin{aligned}
 X&=2(z^3+z^4+z^6+z^7),\\
 u&=z^9+z^{10},\qquad v=z,\qquad m=0,\\
 a&=2z^3+z^6+z^7+z^8,\qquad b=z^2+z^3,\\
 c&=1+z^2+2z^4+2z^5+z^6+z^7,\\
 P&=zv+z^2a,\qquad Q=u+b.
\end{aligned}
$$
The inner row equations are immediate. The outer row equations reduce to
$$
 u+a+c-P-1=X=v+zb+z^2c+z^3-z^{-1}Q,
$$
which holds coefficientwise. Each of $P,Q,X$ vanishes at $-1$, giving the required Euler identity in every row. The row dimensions are $15,4,6,12$, so $h=37$ and $R=17$. Independent disjoint pairs realize both differentials. Here $w=-z^2+z^9+z^{10}$, and $P_d$ is surjective and $Q_d$ injective in every square. At each of the three indicated exponents precisely one product has rank one and the other vanishes. Elsewhere both vanish. Thus **$\rho=t=3$ for every identification**, with $M_0=M_1=2$.

The graded equal-variable data also lift to the formal two-variable model in [three.md](three.md). Use the rectangle and its conjugate there at bottom levels $3,4$, plus the free origin. At each bottom $b$ these give two linear pairs each at $b,b+3$, from even to odd Alexander parity, as prescribed by $X$. Translating the bottom by one negates all Alexander Euler contributions, so the Alexander polynomial is one. This uses the Floer rectangles only, replacing the Khovanov tables from that construction by the rows above. The two prescribed singletons differ. No geometric realization, or identification of their concordance invariants, is assumed.
