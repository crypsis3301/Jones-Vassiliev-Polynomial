# Trial 11 · What connected sums force

**Ordinary Jones unknot detection is unresolved here.** The strongest counting result of this round applies to all classical knot types. The proofs are research drafts with independent model reviews. Computational checks verify finite claims. There is no formal proof verification or human referee report.

Read the [dilation paper](../jones-dilation.pdf) or its [TeX source](../jones-dilation.tex) for the unified proof.

## A global counting theorem

Let $B_N$ count all knot types with normalized $V_K=1$ and minimal crossing number at most $N$, including the unknot. Count unoriented types and distinguish different mirrors. Write $q$ for the number of oriented nontrivial **prime** unit types. For every fixed real $\lambda>1$,

$$
\lim_{N\to\infty}\frac{B_{\lfloor\lambda N\rfloor}}{B_N}=
\begin{cases}
1 &q=0,\\
\lambda^q&0<q<\infty,\\
+\infty&q=\infty .
\end{cases}
$$

The same limit holds on multiplying both a crossing budget and a diagram genus budget by $\lambda$, as both budgets tend to infinity at any relative rates. The proof needs no crossing-number additivity. The [elementary argument for doubling](doubling.md) also gives a finite inequality. The [proof for every factor](doubling-review.md) handles infinitely many prime types by keeping track of connected sums along arbitrarily many independent prime coordinates. A [second check](lambda-review.md) gives another proof of its last step.

A single prime $P$ would already give infinitely many types $P^{\#m}$ with distinct ordinary genera. All powers after the first are composite. Consequently connected sums alone allow $q=1$ and a limiting doubling ratio of two. A count growing as a positive power strictly below one is impossible.

**What would close detection.** It would suffice to bound $B_{2N}\le(2-\epsilon)B_N$ for one fixed $\epsilon>0$ and unbounded $N$. Equivalently, if one samples uniformly from the unit types through $N$, a limiting mean of the minimal crossing number divided by $N$ below $1/2$ would suffice. See [the distribution corollary](doubling.md#where-the-crossing-numbers-lie). No such strict bound has been established. The known rarity estimates have the whole population of knots in their denominator.

## Other tests valid across all knots

| Question | Result | Proof and check |
|---|---|---|
| What does the full polynomial force across a cut? | A finite list of knot closures of a tangle in a unit generates the unit ideal over the integral Laurent ring. At a least counterexample at least four faces give these identities with at most five strictly cheaper closures each. A bigon example shows the ideal alone cannot select a unit. | [Proof](global.md) and [review](general-review.md) |
| How independent are two sets of switches? | Binary interlacement rank $r$ between them forces rank at least $2^r$ in the full Jones matrix, with exact orders of vanishing for selected minors. The condition is compatible with an isolated unit. | [Proof](allrank.md) and [second proof](general-review.md) |
| How fast can central homology grow while every repeated polynomial stays one? | The central rank on $n$ mirror doubles of a nontrivial unit grows as $c h^{2n}/n$, with $h$ the reduced mod-two Khovanov rank. The inherited rank gap gives $h\ge9$ subject to the cited preprint inputs. | [Proof](powers.md) and [bounds](power-review.md) |

## What the planner established and ruled out

The [initial plan](planner.md) was fixed before the tests. The [graph](graph.json) listed three sufficient combinations. With the marked-disk proof incorporated, the number of unresolved subsets of its five candidate assertions moved from [20 of 32](plan.json) to [16 of 32](plan-geometry.json). A negative control then invalidated one rule. After deleting it, the original vocabulary gives [20 of 32](plan-checked.json). These are counts of formal subsets, with inactive names retained for comparison. They are neither probabilities nor a measure of distance to a solution. The two remaining combinations both require coverage. The new counting characterization is a separate inference and is outside that fixed vocabulary.

* The [25-crossing unknot](control.md) refutes the proposed universal rule for diagrams without an immediate reduction. It has no unit single switch, no nonconstant integral line of the stated twists staying at unity, and no successful band in the prescribed two-change test. The [second computation](control-review.md) checks all 262,144 masks and 7,538 surgeries.
* The [32-crossing unknot](control-disk.md) has no immediate reduction or type III move and no proper disk with just one nonzero matching coefficient. The [independent computation](disk32-review.md) checks all 2,016 edge pairs. The drawing excludes the rule with flypes omitted. The version allowing flypes remains unproved. Neither diagram is a nontrivial knot.
* The [sixth-root test](growth.md) and [review](growth-review.md) give integer-weight cancellations on simultaneous twist lines. The [switch test](explorer.md) and [review](parity-review.md) give determinant and derivative conditions under several successful switching hypotheses. Unity at a single vertex does not provide those hypotheses.

## Earlier branch of this round

The [marked split](disk-review.md), [rotation](rotation.md) and [grid](grid.md) give a restriction on **every** diagram attaining the global least crossing count $C$ of a hypothetical nontrivial unit. If a transverse disk containing $m$ crossings, $0<m<C$, cuts out $k$ arcs and its relative bracket has a single nonzero matching $H$, let $s$ count pairs of $H$ with nonconsecutive ends. Then
$$
 C-m\le k-1+\max(0,s-1).
$$
One obtains a family with $r$ twist parameters, all Jones polynomials one, and unknot locus exactly $\prod_i n_i=0$. The [projection review](rotation-review.md) corrects an initial cost calculation and [the grid review](grid-review.md) checks the revised proof, growth, rank and Alexander consequences. This uses the inherited long-filling result without a finiteness hypothesis.

Such a disk would imply a nontrivial unit of unknotting number one. Its exclusion is denoted $D_1$. No proof of that exclusion has been assumed. Even granting it, the existence of the disk in some least counterexample remains a separate unsolved implication. The remaining notes from this branch are preserved for reference.

* [Tangle recognition](recognition.md), [strategy](outlook.md) and [mirror families](mirror-review.md).
* [Coherent bands](band.md) and [third-color consequences](color-review.md).
* [Limits of universal cut-and-paste constructions](bridge.md) and [geometric proof](bridge-review.md).

## Reproduction and scope

The [baseline](CONJECTURE.md) is the [published research collection](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/dcdfcce1e3889396c889ecd871b7abbe9cff4740/Detection_4) at revision dcdfcce1. This is a single coordinated round. No comparison score is assigned. The source snapshot was held fixed during the experiment.

From the directory containing this folder, use Python 3.10 or newer with the standard library.

~~~sh
python3 -IB jones-trial-11/check.py
~~~

The [replay](replay.txt) covers the planner, binary matrices, synthetic sumsets, matching rotations, coefficient tests and both unknot certificates. The finite models illustrate the combinatorics and do not assert the existence of any nontrivial unit. The earlier TeX sources remain available in [Detection_4](../../Detection_4/README.md). Exploratory search programs are separate from verification. [STATE.json](STATE.json) records the next research question.
