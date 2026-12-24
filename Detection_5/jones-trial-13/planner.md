# Trial 13 strategy

I used dcdfcce1e3889396c889ecd871b7abbe9cff4740 and the [Trial 12 record](../jones-trial-12/RESULTS.md). The propositions below define [graph.json](graph.json). The status is conditional even granting the external inputs.

## A reduction to two inequalities

Write $j$ for half-quantum degree, $i$ for cohomological degree, $W$ for the span of $j$ on reduced mod-two Khovanov homology, $w$ for the span of $j-i$ there, and $b$ for the breadth of the ordinary normalized Jones polynomial in $t$. Spans subtract the minimum from the maximum. Mirror duality preserves all three.

* `visible` says that for every classical knot in the three-sphere, a class at $j\ne0$ forces $[t^a]V\ne0$ for some $a\ne0$.
* `euler` comprises the reduced Euler identity, unknot support at the origin, multiplicativity under connected sum, $V(1)=1$ and $V'(1)=0$. See [the power review](powers-review.md). Thus failure gives a nontrivial unit. Repeatedly splitting a composite yields a nontrivial prime unit since breadth adds, a monomial must be one and Seifert genus adds with positive genus on each nontrivial summand. These last topological inputs are inherited as part of the prime reduction from [the doubling note](../jones-trial-11/doubling.md).
* `short` says that a nontrivial unit has $W\ge3$ and if $W=3$ then $w\ge3$. This is the [reviewed flow argument](flow-review.md), conditional on the stated marked minus transfer including its torsion identification. I take these inputs as supplied. This is a real exclusion independent of total rank.

Take the test class of **nontrivial prime knots** with $|V(-1)|=1$ and $[t^0]V=1$. This class is specified without vanishing of the other coefficients. Here are two speculative bounds on the whole class.

* `loss` asks for $W-w\le b+1$.
* `tilt` asks for $3w\le 2W+3b$.
* `small` says every member with $b=0$ has $W\le3$ and $w\le2$.

Indeed the inequalities give $W\le6b+3$ by elimination, then $w\le2$ when $b=0$. This contradicts `short` for the prime factor above. The numerical thresholds matter. At $b=0$, replacing the second bound by $w\le\alpha W$ works for $\alpha<3/4$ since $W<4$ and $w<W$ for positive $W$. At equality $(W,w)=(4,3)$ passes both inequalities and the stated short test.

The proposed inequalities have different failure modes. The [twelve-copy block](flow.md) plus origin has $(W,w,b)=(3,3,0)$, so it passes loss and fails tilt. Taking two copies of that block with the second translated by $(i,j)=(3,3)$ and adding a single origin gives $(6,3,0)$, passing tilt and failing loss. Both blocks individually have zero Euler polynomial, and translations preserve both arrow systems. These are formal controls, with no prime knot realization asserted. Thus neither bound follows just from the two matchings and the entire Euler polynomial. Restriction to primes avoids both arbitrary composite amplification and a demand for uniformity under it. A proof on units alone of the two bounds together would be equivalent to detection. No evidence of their truth for all primes is implied by this graph.

## Independent geometric route

Use the [Trial 12 descent](../jones-trial-12/rational.md) and [review](../jones-trial-12/joint-review.md). For this route use all positive-crossing drawings of units with no immediate I or II reduction anywhere under planar isotopies, flypes and III moves. A model is a two-arc disk of $0<m<c$ crossings whose relative bracket agrees up to signed monomial with a marked rational tangle of subtractive Euclidean cost $r<m$, as in the [previous plan](../jones-trial-12/planner.md). A model is affordable if $c-m\ge r$ for $r>0$, or $c-m\ge2$ at $r=0$.

* `model` asks that every such drawing have a model in that orbit.
* `caps` asks that whenever there is a model in that orbit there be some affordable one there.
* `exposed` says every such drawing has an affordable model in its orbit.
* `descent` says no globally crossing-minimal nontrivial unit admits an affordable model. Its two distinct shorter rational caps give smaller unit knots, hence unknots. The inherited two-filling theorem makes the disk rational. The determinant-zero cap of the model identifies its slope, so replacement saves crossings.

A crossing minimum is resistant throughout that orbit. Thus exposure contradicts descent if visibility fails. This route retains a serious coverage risk even for unknots.

## What to test

For $K\#\bar K$ to the $n$th power let $p_n$ be the [rank-weighted probability](weighted.md) of a nonzero Euler coefficient. For each fixed nontrivial knot the [review](powers-review.md) gives a positive limit for a nonunit. A unit gives $p_n=O_K(n^{-1/2})$. The exponent is sharp since the probability of zero is the integral of $|\phi|^{2n}$ for the one-factor grade characteristic function, bounded below by a constant times $n^{-1/2}$ on a neighborhood of radius $n^{-1/2}$ by Taylor expansion. Consequently $\limsup\sqrt n p_n=\infty$ universally is equivalent to detection. Improving the saving for nonconstant polynomials leaves this obstacle intact. The [two invisible ends](extreme-review.md) also rule out fixed-distance searches at either end without further restrictions.

The [planner output](plan.json) has minimal supports {loss, tilt} and {model, caps}. Nine of sixteen subsets are insufficient. Each marginal gain is three. This new vocabulary prevents a numerical comparison with Trial 12. From the Detection_5 directory run

~~~sh
python3 -IB planner.py --self-test
python3 -IB planner.py jones-trial-13/graph.json
~~~

The self-test passed. No rule checks the proposed estimates. I recommend these assignments.

1. Test loss first on determinant-one prime diagrams with central coefficient one. At the two extreme occupied rows take the least $i$ on top and greatest $i$ below. Their difference is at least $W-w$, so an upper bound $b+1$ there suffices. Search for a bound by tracing the connecting maps of crossing resolutions through all interior rows. Reject loss itself only on an actual violation of $W-w>b+1$.
2. Test tilt on those primes by computing both diagonal extrema, prioritizing diagrams with large Turaev genus and small Jones breadth. Seek an extra restriction from lifting the marked minus map back to the two-variable Alexander grading. First test whether the formal block survives that lift, including conjugation and determinant one. Merely reproducing the single-variable Smith lengths cannot suffice.

Outside the graph, try a descent using two overlapping cuts with a common exterior. Require consistency of the full relative skein vectors on the overlap before attempting the two short fillings. [Protected patches](../jones-trial-12/overlap.md) make it essential to use global minimality or prove coverage outside the patch. No current argument gives either global coverage or the two span estimates.
