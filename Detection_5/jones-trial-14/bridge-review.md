# Independent check of the Bockstein comparison

At the supplied dcdfcce1 baseline the goal is to prove that every classical knot in $S^3$ with $V_K=1$ is the unknot. [The bridge argument](bridge.md) passes as a conditional implication and a counterexample to a formal strengthening. It leaves Jones detection open, even in the four-row case.

## The comparison and its hypotheses

Write $W$ for the marked dot in the ordinary integral cube, so $W^2=0$. On an unmarked circle the basis $1,Y=X-W$ is unimodular over the marked ring. Direct expansion gives $Y^2=-2WY$, $\Delta1=Y_1+Y_2+2W$, and $\Delta Y=Y_1Y_2$. For an incident marked circle the merge evaluates at $Y=0$ and the split sends $1$ to $Y+2W$. Cube signs are unchanged. Hence $H=-2W$ in these conventions, in agreement up to parameter sign with [Iltgen–Lewark–Marino, Corollary 2.18](https://arxiv.org/pdf/2110.15107#page=18). The field argument in [Kotelskiy–Watson–Zibrowius, Proposition 3.9 and Corollary 3.10](https://arxiv.org/pdf/1910.14584#page=24) uses $1/2$ for its truncated deformation identification.

In this basis the integral differential is $d_0-2Wd_1$. For reduced cycles modulo two, choose integral lifts $x,y$. The divided differential of $x+Wy$ is
$$
 d_0x/2+W(d_0y/2-d_1x).
$$
Passing to mod-two homology gives $b+WT$. The connecting map induced by $d_1$ counts the length-one bars by [Lewark–Zibrowius, Theorem 3.16](https://arxiv.org/pdf/2208.13612#page=18). This operation differs in construction from the coefficient of $W$ on the marked Floer side. With the [planar and transfer conventions](../marked-grading.md), the edge differential is constant in the shifted basis in characteristic two. After transfer in the strip the connecting map instead sends an $N$-cycle $x$ to $[Lx]$ in $H(N)$.

The knot application takes the graded marked transfer as input. It **additionally assumes** commutation of the unreduced Bockstein with $N+WL$ on the unreduced page in that same splitting modulo $W^2$. The latter is not established by the change of basis or by [Nahm, Corollary 11.17](https://arxiv.org/pdf/2505.01914#page=52). Expanding gives $[b,N]=0$ and $[N,T]=[b,L]$ in characteristic two. On $A_d$ the latter right side is $b_{D,d}L_d+L_{d-1}b_{A,d}$. Thus [the rank argument](mixed-review.md) yields
$$
 t\le \rho\le \operatorname{rank} b_A+\operatorname{rank} b_D .
$$
The bound $t\ge3$ for a hypothetical nontrivial unit uses the stronger graded Floer inputs of [three.md](three.md). The weaker exclusion of balance uses the rank-one and rank-three exclusions in [mixed.md](mixed.md). Commutation after taking $N$-homology cannot supply the missing equality on the page, since $[N,T]x=N(Tx)$ for each $N$-cycle.

## Signed counterexample

On the twelve generators, $bJ$ and $Jb$ cancel on $A_1$. In $NT+TN$ the paths from $A_2$ end at $D_1$ with opposite signs. The remaining paths are $A_1\to D_0$ and $A_3\to D_2$, both positive, exactly the paths of $Lb+bL$. The second has two negative factors in $bL$. All other cross terms in $\{E(-2W),F(W)\}$ vanish, leaving $2W\{b,L\}-2W\{T,N\}=0$. This calculation works over the full integer polynomial ring. The evaluation there is formal. The marked dot interpretation above only requires the quotient by $W^2$.

The [exact replay](bridge_check.py) checked both squares, the mixed products, degrees and signed elimination of all four unit entries, leaving $WL$ on the residual summand. On $H(N)$ the only possible nonzero $b$ on a surviving generator maps $D_3$ to $-D_2$, a boundary. Meanwhile the mixed rank is two per table. The four copies at shifts $0,0,1,1$ and the common origin of [three.md](three.md) give $u-zv=-2z-2z^2+2z^3+2z^4$, with neither inner singleton present. Hence $t=\rho=8$, equal to the total outer Bockstein rank. Both inequalities are attained simultaneously.

This disproves the deduction of balance from the tested identities even with the signed integral sum. A geometric control on the mixed map or another obstruction to realizing the data is still required. The example supplies neither a knot nor integral Floer functoriality.
