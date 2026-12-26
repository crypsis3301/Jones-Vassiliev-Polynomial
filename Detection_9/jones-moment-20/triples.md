# Uniformly bounded numbers of tethers suffice

This is an alternative to the argument with one anchor per JSJ edge in [tether.md](tether.md), using that note's definitions and notation for the [target](target.md). The two arguments share the group presentation, the rigidity at the root piece and the order-four orbifold classification. Here we show that a bound on triples suffices once the JSJ tree size is bounded. We then use the local JSJ estimate of [explore.md](explore.md) to obtain a uniform cost for arbitrary prime knots.

**Result.** For any fixed marker cost \(C\) of the standalone paper and \(M<\infty\), only finitely many oriented prime knots have \(\widehat a_{9C}\le M\). With the original \(a_{9C}\le M\), the count through crossing number \(N\) is polynomial in \(N+1\) with exponent depending on \(M\). These assertions need no determinant or Jones hypotheses.

In particular \(\widehat a_{9C}(K)\) tends to infinity as \(c(K)\) tends to infinity among primes. It suffices to count the admissible systems of at most nine members from one family of crossing tethers and triangulating diagonals in one minimum diagram. This is a fixed additional crossing cost. It does not give an effective lower bound in terms of the crossing number.

## Triple systems suffice for every fixed tree size

Here is a second proof of the bounded number of labels. This one needs only systems of up to three members, regardless of \(J\). It uses the root argument and the description of the pieces above. It is independent of the connected-turn rigidity lemma for composing spaces. In this section the family being counted is either all admissible diagram letters, or just the nonperipheral ones if we want the polynomial estimate.

Fix a single directed nonperipheral anchor \(x\) and the corresponding cut. Call a symmetry pure if it preserves the JSJ tree pointwise and acts by the positive sign on every cutting torus, as in the first proof in [tether.md](tether.md). Write \(R\ge1\) for a uniform bound on the number of pure equivalence classes of ordered directed lists from the family of length at most three, allowing repeated entries. For instance take
\[
                         R=J!\,2^{J-1}(1+3\cdot 6^3 M)
\]
when \(M\) bounds the relevant count at \(3C\). Choose the underlying system of distinct sites and specify entries and orientations for every slot. We will use the lists \((x,y)\), \((x,y,z)\) and \((x,w,y)\), always with the same initial anchor. The restrictions to pure maps and to a fixed first anchor permit a consistent comparison of the \(H\)-double cosets. By the first-anchor argument in [tether.md](tether.md), one can change the induced automorphism by conjugation by a power of \(\mu\) to act identically on the root group.

### Local paths in the pieces

Partition the possible \(y\) by the at most \(R\) pure types of \((x,y)\). Within one part, the reduced path representing \(HyH\) has the same projected walk with \(l\) internal JSJ edge crossings, counted with repetition. This follows from the path in the lifted tree. In graph-of-groups notation choose paths from each piece basepoint to each incident boundary, using the original cut basepoint for the exterior boundary. The reduced word for \(y\) along this walk consists of the piece paths
\[
                               g_0,\ldots,g_l
\]
separated by the indicated edge crossings. At a reversal over an edge the intermediate letter must be outside its edge subgroup. The local data of a piece path are its double coset for the incoming and outgoing boundary groups in that piece, using \(H\) at either end on \(T\). These are well-defined on \(HyH\) by the normal form for a tree of groups. Equivalently, the lifted geodesic specifies an ordered pair of incident lifts at an internal visit, up to deck translation in that piece. Changing the paths on the respective boundary tori gives exactly the two subgroup factors. At the endpoints we use basings fixed up to meridian loops.

The root data, including both endpoint data, are fixed in this part. To see this, apply the corrected automorphism, identical on the root group. The change of a path from the root basepoint to any one cutting torus contributes an element centralizing that torus subgroup, since its based injection is unchanged and the torus sign is positive. This centralizer is the torus subgroup by self-normalization. The endpoint cut itself has no change except for the allowed meridian power. The same argument works at internal visits to the root, or directly on \(HyH\) if \(l=0\).

