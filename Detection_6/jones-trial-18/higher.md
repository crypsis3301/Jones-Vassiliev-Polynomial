# Brunnian sites, coefficient precision and primeness

At [ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76) the goal is finiteness for prime classical knots with $V=1$. This note supplies a topological argument for high-precision examples. The fixed-target application requires a braid with the coloring property below. The primeness proof uses that property only once, to verify that one rational filling has a double cover different from $S^3$.

## A general gluing lemma

Choose $d\ge2$ disjoint two-strand sites on an unknot $U$. At each site the strands are parallel as unoriented arcs and oppositely oriented along the knot. Designate the straight tangle as zero. Suppose every tuple of integer full twists with a zero entry gives an unknot, and some full tuple of integer full twists gives a knot whose double branched cover is different from $S^3$.

Remove the interiors of the balls of the sites. The double cover $E$ of the remaining tangle is the exterior of a $d$-component link in $S^3$. Indeed, the branched cover of $U$ is $S^3$, and each deleted piece lifts to a solid torus, as the double cover of a disk at two points is an annulus. The link consists of the cores of these solid tori. All the rational twist replacements amount to Dehn fillings of $E$, with the zero choices restoring the original solid tori.

The link is nonsplit. Otherwise a splitting sphere in $E$ would divide its components into nonempty parts $I,J$. For the exceptional full tuple, filling just $I$ with the prescribed twists and using zero on $J$ gives $S^3$. Thus the side containing the fillings of $I$ is a ball by the Schoenflies theorem. The same argument with $I,J$ reversed proves that the filled side of $J$ is a ball. Gluing these two balls would give $S^3$ for the full tuple, a contradiction.

Consequently $E$ is irreducible, since every sphere in it has a ball side missing the link. Each boundary torus is incompressible. In an irreducible orientable manifold, compressing a boundary torus along a disk gives a sphere bounding a ball on the side away from the boundary. Restoring the handle gives a solid torus with no other boundary. Here $E$ has at least two boundary tori.

Replace all the sites by tangles with the straight endpoint matching and no closed components, each with irreducible double cover and incompressible boundary. The result is a knot. Its double cover is irreducible by gluing along incompressible tori, which stay incompressible by the amalgam normal form. This rules out $S^3$. It also rules out a nontrivial connected sum since double branched covers respect connected sums and only the unknot has cover $S^3$ by the Smith conjecture. In particular these replacements give **nontrivial prime knots**. The tangle $M=B^n$, rotated to run vertically, has these properties for every positive $n$ by [the solid-torus and annulus argument](skein.md).

