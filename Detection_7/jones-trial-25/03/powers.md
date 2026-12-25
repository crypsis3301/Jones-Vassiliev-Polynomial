# Checking every presentation of a connected power

Use [round 2](../02/forward.md) and its [sharpening](../02/forward-review.md). The class [C2](../02/VERDICT.md) has a universal quantifier over all diagrams. Checking the known diagram alone would not suffice.

**Claim.** Every determinant-one knot whose Jones polynomial $V(A^{-4})$ has at most 1,440 **distinct nonzero roots** in the $A$ variable satisfies F2 in every diagram. More precisely, for any pure block with $|s|>B_0$, the polynomial is identical at every replacement exponent $u$. Root multiplicities can be arbitrarily large.

Keep the notation of the proof of round 2. Call the roots of the knot polynomial the target roots. Take $n\ge2$ and $\ell\ge2$, since a trivial block needs no proof. Use only the distinct eigenvalues of $P$, without adjoining the extra $1$ or a target. Let $r\le d-1$ be their number. On the splitting curve clear the Vandermonde denominator $W$ of these $r$ eigenvalues. One has
$$
 W V_{K_u}(A^{-4})=\sum_{j=1}^r a_j\lambda_j^u.
$$
As in round 2, the $a_j$ are regular off the two fibers and of pole degree at most $2DC_0$, here $C_0=6h+qp$ is a number, distinct from the comparison class. The same bound holds for $W$ by its product formula. In particular none of these estimates uses the degree of the target. Discard zero coefficients. At least one coefficient survives by evaluation of the Jones polynomial at one.

If there is just one term, $\lambda=V_{K_1}/V_{K_0}$ lies in $\mathbb C(A)$ and is a unit off $0,\infty$, so is a monomial since $\lambda(1)=1$. Its derivative vanishes at one since both polynomials are knot polynomials. Thus $\lambda=1$.

Suppose at least two terms survive. The functions $a_j\lambda_j^s$ are independent over $\mathbb C$ for $|s|>B_0$ by the minimal-dependence argument of round 2, which applies to any constant coefficients. Hence adjoining $W V_{K_s}(A^{-4})$ gives a minimal dependence with $k\le d$ terms. Normalize by an eigenvalue term, keeping at least one other eigenvalue term. That other ratio has height at least $|s|-4DC_0$. As before the Wronskian yields an upper bound $b(|S|+2G-2)$ for this height, where $b=\binom{k-1}2$. Here $S$ is the combined zero and pole support, and $G$ is the genus of the splitting curve.

For $n\ge3$, the only extra support over the earlier estimate comes from at most $1,440D$ points over the target roots. Writing $b_*=\binom{d-1}2$ gives
$$
 |s|\le D\left(4C_0+b_*\left[8(d-1)C_0+2+4qp+1440\right]\right).
$$
But $D\le(d-2)!$ since one eigenvalue is rational by the through-strand quotient. As $d\ge6$ and $C_0\ge15\cdot12=180$, even $8(d-1)C_0$ is at least 7,200. The bound is at most the original $B_0$, a contradiction.

At width two both eigenvalues are rational and $D=1,G=0,k=3,b=1$. The two coefficients use samples at $u=0,1$, with exponents in $[-(6h+p),6h+p]$, and $W$ has exponents in $[-p,p]$. Thus their combined supports of nonzero roots cost at most $4(6h+p)+2p$. Including the two ends and the target roots costs at most $24h+6p+1442$ points. The height of the coefficient ratio is at most $12h+2p$, by the common interval. It follows that
$$
 |s|\le36h+8p+1442 < 240h+144p+4=B_0
$$
for $p=6\ell\ge12$. Again there cannot be two surviving terms. This proves the claim.

## Consequence for the experiment

Let $L$ be any knot in the [original comparison class](../BASELINE.md) admitting a diagram of at most 120 crossings and with bridge number at most three. Then **all connected powers** of $L$ belong to C2. The original tests persist by multiplicativity and Taylor expansion. For F1, if $L^{\#m}=P(J^{\#s})$ at the windings in F1 with $J$ nontrivial, the [prime extraction lemma](../../../Detection_6/jones-trial-16/satellite.md#1-a-bounded-number-of-companions-for-a-fixed-pattern) gives a prime factor with bridge number at least $2(s+1)$. This is impossible since the prime factors of $L$ have bridge number at most three by bridge additivity minus one. If $J$ is trivial the required peripheral quotients vanish. For F2, the radius in $A$ of $V_L(A^{-4})$ is at most $6\cdot120=720$ by the bracket bound. Raising this polynomial to an arbitrary power adds no distinct nonzero root. The claim applies.

Consequently a single such knot with fourth-cover mod-five rank two would realize every positive even rank in C2 by taking powers, since cyclic branched covers respect connected sums. This would be an obstruction to the sufficiency of C2. It would say nothing about the rank of an actual Jones unit.