For each other vertex \(v\), form the ordered vector of its local data at **all** visits of the walk to \(v\). The length of this vector could be arbitrarily large. At a cable or torus knot piece all such vectors are constant in the part, since the pure base action is inner and the fiber belongs to both boundary groups. At a hyperbolic vertex \(v\), choose one tether \(w_v\) visiting \(v\) using coverage, and refine by \((x,w_v,y)\). An equivalence fixes the homotopy class of \(w_v\) with endpoints free, and we can deck-adjust the lift to fix its whole geodesic pointwise. A visit to \(v\) gives two different fixed lifts and the pure condition gives the positive sign there. The hyperbolic argument above gives identity on that lifted group, hence trivial outer action at \(v\). This fixes every relative boundary-to-boundary path class at \(v\), by the same centralizer argument as at the root. There are therefore at most \(R\) distinct vectors there. The auxiliary \(w_v\) can be chosen separately for each vertex.

### A central filtration at a composing vertex

At a composing vertex the fiber belongs to every boundary group. The local data are therefore precisely the double cosets \(X_i h X_j\) in its free base group \(F\), with \(X_i=\langle x_i\rangle\) as above. A pure map induces
\[
                       X_i h X_j\longmapsto X_i w_i^{-1} f(h) w_j X_j
\]
for \(f(x_i)=w_i x_i w_i^{-1}\). This includes \(i=j\). The automorphism \(f\) acts trivially on abelianization. Write \(F_d\) for the image of \(F\) under the noncommutative power series expansion \(x_i\mapsto1+Z_i\) of [tether.md](tether.md) truncated after degree \(d\), and \(F_0=1\). Substitution of the series for \(f(x_i)-1\) in place of \(Z_i\) has linear part the identity. Applying this also to \(f^{-1}\) proves that \(f\) acts on all \(F_d\) and fixes \(A_d=\ker(F_d\to F_{d-1})\) pointwise. Each \(A_d\) is central and torsion-free as it identifies with an additive subgroup of homogeneous series of degree \(d\).

These quotients distinguish the double cosets we use. If \(i\ne j\), an equality of \(h'\) with \(x_i^a h x_j^b\) at any degree \(d\ge1\) uniquely specifies the same \(a,b\) by linear independence in abelianization. Equality in all degrees then gives equality in \(F\). For \(i=j\) only \(s=a+b\) is specified at first. Compare \(h' x_i^{-s}\) with \(x_i^a h x_i^{-a}\). If \(x_i\) commutes with \(h\), this comparison is independent of \(a\). Otherwise take the first degree \(r\) in which their commutator is nontrivial. It is now a nonzero element of \(A_r\), so the degree-\(r\) image of \(x_i^a h x_i^{-a}\) determines \(a\) uniquely by centrality and torsion-freeness. Equality in all subsequent degrees again gives the required equality upstairs.

Over any fixed double coset at degree \(d-1\), the set of degree-\(d\) lifts is a transitive \(A_d\)-set under multiplication. Indeed one may match two representatives below by left and right subgroup elements, lift those elements and take the remaining central difference. The pure action on double cosets commutes with this multiplication, since \(f\) fixes \(A_d\). The same statements hold for the entire vector, with one factor \(A_d\) per visit.

