# Rational arguments and four entries in the tree estimate

I checked the two proposals against [the target](target.md), [I](../prime-jones-distribution/prime-jones-distribution.tex) (digest as in the target), [the distribution argument](distribution.md), [the quantitative version](dist-review.md) and §§2–4 of [the manuscript](jones-all-genera.tex) with its five-entry estimate. I received the proposed formulas before reconstructing the arguments. Both changes work. The four-entry bound counts the two contributions to a corrected turn separately. We need no bound of that size on the number of their differences.

For a fixed list \(S\) from the target and a fixed \(t\in\mathbb Q\setminus\{0,1,-1\}\), we obtain infinitely many primes \(m>3\) prime to the numerator and denominator of \(t\). For each such constructed prime let \(B_N(t,m,h)\) count knots in \(\mathcal P(S)\) through crossing bound \(N\) for which \(\nu_m(V_K(t))<h\). Using the presentation bound and the insertion and counting results of the manuscript, the two changes together give, for each fixed \(0\le\delta<1/4\),
\[
 \frac1X\sum_{N\le X}
 \frac{B_N(t,m,\lceil(\log^{(3)}X)^\delta\rceil)}{P_N(S)}
 =O_{S,t,m,\delta}\big(1/\log^{(4)}X\big).
\]
The superscripts on logarithms denote iteration. Empty denominators contribute zero. The result applies in particular to each fixed positive threshold by taking any positive \(\delta\). Each \(B_N(t,m,1)\) is at least exponential for large \(N\). The two changes do not require any further claim about the classification of knots from group presentations. I use the manuscript's bound on that count as a dependency.

## Rational marker construction

Take \(|t|>1\) and write \(y=-t=a/b\), \(\gcd(a,b)=1\), \(b>0\). The evaluation is in \(\mathbb Z[1/(ab)]\). Choose a prime divisor of whichever of \(|a-b|,|a+b|\) equals \(|a|+b>1\). It is coprime to \(ab\) and sends \(t\) to \(1\) or \(-1\). At those two points the values are units in \(\mathbb Z\) by normalization and determinant one. Thus \(V_K(t)\ne0\) on the population in question.

