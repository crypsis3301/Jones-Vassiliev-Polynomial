# Exact Jones unity and independence of plat vectors

Strategist's research note. Starting from [Detection 9](../../Detection_9/README.md) at the supplied revision 86ed386 and local work through [Note 27](../jones-moment-27/STATE.json). The target is to prove or disprove that every oriented classical knot $K\subset S^3$ with $V_K=1$ in $\Lambda=\mathbb Z[t^{\pm1}]$ is an unknot. This note proves an arithmetic restriction at **every** bridge presentation and tests the geometric inference it suggests. The test fails even for a prime of minimum bridge number three, determinant one and zero curvature. The target remains open.

## What the quantifiers permit

If $m$-triviality means $V_K\equiv1\bmod m$ coefficient by coefficient, a fixed $K$ has $V_K=1$ exactly when this holds for unbounded $m$. Every nonzero coefficient of $V_K-1$ bounds such $m$. Allowing $K$ to vary destroys the inference. If $m$-triviality means agreement with the unknot on finite type invariants through degree $m$, agreement for arbitrarily large $m$ for a fixed knot implies exact unity by the Jones Taylor coefficients. Jones unity alone does not supply an argument for agreement on the other finite type invariants. [Paper IX](../jones-moment-27/simultaneous-tests.tex) allows changing knots and uses finite quotient rings. The Laurent polynomial ring over $\mathbb Z/m$ is infinite. In particular, agreement at finitely many arguments does not give coefficientwise agreement.

## A two-column obstruction at any bridge number

Present $K$ as a $2b$-plat, $b\ge2$. Write $u=(12)(34)\cdots(2b-1,2b)$, $x$ for its braid translate, $I$ for the ideal of two-row minors of $[u,x]$ in the planar matching basis with phases removed below, and $\bar I$ for its image under $t\mapsto t^{-1}$. Let $n=b-1$, $S=2+t+t^{-1}$ and $H_n(X)=1+X+\cdots+X^{n-1}$. For a Jones unit the following hold.

1. $H_n(S)\in I\bar I$. Over $\mathbb Q[t^{\pm1}]$ the ideal $I$ is the unit ideal. Thus the two columns stay independent at every nonzero complex parameter, including singular parameters of the gluing form.
2. $\Lambda/I$ is a finite ring. If both columns become proportional at $\alpha$ and also at $\alpha^{-1}$ in a field of characteristic $p$, then $p\mid n$. When $S(\alpha)=1$ one even has $p^2\mid n$. For $b=3$ there is **no** such reciprocal pair. Any individual collapse at this width must be at a root of $t^2+3t+1$ split into two distinct linear factors over $\mathbb F_p$, with collapse at only one root.
3. Coefficientwise unity modulo $m$ gives the ideal inclusion in item 1 modulo $m$. The rational conclusion uses actual equality. The residue-field proof below works for $p\mid m$ apart from the $p^2$ refinement, which uses a lift and requires $p^2\mid m$ or actual equality.

### Proof of the integral identity

Use $z=A^{-2}, t=z^2, d=-z-z^{-1}$, so $d^2=S$. With $\ell(P,Q)$ the circle count after gluing two matchings, the reflection matrix is $G_{PQ}=d^{\ell(P,Q)-1}$. A positive or negative letter is $A^{\pm1}I+A^{\mp1}e_i$, where $e_i$ joins the two adjacent points and reconnects their partners, multiplying by $d$ if already paired. Letters preserve $G$ because $e_i$ is self-adjoint and $e_i^2=d e_i$. This is the [Note 10 plat convention](../../Detection_9/jones-moment-10/explore.md).

Replace basis vector $P$ by $z^{\delta(P)}P$, with $\delta(P)=b-\ell(P,u)\pmod 2$ in $\{0,1\}$. A re-pairing without a loop changes $\delta$ by one. Indeed every planar matching pairs odd to even, and the permutation of even partners changes by a transposition. A letter divided by $A^{\pm1}$ therefore has entries in $\Lambda$ and inverse there, also in the loop case. Use these normalized letters for $x$. In this basis the form matrix $G'$ has entries $z^{\delta(Q)-\delta(P)}G_{PQ}$, of uniform parity $n$ in $z$ by the same permutation sign formula. Consequently all its two-row, two-column minors lie in $\Lambda$. At $S=1$, $d=\pm1$ and the permutation sign formula makes $G'$ rank one. All those minors are divisible by $S-1=t^{-1}(t^2+t+1)$, by monic division.

