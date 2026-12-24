# Independent check of one-index propagation

I checked [strategy.md](strategy.md) against the supplied baseline ab17fb76 and [Trial 18](../jones-trial-18/RESULTS.md), using [transfer.md](transfer.md) for the color model and finite-rank equation theorem and the two-wire case of [matching.md](matching.md). The conditional result holds. The ratio is an integer square and the finite test admits a smaller bound below. Existence of a discrepant family and the original question **F** of finite prime support of $a(K)=|\mathrm{Hom}(\pi_1Y_2(K),A_5)|$ on prime exact Jones units both remain open. Connected sums multiply the counts, and every summand of a unit is a unit by Jones span, value and derivative at one.

## The single successful index

Use the hypotheses and letters of the strategy. The pair $R$ preserves connectivity, and reflection reverses crossing signs even if both reflected arc directions have to be reversed to glue. Thus the normalization is fixed. At $A=1$ crossing changes preserve brackets, and a horizontal tangle can be switched to trivial arcs up to framing, giving $f(1)=\pm1$. The cap closure is a knot with bracket $h$, so $h(1)=\pm1$ too. Since $E^2=\delta E$, the diagonal factors of $R$ are $ff^*,hh^*$ with leading degrees exactly $s,d$.

Let $[L,U]$ be the exponent interval defining $W$. A nonzero term of weight $w_j=js+(r-j)d$ has leading degree in $[L+mw_j,U+mw_j]$. These intervals are disjoint for different $j$ and every term using the larger span has its leading degree above $U$. The highest such degree could not cancel in the identity with $\delta^r$. The all-cap coefficient is nonzero since the bracket at one has absolute value $2^{b-1}$ for a link of $b$ components. This forces $s>d$ and leaves only $b_0=\delta^r V_{K_0}$. Thus $V_{K_0}(hh^*)^{mr}=1$ in the integral Laurent ring, forcing $h$ to be a signed monomial. This proves both $V_{K_n}=1$ for every $n\ge0$ and unity of the cap knot, by normalization at one and zero derivative.

Another necessary condition follows from $b_0=\delta^r$. The all-cap link has $r+1$ components. Each replacement of straight wires by caps increases the component count by at most one, so it must increase it by one in every ordering. In particular every partial cap replacement at $k$ slots gives $k+1$ components.

## No zero eigenvalue

Index ordered pairs by $(l,h)$ via $(h,lh)$. The boundary product after right translation gives output $(zh,lzh)$ with $z\in C_{A_5}(l)$. Thus each block acts by regular convolution on all 60 group elements. For $l$ of prime order $p$, conjugation by $l$ acts on every normalized fiber at fixed $z$. Only colorings in its elementary abelian centralizer contribute modulo $p$. In one scalar coordinate a diagram with $c$ crossings gives $c+2$ arc variables and at most $c+1$ constraints including upper input zero. Lower input zero would force equal outputs and hence a based coloring of the cap knot. Its determinant one rules out nonzero abelian colorings. The lower input map is therefore an isomorphism onto the scalar field. Coordinatewise there is exactly one extension in the centralizer over all outputs. The block reduces to a permutation modulo $p$.

For $l=1$ the normalized colorings close, and every nonconstant one yields a surjection by perfection and solvability of proper subgroups. Conjugation by $S_5$ acts freely on these surjections as the centralizer of $A_5$ in $S_5$ is trivial. Stabilizers of the prescribed output $z$ have orders $120,8,6,5$ in order classes $1,2,3,5$. Allowing for the constant coloring, the convolution law modulo two is $1$ or $1+C$ with $C$ the sum of all five-cycles. I independently counted, for each $g$, the five-cycles $x$ with $x^{-1}g$ also a five-cycle. The counts were $24,8,12,8$ respectively on all $1,15,20,24$ elements of those orders. Thus $C^2=0$ modulo two and either block is invertible there. Each integral block is consequently invertible over $\mathbb Q$.

## Sharper finite test and ratio

Reflection transposes the matrix, so the pair has positive definite symmetric transfer $B$. All blocks of the same order of $l$ are conjugate by $S_5$. For one representative of each order the powers of the convolution law of $B$ including power zero belong to spaces of the following dimensions.

| Order | Upper bound | Reason |
|---|---:|---|
| 1 | 4 | Four $S_5$ orbits on $A_5$ |
| 2 | 3 | Within the four group the stabilizer interchanges the two involutions different from $l$ |
| 3 | 2 | Inverse pairs in the cyclic centralizer |
| 5 | 3 | Inverse pairs in the cyclic centralizer |

Indeed powers retain support in the centralizer, stabilizer invariance and symmetry under inversion by matrix symmetry. Linear dependence of powers bounds the minimal polynomial degree by the dimension. Thus $B$ has at most 12 eigenvalues. Contracting $(B^{\otimes r})^n$ with the nonnegative exterior table and dividing by 60 yields the counts from $n=0$ onward with at most
```math
N=\binom{r+11}{11}
```
distinct positive bases, counting products with repetition. Under **F** only one survives. Otherwise dividing by the counts gives distinct tuples in a finite-rank multiplicative group by ratios of bases, with each nonempty subsum eventually nonzero by leading-term domination, contradicting the finite-rank equation theorem. Vandermonde comparison with the geometric prediction at $0,\ldots,N$ suffices since the difference has at most $N+1$ bases.

In fact write $D_l=\sum_z Q_l(z)$. Each convolution block of the single tangle has constant row and column sums $D_l$. On each connected component of the symmetric nonnegative tensor matrix for fixed $(l_1,\ldots,l_r)$ the row sum is $(\prod_i D_{l_i})^2$. This is its largest eigenvalue, simple by the maximum principle, with strictly positive constant projection. Components where the exterior table vanishes internally contribute nothing. Among the others the largest row sum survives with positive coefficient. The constant coloring supplies such a component with all $l_i=1$. Consequently the ratio under **F** is an integer square at least $a(\mathrm{cap}(T))^{2r}$, coprime to 60 by the count congruence for units.

If the maximal row sum on the contributing components is computed directly from the tables, the geometric prediction using that base is already in the same span. In that case $0,\ldots,N-1$ suffice by the same Vandermonde argument.

## Separate variables

Fix arbitrary powers at every slot except one. Under separate independence all these partial fillings with the last slot straight give units, since $hh^*=1$. In the complementary disk write the bracket as $uI+vE$ with boundary labels matched to the slot. The gluing matrix has diagonal $\delta$ and off-diagonal 1. Pairing with $I-E/\delta$ gives $u(\delta-\delta^{-1})=0$, hence $u=0$. Pairing with $I$ gives $v$, a signed monomial by straight closure. The complement has no circles since straight closure is a knot. Its connectivity is $E$ by the component test above, unchanged by horizontal fillings. This supplies every hypothesis of two-wire matching rigidity.

Under finite nonempty support the complement therefore counts like $E$ times the count with that slot straight. Closing $R^n$ by $E$ gives the connected sum of $n$ copies each of the cap knot and its reflection, by cutting between consecutive factors. This multiplies the straight count by $a(\mathrm{cap}(T))^{2n}$. Iterating gives the asserted formula, also automatic under empty support. One slot always satisfies separate independence. For two slots diagonal constancy permits only $\delta^2+c(X_1-X_2)$ with cap variables one, and establishes no realization with $c\ne0$. The distinction between diagonal and separate independence is essential to the scope of the proof.
