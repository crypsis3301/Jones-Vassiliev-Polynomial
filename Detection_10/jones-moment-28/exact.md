# Contact with the degenerate plat form

Independent proposal, before archive comparison. For every oriented classical knot K in S^3 with ordinary normalized Jones polynomial V_K=1, the target is K isotopic to an unknot. Write K as a plat. At loop value d=1 the plat form on matchings has rank one. Exact equality prescribes the entire norm and vacuum coefficient of the braid-translated plat as functions of d. Try to extract an equality case from the first nonzero layer of this singular Hermitian form by taking a tensor with the conjugate, so that both the vacuum probability and the norm are prescribed. Determine the actual signature and whether the leading length constraint uniquely selects geometric plat vectors, accounting for the ordinary unknots. If it fails, test the *whole* constant-amplitude condition with Laurent-polynomial vectors satisfying the same unitarity and specialization constraints.

## Outcome

For every \(b\ge3\) infinitely many integral Laurent vectors in the \(2b\)-point matching module satisfy the *exact* unit closure identity, the exact braid norm identity and the correct matching specialization at \(x=1\), yet cannot be braid translates even after rephasing. A single forbidden derivative detects them. Thus this approach cannot recover the topology from those data alone. These vectors do not give knots.

The comparison snapshot is [Trial 26](../../Detection_7/jones-trial-26/adversary.md) at sibling revision `86ed386` and the prototype through [Note 27](../jones-moment-27/README.md). Trial 26 uses the same five-dimensional matching space and the unitary pairing at one phase. [Note 18](../../Detection_9/jones-moment-18/explore.md) treats a positivity interval and approximate tests. [Note 17](../../Detection_9/jones-moment-17/gramreview.md) uses a two-dimensional Gram constraint. Here the formal vectors solve a system over the full Laurent ring. The argument below is independent of those results.

## Exact system

Use the Kauffman convention with \(x=-A^{-2}\), \(d=x+x^{-1}\), \(D=d^2\), \(y=-x^2\). Work over \(\mathbb Z[x^{\pm1}]\) with bar sending \(x\) to \(x^{-1}\). For noncrossing pairings \(m,n\) of \(2b\) points put \(G_{mn}=d^{c(m,n)-1}\), with \(c\) the number of circles obtained by gluing. Write \((w,z)=\bar w^t Gz\). Let
\[
 v_b=(12)(34)\cdots(2b-1,2b),\qquad
 u_b=(23)(45)\cdots(2b,1).
\]
Closing \(v_b\) by \(u_b\) gives a single circle.

The braid generators with the scalar removed are \(R_i=I-xE_i\), where \(E_i\) reconnects positions \(i,i+1\), multiplying by \(d\) if already paired. Reflection of the reconnection gives self-adjointness, and \(E_i^2=dE_i\) gives \(R_i^{-1}=I-x^{-1}E_i\). Thus the braid acts isometrically. For any knot plat with these end matchings and Jones polynomial one, absorb the crossing scalars and writhe normalization into the translated vector \(w\). Their product is a signed monomial in \(x\), since the braid exponent sum and oriented writhe agree modulo two. This yields exactly
\[
               (u_b,w)=1,\qquad (w,w)=d^{b-1}.                 \tag{1}
\]
Any standard plat can use the shifted matching by moving a cap endpoint around the others through a fixed braid. We test rigidity even with the extra condition \(w(1)=v_b\).

In width six omit subscripts. The three remaining planar matchings \(z_1,z_2,z_3\) may be ordered arbitrarily. In order \(u,v,z_1,z_2,z_3\), the diagonal entries of \(G\) are \(D\), the six pairings between the first two and last three indices are \(d\), and all other off-diagonal entries are one. At \(d=1\) the radical consists of coordinate sum zero. On
\[
 u-v,\quad z_1-z_2,\quad z_1+z_2-2z_3,\quad
 3(u+v)-2(z_1+z_2+z_3)
\]
the restricted derivative \(\partial G/\partial d\) is diagonal with entries \(4,4,12,-12\). Even tensoring with the conjugate does not give a positive leading term on the whole tensor of radicals, since both signs occur among the products.

