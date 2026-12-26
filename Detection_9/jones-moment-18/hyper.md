# A single reflected vertex in a double branched cover

This is a candidate argument for [Note 18](target.md) at Jones-Vassiliev-Polynomial `9886e08473f894aaa4a4941c458e15037a510631` plus local Notes 08–17. It concerns ordinary Jones units among oriented classical knots in the three-sphere. I use the notation of [Note 17](../jones-moment-17/curvature17.tex) and the colored expansion of [Note 15B](../jones-moment-15/satellite15.tex). I have checked the algebra below myself.

## Statement

Consider a cyclic vertical stack closed by the vertical trace. Allow arbitrary rational two-string tangles, vertical twists and any number of zero-framed two-parallels of long knots, in any order. The parallels are inserted **along the stacking direction**. There is no restriction on the knots tied into them. For a rational factor let $p$ be the absolute through coordinate at the determinant, as in Note 17. A factor with $p=1$ is a braid.

* With no $p=0$ factor and at least three $p\ge2$ factors, the closure cannot be an ordinary unit.
* If a nontrivial unit admits such a stack, some nontrivial knot has $J_3=1$. In particular the lower exponential rate of the number of oriented prime units of minimum crossing number at most $N$ is at least $(\log 2)/4$. The same estimate holds even with the prime ribbon, genus one, trivial Alexander polynomial and bounded bridge and unknotting number requirements in [Note 15B, Theorem 4](../jones-moment-15/satellite15.tex#L407).

Here is a global consequence. For **each** nontrivial prime factor $P$ of **any** unit take the deck involution on the JSJ tree of $M=\Sigma_2(P)$, using an equivariant torus family. By [Note 17, Theorem 6](../jones-moment-17/curvature17.tex#L742) at least one vertex is hyperbolic. Unless the exponential conclusion above holds, the involution cannot exchange the endpoints of an edge, and one of the following must hold.

1. There is a fixed hyperbolic vertex.
2. There are at least two fixed vertices.
3. The sole fixed vertex is Seifert fibered, the involution preserves fiber orientation there and the branch circle upstairs is a fiber.

In particular, if all hyperbolic vertices are paired and there is exactly one fixed vertex with the fiber-reversing action of Note 17, a single prime unit already implies the exponential conclusion. No invariant torus or special cut is assumed to exist in the original problem. The alternatives do not force exponential growth from an arbitrary unit.

## Two Taylor coefficients and the framing power

Use $x=-t, u=x-1, d=A^2u, s=d^2=-u^2/x, v=1-s$. Remove common powers of $A$ from the tangle brackets. Put $c=A^2 b$ for the second coordinate and $F=a+db=a+uc$. Both $a$ and $F$ multiply under stacking. The reduced trace of a stack is $(F-va)/d$. By [Note 17, §7](../jones-moment-17/curvature17.tex#L390), a zero-framed parallel of $H$ has $a=J_3(H)$ and $F=1$. Thus the parallel factors change the total $a$ by the factor $J=\prod J_3(H)$ and leave $F$ alone.

By the integral Habiro expansion in [Note 15B](../jones-moment-15/satellite15.tex#L290), each $J_3-1$ is divisible by
$$
 X_3-X_1=(t-t^{-1})^2(t+t^{-1}),\qquad X_j=t^j+t^{-j}.
$$
In particular $J=1+j_2u^2+j_3u^3+O(u^4)$ at $x=1$ with $j_2\in8\mathbb Z, j_3\in\mathbb Z$. Both variable conventions give these divisibilities. Also each $J_3$ has value one and derivative zero at $t=1$.

If a rational factor has $p=0$, it is the cup-cap. Cutting there gives a connected sum of individual cap closures. Each parallel closes to the boundary of an embedded strip homeomorphic to a disk and each determinant-one rational closure is the unknot. Determinants multiply, so this case gives no nontrivial unit. Otherwise absorb the braid factors into a total vertical exponent $n$, retaining $k$ rational factors with $p_i\ge2$. Untying all parallels leaves a knot $K_0$ with the same determinant as the original $K$. We assume determinant one throughout the rest of the proof.

Normalize rational slopes by vertical twists to $r_i/p_i\in(0,1)$, retaining the twists in $n$. Use the positive shears of Note 17 §5 starting at $(1,0)$,
$$
 U(a,c)=(a,a+xc),\qquad L(a,c)=(x^{-1}a+c,c).
$$
They represent one crossing each, with removed factors $A,A^{-1}$, respectively. For $L$ this follows by conjugating the inverse $U$ by the coordinate swap in $(a,b)$. Build each pair from $(1,1)$ by reversing subtraction, with the initial $U$ included. Each uses at most $p_i$ letters. All vertical powers may stay in their original slots. Only their total matters to the bracket. A transfer of integer twists between slots need not be used to identify knot types. For the crossing estimate below we **can** place the total twists at one slot, since the reduced bracket up to phase then stays the same and the closure with determinant one is still a knot. Its normalized Jones polynomial is unchanged because a signed monomial ambiguity between knot polynomials is fixed by value one and derivative zero at $t=1$.

Write
$$
 a=\prod a_i,\qquad F=x^n\prod(a_i+uc_i),\qquad D=\prod p_i,
 \qquad B=n+\sum r_i/p_i.
$$
The trace after phase removal is $P_J=(F-vaJ)/u$. In particular $P_1(1)=DB=\pm1$, which implies the $p_i$ are pairwise coprime. We may arrange $DB=1$ by mirroring the whole knot, since the determinant slopes negate. For $k\ge1$ one has $-(k-1)\le n\le0$. Indeed $0<\sum r_i/p_i<k$ and $n=1/D-\sum r_i/p_i$.

Let $e$ be the number of $U$ minus the number of $L$, counting vertical twists with sign, and $w$ the writhe in the untied diagram with the vertical powers concentrated at a single slot. Its reduced bracket is $A^{e-2}P_1$. Up to sign the normalized polynomial in $x$ is $x^{-m}P_1$, where
$$
 m=(e-2-3w)/4\in\mathbb Z.
$$
Indeed writhe normalization multiplies by $(-A^3)^{-w}$ and $A^4=-1/x$. Zero-writhe core diagrams realize each parallel with no writhe change for either choice of strand directions. The two strands may also be treated purely algebraically. Since $J-1$ vanishes twice at $x=-1$, the value and derivative of $P_J$ there equal those of $P_1$, forcing the same normalization. Consequently a unit forces $P_J=x^m$, since $P_J(1)=1$.

Put $R=x^{-m}P_1$, so $R(1)=1$, and let $\ell=R'(1)$. We have the exact identity
$$
 R-1=x^{-m}v a(J-1)/u
 \quad\Longrightarrow\quad
 \ell=D j_2\in8D\mathbb Z.
 \tag{1}
$$
If $\ell=0$, then $D\mid [u^2]R$ as well. In this case the curvature of $K_0$ is $-2[u^2]R$.

## A bound independent of the knots in the parallel slots

Put $L_0=\sum p_i^{-2}$, $\mu_i=a_i'(1)/p_i$ and $T=\sum p_i+k-1$. For a rational leaf $\lambda_i=F_i/a_i$, the identity
$$
 |\lambda_i|^2=v+s/|a_i|^2
$$
of Note 17 determines its logarithm at $x=e^h$ through degree two. Indeed $\log\lambda_i(e^h)=(r_i/p_i)h+(1-p_i^{-2})h^2/2+O(h^3)$, by taking $h$ imaginary and using the real Taylor coefficients. Exponentiating the sum, using $v=1+h^2+O(h^4)$ and $u=h+h^2/2+O(h^3)$, gives
$$
 \ell=\frac D2(k-2-L_0+D^{-2}) + \sum_i\mu_i-m-\tfrac12.
$$
In a word with $b_i$ letters $U$ and $d_i$ letters $L$, the nonnegative coefficients of $a_i$ have exponents from $-d_i$ through $b_i$. It follows that $|\mu_i-(b_i-d_i)/4|\le3(b_i+d_i)/4$. The vertical twists contribute at most $|n|/4$ to the analogous error. With $|w|\le T$ this proves
$$
 \left|2\ell/D-(k-2-L_0+D^{-2})\right|\le3T/D.
 \tag{2}
$$

For $k\ge4$, sort the $p_i$. The first four dominate $2,3,5,7$ since they are pairwise coprime. Thus
$$
 3T/D\le 60/210,\qquad
 L_0<2/3,
$$
the first by monotonicity in each entry and on adjoining an entry, and the second by summing $1/j^2$ for $2\le j\le5$ and bounding the tail by $1/5$. In the other direction
$$
 DL_0\ge2p_3\cdots p_k>3T+1/D .
$$
For the last inequality at four entries, $T\le3p_3+p_4$ by strict ordering and $2p_3p_4-3(3p_3+p_4)\ge4$. Adjoining a denominator $p$ multiplies the lower bound by $p$ while replacing $T$ by $T+p+1$, preserving the strict bound. Hence $L_0-D^{-2}$ lies strictly between $3T/D$ and $1-3T/D$. Equation (2) excludes every integer $2\ell/D$, contradicting (1).

At three entries $T/D\le12/30$, and (2) forces $|\ell|/D<2$, so (1) forces $\ell=0$. Thus
$$
 1-L_0+D^{-2}\le3T/D.
 \tag{3}
$$
The inequality fails for $(2,5,7)$, $(3,4,5)$ and $(2,3,26)$, even on dropping $D^{-2}$. Increasing any entry only increases $1-L_0$ and decreases $3T/D$. Every remaining pairwise-coprime triple is therefore $(2,3,p)$ with $5\le p\le25$.

The positive residues are fixed by $r_i=(D/p_i)^{-1}\bmod p_i$. The following table uses $N=F-va$ and $m=-N'(-1)/N(-1)-1/2$ from the derivative at $t=1$. All entries come from the two displayed shears. For direct reproduction the first step is $(1,1)$, and the recursive steps for $(p,r)$ are $L$ on $(p-r,r)$ if $p>r$ and $U$ on $(p,r-p)$ otherwise. Use $\ell=[u^2](x^{-m}N)$.

| $p$ | $r_1,r_2,r_3$ | $n$ | $m$ | $\ell$ |
|---:|---|---:|---:|---:|
|5|1,1,1|−1|5|0|
|7|1,2,6|−2|−10|24|
|11|1,1,2|−1|−7|24|
|13|1,2,11|−2|1|24|
|17|1,1,3|−1|4|24|
|19|1,2,16|−2|−12|48|
|23|1,1,4|−1|−9|48|
|25|1,2,21|−2|−1|48|

For the only zero, the untied knot has curvature $48$, either by the same expansion or by [Note 17, §6](../jones-moment-17/curvature17.tex#L371). This is not divisible by $2D=60$, contradicting the second consequence of (1).

When $k\le2$, the untied determinant-one closure is an unknot by rational tangle classification. The case $k=0$ is just the two-braid of exponent $\pm1$. Thus $R=1$ and the exact identity in (1) gives $J=1$ since $a(1)=D\ne0$. Each factor of $J$ is then a Laurent unit and hence one by its value and derivative at one. If the original knot was nontrivial at least one core was nontrivial. Note 15B gives the stated count.

## The action on the cover

Use the topological inputs in [Note 17, §§11–14](../jones-moment-17/curvature17.tex#L580), also checked in its [JSJ review](../jones-moment-17/jsjreview.md). Irreducibility, the integral homology sphere condition and the equivariant JSJ family give a tree. If an edge is inverted the argument of §12 gives a two-braid about an arbitrary companion. No graph assumption is needed for the Möbius band or its thickening. This is a stack with a parallel and a vertical braid.

Otherwise the involution has a fixed vertex. Suppose it has exactly one, Seifert fibered with reversed fiber orientation. Its base is a sphere with holes and exceptional fibers of pairwise coprime orders, by the same Mayer–Vietoris argument as in §11. The branch circle lies in this vertex since no boundary component is individually invariant. Thus the base action is a reflection and each exceptional point is fixed. The quotient construction in §§13–14 applies to this vertex alone. Filling the exchanged boundary pairs temporarily gives the folded disk model, with rational slots at the exceptional fibers and possibly an ordinary invariant fiber. The exchange pairs give disjoint rings, each bounding a transverse disk about two straight parallel strands in a separate small ball along the folded rim, away from the rational slots. Restoring the representative of each exchanged subtree replaces those two strands by a parallel of a long knot with framing twists. The representative has one incompressible torus boundary in the sphere, so Alexander's theorem makes the opposite side a solid torus. Its core is the knot being tied in. The meridian identification follows from the trimmed transverse disk exactly as in §14. The graph hypothesis in Note 17 was used to make this core a graph knot. Here the core can be arbitrary. Crucially the ring replacements are along the rim in the stacking direction and the framing changes are vertical twists, precisely the hypothesis above.

If the unique fixed vertex is Seifert with preserved fiber orientation, an invariant fiber meeting the fixed circle is pointwise fixed, hence is the whole circle. This is the third surviving case.

## Limits

The first derivative, lost when taking the modulus in Note 17, is what bounds arbitrary companions here. Note 15B already handled two interlocked bands, and Note 17 handled arbitrary trees of graph-knot parallels. The present argument allows arbitrary companion knots at one cyclic stack. In a larger reflected subtree the shifts of the derivative from different vertices can have different integer multipliers. Equation (1) then provides no divisibility by a single large product of denominators. A closed hyperbolic cover also has no such vertex. Simultaneous norm tests of Note 17 §19 are necessary on every cut, but no choice of a failing cut in these cases has been shown.

This leaves detection and $0<q<\infty$ open. There is no demonstrated strict exclusion against the entire frozen comparison class, no lost minimum crossing or reduced mod-two Khovanov rank value, and no unconditional improvement to prime counts. The counting implication stated above uses actual minimum crossings via Note 15B and requires no assumption of a second unit.
