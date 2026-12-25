# Verification of the conditional jet bound

I checked the proposed proof in [conditioning.md](conditioning.md) against [transfer.tex, §§1–5](../jones-moment-03/transfer.tex) and the [splitting and twins lemmas at 1cef0bf](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/1cef0bf04425265b9c0c4023190469d831350e9f/02-shadow-bounds/JVP_shadow_bounds.tex). The factorial estimate works. The sharpening needs a restriction on the diagrams used for the lower count. A flype about parallel strands does not generally move an antiparallel strip by successive flypes. The proof below rules out such a nontrivial flype by giving every crossing an equal-column partner. It allows an extra factor \(2^k\) for orientation choices and uses trefoils for the small-genus case.

## Result checked

Write \(L=N/p\) for a positive even integer \(p\), and suppose \(L\ge100g\), \(g\) sufficiently large. Let \(\mathcal F\) be any set of oriented knot types invariant under inserting or deleting \(p\) half twists on oppositely oriented strands. This invariance is on all knots, including intermediate knots outside the budgets. Write \(\mathcal K(N,g)\) for types admitting a single diagram of at most \(N\) crossings and Seifert-algorithm genus at most \(g\). If \(D=|\mathcal K(N,g)\cap\mathcal F|>0\), then uniformly in the set, parameters and vector \(b\),
\[
 \frac{\#\{K\in\mathcal K(N,g)\cap\mathcal F:
   ([u^j]V_K(e^u))_{j=2}^{d}=b\}}D
 \le \exp(Cg)L^{1-d},
 \qquad
 2\le d\le d_g=\left\lfloor\sqrt{g/\lceil\log_2(4g)\rceil}\right\rfloor .
\]
Here \(C\) is absolute. All counts are of distinct oriented types. I give the geometric argument first because the factorial saving depends on it.

## Recording one integer per class

For a diagram of genus \(h>0\), use the marked model of transfer §1 before cancelling opposite twists. Its construction uses the binary kernel of the interlacement matrix, which consists of the jumps in a binary labelling of the Seifert circles. Indeed a jump at both visits to each chosen crossing gives a consistent labelling exactly when the jumps strictly between each pair of visits sum to zero. With \(n\) crossings and \(b'\) circles this gives rank \(n-b'+1=2h\). Zero columns are nugatory and can be removed. The Seifert graph then has no bridges. Each bivalent circle has an empty side, since traces on different sides would be bridges. Suppression gives \(r\le6h-3\) strips by minimum degree three and cycle rank \(2h\). One or two crossings per strip retain its parity and connections. Rooted plane maps of this size with local marks cost \(O(h)\) bits by the tree, contour and noncrossing matching encoding in transfer §1.

Replacing a marked crossing by any signed odd antiparallel twist keeps its endpoint pairing. Here and below the signed integer is the sum of oriented writhe signs. More generally a strip can be assigned any total of its original parity by such replacements, then cancelling opposite crossings. Each extra pair duplicates its column by noninterlacing copies. Group all equal columns. If \(S\) sums coordinates by class and \(A\) is the matrix on one chosen crossing per class, the old matrix is \(S^{\mathsf T}AS\). Surjectivity gives rank \(2h\) for \(A\). Its \(k\) columns are distinct and nonzero, with \(2h\le k\le r\).

The signed total in each class determines the oriented knot, with the marked model fixed. To see this, split along two-point circles into connected interlacement components as in the splitting lemma. This splitting works with any odd decorations inside small crossing disks, since the cutting circles can avoid the disks. Two equal columns \(i,j\) lie in the same component because they have a common neighbor. They are noninterlacing. Write the cyclic traversal as
\[
                    i\,A_1\,j\,B_1\,j\,A_2\,i\,B_2 .
\]
Every other chord has both ends in one gap or in opposite gaps. Thus the two \(A\) arcs miss the two \(B\) arcs, and the \(B\) arcs meet at a common neighbor. The \(A\) arcs join the two crossings in opposite directions. At each end they occupy adjacent half-edges, one entering and one leaving.

