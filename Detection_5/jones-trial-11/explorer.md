# Explorer 11. An integral test at the determinant point

**Target.** For every classical knot K in S³, prove that V_K(t) = 1 with V_U = 1 forces K isotopic to U, or exhibit a nontrivial classical knot with that polynomial. Starting assignment revision dcdfcce1e3889396c889ecd871b7abbe9cff4740. This section records my independent reasoning before reading any archive or literature.

Choose a connected checkerboard graph G with signed edges ε. The bracket expansion is the random cluster sum at v_e = −1−t^{ε_e} and Q = 2+t+t^{-1}, up to the usual component and writhe factors. Put t = −exp(x), so Q = −4 sinh²(x/2) and v_e = exp(ε_e x)−1. Each spanning tree contributes its sign to the leading normalized term. A counterexample must have signed reduced Laplacian L = B diag(ε) Bᵀ unimodular, by Cauchy–Binet. Thus the matrix P = diag(ε) BᵀL^{-1}B is an integral idempotent. Its diagonals h_e are the signed fractions of spanning trees through e. They sum to the rank. In particular each h_e(h_e−1) is nonnegative, with equality precisely at 0 and 1.

A tempting idea is to deduce the vanishing of the sum of these terms from some log derivative of V at −1, then extract diagram moves from the equality case. The log derivatives of the normalized Jones polynomial all vanish for a counterexample. But no such deduction can hold for arbitrary diagrams. Take a path of m ≥ 2 positive edges and add two parallel edges of opposite signs between its endpoints, adjacent in the outside face. These form a removable Reidemeister II pair and the original tree consists of removable leaf curls, hence the diagram is an unknot. L is unchanged. The endpoint effective resistance is m, as can be seen by solving for unit current along the path. The new h values are m and −m, and the sum of h_e(h_e−1) is exactly 2m². This disposes of the naive inequality even for unbounded h.

A more invariant proposal is to keep all roots of each crossing's two-terminal skein response, use the unimodular constraint to normalize its denominator at −1, and apply the Jones identity at all t, so large leverage at −1 would have to produce cancellations in the full series. A test is whether any nontrivial information survives after allowing arbitrary Reidemeister II insertions or planar network replacements that preserve the same two-terminal response. A second direction is to seek integrality and positivity using all subset principal minors of P together, as these encode forest data before sign cancellation. The obstruction is the same signed cancellation unless higher terms couple those minors in a constrained way.

## Comparison and a determinant constraint on whole parity classes

After the independent step I checked the stated revision, especially `08-paths.tex` and `08b-layers.tex`. The two-switch identity in the former already uses the integral transfer matrix. The following extension to parity classes appears to go beyond that identity. It is a necessary condition on collections of assignments. It does not establish that a single nontrivial unit would supply those assignments.

**Proposition.** Choose m ≥ 5 distinct crossings of any oriented knot projection with fixed crossing information. For S among the m indices let D(S) be the signed value V(−1) after switching S. Suppose D(S) = 1 for every even S. Then D(S) = 1 for every S. In fact all off-diagonal transfer currents between the chosen crossings vanish, all their diagonal switch ratios are trivial, and no two of the chosen chords interlace. The same conclusion concerning D holds if the specified parity is odd, by starting at one of its vertices.

**Proof.** Let s_i denote the oriented crossing signs and σ_i the checkerboard signs according to `08-paths.tex`. Write H = BᵀL⁻¹B restricted to the m indices, where L uses the entire diagram and is unimodular at the initial vertex. Form the integral symmetric matrix

    M = 2H − diag(σ_i).

The signed determinant formula for changing the black-separating coefficient there multiplies by −σ_i s_i at each changed crossing. The update of L subtracts 2σ_i b_i b_iᵀ. Thus the matrix determinant lemma gives, for every S including the empty set,

    D(S) = (∏_{i∈S} s_i) det M[S].

Indeed the row prefactors from −diag(σ) turn I−2 diag(σ)H into M. For every knot D(S) ≡ 1 (mod 4), since V(1)=1 and V′(1)=0 imply V(t)−1 divisible by (t−1)² in the integral Laurent polynomial ring. Set a_i = D({i}). Hence M_ii = s_i a_i. All pairs obey

    M_ij² = s_i s_j (a_i a_j − 1).

