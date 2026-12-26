# Finite residue fields and powers of maximal ideals

Independent check of the proposed extension of [equal.md](equal.md) for [the target](target.md), starting at 9886e084. I received the proposed normal subgroup argument before reviewing it. I checked the marker construction and its interface with the insertion and counting proofs. The global claims below use the geometric and counting results of [I](../prime-jones-distribution/prime-jones-distribution.tex) and [II](../jones-moment-20/jones-all-genera.tex) as dependencies. Their respective SHA-256 digests were d2c75831e19b0259d6f40d3def600ac8578ac4bbe79bb6d45506d206286884b4 and c2e00814b852681cd939cae7e185c50db6dd8c5e114b550b0839d065a53e7759. The quantitative refinement below is my own addition to the check.

## Scope

Choose an even twist and normalization period \(D\) for the fixed list \(S\) as in I, omitting the complex test \(-1\) when choosing the period. Put \(\Lambda=\mathbb Z[t,t^{-1}]\). For a homomorphism to a finite field sending \(t\) to \(a\ne0\), take the image \(k=\mathbb F_p(a)\), its size \(Q\), the kernel \(\mathfrak m\), and \(y=-a\). Assume
\[
                  r=\operatorname{ord}(y)\ge7,\qquad r\nmid D.
\]
Both marker tangles exist with both relative coefficients in \(\mathfrak m\mathcal R\), where \(\mathcal R=\Lambda[A]/(A^4-t^{-1})\). They can be built at crossing cost
\[
                      C_{\mathfrak m}\le \exp(O_D((\log Q)^\alpha))
\]
for some absolute exponent \(\alpha>1\). For each fixed finite list of these ideals with prescribed positive powers, the proportion in \(\mathcal P(S)\) failing at least one divisibility condition \(V_K\in\mathfrak m^h\) tends to zero in the equal-budget Cesàro mean and pointwise with every diverging allowance. The fixed allowance \(4\max C_{\mathfrak m}\) suffices given finiteness of the sets \(D_4\le M\) for each \(M\). These implications leave the pointwise equal-budget question open.

## The two actions

Let \(F\) be free on the quarter turn \(R\) and right twist \(T\). The slope matrices are respectively \(\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\) and \(\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)\), with \(L(s)=RT^{-s}R^{-1}\) the lower shear. Put \(u=2-y-y^{-1}\). Neither 0 nor 1 is possible for \(u\), since they imply \(y=1\) or \(y^2-y+1=0\), respectively, forcing \(r\mid6\).

Compute throughout the full algebra \(E=k[A]/(A^4-a^{-1})\). The elements \(A,d=-A^2-A^{-2}\) are units since \(d^2=u\). In the basis \(I,e/d\), I's channel identities give the two matrices
\[
 J=\begin{pmatrix}0&1\\u&0\end{pmatrix},\qquad
 B=\begin{pmatrix}1&0\\y-1&y\end{pmatrix}
\]
times the units \(1/d,A\), respectively. Thus the projective action \(\rho\) has image \(H=\langle J,B\rangle\) in \(\mathrm{PGL}_2(k)\). This calculation retains every nilpotent in characteristic two, where checking geometric roots alone would be insufficient.

