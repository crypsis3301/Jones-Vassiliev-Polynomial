# Weighted short intervals and uniform visibility

This is a research note for [the target](target.md) at revision `1cef0bf`, with the three local moment drafts. The [third draft](../jones-moment-03/transfer.tex), Sections 8–12, supplies the counting law, the finite-list Fourier estimate, and the interval asymptotic for a finite positive number of primes. I use the row span, return bound and translated-arc estimate from [Jones visibility on intervals of crossing numbers](../../Detection_6/jones-intervals.tex), Sections 1, 2 and 6.

**Status.** I bound the nonunit part of the weighted sum. I prove a short-interval ratio law through the original weight $y e^{-y}$ on arbitrary growing windows, and at every fixed nonnegative exponent on polynomially growing windows. I cannot bound the ratio in the problem by a constant along an unbounded sequence. That would require control of the number of actual units.

## Results

The main new input is [the planar separator bound on Bar–Natan torsion](separator.md). It supplies a common positive row jump on many disjoint generator pairs. That jump controls both the arithmetic progression used for nonunit visibility and the Fourier integral used for units.

The counts are over oriented classical knot types with minimum crossing number $c(K)$, with normalized Jones polynomial $V_K$. Write $q$ for the number of oriented nontrivial prime types with $V_K=1$, possibly infinite. If $X$ is the half-quantum row of a uniformly sampled homogeneous basis element of reduced mod-two Khovanov homology of $K$, put
$$
 S_n=\sum_{a=1}^n(X_a-X'_a),\qquad Q(t)=V_K(t)V_K(t^{-1}),
 \qquad p_n=\Pr([t^{S_n}]Q^n\ne 0).
$$
Here the draws are independent. This is precisely the mirror-pair statistic in the third draft. Set $n_0(N)=\min(256N^4,10^8 N^{7/2})$.

1. **Uniform visibility.** For $c(K)\le N$, $n\ge n_0(N)$, and $b=\operatorname{span} V_K>0$,
$$
 p_n(K)>\frac{3}{8b}.
$$
In particular for $y=n p_n^2$ and fixed $\beta\ge0$,
$$
 \sum_{\substack{c(K)\le N\\ V_K\ne1}} y^\beta e^{-y}
       \le O_\beta\big(\exp(-c n/N^2)\big)
$$
for an absolute $c>0$. At the original index $256[2(N+1)]^6$ the right side is $O_\beta(e^{-c' N^4})$. This upper bound applies to every subset of the summation range. The old uniform lower estimate was $1/(4N^2)$ for $p_n$, using the sharpened row span of the interval draft. The new proof counts exceptional starting positions for a short block, avoiding the loss from the longest possible run of zeros.

2. **Ratio law.** Take *any* integer $n=n(N)\ge n_0(N)$ with the same index in both sums. Write $w(K)=y^\beta e^{-y}$. Take integral $s\to\infty$ with $s/N\to0$. Allow $0\le\beta\le1$ without further restriction, or **any fixed $\beta\ge0$** if $s\ge N^\delta$ for some fixed $\delta>0$ eventually. Then
$$
 \liminf_{N\to\infty}\frac Ns
 \frac{\sum_{N-s<c(K)\le N}w(K)}
 {1+\sum_{0<c(K)\le N}w(K)}
 =
 \begin{cases}
 0&q=0,\\
 \max(q-\beta,0)&0<q<\infty,\\
 +\infty&q=\infty.
 \end{cases}
$$
For finite $q$ the same value holds in natural density. The new case is divergence at positive $\beta$, in particular for the original weight $np_n^2 e^{-np_n^2}$ on **every** allowed growing window, including $s=\lceil\log N\rceil$. The result at $\beta=0$ recovers the third draft with a lower sampling index. A formal example below explains the endpoint $1$ for this argument.

## Shorter blocks with few exceptions

I adapt the progression argument of [Counting the exceptional positions](../../Detection_5/jones-rows.tex), Sections 1–3, and the rotation argument of [Gaps in arithmetic progressions](../../Detection_6/jones-visibility.tex), Section 3. The key difference is a determinant for the full system of recurrence equations. Its degree is at most the number of intermediate, unobserved coefficients.

Let $P$ be a complex polynomial of degree $D>0$ with $P(0)\ne0$, and let $R$ be its monic squarefree part of degree $k$. Suppose that $r\ge1$ and the gcd of $r$ and all support indices of $P$ is one. Set $c_j=[t^j]P^n$ with zero extension.

**Claim.** If $n\ge r^2$, at most $(k-1)(r-1)$ starts $j$ with $0\le j\le j+(k-1)r\le nD$ satisfy
$$
 c_j=c_{j+r}=\cdots=c_{j+(k-1)r}=0.
$$
In any progression of step $r$ and length $L$ inside $[0,nD]$, at least $(L-(k-1)r)/k$ terms are nonzero.

First every residue modulo $r$ occurs in $P^n$. For a primitive $r$th root $\omega$, the polynomials $P(\omega^i t)$, $0\le i<r$, are pairwise nonproportional by their common nonzero constant and the gcd assumption. If their $n$th powers had a minimal dependence on $u+1$ columns, divide the corresponding bases by their common gcd, obtaining bases $A_i$ of the same degree $h>0$. Any $u$ of their powers are independent. The Wronskians on those subsets, using the rows $(t\,d/dt)^j$ for $0\le j<u$, are nonzero scalar multiples of one another. Nonvanishing follows by changing basis to distinct lowest exponents and taking the leading Vandermonde determinant. At any root of the product omit a column whose base does not vanish there. The common Wronskian is then divisible by $\prod_i A_i^{n-u+1}$, impossible since $(u+1)(n-u+1)h>unh$ bounds its degree from below while $unh$ bounds it from above. Thus every residue projection is nonzero.

Write $R=\sum R_l t^l$ and $T=tRP'/P=\sum T_l t^l$. The log derivative gives
$$
 \sum_{l=0}^k ((j-l)R_l-nT_l)c_{j-l}=0.
$$
Its leading coefficient at $c_j$ is $jR_0$. Thus no $k$ consecutive coefficients can vanish inside the support interval, since this would propagate to $c_{nD}$.

Over $\mathbb C(x)$ define vectors with coordinates at the distinct roots $a$ of $P$ by
$$
 v_h(a)=\sum_m\frac{c_m a^{m-h}}{m-h-x}.
$$
They solve the same recurrence with $j=x+h$ and $c_{j-l}$ replaced by $v_{h-l}$. Indeed substitute $x+h-l=m-(m-h+l-x)$. The cancelled-denominator terms sum to zero by $R(a)=0$ and the remaining terms cancel by the recurrence grouped by $m+l$. The invertible semilinear map $v(x)\mapsto \operatorname{diag}(a^{-1})v(x+1)$ shifts $h$ by one.

The vectors $v_0,v_r,v_{2r},\ldots$ span. Otherwise specialize an annihilating functional at a generic nonintegral $x=z$, with coefficients $\alpha_a$ not all zero. For all nonnegative integers $j$ this gives
$$
 0=\sum_\lambda\lambda^j
 \sum_{a^{-r}=\lambda}\alpha_a\sum_m\frac{c_m a^m}{m-rj-z}.
$$
Every rational multiplier of $\lambda^j$ vanishes identically. Clear denominators and use high powers of the shift minus each of the other bases to isolate one exponential, preserving the degree of its nonzero polynomial multiplier. Taking residues gives $\sum_{a^{-r}=\lambda}\alpha_a a^m=0$ whenever $c_m\ne0$. Dividing by a fixed base to the power $m$ within the group leaves only $r$th roots of unity. All residues occur, so Vandermonde independence forces every $\alpha_a=0$. Semilinearity now gives independence of the *first* $k$ vectors on the progression. A first dependence would propagate under shifts by $r$ and contain the whole progression in a smaller space.

Put $H=(k-1)r$. In the unknowns $u_0,\ldots,u_H$ impose the $H-k+1$ recurrence equations with $j=x+h$, $k\le h\le H$, and the $k$ observation equations $u_{ir}=0$ for $0\le i<k$. Over $\mathbb C(x)$ the recurrence space has dimension $k$, by forward substitution. The coordinate solutions supplied by the $v_h$ are independent on the observations, so the full square determinant is nonzero. Its degree is at most $H-k+1=(k-1)(r-1)$, since only the recurrence rows depend on $x$. Every bad integer start annihilates it, using the nonzero solution $u_h=c_{j+h}$. This proves the bound. Of the $L-k+1$ possible blocks in a progression of length $L\ge k$, each good block contains a nonzero entry and each such entry covers at most $k$ blocks. This proves the second assertion, trivial for shorter lengths.

## From the progression estimate to the weighted upper bound

Let $J=N$ bound the span of $X$ by the interval draft, so $b\le J$. For a nontrivial knot the reduced mod-two rank $h$ is odd and at least three by rank-one unknot detection. The reduced Bar–Natan splitting provides $(h-1)/2\ge h/3$ disjoint pairs of generators in different half-quantum rows. By [the separator bound](separator.md) their jumps are positive integers at most $68\sqrt N$. Some jump $d\le68\sqrt N$ therefore accounts for at least $h/(204\sqrt N)$ disjoint pairs. In each draw of $X$ use one of these pairs, uniformly, with probability $\theta$ equal to the fraction of generators covered by them. Conditional on that choice use a fair coin between the two members. Otherwise sample the residual generators. Thus
$$
 \theta\ge1/(102\sqrt N).
 \tag{A}
$$
For the alternative index bound $n\ge256 N^4$, one can instead use a single pair of *rows* as in the visibility draft. Write the row masses in decreasing order $p_1^*\ge p_2^*\ge\cdots$. The disjoint generator pairs give $p_1^*\le2/3$. Some $j\ge2$ has $p_j^*\ge1/(6(j-1)^2)$ since the mass beyond the largest is at least $1/3$. Two of the first $j$ locations differ by $1\le d\le J/(j-1)$. Each draw can use a fair coin on this pair with probability $\theta=2p_j^*\ge d^2/(3J^2)$, using its residual law otherwise.

For either construction reveal the chosen pairs and all the data except the fair coins in the $n$ positive draws. Then
$$
 S_n=z+d\,\operatorname{Bin}(M,1/2),\qquad M\sim\operatorname{Bin}(n,\theta)
$$
where the law of $M$ is before conditioning.

Let $g$ be the gcd of exponents in $Q$, $\ell=\gcd(d,g)$, $r=d/\ell$. Write $Q(t)=t^{-b}P(t^\ell)$, so $D=2b/\ell$, $P(0)\ne0$, and the gcd hypothesis on $r$ holds since $b$ occurs in $Q$. The event $\ell\mid S_n$ is fixed after conditioning and has unconditional probability at least $1/\ell$ by collision of the two independent sums modulo $\ell$. On that event, clip the conditional binomial probabilities outside $[-bn,bn]$. Each positive superlevel set corresponds to a progression of step $r$ for $P^n$. Integrating the claim over levels gives $k$ times the conditional visible probability at least the clipped mass minus $(k-1)r$ times the binomial peak. Its unconditional mean peak is at most $1/\sqrt{n\theta}$, by the central binomial recurrence, Cauchy–Schwarz, and $\mathbb E(1/(M+1))\le1/((n+1)\theta)$. By Chebyshev the unconditional clipped loss is at most $J^2/n$. Hence
$$
 k p_n\ge\frac1\ell-\frac{N^2}{n}-\frac{2Nd}{\ell^2\sqrt{n\theta}}.
$$
After multiplying by $\ell\le N$, the loss is at most
$$
 \frac{N^3}{n}+
 \begin{cases}
 136\sqrt{102}\,N^{7/4}/\sqrt n &\text{using (A)},\\
 2\sqrt 3\,N^2/\sqrt n &\text{using the alternative}.
 \end{cases}
$$
The first suffices for $n\ge10^8 N^{7/2}$, the second for $n\ge256 N^4$. In either case $k p_n>3/(4\ell)$.
Since $k\le2b/\ell$, the visibility bound follows. For fixed $\beta$, $y^\beta e^{-y}=O_\beta(e^{-y/2})$. Here $y\ge9n/(64N^2)$, which dominates the $O(N\log(N+1))$ log count from labelled diagrams. The asserted upper bound follows.

## Proof of the ratio law

Put $S(K)=\operatorname{Var}X_K$, additive under connected sum. I use the following bounds for nontrivial units through $N$, uniformly for $n\ge n_0(N)$
$$
 1/6\le S(K)\le N^2/4,\qquad
 c_\beta S(K)^{-\beta}\le w(K)\le C_\beta.
 \tag{1}
$$
If $K$ has a fixed nontrivial unit factor $P$, then for all sufficiently large $N$ depending on $P$,
$$
 w(K)\le C_{P,\beta}S(K)^{-\beta}.
 \tag{2}
$$
To check the smaller index in these inputs, write $\phi_K(u)=|\mathbb E e^{iuX_K}|^2$ and $p_n=\int_{-\pi}^{\pi}\phi_K(u)^n\,du/(2\pi)$ for units. The central arc bound of the interval draft gives $y\ge(0.274)^2/S(K)$ already for $n\ge32$, and its upper estimate $y\le4$ holds at all indices. The shifted-arc proof of (2) in Section 6 there bounds the integral outside the arcs of radius $1/N$ about the maxima of $\phi_P$ by $e^{-b_P n/N^2}$. This is uniformly $o((n S(K))^{-1/2})$ here. On each arc the tent-function bound is $\sqrt\pi/(2\sqrt{nS(K)})$, independent of the initial index. This proves (2).

**Uniform bound with no prescribed factor.** For every nontrivial unit through $N$,
$$
 y\le C N/S(K),\qquad w(K)\le C_\beta(N/S(K))^\beta.
 \tag{B}
$$
Indeed the mixture (A) gives
$$
 |\mathbb E e^{iuX}|\le1-\theta(1-|\cos(du/2)|).
$$
Outside arcs of radius $1/N$ around the $d$ points $2\pi j/d$ on the circle, the distance from $du$ to $2\pi\mathbb Z$ is at least $d/N\ge1/N$. Thus $\phi_K(u)^n\le\exp(-c n/N^{5/2})$, uniformly $o((n S(K))^{-1/2})$ at the stated indices. The same translated tent bound as in (2) on each of the $d\le68\sqrt N$ arcs proves (B).

For completeness, the tent comparison uses $f=\phi_K^n$ and $g(u)=(1-N|u|/2)_+$ on $[-\pi,\pi]$. Both functions have nonnegative Fourier coefficients by the symmetric difference law and interval autocorrelation respectively. Thus $\int f(u)g(u-a)\,du\le\int f(u)g(u)\,du$ for all $a$, and $2g(u-a)$ dominates the indicator of the arc about $a$. On the central support, $|u(X-X')|\le2$, so $1-\phi_K(u)\ge4S(K)u^2/\pi^2$. Gaussian integration yields the stated per-arc bound in normalized measure.

For $q=0$ the new nonunit upper bound suffices. For $\beta<q<\infty$ let $\mathcal H$ and $\mu$ be the convex body and radial measure of Sections 9–10 in the third draft. Write $S(x)=\sum_i S(P_i)x_i$, $G_*$ for the gcd of the prime row steps, and $f(x)=(G_*^2/(4\pi S(x)))^\beta$. The denominator is asymptotic to $N^{q-\beta}\int_{\mathcal H}f(x)\,dx$. Indeed the finite-list Fourier estimate in Section 12 holds uniformly in the new index range, by its proof using $e^{-cn}\sqrt{nN}\to0$. Apply its Riemann sum away from zero, dropping the coordinate faces. The omitted part at $\sum v_i<\epsilon N$ costs $O(1+\sum_{1\le m<\epsilon N}m^{q-1-\beta})$ by (2). Since $q>\beta$ this suffices. The numerator divided by $sN^{q-1-\beta}$ has lower limit and density limit $\int f\,d\mu$ by the short-interval formula of the third draft, with the same uniformity. By homogeneity,
$$
 \int f\,d\mu=(q-\beta)\int_{\mathcal H} f(x)\,dx .
$$
Indeed $\mu$ is the projection of $q$ times volume to the radial endpoints, and the radial integral of $t^{q-1-\beta}$ on $[0,1]$ equals $1/(q-\beta)$.

For $0<q\le\beta$ finite, the numerator is $O(s N^{q-1-\beta})$ on a set of natural density one by the same short-interval formula. If $\beta>q$, multiplying by $N/s$ already gives convergence to zero in density. If $\beta=q$, the denominator grows at least as $\log N$. Indeed all multiplicity vectors up to size $\lfloor N/\max_i a_i\rfloor$ fit by subadditivity, where $a_i$ are prime costs. Those of size $m>0$ contribute $\gg m^{q-1}m^{-q}$ by (1). This proves the remaining finite cases, including the lower limit by nonnegativity.

### Infinitely many primes

Fix $d\ge2$ distinct oriented prime units $P_1,\ldots,P_d$, always keeping the same $P_1$ as $d$ varies. Write $a_i=c(P_i)$, $t_i=S(P_i)$ and $A=\sum_i a_i$. Every unit is uniquely $K(H,v)$ for $v\in\mathbb Z_{\ge0}^d$, where $H$ has no selected factor and $v$ counts the selected factors. Its variance is $S=S(H)+\sum_i t_i v_i$. The inputs are the nontrivial units through $N-s$, with total weight $I$. Let $Z$ be the weight of units in $(N-s,N]$. Constants subscripted by $d$ can depend on the full chosen finite list. The following comparisons all use the same $Z$, allowing overlap of outputs between comparisons.

**Large variance with $v_1>0$.** Put $L=\max_i t_i/a_i$, $T=Ls$, and require $S\ge T$. Take $d>\beta$ so large that $d\ge 2^{\beta+2}\beta$. For $F_i(v)=v_i (S+T)^{-\beta}$ translate *all* units through $N-s$, including the identity, by $k_i=\lfloor s/a_i\rfloor$ copies of $P_i$. All images fit through $N$. The individual increments may be negative. Summing them pointwise gives
$$
 \begin{aligned}
 \sum_i a_i(F_i(v+k_i e_i)-F_i(v))
 &\ge \frac{ds}{2}(S+2T)^{-\beta}
      -\frac{\beta s\sum_i v_i t_i}{(S+T)^{1+\beta}}\\
 &\ge 2^{-2-\beta}ds(S+T)^{-\beta}.
 \end{aligned}
$$
Here $s/2\le a_i k_i\le s$ for large $s$, $k_i t_i\le T$, and convexity bounds the loss on the old $v_i$ term by the derivative at $S+T$. This estimate is nonnegative on the full domain. On summing over all units in the domain, images staying in it cancel against the corresponding old values, leaving uncancelled subtractions nonpositive. The interval contribution is bounded above by
$$
 \sum_{K\text{ in interval}} S(K)^{-\beta}\sum_i a_i v_i
 \le 152 N\,Z/c_\beta
$$
using Lackenby's inequality and (1). On our restricted inputs $S+T\le2S$ and (2) with $P_1$ bounds their weight. Their sum $I_1$ satisfies
$$
 I_1\le \frac{C_{P_1,\beta}'}{d}\,\frac Ns Z .
 \tag{3}
$$
The constant here does not change with $d$.

**An estimate per residual.** Increase $d$ if necessary so $d>\beta+1$. From one input with fixed residual $H$ and variance $S$, choose $u$ uniformly from the real cube $[0,b_s]^d$, $b_s=\lfloor s/A\rfloor$. At step $m\ge1$ add cumulative multiplicities $\lceil m u\rceil$ coordinatewise to the initial input, stopping at the first cost above $N-s$. Almost surely the multiplicity tends to infinity, so the stopping time is finite by genus additivity. The step increases cost by at most $A b_s\le s$, so each stopped output lies in the interval.

For any fixed output $Y$ with that residual the probability of stopping there at step $m$ is at most $(m b_s)^{-d}$ by the volume of the inverse box under coordinatewise rounding. Its variance satisfies $S(Y)\le S+C_d ms\le C'_d m(S+s)$. By (1) the probability of stopping there at step $m$ is at most
$$
 C''_d s^{-d}m^{\beta-d}(S+s)^\beta w(Y).
$$
Sum over $m$ and then over all such outputs. With $Z_H$ the interval weight at this residual, this gives
$$
 Z_H\ \ge\ c_d s^d(S+s)^{-\beta}.
 \tag{4}
$$
This estimate needs only one input for the residual and never removes factors.

**Small variance with at least one selected factor.** Now $S<T$. Per residual $H$ the input weight here is at most $C_d s^{d-\beta}$. Indeed there are $O_d(s)$ possible total multiplicities $m\ge1$ since $m\min_i t_i\le S$. Sum (2) over the $O_d(m^{d-1})$ vectors at each size, using $d>\beta$. Apply (4) to one such input to bound the total by $C'_d Z_H$. Thus this class costs $O_d(Z)$.

**Large variance, some selected factor but $v_1=0$.** Add $1,\ldots,\lfloor s/a_1\rfloor$ copies of $P_1$. These outputs are distinct since deleting every $P_1$ recovers the input. They have variance between $S$ and $S+T\le2S$, so by (1) and (2) each contributes at least a fixed $c_d>0$ times the input weight. Every output lies either in the interval or in the class counted by $I_1$. Thus these inputs cost $O_d((I_1+Z)/s)$.

**No selected factor.** Each residual $H$ now has just one input when it occurs. If $S\le s$, (1) and (4) charge its weight to at most $C_d s^{\beta-d} Z_H$. If $S>s$, (B) and (4) charge it to at most $C_d N^\beta s^{-d}Z_H$. Thus the ratio of this input mass to $(N/s)Z$ is
$$
 O_d\left(\frac{s^{1+\beta-d}}{N}+\frac{N^{\beta-1}}{s^{d-1}}\right)=o_d(1)
$$
for $\beta\le1$, or if $s\ge N^\delta$ and $d$ is large enough that $(d-1)\delta>\beta-1$.

Combining these bounds and then taking $d\to\infty$ proves $I=o((N/s)Z)$. The input mass stays bounded below by the contribution of $P_1$ alone. The normalized ratio therefore diverges after restoring the interval mass, the added one, and the negligible nonunit contributions. This proof never requires monotonicity of crossing cost under removing a prime.

## A limitation for heavier weights

Here is a formal obstruction for each fixed $\beta>1$ at $s=\lceil\log N\rceil$. It models reduced row counts, Euler identity, separate Bar–Natan pairs, tensor products, the square-root bound on torsion length, and additive costs. No realization by knots is claimed. The positive-beta ratio conclusion above cannot be extended past $1$ using only these constraints.

Use a free commutative monoid with batches of $\lfloor e^{a_j/2}\rfloor$ distinct formal prime units at additive costs $a_j=20G_j^2$ growing sufficiently rapidly. Assign each prime the bigraded space of [the visibility model](../../Detection_6/jones-visibility.tex), Section 6, including the tensor with its graded dual, and multiply its half-quantum indices by $G_j$ without changing cohomological degree. Its Euler polynomial remains one, its pairs of jumps $(1,r)$ become $(1,G_jr)$, and its row span is $8G_j$. The pairs can be tensored by the elementary splitting in [Jones units, quantum span and the Alexander grading](../../Detection_5/jones-widths.tex), Section 13 on connected powers. In fact all bars of the model before scaling have length one by pairing the rows $-2,-1$ and $1,2$ at fixed diagonal in the original space. Thus after scaling each length is $G_j$ and the tensor splitting takes minima on products of pairs. Give each prime genus one. Genus additivity and the span and crossing inequalities hold. Even the weighted summability at base $9.4$ holds by the Euler product, since the exponential rate of the batches is $e^{1/2}$.

Set $N_j=a_j+\lfloor(\log a_j)/2\rfloor$ and let $s_j=\lceil\log N_j\rceil$. A prime of batch $j$ lies in the cumulative sum below the interval, and its weight is bounded below uniformly in $j$ as scaling does not change the return probability. An interval product using this batch must also use at least one earlier prime. The number of possible earlier products per new prime is at most $(1+s_j)^{m_{j-1}}$, where $m_{j-1}$ is the number of earlier primes. With the earlier batches fixed this is $N_j^{o(1)}$. Such a mixed product has variance at least $(80/17)G_j^2$ and weight $O_{j-1,\beta}(N_j^{-\beta})$ by (2) applied to an earlier factor. The proof of (2) applies verbatim to these row laws. Earlier-only products through $N_j$ number at most $(1+N_j)^{m_{j-1}}$, negligible compared with $e^{a_j/2}$ for fixed earlier batches. Consequently for each $j$ the normalized ratio is bounded above by a quantity tending to zero as $G_j\to\infty$ with earlier batches held fixed. Choose $G_j$ large enough to make this upper bound below $1/j$ and $a_j>2N_{j-1}$ when $j>1$. Later choices do not affect it. This gives infinitely many formal primes and lower limit zero.

The obstruction specifically uses large row steps suppressing the weights of mixed products. It does not refute any assertion about actual knots. For the target at $\beta=0$ each nontrivial unit still carries mass between $e^{-4}$ and $1$. The new uniform suppression of the rest of the sum does not control how many such units first appear at a given crossing cost.

## What actual knot homology forces for heavier weights

There is a topological restriction on possible failures of divergence. It uses the bound on reduced Bar–Natan torsion length by unknotting number from [the local account of Alishahi's theorem and the reduced chain section](../../Detection_1/JVP_escape.tex), in the paragraph headed “Cancellation at torsion length one”.

**Claim.** Suppose $q=\infty$, $\beta>1$, $s\to\infty$ and $s=o(N)$. For each fixed $A>0$ let
$$
 D_N=N^{1/(2\beta)}s^A,\qquad
 \epsilon_N=2048(N+1)N^2\log n/n.
$$
Among nontrivial units through $N-s$, the total weight of those *failing* the following conclusion is $o((N/s)Z)$, with $Z$ the interval mass of units as above. There exists an integer $G>D_N$ common to the prime factors of the unit such that for every factor $P$,

* at least $1-\epsilon_N$ of its reduced mod-two rank lies in a single residue class of half-quantum row modulo $G$ (the residue may depend on $P$),
* at least $1-3\epsilon_N$ of its reduced Bar–Natan torsion bars have lengths divisible by $G$,
* its ordinary unknotting number satisfies $u(P)\ge G$.

Thus on any subsequence with bounded normalized ratio, these properties hold for a fraction tending to one of the weighted inputs. By the separator bound this common step can be at most $68\sqrt{c(P)}$ for each factor, so every factor must satisfy $c(P)>D_N^2/68^2$.

**Fourier bound.** For a nontrivial unit through $N$ retain rows of mass at least $2048 N^2\log n/n$. The remaining mass is at most $\epsilon_N=o(1)$. At least two rows are retained by the atom bound. Let $G$ be the gcd of their differences. I claim
$$
 y\le C G^2/S(K)
 \tag{5}
$$
uniformly. Indeed, when $\phi_K(u)^n\ge n^{-16}$, write $\eta$ for the phase of $\mathbb E e^{iuX}$. Then
$$
 \mathbb E |e^{iuX}-\eta|^2=2(1-|\mathbb E e^{iuX}|)\le32\log n/n.
$$
Each retained phase is within $1/(8N)$ of $\eta$. For each difference $d$ of retained rows choose an integer $a_d$ with $|ud/(2\pi)-a_d|\le1/(16N)$, using $|e^{2\pi i t}-1|\ge4\operatorname{dist}(t,\mathbb Z)$. Fix one positive difference $d_0$. Since all differences have magnitude at most $N$, the integer $a_{d_0}d-a_d d_0$ has absolute value at most $1/8$ and vanishes. Thus $a_{d_0}/d_0$ is an integer multiple of $1/G$, and $u$ lies within $1/N$ of one of the corresponding $G$ points on the circle. The translated tent bound in (2) now applies on each of these arcs. The discarded tail $n^{-16}$ is $o((n S(K))^{-1/2})$ since $n\ge n_0(N)$ and $S(K)\le N^2/4$. Summing the arc estimates proves (5).

**Factors.** The full row law is the convolution of the prime row laws. Its maximum mass on any residue modulo $G$ is no larger than the corresponding maximum for each factor. Hence each factor has the asserted concentration. Of its $h$ generators, at most $\epsilon_N h$ are outside the specified class. The $(h-1)/2\ge h/3$ pairs left by the reduced Bar–Natan splitting at zero have jumps in half-quantum row equal to their positive torsion lengths. At most $\epsilon_N h$ pairs touch a generator outside the class. Every other length is a positive multiple of $G$, which gives the second conclusion and then the third by the unknotting bound.

**Counting the exceptions.** In the proof for infinitely many primes, the first three input classes together have weight at most $(C_{P_1,\beta}'/d+o_d(1))(N/s)Z$. For an input with no selected factor and $S\le s$, use (1) and (4) to bound the total input weight in this case by $O_d(s^{\beta-d})Z=o_d((N/s)Z)$. For $S>s$ restrict to inputs with $G\le D_N$. By (5) their weight is at most $C_\beta D_N^{2\beta} S^{-\beta}$, whereas (4) gives $Z_H\ge c_d s^d S^{-\beta}$. The cost of these inputs relative to $(N/s)Z$ is therefore
$$
 O_d\left(\frac{D_N^{2\beta}}{N s^{d-1}}\right)=O_d(s^{2\beta A-d+1}).
$$
Choose $d>2\beta A+1$ and then let $d\to\infty$. This proves the claim. On a bounded-ratio subsequence $(N/s)Z=O(I)$ since the nonunit terms vanish, $I$ is bounded below and $N/s\to\infty$, giving the asserted weighted fraction.

The proof does not rule out simultaneous large torsion lengths on a prime knot. The separator bound still leaves room at $s=\lceil\log N\rceil$ when $\beta>1$. The counting question at $\beta=0$ remains open.

## Finite checks

Run `python3 -IB jones-moment-04/quantum_check.py` from the workspace root. I checked 106,505 polynomial-power-step cases, 12,115,201 blocks and 29,180 clipped binomial tests by integer arithmetic. The only all-zero block in this list attains the determinant estimate. For $P=1+3t-3t^2$, $n=4$, $r=2$, the coefficients at 3 and 5 vanish and $k=2$. This is a general polynomial example. The script does not assert that such a block occurs for an actual mirror-pair polynomial. The ratio proofs are analytic and do not rely on these checks.
