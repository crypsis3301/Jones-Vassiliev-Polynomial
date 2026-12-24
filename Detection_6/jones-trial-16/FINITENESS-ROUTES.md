# Three routes to finiteness of prime Jones units

**Strategy note following Trial 16.** The target is still open. Let a unit mean a classical knot in the three-sphere with normalized ordinary Jones polynomial one. Let $q$ count **oriented, nontrivial prime** units. We allow $q=0$ and $q=\infty$. Distinct mirrors count separately. Forgetting orientation does not affect finiteness.

The inputs are [Trial 16](RESULTS.md), [Trial 15](../jones-visibility.tex) and [the Jones repository at ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76c90e6d98f90120aca6980a79e43abd7a). We use ordinary genus additivity, crossing subadditivity and oriented prime factorization as in the [counting proof](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/ab17fb76c90e6d98f90120aca6980a79e43abd7a/Detection_4/01-counts.tex). The oriented units form the free commutative monoid on the prime units. Indeed, Jones spans add on taking products, and the value and derivative at one force a monomial knot polynomial to be one.

## 1. Count at the exact ordinary genus of a power

Suppose at least one prime unit $P$ exists. Fix **any** such $P$, write $h=g(P)>0$ for its ordinary Seifert genus and $a=c(P)$ for minimal crossing number. Let $F_P(n)$ count oriented units $K$ satisfying

```math
 g(K)=nh,\qquad c(K)\le na+\lceil\sqrt n\rceil .
```

No particular diagram of $K$ needs to exhibit its genus or summands. The powers of $P$ ensure $F_P(n)\ge1$.

**Criterion.** Finiteness of $q$ is equivalent to $F_P(n)\le C n^D$ on some unbounded sequence, with finite constants allowed to depend on $P$. Even this one sequence for one $P$ suffices.

If $q$ is finite, the multiplicities at the other $q-1$ primes are at most $nh$ apiece, and the genus equation fixes the multiplicity at $P$. Thus $F_P(n)\le(nh+1)^{q-1}$.

Conversely, choose any $d$ other distinct oriented prime units $Q_i$ with ordinary genera $g_i$ and crossing costs $a_i$. For integers $k_i\ge0$ use the multiplicities

```math
 m_P=n-\sum_i g_i k_i,\qquad m_{Q_i}=h k_i .
```

They preserve the genus exactly. Their total diagram cost is at most $na+\sum_i(ha_i-ag_i)k_i$. With

```math
 C_d=1+\sum_i\big(g_i+\max(ha_i-ag_i,0)\big)
```

every independent choice $0\le k_i\le\lfloor\sqrt n/C_d\rfloor$ works. The resulting knots are distinct by oriented prime decomposition. Consequently $F_P(n)\ge C_d^{-d} n^{d/2}$. If $q=\infty$, take $d$ arbitrarily large **before** sending $n$ to infinity. No growth assumption about the sequence of prime crossing numbers is required. In particular a bound $O(n^D)$ on a subsequence implies $q\le1+\lfloor 2D\rfloor$ for $D\ge0$.

**Proof target.** Try to bound the number of possible types by polynomially many descriptions after imposing the genus equality. One possible test is to assign each type a bounded list of polynomially bounded integers, and to bound the number of types per list by a fixed polynomial. Unbounded many different diagrams for a single type are harmless. A restriction on the number of free real parameters alone does not control the number of discrete choices.

The earlier [two-budget estimate](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/ab17fb76c90e6d98f90120aca6980a79e43abd7a/Detection_4/jones-unit-counts.tex) uses the genus produced by Seifert's algorithm on a specified diagram. It provides no such polynomial estimate for exact ordinary genus at linear crossing cost. In particular, the allowed excess $\sqrt n$ is relative to drawing $n$ copies of $P$. It does not imply proximity to the minimum crossing number among knots of that genus.

## 2. Separate the two ways infinitely many primes could occur

In the [fixed-diagram-genus theory](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/ab17fb76c90e6d98f90120aca6980a79e43abd7a/Detection_4/04-effective.tex), each prescribed genus admits an algorithm that either lists all units or finds a line of twists giving infinitely many types. The [growth theorem](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/ab17fb76c90e6d98f90120aca6980a79e43abd7a/Detection_4/02-filling.tex) identifies the latter possibility with prime proliferation at bounded diagram genus. Even finiteness at every fixed genus leaves the possibility of isolated primes at increasing genera.

Here is a different split, conditional on the cited tangle results in the project.