Whenever two indices have the same sign, their a's are positive. Otherwise one is negative with absolute value 3 modulo 4. A prime p ≡ 3 modulo 4 dividing it would give M_ij² ≡ −1 modulo p, impossible. If each sign occurs at least twice, all a's are therefore positive. Every opposite-sign pair forces a_i a_j ≤ 1 and hence both equal one. All off-diagonals then vanish.

For four indices of the same sign restrict M to those indices and multiply by this common sign to get N. Its diagonal entries are positive, every two-by-two principal minor is one, and det N = 1. Its inverse is integral symmetric, with all two-by-two principal minors equal to one by complementary minors. Its diagonal entries are the signed knot values D on triples and are therefore 1 modulo 4. The same prime argument implies all are positive. So every three-by-three principal minor of N is positive. By Sylvester's criterion N is positive definite.

Fix distinct indices i,j,k of this block. Schur complementation of the principal block on i,j in the triple gives a positive integral residual c since the pair determinant is one. Viewing the triple as a Gram matrix, the squared distance of vector k from the span of i,j is c, at most the squared distance from the span of i alone, which is 1/a_i by the minor on i,k. Thus 1 ≤ c ≤ 1/a_i, so a_i = 1. This works for each i. All off-diagonals of N vanish.

If one sign occurs at least four times this proves its whole block is signed identity by taking all four-subsets. The only outstanding case is a single index j with the other sign. Here M_ij² = 1−a_j for each i in that block. In a four-subset consisting of three block indices and j, the signed determinant by the Schur complement is a_j + 3(1−a_j). It must equal one, giving a_j = 1. The matrix is now diag(s_i), proving the determinant conclusion.

Finally, modulo two the unweighted cycle projection I−Bᵀ(BBᵀ)⁻¹B has off-diagonal entries H_ij. For completeness, these entries are the interlacement bits. Smooth crossing i in the oriented way, splitting the traversal into two components. Assign to each region the parity of its winding about one component (equivalently the intersection parity of a path to infinity with that component, with the component as the winding curve). Across an edge of the projection this parity changes exactly when that edge belongs to the chosen component. At a crossing j different from i the two opposite black bits differ exactly when j is mixed, meaning the chords i,j interlace. This follows by passing across two successive half-edges at j, meeting one of the chosen component when j is mixed and either zero or two otherwise. The same holds for white. At i the sum of the four region bits is one because the two incident half-edges of the component are adjacent. Thus e_i is the sum of the vector of black differences and the vector of white differences. The former belongs to the cut space and the latter to the cycle space of the black checkerboard graph by planar duality. The projection onto cuts along cycles is Bᵀ(BBᵀ)⁻¹B, since the reduced Laplacian is invertible modulo two. Its i-th column is therefore the vector of black differences. Hence H_ij mod 2 is exactly the interlacement bit for all j ≠ i. The vanishing of the integer off-diagonals gives the assertion. ∎

### Sharpness at four, even under the full Jones hypothesis

The following is an actual knot shadow, not merely a response matrix. Take the cycle 1,4,2,5 in the plane with edge weights +1,+1,−2,−1 in that order. Put the chord 4,5 with weight −1 inside the cycle. Place vertex 6 in the exterior and join it to 1,4,2 with weights +2,+1,+2, and also to 5 via a two-edge path through 3 with weights −1,+1 from 6. This is planar by drawing the four exterior spokes on the other hemisphere. Replace each weight ±2 by two adjacent parallel edges of the same sign. The resulting checkerboard graph has 13 edges. Mark one edge i,6 for each i in {1,2,3,4}. Take the medial projection with its crossings realizing the indicated signs. An odd checkerboard determinant suffices for a knot. To see this, if there is more than one component, color regions by winding parity around just one component. The black and white differences would be the same vector, nonzero at a mixed crossing by connectedness. This contradicts the trivial intersection of cut and cycle spaces for an invertible reduced Laplacian modulo two.

For clarity the initial Laplacian reduced at 6 is

    [ 2  0  0 −1  1 ]
    [ 0  1  0 −1  2 ]
    [ 0  0  0  0 −1 ]
    [−1 −1  0  2  1 ]
    [ 1  2 −1  1 −3 ].

At each switch set the reduced determinant is odd. The signed evaluation is determined by the absolute determinant and the congruence 1 modulo 4. The following calculation was checked with `python3 -I -B jones-trial-11/explorer_check.py`.

| Switch sets (strings of indices) | D | Jones span |
|---|---:|---:|
| empty, 12, 13, 14, 23, 24, 34, 1234 | 1 | 0 |
| 1, 124, 234 | 1 | 0 |
| 2, 134 | 5 | 4 |
| 3 | 65 | 9 |
| 4, 123 | −3 | 3 |

