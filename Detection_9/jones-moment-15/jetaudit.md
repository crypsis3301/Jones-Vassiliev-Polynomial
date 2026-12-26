# Audit of prescribed finite-type data and congruences in Note 15A

I checked the proposed corollary against the 57,887-byte draft of [matrices15.tex](matrices15.tex) dated December 25 at 17:08. The project baseline is recorded in [target.md](target.md). This is a review of the deduction from the growth criterion and the draft's conditional variation result. I have not re-proved the analytic estimates in the matrix lemma or the conditional kernel-detection lemma.

**Verdict.** The deduction works. In the suggested trefoil proof, choose the exponent increment according to the parity of the number of added strands. There is also a direct proof giving the unconditional conclusion at every width \(m\ge3\) that can present the chosen knot, independent of the highest color. The case \(m=3\) requires the short geometric argument below. All colors can simultaneously have prescribed reductions modulo one fixed finite quotient.

## Precise conclusion

Fix an oriented knot \(K_0\), a braid \(\gamma\) with closure \(K_0\) on \(m\) strands, a nonnegative integer \(D\), a finite quotient \(A=\mathbb Z[q^{\pm1}]/I\), and a finite quotient of \(B_m\). The trivial quotient may be used. For any fixed
\[
 f=\sum_{j=1}^{d} b_j(z)J_j,\qquad d\ge2,\quad b_d\ne0,\quad b_j\in\mathbb Q(z),
\]
and \(m\ge3\), there is \(c>0\) such that for every sufficiently large \(N\), at least \(\exp(cN)\) distinct nonzero values of \(f\) occur on hyperbolic knots \(K=\widehat{h\gamma}\) of braid index exactly \(m\), with
\[
 \operatorname{cr}(K)\le N,\qquad g_{\rm st}(K)\ge cN,\qquad
 \log M(f(K))\ge cN .
\]
All these knots agree with \(K_0\) on every unframed finite-type invariant of degree at most \(D\) with values in any abelian group, and \(J_n(K)=J_n(K_0)\) in \(A\) simultaneously for all \(n\ge1\). The braids \(h\gamma,\gamma\) have identical permutations, writhe and images in the prescribed finite braid quotient.

Under the draft's generic fundamental kernel hypothesis, at every \(m\ge m_0\) with the given presentation one may take \(f=J_3\) and also require \(V_K=V_{K_0}\) identically. In either version a smaller presentation can first be stabilized to \(m\). The constant and the crossing threshold can depend on all fixed data. The argument does not let \(D\) or the finite quotient grow with the crossing budget.

## 1. Density under commutators and finite-index restrictions

Take \(H\) as in (1) of the draft and \(R\) the direct sum for the trace (3) over \(F=\overline{\mathbb Q(z)}\). Put \(G=\overline{R(H)}^{\,\rm Zar}\) in \(\mathrm{GL}\). For every \(h\in H\), equation (4) reduces all eigenvalues to 1 at a common extension of the valuation at \(z=1\). Products of integer powers also reduce to 1, and the valuation is trivial on algebraic constants. Thus distinct such products have no torsion quotient. The exponential-polynomial argument of §2 applies to the powers of each single \(R(h)\). Since a positive power lies in \(G^\circ\), its nonnegative multiples satisfy the defining equations of \(G^\circ\), whence \(R(h)\in G^\circ\). No finite generation of \(H\) is needed. It follows that \(G\) is connected and irreducible.

