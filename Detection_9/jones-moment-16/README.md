# Round 16. What survives the new selection rule?

**Jones detection and finiteness of the prime exceptions are both open.** This local review used the [fixed target and comparison](target.md) and the [selection criteria](selection.md). The revised coordinator now checks for new mathematical input before beginning development. A fresh read-only reviewer, given the previous checkpoint without this decision, also deferred its suggested search.

## Decisions

| Proposed direction | Decision | Decisive evidence |
| --- | --- | --- |
| Fit a universal measure for the third-color bound | Defer | [Note 14](../jones-moment-14/mahoverview.md#L20) already proposed the product test. [Note 15C, Theorem 7](../jones-moment-15/products15.tex#L764) leaves the universal inequality open. |
| Interlace two copies of a cut | Defer | [Calculation](operation.md). Notes 09 and 10 already include correlated copies. The needed exterior has no verified geometric realization. |
| A signed checkerboard constraint | Accept as a diagram restriction | [Proof](constraint.md) and [independent review](graph-review.md). The lower bound for the signed statistic uses the unsigned tree count and the diagram Turaev genus. |
| Three-strand twists of an ordinary unit | Accept as a restriction on every unit | [Proof](three-strands.md). New input beyond Notes 11 and 13 comes from comparing the values at $-1$, $i$ and the primitive sixth root in the twist formula. The full polynomial identity then separates the factors. |

## Reading a connected sum

Let $V_K=1$. Pick any disk through exactly three strands oriented the same way. Let $K_n$ be the result of $n$ full twists, allowing both signs. Then for any two finite multisets $A,B$ of **nonzero** integers,

$$
 \prod_{a\in A}V_{K_a}(t)=\prod_{b\in B}V_{K_b}(t)
 \quad\Longleftrightarrow\quad A=B .
$$

Each product is the Jones polynomial of the corresponding connected sum. This uses a single fixed input and disk. The same statement holds on a mixed disk unless all the twisted knots are units. The coherent statement includes the unknot as input. Every coherent nonzero twist leaves the unit class.

The proof identifies a factor unique to each index with at most one exception. The exceptional polynomial, if present, is nonconstant, so its multiplicity follows by cancellation. The [factor review](independence-review.md) and [final review](finalcheck.md) check both orientations and the connected-sum argument. The [twist review](triple-review.md) also records the trefoil counterexample to an initially proposed strict span estimate. The corrected result separates crossing number from polynomial span.

## What the result changes

The two accepted constraints are necessary. No knot passing the whole frozen comparison has been proved to violate either one. The checkerboard example already fails the earlier Taylor test at one. Moreover, removable crossings let a determinant-one knot pass both graph bounds on some drawing. An obstruction would have to exhibit a violating diagram of a knot meeting the comparison, or prove that a violation is unavoidable for a hypothetical nontrivial unit.

**Zero verified forward progress on strict object exclusion.** The comparison stays unchanged. There is no improved lower threshold for a counterexample's crossing number or reduced Khovanov rank and no improvement to the prime-unit count. The twist-family count concerns outputs that are generally outside the target set.

## Reproduction and status

Run `python3 -IB graphcheck.py` here. [Output](verification.txt) includes the triangle example, its mirror sum and the same sum after diagram padding. The checks are exact. Proof reviews are independent model assessments with the named external results as inputs. Nothing was submitted or pushed.

The [checkpoint](STATE.json) records when the deferred routes can resume. The historical Note 15 next action is superseded here. The next decision should test whether a new input actually distinguishes a possible nontrivial unit from the unknot.