Here is the finite calculation in detail. For each subset X of the thirteen edges, let k count connected components including isolated vertices on all six vertices, and give each edge its switched sign σ. The smoothing bounds a planar neighborhood of the selected edges, with 2k−6+|X| circles by Euler characteristic. Factor the common all-unselected monomial from the bracket. The contribution is then

    A^{2∑_{e in X} σ_e} (−A²−A⁻²)^{2k−6+|X|−1}.

Inverting A if needed to choose the opposite checkerboard convention preserves the span. Add these Laurent polynomials and divide the difference of highest and lowest surviving exponents by four. This gives the Jones span since the writhe correction is a monomial. Span zero implies V = 1 by V(1)=1 and V′(1)=0. The example therefore shows that even **full Jones unity** on a four-dimensional even parity class need not force determinant unity on the other class. This is no counterexample to unknot detection. In particular the example has immediately cancellable pairs at some settings.

The auxiliary `explorer_search.py` documents discovery only. The small verification needs neither the search nor any package.

## First derivative at the determinant point

**Theorem.** Under the same hypothesis m ≥ 5, if the even switch sets all have full Jones polynomial one, then

    V_S(−1) = 1,   V′_S(−1) = 0

for *every* switch set S. In fact on the entire switch cube satisfying the determinant hypothesis of the proposition, V′_S(−1) is a polynomial of degree at most two in the switch indicators. Thus it suffices for that derivative to vanish on the even vertices.

**Proof.** Write w_e for the current checkerboard sign of edge e, i.e. σ_e(1−2x_e) for a marked edge with x_e the switch indicator, and σ_e otherwise. Let W = diag(w), L_x = BWBᵀ and G_x = L_x⁻¹. All these inverses exist by the proposition. Write G = G_0. For a marked edge i put g_i = G b_i. Because b_jᵀG b_i = 0 at distinct marked edges, direct multiplication verifies

    G_x = G + ∑_i [2σ_i/(1−2σ_i b_iᵀG b_i)] x_i g_i g_iᵀ .

The denominators are ±1 by the one-switch determinant ratios. The same assertion holds for the planar dual with the **same** weights. Indeed, take its reduced incidence B* with compatible dual orientations, so B(B*)ᵀ=0. Its tree sum is the original tree sum times ∏ w_e by complementing trees and w_e⁻¹=w_e. Thus both reduced Laplacians are invertible. The cut projections satisfy

    W(B*)ᵀ(B* W(B*)ᵀ)⁻¹ B* = I − Bᵀ G_x B W.

Both sides act as identity on W im((B*)ᵀ) and kill im(Bᵀ), which are complementary by invertibility and the Euler dimension count. So all dual off-diagonal currents between marked edges vanish.

Let τ, F₂, U denote weighted sums over spanning trees, two-component spanning forests, and connected spanning unicyclic subgraphs, respectively. A subgraph weight is its edge product. Give G_x a zero row and column at the deleted vertex r. Then

    F₂/τ = ∑_v (G_x)_{vv}
            − ∑_{e=uv} w_e det G_x[{u,v}],

where the determinant for a loop with u=v is interpreted as zero. To see this, multiply through by τ. A principal inverse minor on marked vertices times τ equals the original complementary minor. By Cauchy–Binet this counts rooted forests with one root in each component, the roots being the marked vertices and r. Indeed a cycle makes the incidence columns dependent, absence of a root in one tree makes the rows dependent, and leaf removal gives determinant ±1 for a valid choice. The vertex sum counts a two-forest with multiplicity equal to the size of its component away from r. The edge sum counts its edges in that component, by deleting such an edge e and distinguishing its endpoints as the two additional roots. The multiplicity difference is one.

This identity has degree at most two in the switch variables. Each inverse entry is affine and each determinant has degree at most two. In the edge sum the only possible multilinear cubic term would occur for an edge e=uv being switched, with two other switches i,j contributing the quadratic part of the determinant. But both g_i and g_j have equal values at u,v by b_eᵀG b_i=b_eᵀG b_j=0. Hence the two rank-one increments in the displayed minor have the same one-dimensional range or vanish. Their mixed determinant is zero. Reduce repeated powers of indicators by x_i²=x_i. The same proof applies in the dual. The complement of a connected unicyclic spanning subgraph is a two-component spanning forest of the dual, by plane duality, so U/τ = F₂*/τ* has degree at most two as well.

