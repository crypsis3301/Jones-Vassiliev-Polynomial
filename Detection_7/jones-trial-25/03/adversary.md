# Rank two in C2 on 86 crossings

The [frozen tests](../BASELINE.md) with [F1](../01/VERDICT.md) and [F2](../02/VERDICT.md) still allow a three-bridge presentation with
$$
\dim_{\mathbb F_5} H_1(\Sigma_4(L);\mathbb F_5)=2.
$$
This refutes vanishing as a consequence of C2. The knot has nonconstant Jones polynomial, so the implication from the exact identity remains open.

## Construction

Use the [second round's conventions](../02/adversary.md) and the coordinator's suggestion to lower the depth of the conjugator by using caps at both ends. Let
$$
g=[\sigma_2^2\sigma_4^2,\sigma_3^{-2}],\qquad
D=(\sigma_1\sigma_2)^3,\qquad E=\sigma_2\sigma_4,\qquad
L=\operatorname{plat}_6(gD^{10}g^{-1}E).
$$
The commutator is $aba^{-1}b^{-1}$. Read from top to bottom, with $\sigma_i$ passing strand $i$ over $i+1$. Pair adjacent sites $(12)(34)(56)$ at both ends. The bottom pairs transported up through the permutation are $(13)(25)(46)$, giving a single cycle with the top pairs. Orient the strands at the top by $+--++-$ with $+$ downward. The pure conjugator preserves these signs at its exit. Each $D$ has oriented writhe $-2$ and $E$ has writhe two. Thus the diagram has writhe $-18$ and $12+60+12+2=86$ crossings.

## Jones tests

Use $t=A^{-4}$, $\delta=-A^2-A^{-2}$ and $\sigma_i=AI+A^{-1}e_i$ in the bracket representation. Write $M=A^6D$ for a writhe-normalized twist. The relations $e_i^2=\delta e_i$ and $e_i e_{i\pm1} e_i=e_i$ give $Me_j=e_jM=e_j$ for $j=1,2$ by expansion. Modulo these turnbacks $M=A^{12}I$, hence
$$
(M-I)(M-A^{12}I)=0.
$$
If $t^{10}=1$ with $t\ne1$, then $1$ and $t^{-3}=A^{12}$ are distinct tenth roots. Thus $M^{10}=I$. The remaining plat of $E$ is an unknot with two crossings. This proves the root tests including determinant one, using $V_L(1)=1$.

Let $T$ be the top cap state, $B$ the bottom functional including the normalized exterior $E$, and $G$ the bracket action of $g$, written in reading order. Put $N=M^{10}-I$. The adjacent cap on $12$ gives $TN=0$. It also gives $NB=0$ because $D$ commutes with $\sigma_2$ and $\sigma_4$. These cap identities follow from $Me_1=e_1M=e_1$ by first working over the fraction field, hence hold over the Laurent ring. Therefore
$$
V_L-1=T G N G^{-1} B
      =T(G-I)N(G^{-1}-I)B.
$$
At $A=1$ the crossings square to the identity and pure braids act trivially. Thus $N=O(A-1)$. The two entries in the commutator defining $G$ both equal $I$ at one, so $G-I$ and $G^{-1}-I$ have order at least two by subtracting products in opposite orders. The displayed expression has order at least five, also in $t-1$ because $dt/dA$ is nonzero at one. This gives the Taylor tests and $a_2=0$ by $V_L''(1)=-6a_2(L)$. The plat has bridge number at most three, so it passes F1 by the [first decision](../01/VERDICT.md). The 86-crossing diagram and determinant one give F2 in all presentations by the [second-round bound](../02/forward-review.md).

## Branched cover calculation

Write $\pi$ for the knot group, $\mu$ for a meridian, $\epsilon$ for the meridian exponent and $H=\ker(\epsilon\bmod4)$. The branched cover group is $H$ modulo the normal closure of $\mu^4$ by filling the lifted meridian. Conjugation by $\mu$ acts on additive characters of this group with fourth power the identity. Over $\mathbb F_5$ it splits into the four eigenspaces for $r=1,2,3,4$.

The characters satisfying $\ell(\mu h\mu^{-1})=r\ell(h)$ correspond to maps
$$
f(xy)=f(x)+r^{\epsilon(x)} f(y),\qquad f(\mu)=0.
$$
Indeed restriction gives such a character since $f(\mu^4)=0$, and the inverse sends $h\mu^j$ to $\ell(h)$ for $0\le j<4$. The eigenspace relation and $\ell(\mu^4)=0$ give the displayed law even when the exponents wrap around. For $r=1$ this map is zero since $\pi$ abelianizes to the meridian. For other $r$ we can normalize $f$ by subtracting a multiple of $1-r^{\epsilon(x)}$, or equivalently quotient the meridian colors by constant colorings.

Use the color $x=f(m)$ for a positively oriented meridian $m$. As an affine map a downward strand of color $x$ sends $z$ to $rz+x$, and an upward strand uses the inverse. The Wirtinger relation acts on the understrand meridian by conjugation with the overstrand meridian or its inverse. Consequently a positive braid letter on colors $(x,y)$ and strand directions $(p,q)$ acts by
$$
(x,y)\mapsto (x+r^p(y-x),x),
$$
and the negative letter acts by $(y,y+r^{-q}(x-y))$. Directions swap in both cases. Inverting the convention for conjugation exchanges $r=2$ and $r=3$ and leaves the count unchanged. Caps impose equality. After removing constants use top colors $(u,u,v,v,0,0)$. The three bottom pair differences for the two basis inputs are

| $r$ | $(u,v)=(1,0)$ | $(u,v)=(0,1)$ |
|---|---|---|
| 2 | $(1,3,3)$ | $(0,0,0)$ |
| 3 | $(4,1,3)$ | $(0,0,0)$ |
| 4 | $(4,1,0)$ | $(1,3,1)$ |

The nullities are $1,1,0$. Summing gives dimension two in cohomology and hence in homology.

Run `python3 -I jones-trial-25/03/adversary.py` for the [finite calculation](adversary.py). It independently evaluates the bracket on noncrossing pairings at $A=2$. Each $e_i$ reconnects two pairs or yields a loop on an existing pair. Closure with $k$ circles contributes $\delta^{k-1}$ before the writhe correction $(-A^3)^{18}$. This yields $V_L(1/16)=8\bmod19$ and $0\bmod59$. In particular every positive connected power has Jones polynomial different from one by multiplicativity.
