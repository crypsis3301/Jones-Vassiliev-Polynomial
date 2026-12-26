# Projected presentations and sparse markers

This candidate builds on composite.md, with the scope of target.md. In every population of IV enlarged to all nontrivial oriented knots, let A_N be the count through N, Λ its exponential rate from composite.md. Fix a V-eligible ideal m and write ν for the order of divisibility. I claim there are b,τ>0 such that
\[
             \#\{K\in A_N:\nu(K)<\tau N\}\le A_N e^{-b N}.
\]
In particular this gives a strict growth gap for ALL Jones units through minimum crossing number and for small coefficient norm via V §6.

## Preparing the principal prime

Parameters L then H are sufficiently large fixed integers, in that order. The construction of composite.md including all conversions in its first theorem gives K' with k≤c_0 N/√L new canonical marker balls. Use H larger than the fixed bound on every prime coming from a part without conversion. Cut only to separate prime factors larger than H as in (5). The cost including the next row step is
\[
                   n'\le N(1+D/\sqrt L+D_L/H)+C_H.
\]
Encode all large factors in an IV row adding three fixed filler letters so the length is at least three. One filler given in shield.md forces the prime J obtained by capping off all residual small factors in this row to have arbitrarily high simplicial volume in Σ₃(J), with the threshold prescribed after H. Take the other two to be copies of that filler. All three have determinant one and pass S. The actual diagram represents B=J#R, where R contains all residual factors and has no prime larger than H. No cost estimate on c(J) alone is used. For fixed H the possible residual multisets are polynomial in N. From B recover J uniquely by the large-volume property below, and then the row with at most O_H(N) readings. Thus there is a family of distinct B through n' with distinct original preimages, losing in log count at most β(L)N+o_{L,H}(N) as in (3), plus polynomial factors. All tests hold on B as products.

## No residual homomorphisms

