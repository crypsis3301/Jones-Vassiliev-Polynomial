# A simultaneous test of Jones detection

[General theorem and proof](PROOF.md) · [Five-strand theorem](FIVE.md) · [Variation and hyperbolicity](VARIATION.md) · [Proof planner](round-03/index.html)

**The Jones detection problem remains open in this project.** This round answers a different question that bears on a proposed proof by minimality. How much complexity can remain hidden when we impose the strongest finite tests together?

For **any** target knot, prescribe the full integral Alexander module, finite-type invariants through any fixed degree, the entire ordinary Jones polynomial modulo any fixed power of 30, its Taylor data of any finite order at finitely many roots of unity, and the values of every color over any fixed list of finite rings at chosen units. There are hyperbolic knots matching these data with any sufficiently large prescribed meridional rank, bridge number and braid index, all three equal. Their ordinary Jones polynomials can be taken pairwise different and different from the target.

At the unknot an extra parameter can be prescribed. For every sufficiently large prime $p$, the least quandle size giving a nonconstant coloring can be **exactly** $(p+7)!/(10p)$. Choose the rank sufficiently large after $p$. This gives actual nontriviality certificates even though every smaller quandle sees only constant colorings. The thresholds are existential.

At **five strands**, fixing any finite list of matrix tests of dimension up to 1,149 over finite commutative rings still leaves room for a knot group quotient $A_5^{1161}$ and exact meridional rank five. The finite-list choices can be made simultaneously in one profinite braid. This last statement does not furnish a classical braid word.

## What the system contributed

| Strategy | Executable step | Result |
|---|---|---|
| Goal directed | [Search pairs of actual boundary states](../../math_explorer/bridges.py) in a specified normal coset | [Ten signed closures](search.json) admit an $A_5$ coloring. All ten fail exact Jones unity. |
| Structural | [Verify the two braid kernels and the coloring action](../../math_explorer/compatibility.py) | [The same commutator](certificate.json) is Burau-trivial, congruent to the identity in the Temperley–Lieb algebra modulo 30, and moves a label in a 1,161-point action. |
| Exploratory | [Look for isolated 3-cycles and propagate their supports](../../math_explorer/alternating.py) | A [second certificate](alternating.json) appeared after 393 candidate words. The program selected primes 1,153 and 1,151 giving the matrix bound. |

The first search uses a reusable simultaneous breadth-first search. The second certificate search takes arbitrary finite permutation generators and a permutation of interest. Its sufficient criterion requires even generators, a moved point, a 3-cycle after taking a power, and connected translated supports. Failure to find a certificate is inconclusive. The group argument converting this evidence to a dimension obstruction is in [FIVE.md](FIVE.md).

The cross-disciplinary step was to replace a single coloring by an entire braid action, then ask which of its simple quotients survive every imposed test. [Roberts and Venkatesh's full-monodromy theorem](https://arxiv.org/pdf/1401.7379#page=11) made it possible to pass from the five-strand computation to arbitrary large widths. The proof also uses [Habiro's expansion](https://arxiv.org/pdf/math/0508100#page=9), [Kuperberg's density theorem](https://msp.org/gt/2011/15-1/gt-v15-n1-p02-s.pdf#page=2) and [Note 15A, §5](../../../Detection_9/jones-moment-15/matrices15.tex#L691). Researchers selected and proved the bridges, with new independent model reviews. The program checks finite algebra and dependency bookkeeping. No proof assistant checked the topology or the infinite claims. There has been no external peer review or priority determination.

## One explicit control

Use $D$ from [the certificate](certificate.json), $g=(-4,-3,-1,-2,1)$ and $\beta=(1,2,-3,-4)$. In signed generator notation the closure of $gDg^{-1}\beta$ has a 3,810-letter presentation. Its generating fixed tuple is $(12340,12340,13042,24310,12340)$ in zero-based one-line notation. Its integral Alexander module is trivial and $V\equiv1$ coefficientwise modulo 30. Yet $V(4)=3\bmod 11$. This proves that the example fails detection's premise. No claim of minimal crossing number, hyperbolicity or 1,161 quotient factors is made for this specific word. The ten runs use distinct closing instructions. They need not represent distinct knot types or independent mathematical trials.

## Reproduction and audit

Run in the extracted project root with Python 3.10 or later.

~~~sh
python3 -B -m unittest discover -s tests -q
python3 -B -m math_explorer.check
python3 -B -m math_explorer compatibility
python3 -B -m math_explorer alternating
python3 -B -m math_explorer explore --depth 7 --cases 10
python3 -B -m math_explorer verify exploration/v2/round-03
~~~

The [submission](submission.json) is based on [the prior snapshot](../jones/library-next.json). Its [review](review.json) records independent checks of the marked-slot stabilizer, both parities of the lift, singular dimensions, normality and trace variation. The Fox calculation now explicitly handles the reversed matrix order. The five-strand calculation was independently confirmed with ordered pairs and a different 3-cycle. The check command compares generated evidence with saved JSON. It also replays the pending and reviewed states and the three planner runs.

## Where to resume

The planner still finds six conditional proof plans in four classes. No premise required for universal detection was discharged. The new result rules out using the listed data alone to bound bridge number at the unknot or force a small coloring witness. It leaves available exact Laurent equality and information whose depth depends on the individual diagram.

The next experiment should hold the coloring certificate fixed and test exact closure trace cancellation in the remaining generic five-dimensional block. In the Burau kernel the top and one-cup blocks stay fixed. This makes the trace condition on the last block concrete. Search for an **actual finite word** meeting it, using residues to discard candidates and full Laurent arithmetic for survivors. Density of the continuous algebraic group in the proof of variation cannot imply intersection of the discrete image with an exact trace equation. A failed bounded search would have no consequence for universal detection.
