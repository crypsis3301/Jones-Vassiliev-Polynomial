# Trial 23. What the full tower can tell us about a knot

**Detection and finiteness of prime exceptions remain open.** The unmarked cyclic covers recover the squared magnitudes of higher Jones colors at roots of unity. We give two global tests that force all colors to equal one. One uses [a nested sequence of covers](#a-test-using-just-one-nested-tower). The other [combines recurrence and growth](#combining-recurrence-and-growth) and allows the bound on size to vary with the level. The ordinary Jones identity has yet to supply either test.

Let $Y_d(K)$ be the $d$-fold cyclic branched cover of the three-sphere along an arbitrary classical knot. If $d$ divides $e$ there is a natural map from $Y_e(K)$ to $Y_d(K)$. A unit means a knot with ordinary Jones polynomial $V_K=1$ identically, with the unknot included. As before, count oriented prime types.

## A test using just one nested tower

Consider the tower
$$
 \cdots\longrightarrow Y_{24}(K)\longrightarrow Y_6(K)
       \longrightarrow Y_2(K)\longrightarrow S^3 .
$$
For a prime level $r\ge5$, take the sphere-normalized $SO(3)$ quantum invariant of $Y_d(K)$. Let $b_{r,d}$ be the largest absolute value among its algebraic conjugates. The use of **all** conjugates matters. Values of one describe agreement of invariant magnitudes with the sphere. They do not assert that a cover is homeomorphic to the sphere. For every such $r$ the following limit exists, allowing infinity.
$$
                   H_r(K)=\lim_{i\to\infty} b_{r,i!}(K).
$$
Any degree sequence tending to infinity in which each integer eventually divides every term works in place of $i!$. This includes very sparse subsequences of the factorial tower. Powers of a single fixed prime do not meet that condition.

**Dichotomy.** Exactly one of the following holds for a fixed knot.

* $H_r(K)$ tends to infinity as $r$ tends to infinity through primes.
* Every $b_{r,d}(K)$ equals one, at every prime level $r\ge5$ and every degree $d$. Also $\Delta_K=1$ and **all** its reduced colored Jones polynomials $J_n(K)$ are identically one.

Equivalently a single finite bound on $H_r$ along any unbounded sequence of prime levels forces the second alternative. This holds without assuming ordinary unity. In particular any one level and degree with $b_{r,d}\ne1$ forces the first alternative. [Proof of the dichotomy](spectrum.md) · [Passage to the factorial tower](nested.md) · [Independent review](spectrum-review.md).

**Why the levels and the degrees both matter.** At each level the invariants are power sums of eigenvalues of a fixed set of operators obtained by cutting zero surgery on the knot. Iterating a covering step raises those eigenvalues to powers. Bounded values on a cofinal sequence force them to be roots of unity or zero. The weights are positive in one embedding, so boundedness at infinitely many levels leaves a bounded number of terms near the ends of the allowed label range. Reduction at each prime then forces the Alexander polynomial to be trivial.

At this point every cyclic cover is an integral homology sphere. The Taylor coefficients of its unified quantum invariant are integers. After a common degree multiplier, a coefficient of order $l$ in the squared absolute value varies modulo the level as a polynomial of degree at most $l$ in the remaining degree multiplier. Finite differences extrapolate this polynomial to zero. No degree-zero cover is postulated. Integrality of the resulting square root substitution excludes mixing the two ends of the label range. The only surviving contribution is the one for the unknot. The key calculation is [Section 3 of the proof](spectrum.md#3-extrapolation-to-degree-zero).

## What this means for prime finiteness

A nontrivial knot in the second alternative would give infinitely many prime units. Indeed $J_3=1$ makes the winding-two slope-one cables of its connected powers ordinary Jones units. These are prime and have unbounded bridge numbers by the [Trial 22 argument](../jones-trial-22/colors.md).

There is a uniform consequence. If the set of prime exceptions is finite and nonempty, then
$$
           \inf_{K\ne U,\ V_K=1}H_r(K)\longrightarrow\infty .
$$
The infimum includes composites and the knot may vary with the level. Positivity of the power sum weights makes the lower bound multiplicative in the number of prime summands, as proved in [Section 4](spectrum.md#4-consequences-and-scope).

This does **not** establish the bound on $H_r$ for a hypothetical unit. Proving that bound for even one nontrivial example would disprove prime finiteness. Getting from all colored Jones polynomials one to the unknot would still require another argument.

## A second measurement of the tower

Fix $r$ and take the embedding with positive weights. Write $T_d$ for the squared absolute value of the normalized invariant at degree $d$. The complete sequence of degrees, even with any finite initial segment omitted, determines the squared absolute values of all the reduced colored Jones evaluations at this level with color dimension prime to $r$. This reconstruction uses consecutive degrees. The factorial sequence alone is not the input to this assertion.

Let $h_r$ be the rank of the infinite matrix with entries $T_{1+i+j}$ for nonnegative $i,j$. This is the minimum order of a constant-coefficient linear recurrence generating the sequence.

* If $h_r$ is bounded at infinitely many prime levels, the colored Jones polynomials have a common finite Habiro expansion and $\Delta_K=1$.
* If $V_K=1$ and $h_r\le4$ at infinitely many prime levels, then every reduced colored Jones polynomial equals one. Thus under prime finiteness each fixed nontrivial unit must have $h_r\ge5$ at every sufficiently large prime level.

[Proof by reconstruction and determinants](rigidity.md) · [Independent review](rigidity-review.md). Rank and size measure different things. A recurrence of fixed order can still grow exponentially.

## Combining recurrence and growth

**Theorem.** Fix any classical knot $K$. Suppose there is a fixed positive integer $R$ and an infinite set of prime levels $r\ge5$ such that at each of those levels
$$
        h_r(K)\le R,\qquad
        \limsup_{d\to\infty} b_{r,d}(K)^{1/d}\le 1 .
$$
Then **every reduced colored Jones polynomial is identically one**, $\Delta_K=1$, and $b_{r,d}=1$ for every prime level $r\ge5$ and every $d\ge1$.

The two tests must hold at the same levels. The rank uses the squared magnitude in the positive embedding across consecutive degrees. The growth test uses all conjugates with the level held fixed. No common bound on the magnitudes across levels is required.

**How the tests interact.** Bounded rank gives $\Delta_K=1$ and bounds the number of distinct nonzero eigenvalues. The growth test forces them to be roots of unity. Their orders then give a single modulus such that each Taylor coefficient of the logarithm of the squared Habiro invariant $F_d$ is a polynomial in $d$ on each residue class. The cyclic cover formula independently makes that coefficient a single Laurent polynomial of highest exponent at most one for all sufficiently large $d$. The threshold can depend on the coefficient. On each residue class the two formulas must agree identically. Consequently the coefficient is affine for all $d\ge1$, and $F_1=1$ gives $F_d=F_2^{d-1}$. Periodicity at each selected level, positivity and injectivity give $F_2=1$. The nested tower test then applies.

**Consequence for finiteness.** If there are only finitely many prime exceptions, then for **every fixed nontrivial knot** and **every** fixed $R$, at every sufficiently large prime level either $h_r>R$ or the magnitudes grow exponentially along a subsequence of cover degrees. The threshold may depend on $K$ and $R$. This follows because a nontrivial knot passing the joint test would give infinitely many prime units by cabling its connected powers.

[Proof and growth corollary](joint.md) · [Independent review](joint-review.md) · [Cyclic cover formula](lift.md) · [Second review of the lift](lift-review.md). Both reviews give the sufficient Laurent bound independently of the stronger eventual linear formula.

## Testing the missing step

1. **Formal systems.** The [four-eigenvalue example](formal.md) has ordinary polynomial one, a different third color, integral Laurent expressions at every degree, exact composition of all the power maps, and the Frobenius congruences from Trial 22. The nested sizes diverge at every prime level at least seven. This defeats a deduction of boundedness using just these algebraic properties. It even survives [successively lifted congruences modulo prime powers](strategy.md). The explicit degree-four value at level seven prevents replacing the earlier marked data by one modulo four. No knot realization is asserted. [Review](rigidity-review.md#checks-on-the-formal-examples).
2. **Actual knots and exact polynomial identities.** Fix any finite list of distinct degrees greater than one and coprime to ten. A polynomial identity in the squared Fibonacci invariants of those covers, with coefficients given by arbitrary fixed finite-degree expressions in the full ordinary Jones coefficients, cannot yield a nonzero constraint upon substitution of $V=1$ if the identity is required on all determinant-one knots. One can also require finitely many prior congruences to the sphere with the coprimality condition in the theorem. [Proof](quantum.md) · [Review](quantum-review.md). The example knots are nonunits. The result leaves open inequalities, infinite-degree arguments, and implications particular to actual units.
3. **Maps between fundamental groups.** For any nontrivial unit, there is a single finite regular cover $X$ of $Y_2(K)$ whose pullback along $Y_{2e}\to Y_2$ is connected and has infinite pro-$p$ fundamental group completion for every $e\ge2$ and every $p\mid e$. This uses only determinant one. Two actual knots of the same nonconstant ordinary polynomial differ in an explicit property of the resulting deck actions at every degree $2p^a$ with $p>5$. Their double-cover groups have 241 and 1 homomorphisms to $A_5$, respectively. The independent computation gives a single regular cover witnessing the difference at every degree $2e$ for $e>1$ coprime to 30. [Proof](maps.md) · [Review](maps-review.md) · [Certificate](maps_check.py) · [Independent computation](maps_review.py).

## What remains

Ordinary unity gives quantum congruences at degree $p^a$ for levels dividing $2p^a\pm1$. These are arithmetic restrictions at selected pairs of degrees and levels. We have derived neither the size bound on a cofinal tower nor the joint rank and growth bounds from them. Even the separate sufficient condition of rank at most four remains unproved for ordinary units. The test with finite quotients does give actual topological growth for a hypothetical counterexample, but there is no proved comparison here between those finite quotients and the quantum operators.

## Record and verification

Three researchers started in fresh contexts. Their initial approaches to [finite quotients](maps-opening.md), [quantum traces](quantum-opening.md) and [homology](rigidity-opening.md) were recorded before comparison with previous attempts. The coordinator developed the boundedness argument separately. The [checkpoint](STATE.json) gives the frozen archive revision and local supplement.

Run `python3 -IB replay.py` in this folder. The [saved output](replay.txt) includes the two earlier braid calculations, the new finite-group certificate and [exact algebra checks](tower_check.py). These check examples and arithmetic. Separate model contexts reviewed the arguments. No outside peer review, proof-assistant verification, or literature priority assessment is claimed.
