# Finite sets of levels, even with every cover degree

I used Jones–Vassiliev `1cef0bf` and [Trial 23](../jones-trial-23/RESULTS.md) (manifest `bad36e8d`). Neither [question](CONJECTURE.md) follows from the bounds so far. Here is an obstruction to extending the proposed upper bounds to larger sets of knots.

**Claim.** Fix finite-type order $n\ge2$, an integer $b\ge1$, a finite set of roots of unity and a finite set of odd prime levels $r\ge5$. For one finite group $G$ depending on these data the multiplicative rank of $a_G$ from [growth.md](growth.md) through $X$ crossings is $\gg X^b$ even on prime knots $L$ satisfying all of

* $g(L)=1$, $\Delta_L=1$, $V_L\ne1$,
* agreement with $U$ on every finite-type invariant through order $n$,
* $J_s(L;\zeta)=1$ for **every** reduced color $s$ at the prescribed roots,
* $b_{r,d}(L)=1$ at the prescribed levels for **every** cyclic cover degree $d\ge1$, in the [mixed sum conventions](mixed.md).

## A companion with the required evaluations

Enlarge the root set by the Jones arguments at the specified levels and their conjugates. Take $J$ from [direct.md, §4](direct.md), constructed by a pure braid insertion in the $(n+1)$-st lower central term into an unknot. Its determinant is divisible by five. Choose a large prime $p>3$ coprime to all root orders and a primitive $p$-th root $z$ with $|V_J(z)|\ne1$. This is possible since $V_J(t)V_J(t^{-1})-1$ is nonzero at $-1$. Choose positive $v,w\ge2$ divisible by twice every prescribed order with $v\equiv2w\equiv1\bmod p$. Let $C_{v,\epsilon}$ denote the winding-$v$ cable with $\epsilon=\pm1$ meridional turn. Put
$$
D=C_{v,+}(J)\#C_{v,-}(J),\qquad K=C_{w,+}(D).
$$
Write $U_a=[a]J_{|a|}$ with the signed quantum integer, so $U_{-a}=-U_a$. The [cabling formula](https://arxiv.org/pdf/1501.01574#page=19) gives
$$
 U_a(C_{v,\epsilon}(J))=
 \sum_{k=-(a-1)/2}^{(a-1)/2}
 t^{\epsilon(v(a^2-1)/4-k(vk+1))}U_{2vk+1}(J).
$$
Subtract the same formula on $U$ throughout. Fix a prescribed root $\zeta\ne1$ of order $h$. For odd $a$, all $k$ are integers. At $t=\zeta$ the difference $U_{2vk+1}(J)-[2vk+1]$ vanishes and its derivative is $k$ times a constant independent of $k$. Indeed in [Habiro's expansion (3)](../jones-trial-23/rigidity.md) the first factor $Q_{2vk+1}-Q_1$, $Q_i=t^i+t^{-i}$, has derivative $2vk(1-\zeta^{-2})$ there. After removing it the other factors evaluate independently of $k$. One can truncate uniformly for this derivative since the factor indexed by $h+1$ also vanishes. The signed dimension $[2vk+1](\zeta)$ is one.

Thus both cable differences vanish and their derivatives are proportional with the same constant to $\sum_k k\zeta^{-\epsilon k}$. These sums are opposite by $k\mapsto-k$. Whenever $[a](\zeta)\ne0$, division and multiplicativity give $J_a(D)-1=O((t-\zeta)^2)$ for odd $a$. In the outer cable at any color, even for half-integral $k$, the indices $2wk+1$ are odd and congruent to one modulo $h$, so their dimensions are nonzero. Hence
$$
 U_a(K)-[a]=O((t-\zeta)^2)\quad\text{for every positive }a.
$$
Passing to any zero-framed satellite preserves this order of agreement with the corresponding satellite of $U$. Expand the unreduced color in the annular Chebyshev basis, whose coefficients are Laurent polynomials in the bracket parameter by smoothing and triangular change of basis. Local choices of roots of $t$ are regular at $\zeta$. Dividing by $[s]$ loses at most one order. At $1$ every reduced color is already one.

At $z$ the inner color-two formulas have a zero-dimensional term of absolute label $v-1$, and label $v+1$ gives $V_J(z)$ by Habiro periodicity. The coefficient after reduction is one by the unknot computation. Thus $V_D(z)=V_J(z)^2\ne1$. For outer color three the $k=0$ term cancels on subtraction, the $k=-1$ term has zero dimension, and $k=1$ has label $2w+1\equiv2\bmod p$ and nonzero dimension. Since $[3](z)\ne0$, this proves $J_3(K)\ne1$.

## The two-band satellites

Use $K$ in [growth.md](growth.md) with the second-band choices $H_{\mathbf i}$ from [growth-review.md](growth-review.md). Replacing $K$ by $U$ gives $U$ by compression. Removing the two pure braid insertions in the parallelized construction makes exactly this replacement and preserves order-$n$ invariants by the augmentation-ideal argument of [direct.md, §4](direct.md). Parallelization is a homomorphism on pure braids, the insertion has zero writhe, and the argument by crossing differences allows either orientation on each parallel.

The first-band axis has linking zero with the branch knot. In the $d$-fold cover before infection there are $d$ separate lifts of its solid torus, each replaced by $E(K)$ with the same peripheral convention as for $E(U)$. This follows by restriction of the linking character modulo $d$, just as in [the double-cover proof](growth-review.md). At each selected level the exterior states agree up to phase. Pairing with a solid torus with each allowed colored core computes the unreduced zero-framed colors up to a common normalization. These tests span the dual by the [solid-torus basis and nondegenerate pairing](../jones-trial-22/surgery-review.md), since the filling parametrization is fixed. Gluing therefore preserves the normalized magnitude in every embedding. The starting cover is $S^3$, giving $b_{r,d}=1$.

To verify nonunity, allow full twists on both bands. The ordinary polynomial minus one is bi-affine in
$$
 x=t^{\pm2l}J_3(K),\qquad y=t^{\pm2m}J_3(H)
$$
for twist numbers $l,m$. Indeed expand along the two disjoint axes using only $e_0,e_2$ at each and the [winding-zero twist eigenvalues](../../Detection_6/jones-trial-16/satellite.md). Compression makes the difference vanish on each line $x=1$ and $y=1$ by taking the corresponding band unknotted and untwisted and varying the other twist. Hence it is $c(t)(x-1)(y-1)$ with $c(t)\ne0$, since two unknotted bands with framings $1,1$ give determinant three from the Seifert matrix. At $l=0,m=1$ the first factor is nonzero by construction and the second has derivative $\pm2$ at one by Habiro's formula. Thus every resulting knot is a nonunit.

The finite quotient, count $A+B\prod Q_\ell^{i_\ell}$ and rank proof in [growth-review.md](growth-review.md) require only $K\ne U$. The $J_3=1$ hypothesis there was used to force ordinary unity. This proves the claim. The group can change with the finite data. In particular this does not refute a bound restricted to exact units.

## Check of the scalar obstruction

I independently obtain the [stress example](stress.md) constants. The centered row has variance $4/9$ and lattice span one, so Fourier inversion with $t=u/\sqrt{mn}$ gives $\sqrt{mn}\,p_n\to 3/(4\sqrt\pi)$. Squaring and summing the resulting harmonic weights gives $Z_N\to9\log(2)/(16\pi)$. To check the norm set $A=t^6(f-1)$, reciprocal of formal degree $25$. Then $\|g\|_2^2=[t^{50}]((A+t^6)(A+t^{19}))^2=254859$. I extracted this coefficient by evaluating at $2^{50}$, rounding after division by its fiftieth power and reducing modulo $2^{50}$, valid since the coefficient one-norm is at most $257^4$. Taking $m=\lfloor2N/100\rfloor$ gives the stated exponential lower bound by Parseval and Jensen.

The formal example leaves the rows and higher colors independent. The geometric examples above pass every fixed finite choice of levels but fail polynomial unity. What is missing is control on the **exact** fiber, for instance the upper bound $\liminf E_N^{1/N}\le1$ in [third.md](third.md). Even one exceptional prime with nonconstant third color forces exponential growth by connected powers. A third-color seed would instead force infinitely many prime exceptions. Neither implication supplies a bound on the number of arbitrary exceptional primes.
