# Four sites suffice, with a bound on the number of exceptions

I checked the argument against the [revised manuscript](../jones-moment-20/jones-all-genera.tex) at SHA-256 `c2e00814b852681cd939cae7e185c50db6dd8c5e114b550b0839d065a53e7759`, the [triple argument](../jones-moment-20/triples.md) and the recovery construction in [the first manuscript](../prime-jones-distribution/prime-jones-distribution.tex), §6. Below I give a reconstruction. The main change in the count is to detect the first differing degree **before** paying the index of the pure subgroup. This saves one exponential in the bound on exceptional types.

Write \(E_j\) for \(j\) iterated exponentials and \(\log_j\) for iterated natural logarithms. For \(M\ge2\), among all nontrivial oriented prime knot types in the oriented sphere, at most
\[
                            E_3(bM)
\]
admit any one diagram and disjoint tether family as in §2 of the revised manuscript with \(D_4\le M\), for an absolute constant \(b\). This includes every admissible site of that family, even if peripheral. It uses no Jones or determinant condition. As a consequence, for each fixed list \(S\) of the stated tests, any fixed choice of markers as in the revised manuscript, and all integers \(h\ge1\),
\[
             \frac{B_N(m,h;t_0)}{P_{N+4C}}
                      \ll \frac{h^4}{\log_2 N}.
\]
The constant is independent of \(N,h\). Take \(t_0=-2,\ h=1\) to bound the requested share of Jones units. This leaves pointwise convergence at the same budget open.

## The tree bound and the based action

Use Proposition 6 of the revised manuscript for this very family. Here are the checks on the parameter entering it. The finite-support class of Lemma 4 survives in the vertex-group cover because extension corresponds to the isomorphism on \(H_1\) and the complementary lifted balls have zero \(H_1\). The hull test applies to the prism terms as well as the face terms. A centered triple locates the ordered turn on its first side by the three distances even if the projected walk repeats edges. Hence at most \(b_3\) depths occur. At a composing vertex the two prefix differences of §4 each consume one four-entry type per nonzero residue up to sign. The intermediate visits cancel the changes of potential since the quotient is a tree. The alternating lift of the formal difference on active pairs is legitimate because a deck map interchanging two cusp directions would project to a torsion element in the torsion-free surface group. If the integral correction column lay in the real column span, the signed solution would give a finite-support primitive by the hull test. Thus the determinant bound \(2r-2\le(s_V+1)6^{s_V}\) applies, including repeated incidences. At hyperbolic vertices fixing a visiting path restricts the cusp permutation to at most two choices. Choosing one maximal branching vertex per depth charges each four-entry type at most twice for composing vertices and once for hyperbolic vertices. Multiplication of these branching bounds gives \(J\le E_1(O(M))\).

Let
\[
       I=J!\,2^{J-1},\qquad B=1+648M,\qquad R=IB.
\]
The pure subgroup fixes the quotient tree pointwise and acts positively on each cutting torus. Its index is at most \(I\) by the two complementary homology lines of each torus and orientation. Distinct incident planes have stabilizers intersecting in at most a cyclic group, by the cusp descriptions of §5. Therefore a cutting group fixes only its edge, is self-normalizing, and its sign is independent of the lift or JSJ straightening. The number of full ordered directed types of lists of length at most three, allowing repetitions, is at most \(B\) by the support count. A full type restricted to our family splits into at most \(I\) pure types, by comparing maps from a single representative. This does not require the family to be invariant under symmetries.

Choose a directed nonperipheral site \(x\). Such a site exists because \(P=\pi_1 T\) and all diagram letters generate \(G\), which is nonabelian. Put the cut at its first foot. For maps fixing \(x\) the positive subintervals of the knot from the cut to every foot are transported, so the based automorphism preserves \(P\) pointwise and acts simultaneously on the \(H=\langle\mu\rangle\) double cosets. One may straighten along the normal circles first and then track the basepoint during JSJ isotopy. The induced tree action fixes the exterior leaf \(L_0\). If \(\alpha(x)=\mu^a x\mu^b\), conjugating the automorphism by \(\mu^{-a}\) leaves all label comparisons intact and fixes both \(L_0,xL_0\). The corresponding basepoint correction runs in the meridian circle.

For a pure map this forces identity on the root group. At the root lift two distinct incident planes are fixed. For a hyperbolic piece, rigidity realizes the actual automorphism by a lifted isometry. Centralizing translations of a full cusp lattice and fixing a second cusp makes it the identity. In a root cable or torus knot piece the induced base action is inner since the three marked points are fixed individually. The conjugator fixes two cusps and is trivial. The remaining fiber exponent is a homomorphism from the base to \(\mathbb Z\). It vanishes on cone elements and on boundary elements, since any conjugator of a boundary generator projecting to its centralizer lies in its abelian boundary subgroup. These elements generate the base. Primeness excludes a composing root.

