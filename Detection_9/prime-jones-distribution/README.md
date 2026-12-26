# Seifert genus and the distribution of prime knots with trivial Jones polynomial

[Paper](prime-jones-distribution.pdf) · [Self-contained LaTeX source](prime-jones-distribution.tex)

For each crossing bound, count oriented prime knot types of determinant one passing a fixed finite list of ordinary Jones evaluations. Theorem 1 proves that the contribution of prime Jones units above any diverging Seifert genus threshold has Cesàro mean zero relative to this population. All genera remain in the denominator. The upper mean for the full numerator is strictly below one. The same statements hold for a larger set defined by nonvanishing at a further finite field argument.

* Theorem 2 gives the finite insertion inequality. Section 2 derives the distribution and moment estimates from it.
* Sections 3–4 construct the longitude function and distinguish arc classes in each diagram.
* Sections 5–7 give the tangles, recover the entire system of insertions, establish infinitude of the comparison sets and prove Theorem 2.
* Theorem 10 allows the tests to vary. Corollary 11 constrains any population with positive upper mean.

The statements concern means over cumulative minimum crossing bounds. They do not establish pointwise convergence, zero mean for all genera, finiteness, or unknot detection.

## Reproduction

The source includes the bibliography and all three TikZ figures. A standard TeX Live installation with pdfLaTeX, the Palatino fonts and the packages named in the preamble suffices. Run the following commands in a directory containing the source.

```sh
for pass in 1 2 3
do
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error prime-jones-distribution.tex
done
```

[The optional arithmetic check](check.py) uses only the Python 3.9+ standard library. Run it with assertions enabled.

```sh
python3 -I check.py | cmp - check.txt
```

The check covers the eighteen-crossing construction and the order-41 filling, four examples for a prescribed field argument, and the arithmetic of the construction of linear cost for the 512 even periods through 1024. It also checks the numerical conversion of the exponential count bound in Section 2. The topological arguments are in the paper. The script is not needed for the proofs or for compiling the paper.

This research manuscript has received separate model reviews and arithmetic checks. It has no external peer review or formal proof certificate.
