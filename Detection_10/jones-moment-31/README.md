# The third color on a one-holed torus

[Paper XII](two-bands.pdf) · [TeX](two-bands.tex) · [Target](target.md) · [Checkpoint](STATE.json)

The two proposed detection steps are sufficient. [Page 1](two-bands.pdf#page=1) gives an equivalent test for detection by the reduced third color using the fixed square knot in one of the two separated bands of [Note 15B](../../Detection_9/jones-moment-15/satellite15.pdf). The more general genus-one assertion would imply it. Every genus-one Jones unit automatically has Alexander polynomial one, since its determinant is one.

[Page 9](two-bands.pdf#page=9) gives another exact test for detection by the third color. It suffices to exclude ordinary Jones units among untwisted Whitehead doubles of nontrivial knots. Those doubles have unknotting number one. The [Trial 11 argument](../../Detection_5/jones-trial-11/band.md) treats that exclusion as a hypothesis. The ordinary quadratic coefficient vanishes for all the doubles. A proof using mixed symbols would need the hypotheses that allow those symbols to be applied to the single successful crossing change.

## The formula

A genus-one surface with Alexander polynomial one has two distinguished zero-framed kernel curves. Let $A,B$ be their reduced third colors. Factor a positive exchange off the pair of bands to obtain a pure two-string link $S$ with vanishing framings and linking number. Write $C$ for the third color of its plat, and $T$ for its scalar on the three-dimensional summand when both strings are colored in dimension three. With $d=q+1+q^{-1}$, [Theorem 1](two-bands.pdf#page=3) gives

$$
V_{K(S)}=1+\frac{d}{d+1}\left(A+B-1+q^2C-(1+q^2)T\right).
$$

For separate knots $C=T=AB$. In general the [one-holed torus identity](two-bands.pdf#page=2) retains a mixed framed link. [The example](two-bands.pdf#page=5) has two unknotted kernel curves, yet its boundary has nonconstant Jones polynomial. No local knot insertions on these bands can make it a unit.

The ratio $R=((1+q^2)T-q^2 C)/(AB)$ is unchanged by tying arbitrary local knots into the bands. A unit with resulting kernel colors $X,Y$ satisfies $RXY=X+Y-1$. [Theorem 2](two-bands.pdf#page=7) gives an arithmetic procedure for the candidate polynomial pairs at every $R\ne1$. It gives a finite list if $R$ is Laurent integral. In general arithmetic progressions of shifts can occur in the procedure. Realizability is a separate question. For $R=1$ at least one kernel color must be one, a condition still compatible with the open problem.

## Further checks

* [The two-string calculation](explore.md) and [independent verification](fusion-review.md) also treat powers of a fixed string link. If any three different positive powers give units, every power does and one individual third color is one. Neither the first nor the second detection step supplies extra successful powers.
* [The skein calculation and braid family](torus.md) and [review](torus-review.md) extend the example to a commutator subgroup. The general formula uses no rational tangle assumption.
* [The invariant under local additions](interaction.md) and [review](interaction-review.md) include the exponent test and the limits of further divisibility filters.
* [The four-strand analysis](b4.md) and [review](b4-review.md) separate a braid kernel from the equation for one closed knot. A nontrivial generic Burau kernel on four strands would contradict the universal lifting implication, possibly after taking cables. On four strands themselves the kernel argument requires nontrivial action in one of two six-dimensional sectors. Two verified pairs of closed four-braids have identical writhe and separate fundamental traces but different third colors. Neither pair has $V=1$. The local Burau preprint is not used as a proved input.
* [Manuscript review](paper-review.md) and [closing argument](last-review.md). These and the other checks are internal mathematical reviews. No external peer review or formalization is claimed.

## Reproduce the checks

Run inside this directory with Python 3 and assertions enabled. The scripts are self-contained. The TeX requires three passes of pdflatex.

~~~sh
set -eo pipefail
for name in boundary torus_check b4
do
  python3 -IB "$name.py" | cmp - "$name.txt"
done
for u in 1 2 3/5
do
  echo "u=$u"
  python3 -IB explore.py "$u"
done | cmp - explore.txt
sha256sum --check SHA256SUMS
~~~

## Open step

For the [Habiro coefficients](two-bands.pdf#page=9), $V=1$ gives $H_1=0$ as a Laurent identity. The outstanding implication is exactly $H_2=0$ on that locus. The [sharp congruence for equal Jones values](../../Detection_1/JVP_ribbon.pdf) gives a fixed factor of $H_2$ but leaves a free quotient. The next argument must use the ordinary value being one on an actual knot. The identity of the two fundamental traces in the four-braid examples illustrates why equality of two arbitrary ordinary values cannot suffice.
