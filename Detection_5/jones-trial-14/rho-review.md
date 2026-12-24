# Independent check of the mixed rank refinements

At dcdfcce1 the target is whether every classical knot in $S^3$ with ordinary Jones polynomial one is the unknot. I checked [mixed-review.md](mixed-review.md) against [mixed.md](mixed.md), [three.md](three.md) and the [span-three transfer](../jones-trial-13/flow.md). Both refinements and the appended sharp example pass. For knots the transfer, Bar–Natan normal form and, for the lower bound three, the graded comparison used in the three-level theorem remain hypotheses of this check.

## Bounding the two maxima

In the four-row model write $w=u-zv$, $k_d=(N_B)_d$, $\ell_d=(N_C)_{d-1}$. Put $w'_d=\min(k_d,\max(-\ell_d,w_d))$, $E=w-w'$ and $t=\sum_d|E_d|$. The two product ranks in square $d$ lie between $u_d-k_d$ and $u_d$, and between $v_{d-1}-\ell_d$ and $v_{d-1}$, respectively. The triangle inequality for rank gives a discrepancy of at least $|E_d|$. The blocks have separate domains and targets, proving $\rho\ge t$.

Eliminating the constant pairs from the four row counts as in [mixed.md](mixed.md) gives
$$
X=L+(1-z^2)a+c-zm=J+(z-z^{-1})b+z^2c-z^{-1}m.
$$
Hence with $S=a+z^{-1}b+c+z^{-1}m$ we have
$$
(1-z^2)S=J-L,\qquad S+L-X=z^2a+z^{-1}b+(z+z^{-1})m\ge0
$$
coefficientwise. For $w'$ the possible nonzero corrections $N_B$ or $-zN_C$ merely relocate the minus singleton between $J$ and $L$. This leaves two signed terms in $J-L$, counted with origin even if they cancel. Restoring $E$ adds $-z^{-1}E$ from $J$ and $-E$ from $-L$. Each unit of $E$ thus contributes once in each exponent parity. In parity $p$, if $h_p$ singleton terms occur, the $h_p+t$ terms have sum zero by the first identity, so exactly $T_p=(h_p+t)/2$ are positive.

For $d$ of parity $p$, telescope from below the finite support. Then
$$
X_d\le S_d+L_d=J_d+\sum_{r\ge1}(J_{d-2r}-L_{d-2r})\le T_p .
$$
The final expression before the inequality uses only the $J$ terms at $d$ and all terms at earlier indices of that parity. It never reuses a term. Thus if $M_p$ denotes the maximum of $X_d$ on parity $p$, then $M_0+M_1\le t+1$ and $2M_p\le t+h_p$. In particular, when the singleton terms have the same parity after clipping, $t$ is even.

By [three.md](three.md) for nontrivial units, in Floer indexing both parity totals are at least three. All counts are even apart from at most one odd count. Consequently neither parity can have maximum below two. A global shift merely permutes the maxima. This proves $\rho\ge3$, strengthened to $\rho\ge4$ in the same-parity case just noted.

## Attaining the minimum

In one square use $u,v,p,q,k,\ell$ as in the exact minimum lemma. Fix $P,Q$ and vary the identifications on the four corners. These act independently on the source and target of $U$ and on those of $V$. Hence $U,V$ can be any matrices of their respective ranks. Other Bar–Natan blocks change by the same conjugation, which preserves all differential relations.

Choose bases putting $Q$ and $P$ separately in rectangular identity form. The possible ranks $r$ of $QU$ are exactly $[\max(0,u-k),\min(u,q)]$ in integers. Choose $r$ independent image vectors of $U$ in the first $q$ coordinates of $B$ and $u-r$ in the remaining $k$. Likewise the ranks $s$ of $VP$ run through $[\max(0,v-\ell),\min(v,p)]$. Send $s$ of the first $p$ coordinates of $C$ and $v-s$ of its remaining coordinates to independent outputs, killing the others.

For fixed $r,s$, precompose $U$ and postcompose $V$ by independent automorphisms. Choose a domain basis whose last $\dim A-s$ vectors span $\ker(VP)$ and a target basis whose first $r$ vectors span $\operatorname{im}(QU)$. Precomposition arranges that $QU$ carries the first $r$ domain vectors to the corresponding targets and kills the rest. Postcomposition achieves this for $VP$ at rank $s$. The mixed rank is exactly $|r-s|$. The least possible value is therefore
$$
\max\{0,u-k-\min(v,p),v-\ell-\min(u,q)\}.
$$
Each bidegree belongs to just one square, so all these minima can be realized together under arbitrary graded identifications. This does not assert that a prescribed geometric identification attains them.

## Sharpness in the formal model

For the appended example $P=z^2+2z^5+z^8+z^9+z^{10}$ and $Q=z^2+z^3+z^9+z^{10}$. Building the two endpoint populations separately gives identical rows, of sizes $15,4,6,12$, with $i$-signed counts $1,0,0,0$. Thus $h=37$ and $R=1+2X(1)=17$. Surjectivity of $P_d$ and injectivity of $Q_d$ hold even at the ends. The first product has rank one precisely at $d=9,10$, the second precisely at $d=2$. Hence $\rho=t=3$ for every identification. The rectangles and conjugates at $3,4$ supply the specified even-to-odd linear pairs with opposite Alexander Euler contributions and leave the origin free. The example permits distinct singletons $N_A=1$, $Y_D=z^3$.

Running `python3 -I jones-trial-14/rho_check.py` checked the example and all 650 dimension and rank tuples with corner dimensions at most two over $\mathbb F_2$. The unrestricted statements follow from the proofs above. No upper bound on the geometric mixed rank or knot realization of the formal example follows, leaving the detection question open.
