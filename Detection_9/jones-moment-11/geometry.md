# Preserving nontriviality through changes of braids

Local research note by the geometry developer. The comparison is [the target](target.md) at the specified revision 9886e08473f894aaa4a4941c458e15037a510631 and local Notes 08–10. The original questions about all oriented knots in the three-sphere remain open. The results here are conditional shortening criteria with explicit separate checks on the proposed moves. They do not give a strict global exclusion against Trial 26 C2 with the Note 05 additions. No special decomposition or second unit filling is part of the starting assumption.

The independent starting idea was to carry a traceless coloring through twists of two strands whose axes meet at a rational angle. The Fourier calculation below works for all strand counts and permits arbitrary changes of the disks. Reduction of matrix entries gives a practical alternative to a rational angle. I checked the local summaries and searched the archive for traceless representations, twist congruences and the arithmetic inputs. Note 04 already considers congruences under antiparallel twists, and Note 06 treats two-strand twist families. The distinction here is the simultaneous certificate for an actual changed knot, even when the proposed change is made at several disks. I make no literature priority claim.

## 1. A small Jones polynomial tested at roots

Write V for the normalized Jones polynomial in integral powers of t. Let N≥3 and let L be any knot. At all complex roots of t^N=1 other than −1, consider the two possible tests

* (E) V_L(t)=1,
* (M) |V_L(t)|=1.

For a nonzero Laurent polynomial the span s is the largest exponent minus the smallest. Then the following implications hold.

1. For odd N, (M) and s<N imply V_L=1.
2. For even N, (M) and s≤N−3 imply V_L=1.
3. For even N, (E) and s≤N−2 imply V_L=1. The same conclusion holds under (E) if the actual minimum crossing number c(L)<N.
4. If the tests include −1 whenever N is even, (M) and s<N suffice.

Here and below the bounds on s can be verified by a diagram since s≤c(L). The crossing bound in item 3 involves L itself. The size of the original knot does not bound this quantity in the needed direction.

**Proof.** Let x_i be the sum of the coefficients in exponents congruent to i modulo N, indexed by 0≤i<N. With all N magnitudes prescribed, finite Parseval gives ∑x_i²=1. When s<N the reduction modulo N is injective on the occupied interval. Thus V is a single signed monomial. The standard normalizations V(1)=1 and V'(1)=0 give V=1. The latter identity also follows immediately from differentiating the skein relation at 1, which gives the same derivative across each knot crossing change.

For even N put y_i=(−1)^i x_i. Omitting just −1, Parseval gives

    ∑_{i<j}(y_i−y_j)² = N∑ x_i² − (∑ y_i)² = N−1.

If k entries are minimal, at least k(N−k)≥N−1 pairs differ by at least one. Equality forces one exceptional coordinate differing by precisely one from the common value of the rest. Two absent residues force that common value to vanish. This proves item 2.

Under (E) the stronger linear statement is x_i=δ_{i0}+b(−1)^i for integral b by Fourier inversion. Since ∑i x_i=0 modulo N by V'(1)=0, b is even. If any residue is missing then b=0. This proves the span claim of item 3. In the remaining case s=c(L)=N−1, both extreme coefficients have absolute value one. The extreme exponents are distinct modulo N, so at least one has a nonzero residue. Its coefficient is ±b, impossible.

For completeness, the assertion about extreme coefficients follows directly from the state bound. Let a and d be the all-A and all-B circle counts of a connected c-crossing diagram. In switching all crossings from A to B one needs at least a−1 merges. Indeed the graph whose vertices are the initial circles and whose edges are the switches is connected. Each edge connecting different components of the edges switched so far merges two circles. Hence a+d≤c+2 and the bracket gives s≤(c+a+d−2)/2≤c. Equality requires precisely a−1 merges in any ordering. Switch the initial loop edges first in any order. Each must split a circle, since the later edges joining graph components still need a−1 merges. The terms contributing at the possible top degree are exactly the subsets of initial loops. Including a nonloop would allow ordering it first and losing degree by a merge. The leading contributions of loop subsets alternate with cardinality, so their sum is zero or ±1. Equality in the span precludes zero. Reverse A and B for the other edge. This also proves the needed bound on s. ∎

For N=6 the figure-eight knot has c=4 and polynomial t²−t+1−t⁻¹+t⁻², passing (M) with s=N−2. A monomial phase common to all roots cannot simply be ignored in item 3. For even N≥4, the positive (2,N−1) torus knot has V=t^{N/2} at the specified roots by the two-strand formula. It has a diagram with N−1 crossings. These examples are about (M).

## 2. Actual moves giving the root test

