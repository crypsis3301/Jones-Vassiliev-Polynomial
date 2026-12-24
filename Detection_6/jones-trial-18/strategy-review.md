# Verification of the fixed $A_5$ calculation and precision bound

**Verified.** Both [the fixed-group argument](strategy.md) and [the quantitative extension](precision.md) hold. For every infinite set of positive indices and every finite set of rational primes to omit, the remaining double-cover counts have infinite multiplicative rank. I also get exact coefficientwise precision $1+v_2(n)$ below.

The target at [ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76) is finiteness of the nontrivial classical prime knots in $S^3$ with normalized Jones polynomial one. I received the proposed count before independently computing the table and closure from [the tangle](skein.md) and [its review](skein-review.md). I then read the candidate and checked both arithmetic arguments. I use the reviewed primeness and Alexander calculations for $K(n)=\mathrm{num}(B^n+1/2)$. Their proofs apply to every $n\ge1$ since at least one reflected block remains on splitting off the first $T$, and each pair acts trivially with unique extensions on Alexander colors. The degree-five coefficient at one is $-96n$.

## Normalization and boundary table

In [the wreath argument](../jones-trial-17/explore.md) at degree two, killing the meridian square gives $\Gamma\rtimes C_2$ where $\Gamma=\pi_1Y_2(K)$. If $D$ denotes conjugation by the meridian, any $\rho:\Gamma\to G$ extends uniquely with values $(\rho(g),\rho(Dg))$ on $\Gamma$ and the swap $s$ on the meridian. Conversely any knot group map with that meridian image factors through this quotient and sends $\Gamma$ to $G^2$ by the parity map. All meridian labels are $(a,a^{-1})s$, with $a=1$ prescribed on arc 0. Conjugation acts by $R(a,b)=ba^{-1}b$ for undercolor $a$ and overcolor $b$. No division by conjugacy or choice of a second fixed arc is involved.

I computed directly with even permutations on five letters. The following reproduces my enumeration using the arc numbers in the tangle proof. Loop independently over the colors $a,b,t$ of arcs $2,8,10$ in $A_5$. Set
```math
 x_3=a^{-1},\qquad x_1=a^{-2},\qquad x_4=a^3,\qquad
 x_7=R(b,x_1),\qquad x_5=R(x_4,b),\qquad
 z=R(b,x_5),\qquad x_6=R(x_5,z).
```
Keep precisely the triples with $R(x_1,b)=a$ and $R(x_6,t)=x_7$, then put $l=R(t,x_7)$. This accounts for all ten crossings using $R(R(a,b),b)=a$. For every surviving triple I checked $t=zl$ and recorded the exponent $i$ with $z=l^i$, using a separate class if no such exponent existed. The latter class was empty. Grouping the nonzero counts by the order of $l$, exponent, and multiplicity gave

| Order | Exponent | Extensions per $l$ | Number of such $l$ |
|---:|---:|---:|---:|
|1|0|1|1|
|2|0|37|15|
|3|0|55|20|
|5|0|41|24|
|5|4|5|24|

The total is $2760$. Right translation preserves $R$, so input $(h,lh)$ becomes $(zh,lzh)$. Exchanging the two rows for the reflection changes $l$ to $l^{-1}$ and preserves the lower-to-upper ratio after exchanging back. For order five the two shifts together are encoded by
```math
 Q=(41+5x^{-1})(41+5x)=1706+205(x+x^{-1})\quad\bmod (x^5-1).
```
For all other orders there is no shift. If $w$ is the upper output, the cap sends $(w,1)$ through $(w^2,w)$ to $(w^3,w^2)$, requiring $w^2=l$. The unshifted cases contribute only the single trivial coloring. For order five we require $w=l^3$. Inversion interchanges exponents 3 and 2. This proves $a_n=1+24[x^2]Q^n$. In particular $a_1=1$ and $a_2=1+24\cdot205^2$.

## Prime support and rank

For the fixed-precision construction choose arbitrarily large multiples of $2^{r-1}$ and the indicated $p^4-1$. The split Fourier computation for $p>5$ is valid since $5$ divides $p^4-1$. The only possible zeros are the reciprocal pair from the two linear factors, coinciding at a fifth root only at 1 for $p=23$. At $p=41$ both factors are nonzero on fifth roots. In the distinct case a vanishing count would force a root of $X^2+X-1$ to equal $5/24$. Clearing denominators yields $-431$, coprime to $41^5+5^5$ since the latter has residue 61 modulo 431. At 23 the count has residue $-19/5$, also nonzero. At $2,3,5$ the count always has residue 1. The lower bound $[x^2]Q^n\ge\binom n2 205^2\,1706^{n-2}$ for $n\ge2$ completes the recursive choice of pairwise coprime counts avoiding any fixed finite list.

