# Four studies of the Jones polynomial

These four collections address four questions about the normalized Jones polynomial, with $V_{\bigcirc}(t)=1$. The [research review](JVP_review.pdf) compares the results with earlier work and gives further deductions on pages 2 and 5.

| Collection | Main result | Start with |
| --- | --- | --- |
| [Jones unknot detection at ascending number two](01-ascending-number-two/) | The full polynomial detects the unknot in this class, while bounded Taylor data at both $1$ and $-1$ can miss nontrivial knots. | [Combined paper, Theorems 1.1 and 1.2](01-ascending-number-two/JVP_ascending_two.pdf) |
| [Finite-type invariants and extremal knot shadows](02-extremal-knot-shadows/) | Two coefficients distinguish at least $n$ knot types on every reduced shadow with $n\ge 3$ crossings. | [Combined paper, Theorems 1.1–1.4](02-extremal-knot-shadows/JVP_extremal_shadows.pdf) |
| [Quantitative realization and asymptotic Jones detection](03-quantitative-realization/) | A single shadow realizes a prescribed range of finite Jones data. This yields a gap in growth rates between growing finite tests and the full polynomial. | [Combined paper, Theorems 3.1 and 5.1](03-quantitative-realization/JVP_quantitative.pdf) |
| [Arithmetic and complexity of the Jones polynomial](04-arithmetic-and-complexity/) | A congruence links finite Jones data to branched-cover homology in every four-move class. Computing a derivative of fixed positive order takes polynomial time at $-1$ and is #P-hard at primitive cube roots. | [Combined paper, Theorems 9.1, 12.1–12.2 and 17.1](04-arithmetic-and-complexity/JVP_arithmetic.pdf) |

## Reading the collection

The general implication $V_K=1 \Rightarrow K=\bigcirc$ remains open. The first collection proves a restricted implication. The third gives equivalent formulations of the unrestricted problem. The individual guides identify the hypotheses, the comparison with earlier results, and the computations that can be reproduced.

The manuscripts are working drafts. The [ascending-number paper](01-ascending-number-two/JVP_ascending_two.pdf) brings D08, D09 and D10 together and includes the infinite family from the review. The [shadow paper](02-extremal-knot-shadows/JVP_extremal_shadows.pdf) combines the sharp bounds with D04 and the coordinate-face result from D03. Its [verifier](02-extremal-knot-shadows/JVP_extremal_check.py) reproduces the finite check in Appendix A. The [quantitative paper](03-quantitative-realization/JVP_quantitative.pdf) combines D05, D01 and D14 with the sharp order-eight result from D02. Its [verifier](03-quantitative-realization/JVP_uniform_check.py) checks the interpolation identities and three examples that pass order seven.

The [arithmetic paper](04-arithmetic-and-complexity/JVP_arithmetic.pdf) combines the applications and Kirby Problem 1.90 drafts with the [four-move construction](../03-four-moves/JVP_four_moves.pdf). Its [verifier](04-arithmetic-and-complexity/JVP_arithmetic_check.py) checks the braid calculations, singular Pfaffian formulas and graph reductions. Theorem 17.1 proves that the hardness persists when the four-move class, a finite list of Jones coefficients and the branched-cover homology with its linking form are fixed simultaneously.

The ten original manuscripts remain available as unchanged copies from [revision edae810](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/edae810093ca774356a364d49e494a11948ac0a5). Draft numbers refer to the [detection series](../Detection/README.md). The guides link to the verification programs in their original directories. The [repository index](../README.md) lists the full set of drafts.

## TeX convention

Use AMS style for new research notes in this collection. The sources use the `amsart` document class, with numbered theorems, proofs, and references. Draft 14 has two PDF editions generated from one source.
