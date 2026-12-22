# Jones unknot detection at ascending number two

**The full Jones polynomial detects the unknot among knots of ascending number at most two.** Within the same class, nontrivial knots can agree with the unknot to arbitrarily high prescribed orders at both $t=1$ and $t=-1$.

| Manuscript | What to read | Files | Original checks |
| --- | --- | --- | --- |
| D08 · Two switches from a descending diagram and the logarithmic limit | Theorem 1.1 and the proof in §§2–5 | [PDF](JVP_two_switches.pdf) · [TeX](JVP_two_switches.tex) | [Bracket and cut identities](../../Detection/08-two-switches/JVP_two_switches_check.py) |
| D09 · Geometric descent at cuts of arbitrary width in the shadow cube | Lemma 2.1 and the construction of motions in §6 | [PDF](JVP_multiple_cuts.pdf) · [TeX](JVP_multiple_cuts.tex) | [Motion and rank checks](../../Detection/09-multiple-cuts/JVP_multiple_cuts_check.py) |
| D10 · Minimality and the monomial cut criterion | Lemma 4.1 on the knots $X_j$ | [PDF](JVP_minimality.pdf) · [TeX](JVP_minimality.tex) | [Laurent and bracket checks](../../Detection/10-minimality/JVP_minimality_check.py) |

## The two-switch theorem

Traverse a based oriented diagram. A descending diagram passes over each crossing at its first visit. Count how many crossings must be switched to achieve this, then minimize over all diagrams, basepoints and orientations. The result is the ascending number $a(K)$.

D08 proves that any nontrivial knot with $V_K=1$ must have $a(K)\ge 3$. It also covers diagrams with more switches when each connected component of the overlap graph has at most two vertices. In this graph two switched crossings are adjacent if their intervals between visits intersect, including by nesting.

[Ozawa](https://arxiv.org/abs/0705.3337) classified ascending number one as the twist knots and proved $b(K)\le a(K)+1$ for bridge number $b(K)$. [Higa](https://doi.org/10.1142/S0218216522500365) showed that knots of ascending number two can have arbitrarily large Seifert genus. The advance in D08 is the treatment of an overlapping pair of switches. The theorem leaves the general cases of bridge number three and ordinary unknotting number two open.

## Why the full polynomial matters

For each odd $j\ge 3$, D10 constructs a knot $X_j$ with ascending number two, bridge number three and determinant one. It satisfies

$$
\operatorname{ord}_{t=1}(V_{X_j}-1)=j+2,
\qquad
\operatorname{ord}_{t=-1}(V_{X_j}-1)=j.
$$

Thus for any fixed derivative cutoff, choose $j$ above the cutoff. All the tested values agree with the unknot at both points, although the displayed finite orders show that $V_{X_j}\ne1$. [Kalfagianni](https://arxiv.org/abs/math/0411384) previously obtained arbitrarily high finite-type agreement for hyperbolic knots. Here the two simultaneous orders are explicit and the ascending number stays equal to two.

## Geometry and scope

D08 reduces the bracket calculation to a two-dimensional space, restricts the possible motions, and shows that the remaining knot groups are cyclic. Lemma 2.1 is the key geometric step to check independently. The bracket tests verify the formulas once the presentation is given.

D09 supplies the realization of motions used in D10. Its general descent theorem requires additional Jones identities for smaller closures. A single equation $V_K=1$ has yet to supply those identities.

Page 2 of the [review](../JVP_review.pdf) derives a **separate** family from D08 and D09 whose extreme Jones coefficients are $2$ and $-2$. This shows that the two-switch theorem reaches beyond the semiadequate classes in [Stoimenow](https://arxiv.org/abs/math/0606255) and the almost alternating and Turaev genus one classes in [Lowrance–Spyropoulos](https://arxiv.org/abs/1707.05443).

[All four collections](../README.md)
