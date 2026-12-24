# Verification of recognition and repeated mirror sums

I checked [recognition](recognition.md) and [outlook](outlook.md) against Detection_4 at `dcdfcce1e3889396c889ecd871b7abbe9cff4740`, especially 02-filling.tex, 02b-primefamilies.tex and 09-tangles.tex. I take the long-filling theorem as an inherited input for recognition. The mirror argument is independent of that theorem. The original question asks whether **every** classical knot in \(S^3\) with ordinary normalized \(V=1\) is \(U\). Write \(D_1\) for the exclusion of units with unknotting number one.

**Verdict.** Both main arguments pass. The mirror family can be taken to consist of chiral prime ribbon knots of Alexander polynomial one. Repetition forces linearly many hyperbolic pieces in their branched covers and linearly growing bridge number. Everything below about the existence of this family assumes failure of \(D_1\).

## Recognition

For clarity, in a crossing ball we may rotate the picture to make the *complementary pairing* the two rows. The diagonal pairing is impossible since it would close to two components. In these coordinates the two leads entering the vertical twist box from one row point opposite ways. With the unknot-producing sign already attached to the top pair in the exterior, the resulting tangle \(Y\) has denominator closure \(D(Y)=U\). The original unit is a filling of \(Y\) by two half twists. The actual strands still pair within rows.

