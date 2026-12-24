# Jones detection · Trials 1–10

Start with the [collected notes](jones-collected.pdf) and the [master TeX file](jones-collected.tex). The volume brings the arguments together by mathematical dependency. It uses the strongest retained versions of repeated estimates and includes the limitations of the tests. The four companion papers below supply earlier proofs. The [README](README.md) summarizes the main detection results and explains the remaining gaps.

We use the ordinary normalization $V_U=1$. Zero growth means finitely many unoriented knot types with $V_K=1$ for each fixed upper bound on diagram genus. Sections 10 and 11 address arbitrary classical knots. They leave open whether any nontrivial unit must force positive growth. The test diagrams that pass particular checks are unknots.

## Guide by round

| Work | Volume | Sources and companion proofs |
|---|---|---|
| 1 · Uniform knot types, rooted diagrams, cyclotomic norms | §1, pp. 2–3 | [Frequencies](jones-three-skill.pdf) · [TeX](jones-three-skill.tex) and [Cyclotomic tests](jones-two-skill.pdf) · [TeX](jones-two-skill.tex) |
| 2 · Absolute counts and connected powers | §1 | [Counting knots with Jones polynomial one](jones-unit-counts.pdf) · [TeX](jones-unit-counts.tex) · [Powers](01-counts.tex) |
| Growth analysis following 2, with joint results of 3 | §§2–3, pp. 4–15 | [Filling and multiplicity](02-filling.tex) · [Directions](02a-directions.tex) · [Prime families and equality](02b-primefamilies.tex) |
| 3–4 · Consequences of one oriented prime, rank and long twists | §4, pp. 16–22 | [Prime constraints](03-primes.tex) |
| 5 · Gradings and branched covers | §5, pp. 23–25 | [Gradings](03b-gradings.tex) |
| 5–7 · Decision procedures, generating functions and crossing budgets | §6, pp. 26–32 | [Effective tests](04-effective.tex) |
| 4–6 · Additional colors, rational fillings, reflected stacks and cancellation | §7, pp. 33–42 | [Colors and marked tangles](05-colors.tex) |
| 7–8 · Selection of a minimum, twist rank and finite tests | §8, pp. 43–46 | [Isolation](06-isolation.tex) |
| 8–9 · Simultaneous transfers, signed forms, span and shortest routes | §9, pp. 47–50 and §10.1 | [Transfers](07-transfers.tex) · [Simultaneous face tests](jones-face-tests.pdf) · [TeX](jones-face-tests.tex) |
| 10 · Equal costs, two switches, paired reconnections, joint surgery and switch distances | §10, pp. 51–57 | [Paths](08-paths.tex) · [Reconnections](08a-reconnections.tex) · [Several bands and layers](08b-layers.tex) |
| 10 · Shared and subsequent work on closure tests, disks and braids | §11, pp. 58–61 | [Tangle proofs](09-tangles.tex) |

These are research drafts, with independent model reviews of selected arguments. Section 2 gives the filling argument used later. The notes identify results taken from external papers and preprints. The original companion sources precede the collected volume. Notation and theorem numbers within each companion are local. The research comparison and grading records are maintained separately from the mathematical papers.

## Build and reproduce

Keep all files together. From this directory run the following commands with a full TeX Live installation, Python 3.10 or later and SymPy available to that interpreter. Only the six-braid calculation needs SymPy. Do not disable Python assertions.

~~~sh
sha256sum --check SHA256SUMS
for pass in 1 2 3
do
    pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode jones-collected.tex || exit 1
done
for script in check_*.py
do
    python3 -I -B "$script" || exit 1
done
~~~

The numbered sources and [opening page](opening.tex) are inputs to the master. Each companion has its own preamble. The checksum file describes the distributed files before rebuilding. PDF metadata may change on recompilation.

* Trials 1–2 use [norms](check_cyclotomic_norms.py), [matched examples](check_matched_examples.py), [span and squares](check_span_and_squares.py), [six braids](check_six_braid.py), [circuits](check_circuits.py) and [costs](check_count_costs.py).
* The [face tests](README.md#reproducing-the-face-tests) give the six checks for Trial 9.
* In Trial 10 [height checks](check_heights.py) verify strip isolation and two changes on the same route. [Vacancies](check_vacancies.py) checks both reconnection examples. [Layers](check_layers.py) checks the corrected signs, the simultaneous reduction from 18 to 16 and the six-height counts. [Closures](check_closures.py) checks the reconnection forests through six arcs. These finite checks illustrate steps in the proofs. They do not establish the general implications by enumeration.

Earlier source snapshot [a6bda073](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/a6bda07394ab30e386011d409861e4bd8871be66) supplies the Detection_2 and Detection_3 manuscripts.
