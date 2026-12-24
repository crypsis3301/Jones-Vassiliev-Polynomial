# Equal integral spans at every prescribed icosahedral count

This is a global consequence of [the monodromy argument](quantum.md) and the [three-target calculation](rigidity.md) at ab17fb76. It extends the [signed tensor test](explore.md) in the directions of integral coefficients, arbitrary prescribed counts and arbitrary reference knots of determinant one. It does not impose Alexander polynomial one or primeness on the resulting sums of knots.

## Theorem

Fix any $d\ge1$. For a classical knot $K$ put
```math
                 F_d(K)=\prod_{i=1}^d V_K(t_i)
                 \in R=\mathbb Z[t_1^{\pm1},\ldots,t_d^{\pm1}].
```
In particular this uses **one and the same knot** at every tensor position. For each nonnegative integer $r$ let $M_r$ be the additive integer span of these Laurent polynomials over knots with
```math
           \det K=1,\qquad a(K)=|\mathrm{Hom}(\pi_1Y_2(K),A_5)|=1+120r .
```
Then $M_r$ equals the integral span over **all** determinant-one knots. In particular, for every fixed $r,d$ there are finitely many such knots of that exact count and integers $n_K$ with
```math
                         \sum_K n_K F_d(K)=1.                  \tag{1}
```
Evaluating at $t_i=1$ gives $\sum n_K=1$. Signs are allowed. No one of the knots is asserted to have polynomial one. The conclusion works integrally before any reduction modulo an integer.

It follows that **any** polynomial identity of bounded total degree in the ordinary Jones coefficients, valid for every determinant-one knot of one prescribed count, holds on every determinant-one knot, including the unknot. Coefficients may lie in any commutative ring. One may even use arbitrary arrays on the coefficient positions evaluated on finite supports. To see this for degree at most $d$, lower tensor powers are recovered by putting surplus variables equal to one. Apply the corresponding linear functional to the integral identity for the desired reference knot. For example, for every prime $p>5$ choose $r$ with $p\mid1+120r$. An identity valid whenever $p\mid a(K)$ at determinant one cannot fail at the unknot, even if designed separately over $\mathbb F_p$.

## 1. Approximation at the prescribed count

For any determinant-one knot $J$ and any finite-index ideal $I$ in $\mathbb Z[t^{\pm1}]$, a determinant-one knot $K$ exists with count $1+120r$ and $V_K\equiv V_J\bmod I$.

Here are the details of the adaptation of [the finite-ring construction](quantum.md). Choose a plat for $J$ and raise the bridge count as far as needed by splitting bridges in the diagram. Use the paired top and shifted bottom conventions by absorbing a change of marking into the braid $\gamma$. On $n=2m$ strands, use all three generating orbits $X_G,X_S,X_W$ of [the exact argument](rigidity.md). For each of the three, the normal closure $N$ of $z=(\sigma_1\sigma_2)^6$ has image containing the full alternating group. The verification for $G,W$ is in the finite-ring proof. For $S$ take the triple $(12),(23),(34)$, whose product is a four-cycle with square not centralizing the first transposition. The same paired completion with a generating tail works. The three alternating groups have distinct sizes for large $n$. Hence $N'$ maps onto their direct product. It is pure with zero crossing sums and is the identity in the bracket module modulo $A^8-1$.

Intersect $N'$ with the kernel on the bracket module modulo $I\mathbb Z[A^{\pm1}]$. The joint alternating image survives since each degree grows at least as fast as a positive constant times $10^n$, while the module rank is at most $2^n$. Use the [finite linear group bound](quantum.md). Multiply $\gamma$ on the output side by a member of this intersection. It can move the three sets $\rho_H(\gamma)T_H$ independently to meet $B_H$ in $r,0,0$ points respectively for $H=G,S,W$, by the size and parity argument in [rigidity.md](rigidity.md). Purity preserves the knot connectivity and vanishing pairwise crossing sums preserve writhe for every orientation of the entering strands. The two congruences give $V_K(-1)=V_J(-1)$ exactly and $V_K\equiv V_J\bmod I$. Thus (1) of the three-target calculation gives the prescribed count. This uses genuine knots for each finite quotient.

## 2. A finite module of Laurent polynomials