Write $B=[u,x]$. The two diagonal entries of $\bar B^t G'B$ are $d^n$. Off diagonal we have the knot bracket up to a signed monomial phase in $A$ and its conjugate. Cauchy–Binet twice, dividing each two-row minor of the form by the universal factor, gives

$$
\frac{S^n-V_K(t)V_K(t^{-1})}{S-1}\in I\bar I.
$$

For exact unity the quotient is $H_n(S)$. For unity modulo $m$, $S-1$ is still a non-zero-divisor since its leading coefficient is one.

### Proof over fields

First, $t=1$ never gives proportionality for a knot in any characteristic. Set $A=1$, $d=-2$ and place the tensor $e_0\otimes e_1-e_1\otimes e_0$ on each pair in increasing endpoint order. The letter $1+e_i$ swaps the two tensor factors. On an adjacent pair this is negation, and on different pairs it follows from the two-by-two determinant identity $[13][24]=[12][34]+[14][23]$ on four ordered endpoints. The translated tensor is thus up to sign the tensor of the permuted pairing. It differs from $u$ since the closure is connected. Color the endpoints with opposite bits on each pair of $u$ but the same bit on one pair of the other matching. This component is $\pm1$ for $u$ and zero for the translate, which itself is nonzero.

A common zero of $I$ over characteristic zero has $S(t)=\zeta$ with $\zeta^n=1,\ \zeta\ne1$. The two roots of
$$
T^2+(2-\zeta)T+1
$$
are conjugate over $\mathbb Q(\zeta)$. Otherwise the discriminant gives $y\in\mathbb Q(\zeta)$ with $y^2=1-4/\zeta$. Then $y\bar y-4$ is an algebraic integer all of whose conjugates are real in $[-1,1]$, since complex conjugation commutes with the cyclotomic automorphisms. Its norm forces it to be $0,1$ or $-1$. Zero would give $\zeta+\zeta^{-1}=1/4$, impossible for an algebraic integer. The endpoints force $\zeta=\pm1$, for which $-3$ and $5$ are nonsquares over $\mathbb Q$. This proves conjugacy.

Thus $I$ and $\bar I$ would vanish together. The product condition would force a multiple zero of $H_n(S)$, impossible since the roots of $H_n$ are simple and $S'=0$ only at $t=\pm1$, where $S=4,0$. Hence $I$ contains a nonzero integer by clearing denominators. Also $t^{n-1}H_n(S)$ is monic with constant coefficient one, proving finiteness.

In characteristic $p$ the same multiple-zero argument for simultaneous reciprocal collapse forces $p\mid n$, since $t=1$ is excluded above and $S(-1)=0$. For $S(\alpha)=1$, $\alpha$ is a primitive cube root, as $p=3$ would give $\alpha=1$. Lift it to $\omega$ in $\mathbb Z[\omega]$, $\omega^2+\omega+1=0$, and localize at the prime above $p$ specified by $\omega\mapsto\alpha$. Both ideals evaluate into the maximal ideal. That ideal is generated locally by $p$ because the polynomial modulo $p$ is squarefree. Evaluating $H_n(S)$ gives $n\in(p^2)$ there. This forces $p^2\mid n$. For $n=2$ the only possible reciprocal collapse would have $p=2$ and $S=1$, now excluded. A nonsplit quadratic has Frobenius-conjugate roots, proving the last assertion.

## Geometric test and its failure

A pair of cancelling bridge disks makes the plat perturbable down one bridge. Moving their two boundary arcs simultaneously to consecutive arcs $(1,2)$ and $(2,3)$ leaves each vector primitive by invertibility of braids and gives disjoint matching supports. Their minors generate the unit ideal. Simultaneous braid changes preserve this ideal, as do phases after adjoining $A$ (a free faithfully flat extension of $\Lambda$). This motivates the converse test. Does integral independence plus the surviving geometric hypotheses force such disks?

