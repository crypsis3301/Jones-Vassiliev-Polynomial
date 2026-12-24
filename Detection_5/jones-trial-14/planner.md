# Trial 14 strategy

Starting revision [dcdfcce1](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/dcdfcce1e3889396c889ecd871b7abbe9cff4740). The [rule graph](graph.json) has two conditional routes to the all-knots assertion. Neither is complete.

## What changed

The [previous plan](../jones-trial-13/planner.md) suggested lifting an abstract four-row example to two-variable Floer chains. The [new examples](three.md) survive this test at every remaining diagonal span, even with Alexander polynomial one. The [interval inequalities](general.md) are necessary, with the full interval comparison requiring a graded equivalence. They hold automatically on genuine Floer input. The [four-row criterion](strip.md) allows completion after enlarging the diagonal interval whenever the stated Euler, placement and linear hypotheses hold. At span four [five rows](models.md) suffice for **any** genuine Floer input with normalized $\Delta(-1)=1$, allowing formal Khovanov data and separate differentials. [Tensoring](powers.md) retains compatibility on a whole sequence of powers. Even strict commutation survives in the [older five-row example](../../Detection_4/05-colors.tex#L687). None of these realizes a nontrivial Jones unit.

I would retire searches for a contradiction using just those separate constraints. There is a new test on the same reduced homology space at span three. By [the mixed calculation](mixed.md), some rank discrepancy between the short Bar–Natan bars is forced even allowing the exceptional singleton. The two-block control fails the rank inequalities explicitly. This distinguishes a potential joint constraint from the separate tests. No geometric argument for the joint constraint is known here.

## Propositions and implications

Write $J$ for reduced mod-two Khovanov half-quantum span, $b$ for normalized ordinary Jones breadth, and use minima subtracted from maxima. Both are mirror invariant.

* **detection** says every classical knot in $S^3$ with $V=1$ is the unknot.
* **prime** is the [inherited prime reduction](../jones-trial-13/planner.md). Failure gives a nontrivial prime unit. Breadth adds under connected sum, a monomial is one by normalization and vanishing first derivative, and splitting terminates by genus additivity.
* **transfer** asks for the marked transfer of [Three matchings](../../Detection_4/03b-gradings.tex) for every knot, including the stated jumps, localized rank, specialization rank and equal-variable torsion identification. Fix a common choice of marked construction and grading conventions as in that source. This is a separate input pending full justification. No absolute grading comparison is built into it.
* **balance** asks whether for every knot at any span the $(\Delta i,\Delta j)=(3,2)$ constant block of that construction commutes on reduced homology with the $(1,1)$ first Bar–Natan differential. Concretely require that for each knot where the marked transfer is defined, it admits choices of transfer and bidegree-preserving identification giving this equality. This is speculative. At span three the weaker rank inequality (1) in [mixed.md](mixed.md) suffices. Commutation on separate abstract models without identifying both leading blocks on the same space would not prove the claim.
* **strip_implication** is the conditional implication from transfer and balance to **wide**, which says every nontrivial unit has $J\ge4$. [Trial 13](../jones-trial-13/flow.md) excludes $J<3$ under transfer. At three, commutation gives (1), then $R\le3$, excluded there by the cited Floer inputs. Only the implication is recorded as a fact.
* **breadth** proposes $J\le 2b+3$ on every nontrivial prime knot with $|V(-1)|=1$ and $[t^0]V=1$. Its slope is exploratory. At $b=0$ the intercept three is the largest integer allowing contradiction with wide. With intercept four the five-row control reaches equality formally. Multiplication alone gives no way to remove this intercept on a prime since its higher powers are composite. A bound on all knots with fixed intercept would already give $J\le2b$ by division along powers and would bypass balance.

For the independent route retain the definitions and inherited two-filling input of [Trial 12](../jones-trial-12/rational.md) and its [review](../jones-trial-12/joint-review.md). Consider unit diagrams of positive crossing count $C$ having no immediate I or II reduction anywhere in the orbit under planar isotopy, flypes and III moves. A model in the orbit is a two-arc disk with $0<m<C$ crossings and relative bracket equal up to signed monomial to that of a marked rational tangle of subtractive Euclidean cost $r<m$. It is affordable when $C-m\ge r$ for positive $r$, or $C-m\ge2$ for $r=0$.

* **model** asks that every such diagram admit some model in its orbit. **caps** asks that existence in that orbit imply existence of an affordable model there.
* **exposure** says every such diagram admits an affordable model in its orbit. **descent** excludes that possibility for a diagram realizing the global crossing minimum of nontrivial units. Two shorter rational caps yield unknot closures by minimality. The inherited filling result makes the disk rational and its bracket identifies the slope, giving a crossing saving. Every global minimum resists the allowed moves, proving the second route.

## Allocation

The [report](plan.json) gives minimal supports {model, caps} and {transfer, balance, breadth}. Of 32 subsets, 21 are insufficient. Each geometric premise has marginal gain seven, each of the other three has gain three. The self-test passed. These are logical counts on a changed vocabulary. They do not measure progress from Trial 13. Reproduce from the Detection_5 directory with

~~~sh
python3 -IB planner.py --self-test
python3 -IB planner.py jones-trial-14/graph.json
~~~

1. Prioritize the new commutation test. Compute the first mixed obstruction on the original marked cube, including contraction corrections. Its induced bidegree is $(4,3)$. Check whether an explicit homotopy kills the commutator on reduced homology. To refute existence under arbitrary identifications, use a rank obstruction valid under every allowed choice. A single nonzero matrix for one choice only refutes that choice.
2. Independently test breadth on actual prime diagrams using the two indicated Jones filters. An excess $J-2b\ge4$ falsifies this premise, even for a nonunit. Track errors from both invisible ends together. [Trial 13's example](../jones-trial-13/extreme-review.md) rules out a fixed-distance argument on arbitrary composites. The larger numerical gains for the geometric route do not address its [coverage obstruction](../jones-trial-12/overlap.md).

Outside this vocabulary, compare the marked transfers on a knot and both resolutions of one crossing, requiring a common filtered mapping cone before taking homology. Test whether all faces of the five-row commuting example can be fitted into such cones with the actual saddle maps. A construction that merely supplies more independent matchings leaves the same obstruction.
