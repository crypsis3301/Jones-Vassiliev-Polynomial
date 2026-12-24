# Full Jones matrices on disjoint sets of switches

The starting revision is `dcdfcce1e3889396c889ecd871b7abbe9cff4740`. The question for all classical knots is whether normalized ordinary Jones polynomial one implies the unknot. The following general rank statement applies to any knot diagram, in particular any hypothetical counterexample. It gives an obstruction to simultaneous unity across switches. It does not prove detection.

## A nested family of nonzero minors

Write \(V_U(t)\) for the Jones polynomial after switching precisely \(U\) in a fixed diagram. All remaining crossing choices are arbitrary and fixed. Let \(A\) be binary interlacement, defined by alternating endpoints on the parameter circle. Choose disjoint crossing sets \(I,J\) of size \(r\) for which \(A[I,J]\) is nonsingular over \(\mathbb F_2\). For \(0\le k\le r\), put
\[
 N=\sum_{j=0}^k\binom rj,\qquad
 m=\sum_{j=0}^k j\binom rj,\qquad
 M_k(t)=\big(V_{S\cup T}(t)\big)_{S\subseteq I,\ T\subseteq J,\ |S|,|T|\le k}.
\]
Then for some integral Laurent polynomial \(P\),
\[
 \det M_k(t)=(t-1)^{2m}(1+t+t^2)^{N-1}P(t),
 \qquad P(-1)\text{ is odd}.
\]
Thus \(M_k\) has rank \(N\) over \(\mathbb Q(t)\). For any two disjoint pools of crossings with cross rank \(r\), selecting such a minor gives the same lower bound on the larger matrix. At \(k=r\) this gives \(2^r\). The assertion also gives the exact valuation \(v_2(\det M_k(-1))=2m\).

If \(V_\varnothing=1\), the matrix
\[
 \big(V_{S\cup T}-V_S V_T\big)_{1\le |S|,|T|\le k}
\]
on the same selected coordinates is invertible by the Schur complement. Hence its nonzero entries contain a perfect matching. In particular if every indicated one-sided switch set yields a unit then at least \(N-1\) distinct two-sided switch sets yield nonunits, with each nonempty row and column used once. More generally an all-unit rectangle in \(M_k\) with \(a\) rows and \(b\) columns satisfies \(a+b\le N+1\) by rank.

## Proof

The full Jones skein difference at one crossing is divisible by \(t-1\) over the Laurent ring in \(y=t^{1/2}\). At distinct crossings the local differences can be expanded independently, giving one such factor at each site. Inclusion-exclusion on rows and on columns is unitriangular in subset order. The resulting entry at \(S,T\) is divisible by \((t-1)^{|S|+|T|}\). This divisibility also holds over the integral Laurent ring in \(t\) by the even and odd splitting in \(y\). This gives the first factor.

At a primitive cube root of \(t\), choose \(y=-e^{\pi i/3}\) or its conjugate. The bracket loop factor \(\delta=-y-y^{-1}\) equals one. Consequently each state has loop weight one and the two normalized local coefficients sum to \(-t^s-y^s=1\) for writhe sign \(s\). All knot values are one. Subtracting the empty row from every other row gives the second factor, coprime to the first.

It remains to establish the odd quotient at \(-1\). Here are the checkerboard inputs of [Detection 16, sections 2 and 4](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/dcdfcce1e3889396c889ecd871b7abbe9cff4740/Detection/16-planar/JVP_planar.tex), with the switch phase as in [Detection 4, paths](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/dcdfcce1e3889396c889ecd871b7abbe9cff4740/Detection_4/08-paths.tex). Let \(B\) be a reduced oriented incidence matrix of the black checkerboard graph. Write \(y^{\sigma_e}\) for the ratio of joining to separating the two black sectors before loop weights. Set
\[
 \Sigma=\operatorname{diag}(\sigma_e),\quad L=B\Sigma B^t,\quad H=B^t L^{-1}B.
\]
At \(y=i\) only one-circle states survive, precisely the spanning trees by planar Euler characteristic. Their weights are a common phase times the products of their edge signs. The signed tree sum is \(\det L\) by Cauchy-Binet. It is odd since \(V_\varnothing(-1)\equiv V_\varnothing(1)=1\pmod2\). Thus \(H\) is defined over the rationals of odd denominator. Modulo two it is symmetric and agrees off the diagonal with \(A\). Indeed \(H\) reduces to the projection onto binary cuts along cycles. If \(d\) records the smoothing around black regions, zero for oriented and one for the other smoothing, then \(A+\operatorname{diag}d\) has kernel the cuts and its sum with the identity has kernel the cycles. This follows by integrating the binary jumps on visits between consecutive arcs of a smoothing as in the cited resolution-space proof. So the projection equals \(1_{\rm mat}+A+\operatorname{diag}d\), with \(1_{\rm mat}\) the identity matrix.

