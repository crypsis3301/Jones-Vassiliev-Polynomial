# A stable exclusion for unmarked fourth covers

Round 1 synthesis, starting from [C0](../BASELINE.md) and the local supplement through Trial 24. This is a geometric corollary of the earlier ordinary transfer, with a new family of actual C0 tests. It does not give a new independent constraint on the 5-primary group. Neither [detection nor finiteness](../CONJECTURE.md) follows.

Write $Y_d$ for the cyclic branched cover and $C_w$ for the preferred $(w,1)$ cable. Use $a=\sigma_1^2,b=\sigma_2^2$, $[u,v]=uvu^{-1}v^{-1}$, and let $J$ be the closure of
$$
 \beta=\sigma_1\sigma_2 [[[[a,b^{-6}],a],a],b^{-1}].
$$
For any $s\ge 1$ put $P_{w,s}=C_w(J^{\#s})$, with $w=20$ or $50$.

**Exclusion.** For every classical knot $K$ satisfying $V_K=1$, start at $Y_4(K)$ and allow any finite sequence of the following operations.

* Perform a 7-congruence surgery as in [Trial 22](../../jones-trial-22/a.md).
* Take a connected sum with any lens space whose first homology has order prime to seven.
* Discard any connected summand, or reverse orientation.

No resulting manifold can contain $Y_4(P_{w,s})$ as a connected summand in either orientation. The targets include integral homology spheres for $w=20$ and manifolds with mod-five first Betti number $2s$ for $w=50$. The same exclusion holds starting at $Y_{4\cdot 8^j}(K)$ for every $j\ge0$.

**Proof.** Use the sphere-normalized level-seven odd invariant and write $X(M)$ for its squared modulus. Reduce at a prime over two taking the Jones variable to $x$ where $x^3+x+1=0$ in $\mathbb F_8$. This is possible since $x$ has order seven. The normalized values are integral away from seven by the BHMV coefficient ring in [the transfer proof](../../jones-trial-22/a.md#the-transfer-formula), including the sphere normalization since $\eta^{-1}$ is integral there. By that proof, $2d\equiv1\bmod7$ gives
$$
 X(Y_d(K))\equiv V_K(x^d)V_K(x^{-d})=1
$$
for these powers of two. Nonvanishing survives 7-congruence and reversal by invariance of the squared modulus. It survives discarding a summand by multiplicativity.

For a lens space, write the torus gluing matrix in longitude-meridian coordinates. Its upper right entry is the signed homology order, so modulo seven the gluing factors as lower triangular times $S$ times lower triangular by ordinary elimination. By [Trial 22's torus calculation](../../jones-trial-22/surgery.md#all-odd-moduli), matrices lower triangular mod seven give signed label permutations up to phases, and matrices trivial modulo seven act projectively trivially. Indeed the latter commute on the full space with the shift and the simple-spectrum diagonal multiplier, hence are scalar. All factors lift by elementary generators of $\mathrm{SL}_2(\mathbb F_7)$. The vacuum matrix entry in modulus therefore equals $|q^{ij}-q^{-ij}|/\sqrt7$ for some nonzero labels $i,j$ modulo seven and primitive seventh root $q$. Normalizing by the sphere divides by the same expression with $i=j=1$. The squared ratio is a unit at two because $q$ retains order seven. This proves persistence under lens stabilizations.

For the witness, the [three-braid Burau trace formula](../../../Detection/01-limits/JVP_limits.tex) gives $V_J(t)=t(t+t^{-1}+\operatorname{tr}R(\beta))$, where
$$
 R_1=\begin{pmatrix}-t&1\\0&1\end{pmatrix},\quad
 R_2=\begin{pmatrix}1&0\\t&-t\end{pmatrix}.
$$
At $x$ both generators have order seven, so $b^{-6}$ can be replaced by $b$. Multiplication gives
$$
 R(\beta)(x)=\begin{pmatrix}x^2&x^2+x\\x^2+1&x+1\end{pmatrix}.
$$
Since $x^{-1}=x^2+1$, $V_J(x)=0$. At a primitive seventh root $z$, $w\equiv\pm1\bmod7$ kills one quantum dimension in [Trial 24, (3)](../../jones-trial-24/direct.md). The surviving color is $\pm2\bmod7$, hence has the ordinary reduced evaluation by the cyclotomic expansion. Its prefactor is one by comparison with the unknot. Thus $V_{P_{w,s}}(z)=V_J(z)^s$. Frobenius gives $V_{P_{w,s}}(x^4)=0$, so $X(Y_4(P_{w,s}))$ reduces to zero, proving the claim.

**Actual C0 witnesses.** The bracketed word is a fifth lower central insertion in $P_3$ of writhe zero. The permutation is unchanged and closing $\sigma_1\sigma_2$ alone gives the unknot. [Trial 24, §4](../../jones-trial-24/direct.md#4-prime-knots-satisfying-arbitrary-finite-orders-and-the-exact-specializations) applies verbatim to parallel copies and connected sums, preserving $a_2$ and all Taylor coefficients through degree four. Both windings are multiples of ten, giving the required ten evaluations by the same cable formula and determinant one by $\Delta_{P_{w,s}}(t)=\Delta_J(t^w)^s$. These are nonunits by the computation at $x$. At $t=-1$ the two diagonal entries of $R(\beta)$ are $523491108144795369815040$ and $229480988135246864073217$, so $\det J=752972096280042233888255$ has valuation one at five. For $w=20$ all fourth roots map to one. For $w=50$ the resultant gives $\det(J)^{2s}$ and the two lifted companion pieces surject in first homology onto the sum of two double-cover groups of $J^{\#s}$, as in Trial 24 §4. Their orders agree, giving the claimed ranks. The companion is nontrivial, so these cables are prime by that section.

**Overlap and limit.** The input uses just the seventh-root evaluations beyond C0. The level-five identity and dyadic congruences already hold on all these targets by C0. The earlier exclusion of $L(7,q)$ summands cannot account for the homology-sphere case by a 7-primary homology test. The new stable exclusion follows from the old transfer plus gluing and multiplicativity, so it should not be counted as an independent forward input. For example changing the winding to a multiple of 70 forces the seventh-root evaluation back to one, even with the same companion and fourth-cover homology when the two-adic valuation of the winding is unchanged. The argument yields no restriction depending only on that homology.
