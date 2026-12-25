# How often is a Jones counterexample a repeated connected sum?

Let $\mathcal U$ be the oriented classical knots in $S^3$ with ordinary Jones polynomial identically one, and let $q$ be the number of nontrivial oriented prime types in $\mathcal U$, possibly infinite. This note uses the [counting proof](../../Detection_5/jones-dilation.tex) and [interval proof](../../Detection_6/jones-intervals.tex). The [detection and prime-finiteness questions](../jones-trial-26/CONJECTURE.md) remain open.

Choose uniformly among **unoriented** nontrivial units of minimum crossing number at most $N$, retaining distinct mirrors. This population exists for all large $N$ if $q>0$. Write $D(K)$ for the largest integer $d$ such that $K$ is the connected sum of $d$ copies of some oriented knot, with orientation forgotten afterwards. A prime has $D=1$, but so does a sum of two different prime types.

## A zeta distribution

If $2\le q<\infty$, then for every fixed $k\ge1$,
$$
 \lim_{N\to\infty}\Pr(D=k)=\frac{1}{\zeta(q)k^q}.
$$
Moreover, for $0<x\le1$ the joint probability of $D=k$ and $c(K)\le xN$ tends to $x^q/(\zeta(q)k^q)$. Thus the largest repetition count and the normalized crossing number become independent in the limit. The same marginal distribution of $D$ holds when sampling uniformly among counterexamples in a fixed proportional crossing interval $(aN,bN]$ for $0<a<b$.

If $q=1$, every counterexample is a power of the single prime. For each fixed $m\ge1$ the probability that $m$ divides $D$ tends to $1/m$ and $D$ tends to infinity in probability.

**Proof.** The Jones polynomial is multiplicative. If the product is one, each factor is a Laurent unit, hence is one by $V(1)=1$ and $V'(1)=0$. By [oriented prime decomposition](https://arxiv.org/abs/1411.2527) an oriented unit corresponds to a vector $v$ of nonnegative prime multiplicities with finite support. Reversal permutes coordinates. The greatest common divisor of the coordinates of a nonzero vector is reversal invariant and equals $D$.

For finite $q>0$ the [convex-body argument, Section 2](../../Detection_5/jones-dilation.tex) gives an oriented count asymptotic to $C N^q$ with $0<C<\infty$. In detail, take the closed convex hull $H$ of zero and $v/c(K(v))$ for all nonzero vectors. It has interior because the individual primes supply points on every axis. It is bounded because $2\sum v_i\le 2g(K(v))\le c(K(v))$ by ordinary genus additivity. Admissible vectors lie in $NH$. Conversely, let $F$ be a fixed finite hull using zero and finitely many generators of $H$. For any $0<\epsilon<1$ all lattice points in $(1-\epsilon)NF$ are admissible for large $N$. Round the real coefficients in a combination of the unscaled integer vectors down. Connected sum pays at most $(1-\epsilon)N$ crossings, and the bounded, nonnegative integral remainder can be paid for with fixed prime diagrams. Exhaust the interior by finite hulls and let $\epsilon$ decrease to zero.

The same argument on the sublattice $m\mathbb Z^q$ gives a fraction $m^{-q}$ for every fixed $m$. Reversal acts either trivially or with a fixed set of size $O(N^{q-1})$, also on this sublattice. Passing to unoriented orbits therefore does not change the limit. Thus
$$
                    \Pr(m\mid D)\longrightarrow m^{-q}.
$$
More generally this fraction is asymptotic to $m^{-q}$ for $m=o(N)$, since the mesh $m/N$ still vanishes and the nontrivial fixed-set count on that lattice is $O((N/m)^{q-1})$.

For $m\le N/2$ at most $(1+\lfloor N/(2m)\rfloor)^q$ vectors lie in this sublattice, and for $m>N/2$ none are nonzero. Consequently $\Pr(m\mid D)\le C' m^{-q}$ uniformly for large $N$. For $q>1$ Möbius inversion and dominated convergence give
$$
 \lim\Pr(D=k)=\sum_{j\ge1}\frac{\mu(j)}{(jk)^q}
              =\frac{1}{k^q\zeta(q)}.
$$
Apply the same count with cutoff $xN$ and use the ratio of the total counts to get the joint law. For $q=1$ bounded $D$ accounts for only finitely many knots. No crossing-number additivity or Riemann hypothesis was used.

For $2\le q<\infty$ the Mellin transform of the limiting distribution is $\zeta(q+s)/\zeta(q)$ in $\Re s>1-q$, using the convention $\mathbb E[D^{-s}]$. This occurrence of the Riemann zeta function comes from divisibility of a lattice vector. It imposes no condition on the value of $q$.

