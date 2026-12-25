# An exclusion even when the order of first homology matches modulo the level

Let $d=p^a$, $a\ge1$, and let $r\ge5$ be a prime divisor of $2d-1$ or $2d+1$. As in [the cover proof](a.md), suppose $V_K=1$. If $Y_d(K)$ is $r$-congruent, in either orientation, to
$$
     S^3_{n/(kr)}(C)\ \mathbin{\#}\ L(n',lr),
     \qquad n\equiv\pm d,\quad n'\equiv\pm2\pmod r,
$$
with reduced fractions and $k,l$ nonzero, then
$$
                  c(C)\ge \operatorname{span}V_C\ge (r-3)/2 .
$$
In particular the two lens spaces obtained by taking $C$ trivial are excluded. Their product of homology orders is congruent to $\pm1$ modulo $r$. This matters because surgery of type $r$ preserves the order of first homology up to sign modulo $r$, with order taken as zero for positive rank. To see the last assertion, on a knot exterior $H_1$ has rank at least one. If the rank exceeds one, every filling has positive rank. Otherwise the order after a filling is the torsion order times the absolute value of the image of the slope in the free quotient, including zero. This follows by eliminating the solid-torus generator in Mayer–Vietoris. The two slope classes agree up to sign modulo $r$.

## Proof

By the [prime phase argument](surgery.md) and multiplicativity of normalized invariants under connected sum, in the full cyclotomic reduction modulo $p$,
$$
             [2] V_C(t)[d]=\pm t^b
$$
for some integer $b$. Indeed $d$ represents the inverse of $n'$ up to sign and $[d]$ changes only by a sign under changing representatives up to sign. The same scalar argument applies to this product. Take $t=w^{-2}$ as in [the transfer](a.md). Because $2d\equiv\pm1\bmod r$,
$$
 [d]\,(w^d+w^{-d})=[2d]=\pm1.
$$
Thus $(1+t)V_C(t)$ is congruent to a signed translate $\pm t^u(1+t^d)$ modulo $(p,\Phi_r(t))$, after absorbing $w$ as a power of $t$. A mirrored description gives the same span estimate.

If the span were below $(r-3)/2$, the support on the left modulo $t^r-1$ would lie in a cyclic interval of length at most $(r-3)/2$ measured in **steps**. Its complement has at least three residues. The two vectors of coefficients differ by a constant vector, since $\Phi_r=1+\cdots+t^{r-1}$. There is a missing residue outside the two on the right, so the constant is zero. But the two required residues are $(r-1)/2$ steps apart in the shorter direction, a contradiction.

## Realizing the excluded class by an integral homology sphere

The excluded class really contains integral homology spheres. Take $n=d$, and choose $n'$ with $nn'\equiv1\bmod r^2$ coprime to $n$. This is possible by adding multiples of $r^2$ to avoid divisibility by $p$. Then $n'\equiv\pm2\bmod r$. Choose nonzero integers $k,l$ satisfying
$$
               n'k+nl=(nn'-1)/r^2 .
$$
Solutions exist by coprimality and we may shift them by multiples of $(n,-n')$. Reduction modulo any prime dividing $n$ or $n'$ shows $\gcd(n,k)=\gcd(n',l)=1$.

Present the lens sum by surgery on an unlink with coefficients $n/(kr),n'/(lr)$. Add a central unknot of coefficient $1/r$ linking each once, with the two original components disjoint parallel meridians of the central one. This last surgery is a permitted $r$-move on the lens sum. The first homology presentation by meridians of the three components has matrix
$$
 \begin{pmatrix} n&0&kr\\0&n'&lr\\ r&r&1\end{pmatrix}.
$$
Its determinant is $nn'-r^2(n'k+nl)=1$. Thus we have integral homology spheres excluded even after arbitrary further $r$-moves.

For a concrete case $d=2,r=5$, one may instead take $n=3,n'=8,k=-1,l=3$, with determinant $-1$. This particular integral homology sphere really is a double branched cover of a determinant-one knot. The surgery link has a simultaneous half-turn fixing a circle that meets each of its three components twice. For instance rotate about a diameter of the central round circle, placing small round meridians at its two ends in planes normal to the central circle there. On every boundary torus the involution is the elliptic involution. The quotient exterior is a three-sphere with three balls removed, and each rational filling extends the involution by the solid torus double covering a rational tangle. The resulting closed quotient is a three-sphere. Its branch link has just one component since the mod-two first Betti number of a double branched cover equals the number of components minus one. Equivalently, for a multi-component link the mod-two linking characters of the link exterior restrict nontrivially to its double cover for a suitable character other than the total parity, and survive branching since they kill squares of meridians. Hence the branch set is a knot, necessarily of determinant one. The exclusion proves its ordinary Jones polynomial differs from one. This example tests the obstruction without presuming an actual unit.

The construction supplies excluded manifolds. It gives no reason why a particular nontrivial knot must have a cover in one of their congruence classes.
