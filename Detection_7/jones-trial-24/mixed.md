# A gap in the exponential rate of a quantum weighted sum

This combines the [interval estimate](../jones-trial-21/RESULTS.md#why-a-polynomial-bound-must-control-the-number-of-types), the [winding-zero satellite theorem](../../Detection_6/jones-trial-16/satellite.md#4-winding-zero-gives-an-exponential-rate-at-bounded-genus-and-bridge-number) and the [cyclic cover dichotomy](../jones-trial-23/spectrum.md). The conclusion is a criterion and a necessary condition on any counterexample. We have no upper bound strong enough to deduce detection. No colored Jones detection hypothesis is used.

## A single sequence

Use the same interval of unoriented knot types as in [Trial 16](../../Detection_6/jones-trial-16/interval.md), keeping distinct mirrors. Put $n=256[2(2N+1)]^6$. In the connected sum of $n$ copies of $K$ and $n$ copies of its mirror, sample a half-quantum grading with probability proportional to its total reduced mod-two Khovanov rank. Let $p_n(K)$ be the probability the corresponding Jones coefficient of that sum is nonzero. Set
$$
 y_K=n p_n(K)^2,\qquad w_N(K)=y_K e^{-y_K},\qquad Z_N=\sum_{N<c(K)\le 2N}w_N(K).
$$
The sum over nonunits is $O(e^{-\beta N^2})$ for an absolute $\beta>0$, and each unit in the interval has weight at least $\gamma/N^2$ for an absolute $\gamma>0$ by [Trial 21](../jones-trial-21/RESULTS.md). A unit has $V_K=1$ identically.

Let $b_{r,d}(K)$ be the largest absolute value over all embeddings of the sphere-normalized $SO(3)$ invariant of the $d$-fold cyclic branched cover at prime level $r\ge5$. Choose any integer cutoff $L_N\to\infty$, as slowly as desired, and put
$$
 D_N(K)=\max\left(\{1\}\cup\{b_{r,d}(K)^2:5\le r\le L_N,\ r\text{ prime},\ 1\le d\le L_N\}\right),
 \qquad
 M_N=\sum_{N<c(K)\le 2N} w_N(K)\min\{N^N,D_N(K)\}.
$$
The truncation ensures a total contribution $O(e^{-\beta N^2/2})$ from nonunits without requiring any uniform estimate on quantum invariants at growing levels. Every fixed exponential eventually lies below the truncation. The same proof works on **just the factorial degrees**, or on any increasing finite sets of probes eventually containing each fixed pair $(r,j!)$. One can also omit the truncation and restrict the sum to the exact units. These variants give the same alternatives below.

## Theorem

Precisely one case occurs.

1. Jones detection holds. Then $M_N=O(e^{-\beta N^2/2})$.
2. A nontrivial unit exists, and every unit has $b_{r,d}=1$ at all levels and degrees. Then every unit has all reduced colors one. There are exponentially many prime units, and
   $$
   \sqrt{2}\ \le\ \liminf M_N^{1/N}\ \le\ \limsup M_N^{1/N}\ \le\ 9.855^2.
   $$
3. Some unit has $b_{r,d}\ne1$ for at least one pair. Then $M_N^{1/N}\to\infty$.

In particular **Jones detection is equivalent to $\liminf M_N^{1/N}<\sqrt{2}$**. A finite positive number of prime exceptions forces case 3. No converse from case 3 to finiteness is established. Case 2 does not assume any converse from colors to cover magnitudes.

## Proof

The first case follows from the nonunit bound. In the second case, the [size dichotomy](../jones-trial-23/spectrum.md) gives all colors one, in particular $J_3(K)=1$ for a nontrivial $K$. The [Whitehead argument](../../Detection_5/jones-trial-11/band.md) and [Trial 16, §4](../../Detection_6/jones-trial-16/satellite.md) give at least $2^{X/4-o(X)}$ prime units through $X$ crossings for all large $X$. Briefly the two strands of the untwisted Whitehead pattern involve only colors one and three, so the double has ordinary polynomial one. It is nontrivial and one clasp change unknots it. These two unit values force a winding-zero wrapping-two pattern to give ordinary units for every companion. The exponent comes from inserting pairs of two-bridge knots with opposite writhe. This argument uses the hypothetical example to **produce** unknotting-number-one examples. It does not assume that such examples have been excluded.

Apply this count at $X=2N$. To retain the same exponential rate in the interval, choose a fixed prime unit $P$ and discard it from the list. Keep any prime $Q$ already in the interval. For each remaining $Q$ of cost at most $N$, append copies of $P$ through the first index with $c(Q\#P^{\#m})>N$. The index exists by additivity of Seifert genus and the inequality $2g\le c$. The cost of the first such sum is at most $N+c(P)\le2N$. The resulting types are distinct by prime decomposition, even after forgetting orientation when the original list is chosen up to reversal and mirror. Thus at least $2^{N/2-o(N)}$ units lie in the interval. Each contributes at least $\gamma/N^2$. On units the multiplier is one, so the upper bound follows from $Z_N=o(9.855^{2N})$ in [Trial 21](../jones-trial-21/growth.md) and the nonunit estimate.

In the third case take a fixed witness $K$, of crossing number $a>0$. The [factorial tower theorem](../jones-trial-23/nested.md) and the size dichotomy imply
$$
 \lim_{\substack{r\to\infty\\r\ {\rm prime}}}\lim_{j\to\infty} b_{r,j!}(K)=\infty.
$$
For any constant $C>1$ first choose **one fixed pair** $(r,j!)$ with $b_{r,j!}(K)^2>C^a$. For every sufficiently large $N$ the pair occurs in the sum. Let $m$ be the first index for which $c(K^{\# m})>N$. Again this is possible, $c(K^{\#m})\le N+a\le 2N$, and $m>N/a$ by subadditivity. Branched covers commute with connected sums and the normalized invariants multiply up to a phase of modulus one under all embeddings. Taking powers of a single knot therefore gives exactly
$$
 b_{r,j!}(K^{\#m})^2=b_{r,j!}(K)^{2m}>C^N .
$$
For $N>C$ the truncated factor still exceeds $C^N$. This one knot contributes more than $\gamma C^N/N^2$. The choice of $C$ was arbitrary. This proves the last case without exchanging the order of the limits. In particular if any counterexample has $J_3\ne1$, case 3 holds.

## An equivalent formulation with fixed quantum probes

On the exact units put
$$
 M_N(r,d)=\sum_{\substack{N<c(K)\le2N\\V_K=1}} w_N(K)b_{r,d}(K)^2.
$$
A common finite upper bound for $\liminf_N M_N(r,j!)^{1/N}$ over all fixed $r,j$ is equivalent to the absence of case 3. This follows by the same single-power proof and the bound in case 2. The subsequence may depend on the probe. It is enough to have a common bound on the iterated lower limit, taking $N$ first, then $j$, then $r$, by the displayed iterated divergence in case 3 and the same estimate for each sufficiently large fixed pair.

Consequently a finite upper bound of this kind together with $\liminf_N Z_N^{1/N}<\sqrt{2}$ would prove detection. Uniformity across the probes in the first bound is the difficult issue. Even when assuming no visible counterexample, the known upper bound on the second rate is $9.855^2$, much greater than $\sqrt{2}$. A gain over a polynomial target in the allowed growth of the sum has been paid for by the quantum multiplier. The gap by itself is no proof of either original conjecture.
