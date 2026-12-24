# Verification of the scalar disk grid

I checked [the revised rotation argument](rotation.md), [the grid](grid.md), and [the split and erasure proof](disk-review.md) against Detection_4 at dcdfcce1e3889396c889ecd871b7abbe9cff4740. I used the geometric details in [the earlier projection review](rotation-review.md) when checking the revision. The requested rank extension is proved below. I take the filling theorems as research inputs, as in the [round statement](CONJECTURE.md). All conclusions concern a hypothetical least crossing nontrivial Jones unit containing the specified scalar disk. They do not settle detection for every knot in \(S^3\).

## Charges and descent

Let \(0<m<C\) be the cost inside a proper cut of a least diagram, \(k\) its number of arcs, \(e=C-m\), and \(H\) the sole matching in the bracket. Gluing to the actual exterior shows the coefficient is a Laurent unit. Gluing instead to \(H\) at \(A=1\) shows that the endpoint pairing is exactly \(H\), since \(k\) components are required. The tangle cannot be isotopic to \(H\) rel boundary as this saves all \(m\) crossings.

The one-step rotation \(X\) gives a single cycle with \(H\). Indeed removal of consecutive partners \(i,i+1\) shortens the path through them to the edge from \(H(i-1)+1\) to \(i+2\) in the new rotation, with indices cyclic. The cycle on opposite faces of the marking sphere agrees with the setup of [§11](../../Detection_4/09-tangles.tex). In the exterior cylinder one can move all rim points slightly inward on radial leads, then run the stubs vertically, keeping \(X\) above the slots. Thus the shadows of the pair patches on the lower face slide to the slots without passing through the high \(X\)-arcs. This identifies the two possible half exchanges about each chord with the two twist signs at the required patch. Swapping the two leads of a pair preserves the knot closure. The comparison releases all twists on its caps, so every integer closure is a unit.

For \(k>1\), cut the circle at the endpoints \(i,j\) of a chord. Each other chord of \(H\) has both ends in a single open interval, hence its shift stays in that closed interval. Only the chord's own shift can cross it, exactly once if the chord is nonconsecutive. A thin lens with one track on either side then meets this shift twice and no other chord away from the endpoints. For a nonconsecutive chord the incident ray to \(H(i-1)+1\) stays strictly in the interval containing \(i-1\), since \(H(i-1)\) is in that interval and differs from \(i-1\). The ray at \(j\) lies on the opposite side. For a consecutive chord both rays lie on the same side.

At either end, the two tracks are close to the inward chord direction, the radial lead points out, and the \(X\)-ray lies on one side of the tracks. In cyclic port order the two hookups alternate precisely when the high track is on the side away from the ray. In that case route the high hookup over the low one once. Otherwise route them disjointly. This regularization takes place in separate height slabs for the high and low hookups, preserving the exchange. The two high arrivals are on opposite sides of the lens, and reversing the hand switches both. Thus a consecutive chord costs one endpoint crossing and no interior crossings, and a nonconsecutive chord with the favorable hand costs zero endpoint crossings and two interior crossings. Disjoint thin lenses and disjoint endpoint neighborhoods let us choose the signs simultaneously. Inactive slots occupy only the stubs. This verifies the revised charge for the chosen binary test. Arbitrarily prescribed hands need not obey it.

As a finite check I generated all noncrossing matchings on \(2k\) points for \(2\le k\le9\), pairing the first point with each possible partner and recursing on the two intervals. In all \(2,5,14,42,132,429,1430,4862\) cases respectively, the alternating walk covered the endpoints, the ray-side test agreed with nonconsecutiveness and the set of transversely crossing shifted chords was precisely the one just described.

