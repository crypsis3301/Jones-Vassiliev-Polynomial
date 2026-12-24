# Trial 16 — how many prime exceptions can an interval contain?

**Status.** The original targets remain open. We have not proved that the ordinary Jones polynomial detects the unknot, that there is at most one oriented nontrivial prime with polynomial one, or that there are only finitely many.

All knots here are classical knots in the three-sphere. Let $q$ count oriented nontrivial prime units, where a unit has $V_K(t)=1$. Let $A(x)$ count those primes through crossing number $x$. For each $K$ let $p_n(K)$ be the fraction of a homogeneous basis of reduced mod-two Khovanov homology of the connected sum of $n$ copies of $K$ and $n$ copies of its mirror whose half-quantum row has nonzero Jones coefficient for that same connected sum. The interval sum uses **all unoriented knot types**, with distinct mirrors counted separately.

```math
 n=256[2(2N+1)]^6,\qquad
 y_K=n p_n(K)^2,\qquad
 Z_N=\sum_{N<c(K)\le2N}y_K e^{-y_K}.
```

## A ratio that distinguishes the three targets

The [weighted dilation theorem](dilation.md) uses a single statistic that avoids division by a tiny probability. Put $D_N=1+N Z_N$. For each fixed real $\lambda>1$,
```math
          \frac{D_{\lfloor\lambda N\rfloor}}{D_N}\longrightarrow\lambda^q .
```
Here the limit is infinite if there are infinitely many prime units. In particular, put $R_N=(1+2N Z_{2N})/(1+N Z_N)$.

| Conclusion | Equivalent condition |
|---|---|
| Detection | $\liminf R_N<2$ |
| At most one oriented exceptional prime | $\liminf R_N<4$ |
| Finitely many oriented exceptional primes | $\liminf R_N<\infty$ |

The unscaled sum itself satisfies $\liminf Z_{2N}/Z_N=0$ under detection. With one or more prime units the ordinary limit is $2^{q-1}$, interpreted as infinite when $q=\infty$.

The essential step is the infinite case. Growth faster than every fixed power would allow long intervals of slow growth. For units containing one fixed prime factor, Fourier inversion controls the weight above and below by constant multiples of reciprocal row variance, even if the other factors vary freely. Dilating boxes of prime multiplicities increases their volume by a factor exponential in the number of chosen prime directions while increasing variance by only a fixed factor. The argument also handles inputs containing none of the selected primes. It does not establish an upper bound for the ratio.

## Absolute bounds

The [interval proof](interval.md) gives three exact targets. Each limit or estimate in the right column is needed along just one unbounded sequence.

| Conclusion | Equivalent estimate |
|---|---|
| Detection | $Z_N\to0$ |
| At most one oriented exceptional prime | $Z_N=o(N)$ |
| Finitely many oriented exceptional primes | $Z_N=O(N^D)$ for some fixed finite $D$ |

For $q=1$ the limit is $G_P^2\log(2)/(4\pi\sigma_P^2)$, where $G_P$ is the lattice step of the occupied rows of the sole prime $P$ and $\sigma_P^2$ their variance under rank sampling. For finite $q\ge2$ the sum is asymptotic to a positive constant times $N^{q-1}$. Infinite $q$ forces growth faster than every fixed power.