A full twist on r strands can use either sign and arbitrary orientations. It acts on the trivial braid in an embedded cylinder. The strand sum d adds 1 for each up strand and −1 for each down strand. A positive full twist changes writhe by d²−r since each pair crosses twice. With t=A^{-4} the normalized factor on the channel j, for 0≤j≤r and j≡r modulo 2, is

    (−1)^{j−r} A^{j(j+2)−3r} (−A³)^{−(d²−r)}
      = t^{(3d²−j(j+2))/4}.

The parity restriction makes this an integer exponent. The framing convention here is the ordinary positive curl −A³. Taking the inverse convention reverses all twist exponents together.

No generic projector denominators need be specialized. Arrange the exterior as a framed link pattern in the complementary solid torus of the twisting circle. Its annular bracket is a Laurent-integral sum of z^k, where z is the core and k≡r modulo 2, k≤r by resolving crossings in an annular diagram cut in r points. The basis S_0=1, S_1=z, S_{j+1}=zS_j−S_{j−1} is monic triangular, hence the coefficients in it are also integral. The positive annular twist acts on S_j by the framed scalar (−1)^j A^{j(j+2)}. This is the usual ribbon twist formula from generic fusion, also used with label j+1 in the archive [JVP_disk.tex](../../Detection_1/JVP_disk.tex). Equivalently it follows by projecting j parallel strands to the no-turnback summand, where each of the j(j−1) positive crossings contributes A and the j individual curls contribute −A³. Its annular closure is S_j by the two-term fusion recursion. The monic change of basis proves the identity before specialization. An annular twist includes r individual curls, accounting for the correction (−A³)^{-r} for the braid without these curls. The final normalized closure divides by the loop factor −A²−A^{-2}, nonzero except at t=−1.

Thus any sequence of full twists in multiples of N preserves the Jones values in (E). Even the cylinders can change at each step. No restriction on the number of steps is needed. Optional improvement at a particular step is to require divisibility by N of the product of the twist amount and every channel exponent. Three coherent strands have exponents 3 and 6, for instance.

One can also use arbitrary replacements of r-braids by r-braids with the same endpoint permutation. Keep the oriented endpoints and compare the bracket tensors at each indicated root, each normalized by the writhe of its oriented braid. Equality gives (E) starting from a unit. Proportionality by a scalar of magnitude one suffices for (M). It is enough to compare their pairings with every planar matching on the boundary since the remaining tangle expands into these matchings. This version even permits the trace radical at small orders. For exact comparisons of arbitrary compatible oriented tangles one should additionally require that the result be a knot. The root test alone has no topological conclusion until the span or crossing bound is checked.

## 3. Specialization never collapses a determinant-one traceless coloring

**Lemma.** Suppose K has determinant one. Let a nonabelian representation of its knot group have traceless meridians in SL₂(R), R an integral domain. Every map from R to a nonzero field preserves nonabelianity.

**Proof.** A Wirtinger coloring assigns matrices X_i with X_i²=−1. An abelian specialization makes all meridians equal, since they are conjugate. Pick a maximal ideal containing the kernel and all entries of every difference D_i=X_i−M, where M=X_0. In the local ring there let I be the ideal generated by those entries. The relations give MD_i+D_iM=−D_i². Hence conjugation by M sends D_i to −D_i modulo I². At a crossing with overpass Y, input X and output Z, either sign gives Z−Y=Y(X−Y)Y^{-1}, because Y^{-1}=−Y. Modulo I² the equations become

    D_out − 2 D_over + D_in = 0,     D_0=0.

A based square minor of the Fox coloring matrix has determinant ±det(K)=±1. To recall the identification, the Wirtinger Fox matrix specialized at −1 has rows with coefficients 1,−2,1 up to sign. Dropping one redundant crossing relation and one generator gives the Alexander determinant at −1 up to a unit. Thus all D_i vanish in I/I² even in residue characteristic two. The finitely generated ideal I=I² inside the maximal ideal is zero by Nakayama. Alternatively write its generator column as B times itself with B having entries in the maximal ideal, and invert Id−B. Localization of the domain injects, so all original meridians coincide, a contradiction. ∎

It suffices to use the finitely generated ring of matrix entries, a subring of the complex numbers for the representation supplied by the assignment. One can also select an algebraic representation directly. In real unit quaternion coordinates the traceless Wirtinger relations and a chosen nonzero commutator entry are polynomial equalities and an inequality over the rationals. Transfer to the real algebraic numbers by real closed field quantifier elimination preserves their solvability. Alternatively for an SL₂ certificate alone add a variable inverting one nonzero commutator entry and use the weak Nullstellensatz over the algebraic closure of the rationals. Clearing integral denominators gives entries in O_F[1/D] for a number field F and integer D. Every prime ideal away from D gives a finite nonabelian image by the lemma. The existence of the initial nonabelian traceless SU(2) representation for each nontrivial knot is the supplied gauge-theoretic input. Determinant one follows from V_K=1.

