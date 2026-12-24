# Trial 17 — finiteness of the prime Jones fiber

**Open.** We have no proof that only finitely many nontrivial prime classical knots in the three-sphere have ordinary normalized Jones polynomial one. We also have no counterexample to detection. We call such polynomial-one knots units and count oriented nontrivial prime units by $q$, allowing zero and infinity and distinguishing distinct mirrors. All conclusions on finiteness are independent of orientation conventions.

The main change from [Trial 16](../jones-trial-16/FINITENESS-ROUTES.md) is that one can test finiteness by counting **different integers** furnished by a finite group, with no control on how many knots produce each integer. Combining this with the weighted interval gives a test of occupied volume. A separate diagram count improves the exponential estimate. The missing uniform bound for genuine Jones units remains substantial.

## 1. One fixed cover, one group at a time

Write $Y_3(K)$ for the triple cyclic branched cover, and for each finite group $G$ put
```math
 A_G(K)=|\mathrm{Hom}(\pi_1Y_3(K),G)|.
```
These are unweighted homomorphism counts. They multiply on connected sums. They can also be obtained by Wirtinger colorings of the knot with a specified meridian image in a wreath product.

**Prime finiteness is equivalent to the existence of a finite constant $B$ such that for every finite group $G$, at most $B$ different integers $A_G(P)$ occur on all the prime units $P$.** The bound must be independent of the group. A version with multiplicative rank in place of the number of different values is also equivalent. In either version one may first remove all prime powers dividing the count whose underlying primes divide $|G|$, and even those supported on any fixed finite list of additional primes.

