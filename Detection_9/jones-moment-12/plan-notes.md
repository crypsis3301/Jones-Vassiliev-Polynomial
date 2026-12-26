# Proof search after Experiment 12

The original target and common baseline are in [target.md](target.md). The input to the implication search is [plan.json](plan.json) and the output is [profile.json](profile.json). The model only closes rules under implication. Its numbers count subsets of premises, with no probabilistic or mathematical ranking interpretation. The profile is unchanged.

## The original rules

* A nonempty collection of nontrivial Jones units has a least minimum crossing number. Every minimizing drawing at that minimum has prime projection. A two-point separation with crossings on both sides gives two unit factors and at least one nontrivial factor with a cheaper diagram. Primality of a knot attaining that minimum would require an additional argument.
* `force_adjacent` means the existence, for such a minimum, of a minimum diagram with a strictly cheaper unit output in a crossing or six-ended edge disk. `avoid_trivial_adjacent` means at least one of the cheaper unit outputs on that diagram must be nontrivial whenever there is any. `separate_trivial` rules out the unknot among the cheaper unit outputs. The latter two suggestions require independent geometric input.
* `force_multi` specifies an output with a diagram cheaper than the original minimum and of cost below an odd integer $m$, with the same normalized Jones evaluations at every $m$th root. `surviving_color` provides a nonabelian representation of the group of that same output. The crossing bound and Fourier rule are in [Note 11](../jones-moment-11/approximation.tex). The method cannot separate these premises across different outputs.
* `rank_sublinear` asserts uniform sublinearity of log reduced rank on exact units as in [Note 05](../../Detection_7/jones-moment-05/target.md). Rank multiplicativity and unknot detection on connected powers would imply the target.

## What has changed

There is an additional well-founded measure $H=c-3z_+$ on prime units having a positive reduced Khovanov cohomological degree. Theorem 10 of [the manuscript](descent.pdf#page=27) gives a strict decrease if an eligible negative crossing has switched knot of cost at most $c+2$. Here the knot smoothing must be an unknot and the link smoothing must have linking number zero. A mirror supplies the positive-degree hypothesis on some prime unit if there is any counterexample. The disk alternatives in Section 27 suffice to implement the move, with no second Jones equality as input.

A new sufficient premise would force one such disk or marked crossing for **some** minimizer of $H$. Adding it to the old list would change the combinatorial model and would not prove the premise. The stronger claim about every drawing is untenable without minimality or a comparable condition, by Theorems 1 and 2. Those results allow diagrams of a fixed knot to grow. A claim about every drawing of every nontrivial unit would imply detection, since any such knot admits those diagrams. They are not known counterexamples to that conditional claim.

## Next test

Test the entire set of crossing-free disks on minimum drawings, simultaneously with the positive-degree extremum and exact unity. For each pair of coherent arcs accessible through a face, compute the mixed writhe. The only value needed for the direct negative-to-positive construction is $-1$. For those pairs the cup-cap must give a nontrivial knot on a minimizing prime. This consequence constrains the endpoints of a proposed argument. It does not ensure the existence of a pair of that writhe, or determine its reconnection. A disproof of this simultaneous condition must use something absent on the large diagrams of Sections 10–15. One should also seek a way of reducing $H$ when the knot smoothing remains nontrivial. In particular the existence of an unknot filling cannot be assumed.

The exploratory [strategy report](strategy.md) discusses the borderline allowance three. The extra conclusions involving an infinite walk there are exploratory. No knot realizes the formal example in any proof provided here. No comparison-class restriction is added.