Switching at \(e\) negates \(\sigma_e\) and multiplies the local separating weight at \(y=i\) by a sign \(\eta_e\), since the two local coefficients are \(-t^s,-y^s\). Put \(E=\operatorname{diag}(\eta_e)\) and
\[
 R=(1_{\rm mat}-E)/2+E\Sigma H .
\]
The matrix determinant lemma applied to \(L-2B_U\Sigma[U]B_U^t\), followed by multiplying rows by the local signs, gives
\[
 \frac{V_U(-1)}{V_\varnothing(-1)}
 =\det\big(1_{\rm mat}-2R[U]\big)
 =\sum_{W\subseteq U}(-2)^{|W|}\det R[W].
\]
Here square brackets with one set denote principal restriction. The reduction of \(R\) is symmetric with off-diagonal entries \(A\). Divide the switching matrix by its odd central value, apply the row and column inclusion-exclusions above, and extract \((-2)^{|S|}\) from each row and \((-2)^{|T|}\) from each column. The residual matrix is \(D_{S,T}=\det R[S\cup T]\).

Over \(\mathbb F_2\) the determinant of a symmetric matrix is a sum over loops and disjoint pairs covering the index set. Permutations having a cycle of length at least three cancel with their inverses and squared pair weights equal the original weights. Group by the endpoints \(X\subseteq S,Y\subseteq T\) of pairs crossing between sides. This gives
\[
 D_{S,T}=\sum_{X\subseteq S,\,Y\subseteq T}
 \det R[S\setminus X]\ C_{X,Y}\ \det R[T\setminus Y],
 \qquad
 C_{X,Y}=\begin{cases}
 \det A[X,Y]& |X|=|Y|,\\
 0 & |X|\ne|Y|.
 \end{cases}
\]
The empty determinant is one. Both outer factors are unitriangular on these truncated subset lists. The middle factor is the direct sum of the exterior powers through degree \(k\) of the invertible matrix \(A[I,J]\), hence invertible. This proves the claimed valuation, since \(1+t+t^2=1\) at \(-1\).

## Local diagonal form

The same proof gives an exact diagonal form over \(\mathcal O=\mathbb Z[t^{\pm1}]_{(2,t-1)}\). There are \(\binom rj\) copies of \((t-1)^{2j}\) for each \(0\le j\le k\). In particular the Smith factors at \(t=-1\) over the 2-adic integers are \(4^j\) with these same multiplicities.

Indeed write the inclusion-exclusion matrix of polynomials as \(W F W\), with diagonal weights \(W_{S,S}=(t-1)^{|S|}\) on either side. Modulo the maximal ideal the residual matrix \(F\) reduces to the binary matrix \(D\) above, since we may substitute \(-1\) before reducing modulo two and the discarded central factor is odd. Each leading block through any subset size is invertible. Consequently block elimination by increasing subset size gives \(F=L_0 B_0 U_0\) over \(\mathcal O\), with lower and upper block unitriangular factors and invertible diagonal blocks in \(B_0\). In
\[
 W F W=(W L_0 W^{-1})(W B_0 W)(W^{-1}U_0 W)
\]
the outer factors and their inverses have entries in \(\mathcal O\) by triangularity. Each middle block is a unit matrix factor times \((t-1)^{2j}\). Specialization at \(-1\) is defined because every inverted denominator has odd value there.

## Limit of this test

For one interlaced pair in the three-crossing two-strand braid, take signs \((+,+,-)\), using the first two crossings as the two sets. Braid exponent \(\pm3\) gives determinant three in absolute value, while exponent \(\pm1\) gives the unknot. Here the center and the two individual switches are unknots, and the double switch gives the negative trefoil. This attains the rectangle bound with two rows and one column. The rank requirement holds identically for every signing, so it does not distinguish a unit center from a nonunit. To exclude a hypothetical counterexample by this test would require a further reason that such a center forces a prohibited pattern of other Jones polynomials. No such implication is established.
