# Verification of the single nonunit fiber

I reviewed [the proposed construction](adverse.md) against [Trial 17](../jones-trial-17/explore.md) and the target at [ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76). **The main claim holds.** Given a positive integer $E$ and a finite list of roots of unity, a single nonconstant normalized Jones polynomial can support infinitely many prime ribbon knots satisfying the proposed tests and having unbounded stripped rank as the finite target varies. The polynomial may depend on the tests. The target is finiteness of the whole prime fiber over $1$, which remains open.

## Checking the diagram

The four pure blocks of the ten-strand commutator, written directly in signed generator indices, are
```math
 X=(3,2,2,3),\qquad Y=(4,4)^m,\qquad Z=(6,5,5,-6),\qquad W=(7,8,8,7).
```
The middle braid is $[[[X,Y],Z],W]$. Its writhe vanishes since every inverse block starts with the same strand orientations as its forward block. The last shuffle permutes the strand origins into $(2,1,4,3,5,6,8,7,10,9)$. Following the closed knot from the top of strand 1, the successive strand origins are
```math
 1,4,3,5,6,8,7,10,9,2.
```
Odd origins go down. In particular both twist pairs are antiparallel, and the signed crossing contributions of the final shuffle are $-1,+1,-1,+1$. The opposing twist powers cancel in writhe. There are five top maxima.

Cut either doubled strand in its twist box, with any integral numbers of full turns in the two boxes. A doubled core has a thin ribbon neighborhood disjoint from the other cores and their ribbons, including through its crossing blocks. Each new cap can be pushed along this neighborhood toward its end, retracting both sides together, even through twists. This is why deletion is legitimate despite the braid crossings. Deleting the first core kills $X$, and deleting the last kills $W$ in the six-core description. Untwisted parallel copies of the remaining cores retain no residual framing from straightening the identity braid. Equivalently the remaining blocks and their inverses now cancel in pairs.

For a direct check after this deletion, work in the first four positions. The strand from 1 goes over 2 and that from 4 over 3. They are joined by the bottom cap on positions 2 and 3. With both top caps included this is a single overpassing arc between the upper ends of the inner pair. It can be lifted in front of the four-strand box to give a short upper cap. The result with no cut is a single arc between the lower outside positions, since a two-strand twist next to a cap untwists by curls. With a cut the upper cap instead closes against the cut to form a separated circle, and the lower piece again joins the two lower outside positions. Positions 7 through 10 give exactly the same local calculation. The remaining strands 5 and 6 and the outer closing arc connect the two lower pieces to one planar circle. Thus the straight middle gives the unknot before a cut, and the two-component unlink after either cut.

