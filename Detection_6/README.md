# Jones unknot detection and the number of prime exceptions

**Trials 15–20.** For a classical knot in the three-sphere, call $K$ a *unit* when its ordinary Jones polynomial is identically $V_K(t)=1$, with $V_U=1$ for the unknot. Let $q$ count **oriented nontrivial prime** units. We count distinct mirrors separately. Jones unknot detection means $q=0$. **Detection, the bound $q\le 1$, and even finiteness of $q$ remain open.**

A single nontrivial unit would generate infinitely many distinct units by connected sum, since ordinary genus is additive. Each prime factor of a unit is itself a unit. Indeed, multiplicativity forces each factor polynomial to be a Laurent monomial with unit coefficient, and $V(1)=1$ and $V'(1)=0$ force that monomial to be one. Thus finiteness is a separate question only when counting **prime** exceptions.

## What would suffice for detection or finiteness?

Let $B_N$ count **unoriented** units of minimal crossing number at most $N$, including the unknot. The [counting theorem from Trials 11–14](../Detection_5/jones-dilation.pdf#page=1) and the [weighted theorem from Trial 16](jones-intervals.pdf#page=1) give the same growth exponent. For every fixed real $\lambda>1$,

$$
\lim_{N\to\infty}\frac{B_{\lfloor\lambda N\rfloor}}{B_N}
=\lim_{N\to\infty}\frac{D_{\lfloor\lambda N\rfloor}}{D_N}
=\lambda^q,\qquad D_N=1+NZ_N.
$$

Both limits are infinite for infinitely many prime units. The statistic $Z_N$ uses **all** unoriented knot types in a crossing interval, without selecting units in advance.

| Conclusion | Equivalent bound on the doubling ratio of either $B_N$ or $D_N$ | Equivalent estimate on $Z_N$ along just one unbounded sequence |
|---|---|---|
| Jones detects the unknot | Lower limit strictly below $2$ | $Z_N\to0$ |
| At most one oriented prime exception | Lower limit strictly below $4$ | $Z_N=o(N)$ |
| Finitely many prime exceptions | Finite lower limit | $Z_N=O(N^D)$ for some fixed finite $D$ |

For a fixed exponent $D\ge0$ the polynomial bound in fact gives $q\le\lfloor D\rfloor+1$. The [interval classification](jones-intervals.pdf#page=10) proves these equivalences. None of the required upper bounds is known here.

### Why the visibility statistic separates the cases

Form the connected sum $L$ of $n$ copies of $K$ and $n$ copies of its mirror. Choose a homogeneous basis element uniformly in reduced Khovanov homology of $L$ over the field of two elements. Write $p_n(K)$ for the probability that its quantum degree $2j$ has a nonzero coefficient of $t^j$ in $V_L$. With $c(K)$ the minimal crossing number, put

$$
n=256[2(2N+1)]^6,\qquad y_K=n p_n(K)^2,\qquad
Z_N=\sum_{N+1\le c(K)\le 2N}y_K e^{-y_K}.
$$

The [uniform estimate](jones-visibility.pdf#page=5) suppresses the entire nonunit contribution exponentially in $N^2$. Powers of one exceptional prime would each contribute on the order of the reciprocal of the power. Over a doubling interval that gives a **positive limiting constant** if $q=1$. For $2\le q<\infty$ the sum grows as a positive constant times $N^{q-1}$. For infinite $q$ it eventually exceeds every fixed power of $N$.

There is also a [finite inequality](jones-intervals.pdf#page=4). If $r\ge1$ oriented prime units have crossing number at most $x$, then for integers $1\le x\le N$ and $k=\lfloor N/x\rfloor$,

$$
\binom{k+r-1}{r-1}\le 4096\cdot x^2 Z_N.
$$

This proof uses subadditivity of crossing number and a lower bound for crossing number of composite knots. It does not assume exact additivity.

## What upper bound has actually been proved?

For a uniform choice among types admitting **one diagram** with at most $N$ crossings and Seifert-algorithm genus at most $g$, the fraction of units is $o(N^{-A})$ for every fixed $A>0$ when $g\to\infty$ and $g=o(\log N)$. This exhausts all knot types. The [two-budget proof](../Detection_4/jones-unit-counts.pdf#page=2) still permits an infinite sequence of connected powers. A small fraction alone gives no bound of the required size on their absolute count.

With only a crossing budget, the [Trial 17 enumeration](jones-trial-17/genus.md) gives convergence of the sum of $9.95^{-c(K)}$ over all oriented knot types. Even this improved exponential upper bound allows infinitely many sparse prime exceptions.

## An independent criterion using finite groups

Fix one prime covering degree $\ell$, for example $2$ or $3$. For a prime unit $P$ let $Y_\ell(P)$ be the cyclic branched cover and count all homomorphisms, including the trivial one,

$$
A_{\ell,G}(P)=\left|\mathrm{Hom}(\pi_1Y_\ell(P),G)\right|.
$$

**Prime finiteness is equivalent to one uniform bound on the number of distinct integers $A_{\ell,G}(P)$ as $P$ runs over prime units, valid for every allowed $G$.** The group may vary. It suffices to take finite perfect centerless groups with a unique maximal proper normal subgroup and quotient $A_5$. Any other fixed nonabelian finite simple quotient works as well.

The [cover theorem](jones-covers.pdf#page=1) gives the same criterion with multiplicative rank, the dimension over the rationals spanned by the vectors of prime exponents. Both suprema equal the number of distinct profinite completions of the corresponding cover groups on prime units. Several knots can give the same completion. The [proof and exact-genus variant](jones-covers.pdf#page=10) explain the uniformity needed. A separate [profile test](jones-trial-17/profiles.md) combines the visibility weights with these counts.

## How far does the single target $A_5$ take us?

Write $a(K)=A_{2,A_5}(K)$. For any determinant-one knot, $a(K)=1+120r$ for an integer $r\ge0$. Finiteness of the prime units would imply a finite set of rational primes supporting all their counts $a(P)$. Even this necessary condition remains open. Its converse is not established.

* [Trial 18](jones-trial-18/growth.md) gives prime nonunits of Alexander polynomial one with unbounded multiplicative rank for these counts, despite simultaneous growing Jones congruence and Taylor precision. The [leading term](jones-trial-18/symbol.md) certifies failure of exact unity.
* [Trial 19](jones-descent.pdf#page=12) reduces finite prime support to a condition on colorings and a bound on the remaining crossing-minimal diagrams. Neither condition is established. [Four explicit prime nonunits](jones-trial-19/exact.md) can have Jones polynomials averaging exactly one at the same count.
* [Trial 20, Theorem 1](jones-icosahedral.pdf#page=1) gives a conditional way to produce infinitely many prime exceptions. Two braids with the same full projective generic bracket but different $A_5$ color actions would produce infinitely many hyperbolic prime units of each count $1+240j$ for every $j\ge0$. No such pair is known here. A single knot polynomial specifies only one normalized matrix coefficient.
* [Trial 20, Theorem 2](jones-icosahedral.pdf#page=2) proves an unconditional limitation on polynomial equalities in the Jones coefficients. Fix any allowed count $1+120r$ and degree $d\ge1$. For finitely many determinant-one hyperbolic prime **nonunits** with that count there are signed integers $b_K$ with

$$
\sum_K b_K\prod_{i=1}^d V_K(t_i)=1,\qquad \sum_K b_K=1.
$$

Each term uses the same individual knot in all $d$ positions. One can impose arbitrarily large lower bounds on genus and Jones span, and match the unknot in a prescribed finite Laurent quotient. Any polynomial equality of degree at most $d$ shared by all such knots must therefore hold at the unknot. The signs prevent extracting an individual unit. The [final section](jones-icosahedral.pdf#page=13) states the remaining scalar problem.

## Papers, proofs and programs

| Trials | Paper | Source | Supplement and review record |
|---|---|---|---|
| 15 | [Counting knots by the visibility of Jones coefficients](jones-visibility.pdf) | [TeX](jones-visibility.tex) | [Visibility and formal example](jones-trial-15/RESULTS.md) |
| 16 | [Jones visibility on intervals of crossing numbers](jones-intervals.pdf) | [TeX](jones-intervals.tex) | [Interval bounds, cables and satellites](jones-trial-16/RESULTS.md) |
| 17–18 | [Finite group counts and prime knots with Jones polynomial one](jones-covers.pdf) | [TeX](jones-covers.tex) | [Counting and profiles](jones-trial-17/RESULTS.md) · [Group restrictions and tests](jones-trial-18/RESULTS.md) |
| 19 | [Prime divisors of icosahedral counts for knots with Jones polynomial one](jones-descent.pdf) | [TeX](jones-descent.tex) | [Descent, transfer and averaging](jones-trial-19/RESULTS.md) |
| 20 | [Jones unity and icosahedral representations of branched covers](jones-icosahedral.pdf) | [TeX](jones-icosahedral.tex) | [Braid actions and signed identities](jones-trial-20/RESULTS.md) |

Earlier results are in [Trials 1–10](../Detection_4/README.md) and [Trials 11–14](../Detection_5/README.md). These drafts start from [revision ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76c90e6d98f90120aca6980a79e43abd7a). The reviews are independent model checks of the arguments recorded in the trial folders. The papers consolidate those arguments. The work has no external peer review or formal proof verification.

From `Detection_6` run the following commands. The six numerical checks use Python 3.10 or later with the standard library. Rebuilding also uses pdfLaTeX with the listed packages and Poppler's `pdftotext`.

~~~sh
sha256sum -c SHA256SUMS
python3 -IB check.py
python3 -IB check.py --build
~~~

The [driver](check.py) compares the output of each trial with its saved transcript. The build option also recompiles all five manuscripts in temporary directories and compares extracted text with the distributed PDFs. TeX or Poppler versions may affect text extraction. The computations check finite examples and arithmetic. The general statements rely on the proofs and their cited inputs.

Historical hashes inside reviews refer to the drafts reviewed at the time. The state files point to the distributed inputs and preserve the original input hashes where links or formatting changed. The checksum manifest covers this edition.