## Counting all visits at once

Partition the admissible directed diagram generators \(y\) according to the pure type of \((x,y)\), at most \(R\) parts. Within one part the oriented projected walk of the lifted segment is fixed. Use the usual reduced words for the JSJ tree of groups, taking fixed paths in each piece to its boundary tori and using the cut basepoint for the exterior. A walk with \(l\) internal crossings has \(l+1\) piece letters. Take their local double cosets by the adjacent edge groups, using \(H\) at the two extreme ends. For \(l=0\) take the single \(H\)-double coset in the root. These data are intrinsic by the normal form. Equivalently, a lifted path selects the planes at each visit, with its terminal basings retained modulo \(H\). Changing a word for the same global label slides torus elements across the junctions and multiplies the extreme ends by \(H\).

The corrected action fixes the root data. In fact the change in a chosen path from the basepoint to a cutting torus centralizes its based subgroup, by identity on the root and positivity there. This change lies in the torus subgroup. The extreme ends use just the meridian correction. The same argument fixes all internal data in any piece with trivial outer action by choosing an inner correction locally. In nonroot cable and torus knot pieces the inner action on the base suffices, because the central fiber lies in both boundary groups, and the cusp subgroups downstairs are self-normalizing.

For each visited nonroot hyperbolic vertex \(v\), choose a single directed tether \(w_v\) visiting it. Refine by the pure types of \((x,w_v,y)\) for this vertex alone. For a comparison the segment of \(w_v\) is fixed up to a deck translation. A separate deck correction fixing this segment pointwise establishes trivial **outer** action at \(v\) by the two-cusp argument. It need not preserve the earlier basing. Thus the vector of all visits at \(v\) has at most \(R\) possible values. In fact one can take \(w_v\) from the current part.

### Composing vertices and the sharper estimate

Fix such a visited vertex \(v\). Passing to the base kills the fiber, which is in both boundary groups. The local vector has entries
\(X_i g X_j\) in a free group \(F=\langle x_1,\ldots,x_r\rangle\), \(r\ge2\), with \(x_0=x_1\cdots x_r\) and \(X_i=\langle x_i\rangle\). The indices are prescribed by the walk. A pure map acts by
\[
         X_i g X_j\longmapsto X_i w_i^{-1} f(g) w_j X_j,
           \qquad f(x_i)=w_i x_i w_i^{-1}.
\]
A general map fixing the visited boundaries admits the same formula for them, with possible inversions in the conjugacy equations. The formula follows by transporting the basing paths. Both formulas depend only on the relative class.

Use the Magnus substitution \(x_i\mapsto1+Z_i\) over \(\mathbb Z\) in noncommuting variables, and let \(F_d\) be the image through degree \(d\), \(F_0=1\). Substitution of the series \(f(x_i)-1\) has no constant term, so **every** automorphism acts bijectively at every degree, using its inverse as well. The kernel \(A_d\) of \(F_d\to F_{d-1}\) is central and embeds additively in the degree-\(d\) part. A pure map acts by identity on the linear terms, hence fixes \(A_d\) pointwise.

These truncations separate the double cosets. In a comparison \(g'=x_i^a g x_j^b\) at each positive degree, \(i\ne j\) forces the same exponents at all degrees by linear independence of the two boundary vectors, including the outer one. For \(i=j\) the sum \(s=a+b\) is fixed. Compare \(g'x_i^{-s}\) with \(x_i^a g x_i^{-a}\). If \(x_i\) commutes with \(g\), the latter is independent of \(a\). Otherwise at the first degree \(d\) detecting their commutator it differs from \(g\) by the \(a\)-th power of a nonzero element of \(A_d\). This forces one exponent from that degree on by torsion-freeness. Equality at all higher degrees implies equality in \(F\), since each nonempty reduced syllable word has nonzero coefficient on the monomial taking one variable per syllable. This also proves the existence of the detecting degree.

Over a given truncated double coset at degree \(d-1\), multiplication by \(A_d\) acts transitively on its lifts. Match representatives below by the two boundary factors and lift those factors, leaving a central difference. For an entire vector take a product of copies of \(A_d\), one per visit. A pure comparison commutes with this action. If it fixes a lift it therefore fixes the entire fiber, even if the action has stabilizers.

