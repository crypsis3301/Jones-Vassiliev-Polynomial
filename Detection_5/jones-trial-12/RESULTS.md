# Trial 12 · Jones detection and connected powers

**Detection remains open.** This round used the [same repository revision](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/dcdfcce1e3889396c889ecd871b7abbe9cff4740/Detection_4) as [Trial 11](../jones-trial-11/RESULTS.md). It was a single coordinated investigation with fresh researchers and a computational planner. It supplies no comparative evidence about the two architectures. The source revision was held fixed throughout the trial.

Read the [ten-page paper](../jones-matchings.pdf) or [TeX source](../jones-matchings.tex) for the main arguments. Sections 1–2 address the growth question, Sections 3–5 isolate a parity problem for all classical knots, and Sections 6–9 test how much of the Jones polynomial that problem must use.

## What happened to the growth gap

Let $B_N$ include all unoriented knot types of normalized Jones polynomial one through crossing number $N$, including the unknot. [The previous result](../jones-trial-11/doubling.md) gives $\lim B_{2N}/B_N=2^q$ where $q$ is the number of oriented nontrivial prime exceptions, possibly infinite. The decisive threshold is two. An exceptional knot of cost $a$ already produces $1+\lfloor N/a\rfloor$ distinct types by connected sum and genus additivity.

Theorem 1 proves $\sum N B_N r^N<\infty$ for the explicit weight $r$ derived from the rooted diagram series. This removes any additional genus budget. The [proof](fresh.md) decodes crossing replacements by first passage of a signed walk. The [review](entropy-review.md) also discusses refinements outside the paper. The bound is exponential. A formal generator of sufficiently large cost with all its powers satisfies both positive moment allowances. A strict upper bound below two on the lower limit of the doubling ratio is still missing.

## A finite matching theorem and its exact limit

For any knot diagram add the prescribed split and marked merge curls, giving $c$ crossings. In the Cartesian power of the resulting reduced Khovanov differential graph write $M$ for the number of vertices, $\mu_n$ for the maximum matching size, $D_n$ for the tensor differential over the two-element field, and $h$ for the original reduced homology dimension. Put $J=\sum_i |[t^i]V_K|$.

**Theorem 3** gives, for every $n\ge256c^2$,
$$
 M-2\mu_n=J^n,\qquad
 2(\mu_n-\operatorname{rank}D_n)=h^n-J^n .
$$
Every edge belongs to some maximum matching. For a unit every majority vertex of the unbalanced component can serve as the single uncovered vertex. This is an existence theorem. The graph can be enormous. See the [row argument](hall.md), [review](hall-review.md), [uniform threshold](threshold.md) and [second review](threshold-review.md).

For $V_K=1$ group the near-perfect matchings by their complete source and target sets, directed by the differential. Some group is odd exactly when $h=1$, which detects the unknot by [Kronheimer and Mrowka](https://arxiv.org/abs/1005.4346) and universal coefficients. A hypothetical nontrivial unit forces all groups even and a loss of at least $(3^n-1)/2$ in rank relative to matching size. The connected all-ones map from three generators to two exhibits those cancellations in an abstract complex. The [weight calculation](gauge-review.md) and [verification](threshold-review.md) show that nonzero weights preserving the square-zero relation in characteristic two factor up to diagonal rescaling on each product component. The minimum possible total homology dimension in a power is the corresponding power of the one-factor minimum. This check covers the factorization. The extra nonrigidity example in the working note is supplementary.

## An obstruction using actual knots

The [braid calculation](strategy.md) and [review](parity-review.md) produce large homology in entire gaps. The [six-factor construction](middle.md) and [independent check](middle-review.md) answer the stronger question at the end of that calculation. With $F=V(q^2)$ and $H_j$ the mod-two reduced homology dimension in quantum degree $j$, Theorem 4 gives knots satisfying
$$
 F\equiv1\bmod(q^{48k}-1),\qquad [q^j]F=\mathbf1_{j=0}\ (|j|<48k-12),\qquad
 H_j\ge64k^5+\mathbf1_{j=0}\ (j\text{ even},\ |j|\le k).
$$
There are always 65 additional terms outside the interval. The coefficient norm is exactly 377. [Section 9](../jones-matchings.tex) and its [check](scales-review.md) combine separated scales to obtain superpolynomial central rank in the diagram size while the norm grows more slowly than every positive power. Any fixed finite list of root-of-unity evaluations can be imposed simultaneously by divisibility. These examples obstruct estimates based on that partial data. They leave the all-coefficient hypothesis untouched.

## Other tests and planner record

* [Rational models](rational.md) give a descent for a globally minimal exception conditional on a cheaper two-arc model with sufficient exterior crossing budget. See the [check](joint-review.md). The formal width example has no claimed geometric realization.
* The [connected region](overlap.md), [refinement](overlap-review.md) and [check](joint-review.md) give large unknot drawings with no immediate I or II reduction or III move. Even a connected region occupying asymptotically one third of the faces can preclude every cheaper unit replacement there. These drawings do not have global crossing minimality.
* The [initial plan](planner.md) gave two minimal supports in the [initial report](plan.json). The [updated graph](graph-checked.json) adds a separate fact for the prescribed two-curl diagrams. It leaves the claim for every original marking unproved. Every knot admits the required presentation. The [updated report](plan-checked.json) leaves parity alone or the pair of rational model existence and budget. Insufficient subsets fall from 9 to 6 out of 16 on the same vocabulary. This measures logical coverage only. Parity on the chosen presentations is itself equivalent to detection.

**Next question.** Can one force an outer nonzero Euler coefficient from any noncentral homology of a knot whose central Euler coefficient equals one? The examples force the possible witness arbitrarily far from the center. If homology were entirely in quantum degree zero, the quantum-raising reduced deformation would already force rank one. A proof must use additional structure linking different rows, or another global input.

## Reproduction and limits

Run the following from the directory containing the trial directories with Python 3.10 or later. The scripts use the standard library.

~~~sh
python3 -IB jones-trial-12/check.py
~~~

The [recorded output](replay.txt) includes planner reconstruction, the 32-crossing control, 93,312 abstract decoder tests, the tangle recurrence, direct small cube eliminations, matchings on four two-curl diagrams and one square, endpoint estimates, and coefficient and index checks. The small examples do not enumerate the large tensor powers in Theorem 3. The general arguments received independent model review. The tests are finite and do not constitute formal verification or external peer review. The [state file](STATE.json) records dependencies and open implications.
