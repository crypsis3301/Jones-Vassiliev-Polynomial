# Independent review of the twist and quantum arguments

I reviewed [the twist test](explore.md) and [the quantum arguments](quantum.md) against the supplied baseline ab17fb76 and [Trial 18](../jones-trial-18/RESULTS.md). The target is one finite set of rational primes containing every prime divisor of $a(K)=|\mathrm{Hom}(\pi_1Y_2(K),A_5)|$ for every nontrivial prime classical knot with $V_K=1$. The three auxiliary claims below pass review. None establishes this uniform bound.

## One pair of twists

**Verdict.** The criterion works with the given $D,p,J,m$ at any one chosen site, for either relative orientation. The span bound must apply to the original knot. No primeness of the modified knots is needed.

With a common basepoint, the maps after filling are exactly the maps of the exterior killing the new meridian. The double cover of the two-point disk is an annulus. The full twist on the disk lifts, with the boundary fixed, to one twist on each of two parallel collars. In the solid torus obtained by taking the product with an interval, a meridian crosses the core slope once. Thus on the boundary the new meridian is $\mu\lambda^{\pm2n}$. Since the orders in $A_5$ divide $30$, this gives the same restriction image for $n=0,m,2m$. Uniqueness follows from surjectivity of the exterior group onto each filling group.

Squaring the specified crossing and dividing by $A^2$ gives $U=I+(A^{-2}-A^{-6})e$. Its action on $e$ is multiplication by $A^{-8}=t^2$. The writhe change is $2ns$, so the extra factors in the normalized exterior evaluations are $A^{4n}$ or $A^{-8n}$, both Laurent units in $t$. Summing the powers of $U$ gives
```math
(F_m,F_{2m})=(V_K,[m]_{t^2}B)\subseteq (V_K,[m]_{t^2}).
```
For the equality, $F_{2m}-(1+t^{2m})F_m=-t^{2m}V_K$. The inclusion suffices for the converse regardless of $B$, including $B=0$.

Here are the two quantitative checks on that converse.

1. For $r=2^j$, $J\le j\le J+D$, we have $2r\mid 2m$ and $r>1$, so $t^r+1$ divides $[m]_{t^2}$. In its quotient ring $t$ is already invertible. A Bézout identity makes the integral determinant of multiplication by the shifted polynomial $f$ equal to $\pm1$. Taking absolute values in the root product gives $1=M(f)^r\prod_i|1+w_i^r|$. If a factor is below $2^{-D-2}$, every later power for that root lies within $1/4$ of $+1$ by the difference-of-powers identity. At most $D$ indices are spoiled among $D+1$. Hence $\log_2 M(f)\le D(D+2)/2^J<1/(2(p+1))$, which already forces $|a_d|=1$.
2. For a monic noncyclotomic irreducible factor of degree $h$, the root powers $z_i^p$ are distinct by $p-1>h^2$. A common root with the original polynomial would make powering permute the roots, impossible since none is zero or a root of unity. Frobenius makes all columns of multiplication by $g_p$ modulo $g$ divisible by $p$. Its determinant therefore contributes at least $p^h$ in absolute value to the combined Vandermonde, with both internal discriminants nonzero integers. The row norm bound gives
```math
\log_2 M(f)\ \ge\ \frac{h\log_2(p/(2h))}{(p+1)(2h-1)}
>\frac1{2(p+1)},
```
since $p/(2h)>2$. This contradicts the first check.

For the remaining cyclotomic factors, $b/\varphi(b)^2$ is a product of factors $\ell^{2-e}/(\ell-1)^2$ for $\ell^e\Vert b$, bounded by $1$ except possibly $2^1$, which contributes $2$. Thus $b\le 2D^2$. Every order $b>2$ would give a common zero, while orders $1,2$ conflict with $f(1)=1$. This also covers degree zero. Finally $V_K'(1)=0$ removes the monomial ambiguity by the differentiated skein relation.

The missing step is precisely the implication from a prime divisor of the common count outside a uniform finite set to properness of the two-closure ideal, for prime centers. Replacing this by a statement about divisibility at a prescribed residue characteristic would impose an additional requirement.

