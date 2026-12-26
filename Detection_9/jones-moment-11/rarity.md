> The [review](rarity-review.md) gives the detailed Wronskian argument. The [integrated proof](approximation.tex) uses the simpler rate here.

# Obstructing high braid compressions on all diagrams

Let X bound c(K). Count types having determinant one that violate Trial 25 F2 (jones-trial-25/02/forward.md), i.e. admitting a long pure braid power as there whose power replacements do not all have determinant one. The number is ≤ exp(0.014 X) for large X. This argument counts all knots. It serves for the prime construction in family.md.

Use n strands, base braid length ℓ, exterior cost h, exponent s. At n=1 no violation. For n=2 the pure twist has 2a signed half twists with a≠0. The normalized variable Jones bracket is a sum of two terms on bases with exponent difference 8a in A. Both terms have to occur. If only one, all absolute determinants are the same at -1. The coefficients after multiplication by d=-A²−A^{-2} lie in [−3h−4,3h+4] up to one common monomial. This follows by replacing the power by I and e in the two projectors. Each smoothing starts with at most two components. The inequality |s|>240h+864ℓ+4 separates the two translates, so the A-span S of the result is at least 8|s|−6h−12. As S≤4X one gets |s|≤.51X and h≤.00213X eventually. The whole power can be encoded by the two integers s,a of magnitude O(X).

For n≥3 put d=1+Cat_n ≥6, Q=binomial(d,2), C=6h+6Qℓ, L=(d−3)!, b=binomial(d−1,2). By the uniform Wronskian estimate in jones-trial-26/asymptotics.md (first section), with M≤S the number of distinct nonzero roots, failure implies
$$
 (d-2)S ≥ (d-2)M > L b(6d-8) C,\qquad
 |s|/((d-1)(d-2)) ≤ 4C + b(2dC+2+4Qp)+(d-2)M
$$
for p=6ℓ. Thus d=O(log X), |s|≤X^{O(1)}, C ≤4X/420, h+Qℓ ≤X/630. Encode the braid in (2n)^ℓ ≤ exp(Qℓ) ways.

The exterior in either case is a disk diagram with h crossings and 2n endpoints. Collapse a boundary collar of the power to a single distinguished 2n-valent vertex on the sphere. The result is a connected rooted plane map (the original is a knot) with 2h+n edges, with h crossing choices and a marked first half-edge, up to polynomial factors and orientation. Rooted planar maps with e edges are at most 16^{e} times a polynomial: record a spanning tree neighborhood, noncrossing paired remaining endpoints on its boundary and the interleaving of their ends with the tree contour. For tree size v−1, Catalan counts ≤4^{v−1} and ≤4^{e−v+1} and the interleaving ≤4^e. Thus exponent cost ≤ h log 512 + n log 16, with h≤.00213X in width two and h+Qℓ≤X/630 in higher width. This gives ≤.01329 X + o(X), as claimed. When the presentation is given with one power box (disk), no separate factor of the knot, lift of its boundary or drawing is required.

Similarly F1 holds for the new knots over the unknot. The pattern is wrapping two over a two-bridge companion. Its Alexander polynomial is one, and every companion of nonzero winding would have Alexander polynomial one as well by the satellite formula. Its cyclic covers have trivial first homology, giving the required peripheral vanishing. Refer to Trial 26 exponential.md.
