# Independent review of the large-rank span

I checked [forward.md](forward.md) (SHA-256 prefix `1c0dece02015`) against the [baseline](../BASELINE.md), [target](../CONJECTURE.md) and [round question](QUESTION.md). **The C0 claim holds, even with only nonunits on the large-rank side.** For every positive $h,R$, the complex linear span of $\prod_{j=1}^h V_K(t_j)$ over C0 is unchanged on requiring both $\dim_{\mathbb F_5}H_1(\Sigma_4(K))\ge R$ (coefficients in $\mathbb F_5$) and $V_K\ne1$. The nonunit refinement below avoids the constant case of the proposed proof.

## Rank and comparison class

For [the specified braid](../01/adversary.md), at $-1$ the generator matrices are $U(1),L(-1)$, the upper and lower elementary shears. I get
$$
 R(\beta)=\begin{pmatrix}-4992&-3199\\8191&5249\end{pmatrix}
 \equiv\begin{pmatrix}3&1\\1&4\end{pmatrix}\pmod5.
$$
Here $b$ acts by $L(-2)$, so replacing $b$ throughout the commutator by $b^m$ preserves this reduction for $m\equiv1\bmod5$. The fixed space has dimension one. This is the Fox difference space, since constant translations are detected by the alternating sum of three colors preserved by both crossings. Thus double-cover rank is one.

For $10\mid w$ and $w\equiv2\bmod4$, the fourth-cover character on the companion meridian is two. The two double exterior covers map surjectively on homology to their branched fillings and kill boundary homology, by filling the meridian power and lifting the longitude's Seifert surface. Extending by zero gives the surjection onto the two double-cover groups. The cable resultant is $\det(J_m)^2$ since fourth roots map twice each to $1,-1$, giving equality of finite orders and hence rank two. The cable determinant is one. The commutator remains in $[\Gamma_2,\Gamma_3]$ of the pure braid group, with zero writhe. Parallelization preserves this inclusion, so deletion changes the diagram by a fifth augmentation power and leaves the framing fixed. This proves the degree-four tests and the Conway test as in [Trial 24 §4](../../jones-trial-24/direct.md). In its formula (3) the two reduced colors at tenth roots equal color one by [the cyclotomic product](../../jones-trial-23/spectrum.md), whose dependence is through $t^n+t^{-n}$. At $-1$ use determinant one and $V(-1)\equiv V(1)-2V'(1)\equiv1\bmod4$. This checks C0.

## Simultaneous avoidance and nonunity

Fix a place over five and let $L$ be the lcm of the residue orders of the unit arguments, using one for the empty set. These orders are prime to five. Impose $w\equiv2\bmod\operatorname{lcm}(4,L)$, $5\mid w$, $2L\mid m$ and $m\equiv1\bmod5$. In addition choose an odd prime $r\nmid10L$ with a primitive root $z$ of order $r$ satisfying $0<|V_J(z)|\ne1$. Only finitely many roots are excluded since $V_J(-1)=2-\operatorname{tr}R(\beta)=-255$. Require **both** $w,m\equiv1\bmod r$. These are compatible progressions. Fix positive $w$ and retain infinitely many $m$. At $z$, the second Burau generator has distinct eigenvalues $1,-z$, so $b^m$ acts as $b$. The writhe stays two. Therefore the three-braid formula gives $V_{J_m}(z)=V_J(z)$. In (3) the dimension of color $w-1$ vanishes and the reduced color $w+1$ agrees with color two. Evaluation on the unknot fixes the remaining scalar at one. Hence the cable's mirror product takes value $|V_J(z)|^2\ne1$ and is nonconstant.

For a unit argument the residue lifts uniquely among roots of unity of the same order $d$. It suffices to get value one at that lift $y$, since the ordinary Jones polynomial has integral Laurent coefficients. Orders one and two follow from C0. Otherwise (3) reduces the two colors to three and one. At $d=3$ the first dimension vanishes and at $d=4$ the reduced color three agrees with one.

For clarity, set $t=A^{-4}$ in bracket conventions. On two bundles of even width $a$ carrying the Jones–Wenzl idempotent, the positive double crossing in channel $c=0,2,\ldots,2a$ acts by
$$
 \theta_c/\theta_a^2=A^{c(c+2)-2a(a+2)},\qquad
 \theta_j=(-1)^j A^{j(j+2)}.
$$
Indeed the twist on a projector is obtained from $j$ curls and $j(j-1)$ crossings whose turnbacks vanish. Removing the two bundle twists gives the double crossing. Inverting conventions inverts the scalar. Its exponent is divisible by eight. For $a=2$ the splitting is valid at $d\ge5$ since successive projector splittings through four strands use only $[1],\ldots,[4]$, all nonzero. The possible collision of eigenvalues at $d=6$ does not affect this decomposition. Hence $d\mid m$ kills the powered crossings and leaves the unknot value. For a nonunit argument $x$ the same calculation applies at all widths since $x$ is not a root of unity. In each color of (3), $a=w$ or $w-2$ is even. Expanding all powered crossings, including inverses, gives a Laurent polynomial in $x^m$ with fixed coefficients. At argument one it gives the unknot value by $m=0$. The powers are distinct, so finitely many exclusions suffice.

## Recovering one and scope

Avoid the nonzero lifts of all previous roots under $t\mapsto t+t^{-1}$ at each choice. This gives $h+1$ nonconstant, pairwise coprime mirror polynomials $Q_i$. In the coefficients of the monic polynomial $P(X)=\prod_j(X-t_j-t_j^{-1})$, the corresponding tensor is a nonzero scalar times $\prod_{Q_i(\alpha)=0}P(\alpha)$ with multiplicity. A common zero would require $h+1$ distinct roots of $P$. For the top forms the same argument applies to $P-X^h$, forcing all its coefficients to vanish. As in [Trial 23 §3](../../jones-trial-23/quantum.md), reduction by these top forms makes the polynomial ring finite over the algebra generated by the selected tensors alone. Lying over and absence of a common affine zero give a unit expression already in this smaller algebra. Its $R$th power expands into monomials each with at least $R$ mirror sums. Multiplying by any C0 tensor gives the desired span by connected sum, additivity of rank and closure of C0. A nonconstant symmetric Laurent polynomial is a nonunit, so no product used here can become one.

The conclusion forbids separation by vanishing of bounded-degree complex expressions in the Jones coefficients on this whole large-rank C0 family. A linear combination giving one does not supply a knot giving one. Membership of these sums in [C1](../01/VERDICT.md) and [C2](../02/VERDICT.md) is unproved. No implication from the exact identity excluding a C2 knot follows, so the forward score is zero. Detection and finiteness remain unresolved.