More precisely the supremum of either quantity over $G$ is the number $b$ of different profinite completions of triple cover groups on these primes. The same holds at any fixed odd prime cover degree. The [single-group proof](explore.md) uses [Boileau–Paoluzzi](https://arxiv.org/pdf/math/0702783#page=2) and [Xu](https://arxiv.org/pdf/2410.16002#page=20) to obtain finite fibers and recover the summands of closed covers. A lifting argument with a regular representation removes specified primes from consideration. A product of finite groups then gives a single group with multiplicatively independent counts on any finite list of distinct completed groups. The integer $b$ need not count oriented primes individually.

**Weaker estimate sufficient on an exact genus.** If a prime unit $P$ exists, let $h=g(P)>0$ be its ordinary Seifert genus and $a=c(P)$ its minimal crossing number. In the slice
```math
             g(K)=nh,\qquad c(K)\le na+\lceil\sqrt n\rceil,\qquad V_K=1
```
let $N_G(n)$ count distinct values of $A_G$. It is enough that for some finite $D$, every fixed $G$ satisfies $N_G(n)=O_G(n^D)$ on some unbounded sequence, **even if the sequence depends on $G$**. Infinitely many prime units would supply, for each $d$, a single fixed group with at least a constant times $n^{d/2}$ different values for all large $n$. The construction replaces copies of $P$ by genus-equivalent groups of other prime units.

## 2. Connecting the two asymptotic arguments

Use the original [weighted interval](../jones-trial-16/interval.md) of all knots with $N<c(K)\le 2N$ and the summand $w_N(K)=y_K e^{-y_K}$ in $Z_N$. Retain the types with $Nw_N(K)\ge 1/\log(N+2)$. Fix $d$ primes $p_i$ outside the divisors of $|G|$. Record the point
```math
 \frac{1}{N}\big(v_{p_1} A_G(K),\ldots,v_{p_d} A_G(K)\big)
```
where $v_p$ counts factors of $p$ in a positive integer. Count grid cubes of side $1/L$ meeting the points, calling the answer $J(N,L)$.

The [profile theorem](profiles.md) gives the following alternatives, uniformly for $1\le L\le N$ at large $N$.

| Hypothesis | Occupied cells |
|---|---|
| $b<d$ | Every fixed choice gives $O_{G,d}(L^{d-1})$ |
| $b\ge d$ | Some fixed choice gives $\ge cL^d$ for a constant $c>0$ |

In the second case a whole box of prime multiplicities fits in the interval, even without additive crossing numbers. The weighted cutoff retains that box. Thus at $L=\lfloor\log(N+2)\rfloor$ it suffices to show that for **one** $d$ the lower limit of $J(N,L)/L^d$ is zero for every fixed choice of probes. This estimate allows an arbitrary population within each cell. No such upper bound follows from our present estimates.

A [second version](profiles-review.md) needs just one value $V_K(2^{r_N})=1$ with positive integers $r_N\to\infty$ as slowly as desired, in place of the weight cutoff. It divides each prime factor's vector by $\sqrt{c(P)}$ before adding, so it requires the factorization and the individual crossing numbers. Every surviving nonunit prime factor costs at least $(r_N-1)/2$ crossings. Their total contribution after normalization is $O_G(r_N^{-1/2})$. The genuine unit directions remain independent after this scaling. This controls contamination by nonunits, leaving genuine units as the unresolved case.

## 3. Exact ordinary genus with no extra crossings

For $q>0$ put $\alpha=\inf c(R)/g(R)$ over **all nontrivial units**, including composites. If $a/h>\alpha$, or if all prime units have identical crossing-to-genus ratio, the count
```math
 E_P(n)=\#\{K: V_K=1,\ g(K)=nh,\ c(K)\le na\}
```
satisfies for every fixed $\lambda>1$
```math
 \frac{E_P(\lfloor\lambda n\rfloor)}{E_P(n)}
       \longrightarrow \lambda^{q-1}.
```
The limit is infinite for infinite $q$. At least one such $P$ exists whenever $q>0$. For finite positive $q$ one has $E_P(n)\sim C_P n^{q-1}$ with $C_P>0$. This matches the unshifted asymptotic ratio of $Z_N$ from Trial 16. The [proof](slices.md) explains why an arbitrary cheapest prime cannot be used without qualification when removing the extra crossings.

The [diagram count](genus.md) yields
```math
 \sum_K d^{-c(K)}u^{c(K)-2g(K)}<\infty
```
over all oriented knot types for $(d,u)=(9.95,1),(9.90,3/4),(9.85,1/2),(9.80,1/4)$. In particular there are $o(9.95^N)$ through $N$ crossings. Trial 16 gave $o(10.1^N)$ on units. The improvement couples the crossing choices on triangular regions of arbitrarily large polyhedral templates by maximizing a checkerboard face count, then uses a tree enumeration. It applies even without the Jones condition. An exponential estimate permits infinitely many sparse prime directions. Further small reductions of the base alone would leave this issue.

## 4. What the local argument forces

A nonnugatory antiparallel site with two unit twist parameters would force exponentially many bounded-genus prime units by [Trial 16](../jones-trial-16/satellite.md). The [transfer to the genus slice](slices.md) shows for every $P$ and $s=\lceil\sqrt n\rceil$ that
```math
 \liminf_n \frac{\log F_P(n;s)}{(a-h\alpha)n+s}\ge \frac{\log 2}{4},
 \quad
 F_P(n;s)=\#\{K:V_K=1,\ g(K)=nh,\ c(K)\le na+s\}.
```
This also works for $s=0$ when $a-h\alpha>0$. The same lower bound holds for the largest group of knots in the slice agreeing on their Alexander polynomial and the homomorphism counts for a growing list of small groups. The [review](slices-review.md) gives an all-covering-degree version.

Conversely assume single-site rigidity, which says no such nonnugatory site has two unit twist parameters. In every minimum diagram of a prime unit with $C$ crossings, at least
```math
             \binom{2C}{2}-2C\lfloor C/3\rfloor
```
unordered edge pairs admit no other unit twist along an upper or lower bridge. These are marked pairs, not a count of distinct knot types. The [simultaneous disk inequalities](disks.md) apply even to a common chord in a relative bracket containing many matchings. Such arcs must project simply, disjointly and minimize total intersections against the remaining strands. The [review](disks-review.md) specifies general position for the competing paths and extends the result to ordered systems of overlapping disks. Neither rigidity nor an obligation for every sufficiently large prime diagram to violate these inequalities has been proved.

## 5. A limit on weaker attacks

For any positive integers $D,m$, at all large crossing budgets $X$ there are $\gg X^D$ distinct hyperbolic prime knots with bounded ordinary genus and bridge number, trivial Alexander polynomial and the unknot's finite-type data through order $m$. They have $V(-1)=1$, and $V-1$ vanishes to order at least $m$ at every root of unity of order at most $(\log_2 X)/8$ other than $-1$. On **every cyclic branched cover**, all homomorphisms into every group of order at most $(\log_2 X)/8$ are trivial. More general targets are covered in the [verification](finite-tests-review.md). Constants may depend on $D,m$. The lists of knots can change with $X$.

The [construction](finite-tests.md) starts with [Kalfagianni's Brunnian links](https://users.math.msu.edu/users/kalfagia/RTW6.pdf#page=3) and uses [long filling rigidity](https://arxiv.org/pdf/1907.13502#page=50). It leaves a full Laurent factor undetermined. We have no evidence here that any example is a nontrivial unit. The negative result is that passing all the listed tests still permits an unbounded rank as the group varies. Eventual triviality for each fixed small group along a sequence cannot substitute for a uniform estimate over the whole set.

## Next mathematical question and record

The strongest target to test next is an upper bound on occupied volume from the **full ordinary Jones identity**. One precise form would force the valuation vectors of prime units into a proper rational hyperplane for every group and every choice of $d$ primes, with one $d$ valid throughout. The dimension requirement is equivalent to finiteness and remains the hard step. The current argument does not relate the signed Jones state sum to those independent coloring counts strongly enough to prove it. Local twist estimates supply necessary conditions, and the finite-test construction limits the use of special values in place of the identity.

The frozen Jones source was [ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76c90e6d98f90120aca6980a79e43abd7a). Each argument has a fresh independent model review, linked below. The reviews check the proposed deductions using the cited project and literature inputs. They are neither formal verification nor external peer review.

| Proof | Review |
|---|---|
| [One finite group](explore.md) | [Cover topology and algebra](explore-review.md) |
| [Weighted and genus profiles](profiles.md) | [Reconstruction and single evaluation](profiles-review.md) |
| [Exact-genus dilation](slices.md) | [Volume, dilation and fibers](slices-review.md) |
| [Counting](genus.md) | [Tree correspondence and arithmetic](genus-review.md) |
| [Conditional diagram geometry](disks.md) | [Topology and ordered overlap](disks-review.md) |
| [Finite-test examples](finite-tests.md) | [Growing tests at all degrees](finite-tests-review.md) |

Run `python3 -IB jones-trial-17/check.py` from the `Detection_6` directory. The script checks two coefficient recursions, all four rational margins, the closure test on 23,713 ordered rooted trees through ten nodes, and finite arithmetic examples. It does not check the topological inputs or prove the dimension estimate.