To connect with the Jones derivative, set t=A⁴=−exp(z) (using the inverted Jones variable if necessary), δ=−A²−A⁻² and v_e=δ A^{2w_e}=exp(w_e z)−1. Write n for the number of vertices. The normalized bracket, up to the writhe and all-unselected monomial, is

    δ^{1−n} ∑_X (δ²)^{k(X)−1} ∏_{e∈X} v_e .

This follows directly from the circle count in the example. The convention reversing every w is harmless because the inverse currents still vanish. The log derivative of the monomial at z=0 is affine in switch indicators, since each assigned crossing contributes its own signed exponent. The function δ has a simple zero there. In the sum, X contributes at order

    |X| + 2(k−1) = n−1 + (k−1) + (|X|−n+k).

The leading term z^{n−1}τ thus comes from trees. At the next order the new subgraphs are connected unicyclic subgraphs and two-forests, with respective signs + and − since δ² = −z²+O(z⁴). On existing tree terms, v_e = w_e z(1+w_e z/2+O(z²)) supplies the correction. Dividing the next coefficient by τ gives

    (U−F₂)/τ + (1/2) ∑_e b_eᵀ G_x b_e .

Indeed the weighted fraction of trees through e is w_e b_eᵀG_x b_e by differentiating the tree determinant, and w_e²=1. The factor (δ/z)^{1−n} contributes only a constant log derivative. Thus the full log derivative has degree at most two, and it is ±V′_S(−1) because V_S(−1)=1 everywhere.

Finally, use sign variables y_i = 1−2x_i. A polynomial f of degree at most two vanishing on even vertices satisfies f = −(∏ y_i)f on the cube. The left side has Walsh support on sets of size at most two, the right on sets of size at least m−2. These are disjoint for m ≥ 5, so f is identically zero. ∎

### Fewer hypotheses, and a simultaneous constraint at t = 1

For the conclusions at −1 it suffices to assume V_S = 1 on sets of sizes 0, 2 and 4. Apply the proof to each five-element set of indices, whose even subsets have just these sizes. This gives all diagonal and pair conditions on the original m indices, hence D(S) = 1 everywhere and the derivative has degree at most two globally. It vanishes on all sets of size at most two by the five-index conclusions, so it vanishes identically by interpolation. This observation does not infer V_S = 1 on other even sets.

Under the original hypothesis of full unity on every even set, one also has, for every S,

    (t+1)² (t−1)^{⌈m/2⌉+1}  divides  V_S(t)−1.

Only the factor at 1 needs proof. Consider arbitrary r ≥ 1 of the marked crossings, with all others fixed. In the standard oriented skein convention the difference of positive and negative resolutions is

    V_+ − V_− = (t²−1)V_− + (t^{3/2}−t^{1/2})V_0 .

Taking the mixed difference at all r crossings, every term has order at least r at t=1. In degree r the term having a subset of k oriented smoothings has value 2^{r−k}(−2)^k. Indeed noninterlacement means the smoothings split off one component at every step, since each remaining pair of marked visits stays on a common component. A link of k+1 components has Jones value (−2)^k at 1, by switching to an unlink at this specialization. The sum is zero by the binomial theorem. Switching the reference signs multiplies the mixed difference by a common sign only. The same order conclusion holds with the inverse variable.

Thus for each d ≥ 1 the coefficient of (t−1)^d in V_S−1 is a polynomial on the switch cube of degree at most d−1, since all mixed differences of order d vanish, or trivially when d>m. It is zero on even sets. The same disjoint Walsh support argument applies when d−1 < m/2, giving vanishing through d=⌈m/2⌉. Divisibility by the product follows by the two distinct roots and integral monic division.

**Checks and stopping point.** `python3 -I -B jones-trial-11/explorer_derivative.py` checked the 16 exact log derivatives of the bracket after removing its common crossing monomial on the four-switch example. They agree with the tree correction and unicyclic minus two-forest terms. It also verified the two-forest inverse-minor identity and tree determinant against direct enumeration. These tests check the algebra used above, independently of the parity hypothesis at dimension five. Nothing in the argument supplies a five-site grid of successful even switches from just one unit. Nor does divisibility of a nonzero defect polynomial by the displayed product contradict its possible Jones span for a general shadow. In particular these results concern a possible obstruction to families of successful switches at a counterexample and do not resolve the original problem.
