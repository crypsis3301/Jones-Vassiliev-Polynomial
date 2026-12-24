# Review of the profile criterion

The [profile argument](profiles.md) passes review, taking the [cover theorem](explore.md) and Trials 15–16 as inputs. The target remains finiteness of all nontrivial prime classical knots with ordinary Jones polynomial one. I used [ab17fb76, Detection 5](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/ab17fb76c90e6d98f90120aca6980a79e43abd7a/Detection_5/jones-dilation.tex) for conventions and the prime-factor criterion.

## Checks

The [nonunit bound](../jones-trial-16/dilation.md) applies at the upper endpoint $2N$ with the very index used throughout the interval. Nonnegativity excludes each nonunit eventually. If $b<d$, multiplicativity puts the remaining points in a hyperplane through zero. Normalizing its largest coefficient to one gives the claimed grid bound uniformly in the normal, including $d=1$.

For $b\ge d$ fix orientations before forming sums. Subadditivity and positive additive genus give the positive diagonal limit $\tau$. The two limits bounding the entire multiplicity box are $3/2\pm\eta(2C-\tau)$, inside $(5/4,7/4)$. The [interval lower bound](../jones-trial-16/interval.md) gives $\liminf Nw_N>0$ uniformly there since $x$ is fixed. Rounding costs at most $\|A\|_\infty/N$ in the image. Enlarging the occupied cells therefore costs a bounded volume factor for $L\le N$. One fixed choice of probes defeats every subsequence for this $d$. For exact genus, a relation among the proposed differences would have coefficients $h$ times the relation coefficients on the $Q_i$ columns, hence all zero before row selection. A nonzero minor then suffices. The added crossing cost is at most $\epsilon\sqrt n\,h\sum_i c(Q_i)$ and the anchor multiplicity is $n-O(\sqrt n)$. Both versions check.

## A single growing evaluation also suffices for the equivalence

Choose any integer sequences $r_N,B_N\to\infty$ with $B_N=o(r_N)$. In the interval definition replace the visibility condition by
```math
 V_K(2^{r_N})=1,\qquad
 \text{each prime summand of }K\text{ has bridge number at most }B_N.
```
Call the cell count $J'$. With the same $b,d$ as in the proposal, if $b<d$ then
```math
 \frac{J'(N,L)}{L^d}\ll_{G,d} L^{-1}+B_N/r_N .
```
If $b\ge d$, the original positive lower bound holds for some fixed probes at every $1\le L\le N$. Thus the same liminf criterion works even with arbitrarily slowly growing evaluation precision in the exponent.

Indeed for a prime $P$ of cost $c$, shift $V_P$ by a monomial to $Q\in\mathbb Z[t]$ with nonzero constant term. The bracket state sum gives $\|Q\|_1\le4^c$. There are $2^c$ states and at most $c+1$ circles in each, since smoothing a crossing increases the number of components by at most one. Normalization only shifts and changes sign. If $P$ is a nonunit, $k=\deg Q\ge1$. For $r\ge2c+2$ and $T=2^r$,
```math
 |Q(T)|\ge T^{k-1}(T-4^c)>4^c,\qquad
 v_2(Q(T))=v_2(Q(0))\le2c .
```
Thus $V_P(T)$ cannot be a unit in $\mathbb Z[1/2]$. A product equal to one in that ring requires every factor to be invertible.

Every surviving nonunit factor therefore costs at least $(r_N-1)/2$. The [total crossing bound used in Trial 16](../jones-trial-16/interval.md) gives at most $608N/(r_N-1)$ such factors, counting repetitions. A bridge diagram supplies meridional generators on the overbridges, since the Wirtinger relations determine the successive labels on each underbridge. Hence the cover coloring formula bounds each count by $(3|G|^3)^{B_N}$. After division by $N$ the combined nonunit contribution has norm $O_G(B_N/r_N)$. When $b<d$ the resulting points lie in a tube of this radius about the unit hyperplane. The same grid argument allows $O_{G,d}(1+LB_N/r_N)$ intervals per projected cell. The lower bound survives since every fixed finite list of unit primes eventually satisfies the bridge restriction.

### All knots with a rescaled profile

The coordinator's modification drops the bridge restriction. Count cells for
```math
 \frac1N\sum_{P\mid K}\frac{a(P)}{\sqrt{c(P)}}
```
with repetitions, using only $V_K(2^{r_N})=1$ in the crossing interval. The Wirtinger bound gives $\|a(P)\|_\infty\ll_G c(P)$, so all profiles remain in a fixed box by the total crossing bound. On nonunit factors $\sqrt{c(P)}\le c(P)\sqrt{2/(r_N-1)}$, hence their combined normalized contribution is $O_G(r_N^{-1/2})$. For $b<d$ the occupied fraction is $O_{G,d}(L^{-1}+r_N^{-1/2})$, since rescaling leaves the unit span unchanged. For $b\ge d$ the witness matrix is multiplied on the right by an invertible positive diagonal matrix. The same rounding proof applies to this real matrix. This version requires the prime decomposition and individual crossing costs.

## Strategic assessment

This removes the need to control multiplicities per cell and even to evaluate the entire polynomial in the criterion. It excludes no infinite family of actual units. The same missing uniform dimension bound persists, since every finite list of genuine prime units survives. The [finite-test examples](finite-tests.md) use fixed roots of unity and bounded bridge number. The estimate above shows that sums of their nonunit members passing the growing evaluation collapse to the origin for every fixed probe.

A discriminating next test for the original unscaled counts is to remove the bridge restriction and bound the normalized contribution of the surviving nonunit factors. For each fixed $G$, it suffices to show $\log A_G(P)=o(c(P))$ uniformly as $r\to\infty$ over nonunit primes with $V_P(2^r)\in\mathbb Z[1/2]^\times$. The total crossing bound then gives the same shrinking tube. A sequence with positive lower ratio would refute that proposed estimate. Even a proof would address only the nonunit contribution.
