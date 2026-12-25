# Third decision

**Zero verified forward progress on the [third question](QUESTION.md).** The comparison remains [C2](../02/VERDICT.md). The two accepted restrictions leave every possible value of the chosen rank. For $r(K)=\dim_{\mathbb F_5}H_1(\Sigma_4(K);\mathbb F_5)$ we have
$$
r(\mathrm{C2})=r(\mathrm{C1})=r(\mathrm{C0})=2\mathbb Z_{\ge 0}.
$$

## Proof

1. For determinant one, the square of the fourth-cover deck generator acts by $-1$ on the 5-primary group. The linking form pairs the two primitive eigenspaces perfectly. The [first round](../01/adversary.md) and its [review](../01/adversary-review.md) give evenness. The unknot realizes zero.
2. The [explicit six-plat](adversary.md) has an 86-crossing diagram, bridge number at most three, determinant one and the [frozen tests](../BASELINE.md). Its unbased color counts for multipliers $1,2,3,4$ are $5,25,25,5$. Fixing the meridian removes a factor of five, leaving dimensions $0,1,1,0$. The [independent calculation](verify.py) and [review](adversary-review.md) also give
   $$V_L(t)=1-120(t-1)^6+O((t-1)^7).$$
   Every positive connected power is therefore a nonunit.
3. The cover of a connected sum splits as a connected sum, so $r(L^{\#a})=2a$. The baseline tests persist under sums. A violation of [F1](../01/VERDICT.md) would force a prime factor of bridge number greater than three. The [proof for all presentations](powers.md) also proves F2 whenever a determinant-one knot has at most 1,440 distinct nonzero roots of $V_K(A^{-4})$. The calculation gives exponents of $V_L(t)$ from $-37$ to $11$. Hence there are at most $4(11+37)=192$ such roots for every positive power. This proves membership in C2 for every $a$. See the [independent review of both arguments](powers-review.md).

The [improved braid bound](threshold.md) replaces the factorial multiplier in round 2 by $N(N-1)$ for $N$ the Catalan number at width at least two. The above family passes even this stronger restriction. We keep the original threshold for scoring. No new genuine C2 witness failing the sharper test was established.

## Limits of other tests

* A [span argument](forward.md) and [its review](forward-review.md) show that a bounded-degree polynomial in Jones coefficients vanishing on all sufficiently large-rank C0 knots also vanishes at the unknot. The proof produces linear combinations, with no inference of a single exact unit.
* The [finite-precision construction](synthesis.md) and [review](synthesis-review.md) concern rank two in C1 with arbitrarily prescribed finite testing depth. No membership in C2 at arbitrary depth is asserted. The [short example](optional.md) is separate from that general claim.

**First unsupported inference.** The implication from exact equality to the tests goes only one way. A restriction on rank for exact units would need information beyond these tests. In particular no inequality for exact units follows from the survival of comparison knots. Neither [original question](../CONJECTURE.md) is resolved.
