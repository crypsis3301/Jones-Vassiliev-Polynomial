# Independent review of the global alternative

Starting revision ab17fb76. I checked [global.md](global.md) against [transfer.md](transfer.md), [matching.md](matching.md), the twist normalization in [Trial 18](../jones-trial-18/skein.md), and the two external theorems cited below. The target **F** is finite rational prime support of $a(P)=|\mathrm{Hom}(\pi_1Y_2(P),A_5)|$ over all nontrivial prime classical knots with normalized ordinary $V_P=1$.

**Verdict.** Both implications and the conjunction in the global alternative hold. I found no required correction. The quantitative constant can be strengthened to $36^{-18}$ with natural logarithms. Neither the existence of a witness nor a bound on the remaining units follows.

## Independence from F

For a two-string witness, the bracket calculation at two distinct even indices forces the vertical coefficient to vanish and the corrected horizontal coefficient to be one. Thus insertion, reflection and repetition preserve exact unity in the constructions used. The determinant argument gives $Q_l(1)>0$ before any support assumption. A unit count is $1$ modulo $60$ because each nontrivial map surjects onto $A_5$ and has trivial stabilizer under conjugation.

If a color changes and $H_1=G$, take $p=2$ in the transfer calculation. The top coefficient of the sum is $3/4$, $15/2$, $15/4$, or the sum of the first with one of the others. Each has negative 2-adic valuation. If $H_1=1$, take an order $p$ with a nontrivial row. That row contributes an eventually positive term of leading coefficient $N_p/h$. When it dominates or ties, the total leading coefficient has negative $p$-adic valuation. When it is smaller, the first row is a single exponential and the second cannot disappear. In the valuation cases, a single exponential would give zero valuation of its base by comparing consecutive counts, then zero valuation of its coefficient. This excludes a single exponential independently of **F**. With preserved colors but unequal counts, right translation and the colored connected sums give access to some $D_l\ne D_1$, and both bases have positive weight. The number of copies needed to reach $l$ is fixed before varying $n$.

Conversely, absence of witnesses gives two-string preservation directly. If a nonconstant colored unit exists, absence also gives constant extension multiplicity for every eligible two-string tangle. These are the only consequences of **F** used in the matching proof. The connectors require only the colored unit. The reflection and connector construction would transfer a paired-end violation to a two-string violation. After preservation, the joined path gives $D(x,\ldots,x,y)=d$, and the induction on one fewer wire gives the first and second moments for the same nonnegative weights $w_x(y)$. Their centered second moment vanishes. Accessibility for every chosen $x,y$ then gives $D=d$ everywhere. If no nonconstant colored unit exists, all counts are one and there is no need to invoke the matching theorem.

## Six bases suffice

Use the notation of the transfer proof. In case 2, $D_l$ depends only on the order of $l$ by conjugation in $S_5$, so there are at most four bases. In case 1 with $H_1=1$, the first row contributes one base and the other row at most five by the size of the centralizer.

In the remaining case $H_1=G$, use $p=2$, hence $m=15$. The first contribution sums $R_1^n$ over all elements except involutions. Convolution by $R_1$ preserves the four-dimensional space of functions invariant under conjugation by $S_5$, and the initial mass at the identity lies there. One dimension can be removed. In fact put

```math
\chi(g)=|\mathrm{Fix}(g)|-1.
```

This is the trace on the sum-zero subspace of the five-letter permutation representation. The matrix $\sum_g R_1(g)P_g$ commutes with every permutation matrix, so it has constant diagonal and constant off-diagonal and acts by a scalar on that subspace. Since $R_1(g^{-1})=R_1(g)$, taking traces after multiplication by $P_x$ shows $R_1*\chi$ is a scalar times $\chi$. The functional summing over the complement of the involutions kills this eigenvector, as $4+20-24=0$. Self-adjointness therefore leaves at most three contributing modes, even for a repeated eigenvalue.

For the other contribution all involutions give equal summands. The stabilizer of one involution $l$ in $S_5$ has three orbits on its four-group centralizer in $A_5$, namely $\{1\}$, $\{l\}$ and the remaining two elements. Convolution by $R_l$ preserves the invariant subspace of dimension three and starts at the identity mass. Thus this contribution also has at most three modes. The operators are positive semidefinite and zero modes vanish for $n\ge1$, giving $2\le s\le6$ after grouping.

## Rate and passage to primes

I checked [Evertse, Schlickewei and Schmidt, Theorem 1.1](https://arxiv.org/pdf/math/0409604#page=2) and [Lackenby, Theorem 1.1](https://arxiv.org/pdf/0805.4706#page=1). In $(\mathbb C^\times)^s$, the tuple of bases supplies just one generator beyond the diagonal group of the first $N$ counts. Coefficients belong to the linear equation. Coordinate ratios separate the indices, and the eventually dominant term in each nonempty subsum leaves only a fixed finite exceptional set of size $L$. Hence for $N>L$,

```math
R_N\ge (6s)^{-3s}\log(N-L)-2.
```

For a fixed witness the diagrams cost at most $Cn$. The sum of crossing numbers of prime summands is at most $152Cn$. Each summand is a unit by Jones multiplicativity, span, value and derivative at one. The counts multiply, so $r(152CN)\ge R_N$. With $N=\lfloor X/(152C)\rfloor$, the quotient $\log(N-L)/\log X$ tends to one. This proves the claimed bound and the improvement $36^{-18}$. Removing finitely many valuation coordinates costs at most their number in rank. Finite support and bounded rank are equivalent since a finite basis of the rational span of valuation vectors has finite total support.

## Descent

For $0<r<c$ the cutting circle meets the knot. Adding an inverse collar creates no closed internal components. The coefficient of the unique matching divides the closed bracket in $\mathbb Z[A^{\pm1}]$ after restoring the collar, hence is a signed monomial. At $A=1$ switching crossings preserves the bracket. Closing by a copy of the matching gives absolute value $2^{k-1}$, forcing $k$ circles. Each circle uses at least one exterior arc, hence exactly one, proving agreement of pairings.

Reconnecting consecutive exterior leads on distinct circles gives a planar closing matching $X$ producing one circle with $H$. Thus both smaller diagrams are knots. The signed monomial identity and Jones normalization make both units. With the base on the exterior, gluing sums extension counts over boundary tuples. The multiplier for $T'$ is $a(T'\cup X)$ because $H\cup X$ is the unknot. The inverse collars cancel, giving the claimed product. Both $r+b$ and $c-r+b$ are strictly below $c$, even after replacing the children by their minimal diagrams. Induction can start with a minimal diagram of the original knot. Any divisor prime must persist in one child, contradicting minimality among all units carrying it. No primeness of a minimizer is needed.

The conjunction with zero lower logarithmic rate is equivalent in the stated sense because zero rate excludes witnesses while **F** gives bounded rank. The disk test still leaves the finite-support question on the surviving diagrams open.
