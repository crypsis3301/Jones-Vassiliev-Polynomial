# A dichotomy for the unmarked cyclic covers

## Statement

For an odd prime $r\ge5$ let $B_{r,d}(K)$ be the sphere-normalized $SO(3)$ invariant of the cyclic branched cover $Y_d(K)$ at level parameter $r$, as in [Trial 22](../jones-trial-22/a.md). Take the maximum of its absolute value over all cyclotomic embeddings, denoted by $b_{r,d}(K)$. This removes the framing anomaly and keeps all Galois conjugates. Set
$$
 H_r(K)=\inf_{m\ge1}\ \sup_{d:\,m\mid d} b_{r,d}(K).
$$
Thus a bound must hold through every further multiple of some degree at the given level. The starting degree may depend on the level.

**Theorem.** For each fixed classical knot exactly one of the following occurs.

1. $H_r(K)\to\infty$ through the primes.
2. $\Delta_K=1$, every reduced colored Jones polynomial $J_n(K)=1$, and $b_{r,d}(K)=1$ for every prime $r\ge5$ and every $d\ge1$.

In particular, if $K$ is nontrivial and $H_r(K)$ stays bounded along an unbounded sequence of primes, there are infinitely many nontrivial prime knots with ordinary Jones polynomial one. The test uses no marked observables on the covers. We do not infer the hypothesis on $H_r$ from ordinary Jones unity.

**Uniform version.** Suppose the set of nontrivial oriented prime Jones units is finite and nonempty. Then
$$
 \inf_{K\ne U,\ V_K=1} H_r(K)\ \longrightarrow\ \infty .
$$
This includes arbitrary connected products and allows $K$ to vary with $r$.

## 1. Recovering a bound on the multiplicities