## A Laurent solution outside the braid orbit

Set
\[
 T=(1-y^2)(1-y^3),\quad a=-x^{-1}\sum_{j=0}^5 y^j,\quad
 B=x^{-1}y(1+y)(1-y^3),\qquad
 p=(T,T+y^6-1,a,B,B)^t.
\]
Direct multiplication gives
\[
 (u,p)=0,\qquad (v,p)=(D-1)(y^6-1),\qquad
 (p,p)=(D-1)(1-y^6)(1-y^{-6}).                         \tag{2}
\]
For a short check put \(h=T+y^6-1\), \(s=a+2B\), and write \(|f|^2=\bar f f\). Factoring gives
\[
 T=-dB,\qquad h=x^3B,\qquad da=(D-1)x^{-1}B,
 \qquad T-h=1-y^6.
\]
In particular \(ds=-DT-h\). This gives the first two identities. In the Laurent field the same substitution in the norm yields
\[
 \frac{(p,p)}{D-1}= |T-h|^2-|T|^2+|a|^2+2|B|^2-\frac{|h|^2}{D}.
\]
The four terms after \(|T-h|^2\) sum to
\(\big(-D+(D-1)^2/D+2-1/D\big)|B|^2=0\), proving the last identity over the ring.
[exact.py](exact.py) checks all three as Laurent identities by integer convolution.

For each positive integer \(n\), let \(S_n=\sum_{j=0}^{n-1}y^{6j}\) and \(w_n=v+S_np\). The cross terms in \((w_n,w_n)\) contribute \((D-1)(y^{6n}+y^{-6n}-2)\), exactly canceled by \((S_np,S_np)\). Thus (1) holds identically. At \(x=1\), \(y=-1\) and \(p=0\), but
\[
                     [u]w_n'(1)=-8n.
\]
For larger \(b\) append to every matching the same consecutive adjacent pairs \((78),(9,10),\ldots,(2b-1,2b)\). The norm gains \(d^{b-3}\), and the extra pairs simply lengthen the outer connecting arc of \(u_b\) in the closure. Hence (1) and the specialization persist. The same derivative occurs on the padded \(u_3\) coordinate.

## Why these vectors cannot be braids

At \(x=1\) the matching action is the permutation action on products of brackets \([ij]=X_iY_j-Y_iX_j\), orienting each planar pair from odd endpoint to even endpoint. Indeed an adjacent transposition negates an already paired factor. For endpoints in different factors the two-by-two determinant identity gives the original product minus the reconnected product, exactly \(I-E_i(1)\). The planar products are independent. Under lexicographic order with \(X_1>\cdots>X_{2b}\) ahead of the \(Y\)'s, the leading monomial records the left endpoints, which determine the planar pairing by stack matching. Each two-by-two determinant is irreducible, for instance by primitivity and linearity in the variables of its first endpoint. Thus equality up to sign of products implies equality of the underlying matchings.

Consequently if a rephased braid translates \(v_b\) to a vector specializing to \(v_b\), the underlying endpoint permutation preserves this matching. Since \(d'(1)=0\), differentiating any one of \(R_i^{\pm1}\) at one gives, up to sign, \(I-R_i(1)\). The derivative of the vector is a linear combination of the full specialized word and words with one transposition omitted. An omitted transposition changes the final permutation by a single transposition. Hence every term preserves all but at most two pairs of \(v_b\). Resolving the resulting product on just those four endpoints retains all untouched adjacent pairs. The scalar derivative also contributes only \(v_b\). In particular no term has a coefficient on padded \(u_3\), which lacks the first three pairs of \(v_b\). This contradicts the computed derivative.

## Scope

The system (1) is necessary. The specialization imposed in the test selects one endpoint matching. The example shows that even this restricted system admits extraneous solutions in every width from six onward, including after taking the tensor of each solution with its conjugate and imposing the resulting product identities. It does not construct an integral isometry realizing those vectors. It also does not show what happens if one imposes all braid realization constraints, or how to extract an isotopy from an actual braid satisfying (1). No possible counterexample knot has been excluded. The original detection problem remains open here.