This argument applies directly to the sites of [Kalfagianni, Lemma 2.4(d,e)](https://users.math.msu.edu/users/kalfagia/RTW6.pdf#page=4). The explicit braid model below permits a different verification of the exceptional tuple.

## An explicit template

Use $d$ consecutive triples of vertical strands $a_i,b_i,c_i$. Connect $a_i,b_i$ by a cap at the top and $b_i,c_i$ by a cup at the bottom. Join $c_i$ at the top to $a_{i+1}$ at the bottom cyclically by external arcs. One planar convention draws the strands down the page, joins $c_i$ across the gap to $a_{i+1}$ for $i<d$ by a line running down this gap and uses the outside for the last return. In a braid diagram where the strands move between triples, route the gap lines as specified below.

Include each gap line as an extra stationary strand $e_i$ between $c_i$ and $a_{i+1}$, with a top cap to $c_i$ and a bottom cup to $a_{i+1}$. The return from $c_d$ to $a_1$ goes around the outside. Let $S$ be the shuffle moving all single strands $a_i,e_i$ to the left while preserving the order within the singles and within the pairs $(b_i,c_i)$. Every single goes **under** each pair it passes. Above the sites put, from top to bottom,
```math
 S,\qquad 1_{\rm singles}\sqcup C^{(2)},\qquad S^{-1}.
```
Here $C$ is a pure $d$-strand braid whose deletion at any one strand is trivial. Replace each strand by two parallel copies without internal twisting to obtain $C^{(2)}$. Below the inverse shuffle place the sites on $(a_i,b_i)$ before the bottom cups. With the sites straight this has one component, since the middle braid and the sites preserve the endpoint permutation. Oriented downward on $a_i,c_i$, the strand $b_i$ runs up.

If site $i$ is straight, its bottom cup on $(b_i,c_i)$ can slide upward through the inverse shuffle, the doubled braid and the shuffle. At each crossing of a pair with another strand this slide is a Reidemeister II cancellation, repeated twice at a crossing of two pairs. There is no residual framing twist. This removes the pair from the braid and leaves its cap adjacent to the top connections. In the remaining diagram the doubled braid is trivial by deletion and the two reduced shuffles cancel. Every remaining full-twist box now has a top cap on its two strands, so its twists disappear by removing curls. The resulting planar circle is the unknot. This proves the required property including the case where all sites are zero.

## A coloring witness for the full tuple

Use the $A_5$ arc rule $u\mapsto v u^{-1}v$ under overcolor $v$, as in [the based double-cover count](strategy.md). Suppose $C^{(2)}$ on pairs of colors $(h_i,1)$ gives output $(w_i h_i,w_i)$ for each $i$, with $h_i$ of order five and $w_i$ a nonidentity power of $h_i$. Put these colors on $(b_i,c_i)$ at the top, $h_i$ on $a_i$, and $1$ on every returning arc. The shuffles preserve the colors on the pairs. They also restore the colors on the single strands after the inverse shuffle. Indeed, passing under an ordered pair $(u,v)$ acts by $q\mapsto vu^{-1}q u^{-1}v$. This action is identical for $(h_i,1)$ and $(w_i h_i,w_i)$ since the elements commute. Passing the opposite way uses the inverse action.

Thus site $i$ has top colors $(h_i,w_i h_i)$ and needs bottom colors $(1,w_i)$. On any commuting pair $(p,wp)$ a braid generator acts by multiplying both entries by $w$ or by $w^{-1}$, depending on the crossing convention. Even powers therefore achieve any prescribed shift in $\langle w_i\rangle$ since $w_i$ has order five. Choose full twists shifting by $h_i^{-1}$. This yields a nonconstant coloring with identity on the outside arc. By the based count the full rational filling has nontrivial fundamental group in its double cover. The gluing lemma now proves primeness with all sites replaced by $M$.

## The polynomial factor

In the local bracket basis write $I$ for the straight matching, $F$ for the cup-cap matching and $\delta=-A^2-A^{-2}$. For a pair $fI+gF$ the capped value is $f+\delta g$. Assume this value is one after the writhe correction, so the corrected pair is $I+g(F-\delta I)$, with $g$ here denoting its corrected coefficient. This applies to a full twist since it untwists against a cap. For $M$ the writhe is zero. Substitution from [Eliahou–Fromentin, proof of Lemma 4.2](https://arxiv.org/pdf/1610.05560#page=5) gives $f_T+\delta g_T=A^{-6}$ and its reflection gives $A^6$. Capped values multiply under composition since $F^2=\delta F$, yielding one for every $M$.

The corrected exterior bracket, with the initial unknot normalized to one, is multilinear in the local pairs. Write $P(X_1,\ldots,X_d)$ for its value with $I+X_i(F-\delta I)$ at the sites. It is multiaffine over $\mathbb Z[A^{\pm1}]$. Substituting the zero tangle or one full twist in each slot gives $X_i=0$ or a fixed nonzero Laurent polynomial. The preceding unknot property makes $P=1$ at every such vertex except possibly the full one. Interpolation over $\mathbb Q(A)$, or induction on the size of the support of a monomial, gives
```math
 P=1+H(A)\prod_i X_i,\qquad H\in\mathbb Z[A^{\pm1}].
```
In particular $V-1=H(A)g^d$ with equal inserts. No denominator is needed. For $n=2^m$ the [tangle congruence](skein.md) gives coefficientwise divisibility by $2^{d(m+1)}$ in the Jones variable, since substituting $t=A^{-4}$ preserves the coefficient list. Also $\Delta=1$ by the unique-extension Alexander coloring calculation there, applied one site at a time. For fixed $C,d$ the diagram has at most $20d\,2^m+O_C(1)$ crossings. Thus any prescribed constant multiple of $\log_2 c$ is exceeded eventually by choosing $d$ larger than that constant. The argument does not assert $H\ne0$, nor infer exact Jones-unit finiteness.