Within the current part of the partition, let \(R_d\) be the number of pure types of \((x,y,z)\) for which these vectors at \(v\) first differ at degree \(d\). This first degree is invariant under equivalence, so \(\sum_d R_d\le R\). For each fixed vector at degree \(d-1\) choose one \(y\) realizing it. As \(z\) varies with that same lower vector, there are at most \(1+R_d\) possible degree-\(d\) vectors. In fact any equivalence between \((x,y,z)\) and \((x,y,z')\) fixes the vector of \(y\) and commutes with a transitive group on its fiber, so fixes the entire fiber pointwise. Starting at degree zero and using separation proves the uniform bound
\[
                   \prod_{d\ge1}(1+R_d)\le 2^R
\]
on the number of full vectors at this vertex, even for arbitrarily many visits.

### Joining the local paths

Fix all the local vectors just counted. The set of \(H\)-double cosets with these data admits a transitive action of the product of the \(l\) edge groups, one copy for each crossing of an internal torus. In geometric terms insert a loop on each crossed torus just at that passage. Here is the normal-form check. For the \(i\)-th crossing an inserted element can be multiplied on the right of \(g_{i-1}\) using the edge injection there, or on the left of \(g_i\) using the opposite injection. Changing a reduced representative amounts to sliding edge elements across the junctions and multiplying at the extreme ends by \(H\). These operations commute with insertion, since every edge group is abelian and multiplication on opposite sides of a letter commutes. Insertion preserves reduction, because at an edge reversal it multiplies on either side by elements of the very subgroup that the intermediate letter must avoid. Any two representatives with the same local double cosets differ by boundary multiplications at each end of every letter. Bringing these to the common junctions, and ignoring the exterior \(H\) factors, proves transitivity.

Pure maps carrying the fixed local data to themselves commute with the product action. They preserve the order of passages and induce the identity on each torus group, with basepoint choices immaterial by abelianity. Thus an equivalence between \((x,y,z)\) and \((x,y,z')\) fixing one \(HyH\) in this set fixes every member of the set. Taking a single representative \(y\) now bounds the number of distinct \(HzH\) in the set by \(R\). This argument also covers \(l=0\), in which case the local data already specify the one double coset.

In total there are at most \(R^2 2^{RJ}\) based labels of the chosen family. This proves the strengthening using triples, by the presentation count below. It does not require a bound on the orders of hyperbolic symmetry groups, on braiding in the composing spaces, on torus twisting, or on the lengths of the projected walks.

## All prime knots

Use the proposition in [explore.md](explore.md). Its \(b_9\) is bounded in terms of \(M\) for either count since the originally nonperipheral tethers are admissible in the enlarged count. Although the rooted trees may depend on the knots, that proposition bounds the number of vertices by a common \(J(M)\) from bounds on depth and branching. It applies to the same simultaneous system used for the presentation. The bound on triples therefore applies with this \(J\) and a common \(R\). Insert the resulting uniform bound on \(H\)-double cosets into the section on counting presentations in [tether.md](tether.md). For the enlarged count, the at most three other cosets of the inadmissible sites leave only finitely many possibilities for the order-four orbifold group, hence finitely many prime types. For the original count the polynomial estimate in that section applies unchanged.

For the distribution statement the enlarged count allows a direct fixed-shift argument. For the paper's class \(\mathcal B\), and each \(K\) in it, the markers inject all systems of cost at most \(9C\), including the empty one, into the comparison class \(\mathcal P\). The input itself is the output for the empty system. Therefore
\[
             \sum_{K\in\mathcal B,\;c(K)\le N}\widehat a_{9C}(K)
                           \le P_{N+9C}.
\]
For fixed \(M\) let \(F_M<\infty\) bound the total number of prime types with \(\widehat a_{9C}\le M\). When \(P_N>0\) and \(P_{N+9C}/P_N\le Q\) the fraction \(B_N/P_N\) is at most \(F_M/P_N+Q/M\). By the paper's telescoping argument the exceptional budgets have upper density at most \(9C\beta/\log Q\), where \(e^{\beta N}\) bounds \(P_N\). First let the averaging range tend to infinity, then \(M\) and finally \(Q\) tend to infinity. This proves the required vanishing and even the version with numerator \(B_N\). This is a fixed-cost strengthening of the argument using the simultaneous bound at every \(j\) in Corollary 11.