## 4. Applying the certificate to the same changed knot

Use the colors on the meridians along the disk fiber of a braid cylinder, each oriented consistently as a puncture loop. A reversed strand uses the inverse of its oriented arc color. The braid acts by the Hurwitz moves (x,y) ↦ (xyx^{-1},x) and their inverses, in one convention. These preserve the subgroup generated and the product. A full twist acts by simultaneous conjugation by the boundary product P, or its inverse depending on convention. This follows either by tracing the boundary twist on puncture loops or by iterating the elementary moves around the cylinder.

Consequently any of these conditions suffices for the nonabelian coloring to survive a change of full twist amount n.

* P^n is central in the matrix image, in particular scalar.
* In a chosen finite image H, n is divisible by exp(Inn H), the exponent of H/Z(H).
* For n≠0, F_{|n|}(tr P) is a nonunit of the meridian-entry ring, where F_0=0, F_1=1, F_{k+1}(x)=x F_k(x)−F_{k−1}(x). Indeed P^k=F_k(tr P)P−F_{k−1}(tr P)Id. Reduce at a maximal ideal containing the specified nonunit and use Section 3.

There is no loss of the nonabelian image inside a replaced braid since its input colors generate all its strand colors. For general braids it is enough for both words to carry the same input tuple to the same output tuple. This condition is independent of the bracket calculation. For several twists one can use a single common specialization and check equality of the colors at each boundary in turn. In the third test the simultaneous ideal must be proper to obtain a shared prime. Separate nonunits need not have a common prime divisor.

In SU(2), for an angle θ with eigenvalues e^{±iθ} of P, the scalar condition is nθ∈πℤ. A nearby angle does not suffice. This is why entry specialization helps.

**Conditional descent.** Given any nontrivial unit K, take a sequence of these same-permutation braid changes with root test (E), with a surviving nonabelian coloring from start to finish, and let its final knot be L. If

    c(L)<min(N,c(K)),

then L is a nontrivial unit with strictly smaller crossing number. Under (M) instead of (E), include the stricter even-N threshold of Section 1. A diagram of L meeting the upper bounds suffices. The step needs no prior assertion about V_L or any geometric type of disk. The number N can depend on the whole proposed reduction. In particular, each K has a finite d_K for which *every* sequence of N-fold full twists with d_K dividing N passes both local tests. Take d_K=exp(Inn H) for one of the finite images above. The shorter final diagram is not furnished by this assertion.

If such a reduction existed for every nontrivial unit, the least-crossing one would contradict it. This minimum is taken over all knots and no claim of primeness is needed. The absence of nontrivial units also vacuously gives the universal reduction assertion. For finiteness alone a different sufficient statement is that for some constant B **every** prime unit of crossing number above B has such a reduction to an L in a verified knot class with detection. The contradiction excludes all primes above B, and there are finitely many diagrams through B crossings. Merely reducing a large prime to an anonymous smaller nontrivial unit would allow the descent to end in an existing small exception and would not prove finiteness.

## 5. Varying the residue prime for a fixed disk

This lemma allows all sufficiently large twist amounts for one boundary product of infinite order. The bound depends on the product and the representation, hence does not ensure simultaneous shortening.

Take an algebraic traceless SU(2) representation as above. Suppose P has eigenvalue λ of infinite order. Enlarge F and D to include λ, λ^{-1} and (λ−λ^{-1})^{-1} in O_F[1/D]. Then for every sufficiently large positive n there is a prime ideal away from D at which λ^{2n}=1. Indeed, use the product formula with the usual local degree weights. Let S contain the archimedean places and the places over D. Then

    ∑_{v∈S} log |λ^{2n}−1|_v = 2n ∑_{v∈S} log^+ |λ|_v + O_{F,λ,D}(log n)

with weights absorbed in the logarithms. For |λ|_v≠1 this is immediate. On the archimedean unit circle use the Baker bound quoted and applied in [Detection_4, jones-two-skill.tex, lines 200–210](../../Detection_4/jones-two-skill.tex). The rational approximation there applies to every denominator after reduction. For a finite place over p with λ a unit, let h be its order in the residue field. Unless h divides 2n the logarithm is zero. Otherwise write 2n/h=p^a b with p not dividing b. The factor b does not change the valuation of λ^{h p^a}−1 by the geometric sum. Raising a principal unit to p increases the valuation of its difference from 1 strictly and eventually by exactly v(p) at each step by the binomial expansion. Thus the valuation is O(1+a).

