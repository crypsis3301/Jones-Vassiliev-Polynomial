# How many different spanning-tree pairings are necessary?

This is a test of the proposed common-pairing approach in [the strategy note](strategy.md), at [1cef0bf](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/1cef0bf04425265b9c0c4023190469d831350e9f). It concerns representations of the exact polynomial on diagrams. The counting problem for distinct knot types remains open.

**Result.** There is a connected one-component shadow with 15 crossings and a prescribed edge order such that at least 977 different spanning-tree cancellation pairings are needed to cover the signings with Jones polynomial one. Taking $r$ copies gives a shadow on $15r$ crossings requiring at least $977^r$ pairings. The order must induce the specified order within each copy. The conclusion allows the cancellations to pair completely different spanning trees, including across copies.

## A short test of incompatibility

Use the notation $a_T=\pm 1,w_T$ from the activity formula of [the strategy note](strategy.md) for the ordered checkerboard graph. If two signings $s,u$ use a common pairing, the bivariate Laurent sum
$$
       F_{s,u}(x,y)=\sum_T a_T x^{w_T\cdot s}y^{w_T\cdot u}
$$
is a signed monomial, since both exponents agree on each pair of opposite signs. Conversely such a signed monomial permits a common pairing by matching terms separately within each equal joint exponent. The unique survivor is allowed to depend on the pairing.

Let $b=\sum_T a_T=F_{s,u}(1,1)$, which has absolute value one for the shadow in the test. For a signed monomial we must have
$$
 b\,\partial_y F_{s,u}(2,1)
         =F_{s,u}(2,1)\,\partial_y F_{s,u}(1,1).
$$
Thus every $u$ compatible with a particular $s$ is orthogonal to the row
$$
 R(s)=\sum_T a_T\left(b\,2^{w_T\cdot s}-
                           \sum_U a_U\,2^{w_U\cdot s}\right) w_T .
$$
This is only a necessary condition. For rejection it suffices to compute modulo any odd integer since powers of two are then invertible. Failure in even one direction excludes a common pairing.

## Finite calculation

Take the pentagonal bipyramid of [the first test](strategy_check.py), with five equatorial edges first then the ten spokes in pairs from the two poles. The [independent enumeration for grouping](grouping_check.py) uses the following deterministic choices.

1. Enumerate the 1,805 trees by choosing six edges, testing for cycles and computing activities by exchanges with smaller edges. Use the induced activity signs and weights.
2. Enumerate the even masks from 0 through 32,766, with bit $i$ for the negation of edge $i$. First reject signings of determinant other than one by the signed tree sum. This preprocessing can only reduce the list. For each remaining signing verify exact monomiality by summing signed multiplicities at every integer exponent, testing whether their absolute values sum to one. The underlying medial diagram is a knot since the tree count is odd. A monomial normalizes to one for a knot by its value and derivative at one.
3. Keep a signing $u$ if $R(s)\cdot u$ is nonzero modulo 1,000,003 for **every** earlier kept $s$. Compute $R(u)$ for the next steps. Its dot product with $u$ vanishes as a consistency check.

There are 1,455 exact signings after fixing the first sign. The greedy procedure keeps 977. It follows that no collection of fewer than 977 pairings can cover them. This is a lower bound on the optimum, independent of choosing any canonical pairing. The first ten kept masks are 234, 362, 436, 468, 486, 490, 492, 494, 500, 502.

## Repetition

Form a plane one-vertex join of $r$ copies, equivalently a connected sum of the chosen shadows. Trees are exactly the unions of trees on the individual copies. No tree exchange crosses between copies, hence activities restrict to those of the prescribed orders and $F_{s,u}$ is the product of the single-copy sums. For each choice from the Cartesian power of the 977 signings the ordinary one-variable sum is a signed monomial. Two different choices differ in at least one copy. In that copy the bivariate sum fails to be a signed monomial. A product of integral Laurent polynomials can be a unit only if every factor is a unit, and the units are precisely signed monomials. Thus the two choices cannot have a common pairing even if the proposed matches cross between the copies.

The binary covariance rank in the rank test adds to $12r$ because the tree population is a product of odd-sized sets. Thus the factor $2^{6r}$ saved by its half-rank estimate for a fixed pairing is smaller than the number of required pairings. Simply multiplying that estimate by a count of all pairings covering the signings cannot yield a uniform saving on these diagrams.

These examples have no asserted crossing minimality. Their repeated diagrams are composite as projections. They provide no lower bound on the number of nontrivial units. The argument rules out a subexponential bound on the number of required pairings for arbitrary ordered shadows. Changes of order, counting after minimizing diagrams, and arguments that account for overlap between different pairings remain available.