1. **Single-site twist rigidity.** At a nonnugatory antiparallel twist site there are never two distinct integer full-twist parameters giving units.
2. **Large prime diagrams.** Beyond some absolute crossing cutoff each prime unit admits a crossing-minimal diagram with a transverse disk containing strictly between zero and all crossings and having only one nonzero coefficient in its relative bracket in the planar matching basis.

Together these assertions are equivalent to finiteness. The first quantifies over all sites, including sites exposed by isotopy. It is necessary by the [two-index prime-family theorem](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/ab17fb76c90e6d98f90120aca6980a79e43abd7a/Detection_4/02b-primefamilies.tex), and the second would be vacuous under finiteness.

For the converse let the disk bracket be a scalar times a matching. The scalar is a signed monomial because it divides the signed monomial bracket of the closed diagram. By [the tangle theorem, Section 11](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/ab17fb76c90e6d98f90120aca6980a79e43abd7a/Detection_4/09-tangles.tex) the first assertion forces the tangle to consist of that matching with local unit knots tied into its arcs. Otherwise a nonconstant single-site family of units would result. The original knot is the connected sum of the exterior closed against the matching and those local knots. Primeness leaves exactly one nontrivial summand. If it comes from the exterior, replace the disk by the crossing-free matching. If it comes from one arc, erase the other arcs and cap the retained one outside the disk. Either drawing is cheaper. Thus the second assertion bounds the crossings of all prime units.

**Proof target.** Under single-site rigidity, seek a size bound for crossing-minimal prime diagrams with at least two matching coefficients on every proper disk and with global polynomial one. The [earlier negative controls](../../Detection_5/jones-trial-11/RESULTS.md) make the distinction between crossing-minimal and locally irreducible diagrams essential. The single-site claim is also strong. The same tangle theorem would imply projective faithfulness of every generic Temperley–Lieb braid map.

## 3. Count summands instead of estimating the entire population

Use the auxiliary additive cost $L(K)=\sum_P m_P c(P)$, where $m_P$ is the multiplicity of the oriented prime $P$. Draw uniformly from oriented units with $L(K)\le N$. Put $\Omega(K)=\sum_P m_P$. Then

```math
 \lim_{N\to\infty}\frac{\mathbb E\Omega(K)}N
 =
 \begin{cases}
 \dfrac{1}{q+1}\displaystyle\sum_P\dfrac1{c(P)} & 0<q<\infty,\\
 0 & q=0\ \text{or}\ q=\infty .
 \end{cases}
```

For finite positive $q$, scaled lattice points fill the simplex $\sum c(P)x_P\le1$, $x_P\ge0$. Its centroid gives the formula. If $q=0$ only the unknot occurs.

For infinite $q$ write $B_L(N)$ for the count. For any fixed $0<\lambda<1$ we have $B_L(\lambda N)/B_L(N)\to0$. Indeed fix $d$ prime axes of costs $a_i$ and put $S=\sum a_i$. The number of vectors of cost at most $x\ge0$ on these axes lies between $x^d/(d!\prod a_i)$ and $(x+S)^d/(d!\prod a_i)$ by adjoining unit cubes. For each fixed assignment of the remaining coordinates with cost $t\le\lambda N$, the ratio of the two counts is at most

```math
 \left(\frac{\lambda N-t+S}{N-t}\right)^d
 \le (\lambda+S/N)^d
```

for large $N$. Sum over assignments, let $N$ tend to infinity, then let $d$ grow. Removing $\lceil\epsilon N\rceil$ copies of a fixed prime now shows $\Pr(m_P\ge\epsilon N)\to0$. Since $m_P/N\le1$, its expectation tends to zero too. There are only finitely many primes of cost at most any fixed $M$. All factors of larger cost together contribute at most $N/M$ to $\Omega$. Let $M$ tend to infinity.

**Proof target.** Under the assumption of at least one nontrivial unit, establish that a positive fraction of these types have linearly many prime factors on some unbounded sequence. This suffices by the displayed limit. The cost is the sum of the prime crossing numbers. A pattern frequency among diagrams or a result about a different sampling law would need a separate comparison to give this conclusion.

## How the routes compare

The [weighted doubling law](dilation.md) is an exact success criterion. The [sparse model](sparse.md) explains why estimates allowing slowly diverging exponents still leave the finiteness question open. The three proposals above supply possible targets for an independent estimate. They do not prove any of the missing bounds. The first keeps arbitrary sparse prime spectra visible in one genus calculation. The second has the most direct connection to the existing diagram machinery. The third would require new control over the distribution of knot types.

These are conditional research arguments checked by separate model instances. No external peer review or formal verification is claimed.
