# Jones unknot detection at ascending number two

**[Read the combined paper (PDF)](JVP_ascending_two.pdf)** · [AMS LaTeX source](JVP_ascending_two.tex) · [Research review](../JVP_review.pdf)

The 32-page manuscript combines D08, D09 and D10. Its main result is that **the Jones polynomial detects the unknot among knots of ascending number at most two**. Within this class, no fixed number of derivatives at $1$ and $-1$ suffices. The TeX file contains all four figures and the bibliography.

## The two-switch theorem

Traverse a based oriented diagram. A descending diagram passes over each crossing at its first visit. Count how many crossings must be switched to achieve this, then minimize over all diagrams, basepoints and orientations. The result is the ascending number $a(K)$.

Theorem 1.1 shows that any nontrivial knot with $V_K=1$ must have $a(K)\ge 3$. It also covers diagrams with more switches when each connected component of the overlap graph has at most two vertices. In this graph two switched crossings are adjacent if their intervals between visits intersect, including by nesting.

[Ozawa](https://arxiv.org/abs/0705.3337) classified ascending number one as the twist knots and proved $b(K)\le a(K)+1$ for bridge number $b(K)$. [Higa](https://doi.org/10.1142/S0218216522500365) showed that knots of ascending number two can have arbitrarily large Seifert genus. The advance here is the treatment of an overlapping pair of switches. The theorem leaves the general cases of bridge number three and ordinary unknotting number two open.

The proof occupies §§2–5. **Lemma 2.1** (pp. 6–7) gives one braid presentation for all four choices at the two marked crossings. This lets the proof recover the winding numbers from the two single-switch resolutions and use them in the double-switch calculation. Figures 1 and 2 show the local crossing model and the isotopies. **Lemma 2.2** proves the converse needed to realize prescribed motions by diagrams with the stated switch count.

The bracket calculation then reduces to two dimensions. Unitarity and a degree bound restrict the possible braid words, and the remaining presentations have cyclic knot groups. The computational checks below test the formulas once the presentation is given. The geometric argument is in §2.

## Two infinite families

Theorem 1.2 and §6 give two families of hyperbolic three-bridge knots of ascending number two.

**Reach of the theorem.** For the family $K_m$ from page 2 of the [review](../JVP_review.pdf), §6.1 proves that for every $m\ge 1$,

$$
(1+t)V_{K_m}(t)=t^2(2-t)(1+t^2)+t^{6m+1}(1-t)(1+2t^2).
$$

The span is $6m+1$ and the determinant is $36m-3$. The extreme coefficients $2$ and $-2$ exclude semiadequate knots, including closed three-braids, and also exclude almost alternating knots and knots of Turaev genus one. See [Stoimenow](https://arxiv.org/abs/math/0606255) and [Lowrance–Spyropoulos](https://arxiv.org/abs/1707.05443).

**Limits of finite tests.** For every odd $j\ge 3$, §§6.2–6.3 construct a knot $X_j$ of determinant one with

$$
\operatorname{ord}_{t=1}(V_{X_j}-1)=j+2,
\qquad
\operatorname{ord}_{t=-1}(V_{X_j}-1)=j.
$$

Every finite-type invariant of degree at most $j+1$ agrees on $X_j$ and the unknot. [Kalfagianni](https://arxiv.org/abs/math/0411384) previously obtained arbitrarily high finite-type agreement for hyperbolic knots. Here both orders are explicit and the ascending number stays equal to two.

## Beyond two switches

Theorem 7.1 gives a sufficient condition for reducing the number of switches at a traversal cut. It requires Jones identities for smaller closures. Sections 8–13 explain how the marked boundary and global minimality enter the argument and why finite Taylor data cannot replace those identities. Section 14 treats the logarithmic limit. Whether $V_K=1$ alone forces the unknot in general remains open.

## Original drafts and checks

The references in this table use each original draft’s numbering.

| Manuscript | What to read | Files | Original checks |
| --- | --- | --- | --- |
| D08 · Two switches from a descending diagram and the logarithmic limit | Theorem 1.1 and the proof in §§2–5 | [PDF](JVP_two_switches.pdf) · [TeX](JVP_two_switches.tex) | [Bracket and cut identities](../../Detection/08-two-switches/JVP_two_switches_check.py) |
| D09 · Geometric descent at cuts of arbitrary width in the shadow cube | Lemma 2.1 and the construction of motions in §6 | [PDF](JVP_multiple_cuts.pdf) · [TeX](JVP_multiple_cuts.tex) | [Motion and rank checks](../../Detection/09-multiple-cuts/JVP_multiple_cuts_check.py) |
| D10 · Minimality and the monomial cut criterion | Lemma 4.1 on the knots $X_j$ | [PDF](JVP_minimality.pdf) · [TeX](JVP_minimality.tex) | [Laurent and bracket checks](../../Detection/10-minimality/JVP_minimality_check.py) |

[All four collections](../README.md)