If the \(A\) arcs intersect, their union trimmed near the two ends has a connected regular neighborhood. The complementary part with \(i,j\) is connected, so fill the other holes to obtain a two-string tangle disk. The endpoints facing \(i\) are consecutive, as are those facing \(j\), since their short exterior links to the crossings are disjoint. If the arcs are disjoint then any self-crossings on either would give a separate interlacement component, so they bound an empty bigon on the side away from the complement. These are precisely the unlinked cases in the twins lemma.

Move a signed pair of half twists from the \(i\) end across this disk to the \(j\) end. Each half twist turns the disk tangle about the line joining the ends by a half-turn, with direction determined by its sign. Two equal ones restore the tangle and its orientations. The pair has the same writhe signs at the other end, since both strand pairs are antiparallel. The bigon case is just sliding along the two arcs. Work with small decoration disks, keeping all others inside the moving tangle or outside it. A site of signed odd value \(a\) can first be written as \(a-2\) followed by \(+2\), using inverse pairs if necessary. Hence a pair can always be transferred, and repeating transfers realizes every redistribution by even increments of sum zero. This proves the assertion even for mixed signs and zero strip totals. Outside summands are reattached by oriented connected sum.

Denote the result by \(K(X)\), where \(X\) is the vector of class totals of the prescribed parities. A diagram within budget gives \(\sum |X_i|\le N\). Conversely \(K(X)\) is defined without a budget by fixing all nonrepresentative strips and using \(X_i-c_i\) at one representative strip in class \(i\), where \(c_i\) is the sum of the fixed contributions. The upper count may include extra vectors whose chosen realization exceeds the budget. Membership in \(\mathcal F\) depends only on \(X\bmod p\), by changing the representative strips in steps of \(p\). Denote the number of allowed parity-compatible residues for this model by \(H\). Discard models with \(H=0\).

## Alternating lower count and the flype repair

Fix one alternating signing of the marked model. Such a signing exists by the even degree of each chord, which gives opposite visit parities. Choose minimal positive lengths of the original parities at all nonrepresentative strips. At each representative choose length
\[
                   3\le n_i\le \lfloor N/(2k)\rfloor .
\]
The alternating sign is fixed at that strip, and adding pairs preserves alternation. Thus each allowed class residue specifies one length residue modulo \(p\), since the variable contributes \(\pm n_i\) with a fixed offset. Each site has at least \(L/(4k)\) choices in this interval by \(L\ge100g\), \(k\le6g\) and \(p\ge2\). The other lengths cost at most \(2r\le12g\). All these diagrams have genus \(h\) by the rank calculation and are reduced since there are no isolated columns. The class sizes are the sums of the positive lengths within each class. They determine the length list and hence the residue once matched with the \(k\) labels. **Every crossing now has a noninterlacing partner with identical column**, including crossings on short nonrepresentative strips.

