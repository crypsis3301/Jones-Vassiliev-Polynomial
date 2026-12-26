# Distribution and valuation review

I checked the [target](target.md) at the supplied revision `9886e08473f894aaa4a4941c458e15037a510631`, the [distribution proposal](distribution.md), [tree proof](explore.md), [anchor proof](tether.md) and [paper I](../prime-jones-distribution/prime-jones-distribution.tex). The digest of I matches the target. I reconstructed the insertion and recovery, then consulted the complementary [tree review](treecheck.md) for its finite-chain formulation. The argument below uses the anchor bound of [tether.md](tether.md) and does not require the alternative triple theorem.

**Verdict.** The all-genus conclusion, the prime-power upgrade and the exponential lower bound hold. One can use five slots in the tree estimate and sum the branching costs over depth. These improvements yield a growing threshold. Write \(\log^{(j)}\) and \(\exp^{(j)}\) for iterates, \(P_N=P_N(S)\), and
\[
 B_N(m,h)=\#\{K\in\mathcal P(S):c(K)\le N,\ v_m(V_K(-2))<h\}.
\]
For every fixed \(S\) there are infinitely many primes \(m>3\) for which, for every fixed \(0\le\delta<1/5\),
\[
 \frac1X\sum_{N\le X}\frac{B_N(m,\lceil(\log^{(3)}X)^\delta\rceil)}{P_N}
       =O_{S,m,\delta}\big(1/\log^{(4)}X\big).
\]
The convention is \(0/0=0\). Taking any positive \(\delta\) gives the same bound for each fixed \(h\). Each true Jones unit has valuation zero. Even \(B_N(m,1)\) grows at least exponentially for each such \(m\). No pointwise density, finiteness of units or detection claim follows. The estimates are counts of oriented prime types by minimum crossing number and do not control reduced mod-two Khovanov rank.

## Insertion and recovery

Fix markers of I, Lemma 7 with \(t_*=-2\) over \(\mathbb F_m\), cost \(C\). For \(S=\varnothing\) one can take \(m=11\). Work with one simultaneous family of displaced crossing arcs and face diagonals in a minimum diagram for each input, as in I, Proposition 6. Use only subsets of admissible arcs and count them up to a single equivalence of the oriented pair. A size-\(k\) class contributes one chosen placement, even if several subsets represent it. Call the number \(d_k\).

The proof of I, Proposition 8 uses nonperipherality only to exclude a deleted tether ball inside a trivial one-string ball. Admissibility gives the same exclusion. For clarity, a two-point sphere in the interior of the remaining orbifold is disjoint from every deleted closed ball. Primeness gives a trivial side and every deleted ball is entirely on one side. A deleted ball on the trivial side would put the whole corresponding tether in its interior. A sphere disjoint from the branch locus has a side missing the whole knot, hence all deleted balls. The remaining orbifold is irreducible, with the manifold cover ruling out bad suborbifolds.

