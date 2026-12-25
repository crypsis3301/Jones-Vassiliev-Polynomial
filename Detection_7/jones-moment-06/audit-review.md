# Referee check of the width tails and the gluing formula

I reviewed §§19–26 of [unrolling.tex](unrolling.tex), including the complete draft with SHA-256
`7b6fe9c4ba07511bd2d967223b8acabb5afd8f02175306b88bb8692af15d0ceb`.
The [round target](target.md) gives the earlier project baseline. I read the draft, the proposed [measurement argument](oracle-review.md) and relevant prior local reviews. I reconstructed the inferences below, taking the polynomial filling theorem and the component width bounds of the earlier sections as inputs. I found no counterexample or material error in these sections. The uniform bound on Jones units remains unproved.

## The width-zero case and the two tails

In §19 the bounds for nonhorizontal directions exclude all their special components in a sum equality. If all directions are horizontal, §18 already gives a strict bound. Otherwise a nonhorizontal rational realizes the minimum, forcing one filling to have width zero. This also excludes **horizontal** specials, since their distance from that filling is one and the width table would give at least three. In the deformed marked quotient the color \(1+X\) survives. At each crossing the four segment colors of a surviving resolution must be constant or admit a unique smoothing with opposite ports differently colored. The constant case gives an identity edge and a contractible summand. Requiring color changes at each passage around the knot determines a unique assignment, consistent after \(2c\) passages. The quantum filtration collapses for width zero. Therefore \(h=1\), and the positive contributions of the remaining rational curves force one length-one component. This is the hypothesis of [KWZ, Theorem 3.17](https://arxiv.org/pdf/2602.23442v1#page=18).

The key to §20 is thinness **in the original filling coordinates**. For any slope \(v\), the compact \(r_1(v)\) is the \(G\)-cone of the arc \(a(v)\) by [KWZ, Corollary 3.16](https://arxiv.org/pdf/2602.23442v1#page=18). The induced map on morphisms into a compact target \(\gamma\) is null-homotopic by centrality and [Lemma 7.7](https://arxiv.org/pdf/2602.23442v1#page=36). Thus the morphism homology from \(r_1(v)\) consists of two shifted copies of that from \(a(v)\). [Thin links and Conway spheres, Lemmas 6.7 and 6.10](https://arxiv.org/pdf/2105.06308#page=32) imply that each transverse arc pairing is thin and each parallel special arc pairing vanishes. Parallel rationals are excluded by matching. This gives the claimed support equality without assuming that an arbitrary coordinate change retains every relative shift.

With \(E_\gamma=(1-z^2)(a,b)^t\) and the filling source normalized to \(R_0^{2n}(0,1)^t\), the scalar can be kept throughout the calculation. The Euler identity gives
\[
 u\chi HF = -z u(1,u)R_0^{-2n}(a,b)^t
           = -z^{1-6n}\big(ua+b+z^{4n}(u^2-1)b\big).
\]
All source normalization shifts are common. Within a thin summand each quantum degree determines the homological degree, so the Euler support is the homology support. Multiplication by \(u\) adds one exponent at each end of the union. At \(z=\mathrm i\) a nonhorizontal direction has \(b\ne0\) by the direction column formula, so both vectors are nonzero. If every direction is horizontal, §18 supplies a rational and a special, giving the two vectors separately. Once their support intervals separate, taking the two outer endpoints gives exactly the affine formulas in §20 with slopes \(+2,-2\) for \(W\). This argument gives no eventual affine equality for the minimum crossing number.

## Compact gluing

I checked the two normalization factors against [KWZ, Propositions 2.36–2.37](https://arxiv.org/pdf/2602.23442v1#page=12). The compact morphism homology has dimension \(2h\) over the entire gluing. Passing to the quotient by \(G\) doubles the dimension of each pair, since the terms are free and \(G\) kills its homology. A parallel pair then splits into four copies of the single-path pairing. The two factors of two cancel those four copies. In the special rows changing the first and last top vectors by \(S b_0,S b_n\) respectively produces \(S^2\) at the white endpoints. The changes by \(b_{j-1}\) at the intervening positions carry the change along the black part. This checks the split including length two against [Definition 3.12](https://arxiv.org/pdf/2602.23442v1#page=17).

On the quotient path algebra the trace duality pairs paths whose product is a length-two loop. It exchanges the two Hom complexes after reversal of cohomological degree, so dimensions are symmetric. In \(\operatorname{Hom}(Q_n,Q_m)\) with \(n\ge m\), taking target homology kills black columns. Each white column has one class at \(0,m+1\) and at every integer in \([2,m-1]\). The only differential left must drop the source position by \(n+1\). Raising total degree by one forces its target position to drop by \(n\). For \(n>m\) the even lengths give \(n\ge m+2\), so this position would be negative. At equality only \(m,m+1\) could be possible origins, and \(m\) and the image position \(1\) are absent. This leaves exactly \(2m\) classes. A rational source has only black columns against a special target, giving zero.

For an independent finite check I enumerated 576 ordered pairs of the 16 rational and 8 special horizontal models through length 16, keeping both rows **before** the change of basis. For each ordered pair of vertices I included exponents \(0,2\) for equal colors and \(1\) for unlike colors. The differential adds each incoming source or outgoing target edge length, omitting exponents above two and cancelling duplicate terms over \(\mathbb F_2\). Binary elimination gave dimension minus twice differential rank equal to \(8\min(n,m)\) for equal types and zero for mixed pairs in all cases.

The transverse contribution follows by evaluating the cleared Euler identity at \(\mathrm i\) and using thinness. Its modulus is \(2\ell m\Delta\) before division by the gluing factor. Hence the total is \(P+\sum C_v\). Substitution into the [preceding three-level filtration](../jones-moment-05/pairing.tex) determines \(\operatorname{rank}T\) as stated.

## The measurement bound and a cut-independent refinement

For the first four measurements, stop immediately at any zero, before dividing by \(n\). Such a direction contains all support and gives \(Q=P\) with any unimodular companion. If the support lies on a single non-axis direction, the signed tilted probe finds it because \(m/n=|p/q|\). Otherwise the sampled gauge satisfies \(N\le G_0\le3N\). For \(u_1+yu_2\) the cost of the vertical correction is \(\big|n\,|y|-m\big|\), bounded by \(N(u_1+yu_2)\), and the tilted vector costs at most twice this norm.

The shortest vector \(e\) is primitive. If a shortest independent vector \(f\) has index \(k>1\), a unimodular companion has the form \(\pm f/k+te\) with \(|t|\le1/2\) after rounding, so its gauge is at most \(b/k+a/2\le b\). For \(0\le r\le1/2\), \(3(b-ar)\ge b+ar\). For \(1/2\le r\le1\), \(3(b-a+ar)\ge b+ar\). Beyond one, split at \(ra=2b\) and use \(g(r)\ge\max(b,ra-b)\). Thus the coordinate cost is bounded by \(3G_0\) and hence by \(9N\). Summing against the other side gives \(Q\le9P\). Each side takes at most two basis measurements and two more in each of the two recovery formulas. This verifies the total of sixteen, including the initial four.

Only a common direction with special curves on **both** sides needs a length bound in the upper estimate. At each such pair the parallel row of the width theorem gives
\[
 \ell+m+1\le W(K),\qquad
 \frac{\ell m}{2\min(\ell,m)}
 =\frac{\max(\ell,m)}2\le\frac{W(K)-3}{2}.
\]
Consequently every cut, including one absent from a minimal diagram, permits
\[
 h(K)\le Z\le \max\{9,(W(K)-3)/2\}\,h(K)
          \le\max\{9,(c(K)-3)/2\}\,h(K).
\]
This needs no measurements of \(W\) or \(c\) to construct \(Z\). The comparison of logarithms therefore holds uniformly over all cuts. The abstract lists in §25 distinguish the amount of missing parallel information, without implying tangle realization. The finiteness argument with two independent directions on each side bounds both coordinate lists after a common basis change, since a nonzero integral determinant has magnitude at least one.

## Remaining global question

In §26 the compact Euler sum has the common factor \(-(z-z^{-1})\) after inserting the two length polynomials. Cancelling it gives the asserted Jones-unit Laurent identity and the finite-order specialization. The comparison above makes uniform \(\log Z=o(c)\) equivalent to uniform \(\log h=o(c)\) on Jones units as crossing number grows. The connected-power argument would indeed rule out a nontrivial unit under that estimate. No upper bound of this strength follows here from the signed Laurent identity. Jones detection and finiteness of the prime exceptions remain open in this review.
