# Why an unreduced Bockstein comparison would still leave a mixed term

At the supplied dcdfcce1 baseline the target is to prove that every classical knot in $S^3$ with $V_K=1$ is the unknot. The proposed [balance test](mixed.md) would rule out half-quantum span three under the [marked transfer](../../Detection_4/03b-gradings.tex). I found no proof of balance for knots. There is an algebraic obstruction even to an argument assuming compatibility with the integral Bockstein.

## Which connecting map is which

Use reduced mod-two Khovanov homology of the mirror. Write $T$ for the first reduced Bar–Natan differential and $b$ for the reduced even integral Bockstein modulo two. Their $(i,j)$ degrees are $(1,1)$ and $(1,0)$, with $j$ half the quantum degree. Write $N$ for the constant height-three block of the transfer and $L$ for the coefficient of $W$ at that height. They have degrees $(3,2)$ and $(3,3)$. On the four rows $N=P+Q$ and $L$ runs from $A$ to $D$. This $N$ denotes a map, distinct from the singleton in [mixed.md](mixed.md).

* [Nahm, §§4, 11.4–11.5, Corollary 11.17](https://arxiv.org/pdf/2505.01914#page=52) works in characteristic two. With $W$ the marked variable and $X^2=W^2$, putting $Y=X+W$ gives $Y^2=0$ and the ordinary reduced edge complex extended over $\mathbb F_2[W]$. See the [planar-map and contraction check](../marked-grading.md). Thus the connecting map for reduction modulo $W^2$ at the edge complex vanishes. On the transferred complex the same extension gives $L$ on $H(N)$ in the strip. Neither operation gives $T$. The field version of [Kotelskiy–Watson–Zibrowius, Proposition 3.9](https://arxiv.org/pdf/1910.14584#page=24) identifying the unreduced complex with the reduced deformation modulo $H^2$ uses division by two. Their Corollary 3.10 explains the split in characteristic two.
* There is a precise integral substitute. Use the reduced Bar–Natan quotient with marked label $Y=0$, $Y^2=HY$, $\Delta 1=Y_1+Y_2-H$, $\Delta Y=Y_1Y_2$. On the integral unreduced ordinary complex write $W$ for the marked dot, $W^2=0$. Substituting $Y=X-W$ on each other circle gives exactly these maps at $H=-2W$. Indeed $X^2=0$, and $\Delta(X-W)=X_1X_2-W(X_1+X_2)=Y_1Y_2$. On a marked split $\Delta 1$ becomes $Y_{\rm new}+2W$ and a marked merge sets the other $Y$ to zero. Compare [Iltgen–Lewark–Marino, Corollary 2.18](https://arxiv.org/pdf/2110.15107#page=18) with the opposite parameter sign. Modulo two this agrees with the preceding splitting.
* Consequently in this splitting the unreduced mod-two Bockstein is $b+WT$. To see this, write the integral reduced differential as $d_0+Hd_1+\cdots$. Lift a mod-two cycle $x+Wy$ to integral coefficients. Divide its differential at $H=-2W$ by two and reduce again, obtaining $b[x]+W(b[y]+T[x])$ on homology. Here $d_1\bmod 2$ induces the connecting map for $H^2=0$, counting the length-one bars by [Lewark–Zibrowius, Theorem 3.16](https://arxiv.org/pdf/2208.13612#page=18). This agrees with the unreduced Turner–Bockstein relation of [Shumakovitch, Lemma 3.2.A](https://arxiv.org/pdf/1806.05168#page=9).

Suppose in addition that the unreduced Bockstein commutes with the unreduced $d_3=N+WL$ in this identification. This is an extra hypothesis. Equating coefficients in $\mathbb F_2[W]/W^2$ gives
$$
 [b,N]=0,\qquad [N,T]=[b,L].
$$
In particular the desired mixed block equals $b_{D,d}L_d+L_{d-1}b_{A,d}$, where $b_{E,d}:E_d\to E_{d-1}$. Its total rank is at most $\operatorname{rank} b_A+\operatorname{rank} b_D$. Under this extra hypothesis [the lower bound](mixed-review.md) therefore requires at least $t$ total outer Bockstein rank, at least three with the stronger graded input there. Vanishing of the outer Bocksteins would suffice. Commutation on $H(N)$ alone loses the needed information because $[N,T]$ always induces zero there.

## A signed test of the stronger hypothesis

On each untranslated twelve-generator table of [three.md](three.md), an entry $A_1C_0$ means $A_1\to C_0$ with coefficient $+1$. Use the following signed maps, zero elsewhere.
$$
\begin{aligned}
 b&=A_1A_0-D_3D_2,\\
 T&=A_2B_2+A_3B_3+C_0D_0+C_1D_1,\\
 J&=A_0D_2+A_1D_3,\\
 N&=A_1C_0+A_2C_1-B_2D_1+B_3D_2,\\
 L&=A_0D_0-A_3D_3 .
\end{aligned}
$$
Define $E(H)=2b+HT+H^3J$ over $\mathbb Z[H]$ and $F(W)=N+WL$ over $\mathbb Z[W]$. Then
$$
 E(H)^2=F(W)^2=0,\qquad E(-2W)F(W)+F(W)E(-2W)=0 .
$$
Indeed $bJ+Jb=0$ by cancellation on $A_1$, and the other products in the squares vanish individually. The only nonzero mixed anticommutators are
$$
 NT+TN=bL+Lb=A_1D_0+A_3D_2 .
$$
Their coefficients in the last identity cancel. Thus the example even admits a square-zero integral sum with terms of heights one and three. Cancelling the unit pairs $A_1C_0,A_2C_1,B_2D_1,B_3D_2$ in the sum leaves just $WL$ on $A_0,A_3,D_0,D_3$. No correction occurs because the first two targets have no other input and the last two sources have no other output.

Modulo two the first differential is $HT+H^3J$, and at $H=0$ its integral Bockstein is $b$. This $b$ acts trivially on $H(N)$ since $D_2$ is a boundary and $A_1$ is not a cycle. The unreduced Bockstein commutes with $F$ modulo $(2,W^2)$, yet the mixed block has rank two per table. Taking two copies at level translation zero and two at translation one plus the common origin singleton gives the [formal two-block model](three.md), with $u-zv=2(1+z)(z^3-z)$ and $N_B=N_C=0$ in the singleton notation. Hence the rank inequalities themselves fail. This is a counterexample to a formal implication only. There is no construction of a knot or geometric cube with these matrices.

## Scope of functoriality

[Baldwin–Hedden–Lobb, Theorem 1.5](https://arxiv.org/pdf/1509.04691#page=5) supplies morphisms for cobordisms within a Khovanov–Floer theory. Even granting such functoriality here, ordinary Khovanov cobordism maps preserve homological degree, whereas $T$ raises it by one. One still needs a filtered operation realizing $T$. [Nahm's 2026 pointed theory, §§1.3, 3 and 6](https://arxiv.org/pdf/2605.08457#page=5) treats decorated cobordisms and basepoint actions. I found no such lift there. [Instanton 2-torsion and fibered knots, Remarks 1.17–1.18](https://arxiv.org/pdf/2512.24206#page=5) discusses an analogy between two truncated theories. It supplies no identification of their two connecting maps. The missing input remains a geometric control on $[N,T]$ or its rank. Even the stronger integral algebra tested above permits nonzero $[b,L]$ before taking $N$-homology.
