# Independent opening, Trial 25, round 1

Starting from CONJECTURE.md and BASELINE.md only (frozen archive 1cef0bf04425265b9c0c4023190469d831350e9f and supplements through Trial 24), my first proposed approach was to use the derivative at minus one and the Casson invariant of the intermediate cover. The fourth cover has an involution with quotient the double cover. The quotient is an integral homology sphere when the determinant is one. A Casson and signature constraint on the quotient would have to survive both the earlier-results check and the test that it says something about the fourth cover. A second avenue was to inspect the finite-group interpretation of Jones evaluations at roots of unity and ask whether it detects the two order-four eigenspaces over the field of five elements. These are ideas pending comparison.

## A bound for repeated companion pieces of any pattern

The first idea above overlaps [Trial 5](../../../Detection_4/03b-gradings.tex#L56). For the second, the level-five transfer and order estimates in [Trial 24](../../jones-trial-24/direct.md) allow unbounded fourth-cover ranks in C0. I changed approach to a restriction on **where the homology comes from**.

For any annular diagram of a knot pattern $P$, let $h$ count crossings and $r$ count intersections with a generic radial cut. Let $m$ be absolute winding. Define
$$
 C=12h+4+4r,\quad N=\lfloor r/2\rfloor+2,\quad
 B=C+2(N-1)\binom{N-1}2(C+1).
$$
All satellites use preferred framing. For a knot $L$ let $c(L)$ denote crossing number.

**Claim.** For every classical knot $K$ with $V_K=1$, every presentation $K=P(L^{\#s})$, $s\ge1$, satisfies the following implications.

* If $s>B$, every $P(L^{\#u})$ for $u\ge0$ also has Jones polynomial one. If $m\ge2$, then $J_{m+1}(L)=J_{m-1}(L)=1$ in reduced zero framing.
* If also $m\ge2$ and $m+3>3c(L)$, then $V_L=1$ and $\det L=1$.
* Consequently if $m\equiv2\pmod4$, $m+3>3c(L)$, and $s>B$, the two lifted companion exterior pieces in $\Sigma_4(K)$ have **zero first homology modulo their peripheral images**, even over $\mathbb Z$. In particular these pieces contribute no mod-five first homology. Taking the contrapositive modulo five, every presentation at such winding and crossing number with nonzero mod-five homology from a companion piece has $s\le B$.

All inequalities are part of a bound on possible presentations. This gives no bound on total rank for general knots. Neither a finiteness assumption on prime units nor unity of the companion is used.

### Rational functions

Use the degree of a rational map on the projective line as height $H(f)$ for a nonzero rational function of $x$ over $\mathbb C$. It is the total pole order and also the total zero order, so $H(fg)\le H(f)+H(g)$, $H(1/f)=H(f)$ and $H(f^s)=sH(f)$.

Suppose a family of at most $N$ functions $a_i F_i^s$ is linearly dependent over $\mathbb C$, with $F_i(1)=1$, distinct $F_i$, and nonzero Laurent polynomials $a_i$ supported in a common interval of length $C$. Choose a minimal dependent subfamily of size $k\ge2$. Then
$$
 d=\max_{i,j} H(F_i/F_j)\ge1,\qquad H(a_i/a_j)\le C
$$
within this subfamily. Choose the denominator index $k$ in a pair attaining $d$ and put $f_i=(a_i/a_k)(F_i/F_k)^s$, including $f_k=1$. The combined zeros and poles form a set $S$ of size at most $2(k-1)(C+d)$ by counting the zeros and poles of the separate ratios before powering.

Write $b=\binom{k-1}2$. Any $k-1$ of the $f_i$ have a nonzero Wronskian in $x$, the different omissions having proportional Wronskians by the minimal constant relation. For nonvanishing, clear denominators by a common multiplier (which multiplies the determinant by its $(k-1)$-st power by triangular row operations), and take a constant basis of polynomials with distinct degrees. The leading determinant is a nonzero Vandermonde. At any point $p$ omit a function of minimum order. The remaining Wronskian $W$ has
$$
 \operatorname{ord}_p W\ge\sum_i\operatorname{ord}_p f_i-
 \min_i\operatorname{ord}_p f_i-b\mathbf1_{p\in S}.
$$
At finite points differentiation loses at most one order per derivative and preserves regularity outside $S$. At infinity differentiation in $x$ preserves regularity and loses no order. Summing, and using $f_k=1$, gives
$$
 s d-C\le\max_i H(f_i)\le\sum_p(-\min_i\operatorname{ord}_p f_i)
 \le b|S|\le 2b(k-1)(C+d).
$$
Division by $d\ge1$ proves $s\le B$.

### Application to every annular pattern

Take $A=-x^{-1}$, $t=x^4$, and $\delta=-A^2-A^{-2}$. The [annular expansion and its specialization](../../../Detection_6/jones-trial-16/prime.md#satellite-calculation) give
$$
 0=\delta(V_K-1)= -\delta+
 \sum_{j=r,r-2,\ldots\ge0} a_j(x)J_{j+1}(L;x^4)^s
$$
under $H$, by multiplicativity of reduced colors. Here $a_j$ is the coefficient of $e_j$ times its unknot value with the zero-framing correction. A state has at most $h+1$ circles by successively smoothing a single component. It contributes a monomial of absolute exponent at most $h$, at most $h+1$ factors $\delta$ from trivial circles, and a power of the core of degree at most $r$ by the cut. Changes to the $e_j$ basis have integral constant coefficients. The unknot evaluation of $e_j$ adds at most $2j$ in absolute exponent and the writhe correction at most $3h$. Thus all terms' coefficients, including $-\delta$, lie in the exponent interval $[-C/2,C/2]$.

Group by equal $F=J_{j+1}(L;x^4)$, including the constant $1$, and discard zero grouped coefficients. The remaining terms are at most $N$, and all bases take value one at $x=1$. If $s>B$ the preceding calculation makes any nonempty relation impossible. Hence every grouped coefficient vanished identically. This proves the assertion for every $u$, including zero. At $x=1$, dividing coefficients by $\delta$, the only nonzero pattern weights for $m\ge2$ are $(m+1)/2$ at $j=m$ and $-(m-1)/2$ at $j=m-2$, as in Trial 16 equation (1). Neither alone nor their sum vanishes. Both therefore belong to the constant group.

By [the cyclotomic expansion](../../jones-trial-23/spectrum.md), at $t^{m+3}=1$ the reduced colors $m+1$ and $2$ agree since $t^{m+1}=t^{-2}$ and the color factors are symmetric in $t^n,t^{-n}$. Thus $V_L-1$ vanishes at every such root. In a $c(L)$-crossing diagram the normalized bracket has absolute $A$-exponents at most $3c(L)+c(L)+2c(L)=6c(L)$, using the state count and removing one circle. Hence $V_L-1$ has Laurent span at most $3c(L)$ if nonzero. The asserted strict inequality forces the identity, giving determinant one.

As in [Trial 24 §4](../../jones-trial-24/direct.md#4-prime-knots-satisfying-arbitrary-finite-orders-and-the-exact-specializations), the meridian character on the companion exterior has image generated by $m$ modulo four. At $m\equiv2\pmod4$ its inverse image consists of two connected double exterior covers. In each, the lifted longitude bounds a lifted Seifert surface and the meridian square is the branched filling slope. First homology modulo the boundary image therefore equals $H_1(\Sigma_2(L^{\#s});\mathbb Z)$, zero by determinant one. For arbitrary $L$ the two such quotients are an actual quotient of the global homology by Mayer–Vietoris, extending the maps by zero on the remaining piece. This identifies the specific geometric restriction.

## A C0 witness beyond a single cable pattern

Use [the explicit three-braid in adversary.md](adversary.md#one-explicit-knot-for-rank-two), with $a=\sigma_1^2,b=\sigma_2^2$ and
$$
 L=\widehat{\sigma_1\sigma_2[[a,b^{-1}],[[b,a],b^{-1}]]}.
$$
Its written length is at most $2+2(8+20)=58$. At $t=-1$ multiplication of the two displayed braid matrices there gives trace $257$, hence $V_L(-1)=2-257=-255$. Its double cover has first homology of order $255$, with mod-five dimension one. The pure insertion is in the fifth lower central subgroup, with zero writhe.

Take $P=C_{10}\circ C_{31}$ where $C_w$ is the preferred $(w,1)$ cable, and $s=10^{15}$. This annular diagram has $m=r=310$ and can be drawn with $h\le30\cdot100+30\cdot90+9=5709$ crossings. Cable the thirty crossings of the inner braid by ten parallels, remove thirty framing twists by thirty inverse full twists on ten strands, and insert the outer nine crossings. The framing correction is computed on an unknotted preferred core and is independent of the companion. These bounds give $B<10^{15}$ and $313>3\cdot58$.

The knot $P(L^{\#s})$ has determinant one by the outer winding. Its Jones values at tenth roots are one by [Trial 24 (3)](../../jones-trial-24/direct.md) applied to that outer cable, including the determinant sign argument at $-1$. The fifth lower central insertion survives parallelization first by 31 and then by 10, with no change to either framing correction as the insertion has writhe zero. Deleting the insertions preserves the finite-type invariants through order four by the augmentation-ideal argument of Trial 24 §4. The resulting knot is $P(U)=U$, proving the other C0 tests. Each of the two lifted pieces for the original companion has peripheral quotient of mod-five dimension $s$ by the connected-sum formula. This violates the geometric conclusion and proves nonunity.

## Comparison and limits

[Trial 16, multiplicity and slope restrictions](../../../Detection_6/jones-trial-16/prime.md#multiplicity-and-slope-restrictions) already gave a stronger threshold for a **single** cable pattern by a three-fiber ramification bound. Its [general-pattern converse](../../../Detection_6/jones-trial-16/prime.md) requires many distinct successful exponents. The change here is a bound for **one** successful exponent for every pattern, independent of the companion. The iterated cable tests the inner repeated summands through the whole pattern. Applying the single-cable bound to the outer cable sees only one copy of the intermediate companion. This comparison concerns the scope of the deductions and does not assert the example evades all other possible Jones tests. The proof uses the entire identity in the Wronskian step. The later transfer from one color to the determinant uses finitely many evaluations. I found no restriction on total fourth-cover rank beyond C0 and no resolution of unknot detection or finiteness. See [the independent review](forward-review.md) for verification of this proof and the witness.