Omit one nonconsecutive pair if possible. If every binary filling is unknotted then all integral fillings are unknotted, by extending coordinates one at a time. In each line two different unknot slopes force rationality by the [two-filling result](https://arxiv.org/pdf/2109.14049#page=2), and the other rational closures are determinant-one knots. On the full-turn grid independence allows all remaining block sums to be long in [§2](../../Detection_4/02-filling.tex). Theorem 2.1 therefore forces no remaining rims. Reversing the reductions restores split unlinks and zero-framed parallels, so a marked rim bounds a disk missing the rest.

The disk review applies with this spherical cycle even if the pairs were nested in projection. Its innermost disk cuts off whole marked pairs and parity keeps the one omitted pair whole. The cycle prevents such a split on the exterior side. Moving the omitted comparison to its new patch is legitimate because only its two radial tails reach the inner shell used in that isotopy. In particular it suffices to adjust the comparison in the ball while fixing endpoints. The original omitted patch need not miss the splitting circle.

After straightening the split, juxtaposition embeds the tensor product of matching bases. Each nonzero factor is proportional to its comparison, and the integral Laurent multipliers whose product is a unit are units. Compressing the empty side into a collar disjoint from the retained strands identifies each factor with the original tangle after erasure. Conjugating a boundary-fixing isotopy by that identification fixes the dividing disk too, so two trivial factors would glue to a trivial original tangle. Thus retain a nontrivial factor and restart in the **erased original diagram**, without charging the cost of the straightening. Surviving consecutive partners stay consecutive. If the new data are \(m',k',s'\), with \(s'\) counting nonconsecutive pairs, all three are bounded above by their original values. One strand is impossible since its cap gives an unknot below \(C\), hence a boundary-parallel arc. Strict decrease of \(k'\) ensures eventual success.

A minimal nontrivial support of size \(r\) therefore satisfies
\[
 C\le m'+r+\min\{r,\max(0,s'-1)\},\qquad
 \max\{\lceil e/2\rceil,e-\max(0,s-1)\}\le r\le k-1.
\]
Here the omission rule is applied anew after every erasure. Minimal support gives all trivial binary vertices on each retained zero face. Extend each face separately by the same two-filling argument. Starting at the nontrivial vertex, change one coordinate to any nonzero integer. If this produced an unknot, zero and this new value would force the entire line to be trivial. Iteration proves the claimed exact dichotomy \(K(n)=U\) if and only if \(\prod_i n_i=0\), including \(r=1\).

## Growth and Alexander polynomial

At the origin the marked full-turn disks are disjoint with opposite punctures. A split deletion or merger would permit setting an active coordinate to zero while preserving an all-nonzero even filling, contradicting the dichotomy. No constant counts occur. The reduced link is nontrivial, since an unlink would leave all fillings unknotted. Deleting a rim gives an independent grid entirely of unknots, so the preceding reverse-reduction argument gives an unlink with \(K(0)=U\). Deleting \(K(0)\) leaves the unlink of rims. This proves the Brunnian assertion.

Choose the other \(r-1\) even counts long and nonzero for the simultaneous theorem first. On the remaining axis the knot at zero is \(U\), and the circle is nonnugatory since surgery changes its type. [Proposition 3.1](../../Detection_4/02b-primefamilies.tex) has trivial fixed summand here because it divides \(U\). One value long enough for both results is now prime. Thus Theorem 2.1 gives primeness and bounded multiplicity for all simultaneous long tuples. Exposing the slots once costs a fixed amount, and adding two crossings in an antiparallel strip adds two Seifert circles. A positive box of full turns between the long threshold and \(\lfloor(N-c_0)/(2r)\rfloor\) therefore gives \(P(N,b)=\Omega(N^r)\) with a fixed diagram-genus bound \(b\).

For the Alexander calculation, freeze all but any three even coordinates and vary those three through full turns \(x_i\). At their origin the knot is unknotted. The disjoint antiparallel bands give [the stated Seifert updates](../../Detection_4/02a-directions.tex) with the same surface rank throughout. Dividing the determinant by its value at the origin cancels normalization. For \(D=tS-S^T\) and \(B_{ij}=p_i^TD^{-1}p_j\) the ratio is
\[
 \det\!\big(I+(t-1)\operatorname{diag}(\epsilon_i x_i)B\big).
\]
Every coordinate plane gives one, so the first and second principal minors vanish. Hence \(B_{ii}=0\) and \(B_{ij}B_{ji}=0\). The identity \(D(t^{-1})=-t^{-1}D(t)^T\) gives \(B_{ji}(t)=-t^{-1}B_{ij}(t^{-1})\). Thus \(B=0\) over \(\mathbb Q(t)\), proving \(\Delta=1\) as claimed. This proof needs three free even coordinates. It does not infer the other parity classes.

## Reduced Khovanov rank in every open orthant

Write \(h=\dim_{\mathbb F_2}\widetilde{Kh}\). There is a single positive even integer \(A\) and numbers \(b_\sigma\in\{-1,1\}\) indexed by sign vectors such that
\[
 h(K(n))=A\prod_{i=1}^r |n_i|+b_{\operatorname{sgn}(n)}
 \quad\text{when all }n_i\ne0 .
\]
On zero faces the rank is one. Two sign vectors differing at one slot cannot both have intercept \(-1\).

