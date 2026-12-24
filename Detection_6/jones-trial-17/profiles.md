# Seeing a full-dimensional set in the weighted Jones interval

The target is finiteness of the prime unit set. A unit means a classical knot with ordinary Jones polynomial one. Use the [single-group result](explore.md) for the triple cyclic branched cover and the [weighted interval](../jones-trial-16/interval.md) from the baseline [ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76c90e6d98f90120aca6980a79e43abd7a) and local Trials 15 and 16.

Fix a positive integer $d$, a finite group $G$, and $d$ different rational primes $p_i$ not dividing $|G|$. Write
```math
 a(K)=\big(v_{p_i}|\mathrm{Hom}(\pi_1Y_3(K),G)|\big)_{i=1}^d .
```
The coordinates add on connected sums. For the interval $N<c(K)\le 2N$ put
```math
 n=256[2(2N+1)]^6,\quad y=n p_n(K)^2,\quad w_N(K)=y e^{-y}.
```
Here $p_n(K)$ is the probability that a half-quantum row sampled according to reduced mod-two Khovanov rank has nonzero Jones coefficient, for the connected sum of $n$ mirror pairs of $K$. In the following test use **all** unoriented knot types in the interval, distinguishing distinct mirrors.

Form the finite set of points
```math
 \mathcal X_N=\{a(K)/N:\ N<c(K)\le2N,\quad N w_N(K)\ge1/\log(N+2)\}.
```
The test counts locations, regardless of the number of knots at each location. The sets lie in a fixed box depending only on $G,d$. Indeed the coloring formula in [the cover proof](explore.md) bounds the count by $(3|G|^3)^{2N}$ using at most $2N$ Wirtinger generators. For an integer $1\le L\le N$, let $J(N,L)$ count half-open grid cubes of side $1/L$ meeting $\mathcal X_N$.

## Dichotomy

Let $b$ count distinct profinite completions of triple branched cover groups among the nontrivial prime units, up to isomorphism. This can be smaller than the oriented prime count. The cover theorem gives $b<\infty$ exactly when the prime unit set is finite.

* If $b<d$, every fixed choice of tests satisfies $J(N,L)=O_{G,d}(L^{d-1})$ uniformly in $L$ for all sufficiently large $N$.
* If $b\ge d$, some fixed choice has $J(N,L)\ge cL^d$ for all $1\le L\le N$ and all sufficiently large $N$, with $c>0$. In fact there is a fixed open box in $\mathbb R^d$ in which $\mathcal X_N$ comes within $O(1/N)$ of every point at every sufficiently large $N$.

Consequently choose **any** $L_N\to\infty$ with $L_N\le N$, for instance $\lfloor\log(N+2)\rfloor$. Finiteness is equivalent to the existence of a single $d$ such that
```math
 \text{for every fixed }G,p_1,\ldots,p_d,\qquad
 \liminf_N\frac{J(N,L_N)}{L_N^d}=0 .
```
The sequence realizing the lower limit may depend on all the tests. No bound on the total number of knots per cell, their cumulative weight or their diagram multiplicities is required.

## Proof

For all large $N$, nonunits are absent from $\mathcal X_N$, by the uniform $O(\exp(-cN^2))$ estimate on their total weight in [Trial 16](../jones-trial-16/dilation.md). Every prime summand of a unit is a unit. Thus the vectors lie in the span of at most $b$ generating vectors when $b$ is finite. If $b<d$ that span is in a hyperplane. Solve the hyperplane equation for a coordinate whose normal coefficient has maximum absolute value. Over each grid cube in the other coordinates, that coordinate varies by at most $(d-1)/L$, meeting at most $d+1$ intervals. This proves the first estimate.

Otherwise choose $d$ primes $P_i$ representing distinct completed groups. The cover theorem supplies a single $G$ and a nonsingular $d\times d$ matrix $A$ with columns $a(P_i)$ by choosing $d$ independent valuation rows away from the order of $G$. The knots
```math
 K(v)=\mathop{\#}_{i=1}^d P_i^{\# v_i},\qquad v\in\mathbb N_0^d
```
have test vectors $Av$. We need a whole box of admissible multiplicities at each scale. Write $\mathbf1=(1,\ldots,1)$ and $C=\sum_i c(P_i)$. By subadditivity,
```math
 \tau=\lim_{j\to\infty}c(K(j\mathbf1))/j
```
exists, with $0<2\sum_i g(P_i)\le\tau\le C$ by genus additivity. Let $u=3/(2\tau)$ and choose $0<\eta<u/2$ with $2\eta C<1/4$. Set $j_\pm=\lfloor (u\pm\eta)N\rfloor$. Whenever $j_-\mathbf1\le v\le j_+\mathbf1$ coordinatewise, subadditivity in the two directions gives
```math
 c(K(j_+\mathbf1))-(j_+-j_-)C
 \ \le c(K(v))\le\
 c(K(j_-\mathbf1))+(j_+-j_-)C.
```
The extreme terms divided by $N$ have limits strictly between one and two. Thus all of this integer box is in the required interval for large $N$. No monotonicity of minimal crossing cost is used.

All factors have cost at most $x=\max_i c(P_i)$. The variance and weight estimate in [Trial 16, §1](../jones-trial-16/interval.md#1-a-bound-that-can-be-inverted-at-a-single-scale) gives $w_N(K(v))\ge z(1-z)$ for $z=0.274^2/(76Nx)$ at these budgets. In particular all these points pass the threshold for large $N$. The points $Av/N$ have mesh $O_A(1/N)$ throughout the image of the smaller box $(u-\eta/2,u+\eta/2)^d$ under $A$, by rounding the preimage. This open image contains a fixed open box. Enlarging every occupied grid cube by $O_A(1/N)$ in each direction covers that box. Each enlarged cube has volume at most a constant times $L^{-d}$ since $L\le N$. This proves the second estimate.

## The exact-genus version

Given **any** prime unit $P$ with $h=g(P)$ and $a_0=c(P)$, use the original window $g(K)=nh$, $c(K)\le na_0+\lceil\sqrt n\rceil$ with units only. Retain vectors
```math
 \frac{a(K)-n a(P)}{\sqrt n}\ \in[-1,1]^d .
```
Under finiteness some fixed $d$ gives vanishing occupied fraction at all resolutions $L_n\to\infty$ by the same hyperplane proof. Under infinitely many primes, for each $d$ choose $Q_1,\ldots,Q_d$ with types distinct from each other and $P$. Use a group giving independent counts on all $d+1$ types. The $d$ differences $h a(Q_i)-g(Q_i)a(P)$ are independent after selecting suitable $d$ rows, because the original $d+1$ columns were independent with all rows available. The multiplicities $hk_i$ on $Q_i$ and $n-\sum g(Q_i)k_i$ on $P$, for $0\le k_i\le\epsilon\sqrt n$ and fixed sufficiently small $\epsilon>0$, now give a box by exactly the preceding rounding argument. Shrink $\epsilon$ both to respect the crossing budget by subadditivity and to keep all displayed vectors in the cube. The occupied fraction stays bounded below at every $L_n\le\sqrt n$ for these fixed probes. This can test an anchor regardless of the ratio condition in [the zero-slack theorem](slices.md).

These implications give no estimate forcing the small occupied fraction from $V=1$. In particular the ambient grid bound $O(L^d)$ is attained whenever $d$ independent prime directions exist. The [finite-test construction](finite-tests.md) explains why using just finitely many prescribed evaluations as a replacement for the full Jones condition is inadequate.
