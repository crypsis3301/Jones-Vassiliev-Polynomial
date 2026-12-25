# Strategic assessment of Trial 23

Against [Trial 22](../jones-trial-22/RESULTS.md) at the [recorded baseline](STATE.json), the useful change is the quantifier on the new test. For a single fixed nontrivial knot, uniformly bounded subsequential values on one cofinally divisible tower at infinitely many prime levels would imply infinitely many prime Jones units by [nested](nested.md) and [spectrum](spectrum.md). The starting depth may depend on the level. Conversely finite nonzero prime count forces divergence uniformly over nontrivial units. [Rigidity](rigidity.md) recovers all squared colors from a full tail at each level and supplies a separate small-rank criterion. None gives the needed upper bound from ordinary unity. Even obtaining all colors one for a hypothetical exception would still leave detection open. Neither original question is resolved.

## Test at increasing prime-power precision

The [formal example](formal.md) survives a stronger compatibility than its displayed characteristic-$p$ test. For every prime $p$, every $d,n,a\ge1$, simultaneously in the integral Laurent ring,
$$
 F_{dp^a,np^a}(t)\equiv F_{dp^{a-1},np^{a-1}}(t^p)\pmod {p^a}.
$$
Indeed the weights agree exactly by substitution. For each eigenvalue put $u=c_j(t)^d$. Then $u^p\equiv u(t^p)\pmod p$, and taking a $p$th power increases positive congruence precision by at least one by the binomial theorem, including for two. Iterating $a-1$ times proves the claim. Substitution at any primitive root preserves it. For a level dividing $2p^a\pm1$, $n=2$ gives the unmarked left side, but the right side retains earlier marked data. In the model the earlier data cannot in general be replaced by one modulo $p^a$. For example $p=a=2$, $d=1$ and $r=7$ give
$$
 B_4-1\equiv 2+2t^3\ne0\pmod{4,\Phi_7(t)}.
$$
I checked this by multiplying $c_j^4 P_j(Q_1)$ by cyclic convolution of length seven modulo four, summing, then subtracting the coefficient of $t^6$ from every entry to reduce by $\Phi_7$. The six remaining coefficients in ascending order were $(2,0,0,2,0,0)$.

Thus adjoining these compatibilities still allows both the vacuum and the formal system with nontrivial third color and divergent factorial values. This rules out that inference from these identities alone. Whether a knot realizes the example remains open here.

## Decisions

Retire attempts to deduce boundedness solely by lifting these trace congruences. [Quantum](quantum.md) also obstructs universal finite polynomial identities of the stated kind on actual knots, while [maps](maps.md) propagates a determinant consequence with no bridge to auxiliary cover homology from ordinary unity. Neither obstruction addresses every implication specific to the value one.

A prospect for distinguishing genuine towers is to test eventual dependence on degree of connected perturbative coefficients via the [Garoufalidis–Kricker lift, Theorem 1](https://arxiv.org/pdf/math/0107220#page=2). In the bounded-rank case with finite $H_r$ along the same primes, rank bounds the number of distinct eigenvalues and hence their field degrees. The common multiplier $N$ of [spectrum, §2](spectrum.md) still exists. Its §3 argument gives polynomial dependence on $h$ of each Taylor coefficient of the squared Habiro invariant of $Y_{Nh}$ by vanishing finite differences modulo infinitely many primes. Here Alexander unity follows from rigidity. This was the question left for the final check of the round.


**Follow-up.** The [lift calculation](lift.md) and [combined theorem](joint.md) resolve the first part. The [independent lift review](lift-review.md) and [joint review](joint-review.md) verify the sufficient Laurent bound and check the stronger cancellation. A bound on the rank and subexponential growth on the same infinite set of levels imply all colors equal one. The implication from ordinary unity to either spectral hypothesis remains open.
