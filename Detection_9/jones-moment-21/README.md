# A fixed crossing allowance for Jones units

[Paper III](fixed-fields.pdf) · [LaTeX source](fixed-fields.tex) · [Paper II](../jones-moment-20/jones-all-genera.pdf) · [Paper I](../prime-jones-distribution/prime-jones-distribution.pdf)

## Pointwise detection

Count each oriented nontrivial prime knot type once in the oriented three-sphere, using minimum crossing number. Let $U_N$ count those through $N$ with $V_K=1$ identically and $P_N$ those through $N$ of determinant one. [Theorem 1](fixed-fields.pdf#page=1) gives

$$
\frac{U_{N-28}}{P_N}=O\left(\frac{1}{\sqrt{\log\log N}}\right).
$$

The estimate holds for all sufficiently large $N$ in all genera. The numerator stops 28 crossings earlier than the denominator. The equivalent estimate with $U_N$ and $P_{N+28}$ also holds. For the denominator counting all prime knots, the same upper bound follows by enlargement.

We may restrict the determinant-one denominator further by requiring Jones value one at any fixed finite list $S$ of complex roots of unity or units in finite commutative rings with identity. For that population $P_N(S)$, replace 28 by a constant $s(S)$ and allow the implicit constant to depend on $S$. Use zero for empty ratios.

Paper II allowed any difference tending to infinity. Paper III fixes the difference once and for all. [Section 6.4](fixed-fields.pdf#page=17) gives numerical examples separating the two conclusions and separating both from the open equal-bound question. Along any sequence with $U_N/P_N$ bounded below by a positive constant, the fraction of units through $N$ in the last 28 crossing levels must tend to one. The paper leaves possible spikes in those levels uncontrolled.

## Proof map

* [Lemma 4 and Proposition 5](fixed-fields.pdf#page=4) locate a turn on a directed path by a pair of arcs and a bounded longitude correction. The location survives a change of the second arc. This controls branching of the JSJ tree with at most two marked arcs at a time.
* [Theorem 6](fixed-fields.pdf#page=6) bounds the number of prime types admitting any diagram with at most $M$ inequivalent admissible single arcs and unordered pairs in the specified family by $\exp(\exp(\exp(bM^2)))$, for $M\ge2$ and absolute $b$. The equivalence must match the entire system. In composing pieces, the first degree at which two vectors of turns differ in the Magnus expansion controls the number of possible refinements. The order-three quotient of Paper II then bounds knot types.
* [Lemma 8](fixed-fields.pdf#page=11) and [Proposition 9](fixed-fields.pdf#page=13) construct two tangles that carry the same meridian as the original strands. A word of turns and twists has a prescribed projective bracket action and a simultaneous integral slope congruence. [Lemma 10](fixed-fields.pdf#page=14) gives two choices costing 14 crossings each over the eight-element field. For $-2$ modulo 11 it gives cost 17. Neither cost is claimed optimal.
* [Section 6](fixed-fields.pdf#page=15) uses the gluing and simultaneous recovery proofs of I and II. Each old qualifying ball contributes an ideal factor. For inputs failing membership in the $h$th power the number of possible subsets to undo is bounded by $\binom{k+h-1}{k}$. Summing for $k=1,2$ suffices. Thus the determinant-only estimate costs at most $2\cdot14$ extra crossings.

## Divisibility

[Theorem 2 and Corollary 3](fixed-fields.pdf#page=2) impose zeros over finite fields. Fix a common even twist and writhe period $D$ at the old tests as in I. For the empty list take $D=2$. Let $\mathfrak m$ be a maximal ideal of $\mathbb Z[t,t^{-1}]$ with finite residue field and $r$ the multiplicative order of $-t$ modulo $\mathfrak m$. For $r\ge7$ and $r\nmid D$, count the knots in $P_N(S)$ failing $V_K\in\mathfrak m^h$. With allowance $2C_{\mathfrak m}$ in the denominator their share is $O_S(h^2/\sqrt{\log\log N})$. The threshold and implicit constant are uniform in the extra field and $h\ge1$.

At equal crossing bounds the failure share averaged over $1\le N\le X$ is $O(1/\log\log\log X)$ for every fixed finite collection, even with $h=\lfloor(\log\log X)^\delta\rfloor$ and $0<\delta<1/4$. [Theorem 11](fixed-fields.pdf#page=16) allows the collection to grow slowly. In particular, for any fixed rational $u$ other than $0,1,-1$ there is a finite exceptional set of primes. For any fixed product of powers of primes outside that set, the mean share for which this product divides the numerator of $V_K(u)$ tends to one.

None of these statements proves pointwise convergence at equal bounds, absolute finiteness of prime units, or unknot detection. No new crossing number or reduced mod-two Khovanov rank is excluded for an actual Jones unit. Even the larger set that fails one specified ideal test contains exponentially many prime types.

## Review and reproduction

The integrated source supersedes the working notes. See the separate manuscript reviews of [geometry](geometry-audit.md), [arithmetic](field-audit.md) and [counting](count-audit.md). The reviewed wording was clarified about reference arcs, paths, shear choice, monic polynomials and finite products. The reviews are independent model checks relying on the cited earlier results. There is no formal verification, external peer review or priority claim.

[Exact calculations](check.py) and their [transcript](check.txt) cover both small pairs and two examples of the general construction, including the full bracket algebra in characteristic two. These tests verify finite calculations only. Run from this directory with Python 3.9 or later and pdfLaTeX.

```sh
sha256sum --check SHA256SUMS
python3 -I check.py | cmp - check.txt
mkdir -p build
for pass in 1 2 3
do
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory=build fixed-fields.tex
done
```

[Research checkpoint](STATE.json) · [Original target](target.md) · [Selection](selection.md)
