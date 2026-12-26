# Fixed ordinary Jones polynomial, cables and tangles

The starting point is [Experiment 15](target.md), at the supplied baseline 9886e08473f894aaa4a4941c458e15037a510631 plus local Notes 08–14. For classical knots in the three-sphere let \(J_n\) be the zero-framed reduced colored Jones polynomial, with \(J_1=1,\ J_2=V\). Write \(M\) for multiplicative Mahler measure and \(m=\log M\).

The proposed inequality \(M(J_3(K))\le\sum_i([q^i]V_K)^2\) implies both of the following conditions.

* **U.** There is a finite bound on \(M(J_3)\) on the set of all knots with \(V=1\).
* **F.** For every fixed ordinary Jones polynomial \(P\), there is a finite bound depending on \(P\) on \(M(J_3)\) for all knots with \(V=P\).

We prove two conditional implications. U forces **either one** of \(V(K)=1,\ J_3(K)=1\) to imply \(J_n(K)=1\) for every \(n\). F forces every loopless tangle whose ordinary bracket is proportional to a noncrossing matching to have adjoint bracket proportional to that same matching. A failure of the second conclusion constructs knots with a single ordinary Jones polynomial and unbounded adjoint Mahler measure. We have no example of that failure. Neither implication proves U, F, the proposed inequality or unknot detection.

## The unit fiber and the two cable slopes

Assume U. For \(V(K)=1\), apply the bound to every connected power of \(K\). Reduced invariants multiply under connected sum, so \(M(J_3(K))=1\) by integrality. Recall from [Note 14A](../jones-moment-14/zeros.tex) the integral expansion
\[
 J_n=\sum_{k=0}^{n-1}H_k(q)\prod_{j=1}^k(X_n-X_j),
 \quad X_j=q^j+q^{-j},\quad H_0=1.
\]
Since \(J_2=1\), it gives \(H_1=0\) and \(J_3(e^h)=1+O(h^4)\). All nonzero roots of \(J_3\) lie on the unit circle by integrality and measure one. Each such root \(\alpha\) contributes
\(-\alpha/(1-\alpha)^2=|1-\alpha|^{-2}>0\) to the second logarithmic derivative in \(h\) at zero. Hence there are no such roots. The value and first derivative force \(J_3=1\).

