# Counting prime knots by ordered sums and Jones tests

[Paper IV](ordered-products.pdf) · [LaTeX](ordered-products.tex) · [Paper III](../jones-moment-21/fixed-fields.pdf) · [Paper II](../jones-moment-20/jones-all-genera.pdf) · [Paper I](../prime-jones-distribution/prime-jones-distribution.pdf)

## A concrete example

At least **92,378 distinct oriented prime knot types** have minimum crossing number between 980 and 1,000 and share one nontrivial Jones polynomial taking the value one at every 900th root of unity. All have determinant one. The count follows from the example on [page 14](ordered-products.pdf#page=14) with $m=900$ and $j=10$. The row has ten boxes of each sign for $(p,q)=(2,3)$. There are $\binom{20}{10}$ orders and at most two orders per type. The polynomial has span 980. The last line of the [transcript](check.txt) records every nonzero coefficient as an exponent and coefficient pair. The calculation checks the polynomial. The lower bound on types uses the geometric proof.

[Theorem 3](ordered-products.pdf#page=2) is uniform. For each $1<b<1.71667274928\ldots$, for every even $m\ge2$ and every sufficiently large $N-m$ depending only on $b$, there are at least $b^{N-m}$ such prime types through $N$, sharing one $W\ne1$ with

$$
 W\equiv1\pmod{(t^m-1)(t-1)^2(t^2+t+1)}.
$$

The polynomial may change with $m,N$. If $m>N$, agreement at all $m$th roots for any knot through $N$ already forces the identity $V=1$ by the span and derivative bounds. The result gives exponentially many false positives even when the even test order is any fixed fraction less than one of the crossing bound.

## Global counting theorems

We count oriented nontrivial prime types in the oriented sphere by minimum crossing number. A prime Jones unit has $V_K=1$ identically. Let $U_N$ count these through $N$. Let $P_N(S)$ count the determinant-one primes through $N$ taking value one on a fixed finite list $S$ of complex roots of unity or units in finite commutative rings with identity. For the empty list this is the determinant-one count. The estimates include every genus.

* [Theorem 1](ordered-products.pdf#page=1) applies to all prime knots and separately to each filtered population. With $A_N$ the cumulative count, the exponential growth rate exists and the series converges at its own critical radius.

$$
 \lambda=\lim_{N\to\infty}A_N^{1/N}=\sup_{N\ge1}A_N^{1/N},
 \qquad \sum_{K}\lambda^{-c(K)}\le1.
$$

  The sum runs over the chosen population, each type once. In particular $A_N=o(\lambda^N)$. This proves no root limit for the counts at exactly $N$. [Theorem 4](ordered-products.pdf#page=3) constructs one prime knot from any ordered word of at least three primes. The added crossing cost is independent of the number of summands. Figure 1 shows the arc carrying the order. The proof recovers the ordered word up to at most $2c(J)/e$ choices for each output $J$, with $e$ the degree of the chosen irreducible factor.

* [Theorem 2](ordered-products.pdf#page=2) takes $R=1/\lambda$ for the chosen $P_N(S)$, and $L(n)=(\log\log n)^{1/4}$ for large $n$. For some $\epsilon>0$ the critical sum of $R^n U_n e^{\epsilon L(n)}$ converges. For every sufficiently large $N$ the tail ratio satisfies

$$
 \frac{\sum_{n\ge N} R^n U_n}{\sum_{n\ge N} R^n P_n(S)}
 \le e^{-\epsilon L(N)} .
$$

  The two sums use exactly the same weights and crossing bounds. This result averages over a tail. It even applies with the larger numerator of low ideal order specified on [pages 9–10](ordered-products.pdf#page=9).

* [Corollary 7](ordered-products.pdf#page=10) amplifies Paper III's fixed shift. For each fixed positive integer $j$ the ratio $U_N/P_{N+28j}(\varnothing)$ is $O_j((\log\log N)^{-j/2})$.
* [Theorem 8](ordered-products.pdf#page=10) treats equal crossing bounds. For $0<\delta<1/4$ put $w(n)=(\log\log n)^\delta$. There is a set of starts $N$ of natural density one such that **every** integer $n$ from $N$ through $N+w(N)$ satisfies

$$
 U_n/P_n(S)\le \exp(-w(n)).
$$

  This works for each fixed $S$. More generally it holds simultaneously for all lists whose common order, the least common multiple of two and all argument orders, is at most $h(n)$, for any specified $h(n)=o(\log\log\log n)$ with $h(n)\ge2$. The list and the bound may vary on the interval. Empty ratios count as zero.

## Scope and verification

The full equal-bound pointwise limit still allows sparse exceptional starts in the present proof. Neither finiteness of prime units nor unknot detection is settled. There is no new exclusion of any crossing number or reduced mod-two Khovanov rank for actual Jones units. The construction of many nonunits describes a limitation of finite tests, without implying the existence of any nontrivial unit.

The integrated manuscript supersedes preliminary arguments. Separate model checks covered [ordered recovery](order-review.md), [the marker and seam](seam-review.md), [the critical sum](crit-review.md), [the common polynomial](collision-audit.md), then the integrated [first four sections](ms-audit.md) and [Section 5](ms-letter-audit.md). They rely on the stated inputs of the companion papers and on the cited topology results. No external peer review, formal verification or priority claim. See the [checkpoint](STATE.json) for the earlier compression tests and the remaining obstruction.

The exact checks use Python 3.9 or later with no additional packages. They verify algebra and finite counting examples. The LaTeX source includes both figures. From this folder run

```sh
sha256sum --check SHA256SUMS
python3 -I check.py | cmp - check.txt
mkdir -p build
for pass in 1 2 3
do
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory=build ordered-products.tex
done
```

[Research target](target.md) · [Selection](selection.md) · [Exact checks](check.py)
