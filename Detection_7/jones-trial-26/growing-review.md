# Independent verification of the growing tests

**Accepted.** I checked [growing.md](growing.md) (SHA-256 prefix 27747629624324a8) against the [baseline](BASELINE.md), [depth](depth.md), [exponential construction](exponential.md) and [Wronskian argument](asymptotics.md). There is an absolute $c>0$ such that for each fixed $0<\alpha<1/9$, every sufficiently large integer $N$ depending on $\alpha$, and each integer $20\le h\le\alpha\log_2 N$, at least $\exp(cN2^{-9h})$ unoriented types, retaining distinct mirrors, satisfy
$$
 N<c(K)\le 2N,\quad K\in C_2,\quad r(K)=0,\quad V_K\ne1,
 \quad (t-1)^{h+1}\mid V_K-1,\quad V_K(\zeta)=1
 \ \text{if }\operatorname{ord}(\zeta)\le h.
$$
The knots may depend on both parameters.

## Uniform costs and fibers

For $j=\operatorname{lcm}(1,\dots,h)$, any prime power in $(\lceil h/2\rceil,h]$ contributes a positive summand to the factorial valuation of the central binomial coefficient. These summands cover all increases of the lcm. The binomial bound $2^{2\lfloor h/2\rfloor}$ holds also for odd $h$ by symmetry of the two middle terms. Induction therefore gives $j\le 4^h$. With $i=\lceil h/2\rceil$ the unreduced conjugator has length $24\cdot 2^i-12$, by the recurrence starting at 12. The diagram of $P_i$ has cost $L=48\cdot 2^i-22+60j\le C_1 2^{2h}$.

Correcting writhe before parallelization gives $x_{a+1}\le8x_a+b$ for the Whitehead iterates, with $x_0=m=c(H)$ and fixed $b$. Hence $x_h\le8^h(m+b/7)$. The cable needs at most $2j^2x_h+j-1$ crossings, including the braid for one meridional turn. Thus $c(B_h(H))\le C'2^{7h}(m+1)$ with absolute $C'$.

