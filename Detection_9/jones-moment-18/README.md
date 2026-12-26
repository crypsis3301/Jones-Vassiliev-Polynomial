# Note 18. One small filling and all its competitors

[Paper](fillings18.pdf) · [LaTeX](fillings18.tex) · [Exact calculation](plats18.py) · [Expected output](plats18.txt) · [Checkpoint](STATE.json)

Write $V_K$ for the ordinary Jones polynomial normalized by $V_U=1$, $c(K)$ for minimum crossing number and $\Sigma_2(K)$ for the double branched cover. Call a knot with $V_K=1$ a unit, including the unknot. We still do not know whether there is a nontrivial unit or whether the number $q$ of oriented nontrivial prime units can be finite and positive.

## Exponentially many prime neighbors of every knot

[Theorem 1](fillings18.pdf#page=1) applies to **every** knot $K$, including the unknot, composite knots and any hypothetical counterexample. There are absolute constants $C,\gamma>0$. For every integer $N\ge C(c(K)+1)$ there are at least $e^{\gamma N}$ distinct prime knots $J$ with the following properties, counting even up to reflection and reversal.

* Each $J$ has at most $N$ crossings and is exactly one crossing change from $K$.
* The integral first homology groups of the double branched covers, with their torsion linking pairings, agree. In particular $\det J=\det K$.
* The sum of absolute Jones coefficients and the reduced mod-two Khovanov rank of $J$ are each at least $e^{\gamma N}$.
* The sum of the volumes of the hyperbolic pieces of $\Sigma_2(J)$ exceeds that for $\Sigma_2(K)$ by at least $\gamma N$.

**The stronger assertion controls every competing rational filling at once.** The construction gives exponentially many two-string tangles, each with a distinguished filling returning $K$. Every other rational slope that produces a knot gives a prime knot with the growth and volume bounds. The integral of $\log\max(1,|V_J|)$ against uniform probability measure on the circle is already at least $\gamma N$. Different tangles give disjoint sets of competing knot types. The crossing budget, distance one and homology assertion apply to selected competitors. The general competing slope has no complexity bound.

The [uniform estimate](fillings18.pdf#page=3) comes from a repeated box whose cap gives the unknot while its other bracket coefficient grows on part of the circle. An integral Laurent polynomial belonging to the filling controls how far that growth can cancel. The [cover construction](fillings18.pdf#page=7) keeps track of primality and separates the outputs by their hyperbolic pieces. The [linear cost estimate](fillings18.pdf#page=13) makes the threshold uniform in $K$.

All the neighbors counted here are **nonunits**. In particular one can preserve determinant one and the homology of the double cover even while making every competitor expensive in Jones coefficients. There is no implication that a unit has a second unit filling.

## A converse for the test on cuts

[Theorem 4](fillings18.pdf#page=14) starts with any marked two-string tangle $T$ whose cap gives $K$. Add the two boxes $D_m,D_n$ of [Section 2](fillings18.pdf#page=3). The cap still gives the same knot. For the open tangle compute the reflected bracket $H$ and ask whether

$$
 Q=\frac{1-dH}{1-d^2}=P(x)P(x^{-1})
 \quad\text{for some integral Laurent polynomial }P.
$$

Here $x=-t$ and $d=-A^2-A^{-2}$ with $t=A^{-4}$. A failure excludes every rational unit filling of that open tangle.

* If $V_K=1$, every pair $(m,n)$ passes.
* Otherwise the passing pairs form a finite union of translates of subgroups of rank at most one in $\mathbb Z^2$. Only $O_T(M+1)$ of the $(2M+1)^2$ pairs in the square of radius $M$ pass, and only finitely many on $(m,m^2)$ pass.
* One list of $O(C\log(2C))$ pairs with entries of size $O(C)$ suffices for **all** input tangles drawn with at most $C$ crossings. Each nonunit input has a failure witnessed by a simple reciprocal quadratic factor modulo a prime of size $O(C)$.

These counts concern many presentations of one knot. The proof of sparsity starts from $V_K\ne1$. To use the test for unknot detection we would need to force a failure from topology alone.

## What changed in the earlier comparison

[Pages 19–20](fillings18.pdf#page=19) exhibit two prime six-plats with diagrams of 322 and 610 crossings. They have determinant one, vanishing determinant curvature and agreement with the unknot through order eight at one. Both pass the earlier condition on every mixed three-point disk triggered by a twist of determinant greater than one. Both fail the norm test on an explicit cut without adding boxes, modulo 13 and 41 respectively.

The [full comparison](paperendreview.md) includes Trial 26 C2, the additional rank, width and signature tests of Note 05 as specified in Note 13, and the determinant-triggered condition on all summands. Including mirrors gives at least two distinct exclusions through 322 crossings and four through 610, by the distinct degree intervals. These crossing bounds describe diagrams. The examples already fail a stronger polynomial disjunction in Note 13 outside the fixed comparison. No improvement follows for the possible crossing numbers, ranks or asymptotic count of genuine prime units.

## Reproduction and review

Run from this directory with Python 3 and a LaTeX installation including TikZ. The script uses the standard library and assertions.

```sh
python3 -I plats18.py | cmp - plats18.txt
sha256sum --check SHA256SUMS
mkdir -p build
for pass in 1 2 3
do
    pdflatex -output-directory=build -halt-on-error -interaction=nonstopmode fillings18.tex
done
```

The archived PDF includes its build date. The checksum covers that file. Rebuilding can change PDF metadata.

| Subject | Research record | Independent checks |
| --- | --- | --- |
| Uniform analytic estimate | [Isolation](isolation.md) | [Estimate](isoreview.md) |
| Covers and the count | [Construction](cover.md) | [Topology](coverreview.md), [integrated proof](paperreview.md) |
| Parameter sets and finite lists | [Sparsity](sparse.md), [linear bounds](linear.md) | [Norm test](normreview.md), [integrated proof](paperendreview.md) |
| Examples and comparison | [Strategy](strategy.md), [integer smoothing](plats18.py) | [Comparison](strictreview.md), [tensor calculation](paperendreview.md) |

The [target](target.md) and [selection record](selection.md) describe the starting point. The paper and Python computation are the main deliverables. Earlier working files document intermediate versions. Some of their historical links refer to other directories of the local prototype.

Two separate investigations are included as working notes. The [cover analysis](hyper.md) and [review](hyperreview.md) restrict the action of the deck involution if prime units do not grow exponentially. Several possibilities remain, including a fixed hyperbolic piece. The [higher-width argument](explore.md) and [review](explorereview.md) give an obstruction when both reflected forms are negative and their product exceeds one. The [alternative cut calculations](cuts.md) are exploratory. These supplements are outside the paper.

The proofs received separate model reviews, including a second computation of the examples. This is a local research draft without formal verification or external peer review.

## Next experiment

If a nontrivial unit exists, some nontrivial prime unit exists by multiplicativity and the normalization at one. Choose a nontrivial **prime** unit of least crossing number among such primes, then a minimum diagram. Remove each crossing ball in turn and compute the reflected forms of the exteriors. Seek a relation among those forms forced by minimality and the hyperbolic pieces required by Note 17. The aim is to force a simple irreducible reciprocal factor in some modular reduction of one of the norm tests without first assuming $V_K\ne1$. Test the relation on the unknot, on the two six-plats and on the deliberately isolated fillings of Theorem 1. A crossing-ball strategy would need its own sufficiency proof.
