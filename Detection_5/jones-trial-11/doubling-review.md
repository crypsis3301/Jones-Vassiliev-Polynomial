# Growth under simultaneous dilation

I checked the proposed doubling proof against [§1 of Detection_4](../../Detection_4/01-counts.tex), supplied as `dcdfcce1`. Its SHA-256 matches the local manifest. I received both proposed arguments before reviewing them. Both work. The last section gives a separate proof of the stronger infinite-rank conclusion for factors strictly between one and two.

Let $q$ count oriented nontrivial prime Jones units. Let $B(N,g)$ count unoriented Jones units including the unknot for which a **single diagram** satisfies both bounds of §1. For every fixed $\lambda>1$,
$$
\lim_{\min(N,g)\to\infty}\frac{B(\lambda N,\lambda g)}{B(N,g)}
=
\begin{cases}\lambda^q&q<\infty,\\+\infty&q=\infty.\end{cases}
$$
Real budgets mean integer costs up to those bounds. No condition on $N/g$ is needed. This leaves open whether $q=0$, the Jones detection conjecture.

## Common facts and the finite case

Write $A(N,g)$ for all oriented admissible multiplicity vectors. I use the prime factor argument in §1. Multiplicativity and zero span force each prime factor of a unit to have monomial Jones polynomial, then value and derivative at one force unity. Oriented prime decomposition gives unique vectors of finite support. Reversal $R$ permutes the axes and preserves the diagram costs. Hence $B\le |A|\le 2B$. Diagram sums add both costs since smoothing joins one circle from each summand. For a diagram $D$ of vector $v$, ordinary genus additivity gives
$$
\|v\|_1\le G(K(v))\le h(D)\le c(D)/2.
$$

Along any sequence with $L=\min(N,g)\to\infty$, take a subsequence with $N/L\to a$ and $g/L\to b$ in $[1,\infty]$, at least one equal to one. Put
$$
p(D)=\max(c(D)/a,h(D)/b)
$$
with division by infinity giving zero. For $v\ne0$ this is at least $\|v\|_1$. For each fixed $\alpha>0$, diagrams at budgets $(\alpha N,\alpha g)$ satisfy $p(D)\le(\alpha+o(1))L$ uniformly. Conversely any sum from a **fixed finite list of diagrams** representing nonzero vectors, with total $p$ at most $(\alpha-\epsilon)L$, fits those budgets eventually for $0<\epsilon<\alpha$. Each finite limiting budget has linear slack, and a budget with infinite limiting ratio dominates the $O(L)$ actual cost. Bounded additional costs are also allowed.

For $0<q<\infty$ let $H$ be the closed convex hull of zero and all $v/p(D)$ with $D$ a diagram of an oriented Jones unit of multiplicity vector $v\ne0$. It is compact in the unit simplex and full dimensional by the prime diagrams. The upper bound for $A(\alpha N,\alpha g)$ follows by enclosing it in $(\alpha+o(1))LH$. For the lower bound take a full-dimensional hull $P$ of zero and finitely many such points $w_i/p_i$. Every lattice point in $(\alpha-\epsilon)LP$ is a sum $\sum r_i w_i$ with $r_i\ge0$ and $\sum r_i p_i\le(\alpha-\epsilon)L$. Round the $r_i$ down. The remaining vector is integral, nonnegative and bounded coordinatewise by $\sum w_i$, so fixed prime diagrams pay bounded costs. The common budget observation applies. Lattice Riemann sums, then exhaustion by finite hulls and $\epsilon\downarrow0$, give
$$
|A(\alpha N,\alpha g)|\sim \alpha^q L^q\operatorname{vol}H.
$$
For exhaustion, approximate the vertices of a small simplex surrounding each interior point by finite convex combinations. The boundary has measure zero. If $R\ne I$, its fixed vectors lie in a coordinate equality hyperplane and contribute $O(L^{q-1})$, so the leading coefficient halves. If $R=I$ it stays unchanged. Taking the ratio for $\alpha=\lambda,1$ cancels the coefficient on every convergent subsequence of shapes. Compactness gives the full limit. For $q=0$ the count is one.

## Direct check at factor two

Choose the lexicographically greater of $v,Rv$ in each orbit, for one fixed ordering of the primes. This condition is preserved under addition since lexicographic order is translation invariant. The resulting set $S$ of $m=B(N,g)$ representatives thus satisfies $|S+S|\le B(2N,2g)$. Its affine dimension $d$ tends to infinity if $q=\infty$, since $0\in S$ and every fixed finite list of distinct unoriented primes eventually supplies distinct basis vectors.

