# Independent review of the integral span argument

**Verdict.** [The integral theorem](integral.md) passes review against the supplied baseline ab17fb76. I checked the adaptations of [the braid construction](quantum.md) and [the three orbit counts](rigidity.md), the auxiliary knots from [Trial 19](../jones-trial-19/quantum.md), and the passage to the integral span. The proof also works within any fixed residue class of the Jones polynomial modulo a finite-index ideal.

The target concerns one finite set of rational primes supporting
```math
 a(K)=|\mathrm{Hom}(\pi_1 Y_2(K),A_5)|
```
for every nontrivial prime classical knot with normalized ordinary Jones polynomial $V_K(t)=1$ identically. The theorem concerns arbitrary classical knots of determinant one. It gives simultaneous **signed** relations in every fixed degree. It leaves the target open.

## Precise statement checked

Let $R_1=\mathbb Z[t^{\pm1}]$, $R=\mathbb Z[t_1^{\pm1},\dots,t_d^{\pm1}]$ and $F_d(K)=\prod_{i=1}^d V_K(t_i)$. Fix $d\ge1$, $r\ge0$, a determinant-one reference knot $J$, and a finite-index ideal $I_0\subset R_1$. Then
```math
 F_d(J)=\sum_{K} n_K F_d(K), \qquad
 \sum_K n_K=1,\qquad n_K\in\mathbb Z,
```
with finite support and with every summand satisfying
```math
 \det K=1,\qquad a(K)=1+120r,\qquad V_K-V_J\in I_0.
```
This gives equality of the two spans in each residue class by taking all reference knots in that class. Dropping the last requirement recovers the proposed theorem. Neither the knots nor the coefficients have to be uniform in $d$ or $I_0$.

## Approximation for an arbitrary reference knot

At determinant one the cover group is perfect. Its nontrivial maps to $A_5$ are onto and occur in free orbits of size $120$ under postcomposition. It suffices to count $r$ surjection orbits of the orbifold group in the double-transposition row, and zero in the transposition and exchanged-factor rows. Indeed an invariant kernel of a cover surjection has a unique induced meridian action in $\mathrm{Aut}(A_5)=S_5$. It is a nonidentity involution by normal generation. A moved kernel gives a surjection to the exchanged-factor group by pairing the two distinct simple quotients. Thus the two zero rows exclude all remaining kernels. This use of [rigidity.md](rigidity.md) needs no projective discrepancy hypothesis.