Use the even period \(D\) in I, §5.2. To avoid any finite set \(E\) of primes put
\[
 H=\operatorname{lcm}\big(D,\{s-1:s\in E\}\big).
\]
Choose a prime \(q>|a|+b\) with \(q\equiv1\pmod H\). For example, take a multiple \(H'\) of \(H\) greater than \(|a|+b\). Any prime divisor \(q\) of \(\Phi_{H'}(H')>1\) avoids \(H'\) by the constant term. Separability of \(X^{H'}-1\bmod q\) shows that \(H'\) has order \(H'\) modulo \(q\), so \(q\ge H'+1\).

Set \(B=a^2-ab+b^2\), \(F=B a^{q-1}-b^{q+1}\) and
\[
 G=\frac F{a-b}
   =a^q+b^2\sum_{j=0}^{q-2}a^{q-2-j}b^j.
\]
Here \(q\) is odd and \(B-b^2=a(a-b)>0\), hence \(F>0\). Reducing \(F\) modulo the primes dividing \(a,b,B\) shows \(\gcd(F,abB)=1\). Indeed modulo \(a\) or \(B\) it reduces to \(-b^{q+1}\), and modulo \(b\) it reduces to \(a^{q+1}\). Also \(G\equiv q b^q\bmod(a-b)\), so \(\gcd(G,a-b)=1\). This excludes 2 and 3 from the prime divisors of \(G\). When \(ab\) is a unit at either prime, \(a/b\) is \(1\) or \(-1\) there, and the case \(-1\bmod3\) gives \(B=0\bmod3\).

Modulo \(q\) we have \(F\equiv a(a-b)\) by Fermat and \(q\nmid a-b\). The sign of \(G\) equals the sign of \(a\). Thus
\[
 |G|\equiv |a|\pmod q,\qquad 1<|a|<q .
\]
Some prime \(m\mid |G|\) has \(m\not\equiv1\bmod q\), and \(m\ne q\). In \(\mathbb F_m\), the equation \(F=0\) and the coprimalities give
\[
 y^{-q}=y+y^{-1}-1,\qquad
 d^2=-\frac{(a-b)^2}{ab}\ne0,\qquad
 d^2-1=-\frac B{ab}\ne0 .
\]
If \(m\) belonged to \(E\), then \(q\equiv1\bmod(m-1)\), so \(y^{-q}=y^{-1}\) would force \(y=1\). This directly proves that the new prime avoids \(E\).

The prime \(q\) is invertible modulo \(\operatorname{lcm}(D,\operatorname{ord}_m y)\), since \(q\nmid m-1\) and \(q\nmid D\). Take \(\ell>0\) sufficiently large with
\[
 p=\ell q^2+q+1\equiv0\bmod\operatorname{lcm}(D,\operatorname{ord}_m y).
\]
Then \(p\ge10,\ p\equiv1\bmod q,\ \ell\equiv-2\bmod D\). For the row \((-1/p)+(1/q)\), the first box kills the first channel by \(y^p=1\), and the second kills the other channel by \(d^2+y^{-q}-1=0\). The correction \(U_q,U_{-\ell},U_{q^2}\) sends the kernel \((p-q,pq)\) to \((-q^2,p-q)\), then \((-1,-q^2)\), then \((0,-1)\). The old tests see the same reduced row and operations as in I, §5.5. The additional twist by \(D\) supplies the other fiber slope. All cone order and homology requirements of I, §§5–6 hold. The cost \(C=p+2q+\ell+q^2+D\) is fixed once this choice is made.

### One factor per disjoint marker

The lift by Newton iteration in [the earlier review](dist-review.md) is valid since \(m>3\). There is also a direct proof for these rows. For \(u\ge1\) take
\[
 R=(\mathbb Z/m^u)[A]/(A^4-t^{-1}).
\]
The base ring injects by monicity. In \(R/mR\) the elements \(A,d,d^2-1\) are units by the displayed identities. The channel calculation in I, §5.3 works verbatim over this ring, even if it is a product of fields. Turning and twisting use only unit normalizations. Hence the model coefficients vanish in \(R/mR\). In a different orientation-preserving marking all external closures still give zero there, since the change moves to the exterior and framing changes are units. Testing the two crossingless closures suffices, as the determinant of their pairing is \(\pm(d^2-1)\). Thus in every chart each coefficient is in \(mR\).

For \(u\) such balls with disjoint interiors, shrink in product collars if needed and expand all their brackets simultaneously. Every summand contains one coefficient per ball and so lies in \(m^uR=0\). Normalizing the writhe multiplies by a unit. By base-ring injectivity this gives \(\nu_m(V_K(t))\ge u\). Consequently the multiplicity bound of [the distribution review](dist-review.md), equation (1), holds unchanged with \(V_K(t)\). The exponential lower bound for \(B_N(t,m,1)\) follows by imposing the extra unit test \(t\bmod m\) with value one and applying the exponential growth result for that enlarged list.

For \(0<|t|<1\) take \(t^{-1}\) and the list \(S^{-1}\) of inverses in the same rings. Mirroring bijects the original population with this one, preserves crossing number, primeness and determinant, and gives \(V_{\overline K}(t^{-1})=V_K(t)\). This transfers every count. The two test lists need not coincide.

## Four entries suffice

Use the notation and the compact-support obstruction of §§3–4 of [the manuscript](jones-all-genera.tex). For a composing piece \(V\) with \(r\ge2\) children, \(L=2r-2\), let \(q\) now denote the primitive modulo \(L\) of cyclic order \(f\). Under a symmetry preserving \(V\), the transformed turn value is
\[
 q(\phi d,\phi e)=\epsilon q(d,e)+\psi([e])-\psi([d]).
\]
The potential is common to all lifts over \(V\) by deck equivariance. For each incident label \(i\) occurring at an active turn, fix one directed reference tether exiting over \(V\) through \(i\) and define \(p_i\) by summing \(q\) up to and including its first such exit. Allowing either orientation on the active side provides this reference. Use zero at unused labels. Throughout, prefixes sum only turns over \(V\).

Take any occurrence of an active turn \(d\to e\) on the directed first side of a centered triple. Put \(i=[d]\), \(j=[e]\). Let \(a\) sum the preceding visits along that side and \(b\) sum all visits through this turn. Thus \(b-a=q(d,e)\). The following decomposition uses only one reference at a time,
\[
 q'(d,e)=q(d,e)+p_i-p_j=(p_i-a)-(p_j-b).
\]
Every first visit enters through the parent \(0\), and each later visit reenters by the preceding exit label, since the quotient is a tree. Under the symmetry the two prefixes transform as
\[
 a\longmapsto \epsilon a+\psi(i)-\psi(0),\qquad
 b\longmapsto \epsilon b+\psi(j)-\psi(0).
\]
For an empty preceding prefix the entering label is \(0\), so the formula still holds. Equal labels \(i=j\) cause no change to the calculation.

Encode the first deviation by the centered triple with this side directed first, the reference for \(i\), and a bit saying “before”. For the second use the reference for \(j\) and the bit “through”. In matching two such encodings at \(V\), the three lengths locate the median along the directed side by \((d_{12}+d_{13}-d_{23})/2\). Thus a matching carries the indicated visit and label to their counterparts even if that label occurs several times. On the reference, its first exit through this label is carried to the corresponding first exit. The reference sum consequently acquires exactly the potential term of the indicated prefix. The two deviations, each considered separately, are determined up to sign by their encodings. No pair of references is required to be equivariant.

Let \(s_V\) be the number of distinct nonzero deviations up to sign, keeping the two bits separate. Choose real representatives \(y_1,\ldots,y_{s_V}\). To every \(A_v\)-orbit of active **unordered** pairs assign one occurrence in one orientation, using a deck representative at the fixed lift \(v\). Use its difference of signed coordinate vectors as an integral vector \(c(d,e)\), with zero vector for any zero deviation. Extend by deck invariance and by negation on reversing the **whole vector**. No element interchanges two directions, since its projection to the torsion-free surface group would square to an element fixing two distinct cusp points, hence would be trivial. This gives a consistent alternating assignment even for self-negative residues. Put zero on inactive and repeated pairs. We have \(\|c(d,e)\|_1\le2\) and on each active pair
\[
 c(d,e)\cdot y\equiv q'(d,e)\pmod L .
\]
Another occurrence may split the same value differently. The chosen vector works anyway because \(q'\) is invariant under \(A_v\) and alternating. One must make this choice per pair orbit, since independently choosing a decomposition in every triangle need not produce a cochain.

For each centered triangle in \(Y_v\), sum its three vectors cyclically to form a row of \(A\). All three turns are active. The \(p\)-terms telescope, so \(Ay+Lw=u\) for an integral \(w\), where \(u\) records cyclic order \(\pm1\) and each row has norm at most six in \(\ell^1\). If \(w\) were in the real column space, then \(Az=u\) for some real \(z\). Assign \(c(d,e)\cdot z\) to an oriented lifted diagram edge with endpoint directions \(d,e\) and zero on the torus. This descends to \(Y_v\). Its support is finite since distinct directions force the translated edge path between outer leaves to pass through \(v\), which permits only finitely many translates modulo \(A_v\) for each edge type. On noncentered triangles, bigons and monogons the coboundary is zero by alternation. On the centered triangles it equals \(u\). This contradicts the compact-support obstruction in §3.

For \(k=\operatorname{rank} A\), take \(k\) independent columns and append \(w\). A nonsingular minor of size \(k+1\) has nonzero integral determinant. Replacing \(w\) by \(u\) multiplies the determinant by \(L\). Expansion along this last column and Hadamard's inequality give
\[
 2r-2\le(k+1)6^k\le(s_V+1)6^{s_V}.
\]
The argument includes \(k=0\) with the empty determinant equal to one.

Choose one piece with the most children at each occupied depth. For the chosen composing pieces a four-entry type with its bit determines the depth from the first triple. Thus \(\sum s_V\le2b_4\). For the chosen hyperbolic pieces the child-marking four-entry types determine the child depth from their last triple and sum to at most \(b_4\). There are at most \(b_3\) depths. The product of maximum branching numbers, each increased to one if zero, bounds each level size. The hyperbolic bound in §3 and the preceding determinant inequality give
\[
 J\le b_3\exp(O(b_3+b_4))\le\exp(O(1+D_4)).
\]

## Effect on the threshold

In the quantitative argument of [the distribution review](dist-review.md) use \(D_4\le M\) and \(J_0=\lceil\exp(c_0 M)\rceil\) with a sufficiently large absolute \(c_0\). With \(D_{J_0}\le e^{J_0^2}\), the manuscript's presentation count bounds the number of types by \(\exp^{(3)}(A_0 M)\) for an absolute \(A_0\). Set \(T=\log^{(3)}X\), \(M=\lfloor cT\rfloor\) with \(0<c<1/A_0\). The small family has size \(X^{o(1)}\) and is negligible for \(N\ge\sqrt X\) by exponential growth of \(P_N\).

For any integer \(h=h(X)\ge1\) with \(h=o(T^{1/4})\), take \(R=(M/h^4)^{1/(8C)}\) and \(z=1/(2hR^C)\). If \(D_4>M\) then \(W_z>Mz^4=\sqrt{M/h^4}/16\). If \(D_{J_0}>e^{J_0^2}\) then \(W_z>z^{J_0}e^{J_0^2}\ge e^{J_0^2/2}\) for large \(X\), since \(\log(1/z)=O(\log M)\). Equation (3) of that review bounds the numerator's weight divided by \(P_N\) by one at the good budgets. Thus the exceptional budget bound \(O(1/\log R)\) gives
\[
 \frac1X\sum_{N\le X}\frac{B_N(t,m,h)}{P_N(S)}
   =O_{S,t,m}\left(\frac1{\log(T/h^4)}\right).
\]
Taking \(h=\lceil T^\delta\rceil\) gives the stated mean for fixed \(\delta<1/4\). This calculation leaves the endpoint \(\delta=1/4\) open.