The rest of the proof through the intrinsic splitting does not use \(V_K(t_*)\ne0\). The branched double cover of the common exterior is irreducible by [Boileau–Maillot–Porti, Theorem 3.23 and its remark](https://mat.uab.cat/~porti/main.pdf#page=63). A compressible torus boundary would give a solid torus. Either this or a torus product would make the original branched cover a genus-one integral homology sphere, hence \(S^3\), which the Smith theorem excludes. Injective gluing gives a prime output. On each new cover the homology map kills exactly the meridian of the old rational filling and is onto, so simultaneous Mayer–Vietoris preserves the determinant. Pairings preserve the orientation of all unchanged strings. At the complex test \(-1\), determinant one implies \(V(-1)=1\) by the congruence mod four in I.

In particular the choice of fiber slope at each seam depends only on its old adjacent piece. I uses [Boileau–Maillot–Porti, Corollary 3.20, Proposition 2.16 and Theorem 3.3](https://mat.uab.cat/~porti/main.pdf) for injection, verticality and uniqueness. The exceptional possibilities for the adjacent cover are excluded before making the choices. A product would descend to a product by the involution argument of I. A Seifert fibration of a merged piece would have to cut vertically on all omitted lifted tori, since the integral homology sphere excludes a horizontal separating torus by intersection with a regular fiber. This forces equality of the two slopes on the omitted seam. The two choices on each inserted side suffice to avoid that equality at all seams independently. This reasoning also applies to parallel copies, and to independent colors of markers sharing the same specifications.

### The valuation counts disjoint balls

In an oriented knot, call a ball eligible if the pair of ball and unoriented strings is orientation-preservingly homeomorphic, without boundary marking, to either marker. Put \(v=v_m(V_K(-2))\), which is a finite nonnegative integer since \(V_K(-2)\equiv V_K(1)=1\bmod 3\) in \(\mathbb Z[1/2]\).

If \(r\ge1\) such balls have disjoint interiors, then \(v\ge r\). Shrink them in product collars of the four transverse ends to make even the boundaries disjoint. In any planar chart for such a ball, both crossingless closures have zero bracket at the chosen bracket parameter \(a\) over a finite extension \(E=\mathbb F_m(a)\), \(a^{-4}=-2\). Indeed the model with zero relative bracket kills every exterior attachment. A change of marking can be moved to the exterior attachment, and framing changes are units. The pairing of the two matching diagrams has determinant \(1-d^2\) up to sign, a unit since \(d^2=-1/2\bmod m\). Hence both relative coefficients vanish in the chosen chart. This argument avoids any need to realize specific marker charts simultaneously.

Use the ring
\[
 A=(\mathbb Z/m^r)[x]/(F),
\]
where \(F\) is a monic lift of the minimal polynomial of \(a\). The residue ring \(A/mA\) is \(E\), the ideal \(mA\) is nilpotent, and freeness gives an injection of the base ring. Lift \(a\) to \(u\in A\) with \(u^4=-1/2\) by Newton iteration. The derivative \(4a^3\) is a unit, and each iteration squares the error ideal. In this single ring both coefficients of each of the \(r\) balls lie in \(mA\). Simultaneous bracket expansion multiplies one coefficient from each ball in every term. No denominator from gluing is needed. Every resolved diagram is a nonempty closed link whose bracket multiplies that product, so the total lies in \(m^rA=0\). Writhe normalization is a unit. Base-ring injectivity proves the valuation assertion.

### Multiplicity at fixed size

Fix a representative of the oriented output and a representative of its minimal toric splitting. Count all terminal pieces with exactly one boundary, a pillow, that are eligible balls. For any one preimage, isotopy uniqueness transports all \(k\) inserted balls to \(k\) of these pieces. Every other eligible piece has interior disjoint from the inserted balls. Undoing the insertions leaves a shrunken copy of every other eligible piece unchanged in the input. This includes the two opposite sides of a single pillow when there are just two pieces. Thus on outputs admitting a preimage with \(v<h\) there are at most \(k+h-1\) eligible pieces.

Choose one transported subset per preimage. If two preimages give the same subset, the induced comparison preserves all the chosen balls as a system. It lifts to their branched covers by uniqueness of the meridian character and carries their homology kernels to one another. These kernels specify the rational meridians. The affine meridian-preserving extensions of I, Proposition 8 carry the solid-torus cores to one another, and hence carry the projected connecting arcs to one another. They can be made independently inside the selected balls. The exterior string orientations fix the orientation on the restored knot. Consequently the inputs and their whole systems are equivalent. This proves
\[
 \sum_{\substack{K\in\mathcal P(S),\ c(K)\le N\\v_m(V_K(-2))<h}} d_k(K)
       \ \le\ {k+h-1\choose k} P_{N+Ck},\qquad k\ge1. \tag{1}
\]
A subset with no valid restoration only overcounts. There is no need for a canonical choice of transport or an injection between different sizes.

### Exponential growth

For any fixed list \(S'\), including the empty list, use the general construction of I, §5. Fix \(D,q,m\) and two distinct sufficiently large positive solutions \(\ell_i\) of \(p_i=\ell_i q^2+q+1\equiv0\bmod\operatorname{lcm}(D,\operatorname{ord}_m(2))\). There are infinitely many since \(q\) is invertible modulo this modulus. Each color has both boundary twists available. Color is intrinsic since the double cover group modulo its center is \(C_{p_i}*C_q\), with maximum finite element order \(p_i>q\). Let \(C'\) be the maximum of the two costs \(p_i+2q+\ell_i+q^2+D\).

Use a seed of I, Lemma 9 for \(S'\) with the fresh value one. Place \(k\) parallel copies of one nonperipheral site in a minimum diagram and color them, in order on one of its short oriented strands, by a binary word. There can be no extra eligible balls of either color by the valuation argument with \(r=1\). The output therefore recovers the colored tether system. On the restored oriented knot the cyclic list of \(2k\) endpoint colors contains the word as a consecutive block of length \(k\). Thus at most \(2k\) words give any one oriented output, even if an equivalence exchanges the two short strands. It follows that
\[
 P_{c(K_0)+C'k}(S')\ge 2^k/(2k),\qquad
 \liminf_{N\to\infty}N^{-1}\log P_N(S')\ge(\log 2)/C'.
\]
Use the integer part of \((N-c(K_0))/C'\) for the second statement. These are upper bounds on the crossings of displayed outputs, so smaller minimum crossing numbers are harmless. Taking \(S'=S\cup\{-2\bmod m\}\) proves exponential growth even for \(B_N(m,1)\). This last application uses a fresh prime for \(S'\).

## Number of types meeting the two thresholds

Put \(D_l=\sum_{k=1}^l d_k\). The number \(b_l\) of ordered directed lists of length at most \(l\), allowing repetitions and including the empty list, satisfies
\[
 b_l\le 1+l(2l)^lD_l.
\]
One identifies an unordered support with a representative and then records the slot choices and signs.

The compactly supported calculation of [explore.md](explore.md) supplies a triangle centered over every piece, and for a composing piece a nonexact cyclic-order cocycle on the lifted diagram. In particular extension by zero from a lifted piece is injective by duality with its \(H_1\) inclusion, and restriction to the diagram is injective in degree two because the complement has contractible components. Projection to directions at a given lift has finite support on nondegenerate simplices modulo its stabilizer, since the finite hull of the labels of a simplex must contain that lift. The [finite-chain proof](treecheck.md) also handles repeated sides. For a centered triangle the three individual tether lengths determine the median position along any one side by the tree distance formula. This gives at most \(b_3\) depths. At a hyperbolic piece, adjoining one fixed path through it to a child's centered triple bounds children by six times the number of resulting four-slot types. At a composing piece with \(r\) children the determinant estimate is \(2r-2\le(s+1)3^s\), where \(s\) is the number of nonzero corrected residues up to sign on active turns.

### Five slots and a sum over depths

Here is a shorter choice of references for a composing piece \(V\). Use the notation for \(q,\psi,\epsilon\) in [explore.md](explore.md). For each active incident quotient label \(i\) choose one directed side of the diagram whose geodesic visits a lift of \(V\) and exits through \(i\). Such a side exists by activity and reversal. Define \(p_i\) by summing \(q\) over the visits above \(V\) up through the **first** such exit through \(i\) on that path. This exit need not itself be active. The primitive \(q\) was defined on all turns. The same telescoping calculation gives the transformation of this prefix as
\[
                      \epsilon p_i+\psi(i)-\psi(0).
\]
Indeed consecutive visits to \(V\) use the same exit and reentry label in the quotient tree.

For an active turn \(d\to e\) with labels \(i,j\) use the central directed triple, with this turn along the first side, followed by the two chosen individual directed references. An equivalence between two such lists at \(V\) takes the first median position to its counterpart by the distance formula. It therefore preserves \(V\) and carries \(i,j\) to the two target labels. It also carries each reference path to its counterpart up to deck translation, so the first exit over \(V\) through the indicated label goes to the corresponding first exit. This is why the two extra triples are unnecessary. In \(q(d,e)+p_i-p_j\) the errors cancel. Hence \(s\) is at most the number of these five-slot types. The correction is still a vertex coboundary on directions, so the determinant proof is unchanged.

At each occupied depth \(a\) take a vertex with the largest number \(u_a\) of children. If composing, record the \(s_a\) distinct nonzero residue classes there. If hyperbolic, record the number \(t_a\) of different four-slot types used to mark its children. Set irrelevant quantities to zero. A five-slot type determines the depth of the first triple's center. A four-slot type determines the depth of the child from its last triple. Thus
\[
       \sum_a s_a\le b_5,\qquad \sum_a t_a\le b_4,
       \qquad \#\{a\}\le b_3 .
\]
This only charges one maximizer per level, so comparison between different pieces at the same depth is unnecessary. Since \(\log\max(1,u_a)=O(1+s_a+t_a)\), the product of the maximum branch counts bounds every level size by \(\exp(O(b_5))\). In particular \(D_5\le M\) implies that the number of pieces is at most
\[
                   J=\lceil\exp(DM)\rceil
\]
for an absolute \(D\), chosen with \(J\ge5\) for \(M\ge2\).

### Presentation count

Suppose also \(D_J\le e^{J^2}\). I checked the anchor argument in [tether.md](tether.md) with the following dependencies in mind.

* Paths of the generators cover every JSJ edge orbit. Otherwise the translates of their union joining the outer planes would miss the edge orbit, whereas a far vertex group has an element outside the incident edge group. Choose one nonperipheral anchor per internal edge, omitting duplicates, and one if there is just one piece. The number \(s_0\) is at most \(\max(1,J-1)\).
* Pass to the subgroup acting trivially on the finite tree and positively on each cutting torus, of index at most \(J!\,2^{J-1}\). The two kernel lines in torus homology force the common sign. Correct the first anchor's left meridian error by inner conjugation to fix its entire path. Two incident lifts now fix the pure action on the root group by rigidity in the hyperbolic case or the three marked points in the Seifert base. The root is never composing, and no nonzero meridian power fixes a second incident lift. Thus all anchors have zero left error after the correction, and zero right error by reversing them.
* In a composing base the fixed turns link every boundary to the parent by tracing the anchored walks in the quotient tree. For a pure base map \(x_i\mapsto w_ix_iw_i^{-1}\) fixing \(x_0=x_1\cdots x_r\), the class-two commutator calculation gives \([w_i]_j=[w_j]_i\) for \(i\ne j\). Fixed turns between distinct boundaries force \([w_i]-[w_j]\) to lie in the span of their two boundary vectors. Along a rooted spanning tree these conditions leave only a common outer conjugation and powers of the individual boundary generators in abelianization. After removing these, each turn fixes a representative path up to the endpoint conjugators because the two boundary vectors are independent. Concatenating paths from the parent gives \(f(h_j)=h_jw_j^{-1}\), so induction puts every \(w_j\) in every lower central subgroup. Residual nilpotence yields trivial base action up to conjugacy. Two fixed lifts then kill the inner ambiguity and the boundary signs kill fiber corrections.
* The fixed vertex groups on the anchored paths generate the whole exterior group. A path between two occurrences of one quotient vertex projects to a closed walk in a tree. An immediate backtrack folds by the middle stabilizer, giving induction on its length. Thus all occurrences over any quotient vertex are equivalent under the generated group, and translates of the anchored subtree fill every star. This argument does not require one selected occurrence of each vertex to form a connected domain.

Consequently the number of based meridian double cosets of admissible letters is bounded by
\[
 s_0+J!\,2^{J-1}\,2^{s_0+1}(s_0+1)!\,D_J
            =\exp(O(J^2))
\]
as an upper estimate, by keeping the anchors and one further directed letter. Inadmissible letters have at most three other double cosets, since the trivial-ball retraction confines the path to a proper strand interval. The difference of its two basing displacements is also strictly between \(-1\) and \(1\), so the integral longitude exponent has absolute value at most one.

In the quotient by \(\mu^4=1\), each such double coset contributes at most sixteen group elements. Identify generators representing the same element by adding true equalities and eliminating duplicates. With \(A\le\exp(O(J^2))\) letters including \(\mu,\lambda\), each face has at most three letters interleaved with torus factors \(\lambda^a\mu^b\), \(|a|\le3,\ 0\le b\le3\). Thus length at most 21 suffices and the number of possible words is \(O(A^{21})\). Taking arbitrary subsets, allowing all alphabet sizes and the fixed peripheral and fourth-power relations, gives \(\exp^{(2)}(O(J^2))\) presentations.

The [Boileau–Porti hyperbolization statement, Corollary 5](https://arxiv.org/pdf/math/9805073#page=4) includes the isometric deck action at order four, so orbifold rigidity applies to hyperbolic knots. For prime satellites, [Takeuchi's theorem as stated by Fukuda–Ishikawa, Theorem 2.3 and Propositions 3.3–3.4](https://arxiv.org/pdf/2304.06276#page=4) gives recovery from this group. A companion torus cannot compress via a disk missing the knot, and a meridian disk meeting it once would present the knot as its companion with a local summand, contradicting primeness or essentiality. This checks sufficient largeness. Each class costs at most four orientations including ambient reversal. For torus knots, I, Proposition 6 gives \(4g-2\le6^{d_1}\), since the proof uses precisely these displaced arcs. With \(2g=(p-1)(q-1)\), at most \(\exp(O(M))\) pairs and orientations occur. Thus the number of prime types satisfying both thresholds is at most
\[
                         \exp^{(3)}(A_0 M)                         \tag{2}
\]
for an absolute \(A_0\). In particular a bound on every \(d_k\) leaves only finitely many types, by first bounding the tree and then using any common finite bound on \(D_J\) in the same proof. For each fixed \(z>0\), the weight \(W_z=\sum_{k\ge1}d_kz^k\) tends uniformly to infinity as \(c(K)\to\infty\).

**Order-three alternative.** I also checked the approach in the developing manuscript. Imposing \(\mu^3=1\) gives at most nine elements per double coset. The group \(\Gamma\) has abelianization \(\mathbb Z/3\) and commutator subgroup equal to the group of the threefold cyclic branched cover, since filling the lifted meridian uses precisely the normal closure of \(\mu^3\). The cover is irreducible by [Boileau–Paoluzzi, proof of Lemma 1(a)](https://arxiv.org/pdf/math/0702783#page=4). If its group were finite cyclic of order \(n>1\), the deck action would be a unit \(u\) preserving the linking pairing, so \(u^2=u^3=1\bmod n\). This forces \(u=1\), making the commutator subgroup central. A cyclic quotient by a central subgroup implies \(\Gamma\) abelian, a contradiction. Thus [Aschenbrenner–Friedl–Wilton, Theorem 2.2(1)](https://arxiv.org/pdf/1205.0202#page=21) applies away from the trivial group, which gives \(S^3\). For any one cover, [Boileau–Paoluzzi, Theorem 1(ii)](https://arxiv.org/pdf/math/0702783#page=2) leaves at most two knot types before the two orientation choices for each of sphere and knot. This yields (2) across all prime types simultaneously.

## Averaging and the growing threshold

Let \(P_N\le e^{\beta N}\) as in I, §2. For \(R>e^\beta\) the fraction of \(N\le X\) with \(P_N=0\) or \(P_{N+j}>R^jP_N\) for some \(j\ge1\) is bounded by
\[
                O_S(1/X)+\frac{\beta}{\log R-\beta}.
\]
The finite-\(X\) argument of I, Lemma 3 is uniform in \(R\). All witnessing intervals end by \(X/(1-\beta/\log R)\). Greedily select disjoint intervals from the left to cover their starts and telescope \(\log P\) on them. For all remaining \(N\), put \(z=(2hR^C)^{-1}\) for any positive integer \(h\). Summing (1) gives
\[
 \frac{1}{P_N}\sum_{\substack{K\in\mathcal P(S),\ c(K)\le N\\ v_m(V_K(-2))<h}} W_z(K)
      \le (1-1/(2h))^{-h}-1 \le 1 .                           \tag{3}
\]
The last bound is Bernoulli's inequality. For fixed \(h,R\), finiteness at any bounded weight and \(P_N\to\infty\) give a ratio tending to zero on these budgets. Taking \(R\to\infty\) proves mean zero. The original \(z=1/(2R^C)\) also works for fixed \(h\), with bound \(2^h-1\).

Quantitatively, set \(T=\log^{(3)} X\), \(M=\lfloor cT\rfloor\) with \(0<A_0c<1\), and \(J\) as above. The bound (2) is \(X^{o(1)}\) since \(\exp^{(2)}(A_0 M)=o(\log X)\). This is negligible compared with \(P_N\) for every \(N\ge\sqrt X\) by exponential growth. Take
\[
 h=\lceil T^\delta\rceil,\quad R=M^{\eta/C},
 \qquad 0\le\delta<1/5,\quad 0<\eta<1/5-\delta.
\]
If \(D_5>M\), then \(W_z>M z^5\gg M^{1-5(\delta+\eta)}\). If \(D_J>e^{J^2}\), then \(W_z>z^J e^{J^2}\ge e^{J^2/2}\) for large \(X\), since \(\log(1/z)=O(\log M)=o(J)\). Equation (3) bounds the fractions of both sets among all types through \(N\) when restricted to the numerator. The \(O(X^{-1/2})\) initial budgets, the negligible small family and the two large-weight fractions are absorbed by the exceptional budget estimate \(O_{S,m,\delta}(1/\log M)\). This proves the stated rate.

For arbitrary integer thresholds \(1\le h=o(T^{1/5})\), take \(Q=M^{1/5}/h\to\infty\) and \(R=Q^{1/(2C)}\). Then \(Mz^5=Q^{5/2}/32\), and the same proof gives an upper mean through \(X\) of order \(O_{S,m}(1/\log Q)\).

The initially proposed parameters work independently of the five-slot and depth refinements. With \(D_9\le M\), depth \(O(M)\) and maximum branching \(e^{O(M)}\), take \(J=\lceil e^{DM^2}\rceil\). The same count gives at most \(\exp^{(3)}(O(M^2))\) types under \(D_J\le e^{J^2}\). For \(M=T^{1/3}\) this is \(X^{o(1)}\). With \(R=M^{1/(20C)}\) and fixed \(h\), one has \(Mz^9\gg_h M^{11/20}\). Even \(h=\lfloor M^{1/18}\rfloor\) gives \(Mz^9\gg M^{1/20}\), with the same exceptional budget bound.

To obtain infinitely many primes, adjoin the previously used arguments \(-2\bmod m_i\) to \(S\) when constructing a new marker. Its fresh argument cannot repeat one of them since a closure of the marker restoring the unknot value at each old argument vanishes at its fresh one, as in I, Lemma 9. Apply this new marker on the original \(\mathcal P(S)\), where preservation of the extra old tests is harmless. The union bound handles any fixed finite selection of required powers. In particular the number of distinct prime factors of the numerator of \(V_K(-2)\) diverges in probability in the stated two-stage sampling.

## Extension to rational arguments

The same proof gives a version for each fixed rational \(t\ne0,\pm1\). First suppose \(|t|>1\), and put \(y=-t=a/b\) in lowest terms, \(b>0\). In \(\mathcal P(S)\), \(V_K(t)\ne0\) since some prime divides one of \(a+b,a-b\) of absolute value greater than one, avoids \(ab\), and reduces \(t\) to \(1\) or \(-1\), where \(V_K\) has value one.

Keep the common even twist period \(D\) of I. Choose a prime \(q\equiv1\bmod D\) greater than \(|a|+b+3\). For example replace \(D\) by a multiple \(D'\) containing all primes up to that bound and take a prime divisor of \(\Phi_{D'}(D')\) as in I. Set
\[
 B=a^2-ab+b^2,\quad F=B a^{q-1}-b^{q+1},\quad
 L=\left|\frac F{a-b}\right|.
\]
Here \(F>0\) since \(q\) is odd, \(|a|>b\) and \(B>b^2\). We have
\[
 \frac F{a-b}=a^q+b^2\sum_{j=0}^{q-2}a^{q-2-j}b^j .
\]
The quotient is prime to \(a-b\), since modulo any prime dividing \(a-b\) it equals \(q b^q\). Also \(F\) is prime to \(abB\), by coprimality and reduction of its defining expression. Every prime among \(2,3\) divides at least one of \(ab,a-b,B\). Fermat gives \(L\equiv |a|\bmod q\), neither zero nor one. Thus \(L\) has a prime divisor \(m>3\) with \(m\not\equiv1\bmod q\) and \(m\ne q\).

Now \(y^{-q}=y+y^{-1}-1\bmod m\) follows from \(F\equiv0\), and \(d^2=-(a-b)^2/(ab)\), \(d^2-1=-B/(ab)\) are nonzero modulo \(m\). Choose a sufficiently large positive \(\ell\) with \(p=\ell q^2+q+1\equiv0\bmod\operatorname{lcm}(D,\operatorname{ord}_m(y))\), possible because \(q\nmid m-1\) and \(q\nmid D\). This gives \(y^p=1\). Hence the two channel equations of I hold. None of the homology, twist reduction or recovery arguments changes. Lift the bracket parameter with fourth power \(t^{-1}\) in the valuation proof. Adjoining earlier \(t\bmod m_i\) again gives infinitely many primes. The exponential lower bound with \(t\bmod m\) appended is unchanged. For \(0<|t|<1\) apply the result to the reciprocal and mirror the knots, inverting the fixed list of tests as well. Mirroring preserves minimum crossing number, determinant and primeness, and replaces the Jones variable by its inverse.