Write Γ(K)=π₁X_K modulo μ³ and Δ(K)=[Γ(K),Γ(K)]=π₁Σ₃(K). The latter has b₁=0, by the cyclic cover formula and Δ_Alexander(1)=1, since Φ₃(1)=3. Put G_D=Δ(D)*Z for every prime D of crossing number ≤H. These are finitely many finitely presented groups of first Betti number one. Choose v₃‖Σ₃(J)‖ larger than all πℓ(G_D) in the notation of Agol–Liu Theorem 4.1 (https://arxiv.org/pdf/1006.5262). The cover is irreducible by primeness and cyclic branching as in II and aspherical since it has positive volume. Then every homomorphism Δ(D)→Δ(J) is trivial. Its image is finitely generated with b₁ zero. If it has infinite index, a compact core of the corresponding noncompact cover has sphere boundary by half lives, half dies. Since the cover is irreducible, this gives trivial image. Indeed a nontrivial core would have all these balls on the outside and filling them would make the cover compact. If the index is finite the corresponding closed aspherical cover receives an epimorphism on π₁ from G_D by ignoring Z. Its simplicial volume is at least the volume downstairs, contradicting the cited theorem. This also rules out equality to any small D.

For any intermediate quotient
\[
       \Gamma(B)\twoheadrightarrow Q \twoheadrightarrow\Gamma(J)
\]
whose composite is the natural projection retaining J and abelianizing residuals, the abstract group Q determines Γ(J) for fixed H. Kill in Q the normal closure of the images of all Δ(D) under all maps into Q. All die in Γ(J), and they include the actual residual kernels by the meridional connected sum amalgam, so the result is exactly Γ(J). No computability is needed. II §5.4 bounds oriented prime ambiguity by eight.

## Packing

Let m(P) be the maximum number of disjoint marker balls of the chosen pair in a prime P, and use
\[
                  F(P)=\max(m(P),1_{\nu(P)>0}).
\]
In a composite let F be the sum over prime occurrences. Then any system of disjoint marker balls in a knot B has size ≤F(B). Indeed split maximally along spheres disjoint from the balls using the positive weight number of markers plus prime count, capping as in composite.md. Shrinking capping balls permits further splits in each part. A part with a marker cannot have trivial underlying knot by bracket divisibility of III §6.1. For a part with at least two markers the common exterior is irreducible upstairs by the sphere argument of V, hence boundary injective since at least two boundary tori exclude a solid torus. Even a torus product poses no problem for irreducibility after gluing. Thus this capped part is itself prime. A part with one marker has positive valuation so at least one of its prime factors has positive valuation by reduction in the residue field. Sum over the parts. Also F(B)≤ν(B) by the bracket bound and additivity (or superadditivity for this inequality).

Suppose a prime P results by inserting u≥1 canonical markers with the terminal property of V into a possibly composite knot A. Then
\[
                       F(P)\le F(A)+u+2.
\]
Indeed when m(P)≥3 the boundaries of a maximizing packing lift to disjoint nonparallel incompressible tori by V Corollary 10. Their pillows are essential and can be isotoped off the canonical seams simultaneously by the orbifold toric splitting theorem. Inside a marker there is no essential non-boundary-parallel pillow, by its cover over a disk with two cone points. Thus at most one packing boundary is parallel to each seam, and none can be strictly inside the corresponding terminal piece except parallel copies. No packing ball can contain an inserted ball with seam nonparallel to its own boundary either, for the same reason in that packing ball. Delete all parallel coincidences and shrink in collars. The remaining balls miss all inserted balls and survive simultaneous restoration in A, hence number at most F(A). In the case of two disjoint spherical boundaries whose balls cover the sphere together, one boundary lies inside the other's ball and the same exclusion applies. The estimate also covers m≤2.

Apply this first to every converted part and then to the capped IV row with one inserted end marker and the three additional letters. Hence
\[
                 F(B)\le \nu(K)+3k+O_H(1).
\]
In particular this estimate is independent of residual multiplicities. We have not bounded ν after a tangle insertion.


## The projected counting theorem

Take any n-crossing diagram of B as above. Write p for the degree-one map of exteriors to X_J pinching all residual factors to the meridian. It is a homeomorphism on the boundary, preserving μ,λ. Construct it by leaving the J portion alone and replacing each residual knotted arc exterior by the trivial arc exterior (annulus times an interval), mapping its boundary by the standard meridian-preserving map with longitudinal degree zero in the solid torus. This extends by H¹ since the preferred longitude maps to zero, or realize it via the meridional amalgam. The common exterior torus over the knot has degree one, hence so does the map. The group quotient kills exactly the normal closure of the commutators of residual factors. These subgroups are intrinsic up to conjugacy and permutation by the composing JSJ star.

Take the simultaneous V diagram family. Choose one tether nonperipheral after projection as a first anchor and a direction and cut at its initial foot. Such a tether exists since the projected labels with the peripheral subgroup generate the nonabelian group G_J. Call a tether active here if its directed label in G_J based as in V after p is outside
\[
                     \{\lambda^a\mu^b: |a|\le1,\ b\in\mathbb Z\}.
\]
This includes every projected nonperipheral side. For any subset of active tethers, split as in composite.md. In every such splitting all chosen tethers belong to the single part containing J. In fact if a splitting sphere detaches a ball on the side away from J, the whole group of its knotted arc maps to the cyclic meridian, by prime decomposition. A path there with ends on that strand thus agrees after projection with traversal of the strand interval between them up to meridians. The two basings and this interval give |a|≤1 as in II §2.2, including when the interval contains the cut. So a chosen tether cannot lie there.

For each subset choose one maximal such split and record only the oriented decorated part containing J up to oriented pair homeomorphism matching the unordered tethers. Write d_k for the number of records represented at size k, d₀=1, and W=Σ d_k x^k. The other parts are unmarked residual primes. **For every x∈(0,1), η>0 there is δ>0 independent of H such that for each fixed H, the number of these B admitting a drawing of n crossings with log W≤δ n is at most exp(η n) for all sufficiently large n depending on H.**

Here are the changes to V §§2–5 proving that statement.

1. All selected directed tethers have their feet in the recorded part, in the same cyclic order, since the removed strands have none. A comparison there matching the cut (or a flagged gap) gives a common based isomorphism on G_J preserving all compared meridional double cosets, in the sense of II §2.2. To see this, cap each detached strand before projecting the other residuals. Its removal induces the based meridional quotient just described, carrying the paths on the oriented strand to the corresponding basings and preserving all kept tethers. The full kernel on the recorded part is intrinsic, since J is the unique factor beyond H. The induced action on G_J comes from an oriented pair map up to conjugation by a peripheral element. Indeed straighten the JSJ star as in IV §2.1. The child map at J preserves the positive meridian and extends over the solid torus. The based action differs only by a path to that child in the composing space and change of basepoint. The composing space projects into the peripheral subgroup (its generators are the meridian and the child longitudes). Equivalently any inner ambiguity fixes μ and λ, hence centralizes the peripheral group. The tree action, torus signs and the simultaneous anchor argument of V apply to such a based automorphism. Conjugating by a peripheral element changes no projected tree walk or turn class modulo deck symmetry. In the based anchor argument one uses the entire based automorphism, not just its outer class.
2. Use the JSJ tree of J with outer leaves. Lift the map p to the pullback of the cover in II Lemma 5. The lift between the pullback and that cover is proper and degree one. Compact subsets lift over a compact base by finitely many trivializations, and local degrees sum as downstairs since every fiber of p over a point corresponds to the fiber over a chosen lift. The pullback is connected by surjectivity. The compactly supported relative 2-class there is still nonzero, by duality and the projection formula with the locally finite fundamental class. Restriction to the lifted diagram complex is injective by the same complementary open balls. Its disk formula evaluates the same projected directions. More explicitly, make p simplicial after subdivision relative to the boundary and diagram, pull back the vertex labels on the target, and perform the same prism changes on diagram sides as in II. The finite hull argument applies since translates now range over G_J, exactly the deck group of the regular cover for ker p_* and the disk lifts in the pullback are indexed by cosets of the target piece subgroup. Thus every vertex lift has a centered triangle, and the alternating function obstruction of V §2.1(a) remains valid.
3. All sides making turns are among the active tethers. V §2.1(b) still reads centered pairs, because p preserves peripheral factors and the bound |a|≤3 at a corner, and the root of J is noncomposing. For the orbit arguments in V take as group the based automorphisms of G_J induced by oriented pair maps allowing also peripheral conjugacy. The fixed directions in the encoding argument can be required fixed as *based meridional double cosets*. In the counts involving reference tethers w_i one must use the order of retained feet in the representative, since a group action on cosets alone need not act on this list. See below. Include the first anchor in all encodings, at a constant cost. Given equal decorated part records and flags, matching the directed starts gives a single comparison as in item 1. Thus each such comparison preserves the required tree data.
4. For precision on records, use a G_J-symmetry action on tuples of projected directed **based double cosets** and integers. In V Lemma 6 the two compared cosets together with a determine the projected tripod up to common deck translation by §2.1(b), even if two different tethers give identical cosets. Reference tethers w_i are chosen as in V in the full fixed family. On a representative of a retained part read only the retained starts (both directions) in their given cyclic order. The first retained start whose walk exits by i is the first in the full family since the latter was included. Hence under a comparison matching the flagged pairs in order, the corresponding references match. No cyclic order on a set of cosets is needed. In the rest of V §§3–4 each stabilizer of references or side pairs is a stabilizer of these ordered cosets, so fixes their walks and pins their stated turns as required. Thus the same orbit inequalities give J_count≤C_x(1+log W), uniformly. No estimate on the JSJ pieces of the residuals enters.
5. Choose anchors covering the tree as in V §5, adding the first anchor if needed. The same argument starting with positive sign at ∂X_J shows that a comparison fixing their projected cosets preserves *all* projected labels. Use the n-crossing presentation of Γ(B) from II with substitutions for every inactive letter (the projected peripheral word with exponent |a|≤1 and meridian exponent mod 3) and identify equal projected elements of Γ(J) within patches. This is an intermediate quotient Q as above, not necessarily Γ(J) itself. Every projected label has at most nine possible images in Γ(J). At a retained corner the same pair of projected labels and bounded peripheral factors determine at most boundedly many resulting relator words because the third value is forced in Γ(J). In each chosen run flag the starts of a representative pair with the anchors. Matching ordered flags in the retained part gives the same product bound for the numbers of label pairs as V §5. Hence with compression patch scale M the description length of Q is
\[
        O_x((1+n/\sqrt M+M(1+\log W))\log(2M)).
\]
The argument uses the displayed drawing, with no minimality needed. First choose M then δ depending only on x and η. Decode Γ(J) by the no-map argument, allow eight choices, and then polynomially many choices for R for fixed H. This proves the projected counting theorem with the asserted uniformity.


## Charging and the strict gap

Take y strictly below Λ^{-1} and sufficiently near it so y≥1/(2Λ). Put x=(2Λ)^{-C}/2 for the cost C of the fixed markers of V. For any family of distinct prepared B (one diagram per B) and W_B^* omitting sizes 0,1,2 we have
\[
             \sum_B y^{c_{\rm draw}(B)} 2^{-F(B)} W_B^*(x)
                      \ \le\sum_{T\in A} y^{c(T)} <\infty .
\]
For a decorated part with k≥3 chosen tethers replace them by the canonical markers as in composite.md and V. This part is indecomposable relative to the tethers and gives a prime. Every other part is unmarked and left alone. The actual diagram adds at most Ck crossings. For each resulting T index its prime occurrences and count q terminal balls of the two types over all its primes. Choosing any valid subset of k restores B and the one decorated part (all insertions were in that part), so accounts for at most one input record. The other q−k balls survive disjointly in B, hence q−k≤F(B). This gives a weight at most y^{c(T)}2^{-q} per preimage, proving the estimate. No convergence at the critical point is needed.

Suppose the claim failed. Then there are arbitrarily large N along a sequence with exp((log Λ−o(1))N) distinct inputs of ν=o(N) uniformly. Take η=(log Λ)/4 in the projected counting theorem. Choose L large and then H large so the loss β(L), the fractional crossing overhead ε=D/√L+D_L/H, and 3k log(2)/N are as small as desired, independently of δ. The cost of the filler is now fixed. Prepare the family, keeping one B per distinct image. Those with n'≤N/2 are exponentially too few by the all-type rate. For n'>N/2 the small W images are exponentially too few by the projected theorem summed through (1+ε)N+C_H. All remaining images have W_B^*≥exp(δN/2)/2 for N large (at most quadratically many small terms). In the preceding sum the logarithm of the total contribution divided by N has lower limit at least
\[
        \log Λ - \beta(L) + (1+\epsilon)\log y
         - 3c_0\log(2)/\sqrt L+\delta/2 .
\]
This is positive by the indicated choices and then y close enough to 1/Λ, a contradiction. Thus some fixed τ yields a strict rate gap, hence an exponential fraction via the growth limit.

Unlike the prime-only inequality this counts the composite powers as well. It does not force their absence.


## Explicit compatibility of splittings

For the isotopy in Packing one can use only BMP Theorem 3.3 as follows. Cut first along the incompressible nonparallel packing pillows. Split the remainder minimally and keep each packing ball whole (its orbifold is Seifert by III). The resulting family of toric cuts is essential and nonparallel by the injection and no-product tests from I §6.3. Drop cuts to a minimal sufficient subfamily. It realizes the canonical system up to ambient pair isotopy, and every retained cut misses every packing ball interior. Consequently the canonical inserted balls may be taken with seams disjoint from all packing boundaries, allowing coincidences. Any packing boundary strictly inside a canonical inserted ball lifts to an incompressible torus in the disk-with-two-cones cover, hence is boundary parallel upstairs by the vertical torus theorem. At most one such packing torus can be parallel to each lifted seam. All others survive inside the exterior after restoration. One may count a coincidence in the discarded list, and shrink all other balls away from the seams.

**Correction to No residual homomorphisms.** Take all maps of Δ(D) into [Q,Q] and their images' normal closure in Q. These land in Δ(J) under the projection and include all actual residual commutator groups. This is the decoder used below, following the independent projection review.
