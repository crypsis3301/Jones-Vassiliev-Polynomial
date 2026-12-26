# Note 17. The geometry forced by an ordinary Jones unit

[Paper](curvature17.pdf) · [LaTeX](curvature17.tex) · [Exact tests](curvcheck.py) · [Expected output](verification.txt) · [Norm test](normcheck.py) · [Certificate](normcheck.txt) · [Research checkpoint](STATE.json)

A unit is an oriented classical knot with $V_K=1$. The unknot qualifies. The primary question of whether any other knot qualifies is open here. So is the question of whether the number $q$ of oriented nontrivial prime exceptions can be finite and positive.

## What every counterexample would have to satisfy

**Each nontrivial prime factor has a hyperbolic piece in its double branched cover.** This includes a closed hyperbolic cover as one piece. The knot itself can have a satellite presentation. No special presentation or second unit filling is assumed.

For a closed orientable three-manifold $M$, let $\mathcal V(M)$ be the sum of all hyperbolic volumes in its decomposition along spheres and tori. This equals real simplicial volume times the volume of one regular ideal tetrahedron. If $\Omega(K)$ counts nontrivial prime factors with repetition, then [Theorem 7](curvature17.pdf#page=16) gives every ordinary unit the bounds

$$
 \mathcal V(\Sigma_2(K))\ge0.9427\,\Omega(K),\qquad
 \mathcal V(\Sigma_n(K))\ge \frac{0.9427}{3}\,n\,\Omega(K)
 \quad(n\ge2).
$$

Taking connected sums of copies of one hypothetical counterexample multiplies both sides by the same number. Thus a finite nonempty set of prime exceptions is consistent with the inequalities. The [large-degree estimate](curvature17.pdf#page=18) also proves convergence of the normalized volumes to the exterior volume, uniformly in relative error for all knots with positive exterior volume.

## The mechanism

For a determinant-one knot put $C(K)$ equal to the second derivative of $\log |V_K(-e^{i\theta})|$ at zero. It vanishes for a unit.

* [Theorem 2](curvature17.pdf#page=3) cuts **any** such knot in four points and closes each piece against the other piece's integral slope. Both new knots have determinant one. Their curvatures add with an interaction term $2X(T)X(W)$. The two integers depend separately on the unmarked tangles.
* [Theorem 1](curvature17.pdf#page=1) gives a sharp lower bound of 48 for nontrivial determinant-one arborescent knots. The interaction is at least 288 on an internal edge after reduction. The three-leaf calculation uses control of a cubic phase under continued fractions.
* [Theorem 4](curvature17.pdf#page=8) extends the lower bound to graph knots and to trees allowing parallel copies of long graph knots. This extra step deals with pieces exchanged by the deck involution. [Lemma 5](curvature17.pdf#page=12) proves the needed topological classification in the integral homology sphere case.
* [Theorem 6](curvature17.pdf#page=15) gives $C(K)\ge48\Omega(K)$ if the double cover has no hyperbolic pieces. Applying this to **each** prime factor is stronger than applying it just once to the original knot. Multiplicativity forces determinant one and curvature zero on every factor of a unit.
* [Proposition 8](curvature17.pdf#page=19) identifies the determinant-one curvature spectrum with no hyperbolic pieces as $48\mathbb Z_{\ge0}+216\mathbb Z_{\ge0}$. With unrestricted topology it is $24\mathbb Z$. Explicit nonunits of curvature zero show why the calculation alone does not settle detection.

* [Proposition 9](curvature17.pdf#page=21) goes beyond curvature. The two reflected brackets must give a product $F(t)F(t^{-1})$ after the subtraction and division in the proposition. A simple fifth cyclotomic factor modulo two rules out every rational filling of the [example](curvature17.pdf#page=22), even though one filling has determinant one and zero curvature and the quotient is strictly positive over the whole circle. This separates the norm condition from those two necessary tests alone.

## Research record

The [first two tests](selection.md) did not force a prime merger or a smaller shared summand. The useful new input was the [reflected bracket](free.md) and its behavior under [branching](branch.md). The independent [Gram review](gramreview.md) identified a failure of a proposed uniform estimate away from the determinant. The change to a second-order calculation at the determinant avoids that failure.

The main reviews cover the [splitting and three-leaf proof](curvverify.md), [parallel and ordinary graph knots](ropereview.md), [classification](jsjreview.md), [volume estimates](volverify.md), [Sections 1–10](paperaudit.md), [Sections 11–18](endaudit.md) and [the norm and example in Sections 19–20](normaudit.md). The [computational record](curvcheck.md) includes exploratory extensions beyond the paper. Only the integrated statements in the paper are claimed here. The assignments used fresh model contexts. There has been no formal verification, external peer review or determination of priority.

The independent [mutation result](rigid.md) and [review](mutreview.md) obstruct merging prime summands by closed torus or genus-two mutation. The [twisting report](geom.md) is preliminary. It does not supply the missing geometric forcing theorem. The [fixed-order argument](branch.md) and [review](treereview.md) treat even orders from 12 to 26. The auxiliary [larger-order three-leaf proposal](quant.md) is unreviewed and is unnecessary for the paper.

Run `python3 -I curvcheck.py` and `python3 -I normcheck.py` in this directory and compare with the two output files. For the paper run `pdflatex -halt-on-error curvature17.tex` three times. The paper is self-contained apart from the results it cites.

The [frozen comparison](target.md) stays unchanged. There is no certified example satisfying **all** its tests and failing the new ones, no new attainable crossing or reduced mod-two Khovanov rank threshold, and no improved upper count of prime units. The geometric lower bounds and the curvature spectra concern different quantities. All work is local at the Jones repository baseline `9886e08473f894aaa4a4941c458e15037a510631`.
