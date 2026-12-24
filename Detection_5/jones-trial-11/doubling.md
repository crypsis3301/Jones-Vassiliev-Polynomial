# Recovering the number of prime exceptions from all knot types

A knot in the three-sphere is a **unit** if its ordinary Jones polynomial is one. Use the conventions of [Section 1](../../Detection_4/01-counts.tex). Let $B(N,g)$ count unoriented unit types, including the unknot $U$, admitting one diagram with at most $N$ crossings and Seifert algorithm genus at most $g$. Keep different mirrors distinct. Write $B_N$ for the count with just the crossing bound. Let $q$ be the number of **oriented nontrivial prime** unit types, with infinity allowed.

**Theorem.** For every fixed real $k>1$, taking integer parts of the budgets,
$$
\lim_{\min(N,g)\to\infty}\frac{B(kN,kg)}{B(N,g)}
=\lim_{N\to\infty}\frac{B_{kN}}{B_N}=k^q ,
$$
where $k^\infty=+\infty$. The budgets can diverge at arbitrary relative rates. In particular ordinary Jones detection is equivalent to
$$
\liminf_{N\to\infty}\frac{B_{2N}}{B_N}<2 .
$$
The strict inequality is on the limit inferior. No bound on a single finite table proves detection by this argument.

The earlier [trichotomy](../../Detection_4/01-counts.tex#L27) used $N/g\to\infty$ and compared counts with powers of genus. A function exceeding every polynomial need not have diverging doubling ratios. We use the additive structure of **types** for that part. This also treats the crossing-only count without assuming additivity of crossing number or of the least genus of a Seifert algorithm diagram.

**Proof guide.** The elementary proof below handles doubling, all larger factors and every finite $q$. For $1<k<2$ and infinitely many prime units, the [complete proof for every dilation](doubling-review.md#infinite-rank-at-every-fixed-factor-greater-than-one) uses a projection on finitely many prime axes, a determinant estimate and the [Brunn–Minkowski inequality](https://sites.stat.washington.edu/jaw/COURSES/520s/523/HO.523.20/Gardner.BullAMS.02.pdf#page=8). It keeps the full multiplicity vectors when adding diagrams. See also the [check of that extension](lambda-review.md).

## The role of connected sums

Span is additive for nonzero Laurent polynomials, and a monomial knot Jones polynomial equals one by its value and derivative at one. Thus a knot is a unit exactly when all its prime factors are units. Oriented prime decomposition identifies oriented units with finite-support multiplicity vectors $v$ of nonnegative integers. Reversal acts by a permutation $\sigma$ of coordinates. Unoriented types correspond to orbits of this simultaneous reversal. Diagram connected sum adds each of the two diagram costs. Conversely any diagram of $v$ has
$$
 c(D)\ge2h(D)\ge 2G(K(v))\ge2\sum_i v_i
$$
by ordinary genus additivity and positivity on nontrivial knots. Here $h(D)$ is the Seifert algorithm genus, and $G$ denotes ordinary genus.

A nontrivial unit always gives infinitely many knot types, since the ordinary genus of its $m$-fold sum grows linearly. Those powers have the same prime support. In the middle case $0<q<\infty$, the positive integer $q$ counts the generators, and the total number of types is infinite.

## A finite inequality and infinitely many primes

Fix an order of the oriented primes. Represent every orbit by the lexicographically larger of $v,\sigma v$, with equality allowed. This convention is closed under addition by translation invariance of lexicographic order. Let $A$ be the finite set of representatives at budgets $(N,g)$, put $B=|A|$ and let $d$ be the dimension of its affine span over the reals. It contains zero. Then
$$
 B(2N,2g)\ \ge\ |A+A|\ \ge\ (d+1)B-\binom{d+1}{2}.
$$
For the first inequality, take oriented connected sums using those representatives. Different vector sums remain different after forgetting orientation by the same lexicographic rule.

For the second inequality, take a triangulation of the convex hull of $A$ using exactly $A$ as its vertex set. For instance first triangulate the convex polytope with its extreme vertices by coning recursively in a fixed vertex order. Insert each unused point by subdividing its smallest containing face and all incident simplices. The top-dimensional simplices are connected across facets by generic segments between interior points avoiding faces of codimension at least two, with a small perturbation if necessary. The case $d=0$ is immediate. Start at one top simplex and traverse a spanning tree of these adjacencies. The first simplex supplies $\binom{d+1}{2}$ edges. Each new vertex is attached to at least the $d$ vertices of the shared facet when first encountered. Thus there are at least $dB-\binom{d+1}{2}$ edges. Their midpoints are distinct from the vertices and from one another, since this is a triangulation. Doubling both the midpoints and the vertices proves the inequality.

In particular $B(2N,2g)\ge2B-1$ whenever $B>1$, and the ratio is at least $1+d/2$ since $B\ge d+1$. Each admissible unoriented prime supplies a distinct unit coordinate vector. When $q=\infty$ every finite selection of primes is eventually admissible, hence $d\to\infty$. This proves the infinite case for two and then for every $k\ge2$ by monotonicity.

## Finite prime support at arbitrary budget ratios

Suppose $1\le q<\infty$. Take any sequence of the two budgets tending to infinity. Put $L=\min(N,g)$ and pass to a subsequence on which $N/L\to a$ and $g/L\to b$ in $[1,\infty]$. At least one of $a,b$ equals one. Set
$$
 w(D)=\max(c(D)/a,h(D)/b),\qquad
 H=\overline{\operatorname{conv}}\left(\{0\}\cup
 \{v/w(D): v\ne0,\ D\text{ a diagram of }K(v)\}\right),
$$
with division by infinity giving zero. Each $w(D)$ is at least $\sum_i v_i$. The body is compact, has positive $q$-volume by individual prime diagrams, and is invariant under reversal.

Every admissible oriented vector is in $(1+o(1))LH$, uniformly along the subsequence. Indeed each finite limiting ratio bounds its respective cost after normalization, and an infinite limiting ratio drops that constraint. Lattice counting by Riemann sums gives the upper leading constant $\operatorname{vol}_q H$.

For the converse, fix $0<\eta<1$ and a full-dimensional finite hull $H_0$ of zero and vectors $v_s/w_s$ from diagrams $D_s$ in this definition. Each lattice point of $(1-\eta)LH_0$ is a sum $\sum_s r_s v_s$ with $r_s\ge0$ and $\sum_s r_s w_s\le(1-\eta)L$. Take $\lfloor r_s\rfloor$ copies of $D_s$. The residual vector is nonnegative integral and bounded coordinatewise by $\sum_s v_s$, so fixed prime diagrams realize it at bounded cost. For finite $a$, the crossing cost is at most $(1-\eta)La+O(1)\le N$ eventually. For infinite $a$ it is $O(L)=o(N)$ since only finitely many diagrams are used. The genus budget works identically. This gives the lower constant $(1-\eta)^q\operatorname{vol}_q H_0$. Exhaust the interior by increasing finite hulls and let $\eta$ decrease to zero. The exhaustion follows by enclosing any interior point in a small simplex and approximating its vertices from the convex hull before closure.

If reversal acts nontrivially, it fixes only $O(L^{q-1})$ lattice points in this bounded dilate. Thus the unoriented count is asymptotic to $c(a,b)L^q$, where $c$ is the volume just obtained, divided by two precisely when reversal acts nontrivially. At $(kN,kg)$ the limiting shape and reversal factor are identical, while $L$ becomes $kL+O(1)$. The ratio tends to $k^q$. Since every initial subsequence admits such a further subsequence, the limit is unrestricted. For $q=0$ the counts are constantly one.

Finally $B_N=B(N,N)$ since $2h(D)\le c(D)$. This proves the crossing-only assertion. For $q=1$ with prime $P$ the crossing-only constant is especially simple,
$$
 B_N\sim N/c_{\rm st}(P),\qquad
 c_{\rm st}(P)=\inf_{m\ge1} c(P^{\#m})/m\ \ge 2G(P)>0 .
$$
This follows from the one-dimensional body and uses minimal crossing number $c$ of a knot. In particular a single prime would give a limiting ratio of two even though its powers produce infinitely many different types.

The missing detection step is an independent upper estimate forcing a ratio strictly below two along a subsequence with a fixed margin. Rarity relative to all knot types does not give this estimate.

## Where the crossing numbers lie

Choose a type uniformly among the $B_N$ units of crossing number at most $N$. Set $X_N=c(K)/N$. For every fixed $0<x<1$,
$$
\Pr(X_N\le x)=\frac{B_{\lfloor xN\rfloor}}{B_N}
\ \longrightarrow\
\begin{cases}
1 & q=0,\\
x^q & 0<q<\infty,\\
0 & q=\infty .
\end{cases}
$$
Indeed apply the crossing-only ratio theorem to real budget $xN$ and multiplier $1/x$. Thus the limiting law is the point mass at zero, the beta distribution with parameters $(q,1)$, or the point mass at one, respectively. Integrating the survival probability over $[0,1]$ by bounded convergence gives
$$
\lim_{N\to\infty}\mathbb E X_N=
\begin{cases}
0 & q=0,\\
q/(q+1) & 0<q<\infty,\\
1 & q=\infty .
\end{cases}
$$
Therefore ordinary Jones detection is equivalent to $\liminf_{N\to\infty}\mathbb E X_N<1/2$. The factor one half corresponds precisely to one oriented prime unit. This conclusion uses the uniform measure on unit **types** up to a crossing bound. Weighting types by diagrams or restricting to primes would change the question.