For \(y,z\) in the current part let \(n_d\) count **full** types of \((x,y,z)\) whose vectors at \(v\) first differ at degree \(d\). Any comparison between such triples with all entries after \(x\) in this part takes the common directed walk to itself in order. It fixes every visited vertex and every boundary used there, even if it permutes unused children. The bijectivity at every degree proved above therefore makes the first difference invariant under full comparisons. Consequently \(\sum_d n_d\le B\). For each fixed lower vector choose \(y\) realizing it. As \(z\) ranges over that fiber, the distinct new vectors other than the lift of \(y\) number at most \(I n_d\). Indeed each full triple type splits into at most \(I\) pure types, and an equivalence fixing \(y\) fixes its whole fiber. Starting at degree zero and using separation for the finite diagram gives at most
\[
                  \prod_d(1+I n_d)\le(1+I)^B
\]
vectors at \(v\). Counting the first discrepancies only under pure maps would give \(2^R\) and lose one exponential.

## Recovering the global labels

Fix all local vectors. The product of the \(l\) edge groups, one per crossing, acts transitively on all global \(H\)-double cosets with these data by inserting torus loops at the junctions. A loop can be placed on either adjoining letter by the edge identifications. It commutes with representative changes by abelianity on that torus and by commutation of left and right multiplications. At a reversal the intermediate letter stays outside the edge subgroup upon multiplying on either side by that subgroup, so reduction persists. All differences between representatives with the prescribed local classes consist of these boundary multiplications and the two ignored \(H\) factors. This proves transitivity. Pure maps preserving the data commute with the action because the ordered crossings are preserved and the map on each torus is positive. Torus basepoint changes do not affect the induced automorphisms of the abelian groups.

Choose one \(y\) with these vectors. A pure comparison of \((x,y,z)\) with \((x,y,z')\) fixes its global label and therefore fixes the whole set. There are at most \(R\) labels with these vectors, also for \(l=0\). The inadmissible arcs have at most three labels by the subinterval displacement estimate of §2. Hence the number of generator labels is at most
\[
             A=3+R^2\max\{R,(1+I)^B\}^{J}.
\]
Here \(\log I=O(J\log(2J))\) and \(\log A=O(1+BJ^2\log(2J))\), so \(A\le E_2(O(M))\). No walk length or detecting degree enters this estimate.

## From presentations to the fixed shift

Use the **proof** of Proposition 9 after its alphabet estimate. Imposing \(\mu^3=1\) leaves at most \(9A+2\) alphabet elements including the two peripheral generators. Equality relations identifying all diagram letters with equal images are redundant and permit elimination. The face relators have at most three diagram letters, with longitude powers of size at most three after undoing the tiny displacements, and meridian exponents reduced modulo three. The other two relators are bounded as well. Thus at most \(\exp(A^{O(1)})\) presentations occur by counting subsets of words.

The quotient \(\Gamma\) has abelianization \(C_3\), and its derived group is the fundamental group of the threefold branched cover, since \(\mu^3\) has the same normal closure in the cyclic-cover subgroup as in \(G\). The cover is irreducible by [Boileau–Paoluzzi, proof of Lemma 1(a)](https://arxiv.org/pdf/math/0702783). A nontrivial finite cyclic derived group is impossible. The deck generator acts by a unit \(u\) with \(u^2=1\) by preservation of the nonsingular linking pairing and \(u^3=1\) by its order. This would make the derived group central and \(\Gamma\) abelian. The simply connected case is determined by Poincaré. In the other cases [Aschenbrenner–Friedl–Wilton, Theorem 2.2(1)](https://arxiv.org/pdf/1205.0202) determines the closed prime cover up to homeomorphism. [Boileau–Paoluzzi, Theorem 1(ii) and the equivalence definition on page 1](https://arxiv.org/pdf/math/0702783) allow at most two prime types up to arbitrary sphere homeomorphism, hence at most eight with the two orientations. This proves the \(E_3(bM)\) bound.

Choose one minimum diagram and family for each input. The extension to admissible sites in §6 of the revised manuscript works because a trivial one-string side containing a removed site ball would already contain its entire tether. In the first manuscript this is the only use of nonperipherality in the recovery proof. For each \(k=1,\dots,4\) use the multiplicity proposition separately. With \(F(M)\le E_3(bM)\) exceptional types, monotonicity gives
\[
  B_N(m,h;t_0)\le F(M)+
      \frac{P_{N+4C}}{M}\sum_{k=1}^4\binom{k+h-1}{k}
    =F(M)+\frac{P_{N+4C}}{M}\left(\binom{h+4}{4}-1\right).
\]
No cross-size injection is needed. Exponential growth from Lemma 12 gives \(P_N\ge e^{\gamma N}\) eventually. For \(M=\lfloor c\log_2 N\rfloor\) with \(0<bc<1\), \(\log F(M)\le\exp((\log N)^{bc})=o(N)\), proving the claimed estimate. The fixed \(4C\) costs at most 72 crossings with the empty-list markers. Replacing \(P_{N+4C}\) by \(P_N\) would require further control on the budgets at which this denominator grows sharply.
