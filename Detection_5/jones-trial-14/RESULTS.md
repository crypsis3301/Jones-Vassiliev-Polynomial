# Trial 14 · Jones units, quantum span and the Alexander grading

**Jones unknot detection remains open.** Read the [paper](../jones-widths.pdf) or [source](../jones-widths.tex). We started with the [Trial 13 findings](../jones-trial-13/RESULTS.md) and [dcdfcce1](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/dcdfcce1e3889396c889ecd871b7abbe9cff4740). This was a fresh-researcher round with planning and independent model reviews, without a matched two-architecture comparison or formal proof assistant.

## What holds at arbitrary width

On a knot Floer complex, vertical rank on every interval of $M-a$ and each Maslov source sign is bounded above by the corresponding equal-variable rank. One splitting works simultaneously. This gives [moment and length constraints](general.md) including the absolute free-level identity for all knots and a forced linear direction on two levels for Jones units with any torsion lengths. See the [independent reconstruction](general-review.md).

Reading the ranks on reduced mirror Khovanov homology requires the [marked comparison](../../Detection_4/03b-gradings.tex) in the form specified in the paper. The span-three bounds require the relative grading on the mod-$W$ comparison and connecting map, plus localized rank one. All interval ranks use the stronger graded equivalence. The [prior grading check](../marked-grading.md) and [Nahm preprint](https://arxiv.org/abs/2505.01914) describe the inputs. We retain them as assumptions.

## Exact limit of separate constraints

For every genuine Floer input with $\Delta(-1)=1$ and hat rank $R>1$, the minimum half-quantum span $J$ in the formal completion problem is three precisely when every equal-variable length is one and the linear pairs have a common source parity. In all other such cases it is four. This is an existence theorem for freely chosen bigraded multiplicities with Euler polynomial one, separate Bar–Natan pairs and the specified graded transfer up to homotopy. It does not assert Khovanov or knot realizability.

* [Four-row criterion](strip.md) and [review](strip-review.md) give a necessary and sufficient test with fixed diagonal interval of span at least three. The corrected $S_p$ includes the off-origin Bar–Natan survivor. Both counterexamples to the earlier formula are in the replay.
* [Five-row construction](models.md) and [review](models-review.md) realize any length by linear arrows and constant pivots. The formal rank can be bounded by $286T+262$, with $T$ the total torsion length. A genuine $\Delta=1$ Floer input forces five rows.
* [Connected powers](powers.md) and [review](powers-review.md) prove that the formal examples can respect multiplication for every $n$ at once. Tensoring one example gives spans $nJ,nw$ and ranks $h^n,R^n$. In a sharp example the Euler polynomial stays one with $h_n=R_n=17^n$. This is distinct from rebuilding each power separately in five rows.

## What a nontrivial unit would require

Under the marked comparison, either $J\ge4$ or $J=3$ with [diagonal span at least four](../jones-trial-13/width-review.md). At $J=3$ we now have the following additional conclusions.

* [At least three levels carry linear rank](three.md). For the unpaired dimension of even Alexander parity $R\equiv1\bmod8$ and $R\ge17$. For odd parity $R\equiv7\bmod8$ and $R\ge15$. See the [review](three-review.md). Rank 15 remains undecided. Formal two-variable examples exist at every $J\ge3,w\ge4$ with $R=17$.
* The [leading maps](mixed.md) must fail to commute. The [quantitative argument](mixed-review.md) and its [independent review](rho-review.md) show that the rank of the difference of the two compositions is at least three under every bidegree-preserving identification. This lower bound is sharp for the formal tests with variable survivor, already at $h=37,R=17$.
* The [Bockstein calculation](bridge.md) and [review](bridge-review.md) isolate an additional term. Even the hypothetical unreduced commutation allows rank eight in the signed formal example. A missing geometric input is an upper bound valid for actual marked cubes. At five rows even commuting formal maps exist, so a proof for all spans must use further information.

## Publication addendum

[Theorem 7](../jones-widths.pdf#page=16) combines the rank of the difference with the population equations. At $J=3$ a nontrivial unit under the graded hypothesis requires $h\ge R+8\ge23$, and $h\ge25$ in the even case. A separate model instance checked the argument. Equality in the weaker estimate $\rho\le(h-R)/2$ with $(h-R)/2=3$ would require two odd linear ranks on one parity of levels. The Alexander parity constraint allows at most one in total. This is a proof consequence, independent of the numerical checks.

## Reproduction and next test

Run **python3 -IB jones-trial-14/check.py** from the Detection_5 directory with Python 3.10 or newer. It reruns the planner and seven finite checks. The [transcript](replay.txt) records all results, including 409,088 offset profiles, 82,505 constructed four-row populations, 12,249 rejections and 650 small rank combinations. These checks supplement the proofs. The [manuscript review](paper-review.md) covers the main argument and the separate bridge review covers the last section.

The [planner](planner.md) records the logical alternatives and their open premises. The highest priority for arbitrary width is to compare the marked complex before contraction with both resolutions of a crossing. Require the same geometric saddle maps on all three complexes and test the commuting five-row example against this condition. The signed example already handles an integral lift on one complex. Independent matchings or another count along connected powers alone would leave the present countermodels intact.
