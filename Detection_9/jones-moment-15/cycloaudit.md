# Independent verification of growth with fixed finite data

I checked the proposed extension of [Note 15A](matrices15.tex) against the December 25, 17:08 draft (57,887 bytes). I received the proposed commutator and tensor factor arguments in the assignment. This review reconstructs their implications, taking the growth proposition of that draft as input. [Referee A](refereeA.md) separately reviewed the underlying growth argument.

## Statement verified

Fix \(m\ge4\), a braid \(\gamma\in B_m\) closing to a knot \(K\), a finite set of complex roots of unity \(\zeta\) with respective nonnegative derivative orders \(d_\zeta\), a nonnegative integer \(D\), and an ideal \(I\subset A=\mathbb Z[q^{\pm1}]\) with finite quotient. Then there is a normal subgroup \(H\triangleleft B_m\) in \(P_m\cap\ker\operatorname{wr}\) such that every \(K_h=\widehat{h\gamma}\), \(h\in H\), has

* the same derivatives of \(V\) as \(K\) through \(d_\zeta\) at each \(\zeta\),
* the same finite type invariants of degree at most \(D\) as \(K\), and
* \(J_n(K_h)\equiv J_n(K)\pmod I\) in every dimension \(n\ge1\).

For every \(f=\sum_{n=1}^d b_n(z)J_n\) as in the draft, \(d\ge2\), \(b_d\ne0\), the function \(h\mapsto f(K_h)\) varies on this subgroup. In particular, the colors including \(J_1=1\) are linearly independent there. By the growth proposition, for some \(c>0\) and every sufficiently large \(N\) there are at least \(e^{cN}\) distinct values of \(f\) on hyperbolic \(K_h\) of braid index exactly \(m\) and crossing number at most \(N\), with both stable smooth slice genus and \(\log M(f(K_h))\) at least \(cN\). The constant can depend on all fixed input, including \(f\). A finite list of finite quotients can be combined by intersecting their ideals.

## Constructing the subgroup

Write \(B=\mathbb Z[v^{\pm1}]\), \(q=v^4\). Use the fundamental matrices of Section 1 on the full tensor space. Let \(H_0\) consist of the pure exponent-zero braids acting as identity at every \(\alpha\) with \(\alpha^4\) one of the \(\zeta\). This subgroup is normal in \(B_m\).

Write \(T=(\sigma_1\sigma_2)^3\), the full twist on the first three strands. The following identities are Laurent matrix identities, since they hold generically and all the matrices involved are Laurent integral.
\[
 (\sigma_i-v)(\sigma_i+v^{-3})=0,\qquad
 (T-v^6)(T-v^{-6})=0.
\]
In the second identity the two labels in the triple are \(3,1\) and the exponents are \(15-9,3-9\). At \(q\ne-1\) the first polynomial has distinct roots. At \(q=-1\) the second polynomial has distinct roots since their ratio is \(q^3=-1\). All roots are roots of unity at these specializations. Take a positive common multiple \(L\) of their orders, with \(L=1\) allowed for empty data. Thus
\[
 [T^L,\sigma_i^{2L}]\in H_0\quad(1\le i<m).
\]
Both entries of each commutator are pure and the exponent sum of the commutator is zero. The proof only uses diagonalizability of one of the two matrices at each point. It does not specialize a fusion basis.

### Finite quotients and normalization

For \(A/I\) nonzero let \(s\) be the order of \(q\) in its finite unit group. For \(1\le n\le s\), let \(C_n\) be the **\(A\)-span** of the matrices of \(H_0\) in the full fundamental \((n-1)\)-parallel cable, with the trivial representation for \(n=1\). This is an algebra containing the identity. It is a finitely generated \(A\)-module, being a submodule of a finite matrix space over \(B\), which is free of rank four over the Noetherian ring \(A\). Hence \(C_n/IC_n\) is finite. Conjugation by the cable of any braid normalizes \(C_n\) and \(IC_n\).

Intersect the kernels on \(H_0\) of the reductions to \((C_n/IC_n)^\times\). The resulting \(H_1\) is normal in \(B_m\) and has finite index in \(H_0\). If \(A/I=0\), use \(H_1=H_0\). This step also allows intersection with any specified finite-index normal subgroup of \(B_m\).

