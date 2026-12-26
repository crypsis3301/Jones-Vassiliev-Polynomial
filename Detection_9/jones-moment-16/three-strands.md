# Reading connected sums after a three-strand twist

## Statement

Fix any oriented classical knot $K$ with ordinary normalized Jones polynomial $V_K(t)=1$. Choose any embedded disk in $S^3$ with boundary disjoint from $K$, meeting $K$ transversely in exactly three interior points. Write $K_n$ for the result of $n$ full twists there and $P_n=V_{K_n}$. The rest of the knot is unrestricted. Call the disk coherent if the three intersection signs agree and mixed otherwise. Say a Laurent polynomial is reciprocal when $P(t)=P(t^{-1})$.

**Theorem.** On a coherent disk the following hold. On a mixed disk they hold unless $P_n=1$ for every integer $n$.

1. The entire family $(P_n)_{n\ne0}$ is multiplicatively independent. For any two finite lists of nonzero indices the connected sums of the corresponding knots have equal ordinary Jones polynomials exactly when the multisets of indices agree. In particular no nonzero member is a unit.
2. At most one nonzero index has reciprocal Jones polynomial. For each of the other nonzero indices there is a prime summand with nonreciprocal Jones polynomial that occurs at no other index of this family. This statement allows reversal of the summand. We keep mirror images distinct.
3. For $n\ne0$ the Jones span is at least $3|n|$ and the crossing number is at least $3|n|+1$, with just one possible exception to the crossing bound. That exception requires a coherent disk, $|n|=1$, and a trefoil output. It occurs for the unknot input obtained by closing $(\sigma_1\sigma_2)^{-1}$.

The polynomial conclusions count indices on **one fixed disk**. The untwisted index must be left out of the multiplicative statement. No product can detect how many factors with value one were inserted.

## The two full-twist eigenvalues

