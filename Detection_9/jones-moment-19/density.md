# Counting types at a single crossing cutoff

For the [target](target.md), assume the results in [genus](genus.md) and [zero](zero.md). Work with oriented nontrivial prime knot types throughout. For the fixed finite test list $S$ let $\mathcal P$ be all prime types passing $S$ with determinant one, $P_N$ their count through minimum crossing number $N$. Use $\mathcal B$ for the subcollection with $V(-2)\ne0\bmod m$, containing every prime unit, and $B_N$ its count through $N$. Fix the cost $C\ge1$ in the replacement theorem. For $g=g(K)$ the actual Seifert genus, write $s_K=\lceil\log_6(4g-2)\rceil\ge1$. For **every** $N$,
$$
 P_N-B_N\ \ge\ \sum_{K\in\mathcal B}\ \sum_{\substack{k\ge1\\ c(K)+Ck\le N}}
 \binom{s_K+k-1}{k}.
$$
Use the recovered multiset of tether types to distinguish all outputs, including across different $k$. Thus if $0<z<1$, even with infinite sums,
$$
 \sum_{K\in\mathcal B} z^{c(K)} (4g(K)-2)^{a(z)}
 \ \le\ \sum_{K\in\mathcal B} z^{c(K)}(1-z^C)^{-s_K}
 \ \le\ \sum_{K\in\mathcal P}z^{c(K)},\qquad
 a(z)=-\log(1-z^C)/\log 6.
$$
The estimate uses a finite moving cost. It does not require additivity of crossing number.

## Same cutoff

If $\mathcal B$ is empty all assertions about its relative mass are automatic. Otherwise $P_N$ is eventually positive. Its logarithm is at most $b N$ for a fixed $b$. For a self-contained bound, root a diagram at a corner of a spanning tree on $n$ crossing vertices and choose a crossing at which to start orienting the knot. Rooted plane trees have at most $4^n$ choices. Along the contour insert $2n+2$ loose ends among the $2n-2$ traversal steps in at most $2^{4n}$ ways. Pair them in the complementary disk by a noncrossing matching in at most $4^{n+1}$ ways. The plane map determines opposite half-edges. With $2^n$ crossing assignments and at most $4n$ directed initial positions this includes every oriented knot type, giving the claimed bound after summation.

The $k=1$ term gives
$$
 \frac{\#\{K\in\mathcal B:c(K)\le N,\ g(K)\ge G\}}{P_N}
 \le\frac{P_{N+C}}{P_N\lceil\log_6(4G-2)\rceil}.
$$
For $N$ through $X$ with $P_N>0$ the sum of $\log(P_{N+C}/P_N)$ is at most $Cb(X+C)$ by telescoping. Thus for **every** $G(N)\to\infty$ the fraction tends to zero in natural density and in Cesàro mean, by boundedness. This does not remove the bounded-genus contribution.

There is also a power bound. For $A>e^b$ call $N$ good if $P_N>0$ and $P_{N+j}\le A^jP_N$ for all integers $j\ge1$. The bad set has upper density at most $b/\log A$ times an endpoint correction that tends to one as $A$ grows. In detail, for each bad $N\le X$ use a witnessing integer interval $[N,N+j)$ on which $\log P$ grows more than $j\log A$. For large $X$ every such interval ends by $X/(1-b/\log A)$, since $\log P_N\ge0$. Select from left to right, skipping starts in already selected intervals. Their total length bounds the number of bad starts and times $\log A$ is bounded by total log growth. Thus the upper density is at most $b/(\log A-b)$. For good $N$ use $z=1/(2A)$, and charge every output arising from inputs of crossing number at most $N$ its weight $z^{\max(c(J)-N,0)}\ge z^{Ck}$. Include the original knot at $k=0$. The charge is bounded by $\sum_{j\ge0} z^jP_{N+j}\le2P_N$. Hence on these budgets the moment of $(4g-2)^{a(z)}$ on $\mathcal B$ normalized by $P_N$ is at most two. The exponent is positive for each allowed exceptional density. These bounds also hold when restricting the numerator to actual units.

For all genera together set $d_N=1-B_N/P_N$. Then $d_{N+C}+d_N\ge P_N/P_{N+C}$ using $P_{N+C}-B_{N+C}\ge B_N$. Thus Jensen's inequality and the same telescoping give
$$
 \liminf_{X\to\infty}X^{-1}\sum_{N\le X} d_N\ge e^{-bC}/2>0.
$$
In particular each fixed test list misses a positive average fraction of nonunits even among actual determinant-one primes passing it. To see that the denominator is eventually positive without invoking any previous growth theorem, close the corrected three-term row of [zero.md](zero.md) by the crossing-free transverse pairing. The result has determinant one, passes $S$ and is a nonunit by the fresh zero. The closure before twisting correction is the numerator closure of $T$ after undoing the quarter-turn, since the twist next to the transverse cap curls away. The cover is Seifert over the sphere with the three stated cone orders. Take $L$ large so the base triangle is hyperbolic. The cover is then irreducible and not the sphere, proving primeness. Repeating the construction after adjoining the fresh test to $S$ gives an input for $\mathcal B$ as well.
