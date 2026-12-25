# Verification of split closure detection

I checked the 3,568-byte [split.md](split.md) snapshot with SHA-256 starting `81f9c06f5796dd78`, its stated dependencies in [unroll.md](unroll.md) and [curves.md](curves.md), and the sources below. I had the proposed proof before performing this check. I did not use other reviewers' assessments.

**Verdict.** The implication from a horizontal multicurve to a split closure holds. It gives the missing half of [Kotelskiy–Lidman–Moore–Watson–Zibrowius (KLMWZ), *Cosmetic operations and Khovanov multicurves*, §5.2, Conjecture 5.8](https://link.springer.com/article/10.1007/s00208-023-02697-5). Use **Theorem 5.7** for the other half in the published paper. It is Theorem 5.6 in the [preprint](https://arxiv.org/pdf/2109.14049). The direct proof via unrolling works. The statement also follows from a short combination of earlier results, so priority for the assertion should be left open. The polynomial and band-rank statements in the note hold with the details given below.

## Scope and an earlier implication

Section 5 fixes a Conway tangle \(T\) with two open strands, horizontal connectivity and no closed components. The coefficients are \(k=\mathbb F_2\). The question is whether the two-component closure \(L=T(0)\) is split exactly when *every* component of the reduced Khovanov multicurve of \(T\) has slope zero. This includes special curves. It is distinct from detecting whether \(T\) itself is split and does not assert Conjecture 5.10 on lengths for arbitrary tangles.

A proof using only earlier results is available. Suppose the slopes are all zero. By [KLMWZ, Theorems 2.3, 2.5, Lemma 2.10 and the opening of §5](https://link.springer.com/article/10.1007/s00208-023-02697-5), \(K_m=T(1/(2m))\) is the knot from \(L\) by a fixed merging band with \(m\) full twists. The convention \(1/0=\infty\) includes \(m=0\). Each filling arc has distance one from slope zero, so transverse pairing gives
\[
 h(K_m)=\dim_k\widetilde{Kh}(K_m;k)=\sum_\gamma \ell_\gamma
 \qquad(m\in\mathbb Z).
\]
Orient the two components to make the band oriented and put one mark on each away from the attaching intervals. Reversing the twist convention only changes the index by an overall sign.

[Wang, *Split link detection for sl(P) link homology in characteristic P*, Proposition 1.7, (3) implies (1)](https://arxiv.org/pdf/2112.09110#page=3) applies with \(N=2\) and \(F=k\). The proposition concerns **reduced** \(\mathfrak{sl}_2\) ranks. To check the coefficient and mirror conventions, [Wang, §3.1](https://arxiv.org/pdf/2112.09110#page=9) identifies unreduced \(KR_2(J;k)\) with \(Kh(mJ;k)\), with \(mJ\) the mirror. [Wang, *On sl(N) link homology with mod N coefficients*, Theorem 1.1(2) and the Shumakovitch formula on p. 1](https://arxiv.org/pdf/2111.02287#page=1) show that both unreduced dimensions are twice their respective reduced dimensions in characteristic two. Mirror duality preserves total rank. Thus Wang's reduced dimension is precisely \(h(J)\). Boundedness for this band gives a sphere separating the marks, proving the conjectured implication. This proof needs no length restriction and uses no 2026 result.

I found no explicit earlier announcement of this deduction or pertinent correction in searches for the conjecture name and number, the cited works, and band surgery or multicurve results. This is a limited literature check. Wang's [published article](https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/topo.12297) appeared in 2023. The proposition number here refers to the arXiv version.

## Independent reconstruction of the chain argument

Let \(a,b\) be the two filling marks with \(a\) incident to the distinguished end and \(b\) on the other arc. Write \(R=k[X]/(X^2)\) and \(C=\widetilde{CKh}(L,a;k)\), with \(X=X_b\). The quotient at \(a\) is the convention allowed by [Lipshitz–Sarkar (LS), §4 and Lemma 4.1](https://arxiv.org/pdf/1910.04246#page=19).

1. **Closure with its dot.** Use [Kotelskiy–Watson–Zibrowius (KWZ), *On mutation invariance in Khovanov homology*, Lemma 2.5, Definitions 2.6 and 2.9, Theorem 2.8 and §2.2](https://arxiv.org/pdf/2602.23442#page=5). In \(A=\mathcal B/(G)\), \(D=S^2\) and \(S^3=0\). Denote the black and white objects by \(B,W\). Evaluation \(E=\operatorname{Mor}_A(B,-)\) has right action by precomposition with \(D_B\). It gives \(R\) on \(B\), with basis \(1,D_B\), and \(k\) on \(W\), with basis \(S\) and zero dot. The two saddles give \(R\to k\) by quotient and \(k\to R\) by \(1\mapsto X\), respectively. A horizontal closure of \(B\) has two circles, one reduced, whereas a closure of \(W\) has only the reduced circle. The reduced Frobenius merge and split are precisely these two arrows. The dot on the other tangle strand acts by \(X\) on \(B\) and zero on \(W\). These generators suffice by Theorem 2.8. Delooping any additional circles commutes with the dot on the exterior arc. Thus for KWZ's marked cube \(\Delta\), we have \(E(\Delta/G)\simeq C\) over \(R\), ignoring shifts. This establishes compatibility before passing to homology.

2. **Where the factor two enters.** By [KWZ, §2.2 and Notation 2.31](https://arxiv.org/pdf/2602.23442#page=11) the complex of the reduced multicurve is homotopy equivalent to \(\Delta_1=\operatorname{Cone}(G:\Delta\to\Delta)\) up to shifts. First take this cone over \(\mathcal B\). Upon reducing modulo \(G\), its connecting arrow vanishes. Therefore
\[
 \bigoplus_\gamma E(C(\gamma)/G)\simeq C\oplus C
 \quad\text{over }R
\]
after forgetting shifts. Both the quotient and evaluation preserve homotopies by functoriality. A homotopy \(H\) linear over \(R\) remains a homotopy for \(d+tX\) since \(XH+HX=0\).

3. **Horizontal curves.** I checked the arrows in [KWZ, Definition 3.12, Remark 3.13 and Theorem 3.19](https://arxiv.org/pdf/2602.23442#page=17). A rational \(r_n(0)\) uses only black vertices. Its evaluation is a bounded complex of free \(R\)-modules. For \(s_{2n}(0)\), vertical arrows are dots on white vertices and evaluate to zero. Each of the two rows has \(2n\) free terms in
\[
 k\xrightarrow{1\mapsto X}R\xrightarrow{X}\cdots
  \xrightarrow{X}R\xrightarrow{\bmod X}k .
\]
Every interior kernel and preceding image equal \(XR\). The end maps are injective and surjective respectively, proving exactness, including for \(n=1\). No \(R\)-linear contraction of this exact row is required. These two arguments persist for invertible local systems, since the free terms stay free and each surviving row is a path on which an invertible matrix may be removed by a change of bases.

4. **Separation.** Over \(k((t))\), filter the deformed free complexes by ordinary homological degrees at least \(i\). The associated differential is \(tX\), exact on each free module. For special rows one may filter by quantum degrees at most \(j\), putting \(t\) in quantum degree zero. The associated differential is \(d\), already exact. Both filtrations are finite. Hence all-horizontal support implies acyclicity of both copies of the unrolling. By [LS, Theorem 2, (4) implies (1)](https://arxiv.org/pdf/1910.04246#page=3), a sphere in the link complement separates \(a,b\). This completes the new direction directly. Freeness of ordinary homology was not assumed.

## Additional assertions and their dependencies

For any pointed tangle, including one with closed components, and a rational filling slope \(v\), change boundary coordinates simultaneously so \(v=0\) in the common sphere. See [KWZ, Corollary 3.7 and Definitions 3.11–3.15](https://arxiv.org/pdf/2602.23442#page=16). The two changes cancel upon gluing. For a component \(\gamma\) write \(v_\gamma=(q_\gamma,p_\gamma)\) for the primitive vector of slope \(p_\gamma/q_\gamma\), considered up to sign, and \(\ell_\gamma\) for its length. Let \(r_n\) count rational components of slope \(v\) and length \(n\). Then, up to forgetting gradings, the polynomial deformation has homology
\[
 H(C[t],d+tX_b)\ \cong
 k[t]^{\nu}\ \oplus
 \bigoplus_{n\ge1}\bigl(k[t]/(t^n)\bigr)^{r_n},
 \qquad
 \nu=\sum_\gamma\ell_\gamma|\det(v,v_\gamma)|.
\]

**Parallel summands.** Special rows remain exact over \(k[t]\) by the same finite quantum filtration. On \(r_n(0)\) the two black rows have \(X\) on every horizontal arrow and on the two end verticals. For \(n>1\), writing \(u_i,w_i\) for upper and lower terms indexed from \(1\), keep \(u_1,w_i\) and replace \(u_i\) by \(u_i+w_{i-1}\) for \(2\le i\le n\). This produces two separate \(n\)-term paths with all arrows \(X\). For \(n=1\) the two vertical arrows cancel. Each deformed path maps the span of units to the span of dots by \(tI+J_n\), a single nilpotent Jordan block added to \(tI\). Its kernel is zero and its cokernel is cyclic of order \(t^n\) by eliminating consecutive generators.

**Transverse summands.** Let \(M=\operatorname{Mor}_{\mathcal B}(B,C(\gamma))\). It is termwise free over \(k[G]\) by KWZ Definition 2.9, so \(M/GM\) computes the cone of multiplication by \(G\) up to shifts. By Remark 3.13 that cone is \(\operatorname{Mor}_{\mathcal B}(C(r_1(0)),C(\gamma))\) up to shifts. Its homology lies in a single \(\delta=j/2-i\) degree by [KWZ, Theorem 2.38](https://arxiv.org/pdf/2602.23442#page=12) and [*Thin links and Conway spheres*, Lemma 6.7](https://arxiv.org/pdf/2105.06308#page=32). Multiplication by \(G\) is nullhomotopic on each summand of \(\Delta_1\), as the reverse identity between the two cone copies supplies the homotopy before projection. Thus the dimension of \(H(M/GM)\) is twice that of \(H(M)\), namely \(2\ell_\gamma |p_\gamma|\) by KLMWZ Lemma 2.10. This argument uses only an ordinary homology identification here.

On the actual evaluation \(M/GM\), give \(t\) degree zero and use the finite quantum filtration above. Both \(d\) and \(tX_b\) lower \(\delta\) by one. The first homology page \(H(M/GM)[t]\) is supported in one \(\delta\), forcing all higher differentials to vanish. The resulting free graded pieces split over \(k[t]\). This proves polynomial freeness of the stated transverse rank before halving. The cone duplication doubles both the free rank and each multiplicity of a cyclic elementary divisor, so uniqueness over the PID \(k[t]\) yields the displayed decomposition for \(C\).

Extending to \(k((t))\) and using LS gives separation of the marks exactly when \(\nu=0\), equivalent to all slopes being \(v\). A sphere splitting off an unrelated closed component would not suffice. When the marks are separated, LS also gives free ordinary homology over \(R\). For \(n>1\) the undeformed path has two endpoint homology classes killed by \(X\). Such a direct summand violates \(\ker X=\operatorname{im}X\) on free homology. Hence in this case all rational lengths are one and \(R(L)=\sum n r_n=h(L)/2\).

**Moving the marks.** Reidemeister equivalences away from the marks are linear for both dots. Moving \(b\) through a crossing on its strand from port \(i\) to the opposite port \(j\) uses the reverse saddle \(H\) extended by zero. Neck cutting gives \(dH+Hd=X_i+X_j\), with the other cube terms cancelling in characteristic two. Sliding a dot on the saddle gives \(HX_i=X_jH\), and \(H^2=0\). Thus \(1+tH\) conjugates \(d+tX_i\) to \(d+tX_j\) and descends modulo the fixed reduction dot.

To exchange the two marks, take the unreduced cube and let \(\partial\) sum the operators \(X\mapsto1,\ 1\mapsto0\) over circles. Directly on merge and split it commutes with \(d\), with \(\partial^2=0\) and \(\partial X_i+X_i\partial=1\). Projection from \(\ker\partial\) to the quotient by \(X_i\) has inverse \(1+X_i\partial\). On \(\ker\partial\) the other dot becomes \(X_i+X_j\), symmetric in the two marks. This allows either mark to move and removes ordering choices for a two-component link with one mark on each component.

**Band families.** If both marks are on one component, slide the second to the first. Its action there is zero, making the deformed homology free. The polynomial formula then excludes every rational component parallel to that filling. In particular all rational slopes have the connectivity of \(T\), even for even lengths. In the two-strand setting of §5 each \(K_m\) is a knot, so only specials can be parallel and those contribute zero. The formula at \(t=0\), or the transverse pairing formula, gives
\[
 h(K_m)=\sum_\gamma\ell_\gamma |q_\gamma-2mp_\gamma|.
\]
This is convex on the integers. Horizontal rational terms contribute \(R(L)\), giving the lower bound. The two tails have slopes \(\pm2\nu(L)\), and the reverse triangle inequality gives
\[
 \big|h(K_m)-2|m|\nu(L)\big|\le\sum_\gamma\ell_\gamma|q_\gamma|=h(K_0).
\]
When \(L\) is split, all terms are constant. The tail slopes and the torsion lengths depend only on \(L\) itself by the mark argument. The formula leaves the constant value of the knot rank in the split case dependent on the chosen band. None of these consequences presupposes a Jones polynomial condition.
