# Uniform targets and crossing intervals

I reviewed the fixed-target Theorem 2 in [simultaneous-tests.tex](simultaneous-tests.tex) against [the round target](target.md), based on revision `86ed386` and local Notes 1–26. This review uses the cyclic construction, its product identity, the three fixed prime slots, the binary tangles and the satellite tests of that draft. I checked the extra geometric and quantitative steps needed when the target varies. In particular, there is no need for a target-dependent threshold in the range below.

## Statement

Let $K$ be any oriented knot in the oriented three-sphere. Count its nontrivial prime factors $H$ with multiplicity and put
$$
M(K)=\sum_H c(H),\qquad M(U)=0,\qquad R=N-M(K).
$$
For every $0<\eta<1$ there are constants $b>0$ and $R_0$ depending only on $\eta$ such that for **every** $K,N$ with $R\ge R_0$ there are at least $e^{bR}$ oriented prime types $J$ satisfying
$$
 (1-\eta)R\le \operatorname{span}_t V_J\le c(J)\le N.
$$
Their ordinary Jones polynomials are pairwise distinct and differ from $V_K$. All tests in Theorem 2 hold with $R$ in the lower-bound scales. Explicitly, for every common preferred-framing pattern $Q$, the satellites agree on finite type invariants through degree $bR$, on Jones values at parameters of order at most $b\sqrt R$ in every field, on Jones values at all units of every finite commutative unital ring of size at most $b\sqrt{R\log R}$, and on counts of homomorphisms from the knot group into each finite group $G$ with $\exp(G/Z(G))\le b\sqrt R$. The ordinary polynomials agree through Taylor degree $bR$ at both $1$ and $-1$. As in the draft one can simultaneously prescribe additional orders of total cost at most $bR$.