Reversing this saddle gives precisely the embedded band on split unknots of [Bleiler–Eudave-Muñoz, §§1.2–1.3](https://www.researchgate.net/publication/303349776_Composite_ribbon_number_one_knots_have_two-bridge_summands). The saddle and the two unlink disks at different levels give a ribbon disk. If the knot were composite, the theorem would supply a nontrivial two-bridge summand. Its double cover is a lens space of order $p>1$ in the usual reduced two-bridge notation $p>q>0$ ([two-bridge conventions](https://msp.org/gt/2007/11-1/gt-v11-n1-p07-s.pdf#page=4)). This contradicts multiplicativity of the determinant once $\Delta=1$ is established. Nontriviality is separately checked below.

## Twist and Alexander calculations

Switching one crossing of an extra full turn removes the turn, and oriented smoothing gives that cut with a curl. In the Jones convention $t^{-1}V_+-tV_-=(t^{1/2}-t^{-1/2})V_0$, the unlink therefore gives $V_+-1=t^2(V_--1)$. A positive braid turn at either site has negative oriented crossings, so adding it multiplies $V-1$ by $t^{-2}$ at either site. Opposing turns cancel. The identical argument with $aH_+-a^{-1}H_-=zH_0$ gives the stronger conclusion that **the full HOMFLY-PT polynomial is fixed** for fixed $m$. The unlink has value $(a-a^{-1})/z$. The Conway specialization is unchanged by each turn separately.

I redid the Alexander propagation symbolically in $\mathbb Z[m,t,t^{-1}]$. With colors taken on oriented meridians, conjugation by the over-meridian to power $k$ sends an under-color $v$ to $u+t^k(v-u)$ by the abelianized Fox rule. Traversing the understrand upwards reverses the direction of application, canceling the sign change contributed by that strand to the oriented crossing. This leaves the stated exponent $k$ from the braid sign and overstrand direction. At every $Y$ the directions are up and down. The full pair update for $Y^{\pm1}$ is
```math
 (u,v)\longmapsto(u,v)\ \pm\ m(1-t^{-1})(u-v)(1,1).
```
Indeed one turn adds the displayed increment with $m=1$, preserving the difference. I used this update directly for $Y$ and its inverse and propagated the other listed blocks crossing by crossing, storing coefficients by top color and exponents of $m,t$. For $u_1=a-b,u_2=b-c,u_3=c-d,u_4=d-e$ the first four bottom differences in the draft's order are
```math
 (u_1,\ u_2-m(t-1)^4u_4,\ u_3-mt^{-3}(t-1)^4u_1,\ u_4).
```
This also verifies the interpolation argument independently. Eliminating intermediate colors uses unit pivots. Adding multiples of the first and last rows leaves the four consecutive differences, a unimodular system after deleting the $e$ column. Hence the reduced Alexander module vanishes, proving $\Delta=1$.

## Independent bracket check and infinitude

I started with the bottom pairing, processed the crossings in reverse order with signs unchanged, and contracted the top pairs from innermost to outermost. For the two-parallel I used the signed expansion $(2i,2i-1,2i+1,2i)$ for each signed index $i$, with the two crossing orders in the middle interchangeable. Parallel caps reverse order, including the outer cap. The horizontal smoothing reconnects the old partners and gives a loop precisely for an already joined pair. With $A=2$ modulo $1000003$ this gave $\delta=749998$ and the following values at $m=1$.

| $n$ | $B_1$ | $B_2$ |
|---|---|---|
| 0 | 89757 | 188836 |
| 1 | 89757 | 892733 |
| 2 | 89757 | 373925 |

Blackboard framing is zero, so the brackets compare the same framed satellites for isotopic knots. With $A=1+h$ each generator at $h=0$ squares to the identity since $e_i^2=-2e_i$. Each parallel pure twist matrix has form $I+O(h)$, so a fixed coefficient of any integral power is polynomial in the exponent by the finite binomial expansion modulo each $h^d$. The nonzero modular differences at $m=1$ certify nonzero Laurent polynomials, and expansion at 1 is injective. Selecting one nonzero coefficient of each difference thus excludes only finitely many $m$. Outside these exceptions $P_m\ne 1$, and a coefficient of $B_2$ varies polynomially and nontrivially in $n$. Its degree bounds every fiber size, proving the linear lower bound in crossing budget for fixed $m$.

There is a direct check on derivatives. Commutators of matrices congruent to the identity to orders $a,b$ are congruent to it to order $a+b$. The four pure blocks above therefore give middle braid matrix $I+O(h^4)$. Removing that braid gives the unknot, with writhe unchanged and $\delta(1)=-2$. Since $t=A^{-4}$ has nonzero derivative at 1, $(t-1)^4$ divides $P_m-1$. At $-1$ the Jones skein specializes to the Conway skein with $t^{1/2}=i$ and Conway variable $-2i$, so $\Delta=1$ gives $P_m(-1)=1$. Elsewhere the full twist in $Y$ has eigenvalue ratio $A^8=t^{-2}$, with complementary projectors since $\delta\ne0$. Taking $m$ a multiple of all prescribed orders makes $Y$ scalar, annihilating the commutator. Such multiples can also be taken divisible by $E$ outside the finite exceptions.

## Cover tests and rank

For any $r\ge2$ a cover map to $G$ induces the [Trial 17 wreath representation](../jones-trial-17/explore.md) with a chosen **top** meridian equal to the pure shift. The split extension by the deck group and the recovery by coordinate zero hold for composite $r$ as well. Using downward puncture meridians, the other top projections alternate, and every pure block restores all projections. In positions 4 and 5 the product therefore lies in $G^r$, including for $r=2$. Squaring the Artin action conjugates both labels by that product. If $\exp(G)\mid E\mid m$, the block $Y$ and its inverse act identically on every tuple with these projections. All other blocks preserve this domain. Thus the entire commutator acts identically. The top choices and bottom closure conditions become those of the straight-middle unknot. Its meridian generates the group, so every top label is a power of the shift, and propagation through the original braid preserves this property. The cover map is trivial.

[Fox's formula, Livingston Theorem 3.1](https://msp.org/gt/2002/6-1/gt-v6-n1-p14-p.pdf#page=4) now makes every cover group perfect. Projection down a composition series kills abelian factors by perfectness and the permitted nonabelian ones by the exponent argument. This proves the full simultaneous test. For fixed $G,r$ even without the exponent condition, the five top choices bound the number of cover maps by $|G^r\rtimes C_r|^4$ after fixing the first meridian.

The triple covers are closed orientable and irreducible by [Boileau–Paoluzzi, Lemma 1 and Theorem 1(ii)](https://arxiv.org/pdf/math/0702783), with finite multiplicity of branch knots per cover. [Xu, Theorems D and 4.1](https://arxiv.org/pdf/2410.16002) apply both to these closed covers and to their connected sums. Hence infinitely many profinite types occur, and the [Trial 17 theorem](../jones-trial-17/explore.md) gives unbounded stripped rank as claimed. The finite test class and the targets witnessing unbounded rank have different quantifiers.

For the separate Kanenobu comparison take $n>0$. The member at zero is composite. See [Hedden–Watson, §6.5](https://d-nb.info/114370181X/34#page=37) for the full-turn convention and hyperbolicity and [Lobb, Theorems 1.1–1.2 and Corollary 1.3](https://arxiv.org/pdf/1105.3985) for the half-turn convention and shared invariants. No hyperbolicity claim for the new family is needed.

The obstruction concerns attempts to bound rank on every fiber using these additional tests. The argument deliberately selects $m$ with nonunit Jones polynomial. It gives no conclusion about the number of prime Jones units.