The two-dimensional identity follows also by writing the normalized bracket as \(xH+yI\), where \(I\) pairs columns. The vertical closure gives \(x+\delta y=1\). The normalized full twist fixes the cap channel \(H/\delta\) and acts by a nonconstant monomial on its complement. Since the other closure gives the same value, the constant channel alone gives one, hence \(x+y/\delta=1\). Thus \(x=1,y=0\). Conversely a monomial times \(H\) gives units at every integer half twist by the cap comparison. Two different unknot closures among these slopes force rationality by [Kotelskiy et al., Theorem 1.2](https://arxiv.org/pdf/2109.14049#page=2). In that case the determinant-one knot fillings are all unknots. This proves the asserted equivalence with the planner's tight condition. In particular a failure at either half twist implies failure at every nonzero integer count.

For the implication from \(D_1\) to arbitrary marked trivial systems, the absolute bracket at \(A=1\) does recover the initial pairing. Each rim disk meets the original unknot twice with opposite signs since the two endpoints are joined in the interior. Every full-grid neighbor is obtained by at most one switch, so \(D_1\) propagates unknottedness on the entire connected grid. In §2 the surviving block sums are on disjoint nonempty supports and independent, hence can all be long. The contradiction forces complete deletion. Reversing a merger gives a zero-framed parallel along an annulus missing the remainder. Reversing a split deletion gives a split subunlink. These statements use that reduction here only deletes components from the initial unlink of rims. This supplies the simultaneous disk hypothesis of [the disk review](disk-review.md).

With every patch marked the innermost circle separates whole pairs after the collar adjustment. A disk on the exterior side would partition the single cycle obtained by collapsing each pair of endpoints to a vertex. Thus the split lies inside regardless of the knotting of the exterior arcs. The injective juxtaposition argument gives signed monomials on the two smaller balls. The complement of each smaller ball in the original unknot really is a system of arcs since a separate closed component contradicts connectedness. Induction and gluing are valid with these markings. The one-arc base follows by cutting a spanning disk along the two-point sphere. This also verifies the scalar braid consequence, by a closure through the inverse followed by a braid closing to \(U\). The implication to general detection still lacks an unknot closure for the tangle cut from an arbitrary unit.

## Repeated pairs and the surgery slope

Let \(\bar Y\) be the left-right mirror preserving crossing heights. For \(k\ge1\) take the horizontal sum \(W_k=(Y+\bar Y)+\cdots+(Y+\bar Y)\) of \(k\) pairs. Let \(J_{k,n}\) close the two outside columns with a single symmetric vertical braid of \(2n\) signed crossings. At zero each gap gives an ordinary connected sum sphere. Thus \(J_{k,0}=U\). Each summand has bracket a monomial times \(H\), so \(V_{J_{k,n}}=1\) by substitution, the value and derivative at one, and the row pairing. One switch suffices when \(|n|=1\).

The right half of the word is precisely the reflection of its left half, including for odd \(k\). Draw the final braid on the symmetry axis by routing the two outside closing arcs symmetrically into the box above the row. Off the crossings of the box the diagram meets the axis transversely at the two middle gap strands. This is a symmetric union with one twist region. Its partial knot is the denominator closure of the left \(k\) letters, hence \(U\). In particular these knots are ribbon, as recalled in [Köse, pp. 2–5](https://arxiv.org/pdf/2111.08765#page=2). Reflection gives the mirror at index \(-n\). Coherent smoothing at the extra turn in \(n\to n+1\) caps the remaining antiparallel braid into curls, leaving a fixed oriented link for all \(n\). Thus \(\nabla_{J_{k,n}}\) is affine in \(n\) by Conway skein, even in \(n\) by mirroring, and one at zero. This proves \(\Delta_{J_{k,n}}=1\) and checks the proposed Alexander argument directly.

Let \(E(X)=\Sigma_2(B^3,Y)\), where \(X\) is the core of the filling solid torus in the cover of \(D(Y)=U\). The involution on the filling solid torus can be written as \((z,w)\mapsto(\bar z,\bar w)\) on \(D^2\times S^1\). Its invariant core has two fixed points and reversed orientation. This gives a strong inversion of \(X\). The knot \(X\) is nontrivial, since a solid torus exterior would give a genus-one splitting of a homology sphere at the known nontrivial unit filling, forcing \(S^3\) and then the unknot by the [branched-cover Smith theorem](https://arxiv.org/pdf/2002.00564#page=29).

Each horizontal concatenation glues two balls along a disk with two branch points. This lifts to gluing knot exteriors along annuli whose cores have the column slope, namely the meridian on each side. This is the usual connected sum construction on exteriors. Indeed in the meridional filling the separating annulus caps by two meridian disks to a sphere meeting the core twice. Cutting and closing the two arcs gives the two original meridional fillings with their cores. The two lifts of a gluing map differ by the deck involution, which extends, and each summand is invertible, so orientation choices on summands do not matter. Consequently
\[
 \Sigma_2(B^3,W_k)=E(Z_k),\qquad Z_k=\mathop{\#}_{j=1}^k(X\#-X)
\]
where \(-X\) denotes the reverse mirror. Compare [Köse, §2 and Lemma 3.3](https://arxiv.org/pdf/2111.08765#page=5) for the same surgery construction on a symmetric union.

Here the framing can be checked without a longitude convention in a tangle drawing. The column slope is \(\mu\). A half twist lifts to a Dehn twist along a distance-one slope \(a\mu+\lambda\), choosing its orientation using the preferred longitude of \(Z_k\). Thus \(2n\) half twists fill along \(\mu+\epsilon 2n(a\mu+\lambda)\) for a fixed hand \(\epsilon=\pm1\). The order of first homology is \(|1+\epsilon 2na|\), which equals one at **both** \(n=1\) and \(n=-1\) by the Jones determinant. Hence \(a=0\). For \(n\ne0\) we have
\[
 \Sigma_2(J_{k,n})\cong S^3_{\epsilon/(2n)}(Z_k).
\]
This verifies in particular the proposed half-integral surgery at a single full twist.

## Counting tori and distinguishing parameters

Factor \(X=Q_1\#\cdots\# Q_r\) into nontrivial prime knots, with multiplicity. Let \(v_i\) and \(h_i\) be the counts of all JSJ pieces and of hyperbolic pieces respectively in \(E(Q_i)\). Then for each \(n\ne0\),
\[
 \#\{\text{JSJ tori of }\Sigma_2(J_{k,n})\}=2k\sum_i v_i,\qquad
 \#\{\text{hyperbolic pieces}\}=2k\sum_i h_i .
\]

Indeed the composite \(Z_k\) has \(d=2kr\) prime factors. Its composing space is a product of a circle with a disk with \(d\) holes, with meridional fibers. The surgery fills the outside component at distance \(2|n|\ge2\) from the fiber. It gives a Seifert piece over a sphere with \(d\) holes and one cone of order \(2|n|\), irreducible with incompressible boundary even when \(d=2\). The attached prime exteriors have hyperbolic, cable or torus-knot outermost pieces. In the two Seifert cases the fiber is integral and transverse to the attaching meridian. No adjacent Seifert fibrations merge. This uses [Sorya, Theorem 3.1, §3 and Remark 8.2](https://arxiv.org/pdf/2307.00739#page=6), including the composing-space case at denominator two. **Expand into prime factors first** since if \(X\) is composite its own composing space would merge with the outside one. The JSJ tree now has one central vertex and the specified attached trees, proving the counts. The cover is irreducible and toroidal, hence the branch knot is nontrivial and prime by connected sums and the Smith theorem. Thus \(u(J_{k,\pm1})=1\).

The torus count recovers \(k\) for fixed \(Y\). For fixed \(k\), [Tao's theorem on connected sums](https://arxiv.org/abs/1909.05048) distinguishes all the different signed surgery slopes by oriented covers. Even the mirror pair is distinct as knot types since ambient isotopy preserves the orientation of the cover. In particular all these knots are chiral, also a consequence of [Köse, Theorem A](https://arxiv.org/pdf/2111.08765#page=3). If \(Y\) has a diagram with \(c\) crossings then \(J_{k,n}\) costs at most \(2kc+2|n|\), giving quadratically many distinct prime ribbon units of Alexander polynomial one through cost \(N\), and linearly many with \(u=1\) by restricting to \(n=1\). There is no fixed diagram-genus assertion as \(k\) grows.

## A further obstruction on the strongly invertible knot

Use symmetric Alexander normalization with value one at one. The signature of \(J_{1,1}\) is zero since it is ribbon. Its Jones polynomial is one. Therefore its cover has Casson invariant zero by [Mullins' formula as stated in Garoufalidis, Theorem 1](https://arxiv.org/pdf/math/9811021#page=2). By the [Casson surgery formula, Lidman–Sivek (2.1)](https://arxiv.org/pdf/1507.04705#page=4),
\[
 0=\lambda\big(S^3_{\epsilon/2}(X\#-X)\big)
   =\epsilon\,\Delta_{X\#-X}''(1)=2\epsilon\,\Delta_X''(1).
\]
This constrains \(X\) itself. In particular \(E(X)\) must contain at least one hyperbolic JSJ piece. Otherwise the knot-exterior classification above builds \(X\) from torus knots by cabling and connected sum. The invariant \(a_2=\Delta''(1)/2\) adds under connected sum and satisfies
\[
 a_2(C_{p,q}(K))=\frac{(p^2-1)(q^2-1)}{24}+p^2a_2(K)
\]
with \(p\) the winding number. This follows by expanding the [torus formula](https://arxiv.org/pdf/math/0310216#page=5) at \(t=e^x\) and using the [cable formula](https://arxiv.org/pdf/math/0310216#page=11). It is strictly positive for every nontrivial knot built that way, including mirrors. Thus \(\sum_i h_i\ge1\).

Finally [Scharlemann–Schultens](https://arxiv.org/abs/math/9802101) bound the number of non-Seifert JSJ pieces of a closed orientable irreducible 3-manifold strictly below its Heegaard genus. A bridge sphere of bridge number \(b\) lifts to a genus \(b-1\) splitting, since each ball with \(b\) trivial arcs lifts to a handlebody of that genus. Hence
\[
 b(J_{k,n})\ \ge\ 2k\sum_i h_i+2\ \ge\ 2k+2 .
\]
At \(n=1\) this gives arbitrarily high bridge number while keeping unknotting number one.

The implication back to failure of \(D_1\) is immediate from any claimed example with \(u=1\). This equivalence excludes graph-knot exteriors as possible covering exteriors of a witness \(Y\). It does not exclude the case with hyperbolic pieces and supplies no general reduction from an arbitrary unit to a unit of unknotting number one.
