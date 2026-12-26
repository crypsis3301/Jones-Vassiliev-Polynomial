# From modular Jones triviality to a test at each crossing

**Question.** For a classical knot $K$ in the three-sphere, does $V_K=1$ imply that $K$ is the unknot? This remains open. Here is a necessary condition that can be tested on open tangles without retaining their exponent positions, and a proposed geometric route to detection.

## What the finite tests miss

In [Pagel's terminology](https://doi.org/10.5802/crmath.106), a nontrivial knot is $m$-trivial if $V_K-1$ is zero coefficientwise modulo $m$. This differs from agreement of finite type invariants through degree $m$ and from Jones evaluations in small finite rings. The ring of Laurent polynomials over $\mathbb Z/m$ is infinite.

The prime knots constructed in [Paper IX, Lemma 4](../jones-moment-27/simultaneous-tests.tex) pass the stated simultaneous tests, yet each difference $V_J-V_K$ has coefficient gcd one. Indeed $a_S(1)=1$, and every other factor has a unit extreme coefficient. The product stays nonzero over every prime field. Even the pairwise differences between outputs for distinct words of the same length have gcd one. In the affine recursion put $M=(1-x)(1+x^2)$ and $g=1-x+x^3$. Strip common outer letters and the difference has a factor $a-gb$ with $a,b\equiv1\bmod M$. This factor reduces to $x-x^3$ modulo $M$, nonzero over every field since $M$ has degree three and nonzero constant term. All stripped factors are nonzero over every field. See the [independent calculation](content-review.md) for endpoint and span details.

Genuine modular examples are harder. [Detection 7, Theorem 13](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/86ed3865ded031693776f7a9decb3c9e98f73b95/Detection_7/jones-distribution/jones-arithmetic.tex#L539) supplies prime examples with coefficient gcd exactly $2^{\lfloor N/304\rfloor}$ and extensive simultaneous Taylor and root agreement. The [four-braid examples](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/86ed3865ded031693776f7a9decb3c9e98f73b95/01-applications/JVP_applications.tex#L486) impose several prime divisors at once. A proof from modular constraints must address a *single fixed knot* satisfying every modulus.

## An integer at a crossing

Remove crossing $e$ and expand its exterior as $aI+bE$ in the two planar matchings. Use $z=A^{-2}$, $t=z^2$, loop value $-z-z^{-1}$. For crossing vector $(1,z)$, gluing gives $-z^{-1}a-z^2 b$ up to a common unit. For $(1,z^{-1})$ invert the indicated shifts. The Jones normalization is also a signed monomial.

Write $x_i,y_i$ for the coefficients of $a$ and $-z^3b$ in the first convention, padded with zeros. In the second use $-z^{-3}b$. Thus $x-y$ represents $V_K$ up to a signed monomial. Set

$$
 s=\sum_i(x_i-y_i),\qquad q=\sum_i(x_i^2-y_i^2),\qquad
 r=\sum_i(x_i^3-y_i^3),\qquad
 D_e=\frac{4sr-3q^2-1}{24}.
$$

Here $s=\pm1$ since $V_K(1)=1$. These sums use powers of the **individual integer coefficients**. Reordering either list, moving its exponents, interchanging the two bracket entries or changing their common sign leaves $D_e$ unchanged. It depends on the marked diagram.

**Proposition.** At every crossing of every knot diagram, $D_e$ is integral. For every $m>1$,

$$
 V_K\equiv1\pmod m\quad\Longrightarrow\quad m\mid D_e.
$$

In particular $V_K=1$ forces all $D_e=0$. One nonzero $D_e$ rules out equality. For a fixed diagram, every admissible modulus divides the gcd of all its $D_e$.

**Proof.** Use a new Laurent variable $T$ to record the values of coefficients. Define

$$
 H(T)=s\frac{\sum_i(T^{x_i}-T^{y_i})}{T-1},\qquad
 \mu=H'(1)=\frac{sq-1}{2},\qquad
 R(T)=\frac{T^{-\mu}H(T)-1}{(T-1)^2}.
$$

Each summand in the numerator of $H$ vanishes at one, and $H(1)=1$. The numerator of $R$ has a double zero there. Both are integral Laurent polynomials. The coefficient of $u^2$ in $(1+u)^{-\mu}H(1+u)$ is

$$
 R(1)=\frac{sr-1}{6}-\frac{q^2-1}{8}=D_e.
$$

If $V_K=1$ there is one index at which $x_i=y_i+s$, with equality elsewhere. Hence $H$ is a monomial and $R=0$. Under $m$-triviality the same replacements hold modulo $m$. If the exceptional $y_i$ is $h$, put $d=h$ for $s=1$ and $d=h-1$ for $s=-1$. Then $(T-1)(H-T^d)$ vanishes modulo $T^m-1$ over the integers. Consequently $H-T^d$ is divisible by $S_m=1+T+\cdots+T^{m-1}$. The quotient vanishes at one since $S_m(1)=m$, so $T^m-1$ divides $H-T^d$. Differentiation at one gives $\mu\equiv d\bmod m$. Hence $T^{-\mu}H-1$ is divisible by $T^m-1$, again with quotient vanishing at one. This proves $S_m\mid R$ and $m\mid R(1)$, including the primes two and three. $\square$

The stronger test $R=0$ says that after forgetting degree positions the two coefficient lists differ by a single replacement of step $s$. Equivalently their minimum total absolute matching cost $L$, found by sorting after zero padding, is one. Always $1\le L\le\|V_K\|_1$. Even $L=1$ can miss a nonunit at a particular crossing. See the [review](profile-review.md) for explicit failures of the converses.

## What survived testing

These counts use the [Note 26 tables and diagram choices](../../Detection_9/jones-moment-26/census.md). They concern one diagram per retained knot. The 19-crossing portion is a nonrandom initial sample. The screens for the two rows differ.

| Input | Diagrams | Crossings tested | Nonzero $D_e$ | Diagrams with a negative $D_e$ | Diagrams with gcd one |
|---|---:|---:|---:|---:|---:|
| Determinant one through 16 crossings | 4,069 | 63,848 | 62,679 | 4,069 | 3,901 |
| Determinant one and zero curvature, 17–18 and sample at 19 | 52 | 975 | 940 | 52 | 52 |

* The [first sample](small.txt) includes the 12 diagrams on which the earlier common-root test missed at every crossing. Three diagrams have positive total $\sum_e D_e$, so a blanket negative sum at determinant one already fails. All three have individual negative entries.
* In the [second sample](profiles.txt) the total is negative in all 52 diagrams. On the 18-crossing row `fIPHNaDkRmgoqEjClB`, the difference of unsigned coefficient masses has absolute value one at all crossings, but $D_1=-3$, $D_2=8$. At positions 7, 8 and 11 even the sorted test misses.
* The [modular controls](controls.txt) use the last twelve crossings of each of the four-braid words $W_5P,W_6Q,W_{30}P$. All 36 values are nonzero. Their respective sample gcds are 5, 6 and 90. The exact contents of $V-1$ are 5, 6 and 30. Each cut was reclosed and checked against the independent Burau trace polynomial. The sample gcd need not give the exact modulus.

## A geometric target

It suffices to prove that every nontrivial prime of determinant one and zero curvature has **some minimum diagram with at least one $D_e\ne0$**. The weaker target $R_e\ne0$ somewhere also suffices. Indeed any counterexample has a nontrivial prime factor of Jones polynomial one by multiplicativity, the value at one and the vanishing derivative there. This factor has determinant one and zero [curvature](../../Detection_9/jones-moment-26/census.md). No restriction to a chosen knot family is needed.

**First inequality to attack.** A negative $D_e$ means $3q_e^2+1>4s_e r_e$. The quadratic sum $q_e$ is a difference of two constant terms of $f(z)f(z^{-1})$. Each cube sum is the constant term of $f(z)f(w)f((zw)^{-1})$. These give explicit two- and three-copy state sums on the same open diagram. Try to bound the sum of the signed cubic terms across the edges of the checkerboard graph by the sum of the squared quadratic terms, with a strict inequality for a minimum diagram under the two screens. First try to falsify that stronger aggregate claim on examples with genuine modular agreement and both screens. A failure would leave the individual crossing question intact.

The missing step is a constraint on *simultaneous* cancellations in a minimum diagram. The constant-term expressions by themselves give no sign. Allowing arbitrary diagrams makes this approach circular. At an added Reidemeister-I curl one entry is zero and the other is $V$ up to phase. For a nonunit $Q=\sum v_j^2\ge3$ by parity, and $24D_e\le4Q^{3/2}-3Q^2-1<0$. This just recovers the original problem. Also, [Note 26's formal completion](../../Detection_9/jones-moment-26/arith.md) can force a unit at all internal cuts of a single primitive patch. Any proof must use global realizability or minimality.

## Reproduction and scope

Run from the Detection_10 directory. The PD input is the `det1` output in [Note 26's instructions](../../Detection_9/jones-moment-26/census.md). The controls use repository files from commit `86ed386` or a checkout path supplied as the first argument.

~~~sh
python3 -IB jones-moment-28/profile.py | cmp - jones-moment-28/profiles.txt
python3 -IB jones-moment-28/profile.py /path/to/det1 | cmp - jones-moment-28/small.txt
python3 -IB jones-moment-28/controls.py | cmp - jones-moment-28/controls.txt
~~~

The [crossing review](profile-review.md) independently checks the algebra and the two census computations. The [plat calculations](plan.md) and [unrealizable vectors](exact.md) are separate exploratory notes. No external refereeing, broad priority claim, stricter bound on the number of Jones units or general detection proof is asserted.
