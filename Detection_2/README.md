# Jones detection across knot types and at roots of unity

These research drafts build on [revision fd72423](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/fd7242369ce6f00d5fd10799dbadeb59cf51d4fd). Both study the ordinary Jones polynomial with $V_U(t)=1$ for the unknot. Whether $V_K(t)=1$ forces $K=U$ remains open.

## Manuscripts

**Jones span and polynomial frequencies across knot types** · [PDF](jones-three-skill.pdf) · [TeX](jones-three-skill.tex)

Theorem 1.1 bounds the frequency of any prescribed Jones polynomial and the probability of small span. Each unoriented knot type receives equal weight if it admits a single diagram with at most $N$ crossings and Seifert-algorithm genus at most $g$. When $g$ increases to infinity with $g=o(\log N)$, these sets eventually contain every fixed knot. The result leaves sampling by crossing number alone open. Sections 5–8 give deterministic tests for matched diagrams.

**Cyclotomic tests and signed Whitehead doubles** · [PDF](jones-two-skill.pdf) · [TeX](jones-two-skill.tex)

For a uniform rooted diagram with $n$ crossings, the probability that $V_K$ equals one at any root of unity of order other than 1, 3 or 4 is exponentially small in $n$. A separate theorem treats every fixed pair of knots using evaluations on their signed Whitehead doubles. Sections 5–6 give a matched-diagram criterion and a six-strand writhe obstruction.

Both manuscripts are drafts for review. The finite checks below reproduce the appendix computations. The general arguments require separate mathematical review.

## Reproduce the computations

Use Python 3.10 or later with assertions enabled. Only the six-strand certificate needs SymPy, tested with version 1.14.0. Each script matches a listing in the corresponding TeX appendix. Run from this directory.

| Manuscript | Appendix | Program |
| --- | --- | --- |
| Polynomial frequencies | A.1 | [Trivalent graphs and square diagrams](check_span_and_squares.py) |
| Cyclotomic tests | A.1 | [Trefoil norms](check_cyclotomic_norms.py) |
| Cyclotomic tests | A.2 | [Matched examples](check_matched_examples.py) |
| Cyclotomic tests | A.3 | [Six-strand endpoint and Hecke coefficients](check_six_braid.py) |

```sh
python3 -B check_span_and_squares.py
python3 -B check_cyclotomic_norms.py
python3 -B check_matched_examples.py
python3 -B check_six_braid.py
```

## Build the papers

Each source contains its bibliography, figures and code. Use a TeX Live installation with pdfLaTeX and the required packages. Three passes resolve cross-references and page numbers.

```sh
mkdir -p build
for manuscript in jones-three-skill jones-two-skill
do
    for pass in 1 2 3
    do
        pdflatex -no-shell-escape -halt-on-error -output-directory=build "$manuscript.tex"
    done
done
```
