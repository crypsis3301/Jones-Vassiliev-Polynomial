# Review of the four-point cut and descent test

I checked the local Note 11 manuscript in [approximation.tex](approximation.tex) from “Exact units from one four-point cut” through the end, including the new paragraph “Up to Conway mutation.” I used [target.md](target.md) and the statement of Note 07, Theorem 1, at the supplied project baseline. I treated that theorem as an input. I reconstructed the argument from the manuscript before consulting the accompanying algebra check.

**Verdict.** Theorem 12 and the bound of four **unoriented** classes up to Conway mutation pass. The descent test is valid as a necessary condition. The proposed universal existence of a reducing change remains open.

## Scope and the free directions

Here \(\mathcal P\) requires that for every integer \(k\ge2\) there be a single total reduced mod-two Khovanov rank \(R_k\) and \(c_k>0\) giving at least \(c_kN^k\) unoriented prime units of crossing number at most \(N\) for every sufficiently large \(N\). Note 07 with \(J=U\) gives precisely this consequence for a nonnugatory antiparallel disk supporting two distinct integral full-twist unit fillings. Its floor parameter is \(N/2+O_k(1)\), and its count treats distinct mirrors separately.

For a fixed tangle pair with a successful identification the double cover has trivial first homology. The integral Mayer–Vietoris isomorphism makes both summands free cyclic since each has rank at least one. The two kernel lines form a basis. With reference longitudes \((1,0),(0,1)\), the distance condition sets the bottom right entry to \(1\) after changing the overall sign. Determinant one gives the two-shear form, uniquely indexed by integers \(a,b\). A translation fixes all slopes. After fixing one marked point, any remaining kernel element is pure by the three mod-two partitions. Cutting on one fixed slope leaves a separating twist, detected by a transverse slope. This accounts for all four lifts over a matrix.

A longitude closure has infinite first homology upstairs and hence cannot be a knot. The actual arcs therefore pair just as the longitude does. In the two-shear picture each half-twist acts on two ends of one arc, which are oppositely directed. Each parity change by two units at a fixed site is one full twist. After curl removal the exterior writhe is fixed for a fixed parity pair because only global reversal remains. Thus if one variable is free, the other, when nonfree, is uniquely determined for each successful parity pair. Under \(\neg\mathcal P\) the full twists along each free axis must be nugatory by Note 07. They preserve knot type. When both boundaries are incompressible the separating loop injects into the glued group by the amalgamated product, precluding nugatory steps. This gives at most four types per translation, and in the incompressible case at most four successful matrices per translation.

## Mutation

At a fixed matrix left multiplication by a half-period translation changes the gluing by rotating one ball. The three nonidentity permutations are the double transpositions represented by the three standard Conway half-turns. Each preserves both planar matchings individually. The rotation normal to the projection plane preserves the bracket rule directly. A rotation about an in-plane axis reflects the drawing and interchanges over and under simultaneously, preserving the same coefficient on every rotated smoothing. The bracket is therefore fixed in the rotated framing. Subsequent normalization or a change of framing can only multiply by a signed monomial. A knot Jones monomial is \(1\) by its value and derivative at \(1\).

Consequently the set of successful matrices is the same for all four translations. Each success has a mutant with the one fixed translation chosen for the entire grid. The bound of four for that translation now bounds all mutation classes, even if many matrices collapse to a knot type along free axes. This argument needs no convention about orientation-preserving mutation of oriented knots. If desired, explicitly say “four unoriented classes” in the manuscript to prevent confusion with the separate bound of thirty-two oriented types.

## Two nonfree axes

I checked the following points in the shortened proof.

* The normalized complementary skein pairing is \(-1/(\delta^2-1)=q/(1-q+q^2)\). At \(q=1\), the longitude closure supplies the factor \(1-q\) needed to divide by \(\delta\). At \(q=-1\), the signed matching rule gives \(f,g=\pm1\) and \(x=y=0\). At a success the integral transverse values at \(1\) multiply to a sign.
* Reversing one arc changes the outside writhe by \(\pm4\ell\). The logarithmic derivatives of \(f+x\) and \(f+qx\) along \(q=-e^u\) differ by \(2\lambda\) up to sign. Writhe normalization thus gives \(2\lambda=\pm3\ell\). The determinant-zero Conway evaluation implies \(\ell=4p(-4)\) up to convention. Consequently \(x'(-1)\) is even, so \(x(1)\equiv2x'(-1)\equiv0\bmod4\). The same holds on the other side.
* Equal exponents at distinct points require both coordinates to change, and subtraction equates the vanishing orders of \(x,y\) at one. With \(X=Y=0\) and their common order \(r>0\), the degree \(r+1\) equation is affine. At degree \(r+2\), the quadratic term from \(xy\) still vanishes since \(2r+2>r+2\). The two leading-coefficient equations force diagonal direction. Three points on this diagonal would give three distinct roots in \(\mathbb Q(q)\) of a genuine quadratic. With just one of \(X,Y\) zero there is no repetition of an exponent.
* With \(XY\ne0\), logarithmic differentiation at \(q=e^u\) gives the ellipse and the cubic. The mixed logarithm starts at order two with fixed coefficient and its cubic coefficient is affine. The line for a fixed exponent meets the ellipse at most twice. Five successes therefore require \(\lambda\mu\ne0\). At \(q=-e^u\) the second logarithmic coefficient, after the sign adjustment and omission of fixed terms, is
  \[
  \alpha[sX(\xi-A)+tY(\eta-B)]-\tfrac43 st\alpha^2XY.
  \]
  A repeated sign forces the proportionality used to define \(\alpha\), the mixed signs have independent equations, and the other equal sign must occur. Solving gives the stated \(l,d\) and mixed points.