Put $w=A^2$ of order $r$, $t=w^{-2}$, $[k]_w=(w^k-w^{-k})/(w-w^{-1})$. Work with the structure for the exact trace formula of [Gilmer, §§2, 7–8](https://arxiv.org/pdf/q-alg/9501004#page=27). For odd $j=1,3,\ldots,r-2$ let $M_j$ be the endomorphism from cutting zero surgery along a capped Seifert surface, with the meridian colored $j-1$. List its nonzero eigenvalues with multiplicities as $\lambda_{ju}$. Then
$$
 B_{r,d}=\sum_{j,u}[j]_w\lambda_{ju}^{d},\qquad
 J_n(K;t)=\sum_j [j]_{w^n}\operatorname{tr}M_j\quad(1\le n<r).
 \tag{1}
$$
The second identity is the insertion of $e_{n-1}$ on the restoring meridian, with zero framing, as in [Trial 22](../jones-trial-22/colors.md). Its encircling scalar is $(-1)^{n-1}[nj]_w/[j]_w$ by the Chebyshev recursion, and one divides by $(-1)^{n-1}[n]_w$. This also gives $B_{r,1}=1$. The eigenvalues are algebraic integers. Indeed the cut is connected and meets the outgoing surface, so its map preserves the integral lattice by [Gilmer–Masbaum, Remark 12.7](https://arxiv.org/pdf/math/0411029#page=23). Changes of weight multiply by roots of unity. The matrices are defined over a subfield of $\mathbb Q(\mu_{24r})$ by the odd-level coefficient ring. Here $\mu_l$ denotes the $l$th roots of unity.

Choose the embedding with $w=-\exp(\pi i/r)$. Then
$$
 [j]_w=\sin(\pi j/r)/\sin(\pi/r)\ge1
$$
for every odd $j$ in the sum. Let $L_r(K)$ be the sum of these positive weights over the listed eigenvalues, including multiplicity. Under every embedding, the sum of the coefficients of any nonempty group of terms is nonzero, since it is positive at the chosen embedding.

If $H_r<\infty$, take a progression of all multiples of $m$ with bounded $b_{r,d}$. At each embedding, group (1) by identical $m$th powers of the eigenvalues. None of the grouped coefficients vanishes. A bounded power sum with distinct nonzero bases has all bases of modulus at most one. This follows by inverting the fixed Vandermonde matrix on consecutive blocks of values. Apply this at every embedding extended to a splitting field, so each eigenvalue is an algebraic integer with all conjugates of modulus at most one. It is a root of unity by Kronecker's theorem. Conversely, if all are roots of unity there is a common period, and on multiples of that period all powers are one. Each progression of multiples intersects this one. In particular
$$
                     L_r(K)\le H_r(K)
$$
also when $H_r$ is infinite. This proof also works for products of the power sums, since their expanded coefficients are positive at the same embedding. The branched cover respects connected sums and normalized absolute values multiply. Thus
$$
 H_r(K_1\mathbin{\#}\cdots\mathbin{\#}K_s)
       \ge\prod_{i=1}^s L_r(K_i).
 \tag{2}
$$

## 2. Two consequences of boundedness

Assume $H_r(K)\le C$ along infinitely many primes. Write $k=\min(j,r-j)$. Since the weight is at least $2k/\pi$, there are uniformly few terms and their indices $k$ are bounded independently of $r$. Pass to a subsequence of growing primes with the same counts $m_k$ of eigenvalues for each $k$. For odd $k$ the corresponding $j$ is $k$, for even $k$ it is $r-k$. Consequently $[j]_{w^n}=(-1)^{k+1}[k]_{w^n}$.

**The Alexander polynomial is one.** Here is a direct argument avoiding any assertion about recovering eigenvectors. Write $z=t^n$ and $D=(r-3)/2$. Habiro's expansion is
$$
 J_n(K;t)=\sum_{i\ge0} h_i(t)
 \prod_{a=1}^i(z+z^{-1}-t^a-t^{-a}),\quad h_i\in\mathbb Z[t^{\pm1}].
$$
Use [Garoufalidis–Lê, §§1–3](https://arxiv.org/pdf/math/0508100) with the convention in [Trial 22](../jones-trial-22/b-review.md). The diagonal of the expansion gives
$\sum_i h_i(1)(z+z^{-1}-2)^i=1/\Delta_K(z)$
as a formal series at $z=1$, by Melvin–Morton–Rozansky. At order $r$, on $1\le n\le D+1$ truncate at $i=D$. Both this sum and the second formula of (1) are polynomials of degree at most $D$ in $z+z^{-1}$, since $[j]_{w^n}=\sum_{l=-(j-1)/2}^{(j-1)/2} z^l$. They agree at $D+1$ distinct points. Reduce their polynomial identity at a prime above $1-w$, in characteristic $r$. The traces are integral. Multiply by $z-1$ and use $(z+z^{-1}-2)^{D+1}=(z-1)^{r-1}z^{-(D+1)}$. We get
$$
 \Delta_K(z)\sum_j \overline{\operatorname{tr}M_j}
   (z^{(j+1)/2}-z^{-(j-1)/2})=z-1\pmod {z^r-1}.       \tag{3}
$$
The bar here means reduction. Terms with odd $k$ lie within bounded distance of exponent zero on the cycle, those with even $k$ within bounded distance of $r/2$. Multiplying by the fixed Laurent polynomial $\Delta_K$ keeps these two intervals disjoint for large $r$. The interval at zero therefore yields an ordinary Laurent identity with right side $z-1$, by taking exponents near zero as signed integers. Thus $\Delta_K$ divides $z-1$ over the residue field. Since $\Delta_K(1)=1$, it is a Laurent unit modulo infinitely many primes. Symmetry and normalization now give $\Delta_K=1$ integrally. By the [cyclic resultant formula](https://www.mi.uni-koeln.de/~stfriedl/papers/survey_twialex_050209.pdf#page=27) every $Y_d(K)$ is an integral homology sphere.

**One common exponent multiplier suffices.** Each nonzero eigenvalue has degree at most $C$ over $\mathbb Q(\mu_{24r})$, using the nonzero factor of the characteristic polynomial of its block. If its order is $r^a v$ with $(v,r)=1$, then
$$
 [\mathbb Q(\mu_{\operatorname{lcm}(24r,r^a v)}):\mathbb Q(\mu_{24r})]
 = r^{\max(a-1,0)}\frac{\varphi(\operatorname{lcm}(24,v))}{\varphi(24)}
 \le C
$$
for $r>3$. For sufficiently large $r$ we have $a\le1$ and the possibilities for $v$ are bounded. Fix one positive integer $N$ divisible by all these $v$. Then $\lambda_{ju}^N=w^{e_{ju}}$ for exponents which can vary arbitrarily with $r$.

## 3. Extrapolation to degree zero

Use only the **closed, unmarked** integral homology spheres $Y_{Nh}$. For each positive integer $h$, let $F_h(q)$ be the Habiro invariant of $Y_{Nh}$ times the same invariant with $q$ inverted. Its Taylor expansion at one has integer coefficients and constant term one. By [Habiro, Theorem 1.2 and §§10–12](https://arxiv.org/pdf/math/0605314) and [Habiro–Lê, Proposition 1.2](https://arxiv.org/pdf/1503.03549#page=7) it evaluates at the prime levels here to
$$
 F_h(w^2)=B_{r,Nh}\overline{B_{r,Nh}}
$$
with complex conjugation on the right. This is the projective $\mathfrak{sl}_2$ surgery sum on even labels, with parameter $q=A^4$ or its inverse and sphere normalization. The squared modulus removes weight and orientation conventions.

Put $w=1+x$. Modulo $r$ the ring $\mathbb Z[w]/(r)$ is $\mathbb F_r[x]/(x^{r-1})$. Reduction of the Habiro evaluation is the Taylor series with $q=(1+x)^2$ truncated at that order, since all sufficiently long cyclotomic products vanish. For any fixed $l<r-1$, the coefficient of $x^l$ on the right is a polynomial in $h$ of degree at most $l$ over $\mathbb F_r$. Indeed the power sum has terms $(-1)^{k+1}[k]_{1+x}(1+x)^{h e_{ju}}$, and conjugation replaces the exponents by their negatives. The binomial expansion in this range has invertible factorials.

Evaluate that polynomial at zero by finite differences at $h=1,\ldots,l+1$. Define the fixed symmetric Laurent polynomial
$$
 S(w)=\sum_k(-1)^{k+1}m_k[k]_w .
$$
At zero the right side becomes $S(1+x)^2$. Thus
$$
 [x^l]S(1+x)^2=\sum_{h=1}^{l+1}(-1)^{h-1}\binom{l+1}h
                    [x^l]F_h((1+x)^2).
 \tag{4}
$$
This holds **over the integers** since for each fixed $l$ the two sides are fixed integers congruent for infinitely many primes. For the parity step below we need the same assertion in the variable $y=q-1$. Over every odd residue field substitute $x=(1+y)^{1/2}-1$ with constant term zero. Polynomial degree in $h$ is still at most $l$ in the coefficient of $y^l$. The same proof as (4) therefore gives
$$
 [y^l]S((1+y)^{1/2})^2=
 \sum_{h=1}^{l+1}(-1)^{h-1}\binom{l+1}h[y^l]F_h(1+y)\in\mathbb Z.
$$
On the left a fixed rational coefficient is compared modulo all sufficiently large primes in the chosen sequence. In particular $S(1)^2=1$. No manifold of degree zero was assumed to exist.

Write $S(w)^2=P(w^2)+w Q(w^2)$ with integral Laurent $P,Q$. Then $\sqrt{1+y}\,Q(1+y)$ has integral Taylor coefficients. Squaring and reducing modulo two would make $(1+y)Q(1+y)^2$ a square in $\mathbb F_2[[y]]$. Its formal derivative is $Q(1+y)^2$, so all coefficients of $Q$ are even. Divide by two and repeat. Indeed, if a series with integer coefficients has square divisible by four, it is even, so the divided series is integral. Hence $Q=0$.

Now $S(-w)^2=S(w)^2$ forces $S$ to be even or odd in $w$. If odd, only even $k$ occur by linear independence of the $[k]_w$, contradicting $S(1)^2=1$ by parity. Hence only odd $k$ occur. All signs are now positive and $\sum k m_k=1$, leaving just one eigenvalue in block $j=1$. By $B_{r,1}=1$ this eigenvalue is one.

## 4. Consequences and scope

For every prime left in our subsequence, $B_{r,d}=1$ for all $d$, and (1) gives $J_n(K;t)=1$ for $n<r$. For fixed $n$ infinitely many roots imply the polynomial identity $J_n=1$. For each fixed $d$, the squared-modulus Habiro element of $Y_d$ is identically one, since it agrees at roots of infinitely many prime orders by [Habiro, Proposition 1.1](https://arxiv.org/pdf/math/0605314#page=3). This proves the dichotomy.

If a nontrivial knot has $J_3=1$, the winding-two slope-one cables of its connected powers are distinct prime Jones units by [Trial 22, cable argument](../jones-trial-22/colors.md). In particular, under finite nonempty prime exception count, $J_3(P)\ne1$ for each such prime $P$. For all sufficiently large $r$ simultaneously, each $P$ has a nonzero eigenvalue outside block one, since otherwise (1) gives $J_3(P;t)=B_{r,1}=1$ at the level. Consequently $L_r(P)\ge 2\cos(\pi/r)>3/2$. If a varying sequence of nontrivial units at growing primes had bounded $H_r$, (2) would bound the number of summands. There are then only finitely many oriented possibilities. Passing to one fixed knot contradicts the dichotomy and the cable consequence. This proves the uniform assertion.

For a nontrivial unit, a bounded subsequence would thus already refute finiteness. In the other branch large values are permitted. The congruences from ordinary unity concern particular degrees and residue characteristics. They supply no bound on these complex absolute values on all further multiples.
