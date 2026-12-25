# Connected coefficients in the branched-cover degree

**Claim.** Fix a knot $K\subset S^3$ with normalized Alexander polynomial one. Write $Y_d$ for its oriented $d$-fold cyclic branched cover, $I_d$ for the sphere-normalized Habiro invariant of the closed $Y_d$, and $F_d(q)=I_d(q)I_d(q^{-1})$. Here $d$ is the actual covering degree. For every $n\ge 1$ there are $D_n$ and $a_n\in\mathbb Q$, depending on $K,n$, such that
$$
  [y^n]\log T_1(F_d)=d\,a_n\quad(d>D_n),\qquad y=q-1.
$$
This also holds for $I_d$ alone, with possibly different slopes. The logarithm is formal after Taylor expansion. No single cutoff for all orders is asserted.

## The twisted lift

Use [Garoufalidis–Kricker (GK), Theorems 1 and 2](https://arxiv.org/pdf/math/0107220#page=2). Every $d$ is regular and every $Y_d$ is an integral homology sphere. For the closed manifold their formula is
$$
 Z(Y_d)=e^{\sigma_d(K)\Theta/16}
 \operatorname{Lift}_d\,\tau^{\rm rat}_{\alpha_d} Z^{\rm rat}(S^3,K),
 \qquad \alpha_d=\nu^{-(d-1)/d}.
$$
Here $\nu$ is the Kontsevich integral of the zero-framed unknot. Use the rational invariant normalized to one on that unknot, the lifted surgery framings and the unit-framed unknot denominators of [GK §2, (2), Remark 2.1 and Theorem 3](https://arxiv.org/pdf/math/0107220#page=4). The displayed signature factor accounts for the framing defect. The alternative wheeled formula of §7 concerns the pair with the lifted branch knot. We keep the twist of Theorem 1.

Write $Z^{\rm rat}=(W,s)$, with $W$ the equivariant linking matrix. By [GK Definition 3.1 and Theorem 6](https://arxiv.org/pdf/math/0107220#page=7),
$\det W(t)=\det W(1)=\pm1$. Thus $W(z)$ is nonsingular Hermitian throughout the unit circle and has constant signature, giving $\sigma_d(K)=0$. Also $W^{-1}$ is Laurent polynomial. The integration in GK §2.1 only needs this inverse to glue the substantial part of the integrand, whose beads are already Laurent polynomials. Hence $s=\exp_\sqcup C$ for a series $C$ of connected trivalent graphs with Laurent polynomial beads, finite in each vertex degree. See also [GK on boundary links, Remarks 7.6–7.7](https://arxiv.org/pdf/math/0105028#page=62).

**Matrix correction.** [GK Definition 4.5](https://arxiv.org/pdf/math/0107220#page=12) inserts a factor
$\psi(W(te^u)W(t)^{-1})$ before pairing with $\alpha_d$. It equals one. To see this even with $t,u$ noncommuting, put $z=t e^{b u}$ for a central parameter $b$ and $A=W(z)W(t)^{-1}$. Work in formal series in the number of $u$'s, taking the matrix trace modulo cyclic rotations of words as in [GK on boundary links, (10) and the discussion following it](https://arxiv.org/pdf/math/0105028#page=30). By termwise differentiation of the log and cyclicity,
$$
 \frac{d}{db}\operatorname{tr}\log A
 =\operatorname{tr}\big((\partial_b W(z))W(z)^{-1}\big)
 =\left[u\left.\operatorname{tr}\big(tW'(t)W(t)^{-1}\big)\right|_{t=z}\right]_{\rm cyc}=0.
$$
Indeed $z'=zu$. In differentiating $z^k$ and multiplying by $z^j$ from an inverse entry, rotation gives $k$ times the class of $u z^{k+j}$, also for negative $k$ by differentiating $z^{-1}$. The ordinary one-variable trace vanishes by the determinant derivative formula. At $b=0$ the log is zero. Thus $\exp(-\tfrac12\operatorname{tr}\log A)=1$ at $b=1$. The lift itself forgets the matrix (GK §5.1, p. 17).

**Graph correction.** Fix a cutoff of $2n$ trivalent vertices. Expand each connected graph of $C$ through that cutoff into monomial labels $t^{m_e}$. By vertex holonomy, arrange that a chosen spanning tree has only labels $1$. The remaining exponents are the signed sums around the fundamental cycles. Choose $D_n$ at least the largest absolute value of all these sums, taking zero for an empty list. Write $C_0$ for the sum through the cutoff of the terms whose remaining exponents are all zero, erasing their trivial beads.

After the matrix correction disappears, the twist substitutes $t\mapsto te^u$ and pairs all new $u$-legs with the legs of $\alpha_d$. Such operations never remove an old trivalent vertex. Each old edge becomes a subdivided path, with the same total exponent of $t$ along it. Pairing attaches new branches at subdivision vertices and leaves these paths intact. Consequently the old cycles with their signed sums still exist, even if the pairing joins several components. An admissible labeling for the lift requires each such sum to vanish modulo $d$, since the label changes by the bead exponent along a path. This is the coloring rule of [GK §5.1](https://arxiv.org/pdf/math/0107220#page=15) and the spanning forest computation in [the proof of Theorem 7](https://arxiv.org/pdf/math/0107220#page=21). For $d>D_n$ any summand containing an old component with nonzero cycle sum therefore contributes zero.

All remaining old components have labels $1$ after the initial holonomy moves, so substitution adds no legs. Only the leg-free part of $\alpha_d$ pairs with them, and that part is one. Indeed $\nu$ corresponds to the exponential of wheels with legs by [GK §4.2](https://arxiv.org/pdf/math/0107220#page=10). In the product transported from the skeleton, PBW reordering via STU can merge two legs into one but cannot remove the last leg. Thus every positive power of $\nu-1$ still has positive leg count in each term, which proves the assertion for the binomial expansion of $\alpha_d$ as well.

For a graph with all labels trivial there are exactly $d$ independent choices per connected component in the lift. Applying this to the disjoint-union exponential gives
$$
 Z(Y_d)=\exp_\sqcup(d C_0)\quad\text{through }2n\text{ trivalent vertices},\qquad d>D_n.
$$
This proves the zero intercept directly at the level of connected diagrams. It avoids treating the varying twist as a constant.

## From LMO to the Taylor series

For an integral homology sphere $Y$, the normalized closed LMO invariant agrees with the Århus integral used by GK (Remark 2.1). By [Kuriya–Lê–Ohtsuki, Theorem 1.1](https://arxiv.org/pdf/1005.3895#page=2) the homology-order factor is one. [Habiro–Lê, Proposition 1.9 and §1.3.5](https://arxiv.org/pdf/1503.03549#page=9) identify
$$
 T_1(I_Y)\big|_{q=e^x}=W_{\mathfrak{sl}_2}(Z(Y))
$$
with the weight map a ring homomorphism. See also [Habiro, Theorem 12.6](https://arxiv.org/pdf/math/0605314#page=41). The constant term is one, and $2j$ trivalent vertices have weight proportional to $x^j$. Thus the weight map commutes with the formal log and the last diagram identity gives linearity through $x^n$. For $F_d$ add the logarithms at $x$ and $-x$, then substitute $x=\log(1+y)$. This fixed substitution uses only orders through $n$ and preserves the factor $d$. Inversion of the quantum parameter interchanges the two factors. No weight for a framed TQFT trace is chosen in this argument.

**Consequence for [the proposed test](strategy.md).** If for some fixed $N\ge1$ every Taylor coefficient of $F_{Nh}$ is polynomial in the positive integer $h$, the same holds for its logarithm. A polynomial equal to $Nh\,a_n$ on a tail is equal to it everywhere. Thus $T_1(F_{Nh})=T_1(F_N)^h$ for all positive $h$, and Taylor injectivity gives the same identity in the Habiro ring. This implication requires the polynomial hypothesis. The lift alone supplies no rank bound or deduction of Alexander unity from ordinary Jones unity.