Put $x=t^3$ and choose the handedness as in [Note 13, Theorem 12](../jones-moment-13/levels.tex#L925). In the Laurent ring there is a $b=b(t)$ depending on the exterior and disk with
$$
 P_n =
 \begin{cases}
  1+(x^{-n}-1)b & \text{on a mixed disk},\\
  x^{2n}(1-b)+x^n b & \text{on a coherent disk}.
 \end{cases}
$$
Here are details of the input. Use the bracket generator $AI+A^{-1} e_i$, $t=A^{-4}$ and loop $-A^2-A^{-2}$. The mixed writhe per full twist $D=(\sigma_1\sigma_2)^3$ is $-2$, so the normalized element is $A^6D$. This acts by $1$ on the turnback ideal and by $A^{12}=x^{-1}$ on the quotient. Indeed for $z=A^{-2}$ the operator $(I+ze_1)(I+ze_2)$ on the basis $e_1,e_2e_1$ has columns $(0,z)$ and $(-z^3,-z^2)$. Its cube is $z^6 I$. Centrality and conjugacy give the other generator. This proves the quadratic relation, and over the fraction field its roots are distinct. A coherent twist has writhe $6$, so both eigenvalues acquire the factor $A^{-24}=x^2$. Closing the powers against the same exterior gives the formulas since $P_0=1$. In either formula solving for $b$ at index one has denominator $t^3-1$ up to a monomial. The numerator vanishes at the cube roots since every knot has Jones value one there, as recalled in the same proof of Note 13. Hence $b$ is integral Laurent by monic division.

The identity $P_0=1$ is used here as an identity in the variable. With only finitely many evaluations one cannot replace the sum of the two coefficients by the constant polynomial one in this argument.

## Two small evaluations

Use [Lickorish and Millett, Theorems 1 and 3](https://web.math.ucsb.edu/~millett/Papers/1986Millett6LickorishCommMathHelv.pdf#page=2). For any knot with polynomial $P$, write $\zeta=\exp(\pi i/3)$, $d=|P(-1)|$ and $r=\dim_{\mathbb F_3}H_1(\Sigma_2;\mathbb F_3)$ for its branched double cover. Then $P(i)=\pm1$ and $|P(\zeta)|=3^{r/2}$. Since the integral homology group has order $d$, we have $3^r\mid d$. In particular
$$
                 P(-1)=P(\zeta)\quad\Longrightarrow\quad d=1.
$$
Determinant one gives $P(i)=1$ directly. Indeed $P(1)=1$ and $P'(1)=0$ imply $P(-1)\equiv1\bmod4$, hence $P(-1)=1$ in this case. The product $(t-1)^2(t+1)$ then divides $P-1$ in the Laurent ring. At $i$ this divisor has absolute value $2\sqrt2$, so it cannot divide $-2$ in the Gaussian integers.

In both disk types $P_2(i)=1-2b(i)$ is real. Reality of $P_1(i)$ then forces $b(i)=0$. Consequently $P_n(i)=(-1)^n$ for coherent disks and $1$ for mixed disks.

## Excluding repetition and reciprocity

On a coherent disk $P_1(i)=-1$. Thus $P_1(-1)\ne P_1(\zeta)$ by the preceding paragraph. Since $x=-1$ at both arguments and $P_1=1-2b$ there, this proves
$$
                             b(-1)\ne b(\zeta).
$$
If $P_j=1$ for some $j\ne0$, solving the coherent formula gives $b=1+x^{-j}$, a contradiction. More generally $b$ cannot belong to $\mathbb Q(t^3)$. A rational function of $x$ regular after substitution at $t=-1$ must be regular at $x=-1$, and so would have equal values at the two arguments.

Set $B=b-1$ and write $B^*(t)=B(t^{-1})$. For $j\ne0$ and $y=x^j$ one has $P_j=y-y(y-1)B$. Comparing with its reciprocal and canceling $y-1$ gives
$$
           P_j=P_j^*\quad\Longleftrightarrow\quad
                  y^3B+B^*=y^2+y.
$$
If this holds at two distinct nonzero indices, subtraction forces $B\in\mathbb Q(t^3)$, which was just excluded. On a mixed disk with $b\ne0$, every $P_j$ for $j\ne0$ differs from one and reciprocity would give $b^*=-x^{-j}b$, possible at most once. If $b=0$ all mixed outputs are units.

## Recovering the multiplicities

For a coherent disk, divide $P_n$ by the monomial $x^n$ to obtain $b+(1-b)x^n$. A common nonzero root $\alpha$ of the polynomials at indices $n\ne m$ must satisfy $\alpha^{3(n-m)}=1$. Indeed if $1-b$ vanished there, the normalized value would be one, and otherwise subtraction gives the assertion. On a mixed disk use $1-b+bx^{-n}$ and the identical argument with the two coefficients exchanged. Thus all common nonmonomial irreducible factors are cyclotomic.

In fact for $m\ne n$ we have, up to a Laurent unit,
$$
       \gcd(P_n,P_m)=\gcd(P_n,t^{3|n-m|}-1).
$$
After the monomial adjustment just used, both sequences have the form $Q_n=1+c(x^{\epsilon n}-1)$ with $(c,\epsilon)=(1-b,1)$ or $(b,-1)$. Subtract $Q_m$ from $Q_n$ and use $\gcd(Q_n,c)=1$. In particular the common divisor is squarefree.

Every $P_n$ is primitive since $P_n(1)=1$. A Laurent product of cyclotomic factors and a signed monomial with these knot normalizations is reciprocal. There is no factor $t-1$, and the other cyclotomic polynomials are reciprocal up to a power of $t$. The identity $P_n(t)=t^aP_n(t^{-1})$ forces $a=0$ by differentiating at one. Consequently each nonreciprocal $P_n$ contains a noncyclotomic factor unique to its index. In any finite multiplicative relation its valuation forces the exponent at that index to vanish. At most one nonzero index remains. Its polynomial differs from one and has positive span, again by the knot normalizations, so its exponent must vanish as well.

Multiplicativity under connected sum proves part 1. By prime decomposition if $P_n$ is nonreciprocal, at least one prime summand of $K_n$ has nonreciprocal polynomial. Its polynomial has a noncyclotomic factor and therefore this summand cannot occur at any other index. This proves part 2. In particular every fixed prime summand common to two different indices has only cyclotomic factors in its Jones polynomial, allowing the constant one.

## The endpoint of the crossing estimate

Let $N=3|n|$. Both formulas give $P_n\equiv1\bmod(t^N-1)$. For span less than $N$ all exponents in its support are distinct modulo $N$, so the polynomial would be a monomial and hence one. This contradicts part 1.

If $c(K_n)=N$, the span must equal crossing number. The knot is alternating and the two extreme coefficients have absolute value one by [the span and adequacy results summarized by Kim and Kofman](https://www.math.csi.cuny.edu/~ikofman/Turaev_Surfaces.pdf#page=5). The two extremes are in the same residue class. This cannot be residue zero because two signs do not add to one. Hence they cancel modulo $t^N-1$ and the only other term has coefficient one in residue zero. The determinant is at most three. For a reduced alternating diagram with at least two crossings its crossing count is at most its determinant, as in [the alternating determinant bound](https://people.maths.ox.ac.uk/scott/Papers/inter.pdf#page=1). Therefore $N=3$ and the output is a trefoil. Its value at $i$ is $-1$, excluding the mixed case. Conversely the stated closed braid yields the trefoil $T(3,2)$ after one coherent turn. This example explains why folding exponents alone cannot rule out equality.

For a fixed coherent disk the two signs cannot both give a trefoil. The formula yields $P_1+t^9P_{-1}=t^3+t^6$. A trefoil has polynomial $t+t^3-t^4$ or its inverse-variable version. Either has a term in degree $1$ or $-1$ which cannot cancel against the shifted trefoil, whose smallest possible degree is $5$.

## Comparison and limits

[Note 11, Sections 2 and 6](../jones-moment-11/geometry.md) records the coherent twist exponents and the torus example. [Note 13](../jones-moment-13/levels.tex#L925) gives the mixed dichotomy with the earlier crossing bound $3|n|$. The separation of $-1$ from $\zeta$, the bound on reciprocal indices and the factor argument give the connected-sum conclusion without any second filling or hypothesis on a higher color. A generic lower bound for new prime factors would not by itself recover every multiplicity.

This is a necessary property of the entire neighborhood of every unit, including the unknot. It neither constructs additional units nor rules out a nontrivial starting unit. In particular it gives no lower bound on the number of prime units. Strict exclusion from the frozen class would require an actual knot passing all its checks and violating one of these conclusions.