For fixed \(n,\gamma\), the generic operation of restriction to the highest weight cables, composition with the closing braid, quantum trace and normalization is linear on \(C_n\). Every spanning generator maps to \(J_n(K_h)\in A\), by purity and the fixed writhe. Thus this operation carries \(IC_n\) into \(I\), even if the quantum dimension vanishes modulo \(I\). In particular the residues agree for \(1\le n\le s\). By [Garoufalidis and Lê, (11)–(12)](https://arxiv.org/pdf/math/0508100#page=9), the Habiro expansion evaluates common integral polynomials at \(X_n=q^n+q^{-n}\), using one truncation past both dimensions being compared. The terms indexed by \(k\ge n\) vanish at \(X_n\). Consequently \(n\equiv n'\pmod s\) implies \(J_n\equiv J_{n'}\pmod I\) for each knot, giving the assertion in every color.

### Orders of vanishing and finite type

Choose \(r\ge D+1\) with \(r\ge d_\zeta+2\) for all \(\zeta\), and put \(H=\Gamma_r(H_1)\), using \(\Gamma_1(G)=G\). It is normal in \(B_m\). If \(A_1,A_2\) are invertible matrices congruent to identity to orders \(u_1,u_2\) at \(\alpha\), the identity
\[
 [A_1,A_2]-1=(A_1A_2-A_2A_1)A_1^{-1}A_2^{-1}
\]
gives order at least \(u_1+u_2\). Hence the fundamental matrix of \(h\in H\) is identity to order at least \(r\). Commutation with arbitrary pure braids would give no such gain away from \(q=1\). Closing the difference and removing the common writhe preserves the order before division by \([2]=v^2+v^{-2}\), which loses at most one order. Since \(v\mapsto v^4\) has nonzero derivative at \(\alpha\), the required \(q\)-derivatives agree.

Let \(\mathcal J\) be the augmentation ideal of \(\mathbb Z P_m\). The same commutator identity gives \(h-1\in\mathcal J^r\). Indeed \(\Gamma_r(H_1)\subset\Gamma_r(P_m)\). The pure group is normally generated in \(B_m\) by the squares of the Artin generators, since imposing their squares equal to one gives the symmetric group. Telescoping \(p-1\) for \(p\in P_m\) therefore expresses it as a sum of differences of pure braids differing at one crossing, using \(\sigma_i^{\pm2}-1=\pm(\sigma_i-\sigma_i^{-1})\sigma_i^{\pm1}\). Products of \(r\) such differences followed by \(\gamma\) close to alternating sums over \(r\) crossing switches. All resolutions are knots by the common permutation. This proves the claimed agreement for finite type invariants directly, over arbitrary abelian coefficient groups.

## Generic variation of the trace

Use the conventions of Section 1 and work over \(\overline{\mathbb Q(z)}\). The generic commutant surjectivity used there is stated for every highest weight in [Lehrer and Zhang, after (1.1)](https://arxiv.org/pdf/0806.3807#page=1). In particular at any one color all sectors are irreducible and pairwise inequivalent as braid modules. Every positive power of an Artin generator still has distinct eigenvalues for the distinct pair labels present, so interpolation gives irreducibility on every finite-index subgroup.

For any \(K'\triangleleft B_m\) with \(K'\subset P_m\cap\ker\operatorname{wr}\), the restriction of a sector to \(K'\) is isotypic. A minimal submodule and its braid translates span, and the stabilizer of any one isotypic component has finite index. Thus a nontrivial image of \(K'\) on a sector cannot be abelian. Otherwise isotypy over the algebraic closure would make each element scalar. Its determinant is one by the exponent, so the scalar is a root of unity. Every eigenvalue reduces to one at \(v=1\) by the integral fundamental cable argument of Section 1, forcing that scalar to be one.

### A sector for each highest weight

Fix \(a=d-1\ge1\), and take
\[
 W=W_{a,2}\quad(m\ \text{even}),\qquad
 W=W_{a,a}\quad(m\ \text{odd}).
\]
Two properties hold even at the endpoints \(m=4\), \(a=1\).

* All pair labels \(2t\), \(0\le t\le a\), occur on the first two factors. For even \(m\) take the remaining factors to label \(2t\) for \(t>0\), or \(2\) for \(t=0\), and fuse to \(2\). For odd \(m\) take the remaining factors to \(a\) and fuse to \(a\).
* The triple labels \(a,a+2\) both occur, using \(0,2\) as initial pair labels. For even \(m\) take the other \(m-3\) factors to \(a\) and fuse to \(2\). For odd \(m\) take the other \(m-3\) factors to \(2\) and fuse to \(a\). All these remainder labels are available by pairing spare factors to zero.

By the twist formula the two triple labels give eigenvalues of \(T^L\) with ratio \(v^{L(4a+8)}\), so its action on \(W\) is nonscalar. If all the displayed commutators in \(H_0\) acted trivially on \(W\), interpolation would make \(T^L\) commute with every Artin generator, contradicting irreducibility. The nontrivial image survives in \(H_1\) because the generic pure image has no nonidentity torsion element. A torsion matrix would be diagonalizable with root-of-unity eigenvalues, all forced to be one as above. It survives in every \(\Gamma_r(H_1)\) by induction, since the commutator subgroup of a nontrivially acting normal subgroup acts nontrivially and is contained in the next lower central term.

### Why the chosen sector occurs exactly once

Write the \(H\)-isotypic decomposition as \(W=U\otimes M\). Each braid normalizes the span \(\operatorname{End}(U)\otimes 1\). Automorphisms of a full matrix algebra are inner, and its commutant here is \(1\otimes\operatorname{End}(M)\). Thus every braid acts by a tensor product, whose two factors are unique up to reciprocal scalars.

For \(\sigma_1\) write these factors as \(C,D'\). They are diagonalizable since their tensor product is diagonalizable and restriction to either factor tensored with an eigenline of the other gives a scalar multiple of that factor. Write
\[
 S_a=\{(-1)^{a-t}v^{2t(t+1)-a(a+2)}:0\le t\le a\}.
\]
Choose eigenvalues \(c,d'\) with \(cd'=(-1)^av^{-a(a+2)}\). Both factor spectra divided by \(c,d'\), respectively, are subsets of \(S_a/(cd')\) containing one. The exponents divided by four in this normalized product form the set of triangular numbers \(T_t=t(t+1)/2\) through \(T_a\). Thus the two sets of normalized factor exponents are nonnegative, each contains zero, and their sum set equals this triangular set. If both contain positive elements then one contains \(1\) and the other a positive number \(u\). Both \(u\) and \(u+1\) would be triangular, which is impossible for positive \(u\). Hence one factor is scalar.

Conjugacy of the generators forces the same factor to be scalar for all of them. A scalar first factor would make the \(H\)-action scalar, excluded above. A scalar second factor forces \(\dim M=1\) by braid irreducibility. This proves \(W|_H\) irreducible.

If another sector \(W'\) among the colors through \(d\) contains this same \(H\)-type, identify it with \(W\otimes M'\) as an \(H\)-module. The action of a braid \(g\) on \(W'\) has form \(R_W(g)\otimes D_g\), since its first factor must implement the same conjugation on \(H\) as \(R_W(g)\). Hence the crossing spectrum contains a scalar multiple of all \(a+1\) elements of \(S_a\), excluding any lower color. At the same color, every eigenvalue of \(D_{\sigma_1}\) must scale \(S_a\) onto itself. The only such scalar is one, since it has finite order and no two different elements of \(S_a\) have root-of-unity ratio. Diagonalizability forces \(D_{\sigma_1}=1\). The same holds for the other generators. Irreducibility now gives \(W'\simeq W\) as braid modules, excluding any other sector by commutant surjectivity.

The span of the direct sum of the \(H\)-matrices is semisimple by the isotypy argument. The chosen factor therefore supports an independent full matrix ideal. The closure functional there is a nonzero scalar times \(Y\mapsto\operatorname{tr}(Y R_W(\gamma))\), which is nonzero by invertibility. A functional constant on all \(H\)-matrices would equal that constant times projection onto the trivial type, adjoining \(J_1\) if necessary. It would vanish on the chosen nontrivial ideal. This contradiction proves variation and completes the verification.

## Comparison with the revised draft

I also checked the sector argument and finite-data theorem in the 1,411-line version of [Note 15A](matrices15.tex), lines 950–1155. The use of the derived series gives depth \(2^r\) at step \(r\) by the same commutator identity. The draft takes the \(B\)-span of the matrices of the whole pure group. On those generators the functional with only the closing writhe corrected takes values \(\theta_{n-1}^{\operatorname{wr}(p)}J_n(\widehat{p\gamma})\) in \(B\). The extra factor is one on exponent-zero insertions. Freeness with basis \(1,v,v^2,v^3\) gives \(IB\cap A=I\), so this version of the finite-ring step is valid as well.

## Limits

The finite constraints may be chosen together and held fixed as the crossing budget tends to infinity. No common positive growth rate as the constraints increase follows. In particular these arguments leave open exact agreement with \(V=1\), the detection question, and \(M(J_3)\le\sum_i ([q^i]V)^2\) for actual knots.
