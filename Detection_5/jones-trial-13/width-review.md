# Independent check of the span $(3,3)$ exclusion

**Conditional pass.** At the supplied dcdfcce1 baseline, assume the [graded marked comparison](../marked-grading.md) used in [flow.md](flow.md) and [lift.md](lift.md). For a nontrivial classical knot $K\subset S^3$ with $V_K=1$, half-quantum span three of reduced mod-two Khovanov homology forces $\operatorname{span}(j-i)\ge4$. The new case is equality of both spans to three. Smaller diagonal spans were covered in [flow-review.md](flow-review.md). The [general detection question](CONJECTURE.md) remains open.

I checked the proposed weight and moment argument in [lift-width.md](lift-width.md) and the remaining singleton case below. I take the underlying comparison and [two-variable Floer inputs, §§1–3](../../Detection_1/JVP_rank_nine.tex) as hypotheses. In particular, the comparison must respect relative level and Alexander parity simultaneously on mod-$W$ homology and its connecting map modulo $W^2$. The direction of the linear terms needs this extra information beyond their total rank.

## Reduction to at most one interior pair

Index rows $A,B,C,D$ and levels $0,1,2,3$ from the minima on the mirror. The weight $+1$ on $A_2,D_1$ and $-1$ on $B_0,B_2,C_1,C_3$ gives zero on all six possible constant minus edges $A_d C_{d-1},B_d D_{d-1}$ for $1\le d\le3$. The four linear edges $A_d D_d$ have weights $0,1,1,0$. Of the twenty allowable Bar–Natan edges, those incident to a positive vertex are exactly $A_2 B_2,A_2 C_3,C_1 D_1,B_0 D_1$. Each has weight zero, and the remaining edges have weight at most zero. The positive vertices have the parity of $i(A_0)$, the negative vertices the other parity. Since both singleton copies have even $i$ by Euler characteristic at one, their weights differ by at most one. Thus $x_1+x_2\le1$.

After constant cancellation, the two Alexander parity dimensions at level $d$ are $x_d$ each with a single extra dimension somewhere. Call the parities corresponding to rows $A,D$ source and target. The linear map runs from source to target in every level. Indeed the connecting map is the projected linear block of the transferred complex, and $U,V$ terms in the reduced knot model go to distinct Alexander degrees on each fixed Alexander summand. In particular a vertical term with $v=1$ cannot start in target parity. The dimension statement requires no choice of matched basis homogeneous in Alexander degree.

For the vertical differential use a disjoint matching of nonzero entries in an Alexander and Maslov homogeneous basis. Its rank is $(R-1)/2$ at hat rank $R$. The coordinate span of independent columns meets the kernel trivially, so the image, contained in the kernel, projects injectively to the complementary coordinates. A maximal minor there gives this matching. We need offset conservation only on its chosen pairs. The unmatched vertical generator may differ from the extra dimension in the parity counts.

## Exactly one interior pair

We may reflect the case $x_2=1$ algebraically by dualizing the complexes, negating $(i,j)$ and $(M,a)$ and transposing the arrows. The relative level becomes $3-d$, source and target exchange, and all differential increments, conjugation symmetry, ranks and vanishing moments persist. This avoids any need for a canonical choice of transfer on the mirror.

Suppose $x_1=1$. Conjugation pairs opposite nonzero Alexander degrees at each fixed level. Therefore the extra dimension is odd Alexander parity at level one, and $X=x_0,Z=x_3$ are even. Since $|\Delta(-1)|=1$, we have $|2X-3-2Z|=1$, so $X=Z+2$. The one even dimension at level one has $a=0$, and the two odd ones have $a=\pm1$ by conjugation and the nonzero linear term there.

Choose the common sign so source at zero is positive. With signs $(+,-),(-,+),(-,+)$ on source and target at levels $0,1,3$, assign offsets $(0,1),(2,3),(4,5)$ respectively. The jumps $0\to1,0\to3$ preserve parity and increase $L$ by $2,4$ respectively. The jump $1\to3$ flips parity and needs increase three. Its source-to-target direction has this increase, while target-to-source gives increase one. Within each level the increase is one as required. Hence each exceptional pair contributes $t^{a+3}-t^{a+1}$ in the signed sum of $t^{a+L}$.

Let $s=1$ for the extra source dimension and $s=-1$ for the extra target dimension. Its sign is $-s$ and its offset $\ell$ is $2$ or $3$ respectively. The vertical unmatched sign is also $-s$. At each parity and level the sum of Alexander degrees vanishes, so the cross terms vanish. The signed sum of $a(a-1)$ is zero by $\Delta''(1)=0$. The paired dimensions at levels $0,1,3$ contribute $-X,1,Z$ to the first derivative and $0,4,8Z$ to the second. Thus for exceptional starting degrees $F$ and vertical unmatched exponent $b$,
$$
-1-s\ell=-sb+2|F|,\qquad
8Z+4-s\ell(\ell-1)=-sb(b-1)+\sum_{a\in F}(4a+6).
$$

I enumerated all possible exceptional subsets and evaluated the second right side.

| $s$ | $F$ | $b$ | Second right side |
|---|---|---:|---:|
| $1$ | $\varnothing$ | 3 | $-6$ |
| $1$ | $\{0\}$ | 5 | $-14$ |
| $-1$ | $\varnothing$ | 2 | 2 |
| $-1$ | $\{-1\}$ | 0 | 2 |
| $-1$ | $\{1\}$ | 0 | 10 |
| $-1$ | $\{-1,1\}$ | $-2$ | 18 |

For $s=1$ the left side is $8Z+2>0$. For $s=-1$ it is $8Z+10$, so even $Z$ forces $Z=0$ and the sole possible value is $10$. Its exceptional edge requires a level-three endpoint, impossible at $Z=0$.

## No interior pairs

By [the two-level exclusion](levels-review.md), at least three Floer levels occur. Hence $X,Z>0$ and the extra dimension is alone at an interior level $d_*$. Conjugation gives $a_*=0$ and even $X,Z$. The determinant now gives
$$
|2X-2Z+(-1)^{d_*}|=1,
$$
so $X=Z$. Retain the endpoint signs and offsets above. All matched edges between endpoint spaces conserve $a+L$. If the interior copy is matched, assign its offset $L_*$ so that its unique chosen edge conserves $a+L$ as well. If unmatched, choose any integer $L_*$. Its sign $\epsilon$ is the total sign, so the signed polynomial is $\epsilon t^b$ for some $b$. As before conjugation and the second Alexander moment yield
$$
\epsilon b=-X+Z+\epsilon L_*=\epsilon L_*,
\qquad
\epsilon b(b-1)=8Z+\epsilon L_*(L_*-1).
$$
These imply $Z=0$, contradicting three occupied levels. This finishes the exclusion without any upper bound on rank.
