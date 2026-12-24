# Recognizing a trivial tangle in an unknot

Use the [project baseline](CONJECTURE.md), including the long-filling theorem of [Section 2](../../Detection_4/02-filling.tex), and [disk-review.md](disk-review.md). Write $u(K)$ for unknotting number. Tangles are unframed, with boundary marking retained. A trivial system $H$ has disjoint boundary-parallelism disks.

**Proposition.** The following are equivalent.

1. No knot of unknotting number one has ordinary Jones polynomial one.
2. For every $k\ge1$, if $T$ consists of $k$ arcs with an unknot closure and $[T]=\pm A^j[H]$ for a marked trivial system, then $T$ is isotopic to $H$ relative to the boundary.
3. Statement 2 holds for two arcs with horizontal row comparison and untwisted vertical unknot closure.
4. The [planner condition](planner.md) called tight holds, requiring both one-half-twist fillings in 3 to be unknotted.

**Proof.** Assume 1. Let $T\cup X$ be an unknot. Closing the skein comparison against a reflected $H$ at $A=1$ gives equality of endpoint pairings, since absolute bracket $2^{k-1}$ requires $k$ circles. For one arc a spanning disk of the unknot cuts along the two-point sphere into boundary-parallelism disks after removing intersection circles. This proves the base case.

Put disjoint patches on the splitting sphere around the boundary shadows of $H$. Just outside each patch put a slot on the two leads of $X$. The union $H\cup X$ has monomial bracket by substitution, whether or not we know its type. Any independent full turns release as curls in this comparison and keep the endpoint pairing, so every $T$ closure in the full grid is a knot with monomial Jones polynomial, hence a unit. Adjacent lattice points differ by at most one crossing change after inserting a cancelling pair as necessary. Starting at the unknot at the origin, assumption 1 makes every grid member unknotted.

Apply the marked reduction of Section 2 to this independent full grid. A surviving block gives a sum of variables on disjoint support, so all surviving counts could be made long simultaneously, contradicting nontriviality on the long range. Reverse the split deletions and annulus mergers to obtain the jointly split unlink of rims as in [the marked argument](disk-review.md). Apply the geometric split there, marking all pairs. The $X$ side is impossible because its connections form a single cycle on the paired endpoints. Only connectivity is needed here. The original $X$ may be knotted.

The two smaller balls on the $T$ side inherit scalar comparisons by injectivity of juxtaposition and integral factorization. Each inherits an unknot closure from the entire complement of that smaller ball in the original unknot. There is no closed component in the complement since the knot is connected and meets the smaller ball. Induct on both pieces, then glue the boundary-fixed isotopies.

Clearly 2 implies 3 and 3 implies 4 by curling off both half turns. Conversely take a nontrivial unit unknotted by a crossing change. At that crossing use the exterior pairing as horizontal rows and absorb the unknot-producing sign into the exterior. The untwisted vertical and one full-turn fillings now both give units, one trivial and one nontrivial. The two-dimensional calculation in [the grid review](grid-review.md) gives the scalar row identity. Condition 4 gives a second unknot filling. Two unknot slopes force a rational tangle, whose knot fillings of determinant one are trivial, a contradiction by [Kotelskiy et al., Theorem 1.2](https://arxiv.org/pdf/2109.14049#page=2) and the classification of two-bridge knots. This proves 1.

### Why the quantifiers matter

* Statement 1 alone implies the proper-disk restriction of the collected Corollary 11.3. A single matching coefficient in a proper disk at a global crossing minimum would have to be a Laurent unit. The shifted closure from [rotation.md](rotation.md) gives an unknot below the crossing budget. Statement 2 gives a cheaper diagram by replacement.
* Statement 1 implies projective faithfulness of the full generic Temperley–Lieb braid map in every degree. A braid with scalar image has a Laurent unit as scalar by also expanding its inverse. It has an unknot closure by adjoining its inverse and a braid closing to an unknot on that number of strands. Apply 2 with the straight system. An isotopy to vertical strings rel boundary gives the identity Artin action as in [§11.3](../../Detection_4/09-tangles.tex), so the braid is trivial.
* A one-string tangle cut out of an arbitrary nontrivial unit has the right bracket automatically, but lacks an unknot closure. Any closing arc retains that knot as a summand. The missing hypothesis obstructs the attempt to deduce complete detection directly from 1.

The equivalence neither establishes 1 nor forces a suitable tangle in every nontrivial unit.
