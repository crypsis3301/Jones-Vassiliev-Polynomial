# Simultaneous face tests for Jones detection

[Working paper](jones-face-tests.pdf) · [TeX source](jones-face-tests.tex)

A cofacial monomial at a hypothetical globally first nontrivial knot with ordinary Jones polynomial one would force at least linear growth at a bounded diagram genus. Under fixed-genus finiteness the note gives simultaneous span bounds. The final theorem extends the growth test across intervening strands along shortest paths. A second test restricts the signs and magnitudes of twists permitted by a Jones identity.

The paper gives two 71-crossing drawings of the unknot on which **every** face sum has multiple terms. The second drawing already passes all of these tests at the level of first derivatives. A one-step extension exposes a monomial on each drawing. Both have a unity direction at distinct occupied strips. Whether such simultaneous exclusions can occur at an isolated global minimum remains open.

## Reproduce

Use Python 3.10 or newer with assertions enabled. The programs use only the standard library. Run them from the directory containing this file.

```sh
python3 -I -B check_no_hits.py
python3 -I -B check_roots.py
python3 -I -B check_no_hits_alt.py
python3 -I -B check_triangle.py
python3 -I -B check_route.py
python3 -I -B check_controls.py
```

* The [main certificate](check_no_hits.py) includes all braid and bridge moves. It uses unequal evaluations as certificates of polynomial inequality and bounded integer coefficients for the exact comparison at sites 3 and 59.
* The [matrix and root check](check_roots.py) reconstructs the four smaller controls in the paper and checks their 485 cofacial pairs.
* The [alternative certificate](check_no_hits_alt.py) uses directed face walks, rational inversion and a separate unmarked closure sum for the last pair. It imports the braid and Reidemeister routines from the main certificate. The input format of that file is part of the replay.
* The [triangle test](check_triangle.py) checks both drawings, including the 459 nonzero defects after the move.
* The [one-step route](check_route.py) verifies the exact monomial and closure costs after the two added crossings.
* The [other controls](check_controls.py) include the 34-crossing intermediate drawing and [Burton et al., Figure 9](https://arxiv.org/pdf/2104.14076#page=13).

Run pdfLaTeX three times on the source for references and page totals. The figures, computational argument and bibliography are in the TeX file. The note is part of the Jones research project following [Counting knots with Jones polynomial one](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/a6bda07394ab30e386011d409861e4bd8871be66/Detection_3). The arguments have been checked by independent model instances. They have not undergone external peer review or formal proof checking.