## A statistic valid for every possible number of primes

Now include the unknot and count it as an $m$th power for every $m$. Let $B_N$ be the total number of units and $B_N(m)$ the number of $m$th powers among them. For **each fixed integer $m\ge17$** we have
$$
       \lim_{N\to\infty}\frac{B_N(m)}{B_N}=m^{-q},
       \qquad m^{-\infty}=0 .
$$
Here and below the threshold 17 uses [Qiu and Wang, Theorem 1.1, preprint v2](https://arxiv.org/pdf/2407.10467#page=2). The published [Lackenby bound](https://arxiv.org/pdf/0805.4706#page=1) independently gives the statements with 153 in place of 17. Neither threshold is claimed optimal. When $q$ is finite the formula holds for every $m\ge2$.

**Proof.** For $q=0$ both counts are one. The finite positive case follows above. If $q=\infty$, a nontrivial $K=J^{\#m}$ has $c(J)<16N/m$ by the cited preprint. Its root is a unit, and each unoriented root specifies just one unoriented power since reversing all copies reverses the whole sum. Thus $B_N(m)\le B_{\lfloor16N/m\rfloor}$. For fixed $m>16$, the [dilation theorem](../../Detection_5/jones-dilation.tex) makes the ratio to $B_N$ tend to zero.

In fact for $q=\infty$ the probability of **any** $D\ge17$ among nontrivial units tends to zero. For every $s>1$ the dilation theorem implies $B_x/B_N\le C_s(x/N)^s$ for $1\le x\le N$. Iterate $B_{2x}\ge 2^s B_x$ above a fixed threshold and absorb bounded $x$ into the constant. Bound the share for each exponent $m\ge17$ by the corresponding root count, taken as zero for $16N/m<1$ after removing the unknot. Dominated convergence with the summable upper bound $O_s(m^{-s})$ gives the assertion. This argument leaves exponents 2 through 16 open for infinitely many primes under the actual crossing budget.

## The same law can be read from the visibility weights

Use exactly the [interval statistic](../../Detection_6/jones-intervals.tex). For clarity, $p_n(K)$ samples a homogeneous basis vector in reduced mod-two Khovanov homology of $(K\#\overline K)^{\# n}$ and asks whether the coefficient of the corresponding Jones degree is nonzero. Put
$$
 n_B=256[2(B+1)]^6,\qquad y_n=n p_n^2,\qquad w_n=y_ne^{-y_n},
 \qquad W(B;n)=\sum_{c(K)\le B}w_n(K).
$$
Write $Z_N$ for the sum over $N<c(K)\le2N$ at the single index $n=n_{2N}$ and $Z_N(m)$ for the part on $m$th connected powers. Both run over unoriented knot types **without selecting units**. For every fixed $m\ge17$,
$$
 \lim_{N\to\infty}\frac{1+N Z_N(m)}{1+N Z_N}=m^{-q}.
$$
Again all $m\ge2$ work for finite $q$. The added ones give the correct limit under detection. For finite $q\ge2$, sampling by the normalized interval weights also yields the same zeta law for $D$.

**Proof.** Use the uniform visibility estimate, finite-support Fourier estimate and joint dilation theorem of the [interval paper](../../Detection_6/jones-intervals.tex). Nonunits contribute $O(e^{-bN^2})$ even before restricting to powers, giving the $q=0$ case. For $0<q<\infty$, all multiplicity vectors in the interval have $\sum v_i$ comparable to $N$, by genus additivity and the fixed prime diagrams. On the interior away from coordinate faces the weights are uniformly asymptotic to
$$
 \frac{G_*^2}{4\pi\sum_i s_i v_i},
$$
where $s_i>0$ are the row variances and $G_*$ the common gcd of the row spacings. The bound $O(1/N)$ holds on faces too. The convex squeeze used above gives the limiting region $2H\setminus H$ up to boundary, after dividing the vectors by $N$. More explicitly the admissible sets through $N$ and $2N$ each miss only a vanishing fraction of their hull lattice points, including on $m\mathbb Z^q$, by the finite-hull argument. All actual interval points satisfy $\sum v_i>N/\max_i c(P_i)$. The limiting shell also stays away from zero because $H$ contains the individual prime simplex. Thus the scaled weight is bounded there and the continuous interior formula gives Riemann sums. Restricting the lattice gives the factor $m^{-q}$, with faces and nontrivial reversal fixed sets negligible. This includes $q=1$, where the sum is harmonic over a proportional interval. The denominator $Z_N$ has order $N^{q-1}$ for finite positive $q$. The normalized contribution of unit $m$th powers is $O(m^{-q})$ by counting vectors and using the weight bound. Invert on the units for $q\ge2$ and discard the total negligible nonunit mass to get the zeta distribution.

For $q=\infty$ let $B=\lfloor32N/m\rfloor<2N$. Every unit $m$th power in the interval comes from a unit $J$ through $B$. On units just the central Jones row is visible. The row collision integral gives
$$
 p_n(J^{\#m})=p_{mn}(J),\qquad
 w_n(J^{\#m})\le e^4 w_{mn}(J)/m
$$
since $y_{mn}(J)\le4$ for nontrivial units in this budget. Their total is at most $e^4 W(B;mn)/m$. By joint rapid growth this is $o(W(2N;n))$ because $2N/B\to m/16>1$ and $mn\ge n_B$. Also $Z_N\sim W(2N;n)\to\infty$ by the same theorem at the two interval endpoints. This proves the limit.

## How widespread is any one prime factor?

Let $A_N$ count oriented nontrivial prime units through $N$ crossings. Assume at least one exists. There is a useful alternative.

* Either $A_N\ge e^{aN}$ for some $a>0$ along an unbounded sequence,
* or for any fixed nontrivial unit $J$ and any fixed $l\ge1$, almost every unit through $N$ contains $J^{\#l}$ as a summand, in the sense of a limit through a set of budgets of natural density one.

In the second case, if $q=\infty$, almost every unit through those budgets is composite **and** has $D=1$. In particular almost none are repeated copies of any single knot. Here a set of budgets has natural density one when its fraction among the integers $1,\ldots,X$ tends to one. These statements concern sampling from all units, not from the prime exceptions alone.

**Proof.** Suppose $\log(1+A_N)=o(N)$. For $t>0$ the sum of $e^{-t c(P)}$ over the oriented prime units converges, so the Euler product $\prod_P(1-e^{-t c(P)})^{-1}$ is finite. By Lackenby's inequality the sum of prime costs of each unit through $N$ is at most $152N$. The number $U_N$ of oriented units through $N$ is therefore bounded by $e^{152tN}$ times this product. Let $t\downarrow0$ after taking upper exponential rates. This proves $\log U_N=o(N)$.

For fixed $C$ the nonnegative increments $\log U_N-\log U_{N-C}$ have sum $o(X)$ through $X$ by telescoping. Consequently $U_{N-C}/U_N\to1$ outside a set of budgets of density zero. The limits can be made simultaneous for all fixed integer $C$. For instance the bad sets with threshold $1/j$ for the two-sided increment $\log U_{N+j}-\log U_{N-j}$ have density zero, with the finitely many initial terms absorbed. Choose increasing cutoffs $M_j$ so that the fraction of the $j$th bad set through every $X\ge M_j$ is at most $2^{-j}$. Remove its tail from $M_j$ on for each $j$. The removed union has density zero by splitting into a finite initial union and a geometric tail. Monotonicity in $C$ proves the simultaneous assertion.

Add $J^{\#l}$ to all oriented units through $N-C$ with $C=l c(J)$. This injection stays within the budget by crossing subadditivity, and its image consists of multiples of the prescribed summand. The exceptional fraction tends to zero. Passing to unoriented samples costs at most a factor two for the exceptional fraction. In particular take $l=2$ to force compositeness. When $q$ is finite positive, the polynomial asymptotic for $U_N$ gives the same summand conclusion along **all** budgets.

Finally, for infinite $q$ choose any $r$ distinct oriented prime units. For fixed $m\ge2$ take the oriented $m$th powers through $N$, and form $r+1$ copies of this set by adding none or exactly one of the chosen primes. The copies are disjoint by distinct multiplicity residues modulo $m$. They fit through $N+C$ for the maximum chosen prime cost $C$. On a density-one set of budgets $U_{N+C}/U_N\to1$ by the same increment argument, simultaneously for all fixed $C$. Thus the upper limiting fraction of $m$th powers is at most $1/(r+1)$, hence zero. This passes to unoriented types. Apply it for $2\le m\le16$ and use the large-exponent tail proved above. With only Lackenby's published constant use $2\le m\le152$ instead. This completes the alternative.

The unresolved distribution question is whether prime Jones units can have **positive upper exponential growth rate**. A subexponential bound would have the consequences above while still permitting infinitely many primes. Neither the Euler product nor the zeta law gives that bound.