**No.** Use the following single six-plat, with words read from top to bottom, $[a,b]=aba^{-1}b^{-1}$,
$$
 D=(\sigma_1\sigma_2)^3,\qquad h=D^2,\qquad
 k=\sigma_3\sigma_2\sigma_4\sigma_3,\qquad E=\sigma_2\sigma_4,\qquad
 W=[h,[h,khk^{-1}]]E.
$$

The prefix is pure and $E$ connects the caps in one cycle. The [exact check](plan.py) uses the [Note 13 bracket recursion](../../Detection_9/jones-moment-13/redcheck.py) and gives writhe $2$, least and greatest Jones terms $-t^{-14},t^{22}$, and
$$
 \left(\left.(t\partial_t)^j V(t)\right|_{t=-1}\right)_{j=0}^3=(1,0,0,0),
$$
where differentiation precedes evaluation. In particular the determinant is one and logarithmic curvature zero. The knot is nontrivial, has bridge number at most three and cannot be two-bridge since every nontrivial two-bridge knot has determinant greater than one. It is prime by Schubert's bridge formula and determinant multiplicativity, since a composite would have two nontrivial two-bridge factors. These are the same topological inputs as [Note 13](../../Detection_9/jones-moment-13/finalmixed.md).

Here is an integral certificate covering **all** specializations of this plat. Use the unscaled $A$ basis ordered
$$
 (12)(34)(56),\ (12)(36)(45),\ (14)(23)(56),\quad
 (16)(23)(45),\ (16)(25)(34).
$$
Let $\rho(w)$ act on a column by reading the word from left to right. Set
$$
 f=(-d,1,1,-d,d^2-1)^t,\qquad v=A^2\rho(E^{-1})u.
$$
The five columns of $\rho(h^{\pm1})-A^{\mp12}\mathrm{Id}$ belong to the Laurent line generated by $f$, checked for both signs in the script. Hence the prefix of $W$ sends $u$ to a vector in the span of $u,f,\rho(k^{-1})f$. It is nonzero over every field by invertibility. If the full pair becomes dependent then $v$ must lie in this same span. The four-row minor of
$[u,f,\rho(k^{-1})f,v]$ on rows $1,2,4,5$ is $-A^8(1+A^8)$. At $1+A^8=0$, coordinates two and five of $\rho(W)u$ reduce to the integers $9$ and $8$. These cannot vanish together in any field. Thus the ideal of the original pair is the unit ideal, since any proper ideal would be in a maximal ideal. Run `python3 -IB jones-moment-28/plan.py` at the workspace root.

## Ranked decision

1. **If continuing on plats, retain the exact coefficient and look for a geometric reduction of the braid word with both cap systems marked.** An actionable sufficient step is to deduce cancelling bridge disks on a minimum bridge presentation from exact unity for $b\ge3$. Such a reduction contradicts minimality, and two-bridge knots are handled by determinant. The integral obstruction above tests a necessary feature of this step. The missing information concerns actual disk systems. The test example disproves the converse even when strengthened to all fields for the displayed minimum presentation. A proof using every presentation simultaneously would still have to control that extra quantifier.
2. **Retire a descent based on the ideal alone.** At a single primitive two-string patch [Note 26](../../Detection_9/jones-moment-26/arith.md) already admits a formal exterior. Here both sides genuinely come from braids and the two-column ideal is as strong as possible on a prime meeting the determinant and curvature hypotheses. Additional instances of that one test cannot prove that the given presentation is perturbable.
3. **Do not replace exact unity by a moving sequence of $m$-trivial knots.** This changes the knot quantifier. No proof here turns such a sequence into a fixed exception.

The new result relative to the notes consulted is an exact restriction on hypothetical exceptions, plus a specific failure of an attempted geometric inference. No exclusion relative to all earlier tests, proof of detection, or new count is claimed. The proof and check are self-reviewed.
