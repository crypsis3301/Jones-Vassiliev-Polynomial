# Independent check of fixed Jones fibers and the cable argument

I checked [bounded.md](bounded.md) against [the target](target.md), starting from the supplied baseline 9886e08473f894aaa4a4941c458e15037a510631 and Notes 08–14. I read the candidate proof before reconstructing its steps. **Both conditional implications hold.** There is also a universal lower bound for the growth rate in the tangle construction.

Throughout, knots are classical in \(S^3\) and \(J_n\) is reduced, zero-framed and indexed by dimension. The estimate (Q) would give a bound on \(M(J_3)\) for every fixed \(V=P\) (F), in particular for \(V=1\) (U). Neither boundedness assumption has been established here.

## Unit fiber

The integral expansion used in [Note 14A](../jones-moment-14/zeros.tex) agrees with [Garoufalidis and Lê, §3.2, (11)–(12)](https://arxiv.org/pdf/math/0508100#page=9). The common polynomials \(H_k\) are integral Laurent polynomials and \(X_n-X_j=O(h^2)\) at \(q=e^h\). If \(J_2=1\), then \(H_1=0\), so \(J_3(e^h)=1+O(h^4)\).

By multiplication under connected sum, U forces \(M(J_3)=1\) for each such knot. Indeed \(M(J_3)^b\) stays bounded for all positive \(b\) and integrality gives \(M(J_3)\ge1\). Shift away the Laurent monomial. The leading and constant coefficients have absolute value at least one, so Jensen's formula and the product of the roots put every remaining root on the circle. The second derivative of \(\log(e^h-\alpha)\) at zero is \(-\alpha/(1-\alpha)^2>0\) there, since \(1\) is excluded. The monomial contributes zero to the second derivative. Thus the Taylor estimate precludes roots and forces the remaining signed monomial to equal one. In particular, even without U, any knot with \(V=1\) and \(J_3\ne1\) has \(M(J_3)>1\).

[Kalfagianni and Tran, §§1.1–1.2](https://arxiv.org/pdf/1501.01574#page=1) use \(v=A^{-4}\) and the zero-framed unreduced unknot value \([n]\). Their [equation (3)](https://arxiv.org/pdf/1501.01574#page=11) holds for all positive \(n\) and uses odd extension in the color. Their \((p,q,v)\) become \((\epsilon,p,q)\) in the cable argument. At \(n=2\) only \(1-p,1+p\) occur, so \(J_{p-1}=J_{p+1}=1\) gives the unknot value for both cables. At \(n=3\) the color 1 term cancels on subtraction. Under U the remaining pair of equations in \([2p\pm1](J_{2p\pm1}-1)\) has determinant \(q^2-q^{-2}\). This is nonzero in the rational function field.

Starting from \(J_3=1\), the inputs for \(p=2\) are known. For \(p=2k\) the outputs are \(4k-1,4k+1\). The next inputs \(2k+1,2k+3\) are at most \(4k+1\), and induction covers every odd color. A common truncation of the integral expansion gives
\[
 (q^{n-r}-1)(q^r-q^{-n})=X_n-X_r\mid J_n-J_r .
\]
For fixed \(r\) the Laurent span of a nonzero \(1-J_r\) cannot be at least \(n-r\) along arbitrarily large odd \(n\). This proves the claimed equivalence of U with \(V=1\Rightarrow J_n=1\) for every \(n\), universally over knots. It also proves the stronger implication from \(J_3=1\) under U. Without U, the least odd nonunit color in the proposed witness gives the stated pair of Jones-unit cables by the same determinant test.

## The four-ended construction

At \(A=1\), the standard two-dimensional alternating pairing gives the flip as \(I+E_0\). A loopless tangle therefore specializes to the actual matching tensor up to sign. Each such tensor is nonzero. Two different matchings can be separated by coloring the endpoints of every first-matching pair differently and the two ends of a chosen second-matching edge alike. This also shows regularity and nonvanishing of the proportionality factor there by taking a nonzero coordinate. In color three the specialization uses the symmetric pairing on the three-dimensional module. For a cap and cup the vacuum scalar specializes to 3 up to sign and cannot vanish identically. One may extract it as \(\operatorname{tr}(E_0D)/d\), avoiding any individual spectral projector singularities at 1.

With \(q=A^4\), the adjoint braid relations and cup-cap normalization agree with [Lehrer and Zhang, (1.10)–(1.11) and Proposition 1.2](https://arxiv.org/pdf/0806.3807#page=3) after setting their parameter equal to \(A^2\). The vacuum crossing eigenvalue is \(q^{-2}\). The alternating square at 1 has dimension three and selects \(-q^{-1}\). The remaining eigenvalue is \(q\). The trace weights are \(1,d,d^2-d-1\) since the square has quantum dimension \(d^2\). Planar rotation exchanges the identity and cup-cap and replaces the crossing by its inverse.

I ran [bounded_check.py](bounded_check.py) and separately checked the probe by exact Laurent arithmetic in the planar pairing basis of \(TL_2,TL_4\). The following gives replication details independent of the eigenvalue rotation rule. Use \(\delta=-A^2-A^{-2}\), \(b_i=AI+A^{-1}e_i\), and \(b_i^{-1}=A^{-1}I+Ae_i\). In \(TL_4\) set
\[
 H=(\delta I-e_1)(\delta I-e_3),\quad X=b_2b_1b_3b_2 .
\]
Here \(H\) is \(\delta^2\) times the two color-three projectors. Construct \(S=R(R(X^2)R(X^{-3}))\) on the raw parallels, with \(R\) shifting the eight cyclic endpoints by two positions. Multiply diagrams by joining matched edges and paying \(\delta\) for each closed circle. With \(\lambda=(q^{-2},-q^{-1},q)\) and \(u=(q^{-2},s,t)\) as in the draft, the computed identities were
\[
 H\prod_j(X-\lambda_j I)=0,\qquad
 T_i=H\prod_{j\ne i}(X-\lambda_j I)\ne0,\qquad
 T_i(S-u_i I)H=0 .
\]
I also checked \(R(I)HSH=q^{-2}R(I)H^2\). In \(TL_2\) the same construction with \(H=I,\ X=b_1\) and a one-position shift gives \(R(I)S=-A^{-3}R(I)\).

The two inner rotated factors have cap-cup and crossed connectivity. Their stack has no closed component, and the outer rotation gives identity connectivity. The trace closure with \(D\) is one knot. The ordinary reduced framed trace is \(f(-A^{-3})^N\). After the framing correction any two answers differ by a signed monomial, which is trivial by the value and derivative at 1. The reduced adjoint trace has denominator \(d\) and the three trace weights above. Inverting the variable, passing to a positive integer power, and the framing monomial all preserve Mahler measure.

## Integration and an explicit rate

The distinct squared-modulus means \(1,11,7\) imply only finitely many ties on the circle. Away from these ties and finitely many zeros and poles of the active prefactors, the unique largest term gives the claimed pointwise logarithmic limit. The vacuum is active and has modulus one.

The uniform integrability argument is valid. After clearing the fixed rational prefactors, a monomial of exponent \(O_D(N)\) gives an integer polynomial \(P_N\) of degree \(O_D(N)\) and coefficient mass at most \(C_D^{N+1}\). It is nonzero by knot normalization. The leading coefficient has modulus at least one. For every root \(\rho e^{i\phi}\), including zero with any phase, the squared distance from \(e^{i\theta}\) equals
\[
 (\rho-\cos(\theta-\phi))^2+\sin^2(\theta-\phi).
\]
Thus \(\|\log^-|P_N|\|_2\le\deg(P_N)\|\log^-|\sin\theta|\|_2\), finite even with repetitions or roots on the contour. The mass bound controls the positive part. The log modulus of the fixed denominator is in \(L^2\) by the same estimate and boundedness above. The normalized logs are bounded in \(L^2\), so convergence in \(L^1\) follows from almost everywhere convergence on the probability circle and uniform integrability.

**Additional bound.** For \(R>1,\ 0\le x\le R\) one has
\[
 \log^+ x\ge \frac{\log R}{R^2-1}(x^2-1)
\]
by the chord of \(\tfrac12\log y\) on \([1,R^2]\) and nonnegativity for \(x\le1\). The coefficient masses of \(s,t\) are \(9,7\). For any active nonvacuum term the integrand dominates its positive log modulus. Integrating yields \(\tau\ge\log(9)/8\) if \(s\) is active and \(\tau\ge\log(7)/8\) if \(t\) is active. In every discrepancy family,
\[
 \liminf_{N\to\infty}\frac{m(J_3(K_N))}{c(K_N)}
 \ \ge\ \frac{\log 7}{40}.
\]
Indeed the displayed diagrams have \(5N+O_D(1)\) crossings and the measures diverge, so minimal crossing numbers tend to infinity. This is a conditional lower bound independent of the witnessing tangle.

## Arbitrary boundary size and search scope

Moving an adjacent cup past a strand as a block uses naturality for coevaluation. Repetition puts all chosen matching pairs in consecutive positions without changing either proportionality test. At \(r=0,1\) the invariant space is one-dimensional. Otherwise fix one pair. A path through all the other matching arcs with ends at the two free outputs defines the desired auxiliary pairing. Gluing any loopless realization creates no circles because the actual matching of \(D\) is known. The color-two composite factors through the vacuum of the selected pair.

[Lehrer and Zhang, §1.1, (1.1)](https://arxiv.org/pdf/0806.3807#page=1) states braid surjectivity over the generic field. The pure squares have distinct eigenvalues \(q^{-4},q^{-2},q^2\), so interpolation expresses each braid generator and inverse in its square. Pure braids suffice. Bending legs gives the required Hom space with one common pairing. An invertible braid acting on the full boundary after bending takes that pairing to the specified path pairing and preserves spanning. Thus if every actual auxiliary tangle kills the nonvacuum restrictions on composition, so does every reverse intertwiner. By generic semisimplicity any nonzero restriction to a simple summand splits, a contradiction. The pair projectors are disjoint, and their common image is precisely the matching line. This proves the stated implication for all \(r\), including comparison after a common invertible boundary braid.

The fixed twist-box observation follows by clearing the fixed denominators of the spectral projectors, since the variable eigenvalue powers are signed monomials. I independently reproduced the [modular search](bounded_search.cpp) recurrence in Python using modular inverses, recovering 1,663,544 residues at depth 14 and only twist matches in the inverse-power test. Its positive twist uses \((-q_{\rm code})^a\), corresponding to \(q_{\rm code}=q^{-1}\) in the tangle notation. The rotation formula is invariant under this inversion. Collisions, discarded representatives and the restricted expression class prevent any inference of nonexistence.

**Remaining gap.** The candidate gives no loopless tangle with the required discrepancy, and neither reduction bounds \(M(J_3)\) on any unknown fiber. Even if U held, deducing knot triviality from the full sequence \(J_n=1\) would require further input. This audit gives no unconditional exclusion of a knot or count of prime exceptions.
