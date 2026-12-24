# Two occupied knot Floer levels are impossible at half-quantum span three

**Verdict.** The proposed extension of [lift.md](lift.md) passes under its graded marked comparison. At the dcdfcce1 baseline, a nontrivial classical knot $K\subset S^3$ with $V_K=1$ and reduced mod-two Khovanov half-quantum span three must occupy **at least three distinct values of $M-A$ on $\widehat{HFK}(K;\mathbb F_2)$**. The separation between levels is unrestricted. This leaves the [outer coefficient question](CONJECTURE.md) open.

I checked the proposed argument against the [span-three reduction](flow-review.md) and the [two-variable conventions and Jones derivative identity, §§1–3](../../Detection_1/JVP_rank_nine.tex). I assume the marked comparison identifies the reduced complexes' mod-$W$ homology and connecting map modulo $W^2$ respecting relative level and Alexander parity up to common shifts. Agreement of ungraded Smith factors alone would leave a gap in the direction of the linear arrows.

## Direction and counts

At span three, after constant cancellation the only possible linear block runs from the lowest half-quantum row to the highest. Its rank is $(R-1)/2$ for hat rank $R$, and the two rows have opposite parity. In the reduced knot complex at $U=V=W$ the coefficient of $W$ is the connecting map for reduction modulo $W^2$, after identifying the subcomplex $WC/W^2C$ with the shifted reduction. Thus the full linear map preserves $d=M-A$ and runs from one Alexander parity to the other throughout. The $U$ and $V$ terms from a fixed generator land in different Alexander degrees, so forbidden entries cannot cancel in the specialization.

Call the two parity classes source and target, including any unused dimension in its class. At each level, the two dimensions are at least the rank there. Their total excess over twice the rank, summed over levels, is one. This counts one singleton and otherwise pairs, with no choice of Alexander-homogeneous matched basis required.

Suppose there are at most two occupied levels. Genus detection and conjugation give $R>1$. Since $|\Delta_K(-1)|=1$, the level signs $(-1)^d$ cannot all agree. Write $s$ for the level with the singleton and $t$ for the other. They have opposite parity. Their dimensions are $2x+1$ and $2y$ with $x\ge0$ and $y>0$. Thus
$$
|2x+1-2y|=1,\qquad y-x\in\{0,1\}.
$$
Within a level the two classes have opposite Maslov signs. The singleton has sign $+1$ by $\Delta_K(1)=1$. Put $b=0$ if it belongs to the source class and $b=1$ otherwise. The source signs at $s,t$ are respectively $\sigma=(-1)^b$ and $-\sigma$.

## The conserved grading and its second derivative

Set $D=\operatorname{sgn}(t-s)(|t-s|+1)$. Assign offsets $L$ to the source and target classes in that order, using $(0,1)$ at $s$ and $(D,D+1)$ at $t$. In the vertical specialization $(U,V)=(0,1)$ a surviving term $V^v$ has $v\ge1$, changes $A$ by $-v$ and increases $d$ by $v-1$. For $v=1$ the offset increases by one. For $v>1$ the arrow goes from the lower to the higher level, and $v=|t-s|+1$ is even. It stays in the same parity class and the offset increases by $v$ even when $t<s$. Thus $A+L$ is conserved.

The vertical homology has one generator in Maslov degree zero. Its graded Euler characteristic is therefore
$$
P(z)=\sum_{\text{generators}}(-1)^M z^{A+L}=z^B
$$
for an integer $B$. Conjugation sends $(A,M)$ to $(-A,M-2A)$ with equal multiplicity, preserving both class and level. Hence the first Alexander moment vanishes separately in each of the four classes. Computing the first derivative by offsets gives
$$
B=b-\sigma x+\sigma y\in\{0,1\}.
$$
For the second derivative, the cross terms $2AL$ sum to zero for the same reason. Both offsets at $s$ satisfy $L(L-1)=0$. Thus
$$
0=B(B-1)=P''(1)
=\Delta_K''(1)+\sigma y\big[(D+1)D-D(D-1)\big]
=2D\sigma y.
$$
Here $V_K''(1)=-3\Delta_K''(1)$ and $V_K=1$ give the last equality. The result contradicts $D\ne0$ and $y>0$, including the case $x=0$. Equivalently the signed second raw moment is $B+2D\sigma y$, as proposed.

This proof uses only two occupied levels. With three, jumps can occur within a pair of levels of the same parity, and the offset calculation above supplies no general conserved grading for those arrows.