Fix the other counts nonzero. Removing this slot leaves a scalar horizontal row comparison by the cap and remaining cycle argument of §11. Its untwisted vertical closure is the unknot. The horizontal filling has determinant zero since its comparison gives two circles, with bracket factor \(\delta=0\) at the determinant specialization. In the double branched cover the exterior is a knot exterior in \(S^3\), and this determinant-zero slope must be its longitude. Consequently the vertical filling is \(\infty\) and the \(n\)-half-twist fillings are \(1/n\) up to the sign of the parameter. This verifies the framing in [§4.4](../../Detection_4/03-primes.tex#L307). The exterior tangle is nonrational by the nontrivial determinant-one fillings.

By [Kotelskiy et al., Lemma 2.10 and §4](https://arxiv.org/pdf/2109.14049#page=11), there is one length-one rational component of even integral slope \(s_0\), with vertical special components of positive even total length \(E\). Absorb any reversal of the coordinate in \(s_0\). The ranks are
\[
 E|n|+|1-s_0n|=(E+|s_0|)|n|+
 \begin{cases}-1&s_0n>0,\\1&s_0n\le0.\end{cases}
\]
Evenness rules out coincidence with \(1/n\). The slope in \(|n|\) is the same on the two rays, and at least one intercept is \(+1\). Parameters \(E,s_0\) may depend on all the fixed counts.

Within one orthant put \(x_i=|n_i|\). Separate affinity on positive integers gives one multiaffine polynomial by interpolation at \(1,2\) in each variable, with integral coefficients. For each \(i\), its extrapolation to \(x_i=0\) takes values only in \(\{-1,1\}\) on the positive grid of the other variables. A bounded affine function on positive integers is constant, hence the extrapolation is constant in every other variable. This eliminates every nonconstant monomial missing \(x_i\). Applying this for all \(i\) leaves only the constant and full product. Extrapolation need not give the actual rank at zero. Across neighboring orthants set all other magnitudes to one and compare the slopes. They coincide by the line formula and are positive even integers. Connectivity of the sign cube gives one \(A\), and the intercept restriction follows on every edge. No constancy of the intercept across all signs is assumed.

## Unknotting number one and the planner's tight condition

Fix \(n_1=2\). A switch of either crossing in this box leaves a cancelling pair, hence an unknot by the zero-face property. Every knot on this slice with all remaining entries nonzero is nontrivial, so has unknotting number exactly one. This includes \(r=1\), where the slice is a single example.

For \(r\ge2\), **first perform** the fixed full turn, retaining the other disjoint disks. On the remaining even grid a split deletion or merger is again impossible, since zeroing a free coordinate would give an unknot. Apply Theorem 2.1 anew to this fixed link with \(r-1\) disks. As above, choose the other free coordinates long and then use Proposition 3.1 on one remaining axis through an unknot. This gives simultaneous primeness for long free coordinates and bounded multiplicity, hence \(\Omega(N^{r-1})\) prime unit types of unknotting number one and bounded diagram genus through cost \(N\). For \(r\ge3\) all these even tuples have \(\Delta=1\). A separate application of Theorem 2.1 is needed because the fixed full turn may be short for the original threshold.

The universal [planner condition `tight`](planner.md) is equivalent to the absence of a nontrivial Jones unit of unknotting number one. Its failure gives a nontrivial one-half-twist closure with scalar comparison and zero filling \(U\). All integral fillings are units, so the two-unknot argument makes every nonzero filling nontrivial. The two-half-twist filling then has unknotting number one.

Conversely choose an unknotting crossing of a nontrivial unit \(K\) of unknotting number one. The complementary pairing differs from the crossing's diagonal pairing because the union is one component. A quarter turn if needed therefore makes it the two horizontal rows. Absorb the unknot-producing crossing into the exterior on the adjacent pair, leaving its row pairing unchanged. Its vertical closure at zero is \(U\), and adding two half twists of the opposite hand gives \(K\). These are two unit full-turn values on an antiparallel strip.

For clarity, in the bracket algebra write \(I\) for vertical strands and \(H_2\) for the two rows, with \(H_2^2=\delta H_2\). Normalize the fixed exterior by its writhe and write it as \(aI+bH_2\). Full turns preserve the exterior orientation. After writhe normalization the turn acts by one on \(H_2/\delta\) since capped twists are curls, and by \(t^{\pm2}\) on \(I-H_2/\delta\). The vertical closure of the latter is \(\delta-\delta^{-1}\). Subtracting the two normalized unit values gives
\[
 0=a(\delta-\delta^{-1})(t^{\pm2}-1).
\]
Thus \(a=0\) and the normalized value at zero gives \(b=1\), the scalar row identity of [§3](../../Detection_4/02b-primefamilies.tex). If tight held, zero and one half twist would both give unknots, forcing the nontrivial two-half-twist filling to be unknotted as well. This proves the equivalence for the universal condition, without requiring the unknotting crossing to occur in a minimal diagram.

The checked statements force a family from a scalar disk. Applying this route to detection still requires both a reason for scalar-disk coverage of a least counterexample and an exclusion of the resulting families. Neither follows from the bounds here.