The inverse bound for a general fixed pattern in the [satellite lemma](../../Detection_6/jones-trial-16/satellite.md) would by itself give no uniformity in $j$. Here the cable and its axis form a single Seifert link with coprime parameters $j,1$ and linking number of absolute value $j>1$. This is a non-Hopf cabling vertex with one child. [Budney, Proposition 4.17, Theorem 4.18 and Corollary 4.19](https://arxiv.org/pdf/math/0506523#page=19) preserve that child for every nontrivial input, including a composite input. The unoriented output recovers the child up to reversal, giving at most two oriented inputs. All intermediate inputs are nontrivial by wrapping and the bridge inequality. Iterating the fixed Whitehead bound therefore gives at most $2D_W^h$ oriented inputs per unoriented cable.

## Exact tests

I reran the [six-plat verification](../jones-trial-25/03/verify.py) and checked the [seed polynomial](../jones-trial-25/03/adversary-review.md). Dividing its difference from one by $t^{-30}-1$ gives $b_0=t^{-7}R$ with leading Taylor term $4(t-1)^5$. In the five matching states the normalized full twist $X$ fixes the four turnback states and acts by $q=t^{-3}$ on their quotient. Thus $P=(X-I)/(q-1)$ is rank one and regular at $A=1$. Using $TP=PB=0$ in the commutator from [depth](depth.md) multiplies $b_i$ by
$$
 -q^{-1}\operatorname{tr}((X-I)G_i)\operatorname{tr}((X-I)G_i^{-1}).
$$
This is Laurent and starts with $-9(t-1)^2$ because $G_i(1)=I$. Thus $(q^{10j}-1)b_i$ vanishes at every $j$th root, including $q=1$, and starts with $-120j(-9)^i(t-1)^{6+2i}$. Its knot polynomial has positive integral span. The affine meridian product on the first triple has slope of order four for either primitive fourth-root multiplier over $\mathbb F_5$. Its $10j$th power is trivial. This cancels the two conjugators in the coloring action, leaving the unknot. Determinant one and abelianization handle the other multipliers.

On the variable summand, winding zero makes the Whitehead operator divisible by $A+1$ modulo the empty link, since crossing changes and curls are invisible there and each image component is null-homotopic. The difference of companion evaluations kills the empty link and contributes one further factor. This works on the entire skein for each $j$. Division by the nonzero circle value at $-1$ and the unramified change $t=A^{-4}$ give the desired Taylor order. Vanishing to this order gives integral Laurent divisibility by clearing monomials and dividing by a monic polynomial. The [cable formula](../jones-trial-24/direct.md) uses $t^{j\pm1}=t^{\pm1}$, with the sign at $-1$ fixed by determinant and reduction modulo four. The Alexander polynomial is one, giving zero fourth-cover rank. Both factors pass C0 by the root and Taylor tests and $V''(1)=-6a_2$. Rank adds and the polynomial tests multiply.

For [F1](../jones-trial-25/01/forward.md) a violation needs a repeated companion of determinant greater than one. Prime extraction preserves nonzero winding of absolute value at least two, forcing a prime summand with both nontrivial Alexander polynomial and bridge number at least four. All factors from $B_h(H)$ have trivial Alexander polynomial and those from the plat have at most three bridges.

## Interval and F2 in every presentation

Put $X_N=N2^{-9h}\ge N^{1-9\alpha}$ and $m=\lfloor\delta X_N\rfloor$ with fixed $0<\delta\le1/(32C'C_1)$. Uniformly $m+1\le2\delta X_N$ eventually, so $c(B_h(H))\le N/(16L)$. Span additivity gives a first repetition count $v\le N+1$ exceeding $N$ crossings. Subadditivity at zero and at $v-1$ gives $v>N/(2L)$ and $c(K)\le N+L\le2N$. In $A$ the total span $S$ therefore exceeds $2N/L$ and is at most $8N$. The variable span $S_F\le N/(4L)<S/8$, while the number $M_P$ of distinct nonzero roots of the plat polynomial is at most $4L$.

I checked the constants before any fixed-polynomial specialization. In the [braid notation](../jones-trial-25/02/forward.md) write $a=(d-1)(d-2)$ and $b_*=\binom{d-1}2$. At a violation, the [pair-field estimate](../jones-trial-25/03/powers-review.md) gives independence of the surviving eigenvalue terms since $a\le(d-1)!$. A single term forces constant Jones values by the derivative at one. Otherwise adjoining the target gives a minimal dependence. After division by an eigenvalue term the height sum divided by the splitting degree satisfies
$$
 \max(|s|/a-4C,S-2C)\le H_*/D
 \le b_*(2dC+2+4Qp)+R_*,\qquad R_*=(d-2)M_P+S_F .
$$
Indeed the target loses at most $2DC$ zeros to the denominator coefficient. Away from the ends and coefficient or Vandermonde zeros, only the target column can lose order, at most the lesser of its multiplicity and $d-2$. Thus each plat root costs at most $D(d-2)$ and all remaining roots cost at most $DS_F$, even with ramification and common roots.

Subtracting the upper bound's first term from the strict [F2 threshold](../jones-trial-25/02/VERDICT.md) after division by $a$ and subtraction of $4C$ gives $R_*>(d-3)!\,b_*(6d-8)C$. Since $2+4Qp\le5C$ and $d\ge3$, the second lower bound then gives $S<3R_*$. Also $(d-3)!<R_*\le dS$ forces $d=O(\log(2+S))$ absolutely. Hence
$$
 \frac{(d-2)M_P}{S}=O(L^2\log(2+N)/N)
 =O(N^{4\alpha-1}\log(2+N))=o(1).
$$
This contradicts $S<3R_*$ uniformly. The exterior crossing count in $C$ is arbitrary and independent of the test depth.

## Counting and scope

The [Ernst–Sumners formulas recorded by Suzuki, p. 7](https://arxiv.org/pdf/1606.04677#page=7) give $\gg2^m$ inputs for every sufficiently large $m$. Select one orientation per type. At each fixed $v$ oriented cancellation recovers the variable summand. Including orientation and all possible $v$ costs at most $4(N+1)D_W^h$ overall. Its logarithm is $O(\log N)=o(X_N)$ uniformly, so for example $c=\delta(\log 2)/2$ suffices eventually. The floor at $(\log_2 N)/18$ gives $X_N\ge\sqrt N$, and $h=o(\log N)$ gives $X_N=N^{1-o(1)}$. These are counts of rank-zero nonunits in the comparison classes, allowing composites. They yield no density estimate, lower bound for exact units or resolution of either [original question](CONJECTURE.md).