* For a repeated equal sign the difference of the ordinary cubic coefficients of \(F/(fg)\) at the negative specialization gives
  \[
  \sigma\alpha Xp[(m-A)-(n-B)]-\alpha^2XY(p+r)/3=0.
  \]
  Using \(Xp+Yr=0\) gives the claimed midpoint identity. With \(X\ne Y\), two repeated equal signs would imply \(1/X+1/Y=1/2\), possible among nonzero multiples of four only for \(X=Y=4\). Hence exactly five successes remain in the unequal case.
* In the circle coordinates the degree-six polynomial has leading and constant coefficients \(c,\bar cR^6\), and its fifth-degree coefficient is zero. Its sixth root lies on the circle by the product. The sum gives the third normal up to sign. When the third midpoint vanishes, the imaginary-part equation holds directly. Otherwise the three endpoint products give the reality of \(cN_1N_2N_3\), including a possible repeated root. I obtain
  \[
  cN_1=-\Delta/[(X-1)(Y-1)]+i(4P-S)/\sqrt{CD},
  \]
  which yields exactly \(a_*,b_*\) after the remaining multiplication.
* I independently checked the determinant by integer cofactor expansion on the full grid \(X,Y\in\{-6,-5,\ldots,5\}\). All 144 values agree with
  \[
  -2\Delta^2P(X-1)(Y-1)(48P^2-110PS+43S^2+18P-21S).
  \]
  This proves the identity by interpolation since the row degree bounds \(1,3,1,1,5\) sum to eleven and the proposed expression has degree at most ten. The manuscript's inequalities give a strictly positive last factor after division by \(P^2\).

For \(X=Y\), the repeated pair has constant coordinate sum. Its equal-value equation factors as
\((q^a-q^{a'})(Z-q^{b-a'}W)=0\).
Thus \(b\mapsto b+a'-b_{\rm old}\), where \(b_{\rm old}\) is the fixed second coordinate of the first point, is a uniform translation of the entire grid that makes the new \(W\) equal to \(Z\). This may swap the second parity labels, but preserves repetition. The repeated pair now has equal signs because the two negative-specialization derivatives coincide and are nonzero. Relabeling both together preserves symmetry. Both equal signs and at least one mixed sign occur, so the three projected \(v\) values really are distinct. Their cubic has no quadratic term and forces \(A=0\). The resulting rational square root of \((3-4X)^2-9\) must be integral. Factoring the difference of squares gives larger absolute root \(3\) or \(5\), contradicting \(|3-4X|\ge13\).

## Descent

For any nontrivial unit of least crossing number \(c\), any odd \(m\ge3\), and any replacement yielding a knot \(L\) with all the indicated root values and a nonabelian image, the stated inequality follows. If \(c(L)<m\), span \(<m\) prevents any collision of supported exponents modulo \(m\), even for negative exponents. Fourier inversion gives one coefficient of value one in residue zero and no others. The derivative at one fixes the exponent. Nonabelian image excludes the unknot, hence \(c(L)\ge c\). Primality is unused.

For \(4m\) full twists, every nontrivial root has order \(j\ge3\) dividing \(m\). The earlier ribbon argument kills the twist at all widths, and the curls and writhe correction have exponents divisible by \(4j\). Order one is automatic. A disk full twist conjugates all disk meridians by the boundary product up to inversion. Under the centralizer assumption the initial and terminal tuples agree. Intermediate meridians are words in the initial tuple, so the common exterior and initial tuple retain the entire image. The missing inference is existence, for a hypothetical least unit, of a change satisfying both preservation conditions and the strict crossing decrease. The one-cut count supplies no such change and does not settle either global question.