We need a coefficient ring that preserves the count under multiplication. Use the auxiliary knots
```math
             L_{u,v}=T(u,v)\mathbin{\#}\overline{T(u,v)}
```
for coprime $u,v>1$ both congruent to $1\bmod30$. Each has determinant one and $a=1$ by the [triangle-group argument of Trial 19](../jones-trial-19/quantum.md). The [torus formula and review](../jones-trial-19/aux-review.md) give, up to simultaneous inversion,
```math
 (1-t^2)V_{T(u,v)}(t)=t^{(u-1)(v-1)/2}
                   (1-t^{u+1}-t^{v+1}+t^{u+v}).
```
Both extreme coefficients of the polynomial after division are units. Thus $V_L(t)=P_L(t+t^{-1})$ where $P_L\in\mathbb Z[X]$ has positive degree $s_L$ and leading coefficient $\pm1$.

For every finite list of values $x$ over an algebraic closure of any finite field, some such $P_L$ is nonzero at every listed value. Choose $t$ with $t+t^{-1}=x$ for each. All are nonzero of finite order. Take $M$ a multiple of $30$ and twice all their orders. Set $u=1+M$, $v=1+2M$, which are coprime. At $t^2\ne1$ the displayed formula gives $V_T(t)=1$ and the same for $t^{-1}$. At the two signs use normalization and determinant one. This proves the assertion.

We show that $R$ is finite as module over the ring $B$ generated over $\mathbb Z$ by **finitely many** $F_d(L)$ of this type. Write
```math
           S_Y(X)=\sum_{i=0}^d Y_i X^{d-i},\qquad
           H_L(Y)=(-1)^{ds_L}\mathrm{Res}_X(P_L,S_Y),
```
using formal degrees $s_L,d$. Thus $H_L$ is integral homogeneous of degree $s_L$ in $Y$. With $Y_0=1$ and the remaining $Y_i$ the signed elementary symmetric functions in $x_i=t_i+t_i^{-1}$, we get $H_L(Y)=F_d(L)$.

The homogeneous ideal generated by all $H_L$ in $\mathbb Z[Y_0,\ldots,Y_d]$ contains a power of every $Y_i$. Otherwise on inverting that coordinate the quotient would be a nonzero finite-type $\mathbb Z$-algebra. A maximal ideal gives a point over a finite field by [the Jacobson property and finite residue fields](https://stacks.math.columbia.edu/tag/00FZ). There $S_Y$ is a nonzero polynomial of degree at most $d$. Choose $P_L$ missing its finite list of roots as above. The resultant cannot vanish, even if $S_Y$ drops degree, since $P_L$ retains its full degree. This contradicts the defining equations of the point.

Only finitely many $H_L$ are required for these power containments. Use these finitely many $L$ to define $B$. For some $D$ every homogeneous monomial of degree $D$ lies in the ideal of the selected forms. Use homogeneous multipliers of degree $D-s_L$ by taking degree $D$ components. Setting $Y_0=1$ expresses every monomial of total degree $D$ in the remaining variables as a $B$-linear combination of strictly lower degree monomials after the indicated specialization. Induction shows that $\mathbb Z[Y_1,\ldots,Y_d]$ in $R$ is module finite over $B$. Each $x_i$ satisfies $S_Y$, now monic. Each $t_i$ satisfies $t_i^2-x_i t_i+1=0$, and $t_i^{-1}=x_i-t_i$. This proves the required finiteness.

## 3. Passing from finite tests to an exact integer identity

The additive group $M_r$ is a $B$-submodule of $R$, since connected sum with any $L$ above preserves determinant and count and multiplies $F_d$ by $F_d(L)$. Thus $C=R/M_r$ is a finite module over the Noetherian ring $B$.

Take a maximal ideal $\mathfrak m$ of $B$. For every $k\ge1$, $R/\mathfrak m^k R$ is a finite ring, because $B/\mathfrak m$ is a finite field, the successive ideal quotients are finite modules over it and $R$ is finite over $B$. The simultaneous substitution map
```math
      f(t)\longmapsto(f(t_1),\ldots,f(t_d))
                \quad\text{in }(R/\mathfrak m^k R)^d
```
has finite-index kernel $I$. Apply Section 1 to $J$ and this $I$. We obtain $F_d(J)-F_d(K)\in\mathfrak m^k R$ with $F_d(K)\in M_r$. Thus the class of $F_d(J)$ in $C$ lies in every $\mathfrak m^k C$. After localization this class is zero by [Krull's intersection theorem](https://stacks.math.columbia.edu/tag/00IP). Since this holds at every maximal ideal, the class is zero in $C$. Indeed a nonzero class survives at a maximal ideal containing its annihilator. This proves the claim.

The passage to an exact identity is possible because the additive span is a module. The set of individual polynomials with a prescribed count need not be closed under addition. No step extracts an individual Jones unit. The theorem does not preclude inequalities, a test of degree growing with the input, or an identity required only on prime knots, since the module argument uses connected sums.
