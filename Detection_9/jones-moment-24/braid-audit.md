# Independent verification of the correcting braids

I checked [balance.md](balance.md) against [the Round 24 baseline](target.md), using the normalization of Paper I §5 and the tests of Paper IV §1. The calculation passes. For every fixed finite list $S$, choose $M$ as below, independent of $d,n$. In $u=A-1$ put $a=24M$, $D=48M$. For all $d\ge2$, $n\ge1$, closing $H_d^{\pm1}$ against $\beta$ gives knots passing $S$ and of determinant one, with
$$
 V((1+u)^{-4})=1\mp b_d n^d u^d+O(u^{d+1}),
 \qquad b_d=\frac34D^d .
$$
The same leading correction holds for the formal logarithm. The upper sign in the exponent gives the negative coefficient.

## Twist and specializations

Write $p=A^{-2}$, $t=p^2$, $\delta=-p-p^{-1}$. The normalized generators are $-p(1+p e_i)$ with inverses $-p^{-1}(1+p^{-1}e_i)$. Closing one positive crossing on two strands gives $-p(\delta+p)=1$, consistent with the writhe sign.

Here is a separate derivation of (2). Put $C=(1+pE)(1+pF)$, so $Z=t^3C^3$. Left multiplication by $C$ in the ordered pair $(E,FE)$ has columns $(0,p)$ and $(-p^3,-p^2)$. Its characteristic polynomial is $X^2+p^2X+p^4$, hence $C^3$ acts by $p^6$. Right multiplication of this pair by $F$ gives $(EF,F)$, so $Z$ acts by $t^6$ on the full nonidentity diagram ideal. Also $W=\delta(E+F)-EF-FE$ multiplies that ideal on either side by $\lambda=\delta^2-1$. Since $Z-t^3$ belongs to the ideal,
$$
 \lambda(Z-t^3)=(Z-t^3)W=(t^6-t^3)W
 =\lambda t^4(t-1)W .
$$
Cancel in the free Laurent diagram module before specializing. This gives (2), including the annihilating polynomial, over every test ring.

For $t^3\ne1$ a complex root of unity, a common multiple of the orders of $t^3,t^6$ kills the twist by the two distinct roots. In particular $Z^2=1$ at $-1$. At $t=1$ the formula gives $Z=1$. For a finite ring the monic extension adjoining $A^4=t^{-1}$ is free of rank four, injective and finite, and $A$ is a unit. The displayed inverses put $Z$ in a finite group of units even with zero divisors. Take a common even multiple $M$ of the required orders. Identity survives adding strands, conjugation and negative powers.

At a complex primitive cube root, $A^2$ can be chosen to be a primitive cube root by changing $A$ to $iA$ if needed. Then $\delta=1$ and $A+A^{-1}=-A^3=-A^{-3}$. Every closed state weighs one and each normalized crossing, of either sign, has coefficient sum one. The knot evaluation is independent of this choice of fourth root because it is Laurent in $t$. No period of $Z$ is needed there.

## Leading term and closure

At $u=0$, $P_i=1+e_i$ satisfy the symmetric group relations and $R_i=-P_i$. Expanding (2) gives $Z=1-4u(6-P_{12}-P_{13}-P_{23})+O(u^2)$, using $P_{13}=1+E+F+EF+FE$. Conjugation acts on the linear term by the permutation since the constant is the identity. For a pair $p'$ the triple weights of $D_{p'}$ total $4\cdot2-6=2$. The three triples through any given pair have weights $(2,2,2)$ for $p'$ and a permutation of $(2,-1,-1)$ otherwise. Thus
$$
 D_{p'}^n=1+an u(P_{p'}-2)+O(u^2).
$$
For the group commutator use $(AB-BA)A^{-1}B^{-1}$ for its difference from one. The numerator equals $[A-1,B-1]$, so multiplication at $u=0$ computes the leading bracket even with the varying loop value. Scalars drop out. For $x=P_{12},y=P_{23},z=P_{34}$, $x^2=1$ gives $\mathrm{ad}_x^3=4\mathrm{ad}_x$. Hence the degree $d$ term of $H_d-1$ divided by $(an)^d$ is $2^{d-2}[x,y]$ for even $d$ and $2^{d-3}[z,[x,y]]$ for odd $d$. All lower terms vanish.

The pure braid preserves the five-cycle of $\beta$, whose closure destabilizes to the unknot. Subtract this closure first, so only the constant closure functional and $P_\pi$, $\pi=(12345)$, enter. A permutation with $\ell$ cycles has closure value $\operatorname{sgn}(\sigma)(-2)^{\ell-1}=2^{\ell-1}$ on $P_\sigma$ since $\operatorname{sgn}(\sigma)=(-1)^{5-\ell}$. Starting at the image list $(2,3,4,5,1)$ and swapping adjacent entries for each successive letter, the cycle counts for $xy,yx,zxy,zyx,xyz,yxz$ are $1,3,2,4,2,2$. The two traces are $1-4=-3$ and $2-8-2+2=-6$. This proves the stated formula with $D=2a$. In the original variable $h=\log t$, $u=-h/4+O(h^2)$, recovering (5) in absolute value.

If $L_S$ bounds the word lengths of the ten $D_{p'}$, the commutator length recursion $l_{r+1}\le2l_r+2L_S n$ gives at most $4+(3\cdot2^{d-1}-2)L_S n$ crossings including $\beta$. This bound holds for both signs.

## Scope

The fixed-$k$ deduction in [balance.md](balance.md) also checks out. In the $h$ coordinates, integrality follows by differentiating $f'=f(\log f)'$ and the skein induction bounds each degree $j$ by $O_j(c^j)$ for knots. In the projected monoid, if $u+w=s e_d$ and $\pm m e_d$ occur, then $w+(m-1)(u+w)-sm e_d=-u$ is attainable. The triangular vectors give finite index. The finite residue choices and base-$2^d$ expansion cost $O_{S,k}(B)$ since $\sum_{r\le R}2^r<2^{R+1}$ and the higher coordinates obey the same crossing bounds. This proves the fixed-order correction before prime closure. The residue choices provide no uniform bound in $k$. Preserving the corrected coefficients under prime closure requires a separate argument.