Split these reduced alternating diagrams into their connected interlacement pieces. A gap containing all visits of its own labels splits off an even-length interval, so alternation is preserved on the resulting pieces. The pieces are diagrammatically prime, since a diagrammatic sum disconnects the graph. Each has positive diagram genus by its nonzero interlacement matrix. For alternating knots the diagram genus equals knot genus, so each piece is nontrivial and hence prime by Menasco. By [Schubert's prime decomposition theorem](https://www.mathi.uni-heidelberg.de/~jquintanilha/KTSS25/04_Connected_sum.pdf) and Menasco–Thistlethwaite flyping, two realizations of the same type can be matched piecewise by flypes and diagram isomorphisms. See [Stoimenow, §2, Theorems 2.1, 2.2 and 2.5, Figures 4–5](https://arxiv.org/pdf/1101.3390) for the prime, alternating genus and flyping results and the two possible orientations at a flype.

First use only single crossings. A flype carries the labelled interlacements. Indeed it works with either sign at the moving crossing, because either direction of a half-turn ends in the same position, and with arbitrary crossing choices in either tangle. It carries the writhe sign of every crossing. By transfer §2 on individual crossing variables, the mixed difference of \([u^2]V(e^u)\) in two signs is \(-3\) for an interlacing pair and zero otherwise. Thus the labelled graph, its connectedness in each piece and the equal-column partner property persist at every step. Even without any decoration argument this gives at most \(k!\) realizations of a type in this family, pooled over all \(H\) residues.

**Parallel pivots.** Put a proposed pivot \(i\) at the join of the flyped tangle \(P\) and the other tangle \(Q\). Suppose its two strands both run toward \(P\), reversing the entire piece for this argument if necessary. Each tangle must have two through arcs, since both ends on one side enter and both on the other leave. The cyclic word is
\[
                    i\,A\,B\,i\,C\,E ,
\]
where \(A,C\) are the two passages through \(P\) and \(B,E\) the two through \(Q\). Every other crossing belongs entirely to one tangle. A noninterlacing twin of \(i\) has both occurrences between the same successive visits to \(i\), hence in just one of the four intervals. Suppose it lies in \(A\) or \(C\). A crossing between \(B\) and \(E\) would meet \(i\) and miss the twin. Thus there is none. Self-crossings within \(B\) or within \(E\) would then form a union of interlacement components disjoint from \(i\). Connectedness excludes these too. Consequently \(Q\) is crossingless. A twin in \(B\) or \(E\) gives the symmetric conclusion for \(P\).

Thus no parallel pivot is needed with crossings on both sides. For clarity, a flype across an empty through tangle is planar displacement. If the *other* side is empty, turn the whole piece through \(\pi\) about the flype axis in three-space. This gives exactly the required turn on \(P\) and interchanges the two parallel arrows at either end, preserving the flow there. In the complementary disk of \(P\) only the pivot with four crossing-free legs remains. Before and after shifting its location those legs form the same four-pronged star up to disk isotopy fixing the boundary. The sign determines the overpass for the given oriented legs. Any antiparallel decoration at the pivot travels with its small disk, since the opposed-flow pair of sides is determined by the arrows and the turn preserves writhe signs. This accounts also for such degenerate flypes if included in the sequence.

**Antiparallel pivots.** Now replace each crossing independently by an arbitrary signed odd antiparallel twist string. At a nondegenerate flype the pivot string runs along the flype axis by the preceding paragraph. Pass its \(|a|\) crossings successively across the intervening tangle, where \(a\) is its assigned odd integer. At each move the pair at the relevant end is still antiparallel. A half-turn exchanges the two heights in the projection and reverses over and under together, preserving oriented writhe. Reversing the twist sign reverses the direction of rotation. The net turn is an odd multiple of \(\pi\), so its final position including every internal decoration agrees with that for the original flype. The other tangle stays put. Applying this to each flype proves transport of all assigned odd integers simultaneously. At the two endpoint diagrams, a decorated string along a strip simply adds its signed crossings to that strip, allowing cancellation.

Let \(\Gamma\le S_k\) preserve the class parities and the oriented knot \(K(X)\) for every admissible-parity \(X\). For each type choose a reference realization and one matching to it from each realization. Record the orientation agreement or reversal on each reference piece, in at most \(2^k\) ways. Compare any two matchings with the same record by composing one with the inverse of the other. This transports each oriented piece to an oriented piece, even if the individual flyping sequences had reversed some orientations. Reversal of a whole piece preserves both crossing signs and the antiparallel direction.

The comparison maps classes bijectively, preserving sizes and hence parities. Given any \(X\), assign odd signed integers on the source labels with sums \(X_i\). This is possible since the number of labels in the class has parity \(X_i\bmod2\). Transport and the signed-total result give \(K(X)=K(\sigma X)\) for every \(X\), with \(\sigma\) the comparison permutation. The equality holds also when the decorated pieces become composite or trivial, by commutativity of oriented connected sum. Thus \(\sigma\in\Gamma\). Within a fixed orientation record each class permutation relative to one chosen realization determines all lengths uniquely. Consequently
\[
                     D\ge \frac{H(L/(4k))^k}{2^k|\Gamma|}.
\]
This proof requires no assertion that a particular isotopy realizing a specified oriented equivalence is generated by flypes.

## Counting the numerator for \(h\ge g/2\)

Fix a residue \(a\), \(0\le a_i<p\), and write \(X=a+pZ\). Then \(\|Z\|_1\le L+k\). The signed representative strip values are \(a_i-c_i+pZ_i\). At each order \(j\), transfer §2 gives a polynomial of degree at most \(j\) with degree-\(j\) part
\[
 p^j [u^j]\sum_{T\subseteq[k]}(-2)^{\nu(A_T)}
 \prod_{i\in T}\frac{e^{uZ_i}-1}{2}\prod_{i\notin T}e^{uZ_i}.
\]
Here \(\nu\) denotes binary nullity. Indeed the only variable factors in the strip projectors are exponentials. To get degree \(j\) at order \(j\), freeze the remaining factors at \(u=0\). A turnback on each selected crossing gives an oriented smoothing with \(1+\nu(A_T)\) components by the same jump labelling restricted to \(T\), evaluated at \(t=1\). In the top part the fixed strips and all translations drop out. This verifies that the quotient symbol has exactly the inputs needed in transfer §§3–5. The nonzero scalar \(p^j\) is divided out over the rationals.

For completeness, the decisive checks on that interpolation argument are as follows.

* Choose \(2h\) independent columns. At one level of the recursive bisection of their visits there are at least \(2h/\lceil\log_2(4h)\rceil\) chords split for the first time. Within each interval, order left endpoints and color by the length of a longest increasing subsequence of right endpoints ending there. Each color is independent and the number of colors is at most the largest clique size. Intervals at this level reuse the colors. The resulting clique or independent set has size at least \(d\).
* On \(d-1\) independent noninterlacing columns with variables \(x\), the neighboring linear forms \(L_i(x)\) of the other variables \(y_i\) span the dual by a nonzero binary minor. Set \(w_a=L_a(x)\) for a basis chosen first. At order \(j+1\), the highest part under total degree then \(x\)-degree is proportional to \(\sum y_i L_i^j\). Indeed the first derivative of the symbol in \(y_i\) at \(y=0\), divided by \(u\), is \(3(1-e^{uL_i})/4\) because a nonempty star has rank two. Using the coefficients of \(z\prod_{b<a}(z-w_b)\) to combine the normalized equations cancels terms with \(i<a\). Ordering the \(y\)'s first and then \(w_{d-1},\ldots,w_1\) lexicographically gives leading monomials \(y_a w_a^a\) on disjoint pairs.
* For \(d\) mutually interlacing columns, the nullity of a clique is its size modulo two. With other variables set to zero the symbol is \(3/2\) times the product of \((1+e^{ux_i})/2\) minus \(1/2\) times the product of \((3e^{ux_i}-1)/2\). At order \(j\ge2\) the logarithm has coefficient \((3\kappa_j(1/2)-\kappa_j(3/2))/(2j!)\) on the power sum \(P_j\), with remaining terms in earlier power sums. Here \(\kappa_j(b)=j![z^j]\log(1+b(e^z-1))\). At \(j=2\) the coefficient is nonzero by direct evaluation. At \(j\ge3\) the \(\tanh\) derivative recursion in transfer §4 gives \(|\kappa_j(1/2)|\le(j-1)!/2^j\), whereas the two terms of indices \(j-1,j\) at \(b=-1/2\) alone give \(|\kappa_j(3/2)|=|\kappa_j(-1/2)|\ge(1+j)(j-1)!/2^j\). Thus in the ideal of the highest parts each \(P_j\) reduces to a multiple of \(P_1^j\). Newton's identities and the monic polynomial with roots \(x_i\) then give the leading powers \(x_i^d\), \(i=2,\ldots,d\), in coordinates \(x_d,\ldots,x_2,P_1\). Lifting homogeneous degree-\(d\) combinations of the highest parts keeps these leading powers since every added term is lower in total or chosen degree. The jet determines the log jet since \(V(1)=1\) and \(V'(1)=0\).
* On any subset of the integer ball of radius \(R=\lfloor L\rfloor+k\), functions are represented in degree \(2R\). For a point \(v\), multiply all \(Z_i-m\) with \(|m|\le |v_i|\), \(m\ne v_i\). This vanishes at every other point of no larger norm, proving triangular interpolation. Reducing by the leading terms above fixes \(d-1\) exponents in at most \(d^d\) choices, since avoiding \(y_a w_a^a\) requires zero \(y_a\)-exponent or \(w_a\)-exponent below \(a\). Thus for \(s=k-d+1\) there are at most
\[
                d^d\binom{2R+s}{s}\le e^{O(g)}(L/k)^s
\]
  solutions per residue. Here \(k\ge2h\ge g\), \(s\asymp k\), and \(d\log k=O(g)\).