The separate powers-of-two proof also works. Each chosen prime ideal retains at least three fifth roots with nonzero $Q$ in its residue field. The largest surviving real eigenvalue dominates the sum defining $D_{\mathfrak p}$ since the inversion orbit has nonzero weight. A common sufficiently large $m_0$ thus works for the finite list. The reduction kernel for units modulo $\mathfrak p^a$ has successive quotients embedding in the additive groups $\mathfrak p^i/\mathfrak p^{i+1}$, hence odd order. The surviving unit orders have unchanged 2-parts. Taking $m-m_0$ a common multiple of the periods modulo the odd parts gives the claimed agreement, with lost terms zero for $2^m\ge a$. Since $p^a$ belongs to $\mathfrak p^a$, nonvanishing modulo $\mathfrak p^a$ bounds the rational $p$-valuation by $a-1$. This excludes finite prime support on the powers of two.

For arbitrary subsequences write $\phi=(1+\sqrt5)/2$ and $\alpha,\beta=(3207\pm205\sqrt5)/2$ in descending order. Fourier inversion gives
```math
 a_n=1+\frac{24}{5}\big(2116^n-\phi\alpha^n+\phi^{-1}\beta^n\big).
```
For $M$ distinct indices, the kernel of stripping a finite prime set $S$ on the rational span of valuation vectors has dimension at most $|S|$. Thus stripped rank $d$ means unstripped rank at most $d+|S|$. The diagonal copies of these counts together with $(1,2116,\alpha,\beta)$ generate a subgroup of $(\mathbb C^\times)^4$ of rank at most $d+|S|+1$. Dividing by $a_n$ gives distinct solution vectors since the second-to-first ratio is $2116^n$.

The Rolle bound on exceptional indices sums to $0+6+8+3=17$. In fact only $n=1$ is exceptional. Without the negative term every subsum is positive. Without $2116^n$ the negative term dominates the other two since $\phi\alpha^n-\phi^{-1}\beta^n>\beta^n>5/24$. For $n\ge4$, $(2116/\alpha)^n>(2116/1840)^4>\phi$. For $n=2,3$, $(2116/\alpha)^n<1.16^3<1.57<\phi$, with gap greater than $0.04$, so adding $5/24$ alone cannot cancel the deficit. Adding $\phi^{-1}\beta^n$ makes the sum positive by the coefficient lower bound above. At $n=1$ the three nonconstant terms sum to zero. Consequently [Evertse–Schlickewei–Schmidt, Theorem 1.1](https://arxiv.org/pdf/math/0409604#page=2) gives even
```math
 M\le1+\exp\big(24^{12}(d+|S|+2)\big).
```
This proves the claimed infinite rank with any fixed stripping on every infinite set of indices.

## Exact coefficientwise precision

Write $B=1+2U$ in the horizontal bracket algebra with basis $1,E$ and $E^2=\delta E$. By [the checked coefficient vectors](skein-review.md) the two coordinates $u,v$ of $U$ have leading terms $A^{28}$ and $A^{26}$. For $m\ge1$,
```math
 \frac{B^{2^m}-1}{2^{m+1}}\equiv U+U^2\pmod2.
```
The first squaring gives equality and subsequent squarings preserve the residue. An additional odd power of $B^{2^m}$ preserves it as well. The horizontal coefficient $u+u^2$ has top degree 56 with odd coefficient, while the vertical coefficient $v+2uv+\delta v^2$ has degree at most 54. The normalized closure acts by $(f,g)\mapsto f+\mu_1g$ with Laurent multiplier $\mu_1=(1+(\delta^2-1)A^{-8})/\delta$ of top degree $-2$. This cannot cancel the degree 56 term. For odd $n$ the same argument uses $U$ modulo two and top degree 28. Substitution $t=A^{-4}$ preserves coefficientwise divisibility exactly. Hence for all positive $n$,
```math
 \max\{r:V_{K(n)}-1\in 2^r\mathbb Z[t^{\pm1}]\}=1+v_2(n).
```
Removing the monic factor $(t-1)^5$ preserves this order. The $20n+2$ crossing diagram gives $c(K(2^m))\le22\cdot2^m$, and the upper bound $a_n\le60^{c(K(n))}$ on Wirtinger assignments together with $a_n\sim(24/5)2116^n$ gives the matching linear growth of crossing number. Thus the powers of two have exact precision $\log_2 c+O(1)$.

These results rule out the proposed rank bound on those relaxed fibers. They leave open a bound on the exact Jones unit fiber in [the double-cover criterion](double.md). No member constructed here is a unit.