## Integral linear and affine recovery

**Verdict.** The image $a(\ker V)=120\mathbb Z$ holds for the indicated free abelian group. The same obstruction applies to affine recovery on its generators.

The determinant-one condition gives perfect cover groups, so the only nonsurjective map to $A_5$ is trivial. The free postcomposition action on epimorphisms has orbits of size $120$, one per kernel. Evaluating Jones relations at $1$ shows they have total weight zero, so the constant in any affine formula cancels.

I checked the witness independently using [McConkey, Lemma 5.4](https://msp.org/agt/2025/25-7/agt-v25-n7-p08-s.pdf#page=22) for the torus polynomial. This also supplies an alternative to the original formula link, which I could not retrieve. All 24 pairs are odd, coprime, and greater than one in both coordinates. For numerator coefficients $u_i$ I computed the actual quotient coefficients by $v_i=u_i+v_{i-2}$ starting with zero at negative indices. Both sums agree at all indices, with 34 nonzero coefficients, lowest degree 12 and highest 142. Each individual polynomial evaluates to one at $-1$.

By [Milnor, §§1 and 3](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnbries.pdf), the cover group maps onto the triangle group with central kernel here. Indeed the triangle group has trivial abelianization by pairwise coprimality, so the commutator subgroup of its central extension still surjects. Every map under consideration kills the central kernel because it is trivial or onto the centerless group. Independently of the classification of spherical triangle groups, I enumerated the 60 even permutations and counted ordered pairs $(x,y)$ satisfying $x^2=y^p=(xy)^q=1$. This uniquely determines the third generator. The counts were $121$ on $(3,25),(5,33)$ in the positive list and $(5,27)$ in the negative list, and $1$ elsewhere. Thus the totals are $252$ and $132$, a difference of exactly $120$.

Consequently evaluation at one suffices modulo every divisor of $120$, and the relation prevents linear or affine recovery modulo any other positive integer on these generators. Adjoining the unknot gives the stated signed formal fiber. Realizing these values by individual prime knots with polynomial one would need a separate theorem.

## Fibonacci specialization

**Verdict.** The absolute-value identity holds under the stated unitary modular functor conventions. The proof only needs the matrix entry of the empty handlebody.

For adjacent lifted curves, cutting out their one-holed torus decomposes the space by the boundary label. A trivial internal label forces the boundary label to be trivial by fusion. In this sector the two vacuum lines have absolute overlap $|S_{11}|=1/D$, so the triple product of projectors is $D^{-2}P_i$ after tensoring with the complementary factor. This also covers genus one, where the complement is a disk. The [modular data, equations C.5–C.8](https://arxiv.org/pdf/2607.11108#page=47) give $D^2=\phi+2$ and $-A^4=e^{4\pi i/5}$, the ratio of the two twist eigenvalues in the specified order.

The product of odd projectors is $D^{-m}$ times the paired cup-cap diagram. Sandwiching a braid between two such products therefore gives its closed plat loop evaluation divided by $D^m$, times the original projector. The empty handlebody is fixed by this projector because the odd curves bound disks. The unknot normalization removes one loop factor, giving the absolute unit-vector entry $|V_K(e^{\pi i/5})|D^{1-m}$. A choice between the two lifts of the gluing map makes no difference to the magnitude since the deck transformation extends over the handlebody. [Turaev, proof of IV.11.5](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/turaev5.pdf#page=237) gives squared vacuum norm $D^{g-1}$, including $D^{-1}$ for the three-sphere at genus zero. Normalization thus multiplies by $D^g$ and $g=m-1$ cancels the exponent. The Casson–Walker specialization also agrees with [Eisermann, equation (1)](https://pnp.mathematik.uni-stuttgart.de/igt/eiserm/publications/ribbonlinks.pdf#page=3).

For an actual Jones unit the matrix entry has magnitude $D^{-g}<1$ in positive genus. There is no equality case of the unit-vector bound to exploit. These specialization arguments supply no inference to the prime divisors of the map count.