Let \(\mathcal S\) consist of all parity-compatible vectors of norm at most \(N\) in the \(H\) residues with the prescribed jet. This entire set is \(\Gamma\)-invariant. Each orbit gives one knot type and different orbits may coincide as types. The orbit count therefore bounds the desired contribution from above.

We may suppose \(L\ge g^{20}\), since otherwise \((d-1)\log L=O(g)\) and the asserted result follows from probability at most one. Write \(j=k-\#\text{cycles}(\sigma)\). There are at most \(k^{2j}\) such permutations by a factorization into \(j\) transpositions. For \(j<d-1\) use the interpolation estimate for each permutation. For \(j\ge d-1\), fixed coordinates coincide around every cycle, leaving \(m=k-j\) variables. Incompatible residues give zero solutions. With compatible residues use one coordinate per cycle and ignore the multiplicities in the norm. The resulting count is bounded by
\[
            H2^m\binom{\lfloor L\rfloor+2m}{m}
            \le H e^{O(g)}(L/k)^m ,
\]
using \((k/m)^m\le e^k\). Starting at \(j=d-1\), the sum of these upper bounds multiplied by \(k^{2j}\) has ratio \(k^3/L\le1/2\) after taking a common exponential constant. The initial factor \(k^{2(d-1)}\) and the analogous small-\(j\) sum cost \(e^{O(g)}\). Burnside therefore bounds the number of orbits by
\[
                       H e^{O(g)}(L/k)^s /|\Gamma|.
\]
Dividing by the alternating lower count cancels both \(H\) and \(|\Gamma|\), giving \(e^{O(g)} L^{1-d}\) since \(k^{d-1}=e^{O(g)}\).

## Smaller genera and the scope of conditioning

For \(h<g/2\) use \(H(3L)^k\) as the numerator bound by counting each coordinate separately. This includes the empty model \(h=k=0\), \(H=1\) if the unknot is allowed. Append \(\ell=g-h\) standard trefoil shadows by connected sum. Each trefoil has word \(abcabc\), three distinct nonzero columns and rank two. At each new crossing choose the residue of its signed value from a fixed descending signing, then realize that residue with the alternating sign and a positive odd length as before. Use sum arcs outside the twist disks. One can match the over-to-under or under-to-over order at each splice since each trefoil has exterior arcs of both kinds and odd extensions preserve their endpoint data. Each new summand can be returned to a descending unknot by allowed moves and cancellations away from the sum arcs. Thus the combined type belongs to the filter. This uses no closure of \(\mathcal F\) under connected sum.

There are \(k'=k+3\ell\le6g\) classes in the disjoint union. Use \(k'\) in the length budget and the elementary factorial multiplicity for the combined diagrams. They give \(D\ge H(L/(4k'))^{k'}/k'!\). Dividing gives at most
\[
             e^{O(g)}g^{12g}L^{-3\ell}\le e^{O(g)}L^{1-d}
\]
for \(L\ge g^{20}\), since \(3\ell>3g/2\) and \(d=o(g)\). This version avoids any reliance on a maximal generator. The proposed larger generator also exists by [Stoimenow, Theorem 7.1](https://stoimenov.net/stoimeno/homepage/papers/3angwsv6.pdf) for \((1,1-2\ell)\) with \(\ell\ge2\). Summing the numerator bounds relative to the *same* \(D\) over \(e^{O(g)}\) models and all genera completes the proof.

At \(t^p=1,\ t\ne-1\), the antiparallel projector denominators are nonzero and the eigenvalues \(1,-t\) have \(p\)th powers one. Thus these evaluations are invariant under the moves. The difference of the integral Laurent polynomials is divisible by \((t^p-1)/(t+1)\) by clearing negative powers and dividing by a monic polynomial with those distinct roots. Evaluating the divisor at \(-1\) gives \(-p\), proving the congruence there. This covers joint tests and arbitrary unions of move classes.

At \(d=d_g\), if \(g\to\infty\) and \(g\log g=o(\log^2 L)\), the estimate is smaller than every fixed inverse power of \(L\). If \(p\le N^{1-\delta}\) for fixed \(\delta>0\), it beats every fixed inverse power of \(N\) under \(g\log g=o(\log^2 N)\). The conclusion concerns the bounded diagram-genus exhaustion. It supplies no upper estimate on the unrestricted short-interval unit ratio in [target.md](target.md), so prime finiteness and Jones detection remain open.
