# Verification of the fixed-precision skein family

I reviewed [the candidate](skein.md) against [ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76c90e6d98f90120aca6980a79e43abd7a), using [Trial 17](../jones-trial-17/explore.md) for its single-group theorem. I read the candidate before reconstructing the calculations. **The proposition checks out** with the finite exceptional set of primes prescribed before choosing the finite group.

## Crossing trace and Alexander module

I used the NW–SE overcrossing in [Eliahou–Fromentin, Figure 1(c)](https://arxiv.org/pdf/1610.05560#page=2). Label crossings 1 through 10 in the order of boxes in the candidate. Within a box use top to bottom or left to right. At each crossing pass to the opposite corner. Matching the right endpoints to left endpoints in a sum and bottom endpoints to top endpoints in a stack gives the following words, with O and U indicating over and under.

~~~
NW → NE  O1 U2 O4 U5 O3 U1 O2 U3 U6 O7 U8 U10 O9 U4 O5 O6 U7 O8
SE → SW  O10 U9
~~~

These exhaust the twenty visits. Increment the arc index after U, starting at 0 and 10 respectively. Assign each crossing its box sign times the two direction signs (+ for a visit starting at a top corner). This recovers all ten tuples of the candidate, including $j=(+,+,+,-,-,+,+,+,-,-)$. Here $j$ specifies an Alexander exponent. With the writhe convention in [their Figure 4](https://arxiv.org/pdf/1610.05560#page=7) the oriented writhe sign is $-j$. Negating all Alexander exponents replaces $z$ by $z^{-1}$ and preserves the unit conclusion.

For a separate integral check, let $C$ have one row per tuple $(o,i,b,j)$ in the displayed order. Use $e_o-ze_i+(z-1)e_b$ for $j=1$ and $ze_o-e_i-(z-1)e_b$ for $j=-1$. Set $x_0=0$. Let $D$ use columns $1,\ldots,10$ and $D_i$ replace column $i$ by column 11, with no minus sign. Expanding in the first remaining row, using the sign $(-1)^{m-1}$ for the $m$th remaining column, I obtained
```math
 \det D=-z^5,\quad
 \det D_9=z^2-5z^3+9z^4-9z^5+5z^6-z^7,\quad
 \det D_{10}=\det D_9+z^5 .
```
Thus for any module $x_9=z^{-5}\det(D_9)x_{11}$ and $x_{10}=x_9+x_{11}$ uniquely. Swapping top and bottom conjugates this shear to its inverse. Reflection negates $j$ and orientation reversal interchanges input and output, so this conjugation really does describe the reflected block. The pair acts as identity with unique internal extension. Deleting the pairs leaves successive curls on the unknot. By [Traldi's coloring description](https://arxiv.org/abs/1805.02189), only constant colorings over every module force the based module to vanish. This gives normalized $\Delta=1$.

## Bracket and Jones convention

I enumerated all $2^{10}$ states of the traced crossing graph. For each crossing use weight $A$ for a horizontal smoothing in a positive box and $A^{-1}$ in a negative box, reversing the weights for vertical smoothings. If the smoothed graph has $c$ components including both open arcs, multiply by $\delta^{c-2}$. Sort by whether NW reaches NE or SW. The coefficient vectors for the two results, in steps of four starting at exponents $-10,-8$ respectively, were
```math
 (2,-2,2,0,-2,2,-2,1),\qquad (2,-5,7,-7,5,-3,1).
```
This agrees with [Lemma 4.2](https://arxiv.org/pdf/1610.05560#page=5). Multiplying by the reflected pair, I obtain symmetric Laurent polynomials. Their coefficients from the lowest nonnegative exponent up in steps of four are
```math
 [A^{0,4,\ldots,28}]f_B=(25,-18,6,6,-12,10,-6,2),\qquad
 [A^{2,6,\ldots,26}]g_B=(12,-30,36,-30,18,-8,2).
```
Consequently the pair is the horizontal identity modulo 2. Squaring $1+2^a X$ in the horizontal tangle algebra gives $1$ modulo $2^{a+1}$ for $a\ge1$. Summing coefficients times the $m$th powers of exponents reproduces every derivative in the candidate, in particular
```math
 f_M(e^s)=1+16384ns^4+O(s^6),\qquad g_M(e^s)=8192ns^4+O(s^6).
```

In the final box the two directions are opposite, so its writhe in this convention is $2k$. A single crossing has numerator bracket $\delta A+A^{-1}=-A^3$. The numerator bracket and the vertical coefficient multiply under stacking, giving $A^{6k}$ and $A^{-2k}$ respectively. The writhe factor $A^{-6k}$ therefore leaves the horizontal contribution unchanged and the vertical multiplier is $(1+(\delta^2-1)A^{-8k})/\delta=-2+12ks+O(s^2)$. Thus $s^4$ cancels and $[s^5]V=98304kn$. With $t=A^{-4}$ this is $[ (t-1)^5 ]V=-96kn$. Inverting the Jones variable reverses that last sign. Congruence in $A$ descends coefficientwise to $t$, and the Laurent quotient by $2^r$ still vanishes to order five. Every knot has nonconstant Jones polynomial and the values distinguish the family.

## Double cover and bounds

In the slope basis of [McCoy, §5](https://arxiv.org/pdf/1406.7198#page=11), a rational tangle has meridian $(p,q)$ up to marking. A horizontal join uses the disk containing a vertical endpoint pair, with core $(1,0)$ upstairs, and a vertical join uses $(0,1)$. Their absolute intersections with the meridian are $|q|$ and $|p|$. In particular the vertical join of $1/2+1=3/2$ with $2$ uses windings 3 and 2. Both annulus groups inject, and the amalgam maps onto $C_3*C_2$.

The needed gluing facts are [Hatcher, §1.2, items (4)–(5)](https://pi.math.cornell.edu/~hatcher/3M/3M.pdf#page=12) and the [Loop Theorem](https://pi.math.cornell.edu/~hatcher/3M/3M.pdf#page=46). The glued manifold is irreducible. A compression of its sole torus boundary would give a solid torus, impossible by the nonabelian quotient. The Loop Theorem thus gives boundary group injection. Adding $-3$ changes the boundary marking by twists. Every further annulus has essential core on the new boundary, since the complementary disk also lifts to an annulus. On a fresh rational piece the requisite winding is 2 for the last vertical join and $2k$ for the last horizontal join. This proves the induction, since the old nonabelian subgroup always injects.

For $n=1$ as well as larger $n$, splitting off the first $T$ leaves at least one reflected block before the rational piece. Both sides have irreducible covers with injective torus boundaries. The numerator arcs implement a full torus gluing, hence yield an irreducible closed cover containing an injective torus. This rules out the unknot. A decomposition into two nontrivial knots would lift to a connected sum with neither summand $S^3$ by the [Smith conjecture consequence](https://arxiv.org/pdf/math/0702783#page=5). Thus each knot is prime. Extra twists are monotone for bridge height and antiparallel for Seifert smoothing, adding two small circles per two crossings. Both bounds hold at fixed $r$.

## Scope

By [Livingston, Theorem 3.1](https://msp.org/gt/2002/6-1/gt-v6-n1-p14-p.pdf#page=4) all cyclic branched covers have trivial first homology. All their groups are perfect, so all solvable images are trivial. Trial 17 applies at degree three. For each $r,d$ **and each prescribed finite set $S$**, there exist $G$ and $d$ family members whose counts remain multiplicatively independent after stripping $S$ and the primes of $|G|$. This order is essential. For fixed $r$ the bridge bound bounds the number of knot group generators. Schreier's bound for the index-three subgroup and passage to a quotient bound the triple-cover generator count. Thus a fixed $G$ permits only finitely many count values here and a later choice of $S$ could erase all prime factors.

The last justified conclusion excludes a uniform rank bound from these relaxed hypotheses at any fixed precision. It gives no example with $V=1$. To establish finiteness by Trial 17 one would still need a bound uniform in $G$ on the exact prime unit fiber. This ends my verification of the proposed test.