**A finite estimate.** At every $1\le x\le N$ with $d=A(x)>0$ and $k=\lfloor N/x\rfloor$,
```math
             \binom{k+d-1}{d-1}\le4096\,x^2 Z_N .
```
Take one of the primes as a direction. For each multiset of at most $k$ of the other primes, follow its connected sums with copies of that prime. The first $k$ steps after its last visit below or at $N$ fall inside the interval. [Lackenby's theorem](https://arxiv.org/pdf/0805.4706#page=1) bounds the variance of their rows in terms of $Nx$. Fourier inversion then supplies a uniform lower bound on each contribution. No assumption about additive minimal crossing number is needed.

For every real $d>0$ the [same proof and the product over prime factors](interval.md#3-polynomial-prime-counts-and-stretched-exponential-interval-counts) give
```math
 A(x)=O(x^d)\quad\Longleftrightarrow\quad
 \log(1+Z_N)=O(N^{d/(1+d)}).
```
This also holds with little o on both sides, with bounds at all large budgets. In particular infinitely many prime exceptions at one bounded diagram genus force at least $\exp(c\sqrt N)$ growth of $Z_N$ by the earlier affine-grid theorem. Ordinary genus and diagram genus play different roles here.

**What the upper bound reaches.** The [diagram count](cost.md) proves convergence of the sum of $10.1^{-c(K)}$ over all oriented units. It follows that $A(N)=o(10.1^N)$ and $Z_N=o(10.1^{2N})$ by the unit type bound, $y e^{-y}\le1$, and the nonunit estimate of Trial 15. This is still exponential. The counting method overcounts badly when choices in large polyhedral templates are independent. Section 6 explains its base-10 lower limit as a method. The [sparse formal example](sparse.md) tests the other extreme. Even bounds allowing an arbitrarily slowly diverging exponent of $N$ cannot exclude infinitely many formal prime generators using the indicated numerical properties alone.

## Consequences of a finite prime set

* [All units at once](prime.md). Suppose $0<q<\infty$. Ordinary Jones polynomials after any $b$ distinct sufficiently large windings, with any one satellite pattern per winding, test equality of all reduced colored Jones polynomials on the entire unit monoid for some $1\le b\le q$. The cutoff can depend on the finite set. The fixed-companion leading polynomial was already used in [Detection 1](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/ab17fb76c90e6d98f90120aca6980a79e43abd7a/Detection_1/JVP_unity_extensions.tex#L110-L140).
* **If there is exactly one oriented exceptional prime**, then for every fixed coprime cable slope $(m,p)$ with $m\ge2$, the ordinary Jones polynomials of the cables of all units are pairwise distinct. In this case each unit is an amphicheiral power of the same prime. Comparing a cable equation to its reciprocal separates the two adjacent colors. A collision would force both colors to be one, producing infinitely many prime cables. [Proof](prime.md#what-exactly-one-prime-would-imply-for-every-cable).
* [Proper satellites](satellite.md). Under finiteness a prime exception of maximal bridge number has no unit satellite of geometric wrapping at least two. Conversely, if any nontrivial unit exists and one fixed such pattern preserves units, then the number of prime units grows at least as fast as $\exp(cN/(r^2)^{\log^*N})$, where $r$ is the geometric wrapping. A winding-zero pattern that gives units for all companions forces exponentially many primes. The precise sufficient conditions on twist parameters and the companion-power tests are in Sections 3–5.

None of the arguments establishes that a unit has a second unit twist parameter or a proper unit satellite. Ordinary Jones unity alone supplies just one color. Treating that as control of the other colors would be circular.

## Proof checks and provenance

The common starting point was the Jones repository at [ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76c90e6d98f90120aca6980a79e43abd7a) and the [Trial 15 source](../jones-visibility.tex), SHA-256 475f6143f9f11c9ecacc3c7307164a69b9dc07090e100211beac048d1a9bfb1e.

| Argument | Independent model review |
|---|---|
| Weighted dilation, including infinitely many primes | [Fourier estimate and counting argument](dilation-review.md) |
| Interval estimate and singleton cables | [Reconstruction and sharper constant](interval-review.md) |
| Diagram count | [Projection hierarchy, exclusions and arithmetic](cost-review.md) |
| Colored Jones arguments | [Review and corrected fourth-order calculation](prime-review.md) |
| Satellite growth | [Topology and growth checks](satellite-review.md) |

The sparse-model verification checked the quantifiers, multiplicities, row variance and negligible contribution of the formal nonunits. Each divergent exponent has its own model. Neither actual knots nor satellite relations are asserted in that construction.

The initial fourth-order formula in the cable analysis was incorrect. The corrected expression is in [the main argument](prime.md). The correction vanishes in the congruence used, so both divisibilities survive. The [check program](check.py) verifies the corrected polynomial identity at 594 rational interpolation points, the interval constant and both counting margins. Run `python3 -IB jones-trial-16/check.py` from the `Detection_6` directory. The checks do not replace proofs. These are research notes with independent model reviews, without external peer review or formal proof verification.