The coefficient of 2n is positive. Otherwise λ is an algebraic integer with every conjugate of magnitude at most one, hence a root of unity by boundedness of the coefficients of the polynomials of its powers. The product formula now forces a positive valuation outside S. At that prime F_n(tr P)=0 since the two eigenvalues remain distinct. By Sections 3–4 the changed knot is nontrivial. Negative twists work as well. This is a use of the archived external Baker bound, not an independent proof of that theorem.

For finite-order P, multiples of its projective order work directly. Neither argument asserts a uniform n for all changing disks, all knots or all algebraic representations. In particular the asymptotic argument cannot certify a proposed individual small twist unless the nonunit or another coloring test has been checked.

## 6. A family delimiting what root agreement can do

For N=30l+6 with l≥0 put q=N−1 and take T(3,q). Its Jones polynomial in a suitable hand is

    V(t) = t^{q−1}(1+t²−t^{q+1}) = t^{N−2}(1+t²−t^N).

This follows from the ordinary torus knot formula or directly by fusing three strands. For the latter calculation, the top channel 3 of the braid (σ₁σ₂)^q contributes t^q times [4]/[2]=t+t^{-1} in oriented normalization. On the two-dimensional multiplicity space for label 1 the eigenvalues of σ₁σ₂ before writhe correction have cube A^{-6}, and their ratio is a primitive third root of unity. At A=1 the standard two-dimensional symmetric group module gives the two nontrivial cube roots, so the trace for q coprime to 3 is −A^{-2q}. Writhe correction A^{-6q} gives −t^{2q}. To check the top-channel exponent, its unnormalized eigenvalue per σ₁σ₂ is A², so writhe correction gives A^{-4q}=t^q. Thus the total expression is t^q(t+t^{-1})−t^{2q} as claimed.

The span is exactly N, determinant is one, V is nonconstant, and (E) holds even including −1. A diagram costs 2N−2 crossings. The root equality comes from changing T(3,−1), the unknot, by N/3 coherent full twists. The coloring condition from Section 4 cannot be inferred from this equality.

In fact these knots have a common finite nonabelian quotient with meridians involutions. Write the torus knot group as ⟨a,b | a³=b^q⟩. A meridian is conjugate up to inversion to a^u b^v with qu+3v=1, by the two solid torus decomposition. Since q≡2 modulo 3 and q≡0 modulo 5, u is prime to 3 and v is prime to 5. Choose X=(123), Z=(14)(25) and Y=X^{-1}Z in A₅. The product Y is a 5-cycle. Map a and b to powers of X and Y making a^u=X and b^v=Y. The relation holds and the meridian maps to Z. The image contains elements of orders 2, 3 and 5, so its order is divisible by 30. Index two in A₅ is impossible as 3-cycles generate and have trivial image in a group of order two. Thus the quotient is A₅. A consistent base meridian is obtained by conjugation.

This example also has nonzero order-two Jones term (the displayed formula gives coefficient −N(N−2) of h² in V(e^h)). It tests the root threshold and is not an example passing the combined baseline tests.

## 7. Finite groups and counts under the hypothesis of finitely many prime units

Let f_{H,m}(K) count homomorphisms to a fixed finite H sending a based positive meridian to m. The count is independent of the choice of positive meridian by conjugacy in the knot group. There is one abelian coloring. The amalgamated product over meridians gives exact multiplicativity on connected sums. When N is a multiple of exp(Inn H), the changes of Section 2 by N full twists give bijections of colorings by Section 4. For based counts take a basepoint off each changing cylinder, rechoosing it between steps if necessary. A closed knot always has an outside arc for a braid substitution.

Suppose the complete oriented list of prime nontrivial units is finite and nonempty, P₁,…,P_q. Take the direct product H of one finite nonabelian image H_i of each P_i with prescribed meridian m_i. For any given P_i one can color all other coordinates abelianly, so f_i=f_{H,m}(P_i)>1 for m=(m_i). A unit has only unit prime factors since its factors' Jones polynomials multiply to 1 in the integral Laurent ring and a monomial knot polynomial equals 1. Conversely each such product is a unit. Hence for a unit with k prime factors counted with multiplicity,

    k min_i log f_i ≤ log f_{H,m}(K) ≤ k max_i log f_i.

