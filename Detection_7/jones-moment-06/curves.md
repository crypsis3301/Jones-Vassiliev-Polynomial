# Rational fillings and the unity condition

## Independent starting point

Given a classical knot K with V(K)=1, cut out a rational tangle, put its filling at infinity, and examine the graded immersed curves of the complementary tangle. Each component with denominator d>0 contributes its length times d to the rank h of reduced mod-two Khovanov homology. The first proposed route is to bound these weighted denominators using Jones cancellation, then to use variation of the cut to exclude large opposite contributions. One danger is local knotting. Inserting a long knot of Jones polynomial one leaves all Jones fillings unchanged while multiplying ranks of knot fillings by h. A separate danger is that a special curve parallel to the filling is invisible. The heading records the approach before archive comparison.

## Two reduced invariants and their ranks

Work over the two-element field. Write A, B for the two reduced Khovanov multicurves at a marked four-point cut, with the first already reflected into the second coordinate system. Use primitive slope vectors v=(q,p) up to sign, and put Δ(v,w)=|det(v,w)|. Every component γ has a type (rational or special), slope v and length ℓ. Use the following references.

* [Kotelskiy, Watson and Zibrowius, *Thin links and Conway spheres*, Theorem 5.8 and Lemma 5.9](https://arxiv.org/pdf/2105.06308#page=29) give dim HF(A,B)=2h. Their other formula, with one Bar-Natan invariant, has dimension h. Reduced Khovanov components are rational or special by Theorem 5.13. [Lemma 6.7 and Lemma 6.10](https://arxiv.org/pdf/2105.06308#page=32) put transverse HF in a single δ-grading and show that parallel HF is nonzero precisely for equal types, then occupying two adjacent δ-gradings.
* [Kotelskiy, Watson and Zibrowius, *On mutation invariance in Khovanov homology*, Theorems 2.38 and 2.40](https://arxiv.org/pdf/2602.23442#page=12) identify HF with morphism homology and give the arc gluing formula. [Corollary 3.7, Definitions 3.11–3.14, Corollary 3.16 and Theorem 3.19](https://arxiv.org/pdf/2602.23442#page=16) give naturality, the explicit horizontal complexes, rational arc invariants and the classification. In particular the local systems in this calculation are trivial over the two-element field. A simultaneous change of parameters sends any chosen slope to horizontal, preserves the ungraded intersection theory and gives the same glued link. Indeed the two boundary changes cancel. Individual absolute grading shifts will never be used.
* [Kotelskiy, Lidman, Moore, Watson and Zibrowius, *Cosmetic operations and Khovanov multicurves*, Lemma 2.10](https://arxiv.org/pdf/2109.14049#page=8) gives dim HF(a(u),γ)=ℓΔ(u,v) for unequal slopes, with a(u) the rational Bar-Natan arc.

**Claim.** For components γ,η of lengths ℓ,m the contribution dim HF(γ,η)/2 to h equals ℓmΔ(v,w) if v differs from w. For the same slope and type it lies between 1 and 8ℓm. For the same slope and different types it vanishes.

Here are details of the dimension calculation. Write z for the full quantum variable and χ for Euler sum in homological degree. For a finite type D structure C write E(C) for the two-vector of sums of the monomials (-1)^i z^j of its generators separated by idempotent in order black, white. For the algebra and morphisms see [*On mutation invariance*, Definitions 2.6, 2.9, 2.11](https://arxiv.org/pdf/2602.23442#page=6). The two diagonal corners of the algebra are free of rank two over k[G] with basis id, D and the off-diagonal corners free of rank one with basis S. Indeed G has degree -2 and equals S²+D on each idempotent in characteristic two, with DS=SD=0, so all pure powers of D or S reduce to these bases. The morphism Euler series is therefore

    χ Mor(C,C') = E(C)(z⁻¹)^t [[1+z⁻², z⁻¹],[z⁻¹,1+z⁻²]] E(C')(z) / (1−z⁻²).

Each quantum degree is finite and the homological range bounded, so the identity holds coefficientwise. When the homology is finite dimensional, clear the denominator to obtain a Laurent polynomial identity before evaluating. On a single δ-grading the absolute value of the Euler sum at z=i is dimension because j/2−i_hom is constant.

After moving γ to horizontal, set Fℓ=(1−z²) Σ_{k=0}^{ℓ−1} (−z²)^k. Up to a common signed monomial the horizontal vectors of [Definition 3.12](https://arxiv.org/pdf/2602.23442#page=17) are

    rational     Fℓ (1,0)
    special      Fℓ (1,−(z+z⁻¹)).

In each of the two black rows, successive vertices increase homological and quantum degrees by (1,2), and the second row has this same shift from the first. For the special curve ℓ=2n the four white endpoints contribute up to their initial monomial (1−z²)(1−z^{2ℓ}), with initial monomial −z⁻¹ times the initial black monomial. This gives the second formula. Thus at z=i the vector is a phase times 2ℓ(1,0). The vector of the arc a(0) is (1,0). The formula for χ therefore gives

    |χ HF(γ,η)(i)| = 2ℓ |χ HF(a(0),η)(i)|.

For transverse η the modulus on the right after removing the factor 2ℓ equals mΔ(v,w). To see thinness of the arc term directly, r₁(0) is Cone(G on a(0)) by Remark 3.13. Multiplication by G is nullhomotopic on η by [Lemma 7.7](https://arxiv.org/pdf/2602.23442#page=36), since η is a direct summand of the reduced complex after the parameter change. Consequently HF(r₁(0),η) is the sum of two shifted copies of HF(a(0),η). It is thin by Lemma 6.7, so the arc term is thin as well. The same lemma applies to HF(γ,η), proving the transverse formula.

For a parallel pair move both curves to horizontal. Each complex has at most 4ℓ or 4m generators respectively, since rational complexes have 2ℓ vertices and special ones have 2ℓ+4 with ℓ≥2. Thus Mor has rank at most 32ℓm over k[G]. Multiplication by G is nullhomotopic on this morphism complex by postcomposition with the homotopy just used. The long exact sequence of reduction modulo G doubles total homology dimension. Therefore dim HF(γ,η) ≤ 16ℓm, giving the asserted upper bound. Lemma 6.10 supplies the other claims including the lower bound since two gradings are occupied.

## Bounding individual lengths

**Claim.** If a circle-free Conway tangle has a diagram with d crossings, every component of its reduced Khovanov multicurve has length at most d+2.

Among the three fillings by the two crossingless tangles and a one-crossing tangle, two are knots by the three possible connectivities. Choose a knot filling transverse to the component in question. It has a diagram with at most d+1 crossings. Simultaneously change coordinates so the component is horizontal, keeping the same closed knot. Apply the gluing theorem with its rational filling represented by a Bar-Natan arc. The Euler polynomial of this component's summand in reduced homology is nonzero, since the summand is thin and of positive rank as above. It is divisible over the Laurent integers by Σ_{k=0}^{ℓ−1}(−z²)^k by the horizontal formula, since 1−z² absorbs the algebra denominator up to units. Inversion of z changes this factor only by a unit. The quantum span of this summand is thus at least 2(ℓ−1), and its support is contained in the support of total reduced homology. No assumption about cancellation among different summands enters.

For a knot diagram with D crossings the reduced quantum span is at most 2D. At cube height i the number of circles is at most min(s₀+i,s₁+D−i), with s₀,s₁ the extreme state circle counts. Quantum degrees lie between i minus and i plus the number of unmarked circles up to a common shift. This bounds span by D+s₀+s₁−2. The all-zero state graph is connected, so one can switch its spanning tree first, merging s₀−1 circles before each remaining switch adds at most one. This gives s₀+s₁≤D+2. Taking D≤d+1 proves the claim. A crossingless transverse knot filling improves the bound by one.

## Whole-polynomial check and remaining gap

The divisibility is available simultaneously for every component. Indeed [*On mutation invariance*, Definition 5.28 and Proposition 5.29](https://arxiv.org/pdf/2602.23442#page=30) identify the action of each generating twist with box tensoring by a fixed finite-generator bimodule up to chain homotopy. This multiplies E by a Laurent matrix, by counting the pairs of generators at matching idempotents. E is unchanged by homotopy equivalence, seen by setting all arrows to zero and taking Euler characteristics separately at the two idempotents. The two twists generate the action even as a monoid, since their product has order three in the projective modular group. Hence E(γ) is divisible by Fℓ at every slope.

Write Uγ=E(γ)/Fℓ, Jℓ=Fℓ/(1−z²), and let M be the numerator matrix in the morphism formula. The Euler series of the two-dimensional factor in Theorem 5.8 is 1−z² up to a signed monomial. Therefore the full unity condition requires

    Σ_{γ,η} Jℓ(z⁻¹) Jm(z) Uγ(z⁻¹)^t M(z) Uη(z) = ± z^b

for some integer b, with the grading shifts retained in U. For example at every root where −z² has order d>1, the subsum restricted to lengths on both sides indivisible by d must have modulus one. Each transverse pair contributes a nonzero summand, since its Euler value before division has maximal modulus at i. No analogous noncancellation across pairs follows.

Relative to the sibling revision 1cef0bf and round 05, Sections 16–21, these arguments bound the multiplicity from a single parallel pair and constrain individual lengths. The missing estimate is simultaneous control of total transverse intersection and numbers of parallel pairs of each common type. Every knot admits a crossing cut, but an exterior with additional locally knotted strands can multiply ranks without changing any filling polynomial under the hypothetical unity assumption. Neither the displayed identity nor the length estimate proves the requested growth bound or detection.