Every invariant subspace for \(R(H)\) is \(G\)-invariant by closedness of its stabilizer. Thus the faithful defining \(G\)-module is semisimple by §4. The group \(G\) is reductive. On each simple summand the determinant is 1 by §4 and density. A central element acts there by a scalar whose order divides the dimension. Faithfulness and the finite number of summands give finite center. Hence \(G\) is semisimple and \(G(F)=[G(F),G(F)]\). For these steps see [Milne, *Algebraic Groups*, 2022](https://www.jmilne.org/math/Books/iAG2022.pdf), Corollary 19.18, Proposition 19.10, Corollary 21.50 and Proposition 6.20(b). The last assertion uses that \(F\) is algebraically closed.

Write \(\Gamma_1(H)=H\) and \(\Gamma_{i+1}(H)=[H,\Gamma_i(H)]\). Inductively both input groups of the commutator map are dense in \(G\) under \(R\), so the closure of the output subgroup contains every commutator in \(G(F)\), by regularity in each variable. Perfection proves density at the next step. For any normal finite-index \(B\triangleleft B_m\), put
\[
                       H'=\Gamma_{D+1}(H)\cap B .
\]
The closure of \(R(\Gamma_{D+1}(H))\) is a finite union of translates of the closure of \(R(H')\). Irreducibility forces the latter closure to equal \(G\). The subgroup \(H'\) is normal in \(B_m\) by characteristicity of lower central terms. If the functional of (3) is nonconstant on \(H\), it is nonconstant on \(H'\) by density, in particular \(H'\ne1\). All hypotheses in the growth criterion then hold for \(H'\) at the original width and with the original closing braid.

## 2. Finite-type invariants

Let \(\mathfrak a\) be the augmentation ideal in \(\mathbb Z[P_m]\). For group elements \(x,y\) the identity
\[
 [x,y]-1=\big((x-1)(y-1)-(y-1)(x-1)\big)x^{-1}y^{-1}
\]
and closure under products and inverses give \(h-1\in\mathfrak a^{D+1}\) for \(h\in\Gamma_{D+1}(H)\). Here \(H\subset P_m\). The Artin relations together with \(\sigma_i^2=1\) present the symmetric group, so \(P_m\) is generated by \(B_m\)-conjugates of \(\sigma_i^{\pm2}\). Telescoping products shows that \(\mathfrak a\) is spanned by pure translates of differences of those generators from 1. Each is a crossing difference, for instance
\[
       x(\sigma_i^2-1)x^{-1}=x(\sigma_i-\sigma_i^{-1})\sigma_i x^{-1}.
\]
The negative square has the parallel formula with both signs exchanged. Thus closing \((h-1)\gamma\) gives an integral sum of alternating resolutions at \(D+1\) marked crossings. Every resolution is a knot, since both crossing signs give the same transposition and each complete pure block has identity permutation. This proves equality already in the integral quotient by the Vassiliev filtration in degree \(D+1\). It applies simultaneously to all abelian coefficient groups.

## 3. Every color modulo one finite quotient

Write \(T=\mathbb Z[q^{\pm1}]\), \(S=\mathbb Z[v^{\pm1}]\), with \(q=v^4\) or \(v^{-4}\) in the draft's convention. First suppose \(A=T/I\) is nonzero and let \(t\) be the order of the unit \(q\) in \(A^\times\). Habiro's integral expansion in the reduced dimension convention is
\[
 J_n(K)=\sum_{k\ge0}H_k(K;q)\,q^{-kn}
             \prod_{i=1}^k(1-q^{n+i})(1-q^{n-i}),
 \qquad H_k(K;q)\in T .
\]
See [Garoufalidis and Kashaev, *The descendant colored Jones polynomials*, equation (2)](https://people.mpim-bonn.mpg.de/stavros/publications/descendants.colored.jones.pdf#page=4). The coefficient of each \(H_k\) depends modulo \(I\) only on \(n\bmod t\), and vanishes for \(k\ge t\) by the factor with \(1\le i\le t\) congruent to \(n\). This works in rings with zero divisors. Hence it suffices to preserve \(1\le n\le t\). For the zero ring no condition is needed.

Fix \(2\le n\le t\) and put \(a=n-1\). Let \(C(p)\) be the full fundamental braid matrix on the untwisted \(a\)-parallel of \(p\). This is a representation of \(B_m\) in invertible matrices over \(S\) by §1, including inverses. Form the unital \(S\)-algebra
\[
                       \mathcal C=\sum_{p\in P_m} S\, C(p).
\]
It is a submodule of a finite free matrix module over the Noetherian ring \(S\), so it is finitely generated as a module. Since \(S\) is free over \(T\) on \(1,v,v^2,v^3\), \(\mathcal C/I\mathcal C\) is a finite ring. The kernel \(B_n\) of the map \(P_m\to(\mathcal C/I\mathcal C)^\times\) has finite index in \(B_m\). It is normal in \(B_m\) because conjugation by every \(C(b)\), \(b\in B_m\), preserves both \(\mathcal C\) and \(I\mathcal C\).

Over the generic field each \(C(p)\) preserves the copy of \(X_a^{\otimes m}\) in the cable. Restrict there, multiply by the action of \(\gamma\), take quantum trace and multiply by \(\theta_a^{-\operatorname{wr}(\gamma)}/[a+1]\). The resulting linear functional \(\Phi\) satisfies
\[
               \Phi(C(p))=\theta_a^{\operatorname{wr}(p)}
                                 J_n(\widehat{p\gamma})\in S
                     \quad(p\in P_m).
\]
Indeed \(p\gamma\) always closes to a knot. Integrality follows from the displayed Habiro formula and the twist monomial. Consequently \(\Phi(\mathcal C)\subset S\), even when the generic projector or quantum dimension has a denominator that becomes singular in \(A\). For \(h\in H\cap B_n\), \(C(h)-1\in I\mathcal C\), and \(\operatorname{wr}(h)=0\), so
\[
 J_n(\widehat{h\gamma})-J_n(\widehat\gamma)\in IS\cap T=I .
\]
The contraction equality uses the free basis above. The quotient of the module \(\mathcal C\) is important here. Reduction of ambient matrix entries alone would need an extra argument at bad denominators.

Intersect the finitely many \(B_n\) and the prescribed finite braid kernel to obtain \(B\) in §1. The first color is constant, covering also \(t=1\).

## 4. A width-independent nonconstancy test

Take \(H=P_m\cap\ker\operatorname{wr}\). It is nontrivial for \(m\ge3\), for instance \([\sigma_1^2,\sigma_2^2]\ne1\) in \(P_3\) as witnessed by the standard homomorphism \(B_3\to\mathrm{SL}_2(\mathbb Z)\) with images \(\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)\) and \(\left(\begin{smallmatrix}1&0\\-1&1\end{smallmatrix}\right)\). Add idle strands.

Each nonzero \(W=W_{a,j}\) is irreducible over \(F\) on \(P_m\) by the generator interpolation in §4, and isotypic on \(H\). The generic braid-algebra surjection used here is stated in [Lehrer and Zhang following (1.1)](https://arxiv.org/pdf/0806.3807#page=1). In fact \(W|_H\) is irreducible. Write it as \(U\otimes M\) with action \(\rho(h)\otimes1\). The quotient \(P_m/H\simeq2\mathbb Z\) is generated by the image of \(s=\sigma_1^2\). Conjugation by \(s\) preserves the unique \(H\)-type, so some invertible \(T_0\) on \(U\) implements \(h\mapsto shs^{-1}\) on \(\rho\). By Schur's lemma the action of \(s\) is \(T_0\otimes A_0\) with \(A_0\) invertible on \(M\). An eigenline of \(A_0\) tensored with \(U\) gives a nonzero \(P_m\)-submodule. Hence \(\dim M=1\).

If two such spaces are isomorphic over \(H\), identify their \(H\)-actions. For every \(b\in B_m\) the two operators implement the same conjugation on \(H\), so their ratio is scalar by Schur. These scalars form a character of \(B_m\).

For \(a=d-1>0\) choose \(j_*=0\) for even \(m\ge4\), and \(j_*=a\) for odd \(m\ge3\). On \(W_*=W_{a,j_*}\), the generator \(\sigma_1\) has **all** \(a+1\) eigenvalues of (2). Indeed, after the first two factors fuse to \(X_{2r}\), the remaining \(m-2\) factors contain \(X_{2r}\) in the even case by fusing two and pairing the rest to \(X_0\). Thus output zero occurs. In the odd case the remaining factors contain \(X_a\) by pairing all but one, and \(X_{2r}\otimes X_a\) contains \(X_a\) for every \(0\le r\le a\).

No lower color can have this \(H\)-type, since a scalar multiple of its generator has fewer distinct eigenvalues. In the same color an isomorphic \(H\)-type would have to have the full spectrum also. The character on \(\sigma_1\) then permutes this finite nonzero spectrum by multiplication, so it is a root of unity. The distinct powers of \(v\) in (2) force that scalar to be 1. All Artin generators are conjugate, hence the character is trivial. Different outputs of the same color are inequivalent over \(B_m\), either by the commutant surjection or the full twist scalars \(\theta_j/\theta_a^m\). This proves uniqueness of the \(H\)-type in the direct sum for \(f\).

The ideal for \(W_*\) thus has the sole trace contribution
\[
   X\longmapsto b_d\,\theta_a^{-\operatorname{wr}(\gamma)}
        \frac{[j_*+1]}{[a+1]}\operatorname{tr}(X R_{a,j_*}(\gamma)),
\]
which is nonzero by nondegeneracy of the matrix trace pairing. This type has dimension at least two. Adjoin the trivial representation if needed. A functional constant on the group would agree on its linear span with a multiple of the projection to the trivial factor, contradicting this nonzero contribution. Hence \(f\) varies for every \(\gamma\) with knot closure at every \(m\ge3\). This argument uses the cyclic pure quotient specifically for the unconditional choice of \(H\). The conditional case uses the draft's §8 variation argument for \(H_m\), then §§1–3 above without any cyclic quotient assumption.

## 5. Width three in the growth criterion

The matrix and restriction arguments in the draft do not use \(m\ge4\). For \(m=3\) one can replace the geometric choice of pseudo-Anosov insertions by the following shorter argument. For the nontrivial normal subgroup \(H'\), choose \(p\in H'\) above \(\Omega\) in Dehornoy order by [Ito, Theorem 3](https://arxiv.org/pdf/1402.2028#page=2). In the order estimate of §5 take \(L_0>\max(2,|\operatorname{wr}(\gamma)|/6)\). As in (14), take \(k\) large enough that each \(p^k x\) exceeds \(\Omega^{L_0}\) for the finite set \(S\cup S\gamma\). Every nonempty product followed by \(\gamma\) has floor at least \(L_0 t\) and fractional Dehn twist coefficient at least \(L_0 t\), with \(t\) the number of letters. Periodicity would imply \(\eta^r=\Omega^s\) for some \(r>0\), giving \(\omega(\eta)=s/r=\operatorname{wr}(\gamma)/6\), impossible. Since 3 is prime, [Ito, *Braid ordering and the geometry of closed braid*, Corollary 5.6](https://msp.org/gt/2011/15-1/gt-v15-n1-p14-p.pdf#page=24) gives hyperbolicity. [Feller and Hubbard, Theorems 1.1 and 1.3, Proposition 3.1 and Lemma A.1](https://arxiv.org/pdf/1708.04998) apply to width three and the endpoints \(2/3,1\), so the exact braid index and (16) follow unchanged. Widths one and two cannot give hyperbolic knots.

## 6. The proposed trefoil proof and its limits

For a presentation \(\beta\in B_\ell\) of \(K_0\), use \(K_0\#T^{\# i}\), \(0\le i\le d-1\). The old Vandermonde matrix acquires column factors \(J_j(K_0)\), nonzero since the Habiro expansion has value 1 at \(q=1\). The unstabilized presentations have \(\ell+i\) strands and exponent \(\operatorname{wr}(\beta)+3i\). Set \(e\in\{0,1\}\) congruent to \(m-\ell\bmod2\). Then \(e-3i\equiv m-\ell-i\bmod2\) and \(|e-3i|\le m-\ell-i\) if \(m\ge\ell+4(d-1)\). Thus one can stabilize to common exponent \(\operatorname{wr}(\beta)+e\), conjugate to the same cycle and choose the \(i=0\) presentation as \(\gamma\). For even \(\ell\), carrying over the original parity rule for \(\ell=1\) would give the wrong parity. The trefoil knots are used only to establish variation before passing to \(H'\). The direct test above avoids their strand cost.

These deductions preserve prescribed finite data while allowing growth of the full invariants. The unconditional result does not imply that the ordinary Jones polynomial is fixed as an integral Laurent polynomial. The kernel hypothesis, the unknot-detection question and the proposed universal measure bound remain unresolved.

## 7. Follow-up review of ordinary Jones derivatives at roots of unity

The proposed triple twist argument works at \(m\ge4\) and gives one subgroup for all choices of \(f\). This is stronger than the congruences in §3 for the ordinary polynomial at roots of unity. It concerns ordinary Jones derivatives over characteristic zero. The proof does not use a claim about cabled higher-color operators at those same roots.

Fix a finite set \(\Xi\) of roots of unity and nonnegative integers \(s_\xi\) for \(\xi\in\Xi\). The unconditional conclusion at \(m\ge4\) can additionally require
\[
 V_K^{(i)}(\xi)=V_{K_0}^{(i)}(\xi)
            \qquad(\xi\in\Xi,\ 0\le i\le s_\xi).
\]
The conditional conclusion already fixes \(V_K\) identically.

**A single insertion.** Let \(L>0\) be divisible by \(2\operatorname{ord}(\xi)\) for every \(\xi\in\Xi\), put \(D_3=(\sigma_1\sigma_2)^3=\Delta_3^2\) on the first three strands, and let \(H\) be the normal closure in \(B_m\) of
\[
                         h_*=[D_3^L,\sigma_3^{2L}].
\]
Both arguments of the commutator are pure, and \(H\subset P_m\cap\ker\operatorname{wr}\). Use the fundamental tensor matrices over \(\mathbb Z[v^{\pm1}]\) of the draft. At any \(v_0\) above \(\xi\ne-1\), the roots \(v_0,-v_0^{-3}\) of the crossing's quadratic identity are distinct. Their \(2L\)-th powers equal 1, since \(v_0^{2L}=1\). Thus the second argument specializes to identity. At \(q=-1\) the first argument specializes to identity instead. Indeed the full triple twist has generic annihilating polynomial
\[
                 (X-v^{-6})(X-v^6)
\]
from the outputs \(X_1,X_3\) and the ribbon identity. This polynomial identity specializes in the integral tensor model. The two roots at \(v_0\) are distinct because \(v_0^{12}=-1\), and their \(L\)-th powers are both 1. Consequently \(H\) acts identically at every indicated lift.

**Nontriviality in every target color.** For \(a\ge1\) let \(W=W_{a,2}\) when \(m\) is even, and \(W=W_{a,a}\) when \(m\) is odd. The triple twist has at least the two distinct generic eigenvalues \(\theta_b/\theta_a^3\) for \(b=a,a+2\) on \(W\). Both labels are present on the first triple, using \(X_0\) or \(X_2\) on the first pair. In even width the other \(m-3\) factors contain \(X_a\), and either triple output tensored with \(X_a\) admits \(X_2\). In odd width \(m\ge5\) the remaining factors contain \(X_2\), and either triple output tensored with \(X_2\) admits \(X_a\). The ratio of the twist eigenvalues is \(v^{4(a+2)}\), so \(D_3^L\) is nonscalar. It commutes with every \(\sigma_i^{2L}\) except possibly \(i=3\). If it also commuted with that power, interpolation in the distinct powered eigenvalues of (2) would give commutation with every \(\sigma_i\), contradicting irreducibility over \(B_m\). Thus \(h_*\) acts nontrivially on every one of these \(W\).

All \(a+1\) eigenvalues of (2) occur for \(\sigma_1\) on \(W\). In even width, on the remaining \(m-2\) factors use \(X_2\) if the first pair gives \(X_0\), and \(X_{2r}\) if it gives \(X_{2r}\) with \(r>0\). In either case the output \(X_2\) occurs. In odd width use \(X_a\) on the remaining factors. All generators are conjugate, so the same full spectrum holds on each.

**Irreducibility on a general normal subgroup.** Let \(N\triangleleft B_m\), \(N\subset P_m\cap\ker\operatorname{wr}\), act nontrivially on this \(W\). The isotypy from §4 of the draft gives \(W=U\otimes M\) with \(N\) acting as \(\rho\otimes1\). Every braid \(b\) acts by \(T_b\otimes A_b\). Indeed an intertwiner \(T_b\) on \(U\) implements the conjugation of the unique \(N\)-type, and the residual operator lies in \(1\otimes\operatorname{End}(M)\). The factors are well-defined up to reciprocal scalars. For an Artin generator they are diagonalizable, by restricting the diagonalizable tensor product to one factor tensored with an eigenline of the other.

Each of the two factor spectra, divided by one of its own eigenvalues, consists of signed powers of \(v^4\) because ratios can be read in the full tensor spectrum. Distinct values have distinct exponents by (2). Divide each spectrum by its own least-exponent value. Its exponents then form a finite set of nonnegative integers containing zero. The sum set of these two normalized exponent sets is exactly
\[
                          \{r(r+1)/2:0\le r\le a\},
\]
by (2). If both sets contain a positive integer, one of them contains 1 and the other contains some \(t>0\). Both \(t\) and \(t+1\) would be triangular, which is impossible since successive positive triangular numbers differ by at least 2. Hence at least one factor is scalar. The property of each factor being scalar is conjugation-invariant because all braids have tensor form. If the \(U\)-factor were scalar for all generators, \(N\) would act by scalars on \(U\). Simplicity and determinant one would make its action trivial. Therefore the \(M\)-factor is scalar for every generator, and \(B_m\)-irreducibility forces \(\dim M=1\).

Now suppose another sector of the same or lower color has this \(N\)-type. By isotypy its braid operators have the form \(R_W(b)\otimes A'_b\) after identifying its \(N\)-action with copies of \(W\). A generator thus has at least \(a+1\) distinct eigenvalues, excluding all lower colors. In the same color the spectrum must be the full set in (2). Every eigenvalue of \(A'_{\sigma_i}\) scales that finite spectrum into itself, hence permutes it and must be 1 by the distinct powers in (2). Diagonalizability gives \(A'_{\sigma_i}=1\). Therefore the other sector is a sum of copies of \(W\) over \(B_m\), impossible for a different output by the full twist scalars. The active-factor proof of §4 above now works on \(N\) for every highest color for which the chosen \(W\) sees \(N\).

**Raising the orders.** Put \(H^{(0)}=H\) and \(H^{(r+1)}=[H^{(r)},H^{(r)}]\). Every \(H^{(r)}\) is normal and acts nontrivially on every chosen \(W\). Indeed the preceding argument gives irreducibility at each step, and an abelian group over an algebraically closed field has no irreducible module of dimension greater than one. Each chosen \(W\) has dimension at least \(a+1\). Intersecting with a normal finite-index subgroup of \(B_m\) cannot kill the action, since a finite image would consist of finite-order matrices, and (4) forces all their eigenvalues to be 1. Finite-order unipotent matrices in characteristic zero are identity. The intersection therefore satisfies the same irreducibility and variation conclusions.

At each lift \(v_0\), commutators of matrices equal to identity modulo \((v-v_0)^u\) and \((v-v_0)^w\) are identity modulo \((v-v_0)^{u+w}\), by the same identity as in §2 above. Elements of \(H^{(r)}\) consequently agree with identity through order \(2^r-1\) in the fundamental tensor representation. In the closure trace the writhe correction is fixed and invertible and the quantum trace is regular. The reduced normalization divides by \([2]=v^{-2}(v^4+1)\), losing at most a single order at \(q=-1\). Thus \(V_{\widehat{h\gamma}}-V_{\widehat\gamma}\) vanishes to order at least \(2^r-1\) at every specified \(\xi\), because the change \(q=v^{\pm4}\) has nonzero derivative at every lift. The integral augmentation-ideal argument likewise gives \(h-1\in\mathfrak a^{2^r}\). Take \(2^r\ge D+1\) and \(2^r\ge s_\xi+2\) for each \(\xi\), and intersect with the finite-index subgroup from §3 above. This single normal subgroup retains nonconstancy for each \(f\) in the statement.

The quantifiers here give one subgroup working for every finite linear combination. The growth criterion is applied separately to the chosen \(f\). No claim of uniform growth constants over all choices of \(f\) is needed.

## 8. Shorter conditional proof with the same data

I also checked the subsequently incorporated §§6–7 in the working manuscript, including [Garoufalidis and Lê, (11)–(12)](https://arxiv.org/pdf/math/0508100#page=9). Their formulation of Habiro's product agrees with §3 above. The new separation lemma simplifies the conditional deduction further.

For \(a=2\) both parities choose \(W_{2,2}\). Take the braid \(u\in H_b\) detected in color three in the draft's kernel-detection lemma. It acts nontrivially on a multiplicity space with some even output \(X_j\), \(0\le j\le2b\). Embed \(u\) on the first \(b\) strands of \(H_m\), \(m\ge2b\). The remaining \(m-b\ge b\) strands of label \(X_2\) contain a copy of \(X_j\) when \(j>0\), and a copy of \(X_2\) when \(j=0\). In either case coupling with the initial output admits \(X_2\), so the nontrivial action persists in \(W_{2,2}\). The separation lemma now gives nonconstancy for every closing braid \(\gamma\) directly. The same statement holds on the derived and finite-index restrictions as in §7 above, since nontriviality in this sector persists. The exact ordinary polynomial is fixed on \(H_m\) already. Thus no specialized weight-trace calculation or algebraic group structure theorem is needed to obtain the conditional result with all the prescribed tests.