Now let \(J_3(K)=1\), allowing arbitrary \(V(K)\). Write \(C_{\epsilon,p}K\) for the cable of winding \(p>1\) and meridional coefficient \(\epsilon=\pm1\). In the convention of [Kalfagianni and Tran, arXiv version, formula (3)](https://arxiv.org/pdf/1501.01574#page=11), write \([a]=(q^{a/2}-q^{-a/2})/(q^{1/2}-q^{-1/2})\), \(L_a=[a]J_a\) for \(a>0\), \(L_{-a}=-L_a\). Then
\[
 L_n(C_{\epsilon,p}K)=q^{\epsilon p(n^2-1)/4}
 \sum_{k=-(n-1)/2}^{(n-1)/2}q^{-\epsilon k(pk+1)}L_{2pk+1}(K)
\]
with step one. The identity is general and does not require the degree hypotheses of their surrounding proposition. For \(p\) even assume \(J_{p-1}(K)=J_{p+1}(K)=1\). At \(n=2\) the right side agrees with the one for the unknot, whose \((\epsilon,p)\)-cable is unknotted. Thus \(V(C_{\epsilon,p}K)=1\) for both signs. The previous paragraph gives \(J_3(C_{\epsilon,p}K)=1\). Subtracting the unknot formula at \(n=3\) yields
\[
 q^{-\epsilon(p+1)}[2p+1](J_{2p+1}(K)-1)
 -q^{-\epsilon(p-1)}[2p-1](J_{2p-1}(K)-1)=0.
\]
The two equations are independent because \(q^2-q^{-2}\ne0\). Hence \(J_{2p-1}=J_{2p+1}=1\). Starting with \(p=2\) and proceeding through all even \(p\) gives every odd color. In the integral expansion one can take a common truncation for \(J_n,J_r\), showing \(J_n-J_r\) is divisible by \(X_n-X_r\) and therefore by \(q^{n-r}-1\) for \(n>r\). Arbitrarily large odd \(n\) force \(J_r=1\) for every fixed \(r\).

This argument also describes a witness without assuming U. If \(J_3(K)=1\) and some color is nontrivial, let \(a\) be the least odd dimension with \(J_a(K)\ne1\). There is one by the divisibility argument. Take the unique positive even \(p\) with \(a=2p\pm1\). As \(a\ge5\), \(p+1<a\). Both cables are Jones units and at least one has nontrivial \(J_3\). Its connected powers already violate every bound in U. In particular U is equivalent to the global implication \(V=1\Rightarrow J_n=1\) for all \(n\).

## A tangle implication from boundedness on each fiber

For a framed tangle \(D\) in a ball with \(2r\) boundary points, denote its ordinary and three-dimensional quantum \(\mathfrak{sl}_2\) tensors by \(B_2(D),B_3(D)\). Take generic parameter throughout. A loopless tangle has no closed components.

**Theorem.** Suppose \(D\) is loopless, \(P\) is a noncrossing matching of its boundary, and \(B_2(D)=f B_2(P)\) for some scalar in the rational function field. If \(B_3(D)\) is not proportional to \(B_3(P)\), then there exist a single ordinary Jones polynomial and knots \(K_N\) attaining it with \(c(K_N)\le 5N+O_D(1)\) and \(m(J_3(K_N))=\tau N+o(N)\) for some \(\tau>0\). Here \(c\) denotes crossing number. In particular F rules out this discrepancy for all \(r\). The same conclusion applies after any common invertible boundary braid.

First the underlying pairing of \(D\) equals \(P\). At \(A=1\) the ordinary bracket of any crossing is the transposition on the two-dimensional space in the alternating form convention. Explicitly the cup-cap is minus twice the antisymmetric projector, so the crossing is identity plus that cup-cap. The tangle gives the nonzero product of alternating forms along its actual pairs up to sign. The matching \(P\) gives another such tensor, so \(f\) is regular and nonzero there. Distinct pairings give nonproportional tensors. One can assign two basis vectors to the boundary points so that each pair in one pairing has different vectors and a chosen unmatched pair in the other has equal vectors.

### Four endpoints

Arrange \(P\) as a top cap and bottom cup, denoted by \(E_0\), and write \(D\) as a two-input, two-output tangle. Put \(q=A^4\) in this section, the inverse of the previous cable variable. Inversion, substitution of a positive power, and monomial framing factors of modulus one leave \(M\) unchanged. Stack tangles by multiplication and let \(R\) denote a planar quarter turn. Write \(X\) for the positive crossing \(A I+A^{-1}E_0\) at color two.

At color two the vacuum and complementary eigenvalues of \(X\) are \(-A^{-3},A\). Put \(\delta=-A^2-A^{-2}\). Rotation acts on the eigenvalues by
\[
 (v,w)\longmapsto(\delta w+h,h),\qquad h=(v-w)/\delta.
\]
At color three the summands of the tensor square have dimensions \(1,3,5\), and the eigenvalues of \(X\) are \(q^{-2},-q^{-1},q\) in that order. The quantum dimensions are \(1,d,c\), with \(d=q+1+q^{-1}\), \(c=d^2-d-1\). These eigenvalues and the cup-cap relation agree with [Lehrer and Zhang, (1.10), (1.11), Proposition 1.2](https://arxiv.org/pdf/0806.3807#page=3) with their parameter squared equal to \(q\). The negative sign is on the three-dimensional summand by specialization at 1. Write a tangle with eigenvalues \((a,b,g)\) as \(x I+y X+z E_0\), where \(E_0\) now denotes the colored cup-cap. Its eigenvalues are \((d,0,0)\). Solving gives
\[
 y=(g-b)/(q+q^{-1}),\quad x=b+y/q,\quad z=(a-x-y/q^2)/d.
\]
Rotation sends \(I,X,E_0\) to \(E_0,X^{-1},I\) respectively, so the new eigenvalues are \((dx+yq^2+z,-yq+z,y/q+z)\).

Use the actual five-crossing tangle
\[
 S=R\big(R(X^2)R(X^{-3})\big).
\]
It has identity connectivity. Before the final rotation the first factor connects the two points at each end and the second permutes the through strands. The ordinary vacuum eigenvalue of \(S\) is \(-A^{-3}\). The three adjoint eigenvalues are \(q^{-2},s,t\), where
\[
\begin{aligned}
 s&=q^{-4}-q^{-2}+q^{-1}+1-2q+q^2+q^3-q^4,\\
 t&=q^{-6}+q^{-1}-q+q^4-q^5-q^6+q^7.
\end{aligned}
\]
The formulas above give these by exact substitution, also checked by [bounded_check.py](bounded_check.py). The squared coefficient norms of \(s,t\) are \(11,7\), so each has modulus strictly above one somewhere on an open arc.

Form the ordinary trace closure \(K_N\) of \(D S^N\) for integers \(N\ge1\). It is a knot by the connectivity just established. Its uncorrected ordinary bracket divided by the unknot bracket is \(f(-A^{-3})^N\), since \(E_0\) selects the vacuum. After zero-framing, every ordinary polynomial in the family differs from every other by a signed monomial. All are identical since \(V(1)=1\), \(V'(1)=0\).

Let \(a_0,a_1,a_2\) be the adjoint eigenvalues of \(D\). Then \(a_0\ne0\) by specialization at 1, where the actual pairing gives the cap and cup on the three-dimensional space. The discrepancy hypothesis means \(a_1\ne0\) or \(a_2\ne0\). Up to a monomial, the normalized colored trace is
\[
 F_N(A)=d^{-1}\big(a_0 q^{-2N}+d a_1 s^N+c a_2 t^N\big),
 \qquad q=A^4.
\]

**Growth in a single parameter.** Put \(u_0=q^{-2},u_1=s,u_2=t\), and \(I=\{i:a_i\ne0\}\). The functions \(|u_i|^2\) are distinct trigonometric polynomials on the \(A\)-circle, since their means are \(1,11,7\). Thus off a finite set one term with \(i\in I\) has strictly largest modulus base and a nonzero finite prefactor. Factoring it out gives
\[
 N^{-1}\log|F_N(A)|\longrightarrow
 \log\max_{i\in I}|u_i(A^4)|\qquad\text{almost everywhere}.
\]
The right side is nonnegative by \(0\in I\) and strictly positive on an open arc by the nonvacuum term.

Here is a justification for integrating this limit. Clear denominators by a single nonzero \(H(A)\) and shift by a monomial so that \(P_N(A)=A^{k_N}H(A)F_N(A)\) is a nonzero integer polynomial of degree \(O_D(N)\). This uses only the ordinary Laurent skein coefficients and rational projection to the three channels. Its coefficient mass is at most exponential in \(N\), so \(N^{-1}\log^+|P_N|\) is uniformly bounded. Its leading coefficient has modulus at least one, giving
\[
 \log^-|P_N(A)|\le\sum_{P_N(\alpha)=0}\log^-|A-\alpha|
\]
with roots repeated by multiplicity and \(\log^- x=\max(0,-\log x)\). For \(\alpha=\rho e^{i\phi}\), \(|e^{i\theta}-\alpha|\ge|\sin(\theta-\phi)|\). Hence the \(L^2\) norm of each summand is uniformly bounded. By the triangle inequality \(N^{-1}\log|P_N|\) is bounded in \(L^2\), and the fixed denominator contributes only \(N^{-1}\log|H|\), also bounded in \(L^2\). Uniform integrability now proves
\[
 m(J_3(K_N))=\tau N+o(N),\qquad
 \tau=\int_{|A|=1}\log\max_{i\in I}|u_i(A^4)|\,d\mu(A)>0
\]
for normalized circle measure \(\mu\). The displayed diagrams have at most \(5N+O_D(1)\) crossings. The minimal crossing numbers tend to infinity since only finitely many knots have bounded crossing number. Consequently even a bound \(m(J_3(K))=o(c(K))\) along each fixed ordinary Jones fiber rules out this discrepancy.

### More endpoints

By applying a common boundary braid, arrange \(P\) into consecutive pairs of points. Indeed an innermost adjacent cup can be moved past other strands as a block by naturality of the braiding with coevaluation. Move it to the left, then repeat on the remaining matching. The braid is invertible for both colors and preserves proportionality in either direction. The cases \(r=0,1\) give no discrepancy by the dimension of the invariant space.

For \(r\ge2\) fix one adjacent pair and regard the other \(2r-2\) endpoints as inputs to a tangle \(W\) with two outputs. Use a pairing of \(W\) joining the other \(r-1\) arcs of \(P\) in a single path between the two outputs. Such a pairing just concatenates those arcs in order. For any loopless \(W\) with this pairing the resulting four-ended tangle is loopless. At color two its tensor is proportional to the separated cap and cup since the chosen pair of \(P\) stays isolated. If no family as in the theorem exists, the four-endpoint assertion forces the same property at color three for each such \(W\).

Here the fixed pairing of \(W\) imposes no linear restriction on its adjoint tensors. Write \(Y\) for the three-dimensional simple module. By bending legs,
\[
 \operatorname{Hom}(Y^{\otimes(2r-2)},Y^{\otimes2})
 \simeq \operatorname{End}(Y^{\otimes r})
\]
in the generic quantum group category. The latter space is spanned by braid images by [Lehrer and Zhang, §1.1 and Proposition 1.2](https://arxiv.org/pdf/0806.3807#page=2). Even the pure braid images span. Indeed \(X^2\) has distinct eigenvalues \(q^{-4},q^{-2},q^2\), so each adjacent \(X^{\pm1}\) is a polynomial in the corresponding pure square. Bending all these pure braid diagrams gives a spanning set with a single pairing. An invertible braid on the full \(2r\)-point boundary sends this pairing to the required path pairing because permutations act transitively on pairings. It preserves spanning and creates no closed components. Thus the needed intertwiners all lie in the span of actual loopless tangles with this pairing.

View \(B_3(D)\) as an intertwiner \(Y^{\otimes2}\to Y^{\otimes(2r-2)}\) with the chosen adjacent pair on its input side. Its composite with every intertwiner in the reverse direction vanishes on the two nontrivial summands of \(Y^{\otimes2}\). By generic semisimplicity this forces \(B_3(D)\) itself to vanish on those summands, since any nonzero restriction to a simple summand admits a left inverse. In tensor form the chosen pair lies in the one-dimensional vacuum subspace. This holds separately for every consecutive pair of \(P\). The projectors on disjoint pairs commute and their common range is the single line generated by \(B_3(P)\). This proves the contrapositive.

## Limited construction search

I first considered fixed twisting, then searched for tangles whose scalar ordinary tensor could be used in the preceding argument. Fixed finitely many twist boxes on a fixed diagram alone cannot give unbounded \(M(J_3)\). Spectral decomposition at each box writes the colored trace as a fixed finite sum of rational functions times variable monomials. Clearing denominators leaves uniformly bounded coefficient mass.

[bounded_search.cpp](bounded_search.cpp) is a modular screen of algebraic two-strand expressions generated by twists, rotation and stacking. It uses \(r=v/w\) for the two ordinary eigenvalues, with \(r(X)=-q^{-1}\), \(r(RT)=(r(T)+d)/(r(T)-1)\). A reciprocal pair gives a product with equal eigenvalues, hence proportional to identity. At a single modular specialization the run with argument 14 kept 1,663,544 distinct finite values and encountered no match of inverse 128th powers except twists. This is a heuristic, since retaining one representative per residue can miss a discrepancy between adjoint tensors of expressions in the same class. It gives no exhaustiveness claim. The proofs above do not use the search. The missing step for this proposed counterexample is a loopless tangle with the specified discrepancy.