In particular one exponent d works uniformly over all nontrivial units in the descending criterion under this finiteness hypothesis. For K and L units related by those N-fold twists the same logarithm bounds the numbers of factors of both knots. With h total reduced Khovanov rank over the field of two elements, its connected-sum multiplicativity and unknot detection give also

    min_i (log h(P_i)/log f_i) ≤ log h(K)/log f_{H,m}(K)
                                 ≤ max_i (log h(P_i)/log f_i)

for nontrivial units under the same hypothesis. In actual minimum crossing number, subadditivity gives c(K)≤k max_i c(P_i), while bridge additivity minus one and a crossing diagram give c(K)≥k. Therefore f_{H,m} grows exponentially in c on these units with constants depending on the list. No uniform rank upper bound improving the baseline and no new unconditional prime count follow.

## Precise obstruction

The sufficient moves exist at every input if the output size condition is dropped, even using the empty sequence. Adding that condition is the hard step. Given a nontrivial unit K, a finite quotient H and N divisible by exp(Inn H), the shortest knot in its equivalence class under N-fold twists need not be known to have crossing number below c(K). Choosing N greater than c(K) only puts K itself within the root test. Choosing a short representative only after dropping the coloring can lead to the unknot. No argument here supplies a strictly shorter representative, a uniform descent to a detected class for all large prime units, or a contradiction for a least counterexample. In particular no existence or finiteness conclusion should be drawn from the quantitative tests.

## Addendum. A single ideal for a specified sequence of changes

The proof of Section 3 gives a simultaneous test that avoids choosing the initial algebraic point, boundary angles or residue field. Fix a diagram of a determinant-one knot K. Form the finitely generated commutative ring R over the integers on all matrix entries of X_i, imposing determinant 1, trace 0 and the Wirtinger equations. Inverses are adjugates. Let I be generated by the entries of X_i−X_0 for all i. The crossing computation modulo I² used no localization and no domain hypothesis. It proves I=I² here. Thus there is an idempotent e with I=(e). Explicitly for a column u of generators write u=Bu with entries of B in I. The adjugate identity gives det(Id−B)u=0. Set e=1−det(Id−B), which lies in I and satisfies eu=u, hence e²=e. The ring R/(1−e) represents the part with nonabelian image on field-valued points. Indeed e=0 forces every difference to vanish and an abelian coloring of one knot must be constant. Conversely e=1 forces some difference to be nonzero over a field.

Fix a finite sequence of changes of braids of the kind in Section 4, with diagrams and intervening isotopies specified. In R/(1−e) take the ideal J imposing equality of output tuples for the old and new words on the prescribed input colors at every step. Construct it successively. In the preceding quotient the unchanged exterior supplies its colors, the new braid supplies its intermediate colors by the Hurwitz rule, and the output equations make these fit. Isotopies between steps can be specified as Reidemeister moves and planar isotopies, transporting colors by Wirtinger conjugation and its inverse. Equivalently one can adjoin variables for the successive diagrams and impose agreement off the changing balls. All equations are integral polynomials.

**Exact criterion for this mode of transport.** J is proper if and only if such transport works from one nonabelian traceless representation over some finite field. A finite field solution immediately gives properness. Conversely choose a maximal ideal over J. Its residue is a field finitely generated as a ring over the integers, hence finite. In detail, in positive characteristic use the field form of Zariski's lemma. In characteristic zero that lemma over the rationals would give a number field generated as a ring by finitely many algebraic numbers, impossible since their ring lies in O_F[1/D] for a single D whereas the field contains 1/p for all primes. The resulting colors remain nonabelian by the preservation of the generated subgroup at each step. This is a finite decision method even by dovetailing searches for a polynomial certificate of 1 in the defining ideal and for solutions over finite fields. It is not a claim of efficiency. If J is improper it rules out this particular transport, with no conclusion that the final knot is trivial.

The determinant-one hypothesis is essential to this derivation of the splitting. In the trefoil's standard three-arc Wirtinger presentation the colors may be chosen as the three distinct pure imaginary unit quaternions at angles 0, 2π/3, 4π/3 in a plane. Conjugating one by a different one gives the third, so they give a nonabelian coloring. As matrices in the usual quaternion embedding their entries lie in the ring generated by i, √3 and 1/2 over the integers. Modulo a prime over 3, √3 becomes zero and −1/2 becomes 1. All three colors coincide. The trefoil determinant is 3.

The elementary finite checks in [geo11_check.py](geo11_check.py) verify the parity of twist exponents in a range, the arithmetic in the residue argument on bounded integer vectors, the polynomial congruences for the two torus families and the stated permutation quotient. They are not checks on actual candidate Jones units.
