# Independent check of connected powers and the braid bound

**Accepted.** I reconstructed [powers.md](powers.md) and [threshold.md](threshold.md) (SHA-256 prefixes `af0e5534be72e956` and `e959c438602e6745`) from [round 2](../02/forward.md) and its [review](../02/forward-review.md). I used the [frozen baseline](../BASELINE.md) and the stated [F1](../01/VERDICT.md) and [F2](../02/VERDICT.md). The stronger threshold below is a separate estimate. The comparison remains C2.

## Height on the splitting curve

Write $N=d-1$, $m=N(N-1)$, $C=\max(6h,R)+qp$ and
$$
 B'_R=m\left(4C+\binom{N}{2}(8NC+2+4qp)\right).
$$
For width $n\ge2$, $B'_R$ suffices for the entire fixed-target implication of round 2. Indeed the normalized braid has characteristic polynomial of degree $N$. A pair of distinct eigenvalues generates a field of degree at most $N(N-1)$ over $\mathbb C(A)$, since after the first adjunction we can divide out one linear factor even if it was repeated. Adjoining the extra constant base $1$ requires no extension. All eigenvalues are units away from the ends and equal one above $A=1$ by purity, so the ratio of any distinct bases is nonconstant. On the smooth curve of the pair field this ratio has a pole. Pullback to the splitting curve $X$ of degree $D$ over the line counts that pole with total multiplicity at least $D/m$.

For clarity, round 2 gives the following inputs. The distinct-root discriminant has at most $4qp$ zeros away from the ends, giving $2G-2\le4Dqp$. Clearing the Vandermonde determinant in the samples at indices $0$ through $r-1$ costs at most $p\sum_{j<r}j\le qp$ at each end in base orders, plus $\max(6h,R)$ for the replacement column. Thus each cleared coefficient is regular off the ends with pole degree at most $2DC$. This also works for the samples with no target subtracted, with $R=0$.

In a minimal constant dependence among $k$ nonzero terms, divide by one term, obtaining functions $f_j$ including $1$. The Wronskians omitting one function are nonzero and proportional by minimality in characteristic zero. As differentials of weight $b=\binom{k-1}{2}$, they have degree $b(2G-2)$. At each point omit a member of least order. Differentiation costs at most $b$ in total at points of the zero and pole union $S$ and costs nothing off it. Summing gives
$$
 H(f_i)\le \sum_v -\min_j\operatorname{ord}_v f_j
 \le b(|S|+2G-2).
$$
For two distinct bases in this relation, using one for the denominator, the corresponding ratio has height at least $|s|D/m-4DC$. This follows by subadditivity applied to recover the powered base ratio from $f_i$. For ordinary eigenvalue terms and the grouped fixed-target expansion, each coefficient ratio contributes at most $8DC$ points to $S$ and the ends contribute at most $2D$. Hence
$$
 |s|/m\le 4C+b(8(k-1)C+2+4qp).
$$
This includes $k=2$ and either sign of $s$. Since $k\le d$, a successful index beyond $B'_R$ forces all grouped coefficients to vanish. The same reasoning excludes *any* constant dependence of surviving eigenvalue terms beyond $B'_0$ when the expansion uses no target.

## Counting roots with no multiplicity cost

Let $V_u=V_{K_u}(A^{-4})$. Suppose $V_s$ has at most 1,440 distinct roots in $\mathbb C^\times$ and $|s|>B'_0$. A trivial braid, including width one, already gives constant $V_u$. Otherwise $\ell\ge2$ by purity. Use $C=6h+qp$ and clear the Vandermonde $W$ for the actual distinct eigenvalues alone, so $WV_u=\sum a_i\lambda_i^u$. The product formula gives $H(W)\le2DC$ and no poles off the ends. Since $V_0(1)=1$, some term survives. With one term, $\lambda=V_1/V_0$ is rational and a unit off the ends, hence $A^j$ by its value at one. Both Jones derivatives at one vanish, so $j=0$ and all $V_u$ agree.

With at least two terms the independence just proved makes the relation obtained by adjoining $WV_s$ minimal, since its expression uses every surviving term with nonzero coefficient. Choose an eigenvalue term for the denominator and a second eigenvalue term for the height lower bound. The target occurs only in the support estimate. Even if $V_s$ has large pole orders at the ends, those fibers contribute at most $2D$ points. Off them the $k-1$ surviving coefficients and $W$ each have at most $2DC$ zeros, and the preimages of the target roots contribute at most $1440D$ more. Thus
$$
 |S|\le D(2kC+1440+2).
$$
For $n\ge3$, $d\ge6$, $C\ge15\cdot12=180$ and $k\ge3$, so $(6k-8)C\ge1800$. This gives $|S|\le D(8(k-1)C+2)$ and the same contradiction as for $B'_0$ above. The original factorial estimate in powers.md also works, since the quotient killing turnbacks gives a rational eigenvalue and $D\le(d-2)!$. Already $8(d-1)C\ge7200$ absorbs the extra 1,440 with the factor $d-1$ available.

At width two the two channels have monomial eigenvalues $x,y$, so $D=1$, $G=0$, $k=3$, $b=1$. Up to a common sign the coefficients are $V_1-yV_0$ and $xV_0-V_1$, both of radius $a=6h+p$. Multiplying both by $A^a$ gives polynomials of degrees at most $2a$, so their ratio has height at most $2a$, including the ends. Their nonzero roots together cost at most $4a$, and $W=x-y$ costs at most $2p$. Therefore
$$
 |s|\le 2a+|S|-2\le6a+2p+1440=36h+8p+1440.
$$
Here $B'_0=B_0=240h+144p+4$, larger by at least $136\cdot12-1436=196$. This verifies the slightly looser bound in powers.md as well. The multiple-term case is impossible, including when there are no nonzero target roots. Determinant one is needed only to conclude F2 from the polynomial equality.

## Passing all comparison tests

If $L$ belongs to C0, has bridge number at most three and admits a diagram with at most 120 crossings, every positive connected power belongs to C2. Jones and Conway multiplicativity preserve the frozen conditions, with $a_2$ additive. Every prime factor of the power has bridge number at most three by uniqueness of prime decomposition and bridge additivity minus one. A presentation in F1 with nontrivial repeated companion $J^{\#s}$ would give, by [prime extraction](../../../Detection_6/jones-trial-16/satellite.md#1-a-bounded-number-of-companions-for-a-fixed-pattern), a prime factor with bridge number at least $2b(J^{\#s})\ge2(s+1)>3$, since wrapping dominates absolute winding. For the unknot companion the lifted exterior is a solid torus and its boundary surjects on first homology.

The bracket bound gives radius at most $720$ in $A$ for $L$, so clearing negative powers gives at most $1440$ distinct nonzero roots. Raising the polynomial to any positive power preserves this set, proving F2 in every presentation since $B'_0\le B_0$. A rank-two seed therefore realizes all positive even ranks by connected sum, as the separating sphere branched at two points lifts to a sphere. The unknot gives zero. The [seed calculation](adversary.md) requires its own review. This establishes a limitation on the comparison tests. It gives no rank obstruction for an exact Jones unit and leaves both [original questions](../CONJECTURE.md) open.