If $R\ge\epsilon N$ for fixed $\epsilon>0$, decrease $b$ to recover the scales in $N$, uniformly. This includes all prime targets $c(K)\le(1-\epsilon)N$. For arbitrary targets, [Lackenby, Theorem 1.1](https://arxiv.org/pdf/0805.4706#page=1) gives $M(K)\le152c(K)$ for oriented sums of any length. Thus one can take any fixed $\delta<1/152$ in $c(K)\le\delta N$, for example $1/304$. The stronger inequality stated in [Qiu–Wang, preprint v2, Theorem 1.1](https://arxiv.org/pdf/2407.10467v2#page=2) would allow every $\delta<1/16$. The argument here only needs Lackenby's theorem. No additivity assumption is used.

For every fixed target this also gives the interval $[(1-\rho)N,N]$ for any fixed $0<\rho<1$, using $\eta=\rho/2$ and $M(K)\le \rho N/2$ for sufficiently large $N$. For a varying target the lower endpoint furnished here is measured in $R$.

## Opening a prime factor without adding crossings

Use a minimum diagram of $H$ on an oriented projection sphere. Use the usual Wirtinger basing from above, with generators on arcs between underpasses. At some crossing the overpassing generator $x$ and incoming underpassing generator $y$ fail to commute. Otherwise at every underpass the exiting generator $x^{\pm1}yx^{\mp1}$ equals the entering one. Following the one component equates all generators, impossible for a nontrivial knot. The outgoing underpassing generator at the chosen crossing also fails to commute with $x$. The group inputs are the [Wirtinger presentation](https://users.monash.edu/~jpurcell/book/HypKnotTheory.pdf#page=329) and the [cyclic group criterion for the unknot](https://stanford.edu/~sfh/knot.pdf#page=68).

Use one of the two opposite sectors bounded by one incoming and one outgoing half-edge. A thin disk $D$ across the sector cuts two short arcs, one from each edge, avoiding the crossing itself and all other edges. They are disjoint planar caps. The complement $E$ of its interior in the projection sphere is a disk containing all $c(H)$ crossings.

**Based loops.** Thicken $D$ in the height direction, taking the upper face above the whole diagram. From a common point just inside this face run above each arc and then straight down to a small meridian. Both loops lie entirely in this cap ball off the knot. This computes the two Wirtinger generators up to simultaneous change of basepoint, since the routes in the empty upper region are homotopic there. In particular the cap loops do not commute in the full knot group. Meridians chosen only up to separate conjugacy would not suffice.

**Marking the ends.** Read $\partial E$ counterclockwise, beginning just before a consecutive pair of ends belonging to one cap. Mark each end by entry into or exit from $E$. Each cap contributes opposite signs. The two ends nearest the crossing are adjacent, one entering $E$ toward the crossing and one leaving it from the crossing. Hence the four signs alternate. A half turn carries the sector to the opposite mixed sector and reverses all arrows relative to the rotated edges. Changing which cap is read first shifts the list by two. Thus one of the sectors gives entry, exit, entry, exit. Send these ends in order to lower left, lower right, upper right, upper left by an orientation-preserving identification of $E$ with a rectangle. Each arc must join different caps since $H$ is connected. Each runs from an entry to an exit, forcing the identity through matching with left strand upward. Capping recovers the given oriented knot. The identification preserves the crossing information and costs nothing.

**Local knots.** A ball carrying a nontrivial local knot in the opened tangle would split off a nontrivial summand of $H$. By primeness the complementary one-string tangle closes to the unknot, hence is a trivial arc in a ball. For the latter fact one may intersect an unknot disk with the splitting sphere, remove circle components by innermost disk surgery, and use the remaining arc of intersection to cut off a boundary-parallelism disk. The exterior of the trivial arc has cyclic fundamental group. It contains both cap loops including their common basepoint. Their images in the full group would commute, a contradiction.

Stack these boxes without extra crossings. In the cap closure each joining disk extends in the empty exterior to a two-point sphere, giving the sum of the oriented closures. There are no target boxes for $U$. The remaining fixed slots, the word slot and the extra slot below have unknot cap closures. Such a slot cannot have a nontrivial local knot. The draft's branched-cover argument still has its three fixed prime slots, irrespective of how many other slots are rational. Thus the output primeness argument is unchanged.

## A short proof of the linear lower bound

For the original linear lower bound on $c(J)$ one can omit the extra slot below. The cost beyond $M(K)$ is bounded by $Cm$ for a universal constant $C$ and all sufficiently large $m$, even including the optional prescribed orders of total cost $\le m$. Take $m=\lfloor R/C\rfloor$. By the cycle identity any two different outputs have a nonzero Jones difference vanishing to order at least $k\ge m$ at $1$. A knot of crossing number $c$ has all ordinary exponents in $[-3c/2,3c/2]$ by the draft's raw bracket and writhe estimate. Two outputs with $c<m/3$ would have a nonzero difference of span less than $m$, a contradiction. Discard at most one. This comparison removes every restriction involving the size of the support of $V_K$.

## A large span at almost one crossing per degree

For the stronger interval, insert one additional common two-string slot
$$
 P_n=F_0(\sigma_1^{2n}),\qquad n\ge1,
$$
where the braid inside $F_0$ is on two strands. Its cap closure before applying $F_0$ is the unknot, by sliding the cap past the twists. The matching is through and the orientations are opposite. The derivation of the affine formula for $F_0$ in the draft only needs these conditions. The cap argument there gives an unknot again. The cost is $2n+9$.

With $x=A^4=t^{-1}$ the braid has raw through coefficient $A^{2n}$ and writhe $-2n$. Its corrected through coefficient is $A^{8n}=x^{2n}$. Thus
$$
 a_{P_n}=1-m_0+m_0 x^{2n},\qquad m_0=(1-x)(1+x^2).
$$
The lowest $x$ exponent is $1$ and the highest is $2n+3$, irrespective of overlaps in the middle. Its span in $t$ is $s=2n+2$.

Let $a_*$ denote the product of the through coefficients of the target and three fixed slots and $a_w$ the through coefficient of a length-$m$ word. All are Laurent in $t$ by the draft's cycle identity and grouping of powers of $A$ for a through tangle. Also $a_*(1)=1$. For two different words $w,w'$ the cycle identity gives
$$
 V_{J_w}-V_{J_{w'}}=a_* a_{P_n}(a_w-a_{w'})
 \big((-u)^k+u\big)\prod_i p_{n_i}.
$$
Every factor is nonzero. Laurent span adds under products, so every pair difference has span at least $s$. This avoids any assumption about cancellation against $V_K$.

For completeness $\operatorname{span}_t V_J\le c(J)$. In a connected minimum diagram write $s_A,s_B$ for the two uniform state circle counts. Each smoothing change gains at most one circle while losing two units of the relevant $A$ degree. Hence the raw bracket has $A$-span at most $2c+2(s_A+s_B-2)$. The connected surface with one saddle per crossing between the uniform states and disks capping both families of circles has Euler characteristic $s_A+s_B-c\le2$. Division by four gives the claimed ordinary span, unchanged by writhe normalization.

**At most two outputs have ordinary span below $s$.** Write $V_{J_w}=V_K+P a_w$ with the common nonzero Laurent factor $P=a_*a_{P_n}((-u)^k+u)\prod_i p_{n_i}$. By additivity of span,
$$
 \operatorname{span}_t P\ge s+2k+\sum_i(3n_i-2)
 =s+3\sum_i n_i\ge s+6m.
$$
Here $k\ge2$ and the list includes $m$ copies of $2$. The affine recursion shows that each $a_w$ is a polynomial in $x=t^{-1}$ of degree at most $6m$ because the two slopes have degrees $3$ and $6$ and the common intercept has degree $3$.

Suppose three outputs have span $<s$. Their minimum $t$ exponents are distinct since otherwise a pair difference has span $<s$. Order them as $l_1<l_2<l_3$. Subtract the third polynomial from each of the first two. The resulting minimum exponents $l_1,l_2$ both lie in $[v-6m,v]$ where $v$ is the minimum exponent of $P$, by factoring each difference as $P(a_w-a_{w'})$. Thus the first two polynomials together fit in an interval of length $<s+6m$. Their difference must have span at least $\operatorname{span}_t P\ge s+6m$, a contradiction. This argument is independent of the size and location of the target's support and also excludes $V_J=1$ among the retained outputs.

Choose $C$ as above and $m=\lfloor\eta R/(2C)\rfloor$, then $n=\lfloor(R-Cm-9)/2\rfloor$. For sufficiently large $R$, we have $n\ge1$, total crossing cost at most $M(K)+Cm+2n+9\le N$, and $s\ge(1-\eta)R$. At least $2^m-2$ outputs remain. This exceeds $e^{bR}$ after choosing $b>0$ small in terms of $\eta$. The test depths are unchanged because the new slot is common, has the required matching and caps to the unknot. In particular $k\ge m$, at least $m$ block indices are even, and $\lfloor\sqrt m\rfloor,\lfloor\sqrt{m\log m}\rfloor$ dominate $b\sqrt R,b\sqrt{R\log R}$ for sufficiently small $b$.

## Checks and limits

As a check independent of the affine calculation, I expanded the diagrams for $1\le n\le40$ via [binary_check.py](binary_check.py) and [cycle_check.py](cycle_check.py). All forty gave the predicted crossing count, one capped component, writhe $-2n-1$, capped Jones polynomial one and the stated through polynomial. This finite check does not establish isotopy. The cap argument supplies that step. The check is reproducible from this directory with the following Python body.

```python
from runpy import run_path
globals().update(run_path("binary_check.py"))
for n in range(1, 41):
    tangle = binary([(1, 0)] * (2*n), 0)
    c = cap(tangle)
    assert topology(c) == (1, -2*n-1)
    assert jones(c) == one
    assert sum(type(op) == int for op, i in tangle) == 2*n+9
    measured = normalize(smooth(start(2)+tangle)[(3, 2, 1, 0)], -2*n-1)
    assert measured == add(add(one, m0, -1), mul(m0, {8*n: 1}))
    assert max(measured)-min(measured) == 4*(2*n+2)
```

The statement gives no exact crossing number. It does not cover every composite target with $c(K)\le(1-\epsilon)N$ unless one also controls $M(K)$. In every case $V_J-V_K$ is nonzero. Exact Jones unknot detection and finiteness of prime exceptions remain open.
