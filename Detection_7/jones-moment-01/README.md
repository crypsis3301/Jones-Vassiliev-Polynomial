# Bounds for the Jones phase moment

[Research note](moment.pdf) · [TeX](moment.tex) · [Numerical verification](verify.py)

The question is whether the all-knot visibility moment has finite lower limit. This is equivalent to finiteness of the oriented prime classical knots with ordinary Jones polynomial identically one. The question remains open.

## Results

* At any fixed budget the derivative of the phase series paired with its coefficientwise conjugate gives a positive count. Its single-prime terms reach the top cost. Sections 1–2 use this to bound the exact moment from below and to rule out a class of multiplicative substitutes based on finite Jones tests.
* Section 3 proves that for every fixed exponential weight the convergence test for the square root of the accumulated energy is exactly as strong as the corresponding weighted prime count. Section 4 checks the limits of possible lower bounds in the abstract arithmetic model.
* Sections 5–9 improve the global summability base for oriented knots with Jones polynomial one from 9.855 to 9.456. The base for all oriented knots is 9.459 with the Fox test omitted. These compare upper bounds. Neither gives an estimate independent of the crossing budget.
* The earlier [tree calculation](tree.md) records a preliminary sufficient condition giving 9.52. The paper uses the stronger matrix norm condition in Section 6. The final certificate uses both verify.py and tree.py.

## Reproduction

Run the following in this directory with Python 3.10 or later and a LaTeX installation with mathpazo and TikZ.

    python3 -IB verify.py
    pdflatex -interaction=nonstopmode -halt-on-error moment.tex
    pdflatex -interaction=nonstopmode -halt-on-error moment.tex

The arithmetic checks use the Python standard library. The rational inequalities and examples are rerunnable. The limiting, topological and counting arguments require the proofs in the manuscript and cited references. The review was by independent models, without formal theorem proving or external peer review.

The earlier inputs are the [arithmetic companion](../jones-distribution/jones-arithmetic.tex), [Detection 6](../../Detection_6/README.md) and [Trial 21](../jones-trial-21/RESULTS.md). The baseline revision is 1cef0bf04425265b9c0c4023190469d831350e9f.

## Review and next target

The review reconstructed the positive coefficient and the combined two-coordinate bound, checked the spectral factor example by the rank of its real Jacobian, verified the ordered tensor contraction and the small-map count, and compared the tree recursion against explicit closure through nine nodes. At base 9.456 the exact sum slack is positive. It becomes negative at the same parameters without the Fox exclusion. The program also tests 252 prime lists and weights against the two convolution identities through budget 28.

A nonnegative quantity left to control is the marked count in Section 1. Its mixed terms contain one prime and a disjoint square-free product with double cost. Test an upper estimate for this quantity using global diagram constraints before another refinement of the triangular-region count. Purely local triangle and sum restrictions leave the common-sign template assignments. A bound on the marked coefficient alone would still require an argument controlling the rest of the phase moment.
