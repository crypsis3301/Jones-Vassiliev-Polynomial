# Independent check of the six-plat and its connected powers

**Accepted.** Starting with the [baseline](../BASELINE.md), [questions](../CONJECTURE.md), [C1](../01/VERDICT.md) and [C2](../02/VERDICT.md), I checked the [witness](adversary.md), ran its [certificate](adversary.py) and independently computed its Jones polynomial and color counts in [verify.py](verify.py). The conclusions below include the application of [powers.md](powers.md) and [threshold.md](threshold.md) to this knot.

## Exact polynomial

The permutation gives bottom labels $1,3,2,5,4,6$. Alternating top and transported bottom pairs traces $1,2,5,6,4,3,1$, one component. Each full twist of strands $+--$ contributes $2(-1-1+1)=-2$ to writhe. The conjugators cancel in writhe and the final two crossings contribute $2$. The diagram thus has 86 crossings and writhe $-18$.

I used $(\sigma_1\sigma_2\sigma_1)^2$ for the full twist by the braid relation and exchanged the two commuting last letters. Over the Laurent ring take the cup vector and cap covector
$$
 c=|01\rangle-A^2|10\rangle,\qquad
 b=-A^{-2}\langle01|+\langle10|.
$$
Their coefficient matrices are inverses, giving the two straightening identities, and $bc=-A^2-A^{-2}$. Hence substituting $cb$ for each $e_i$ evaluates the bracket with one factor of the circle value per component in each smoothing. Start with three cups, apply the braid, close with three caps, multiply by $(-A^3)^{18}$ and divide once by the circle value. Running `python3 -I jones-trial-25/03/verify.py` gives
$$
 V_L(t)=1+t^{-37}(1-t^{30})R(t),
$$
with coefficients of $R$ from degree zero upwards
$$
 (1,-6,17,-29,25,17,-99,186,-219,156,-14,-137,225,-223,159,-84,32,-8,1).
$$
The first six moments $\sum_i i^j R_i$ for $0\le j\le5$ are $0,0,0,0,0,480$. Thus $V_L-1$ starts with $-120(t-1)^6$, and $V_L=1$ at every thirtieth root of unity. This verifies all of C0 using $V''(1)=-6a_2$ and $\det L=|V_L(-1)|$. I also reproduced the two modular evaluations. The span of $V_L$ is 48, so every positive connected power is a nonunit. Bridge number at most three gives F1 and the [120-crossing test](../02/forward-review.md) gives F2 for $L$.

## Fourth cover

Fix $r\in\mathbb F_5^\times$. Lifts of the exponent character $r^\epsilon$ to affine transformations of the line have translation parts satisfying the crossed homomorphism law in the witness. Every restriction to $\ker(\epsilon\bmod4)$ is additive. After setting the translation of $\mu$ to zero, the restriction kills $\mu^4$ and transforms by $r$ under meridian conjugation. Conversely, such a character $\ell$ extends uniquely with this normalization by assigning $h\mu^j$ the map $z\mapsto r^jz+\ell(h)$. The filling relation makes the choice of $j\bmod4$ harmless. Thus the normalized dimensions count exactly the four eigenspaces in the branched cover's first cohomology, since $X^4-1$ splits with simple roots. At $r=1$ the unnormalized maps factor through abelianization. For $r\ne1$ translation conjugacy removes one free parameter.

For an independent enumeration I used disk-oriented meridians throughout. Each cap imposes inverse maps on its two ends. Run through all $5^3$ translations of the first maps on the three top pairs with prescribed slopes $r^{\pm1}$. A positive braid generator sends $(X,Y)$ to $(XYX^{-1},X)$ and a negative one sends it to $(Y,Y^{-1}XY)$. Counting the assignments giving inverse pairs at the bottom yields $5,25,25,5$ for $r=1,2,3,4$. Each count includes one free meridian value. This gives dimensions $0,1,1,0$ and total rank two over $\mathbb F_5$.

## All powers, including the smaller braid threshold

The connected sum sphere lifts to a sphere in the cyclic branched cover, so the ranks of $L^{\#a}$ are $2a$. C0 persists by multiplicativity. The [prime extraction lemma](../../../Detection_6/jones-trial-16/satellite.md#1-a-bounded-number-of-companions-for-a-fixed-pattern) applies to every F1 presentation with nontrivial companion, because wrapping is at least absolute winding. It forces a prime factor of bridge number at least $2(s+1)>3$. All prime factors of the powers come from $L$ and have at most three bridges by bridge additivity minus one. For trivial companion the peripheral quotient vanishes.

Here is a direct check of the universal F2 quantifier for this family. In the [round 2 notation](../02/forward.md) the target $V_L(A^{-4})^a$ has at most $4\cdot48=192$ distinct nonzero roots, regardless of $a$. Ignore trivial blocks. Use the actual distinct eigenvalues of $P$ and clear the Vandermonde determinant $W$ before inserting the target. Pole degrees of $W$ and each cleared coefficient are at most $2DC_0$ by the same sample bounds. For two distinct eigenvalues their ratio is nonconstant, lies in a field of degree at most $m=(d-1)(d-2)$ by adjoining the two roots in order, and has pole degree at least $D/m$ on the splitting curve by pullback.

Above the threshold with multiplier $m$ the surviving eigenvalue terms are linearly independent over the constants by the round 2 Wronskian bound with that pole degree. If at least two survive, adding $W V_L(A^{-4})^a$ makes a minimal dependence of $3\le k\le d$ terms. Normalize by an eigenvalue term. Count the non-end zeros of each of the $k-1$ coefficients and $W$ once, then the target roots and both ends. This gives
$$
 |S|\le D(2kC_0+192+2)\le D(8(k-1)C_0+2),
$$
since $C_0\ge36$ even at width two and $(6k-8)C_0\ge360$. A second eigenvalue term has ratio height at least $|s|D/m-4DC_0$. The round 2 upper bound now contradicts the threshold. If only one term survives, its base is the rational ratio $V_{K_1}/V_{K_0}$, a unit off the ends with value one and derivative zero at one. Hence it is identically one, giving the required determinant at every replacement. As $m\le(d-1)!$, this also verifies the frozen F2.

Thus C2 realizes every nonnegative even rank, with the unknot supplying zero. The comparison gives no counterexample to a rank restriction under the exact Jones identity and settles neither original question.