The matrix \(B\) has order \(r\) projectively, with eigenlines \(E_0=[0:1]\), \(E_1=[1:-1]\). Their images under \(J\) are \(I=[1:0]\), \([-1:u]\), disjoint from the original pair. Every invariant singleton or pair would consist of fixed points of \(B^2\), hence of these eigenlines, a contradiction. By [Faber, Theorem D](https://arxiv.org/pdf/1112.1999#page=4), after conjugation \(H\) is \(\mathrm{PSL}_2(q)\) or \(\mathrm{PGL}_2(q)\) for a subfield of size \(q\). Indeed the semi-elementary case fixes a point, the cyclic and dihedral cases of order admitting \(B\) preserve its eigenpair, and \(A_4,S_4,A_5\) have no element of order \(r\). In the dihedral case \(B\) lies in its cyclic rotation subgroup since elements outside it have order two.

Frobenius over \(\mathbb F_q\) fixes the eigenlines individually or swaps them, so the eigenvalue ratio satisfies \(y^q=y^{\pm1}\) and \(r\mid q-1\) or \(r\mid q+1\). Hence \(q\ge7\). Write \(G=\mathrm{PSL}_2(q)\), simple by [Conrad, Theorem 3.5](https://kconrad.math.uconn.edu/blurbs/grouptheory/PSLnsimple.pdf#page=5), hence perfect. Its centralizer in \(H\) is trivial, as a centralizer element fixes each rational point by commuting with a unipotent fixing exactly that point. Consequently every nontrivial normal subgroup of \(H\) contains \(G\) by taking commutators with \(G\).

Put \(N=\langle\!\langle T^D\rangle\!\rangle_F\), \(K=\ker(F\to\mathrm{SL}_2(\mathbb Z/r))\). The image of \(N\) contains \(G\) since \(r\nmid D\). The slope action modulo \(r\) is onto. Elementary matrices generate over each local factor by pivoting on a unit in the first column and clearing, with diagonal matrices obtained from \(T^aL(-b)T^aR=\operatorname{diag}(a,b)\) when \(ab=1\). Chinese remaindering gives the full product. If \(\rho(K)=1\), the product would admit \(H\) as a quotient. Its only possible nonabelian composition factors are \(\mathrm{PSL}_2(\ell)\) for primes \(\ell\ge5\) dividing \(r\), by reduction modulo \(\ell\) with successive abelian kernels, quotient by the center, and solvability for 2 and 3. None has the order of \(G\). For odd \(q\), \(\ell<q\) since \(q\pm1\) are even. For even \(q\),
\[
             \ell(\ell^2-1)/2\le(q+1)q(q+2)/2<q(q^2-1).
\]
This also rules out exceptions from small characteristics. Thus \(\rho(K)\supset G\) and \(\rho([N,K])=G\), using perfectness and \(H/G\) abelian.

In the conjugated coordinates \(G\) acts transitively on the rational points and on the nonrational quadratic points separately. For the latter, any two such affine points are related by an invertible affine transformation over \(\mathbb F_q\). The stabilizer of either point in \(\mathrm{GL}_2(q)\) realizes every determinant via multiplication by elements of \(\mathbb F_{q^2}^{\times}\) on the two-dimensional space, in the basis comprising that point and 1 (take the matrix acting on the column of basis elements). Its determinant is the surjective field norm. Thus the mapping can be adjusted to determinant one. The rational case follows by extending vectors to determinant-one bases. Since \(I=JE_0\) and \(E_0,E_1\) have the same rationality type, some \(g\in N\cap K\) sends \(I\) to \(E_1\). Its slope matrix is identity modulo \(D\) and modulo \(r\).

## Controlling the cost

First choose \(f\in K\) with \(\rho(f)\ne1\), polynomially bounded crossing cost and polynomially bounded integral matrix norm in \(Q\). If there is a unit \(a_0\bmod r\) with \(a_0^2\ne\pm1\bmod r\), take representatives \(1\le a_0,b_0\le r\) inverse modulo \(r\). Set
\[
        w=T^{a_0}L(-b_0)T^{a_0}R,\qquad
        f=wTw^{-1}T^{-a_0^2}.
\]
The diagonal identity proves \(f\in K\), while the eigenvalue ratio forbids conjugating \(B\) to \(B^{a_0^2}\). The fixed number of shears has exponents \(O(Q^2)\). Otherwise every unit has fourth power one, implying \(r\mid240\) by projection to prime powers. Indeed odd prime divisors have \(\ell-1\mid4\), their squares are excluded by \(1+\ell\), and \(32\) is excluded by \(3^4\). Here \(K\) has absolutely bounded index and consequently bounded-length Schreier generators, one with nontrivial image by the preceding argument.

For any \(x\in F\), its image's normal closure in \(H\) is generated by conjugates using words of length \(O(\log Q)\) in the four letters \(R^{\pm1},T^{\pm1}\). The groups obtained with successive length cutoffs double in size at every strict increase and equality makes the subgroup normal. Also \(|H|<Q^3\). Applied to \(T^D\), this gives one such conjugate \(n\) with \([\rho(f),\rho(n)]\ne1\) by the trivial centralizer. Applied to \([f,n]\), this gives a symmetric generating set of \(G\) using those conjugates and their inverses. Each generator lifts into \(K\cap N\), with crossing cost and slope norm \(Q^{O_D(1)}\) since a product of \(O(\log Q)\) unit letters has polynomial norm.

By [Pyber and Szabó, Theorem 2](https://arxiv.org/pdf/1005.1858#page=2) the diameter in these generators is \(O((\log Q)^{c(1)})\), since \(G\) is simple of Lie rank one. Thus the word \(g\) above can be chosen with crossing cost and matrix norm at most \(\exp(O_D((\log Q)^{1+c(1)}))\). Without this diameter theorem a shortest path in the orbit of \(I\) takes at most \(Q\) steps, giving \(\exp(O_D(Q\log Q))\).

## Correction and old tests

Write the slope matrix as \(\left(\begin{smallmatrix}b&v\\ c&q_0\end{smallmatrix}\right)\). If necessary first left multiply by \(T^{Dr}\) to ensure \(v\ne0\), then by \(L(sDr)\) to make \(q_0\ge3\), with \(|s|\le |q_0|+4\) using the earlier entry. These operations preserve both congruences, membership in \(N\), and the bracket action. With \(M=\operatorname{lcm}(D,r)\), choose \(|c|+10<j\le |c|+10+M\) such that
\[
                 P=1+j q_0^2-cq_0\equiv0\pmod M .
\]
We have \(q_0\equiv1,\ c\equiv0,\ j\equiv-1\pmod M\), \(P\ge10\), \((P,q_0)=(v,q_0)=1\). All these extra costs and the costs below are polynomial in the previous bound and \(Q\).

In \(R([P])+g(I)\) the first channel of the first box is zero because \(y^P=1\). The sum of coordinates in the second box is zero because its line is \(E_1\). Since the two channels multiply independently the entire row vanishes over \(E\). The two rational slopes are \(-1/P,v/q_0\). I's reflected product description gives \(Px_1=f_{\rm fib}\), \(q_0x_2=-vf_{\rm fib}\). The minors \(Pq_0,Pv,q_0\) have gcd one. Thus in a generator of infinite cyclic homology, \(x_1=q_0,\ x_2=-Pv,\ f_{\rm fib}=Pq_0\). The boundary is onto since \((Pv-q_0,Pq_0)=1\). Its kernel transforms by
\[
 (Pv-q_0,Pq_0)\xrightarrow{g^{-1}}(-q_0^2,P+cq_0)
 \xrightarrow{L(j)}(-q_0^2,1)\xrightarrow{T^{q_0^2}}(0,1).
\]
The optional last operation \(L(D)\) preserves this meridian and changes the fiber slope, whose first coordinate has absolute value \(Pq_0\). All operations preserve bracket zero. I's argument for the closures along \(e,I\) gives one and two components respectively, forcing no internal circle and the pairing of \(I\). Its Seifert cover and involution argument applies with cone orders \(P,q_0\), since the rational fillings are primitive.

At the old arguments the crucial fact is the word membership \(g\in N\). Delete the central \(T^{\pm D}\) blocks in the product of conjugates and cancel the resulting inverse pairs. This works for \(g^{-1}\) too. Each deletion preserves bracket and endpoint pairing. Even twist changes preserve the directions outside the block, so the oriented writhe changes by a signed multiple of \(D\), harmless for normalization. Inverse turns and twists cancel by isotopy. Reducing the remaining exponents gives \(e+I=e\) followed by \(L(-1),T\), taking \((1,0)\) to \((1,-1)\) to \((0,-1)\). Rational tangle classification restores \(I\). This proves equality also for the old finite-ring tests. The complex test \(-1\) uses determinant one after gluing and the congruence \(V_K(-1)\equiv1\bmod4\) of I.

## Powers and frequency

The free rank-four extension \(\mathcal R=\Lambda[A]/(A^4-t^{-1})\) reduces to \(E\) modulo \(\mathfrak m\). The vanishing proved above survives any orientation-preserving re-marking since all exterior attachments give zero and the two matching closures pair with determinant \(\pm(u-1)\), a unit of \(E\). Framing contributes units. Hence each qualifying ball in II contributes both coefficients in \(\mathfrak m\mathcal R\). Simultaneously expanding \(h\) disjoint balls and normalizing gives \(V_K\in\mathfrak m^h\mathcal R\cap\Lambda=\mathfrak m^h\) by freeness. This replaces the lifting step of II including in characteristic two.

For inputs failing order \(h\), at most \(h-1\) old qualifying balls can be disjoint. II's multiplicity proposition now gives \(\sum d_i(K)\le\binom{i+h-1}{i}P_{N+iC_{\mathfrak m}}\) over failing inputs through \(N\). II's two estimates follow verbatim with this substitution, and finite unions follow by addition. Under the stated \(D_4\) finiteness assumption sum over \(1\le i\le4\), discard the finitely many inputs with \(D_4\le M\), divide by \(M P_{N+4C_{\mathfrak m}}\), and send \(N\) then \(M\) to infinity.

In the moving version of [equal.md](equal.md) with \(0<\delta<1/4,\ 0<\rho<1\), take all the above ideals with \(Q\le Y_X=\exp(\kappa(\log_4 X)^{1/\alpha})\) and \(h=\lfloor(\log_2 X)^\delta\rfloor\), using \(\alpha=1+c(1)>1\). For \(\kappa\) small the maximum cost is at most \((\log_3 X)^\rho\). There are \(O(Y_X^2)\) ideals by counting elements of fields of each allowed size, so the sum of the regular-budget errors \(O((\log_2 X)^{4(\delta+\eta)-1})\) for \(0<\eta<1/4-\delta\) is \(o(1/\log_3 X)\). II's common exceptional budgets cost \(O_{S,\delta,\rho}((\log_3 X)^{\rho-1})\) in the mean, as in equal.md. This uses only the two manuscripts and the arithmetic argument above. It supplies no absolute count of Jones units or conclusion about reduced Khovanov rank.
