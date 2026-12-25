# Independent review of the balanced surgery obstruction

I checked [balanced.md](balanced.md) against [the question](CONJECTURE.md), the round 22 baseline at `1cef0bf` in [STATE.json](STATE.json), and the prime-level inputs of [a.md](a.md) and [surgery.md](surgery.md). I read the candidate argument as a verifier. The stated obstruction, the homology sphere construction and the double-cover example hold. The coefficient argument gives a further restriction below. I did not assess composite levels or priority in the literature.

## Prime-level inputs

Write $d=p^a$, $a\ge1$, and take a prime $r\ge5$ dividing $2d\pm1$. In particular $p\nmid r$. Use $w=A^2$ of order $r$, $t=w^{-2}$ and $[j]=(w^j-w^{-j})/(w-w^{-1})$.

* [Gilmer, Proposition 8.1 and Theorem 8.2](https://arxiv.org/pdf/q-alg/9501004#page=27) give the normalized cover sum $\sum_j[j]\operatorname{tr}(M_j^d)$ over odd $j$ through $r-2$. For $d=1$ the dual filling restores the knot exterior with its original meridian filled. Keeping the new core adds a meridian around the surgery color $j-1$. Its Hopf evaluation divided by the color dimension is $-[2j]/[j]$. The even-color surgery state used in the theorem is an equality of torus vectors, hence survives this insertion. The dual longitude gives the zero framing. Dividing by $-[2]$ for the ordinary unknot leaves the weight $[2j]/[2]$. Frobenius takes that weight to $[j]$ since $2d\equiv\pm1$, and takes each trace to the trace of the $d$th power. The denominators are units at $p$. Thus $V_K=1$ gives normalized cover invariant $1$ modulo $p$ in the indicated structure.
* [Gilmer, Theorem 3.8 and Corollary 3.9](https://arxiv.org/pdf/math/0612282#page=15) give inverse numerator labels up to sign. For the two reduced surgeries of [balanced.md](balanced.md), these are $2$ and $\pm d$ modulo $r$. The first contributes $-[2]V_C(t)$ and the second $\pm[d]$, up to phase. Normalization by the sphere invariant makes connected sum multiplicative. Mirroring both summands if necessary preserves the span and the numerator conditions. The resulting product $[2][d]V_C$ equals a phase of order dividing $12r$ modulo $p$, including the structure changes.
* To check the phase, work in cyclotomic integers containing all the roots, localized at $r$. The smaller ring $\mathbb Z[t,1/r]$ injects after reduction because dividing a smaller-ring element by $p$ and testing integrality away from $r$ gives the same result in either field. Remove an $r$th root $t^b$ from the phase. Its remaining twelfth root lies after reduction in $R=\mathbb F_p[t]/(\Phi_r)$. Every substitution $t\mapsto t^v$ for $v$ invertible modulo $r$ lifts fixing the twelfth roots. Thus the remainder is a scalar, by transitivity on the primitive roots and separability. Conjugation fixes the scalar and inverts that root, so the scalar is $\pm1$. This also handles $p=2,3$.

## Cyclic coefficient test and a strengthening

Set $m=(r-1)/2$ and let $M$ be the odd integer among $m,m+1$. Write $L=\operatorname{span}V_C$. Since $[2]=w(1+t)$ and $[d]w^d(1+t^d)=[2d]=\pm1$, we obtain in $R$
$$
 (1+t)V_C=\epsilon t^b(1+t^d),\qquad \epsilon\in\{1,-1\}.
$$
The right positions have circular distances $m,m+1$. On reducing modulo $t^r-1$ the left coefficients are therefore a constant $c$ plus $\epsilon$ at those two positions, as the kernel of projection onto $R$ consists of multiples of the all-ones vector.

Suppose $L\le r-3$. The original exponents on the left fit in at most $r-1$ consecutive positions without wrapping onto each other. There is some missing residue. If $c\ne0$, the missing residue must be one of the two marked positions and $c=-\epsilon$. Start the interval of $r$ representatives there, shifting the original polynomial by a monomial if needed. The nonzero coefficients form two constant runs of lengths $m-1,m$. Their alternating sum is $\pm c$, impossible since the original left side vanishes at $-1$. Thus $c=0$. In the original Laurent ring modulo $p$ we now have
$$
 (1+t)V_C=\epsilon t^u(1+t^h),\qquad h\in\{m,m+1\}.
$$
For odd $p$, evaluation at $-1$ forces $h$ odd. For $p=2$, differentiating at $1$ gives $1=h$ in the field. Hence $h=M$ and $\epsilon=1$ in the field by evaluation at $1$ after division. This proves $L\ge M-1\ge(r-3)/2$, including the automatic case $L\ge r-2$. The crossing inequality follows from the two extreme state bounds in [a.md](a.md).

**Additional restriction.** If $r\equiv5,7\pmod{12}$, then $3\mid M$ and in fact $L\ge r-2$. Indeed $V_C-1$ is divisible over $\mathbb Z$ by $(t-1)^2\Phi_3(t)$, by the first derivative at one and the primitive cube root evaluation, with monomial clearing understood. If $L\le r-3$ and $p\ne3$, substitution of both primitive cube roots into the last display and multiplication gives $1=4$, a contradiction. If $p=3$, set $t=1+x$. Modulo $x^3$ the identity would give $2+x=2(1+x)^u$. The linear term requires $u\equiv2\bmod3$ and the quadratic term then disagrees.

For these primes one also has $L\ge r-1$ when $p=2$ or $r\not\equiv\pm2\bmod p$. If $L=r-2$, choose the $r$ consecutive representatives covering the left side. The case $c=0$ gives the same contradiction as before. The alternating sum now implies $c=\pm2$ when nonzero, since the full interval has odd length. At one, $2=rc+2\epsilon$, forcing $r\equiv\pm2\bmod p$ since $p\nmid r$. In particular $d=2,r=5$ forces $L\ge4$.

## Topology of the examples

Filling a knot exterior quotients its first homology by the slope. Rank at least two gives positive rank after filling, while rank one gives order equal to the old torsion order times the absolute free coordinate of that slope, counting zero for positive rank. This verifies invariance up to sign modulo $r$. The balanced product $nn'\equiv\pm1$ passes this test.

For $n=d$ choose $n'$ inverse to $n$ modulo $r^2$ and prime to $p$ by varying it modulo $p$. Then $n'\equiv\pm2\pmod r$. Put $D=(nn'-1)/r^2$. Coprimality gives $n'k+nl=D$ with both unknowns nonzero after shifting by $(n,-n')$. For any prime dividing $nn'$, $D$ is a unit there. Reducing the equation proves the requisite coprimalities of the two slopes. The outer unknots are split and each links the center once. On filling them first the old central longitude still completes a basis with its meridian, even if it is no longer a preferred longitude. The final $1/r$ move is therefore permitted. In the meridian basis its additional relation is $(r,r,1)$, and the outer relations are $(n,0,kr),(0,n',lr)$. The determinant $nn'-r^2D=1$ proves integral homology sphere status by duality.

For $(n,n',k,l,r)=(3,8,-1,3,5)$ the slopes reduce as required and the determinant is $24-25(-8+9)=-1$. Place the central unit circle in the $xy$ plane, with small disjoint meridian circles in the $xz$ plane centered at $(\pm1,0,0)$. Rotation by $\pi$ about the $x$ axis reverses each component, fixing two points on each. In invariant tubes this is the standard solid torus involution $(z,v)\mapsto(\bar z,\bar v)$ on $S^1\times D^2$, with ball quotient and two branch arcs. The full quotient of the rotation on $S^3$ is $S^3$ by doubling the angular coordinate around the axis. Deleting the tube quotients therefore removes three balls. On boundary tori the action is $-I$, so any primitive slope filling can be glued by an equivariant linear map and again contributes a ball underneath. The closed quotient remains $S^3$.

If the branch link had multiple components, a mod-two meridian character independent of total parity would restrict nontrivially to the covering exterior and kill the squared meridians used to complete the branch filling. That contradicts trivial first homology. Thus the branch set is a knot of determinant one, and the obstruction with $C$ trivial proves its Jones polynomial differs from one.

The result excludes specific surgery classes. There is still no implication that every nontrivial classical knot, or all but finitely many oriented primes, has a cyclic cover admitting such a description. Both [original questions](CONJECTURE.md) remain unresolved by this argument.