The inputs of [Roberts–Venkatesh, Lemma 4.1, Theorem 5.1 and Proposition 5.2](https://math.stanford.edu/~akshay/research/full.pdf#page=9) apply on the automorphism quotient. For $S_5$ and $W$ the derived group is respectively simple or a product of two simple factors exchanged by the involution. Every nontrivial normal subgroup contains this derived group, whose centralizer is trivial. The chosen class is one derived-group orbit and generates the full group. The quotient splits with order two. For a class element $c$, any centralizer element differs from a centralizer element in the derived group by a power of $c$, leaving the commutator of lifts with a lift of $c$ unchanged. This checks condition E. For $A_5$ simplicity suffices. Paired tuples have constant lifted product in each row. The resulting alternating degrees grow as $10^n,15^n,60^n$ up to fixed factors.

The extra $S_5$ triple has product $(1234)$ in right-to-left convention, whose square sends $(12)$ to $(34)$ by conjugation. The $G,W$ triples in [quantum.md](quantum.md) use a five-cycle and its nonidentity powers. An untouched generating tail prevents identification by a simultaneous automorphism. Consequently the normal closure of the indicated pure braid projects onto subgroups containing all three alternating groups. Its commutator projects onto their product by simplicity and distinct orders. The finite bracket kernel cuts out a normal subgroup, and loss of any projection would give that simple quotient to a finite linear group of rank at most $2^n$. The bound in [quantum.md](quantum.md) suffices here. Its key estimate is $\lfloor q/\ell\rfloor\le 2\cdot 2^n$ for a hypothetical alternating degree $q$, using $\ell=3$ or $5$ away from the residue characteristic, the diagonal and permutation parts of a monomial Sylow subgroup, and removal of the solvable radical kernel. Thus all three projections survive together for sufficiently large even $n$.

The original plat can be stabilized and its lower matching changed to the shifted matching by a cyclic re-marking absorbed into its braid $\gamma$. Postcomposition then acts on $\rho_H(\gamma)T_H$, whose size is unchanged. For each row the two matching subsets are eventually much smaller than the orbit, with sizes tending to infinity. The required intersections $r,0,0$ are attainable by even permutations, adjusting parity within the destination subset. The inserted pure commutator preserves connectivity and has zero signed crossing sum for each pair. Reversing one strand changes the signs of all its crossings with another strand together, so the writhe is preserved with the orientations dictated by $\gamma$.

At $A^8=1$ the three-strand element is scalar by the two-dimensional calculation in [quantum.md](quantum.md), valid also at loop value zero since $\delta^2\ne1$. The inserted commutator acts identically modulo $A^8-1$. Closure and freeness of $\mathbb Z[A^{\pm1}]$ over $R_1$ for $t=A^{-4}$ give $V_K(-1)=V_J(-1)$ exactly, in addition to the finite congruence. This ensures the perfectness assumption used in the count. In particular the approximation works for any input ideal $I\cap I_0$ of finite index.

## Auxiliary knots and the residue restriction

It suffices to use $u=1+M$, $v=1+2M$ with $M$ a positive multiple of $30$. They are coprime since $2u-v=1$. By [Milnor, §§1 and 3](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnbries.pdf), the double cover of $T(u,v)$ is a homology sphere and its group surjects with central kernel onto the triangle group of orders $2,u,v$. Indeed the triangle group has trivial abelianization by pairwise coprimality, so the commutator of its central extension still maps onto it. A surjection to $A_5$ would kill the central kernel, then kill the order-$u$ and order-$v$ generators since $A_5$ has exponent $30$. This is impossible. Mirror reflection preserves the count and the double cover of a connected sum is a connected sum, giving multiplicativity by free product. Thus $L=T(u,v)\#\overline{T(u,v)}$ has determinant and count one.

Up to inversion of $t$, the [torus formula](https://mathworld.wolfram.com/TorusKnot.html) simplifies over the integers to
```math
 V_{T(u,v)}(t)
 =t^{M^2}\left(1+t^2\left(\sum_{j=0}^{M/2-1}t^{2j}\right)(1-t^{2M})\right).
```
Indeed multiplying the parenthesis by $1-t^2$ gives $1-t^2+t^2(1-t^M)(1-t^{2M})$. In particular $V_T=1$ wherever $t^M=1$, even in rings with nilpotents. Impose the extra divisibility of $M$ by the multiplicative order of the image of $t$ in $R_1/I_0$ (omit this for the zero ring). Then $V_L\equiv1\bmod I_0$.

The displayed polynomial has extreme coefficients $1,-1$ and span $3M$. Hence the reciprocal product $V_L=P_L(t+t^{-1})$ has $P_L\in\mathbb Z[X]$ of degree $3M$ and leading coefficient $-1$, by the monic recurrence for $t^k+t^{-k}$ in $t+t^{-1}$. For any finite list of values $x$ in an algebraic closure of a finite field, lift each to a root of $t^2-xt+1$. These roots are units of finite order. Further multiplying $M$ to accommodate all orders gives $P_L(x)=1$ throughout the list, including characteristic two and repeated roots. This proves the avoidance property while retaining the extra congruence.

## Finiteness and separation

With $S_Y$ as in [integral.md](integral.md), write $s=\deg P_L$ and $a=\mathrm{lc}(P_L)$. The formal resultant is
```math
 \mathrm{Res}_{s,d}(P_L,S_Y)=a^d\prod_{P_L(\alpha)=0} S_Y(\alpha)
```
with multiplicities. This polynomial identity in the coefficients of $S_Y$ survives a drop of degree even to a nonzero constant. For monic $S_Y=\prod_i(X-x_i)$ the sign $(-1)^{sd}$ converts it to $\prod_iP_L(x_i)$. The leading coefficient $a$ stays a unit in every characteristic.

Let $Q$ be the homogeneous ideal of all the signed forms for the restricted family. If $Y_i$ had no power in $Q$, the quotient localized at $Y_i$ would be nonzero and still of finite type over $\mathbb Z$. A maximal ideal has finite residue field by [Stacks, Proposition 10.35.19](https://stacks.math.columbia.edu/tag/00FZ). Here $S_Y\ne0$ and the avoidance property applied to its roots contradicts the resultant equations. Choose finite expressions for $Y_i^{b_i}\in Q$ and let $B$ be generated over $\mathbb Z$ by the corresponding finite list of specialized $F_d(L)$. Every degree-$D$ monomial for $D=1+\sum_i(b_i-1)$ lies in the selected ideal. Taking homogeneous components before $Y_0=1$ leaves multipliers of degree at most $D-s<D$ after dehomogenization. Factoring a degree-$D$ monomial out of each higher one gives induction over $B$. This makes the specialized symmetric subring finite over $B$. The monic equations for each $x_i$ and $t_i$, with $t_i^{-1}=x_i-t_i$, finish finiteness of $R$ over $B$.

Let $M_r(J,I_0)$ denote the span with all three summand restrictions. It is a $B$-submodule because connected sum with each selected $L$ preserves all three. Consequently $C=R/M_r(J,I_0)$ is a finitely generated module over a Noetherian ring. No ideal property in $R$ is needed. For a maximal ideal $\mathfrak m\subset B$, the quotients $B/\mathfrak m^k$ are finite by their filtration over the finite residue field. Thus $R/\mathfrak m^k R$ is finite as a set. Intersect $I_0$ with the kernels of all substitutions $t\mapsto t_i$ into that ring and apply approximation once. The **same knot** works in each factor, making the product difference zero in this quotient.

The class of $F_d(J)$ therefore belongs to $\mathfrak m^k C$ for each $k$. Its localization belongs to each $(\mathfrak m B_{\mathfrak m})^k C_{\mathfrak m}$ and vanishes by [Krull intersection](https://stacks.math.columbia.edu/tag/00IP). This argument uses no interchange of localization and infinite intersection. A nonzero class would survive at a maximal ideal containing its annihilator. Hence $F_d(J)$ belongs to the required integral span. Evaluation at all ones gives total weight one.

## What this excludes

For $p>5$ one can take $r\equiv-120^{-1}\pmod p$ nonnegative. The same choice works in every degree and residue class. Every polynomial identity of bounded degree in the Jones coefficients valid at determinant one whenever $p\mid a(K)$ holds also at $J$, even if the identity is selected according to $V_K\bmod I_0$. Indeed unused tensor variables specialize to one and each coefficient monomial of degree at most $d$ is a coefficient of a resulting tensor. Arbitrary coefficient arrays of that degree evaluate by finite sums on every polynomial in the finite relation. No division is needed in the ring of the identity. For $p=2,3,5$ the premise is empty by the orbit count.

Taking $J$ to be the unknot transfers identities to the unit polynomial. The signed relation gives no individual knot with $V_K=1$ and $p\mid a(K)$, and its summands may be composite. An assertion only on prime knots, an inequality, or a test of unbounded degree escapes this argument. The missing step for the original target remains control of prime divisors for a single knot satisfying the full Laurent identity.
