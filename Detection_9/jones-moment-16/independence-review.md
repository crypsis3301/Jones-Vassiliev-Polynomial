# Independent check of multiplicative independence

**Verdict.** Parts 1 and 2 of [three-strands.md](three-strands.md) hold with their stated quantifiers, for every fixed disk on every oriented Jones unit in the three-sphere. On a mixed disk the alternative that all indices give units is essential to the formulation. On a coherent disk the possible nonzero reciprocal index must be odd. The proof below checks the mechanism and sharpens the common factor statement. I reviewed the proposed argument against [the frozen target](target.md), [selection criteria](selection.md), [Note 13](../jones-moment-13/levels.tex#L925) and [Note 11](../jones-moment-11/geometry.md), then compared with the written version. This review addresses the polynomial and summand claims.

## Reconstruction

Write $x=t^3$, $y=x^n$, $P_n=V_{K_n}$ and $F^*(t)=F(t^{-1})$. For a mixed disk the normalized twist acts by $1,x^{-1}$ as in Note 13. Indeed the matrix there cubes to $A^{-12}I$, so the normalized mixed twist acts trivially on each turnback generator. On the quotient only the all-through term remains. Changing the writhe increment from $-2$ to $6$ multiplies each eigenvalue by $A^{-24}=x^2$. This agrees with the exponents of Note 11, §2. The braid is pure, so these powers have knot closures against the same exterior for every integer $n$. Using $P_0=1$ makes the two weights sum to one. Thus
$$
 P_n=1+(y^{-1}-1)b\quad\text{(mixed)},\qquad
 P_n=y^2(1-b)+yb\quad\text{(coherent)}.
$$
In either case $b$ is integral Laurent by division at $n=1$, since $t^3-1$ has simple roots and every knot polynomial equals one at them. The identity at index zero is used as a Laurent polynomial identity. At an arbitrary starting knot the sum of the weights can itself carry persistent factors.

For the necessary special values see [the knot evaluations (3)–(8)](https://da.lib.kobe-u.ac.jp/da/kernel/0100498237/0100498237.pdf#page=4) and [Lickorish and Millett, Theorem 3](https://web.math.ucsb.edu/~millett/Papers/1986Millett6LickorishCommMathHelv.pdf#page=10). In either case $P_2(i)=1-2b(i)$ is real, so $b(i)$ is real. Then the imaginary part of $P_1(i)$ is $\pm b(i)$, forcing $b(i)=0$. Hence $P_n(i)=1$ for mixed disks and $(-1)^n$ for coherent disks.

For $\zeta=e^{\pi i/3}$ and any knot polynomial $P$, set $d=|P(-1)|$ and $r=\dim H_1(\Sigma_2;\mathbb F_3)$. Then $|P(\zeta)|^2=3^r\mid d$. Thus equality $P(-1)=P(\zeta)$ would give $d^2\mid d$ and $d=1$. Indeed $P(-1)\equiv1\bmod4$ since $(t-1)^2\mid P-1$, so $d$ is positive. In this case $P(-1)=1$ and $(t-1)^2(t+1)\mid P-1$. At $i$ its norm is $8$, which cannot divide $4$, the norm of $-2$. Therefore $P(i)=1$.

In the coherent case $P_1(i)=-1$, while at both $-1$ and $\zeta$ the expression for $P_1$ is $1-2b$. It follows that $b(-1)\ne b(\zeta)$. This rules out $b\in\mathbb Q(t^3)$, since a reduced rational function of $x$ with a pole at $-1$ would still have a pole after the substitution. For $n\ne0$, $P_n=1$ would force $b=1+y^{-1}$, impossible.

With $B=b-1$, direct subtraction gives
$$
 P_n-P_n^*=\frac{y-1}{y^2}(y^2+y-y^3B-B^*).
$$
For two distinct nonzero reciprocal indices, subtracting the resulting identities expresses $B$ as a rational function of $x$, since the two coefficients of $B$ differ. This contradicts the previous paragraph. Moreover, for even nonzero $n$ the identity $y^3B+B^*=y^2+y$ at $-1$ and $\zeta$ forces $B(-1)=\Re B(\zeta)=1$. Thus $P_1(-1)=-3$ and $\Re P_1(\zeta)=-3$, incompatible with $|P_1(\zeta)|^2\mid3$. For a mixed disk $b=0$ gives all units. Otherwise every nonzero index differs from one and reciprocity reduces to $b^*=-x^{-n}b$, possible at most once.

## Common factors and prime summands

For a mixed disk take $(Q_n,c,\epsilon)=(P_n,b,-1)$ and for a coherent disk take $(Q_n,c,\epsilon)=(x^{-n}P_n,1-b,1)$. Then $Q_n=1+c(x^{\epsilon n}-1)$ and $c$ is coprime to $Q_n$. Subtraction in the integral Laurent ring gives, up to units, for $n\ne m$,
$$
 \gcd(P_n,P_m)=\gcd(P_n,t^{3|n-m|}-1).
$$
In particular common factors are **squarefree** products of cyclotomic polynomials up to units. For a nonconstant knot polynomial $F\mid P_n$, divisibility $F\mid P_m$ at a different index is possible precisely when $F$ has that form. In this case it holds exactly when every order $d$ of a factor $\Phi_d\mid F$ divides $3(m-n)$. For example, all factors repeat as divisors along a common arithmetic progression if $F$ is squarefree cyclotomic. This criterion concerns polynomial divisibility alone.

Every knot polynomial is primitive by its value at one. A product of cyclotomics times a Laurent unit is reciprocal under the knot normalizations, since $t-1$ is absent, the value at one fixes the sign and the derivative there kills any residual shift. Thus each nonreciprocal $P_n$ has a noncyclotomic irreducible divisor unique to its index. In any finite multiplicative relation taking its valuation kills the exponent of that index. The at most one remaining polynomial is nonconstant by the unit exclusions and the knot normalizations, so its exponent also vanishes.

If $P_n$ is nonreciprocal some prime summand has nonreciprocal polynomial by connected sum multiplicativity. Every such summand is absent at every other index, including up to orientation reversal. This does not assert absence of its mirror. If the exceptional reciprocal polynomial has a noncyclotomic divisor, a prime summand carrying that divisor is likewise unique, though it may be reciprocal. If every divisor is cyclotomic, any summand whose polynomial has a repeated irreducible factor is still unique by the gcd formula. A repeated factor of the whole product might instead be distributed among several summands. For a summand with squarefree cyclotomic polynomial the gcd test cannot provide uniqueness. Recurrence as an actual summand does not follow from recurrence of its polynomial as a divisor.

## Comparison and limit

The local eigenvalues and mixed dichotomy are prior work. [Note 14](../jones-moment-14/transfer.md) treats a fixed summand at unbounded orders, allowing the disks to change. Here two distinct indices on the same disk suffice for the gcd identity. [Trial 22](../../Detection_7/jones-trial-22/b.md) treats ratios indexed by color for a fixed pair. I found no duplicate of the ordinary Jones independence argument in the selected notes or targeted archive searches. This is a project comparison only. The proof gives a restriction on all neighborhoods under consideration, with no required second successful filling. It supplies neither a strict exclusion from the frozen comparison class nor a count of prime Jones units. Detection and prime finiteness remain open.