Triangulate $\operatorname{conv} S$ with vertex set exactly $S$, for example by triangulating its extreme vertices and inserting remaining points by subdivision of the minimal containing face and its incident simplices. The full simplices are connected across facets by generic segments between interior points. Start from one simplex and traverse a spanning tree. Every new vertex contributes at least $d$ new edges to the already visited facet. There are at least $\binom{d+1}2+d(m-d-1)$ edges. Their relative interiors are disjoint and contain no vertices. Doubling the midpoints and original vertices therefore gives
$$
\frac{B(2N,2g)}{m}\ge d+1-\frac{d(d+1)}{2m}\ge 1+d/2.
$$

## Infinite rank at every fixed factor greater than one

Use the same subsequence of shapes. Fix $d\ge1$ and project by $\pi$ onto any $d$ prime coordinates. Let $K\subset\mathbb R^d$ be the closed convex hull of zero and every $\pi v/p(D)$ for diagrams of Jones units with $v\ne0$. Again it is compact with positive volume. Put
$$
M=\max_{x_1,\ldots,x_d\in K}|\det(x_1,\ldots,x_d)|.
$$
Multilinearity and passage to the closure allow us to choose $d$ actual diagrams of full vectors $w_i$ and costs $p_i=p(D_i)>0$ with
$$
T=(\pi w_1,\ldots,\pi w_d),\qquad D_*=\frac{|\det T|}{\prod_i p_i}\ge M/2.
$$
Crucially these vectors may have other coordinates. We retain them all in connected sums.

For $X$ uniform on $K$ write $Q=\mathbb E[XX^t]$. Expanding the squared determinant of $d$ independent copies using the two permutations gives $d!\det Q\le M^2$. Also $\mathbb E[X^tQ^{-1}X]=d$. Jensen's inequality and integration of the Gaussian over all space give
$$
e^{-d/2}\operatorname{vol}K
\le \int_K e^{-x^tQ^{-1}x/2}\,dx
\le (2\pi)^{d/2}\sqrt{\det Q}.
$$
Consequently $\operatorname{vol}K\le 2(2\pi e)^{d/2}D_*/\sqrt{d!}$.

Partition $A(N,g)$ by cosets of the integer lattice generated by the **full** $w_i$. In each occupied coset choose a base vector $u$ and write the points uniquely as $u+\sum z_i w_i$ for $z\in F\subset\mathbb Z^d$. Let $C=[0,1)^d$ and $U=F+C$. The projection estimate yields
$$
T U\subset (1+o(1))LK-\pi u+TC,\qquad
|F|=\operatorname{vol}U\le (1+o(1))L^d\operatorname{vol}K/|\det T|.
$$
The error is uniform over cosets because $TC$ is fixed and bounded and $K$ has interior.

Choose $0<\delta<\lambda-1$ and define $P=\{y\ge0:\sum_i p_i y_i\le1\}$. Add all integer vectors $n\ge0$ with $\sum p_i n_i\le\delta L+\sum p_i$ to $F$, obtaining $F'$. Every resulting full vector is feasible at $(\lambda N,\lambda g)$ by adding diagrams using the common budget observation with $\alpha=\lambda-1$. Different cosets stay disjoint. Integer parts in $C+\delta LP$ cost at most $\delta L+\sum p_i$, so $U+\delta LP\subset F'+C$. The Euclidean Brunn–Minkowski inequality now gives
$$
\left(\frac{|F'|}{|F|}\right)^{1/d}
\ge 1+\delta L\left(\frac{1}{d!\prod_i p_i\,|F|}\right)^{1/d}
\ge 1+(1-o(1))\frac{\delta}{2^{1/d}\sqrt{2\pi e}\,(d!)^{1/(2d)}} .
$$
This holds for each nonempty coset at once. Sum the cardinalities and divide by at most two for reversal. Since $(d!)^{1/(2d)}\le\sqrt d$, the lower limit of the desired ratio is at least
$$
\tfrac12\left(1+\frac{\delta}{2\sqrt{2\pi e\,d}}\right)^d
$$
for every fixed $d$. Let $d\to\infty$ **after** the subsequential lower limit. This forces divergence for each limiting shape, giving the asserted unrestricted result by compactness. No uniform bound on the costs of the chosen prime diagrams or on the efficiency of crossing or diagram genus under decomposition was used.
