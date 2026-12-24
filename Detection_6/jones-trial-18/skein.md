# Full Laurent congruences and the triple-cover counts

Trial 18 starts from [ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76) and the [Trial 17 single-group theorem](../jones-trial-17/explore.md). The target is finiteness of the nontrivial classical prime knots in $S^3$ with $V_K=1$. I tested whether the desired rank bound can be proved by reduction of the full skein identity modulo powers of two. This is a negative result for that method.

**Proposition.** For every $r\ge1$ there is an infinite family of prime knots of bounded genus and bridge number, with pairwise distinct nonconstant Jones polynomials, satisfying
```math
 \Delta_K=1,\qquad V_K-1\in 2^r(t-1)^5\mathbb Z[t,t^{-1}].
```
The constants bounding genus and bridge number may depend on $r$. For each $d$ and each prescribed finite set of primes, some single finite $G$ gives $d$ multiplicatively independent counts of homomorphisms $\pi_1Y_3(K)\to G$ on this family, even after removing all prime divisors of $|G|$ and the prescribed primes. All homomorphisms to finite solvable groups are trivial on all cyclic branched covers.

The argument uses the tangle of [Eliahou and Fromentin, Definitions 3.1–3.2, Lemma 4.2 and Proposition 4.3](https://arxiv.org/pdf/1610.05560#page=3). Here the power of the tangle is held fixed while a rational closure varies. I give the primeness, Alexander and Jones checks for these closures.

## Tangles and primeness

Use their horizontal sum $+$ and vertical stacking $*$, placing the first argument above the second. Write $1/j$ for a vertical stack of $j$ positive crossings. Let
```math
 T=((((1/2)+1)*2)+(-3))*2,\qquad B=T+T',\qquad M=B+\cdots+B
```
with $n=2^{r-1}$ summands. Here $T'$ is the reflection of the picture across the horizontal axis with the overpassing strands remaining overpassing. It has the bracket pair of the mirror of $T$ since both basis matchings are invariant under this reflection. Use the knots
```math
 K_k=\mathrm{num}(M+1/(2k)),\qquad k\ge1.
```
Both $T$ and $T'$ connect top left to top right and bottom left to bottom right. This follows by tracking endpoints through the displayed operations. The last tangle connects each top end to the bottom on the same side, so the closure has one component. Orient $M$ rightward on top and leftward on bottom. The two strands in the last twist box run oppositely. This gives a fixed bridge bound by using monotone strands there. The Seifert algorithm gives a fixed genus bound since each extra full twist adds two crossings and two small Seifert circles.

Consider double branched covers of the tangle balls. Their boundaries are tori. A partial sum joins two such covers along an annulus, the double cover of a disk with two branch points. On the boundary this annulus has essential core, since the complementary twice-marked disk also lifts to an annulus. For a rational tangle the cover is a solid torus. In a vertical sum the annulus core winds $|p|$ times in the solid torus for a reduced fraction $p/q$, and in a horizontal sum it winds $|q|$ times. Indeed the meridian has slope $p/q$ in the pillowcase coordinates where the horizontal and vertical trivial tangles have meridians $0$ and $\infty$. The gluing disks use the top or bottom pair in a vertical sum and the left or right pair in a horizontal sum, so their core slopes are respectively $0$ and $\infty$. These slope conventions also follow by starting with the two trivial tangles and lifting an endpoint half-twist to a Dehn twist.

In particular $((1/2)+1)*2$ joins solid tori with windings $3$ and $2$. Its cover is irreducible by gluing along incompressible annuli. Its group $\langle x,y\mid x^3=y^2\rangle$ surjects onto $C_3*C_2$. Its torus boundary is incompressible since a compact orientable irreducible manifold with just one torus boundary and a compressing disk is a solid torus, as seen by compressing and restoring a handle. Adding $-3$ just twists the boundary marking. Stacking with $2$ again glues along an incompressible annulus on each side. The old nonabelian group injects by the amalgam normal form, so the result again has incompressible boundary. This proves the assertion for $T$ and hence $T'$.

The same argument works for every subsequent horizontal sum, including attachment to $1/(2k)$ with winding $2k$. Split the numerator closure between the first $T$ and the sum of all remaining tangles. It is a gluing along the entire boundary torus of the two corresponding covers, the external closing arcs just giving the boundary identification. Thus the closed double cover is irreducible. Here the gluing fact follows by the usual innermost-circle argument for spheres cut by an incompressible surface in irreducible pieces. A nontrivial connected sum would give a nontrivial connected sum of double covers, since only the unknot gives $S^3$ by the Smith conjecture. The incompressible torus also rules out the unknot.

## An integral Alexander calculation

Use the [Alexander coloring relations](https://arxiv.org/abs/1805.02189) over $\Lambda=\mathbb Z[z,z^{-1}]$ with any module of colors. At a crossing write the outgoing undercolor as $L_j(a,b)=z^ja+(1-z^j)b$ for incoming undercolor $a$, overcolor $b$ and sign $j=\pm1$. Draw the generating crossing with the NW–SE diagonal passing over the NE–SW diagonal, taking $j=1$ when both strands run downward. Replacing every crossing by its mirror throughout only changes the choice of variable.

For reproducibility, number arcs of $T$ starting at NW with $0$ and incrementing at each underpass to $9$ at NE. The other strand starts at SE with $10$ and finishes at SW with $11$. In order through the constituent boxes (left to right or top to bottom within a box), the tuples $(\text{out},\text{in},\text{over},j)$ are
```math
\begin{array}{c|l}
1/2 &(3,2,0,+),(1,0,3,+)\\
1 &(4,3,2,+)\\
2 &(8,7,1,-),(2,1,8,-)\\
-3 &(5,4,8,+),(9,8,5,+),(6,5,9,+)\\
2 &(11,10,7,-),(7,6,10,-).
\end{array}
```
Subtract the color of arc $0$ throughout, so $x_0=0$. Put $u=z-1$. The first five relations give
```math
x_3=zx_2,\quad x_1=-uzx_2,\quad x_4=zx_3-ux_2,\quad
ux_8=z^2x_2,\quad x_7=zx_8-ux_1.
```
Set $v=z^{-2}x_8$, so $x_2=uv$. The next three relations give $x_5=zx_4-ux_8$, $x_9=zx_8-ux_5$, $x_6=zx_5-ux_9$. Expanding gives
```math
x_9+ux_7=z^4v,\qquad x_6-(z+u^2)x_7=-z^5v.
```
The last two relations are $x_{10}=zx_{11}-ux_7$ and $zx_7=x_6+ux_{10}$. Thus $v=uz^{-4}x_{11}$ and $x_{10}=x_9+x_{11}$. All steps are reversible without dividing by $u$.

Consequently arbitrary left colors $(a,b)$ give a unique extension and the right colors are $(a,b)+\lambda(b-a)(1,1)$ for a scalar $\lambda\in\Lambda$. Reflecting horizontally swaps the two entries and reverses the crossing signs. Reversing both orientations to restore the prescribed directions exchanges incoming and outgoing undercolors as well, undoing the sign change in the relation since $L_{-j}(-,b)$ inverts $L_j(-,b)$. Hence $T'$ acts by the inverse shear. The entire $M$ is indistinguishable from two straight arcs for Alexander colorings, including uniqueness on internal arcs. Replacing it by those arcs gives $\mathrm{num}(1/(2k))$, an unknot by removal of curls. Only constant colorings remain in every module. Equivalently the reduced Alexander module vanishes (take the universal based coloring), giving $\Delta=1$.

## Jones calculation

Use bracket variable $A$ with $\delta=-A^2-A^{-2}$ and $t=A^{-4}$. Write the bracket pair of $M$ in the horizontal and vertical basis as $(f,g)$. The reflection choice gives precisely the pair in [Eliahou–Fromentin, Proposition 4.3](https://arxiv.org/pdf/1610.05560#page=6), so
```math
 (f,g)\equiv(1,0)\pmod{2^r},\qquad
 \mathrm{lt}(g)=2^n A^{28n-2}.
```
The writhe of $M$ vanishes by cancellation in each reflected pair.

For the extra vanishing at one, let $F,H$ be the two polynomials of $T$ given in their [Lemma 4.2](https://arxiv.org/pdf/1610.05560#page=5). Substituting $A=e^s$, the derivatives of orders $0$ through $4$ at $s=0$ are respectively
```math
(1,-14,196,328,62992),\qquad (0,-4,80,320,28928).
```
With a bar indicating $s\mapsto-s$, the pair for $B$ is $(F\bar F,F\bar H+H\bar F+\delta H\bar H)$. Its derivatives in those same orders are
```math
 (1,0,0,0,393216),\qquad (0,0,0,0,196608).
```
Thus $(f,g)=(1,0)+O(s^4)$ by multiplication.

Write $\alpha,\beta$ for the bracket pair of $1/(2k)$. Its numerator bracket is $\delta\alpha+\beta=(-A^3)^{2k}$ by stacking or removal of curls, and $\beta=A^{-2k}$ by vertical multiplication. The writhe correction is the reciprocal of that numerator bracket, as the orientation agrees with the curl closure on replacing $M$ by straight arcs. Linearity gives
```math
 V_{K_k}(A^{-4})= f+\mu_k g,\qquad
 \mu_k=\frac{\alpha+\delta\beta}{\delta\alpha+\beta}
       =\frac{1+(\delta^2-1)A^{-8k}}{\delta}.
```
The first expression shows $\mu_k$ is integral Laurent. In the second, $\mu_k(e^s)=-2+12ks+O(s^2)$. Both $f$ and $g$ are even in $s$, and their fourth derivatives are those of $B$ multiplied by $n$. The fourth derivative therefore cancels. The coefficient of $s^5$ is $12k\cdot8192n$, so in the stated bracket convention
```math
 V_{K_k}(t)=1-96kn(t-1)^5+O((t-1)^6).
```
This proves nonconstancy and distinctness directly. Combining the order of vanishing and the congruence gives the displayed divisibility since $(t-1)^5$ is monic.

## Implication and limit

The [cyclic-cover order formula](https://msp.org/gt/2002/6-1/gt-v6-n1-p14-p.pdf#page=4) gives integral homology spheres in every degree, explaining the assertion for solvable targets. The [single-group theorem](../jones-trial-17/explore.md) applies to this infinite set of primes and proves the remaining rank assertion. Thus even a bound allowed to depend on a fixed $2$-adic precision fails for the relaxed hypothesis. The entire bracket pair of the inserted tangle agrees with that of the trivial tangle to the prescribed precision, so allowing arbitrary exterior bracket tests at that precision still loses this information. The proof allows the witnessing $G$ to vary. It does not exclude selecting precision based on $G$, or making essential use of equality over the integers. I have no such inference to a uniform rank bound. The exact prime unit problem remains open here.
