# Verification of rational connectivity and polynomial unrolling

I reviewed [unroll.md](unroll.md) against [the round target](target.md), [parallel.md](parallel.md), [curves.md](curves.md), and the cited papers. The supplied baseline for the Jones project is 1cef0bf04425265b9c0c4023190469d831350e9f. The KWZ numbering below is from [*On mutation invariance in Khovanov homology*, arXiv:2602.23442v1](https://arxiv.org/pdf/2602.23442).

**Verdict.** The connectivity claim passes. The parity restriction in KWZ Theorem 3.22 can be dropped for both the reduced Khovanov and reduced Bar-Natan multicurves over every field. The proof for connectivity requires only the horizontal shape of a rational component and the formal curve correspondence. For the more precise calculation of the polynomial module from the Khovanov multicurve I use the classification of Theorem 3.19. Section 5 gives the split-closure consequence and a prior route through Wang’s band theorem.

## 1. Statement and horizontal reduction

Let \(T\) be any classical pointed Conway tangle in a ball, with its two open strands and any number of extra circles. For every field \(k\), if a compact rational component of slope \(v\) and positive length occurs in \(\widetilde{\mathrm{Kh}}(T;k)\) or \(\widetilde{\mathrm{BN}}(T;k)\), then \(x(v)=x(T)\). In the latter case its local system may be arbitrary. This is a constraint on each component, with no assertion that a rational component occurs for every \(T\).

Apply [KWZ §§3.1–3.5](https://arxiv.org/pdf/2602.23442#page=13), in particular Corollary 3.7 and Definitions 3.11–3.15 and 3.21. A mapping class fixing the distinguished end takes \(v\) to slope zero. Its permutation of endpoints carries both matchings, so inequality of the two matchings persists. In the new coordinates use the crossingless horizontal filling \(Q_0\), with reduction point \(p\) on the arc incident to the distinguished end and \(q\) on the other filling arc. Two different perfect matchings of four points form one four-cycle. Thus a mismatch puts \(p,q\) on the same link component even in the presence of extra circles. Orient the link and use its induced tangle orientations. Changing orientations in the original diagram changes the normalizing grading shifts and leaves the ungraded cube unchanged.

## 2. The signed slide and the correct closure functor

Use the usual reduced **quotient** cube \(C\) at \(p\) with \(G=0\), so \(X_p=0\). Equivalently multiply by \(X_p\) to identify the quotient with the image convention up to shift. For \(J=(-1)^i\) in homological degree \(i\) and \(\epsilon=\pm1\), form the differential module
\[
  (C[t],\, d+\epsilon tJ X_q).
\]
Here \(t\) is central. The operator squares to zero since \(d\) commutes with the dot, \(Jd=-dJ\), and \(X_q^2=0\).

At opposite ports \(a,b\) on a strand of a crossing, let \(h\) be the reverse saddle from the 1-resolution to the 0-resolution, with the sign of that edge in the forward cube. Its square is zero. Terms from other crossings cancel in \(dh+hd\) by the sign rule on square faces, and the remaining saddle composite is \(X_a+X_b\) by neck cutting at \(G=0\), as in [KWZ Lemma 6.2](https://arxiv.org/pdf/2602.23442#page=33). Both ports lie on the connected saddle cobordism, giving \(hX_a=X_bh\). All operations descend to the quotient at the fixed point \(p\), which lies outside this crossing disk. Direct multiplication gives
\[
 (1-\epsilon tJh)(d+\epsilon tJX_a)
   =(d-\epsilon tJX_b)(1-\epsilon tJh).
\]
The linear coefficient equality is \(X_a-hd=dh-X_b\). The quadratic coefficients are \(hX_a\) and \(X_bh\). The inverse of the change of basis is \(1+\epsilon tJh\). Successive slides therefore alternate \(\epsilon\) and terminate at a zero dot if \(p,q\) lie on the same component. The resulting homology is free over \(k[t]\). This argument takes place on the closed cube and does not require that \(q\) stay in the filling during the slides.

Write \(\mathcal B\) for the KWZ algebra, \(A=\mathcal B/(G)\), and \(B,W\) for the black and white objects. By [KWZ Lemma 2.5, Definitions 2.6 and 2.9, Theorem 2.8, §§2.2–2.3](https://arxiv.org/pdf/2602.23442#page=5), \(G=S^2-D\), so in \(A\) one has \(D=S^2,\ S^3=0\). Let \(\Delta\) denote their complex Д of the tangle. Up to a grading shift, the closure cube after delooping is
\[
 E(\Delta)=\operatorname{Mor}_A(B,\Delta/G),\qquad
 X_q(f)=f\circ D_B.
\]
Indeed closing \(B\) produces a marked circle and an unmarked one, with reduced module \(R=k[X]/(X^2)\). Closing \(W\) gives just the marked circle, with module \(k\). Under \(1,D_B\leftrightarrow1,X\) and \(S\leftrightarrow1\) the two saddles act by \(1\mapsto1,\ X\mapsto0\) from \(R\) to \(k\) and \(1\mapsto X\) in reverse. The unmarked dot on \(B\) is multiplication by \(X\), and the dot on \(W\) closes onto the marked circle and acts by zero. These are all the algebra generators, and the filling dot commutes with delooping the interior circles. This proves a chain-level identification with the dot action, stronger than the vector-space gluing statement alone.

Postcomposition by any tangle morphism commutes with this precomposition. In particular degree-zero chain maps remain chain maps under the deformation. A degree \(-1\) homotopy \(u\) anticommutes with \(J\), so the added terms \(JXu+uJX\) cancel. Thus chain homotopy equivalences still induce equivalences. The distinction between \(\Delta\) and \(\Delta_1=\operatorname{Cone}(G\,1_\Delta)\) is essential. The former represents the Bar-Natan invariant and the latter the Khovanov invariant by [KWZ Notation 2.31](https://arxiv.org/pdf/2602.23442#page=11). Reducing the latter at \(G=0\) gives two shifts of \(\Delta/G\). On the odd shift both differential and \(J\) change sign under the usual cone convention, with the same homology. Overall signs or replacing \(t\) by \(-t\) do not change the ranks or elementary divisors used below.

## 3. A determinant proof covering arbitrary local systems

In either multicurve a horizontal rational summand has only black generators, by [KWZ Definition 3.12](https://arxiv.org/pdf/2602.23442#page=17). A local system puts invertible coefficient matrices on arrows as in Definition 2.24. After reduction and evaluation it is \(R^w\) for some \(w>0\), with differential \(XM\) for a strictly triangular scalar matrix \(M\) when ordered by homological degree. There are no identity arrows. Deformation maps the \(1\)-terms to the \(X\)-terms via \(M+\epsilon tJ\), and kills the latter. Its determinant is \(\pm t^w\), so the map is injective over \(k[t]\) with nonzero \(t\)-primary torsion cokernel. This works also when the local system changes the elementary divisors or two arrows join the same vertices.

Such a summand contradicts the freeness in §2 for a mismatched filling, either on \(\Delta\) or on \(\Delta_1\). A direct summand's torsion injects into the total homology. This proves §1, independently of the Khovanov classification and the transverse thinness result. At a knot gluing, after reflecting the first boundary into the second coordinate system, the open matchings must differ. Consequently a pair of rational components of equal slope cannot occur. Parallel special pairs remain possible.

## 4. Exact polynomial module for a Khovanov multicurve

Use the filling slope \(v\) in the tangle coordinates, so horizontalization makes the filling \(Q_0\). Put
\[
 N_T(v)=\sum_\gamma \ell_\gamma\,|\det(v,v_\gamma)|,
\]
using primitive integer slope vectors. Then, as ungraded \(k[t]\)-modules for any field,
\[
 H(C[t],d+tJX_q)\ \cong\
 k[t]^{N_T(v)}\ \oplus\
 \bigoplus_{\gamma\ \mathrm{rational},\ v_\gamma=v} k[t]/(t^{\ell_\gamma}).
\]
Here the components are counted with multiplicity in the rank-one representative of [KWZ Theorem 3.19](https://arxiv.org/pdf/2602.23442#page=19). That theorem with Definition 3.11 fixes the monodromy to **minus one** in every characteristic. It does not impose that restriction on Bar-Natan components.

* **Horizontal rational.** For the two rows \(a_j,b_j\) in Definition 3.12 use \(a'_1=a_1,\ a'_j=a_j-b_{j-1}\) for \(2\le j\le n\). The two end arrows reduce to \(-X,+X\), so the rows separate into paths of length \(n\) with differential \(X\) between adjacent terms. At \(n=1\) the arrows cancel directly. On each path the matrix from the \(1\)-terms to the \(X\)-terms has diagonal \(\pm t\) and adjacent subdiagonal 1. Its determinant is \(\pm t^n\) and its cokernel is cyclic by successive elimination. Thus each path gives one \(k[t]/(t^n)\).
* **Horizontal special.** Write the row vertices \(W,B^m,W\) in positions \(0,1,\ldots,m,m+1\), with \(m\) positive even. Subtract \(S b_0\) from \(a_1\), subtract \(b_{j-1}\) from \(a_j\) for \(2\le j\le m\), and subtract \(S b_m\) from \(a_{m+1}\). The relation \(S^2=D\) cancels the two end arrows and leaves two copies of the path. Evaluation at \(t=0\) is exact, with maps \(k\to R\) inserting \(X\), then multiplication by \(X\) between \(R\)'s, then \(R\to k\) projecting to 1.
* **Transverse.** At \(t=0\) write \(U=\operatorname{Mor}_{\mathcal B}(B,C(\gamma))\). This is degreewise free and finite rank over \(k[G]\). By KWZ Remark 3.13, \(\operatorname{Mor}_{\mathcal B}(C(r_1(0)),C(\gamma))\) is the shifted two-term cone for \(G\) on \(U\), hence quasi-isomorphic up to shift to \(U/G=E(C(\gamma))\). Over \(\mathbb F_2\) its homology lies in a single \(\delta=j/2-i\) by [*Thin links and Conway spheres*, Lemma 6.7](https://arxiv.org/pdf/2105.06308#page=32). Its dimension is twice \(\ell_\gamma|\det(v,v_\gamma)|\). For actual summands this follows from [KWZ Lemma 7.7](https://arxiv.org/pdf/2602.23442#page=36) and [KLMWZ Lemma 2.10](https://arxiv.org/pdf/2109.14049#page=8). The next paragraph deals with the possibility that the corresponding formal curve in characteristic two need not occur for this tangle.

For a fixed transverse formal curve in characteristic two, \(H(U)\) is finite-dimensional by the arc formula in KLMWZ Lemma 2.10. Hence \(G\) acts nilpotently by quantum degree. In the cone long exact sequence the spaces \(H(U)/GH(U)\) and \(\ker(G|H(U))\) enter with **equal** \(\delta\)-shifts, since the two vertices of \(C(r_1)\) have equal \(\delta\). Thinness forces \(G H(U)=0\). Indeed the top and bottom classes of a homogeneous cyclic block of length \(b\) have \(\delta\)-degrees differing by \(b-1\). Equivalently lift a homogeneous basis of the quotient, which generates by nilpotence, and take the last nonzero iterate of each lift. Hence the dimension doubling holds for these formal curves too.

To transfer the transverse statement to other fields, compare the same signed formal curve over the integers, keeping the gradings fixed. This avoids assumptions on the whole tangle across fields. By KWZ Definitions 2.16 and 2.24 each vertex has valence two and the rank-one coefficients are \(\pm1\). At \(G=0\) each edge contributes at most one signed matrix entry on the evaluated bases \(1,X\) or \(1\). Thus every differential matrix at each bidegree has at most two entries per row and column, counting multiplicities before addition. Any square minor has determinant zero or a signed power of two. In its bipartite multigraph the connected components are paths or even cycles, including double edges. A path has at most one perfect matching, a cycle has two, and the signed sums factor over the components. A minor nonzero modulo two is therefore a unit over the integers. The ranks over any field are at least the ranks modulo two. Homology can only shrink bidegree by bidegree, and concentration in one \(\delta\) makes shrinking impossible by the field-independent Euler characteristic at each fixed quantum degree. This verifies thinness and the claimed dimension over all fields.

Finally every evaluated summand has bounded \(i\), and \(d+tJX_q\) has \(\delta\)-degree \(-1\) for \(t\) of degree zero in \(\delta\). Over \(k(t)\) the homology dimension is at most the dimension at zero by matrix ranks. For a thin summand the absolute Euler characteristic in the \(\delta\)-grading gives the reverse inequality. For an exact summand the upper bound is already zero. Equality of dimensions excludes \(t\)-primary torsion by the long exact sequence for multiplication by \(t\). There is no other torsion either. Over \(k[t,t^{-1}]\), conjugation by \(t^i\) in degree \(i\) changes the differential to \(t(d+JX_q)\), whose homology is free. Consequently the special summands contribute zero and the transverse ones contribute exactly their ordinary dimensions as free rank. The calculation was for \(\Delta_1\), so cancellation of the two identical multiplicities in the PID decomposition gives the displayed formula for the actual cube. Extension to \(k[[t]]\) or \(k((t))\) is flat.

## 5. Split closure detection and checks on scope

Over \(\mathbb F_2\), extending scalars to \(\mathbb F_2((t))\) gives precisely the unrolling of [Lipshitz–Sarkar, Definition 1.2 and Theorem 2](https://arxiv.org/pdf/1910.04246#page=2). Their result equates acyclicity with the existence of a sphere in the link complement separating \(p\) from \(q\). Thus
\[
 \text{a sphere separates the two marked filling arcs}
 \quad\Longleftrightarrow\quad
 N_T(v)=0
 \quad\Longleftrightarrow\quad
 \text{every component has slope }v.
\]
In particular this proves the assertion of [KLMWZ, *Cosmetic operations and Khovanov multicurves*, Conjecture 5.8](https://arxiv.org/pdf/2109.14049#page=18) under [their §5 assumptions](https://arxiv.org/pdf/2109.14049#page=14) of no closed components and horizontal connectivity, at \(v=0\). For the direction missing there one needs only the two horizontal evaluations and Lipshitz–Sarkar. Each horizontal rational path becomes acyclic when \(t\) is inverted, whatever its length. A horizontal special is exact already at zero, hence also over the Laurent series field.

In this single-slope case every rational length over \(\mathbb F_2\) must then be 1. Indeed by Lipshitz–Sarkar the ordinary reduced homology is free under \(X_q\). At \(t=0\) a path of length \(n>1\) has homology generated by the first \(X\) and last \(1\), and the induced dot is zero. It cannot be a direct summand of a free module over \(k[X]/X^2\), since a free module has \(\ker X=\operatorname{im}X\), preserved on direct summands. This proves only the single-slope case of their Conjecture 5.10.

With extra closed components the separation of \(p,q\) is essential. Adding a distant split unknot to a mismatched rational tangle gives a split filling where the two marks stay on the same component. The Lipshitz–Sarkar theorem used above is specific to \(\mathbb F_2\).

### An earlier implication and an extension to any field

[Wang, *Split link detection for sl(P) link homology in characteristic P*, Proposition 1.7](https://arxiv.org/pdf/2112.09110v2#page=3) already gives a way to deduce the assertion of Conjecture 5.8 from the rational arc formula. This matters for any claim of priority. Wang's proposition applies to all fields for \(N=2\), with marked points on **distinct** link components. It says that a sphere separates the marked components exactly when the ranks of the reduced homologies of surgeries along some merging band with \(n\) full twists are bounded in \(n\). In our coordinates take the band between the two arcs of \(Q_0\), leaving the marks just outside the surgery region, and orient the components compatibly. Its surgeries are the fillings with vectors \((2n,1)\) up to reversing the sign of \(n\), as in [KLMWZ §5 and Fig. 9](https://arxiv.org/pdf/2109.14049#page=14). This local operation is unchanged if additional components are present. By §4 or the arc formula, outside finitely many coincident slopes its reduced Khovanov homology dimension is
\[
 \sum_{\gamma}\ell_\gamma |2n p_\gamma-q_\gamma|
   =2|n|N_T(0)+O_T(1),\qquad v_\gamma=(q_\gamma,p_\gamma).
\]
The formula follows by simultaneously reparametrizing the filling and the tangle, preserving the marked link, and taking the ordinary transverse dimensions. With coincident slopes omitted by taking \(|n|\) large, there are no horizontal rational contributions relative to that particular filling. This proves the equivalence of marked separation, \(N_T(0)=0\), and support in slope zero over **any** field for distinct marked components. For marks on the same component, §2 gives free rank equal to ordinary reduced homology dimension, which is positive because its graded Euler polynomial evaluates at Jones variable one to \((-2)^{\#L-1}\) up to sign. Thus there is no separation and \(N_T(0)>0\). The single-slope length-one deduction above still uses characteristic two.

The leading coefficient also has a description independent of the chosen merging band. For a fixed doubly pointed link with distinct marked components, the \(k[t]\)-module of §4 is preserved as an ungraded module under pointed Reidemeister moves away from the marks. Indeed the local cobordism maps and homotopies are products outside the move disk, so they descend at \(p\) and intertwine the dot at \(q\) as in §2. Moving \(q\) along the component is covered by the signed slide, and changing \(t\) to \(-t\) preserves all elementary divisors here. One may hold \(p\) fixed by working with a small fixed arc at the reduction point, equivalently cutting there and using tangle invariance. For any band, choose its rectangular neighborhood as the filling ball. Thus the two-sided leading coefficient is twice the free rank of this module. The cited literature gives the boundedness criterion, and this review makes no priority claim for the quantitative formula.

**Jones scope.** These restrictions hold without a Jones hypothesis and apply at every classical four-ended knot gluing. They remove the entire parallel rational term there. Neither the number of transverse components nor the remaining parallel special multiplicities are controlled by this argument. In particular it does not give a subexponential rank bound on Jones units, a finiteness result, or unknot detection.
