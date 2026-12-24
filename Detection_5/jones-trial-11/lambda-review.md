# Review of growth for every fixed real dilation

**Verified.** If there are infinitely many oriented nontrivial prime Jones units, then for each fixed real $\lambda>1$,
$$
\frac{B(\lambda N,\lambda g)}{B(N,g)}\longrightarrow+\infty
\qquad\text{as }\min(N,g)\to\infty .
$$
I received the proof sketch and checked [the expanded proof](doubling-review.md) against [the integer case](doubling.md) and [the supplied baseline](../../Detection_4/01-counts.tex) labelled dcdfcce1. The baseline file matches its SHA256SUMS entry. This result leaves Jones detection open.

Use the baseline's oriented multiplicity vectors. Fix a subsequence with $L=\min(N,g)\to\infty$ and $(N/L,g/L)\to(a,b)$ in $[1,\infty]^2$. One limit is one. Thus $p(D)=\max(c(D)/a,h(D)/b)$ dominates the sum of multiplicities by genus additivity. An admissible vector has a witness with $p(D)\le(1+o(1))L$. For $0<\delta<\lambda-1$, extra diagrams from a fixed finite list of positive costs with total $p\le\delta L+O(1)$ fit both extra budgets. Each finite limiting ratio gives linear slack, and an infinite limiting ratio absorbs the actual $O(L)$ cost. This uses one diagram for both bounds and allows real budgets.

Fix $d$ prime coordinates and project by $\pi$. The closed convex hull $K$ of zero and the projected normalized vectors is bounded and contains a full simplex from individual prime diagrams. By multilinearity and continuity, actual diagrams with vectors $w_i$ and costs $p_i$ can achieve $D=|\det T|/\prod_i p_i$ at least half the maximum absolute determinant on $K^d$, where $T$ has columns $\pi w_i$. For $X$ uniform on $K$, $Q=\mathbb E XX^t$ is positive definite. Expanding the squared determinant of independent columns gives $d!\det Q\le4D^2$ since each permutation in the first determinant contributes $\det Q$ after summing the second. Jensen applied to $\exp(-X^tQ^{-1}X/2)$ and the Gaussian integral give
$$
\operatorname{vol}K\le(2\pi e)^{d/2}\sqrt{\det Q}\le 2(2\pi e)^{d/2}D/\sqrt{d!}.
$$

Partition admissible oriented vectors by cosets of the lattice of the **full** $w_i$. In one coset the vectors are $u+\sum_i z_i w_i$ with $z\in F\subset\mathbb Z^d$. Invertibility of $T$ ensures uniqueness. The image of $F+[0,1)^d$ under $T$ lies in a translate of $(1+o(1))LK+T[0,1]^d$. The bounded thickening changes the volume by a factor $1+o(1)$ uniformly in $u$, by rescaling and continuity of volume for decreasing compact neighborhoods. Thus
$$
|F|\prod_i p_i\le(1+o(1))L^d\,2(2\pi e)^{d/2}/\sqrt{d!}.
$$
The simplex addition in the expanded proof works. For $x\in[0,1)^d$ and $y\ge0$ with $\sum p_i y_i\le\delta L$, the integer part of $x+y$ costs at most $\delta L+\sum p_i$. The enlarged union of cubes therefore contains the Minkowski sum, giving precisely the asserted Brunn–Minkowski bound.

An independent last step only needs intervals. In a given coset, adding $\{0,\dots,\lfloor\delta L/p_i\rfloor\}e_i$ to $F$ gains at least $\lfloor\delta L/p_i\rfloor\,|\pi_{\hat i}F|$ points by extending the largest element of each occupied line. Here $\pi_{\hat i}$ deletes the $i$th coordinate. Choose the best $i$ in each coset. The geometric mean and discrete Loomis–Whitney, $\prod_i|\pi_{\hat i}F|\ge |F|^{d-1}$, give relative gain at least
$$
(1-o(1))\frac{\delta L}{(|F|\prod_i p_i)^{1/d}}
\ \ge\ (1-o(1))\frac{\delta(d!)^{1/(2d)}}{2^{1/d}\sqrt{2\pi e}}.
$$
For the projection inequality, take $Z$ uniform on $F$. Expand each entropy $H(\pi_{\hat i}Z)$ by the chain rule in coordinate order. Conditioning on all earlier coordinates can only decrease each summand, so the sum of projection entropies is at least $(d-1)H(Z)=(d-1)\log |F|$ and at most $\sum_i\log|\pi_{\hat i}F|$.

All added points use the chosen actual diagrams and stay in their own cosets. Sum over cosets, then lose at most a factor of two for simultaneous reversal. The lower limit diverges as $d\to\infty$ after taking $L\to\infty$ for each fixed $d$. Any sequence of bounded ratios would have a subsequence with convergent budget ratios, a contradiction.
