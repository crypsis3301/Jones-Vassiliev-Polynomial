# Review of the two rotated blocks

**Verified for all positive indices.** The question at [ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76) asks whether only finitely many nontrivial classical prime knots in $S^3$ have $V=1$. I received the proposed paired closure and count formulas, then read [the tangle](skein.md), [the coloring calculation](strategy.md), [the rank method](precision.md) and the two dependency reviews. Here is a verification including the orientation, the boundary match, and the exponential sum for this closure.

Use $M=B^n$ in the horizontal sum algebra of [the tangle proof](skein.md). Let $R$ be clockwise planar rotation through a quarter-turn. Set
```math
 L_n=\mathrm{num}(M+R(M)).
```

## Topology and orientations

The first block joins each horizontal pair and the second each vertical pair. Together they form one circuit. Traverse the first block from NW to NE and from SE to SW. The second is traversed from its new NW to SW and from its new SE to NE. In its original coordinates this is SE to SW reversed and NW to NE reversed, respectively. Both strands reverse. This preserves all oriented crossing signs within the rotating block. Each $T$ and its horizontal reflection have opposite writhe with the chosen orientations, so the total writhe vanishes. There are $40n$ crossings in the diagram.

The Alexander coloring calculation of [the tangle proof](skein.md) and [its determinant check](skein-review.md) gives an identity map from the left pair to the right pair with unique internal extension over any $\mathbb Z[z^{\pm1}]$-module. Reversing both strands exchanges incoming and outgoing undercolors at every crossing while keeping its sign. Solving the crossing relation backwards replaces $z$ by $z^{-1}$, so the same identity and uniqueness hold. The rotated block therefore imposes precisely the vertical equalities with unique extension. The single circuit forces all colors equal, giving trivial based Alexander module and $\Delta=1$.

The [cover argument](skein-review.md) applies to $M$ itself. At the first vertical join the windings $3,2$ give irreducibility and an amalgam mapping onto $C_3*C_2$. Its sole torus boundary is incompressible since a compression would give a solid torus. Twisting by $-3$ preserves the manifold. The remaining stack has winding two on the solid torus side, and all subsequent horizontal joins use essential annuli on incompressible tori. Thus irreducibility and a nonabelian subgroup persist, ensuring incompressible torus boundary at every stage. Reflection and rotation preserve these properties. The exterior numerator arcs and two adjacent joins between the blocks simply identify the full four-point spheres of the two tangle balls, up to collars. Their branched double covers glue along the full boundary tori. The result is irreducible with an injective torus, so cannot be $S^3$. A nontrivial knot decomposition would lift to a connected sum of two double covers neither of which is $S^3$ by the [Smith conjecture consequence](https://arxiv.org/pdf/math/0702783#page=5). Hence $L_n$ is a nontrivial prime.

## Exact coefficient divisibility

Write $(F,H)$ for the horizontal and vertical coefficients of $B$, and $(f,g)$ for those of $M$. The [coefficient vectors](skein-review.md) give $F+\delta H=1$ directly. Indeed $25-2\cdot12=1$ at degree zero and the neighboring coefficients of $H$ sum to those of $F$ elsewhere. Both $f$ and $f+\delta g$ multiply under horizontal sum, so $f=F^n$ and $f+\delta g=1$. Rotation swaps the two entries, without inverting $A$. The numerator closure thus has
```math
 V_{L_n}(A^{-4})=\delta fg+f^2+g^2+\delta fg
               =1+(1-\delta^2)g^2.
```
As $F$ has extreme terms $2A^{\pm28}$, $g$ has extreme terms $2^n A^{\pm(28n-2)}$. The extreme terms of $V-1$ are $-2^{2n}A^{\pm56n}$. This proves distinctness and nonconstancy.

Put $u=(F-1)/2$, which is integral with leading term $A^{28}$. For $m=v_2(n)$ the quotient $(F^n-1)/2^{m+1}$ is integral and reduces modulo two to $u$ for $m=0$, to $u+u^2$ otherwise. The first squaring yields the second residue and every further squaring preserves it after extracting one extra factor of two. Taking an odd power preserves the residue. Both residues are nonzero by their leading terms. As $\delta$ and $1-\delta^2$ are nonzero modulo two, $\delta g=1-F^n$ gives exact coefficientwise valuation $2+2m$ for $V-1$. The extreme coefficients exclude every odd common prime. Substituting $t=A^{-4}$ preserves content. Also $H(e^s)=8192s^4+O(s^6)$ by the same vectors and $g=H\sum_{j=0}^{n-1}F^j$. Thus
```math
 V_{L_n}(t)=1-3072n^2(t-1)^8+O((t-1)^9).
```
Removing the monic factor $(t-1)^8$ preserves content. For $n=2^k$ the precision $2k+2$ is at least $2\log_2 c(L_n)+2-2\log_2 40$.

## Counting the based colorings

The [wreath correspondence](strategy-review.md) at degree two counts actual homomorphisms from the branched cover group into $A_5$ by fixing just the NW color to the identity. Indeed killing the meridian square gives the semidirect product of the cover group by the meridian involution. A homomorphism $\rho$ of the cover group extends to the wreath product by $g\mapsto(\rho(g),\rho(Dg))$ and meridian to swap, with $D$ meridian conjugation. This is uniquely forced by the first coordinate. Conjugates of the swap have labels $(a,a^{-1})s$, giving involutory update $ba^{-1}b$. Thus the reversal of orientations introduces no additional condition.

For the first $M$ write the colors in clockwise order from NW as $(1,w,lw,l)$. By the [table](strategy.md), $w$ is a power of $l$, and $w=1$ unless $l$ has order five. In the latter case $w=l^j$ has multiplicity
```math
 c_j=[x^j]Q^n,\qquad Q=1706+205(x+x^{-1})\pmod{x^5-1}.
```
The second block in its **original** coordinates has clockwise colors $(1,l,lw,w)$. The output condition $wl=lw$ holds already. Thus $l$ must be a power of $w$ and $l=1$ unless $w$ has order five. If either is trivial, both are trivial and both extensions unique. Otherwise $j$ is invertible modulo five and $l=w^{j^{-1}}$. For each of the 24 elements $l$ of order five there are independently $c_j c_{j^{-1}}$ extensions. Inversion of exponents in $Q$ gives $c_4=c_1$ and $c_3=c_2$. Consequently
```math
 a_n=|\mathrm{Hom}(\pi_1Y_2(L_n),A_5)|
     =1+48(c_1^2+c_2^2).
```

## Every infinite set of indices

Let $a=(\sqrt5-1)/2$, $b=-(\sqrt5+1)/2$, $P=2116$, $\alpha=1706+205a$ and $\beta=1706+205b$. Fourier inversion gives $5c_1=P^n+a\alpha^n+b\beta^n$, with $a,b$ exchanged for $5c_2$. Using $a+b=ab=-1$ gives
```math
 a_n=1+\frac{48}{25}\left(2(P^2)^n-2(P\alpha)^n+3(\alpha^2)^n
            -2(P\beta)^n-4(\alpha\beta)^n+3(\beta^2)^n\right).
```
The six displayed bases strictly decrease and are greater than one. In particular $\alpha^2>P\beta$ follows from $\alpha>1800$, $\beta<1400$.

For $N$ distinct indices and any finite prime set $S$, let $d$ be the rank of the counts after deleting factors in $S$. The unstripped rank is at most $d+|S|$ by projecting valuation vectors. Divide the seven-term sum by $a_n$. The vectors of powers of the seven bases, starting with $1$, divided by $a_n$ lie in the torus subgroup generated by the vector of bases and the diagonal count subgroup, of rank at most $d+|S|+1$. Their second-to-first ratios distinguish all indices. A subsum with $s$ terms has at most $s-1$ real zeros before division, by dividing out its smallest exponential and applying Rolle's theorem inductively. Hence at most $7\cdot2^6-(2^7-1)=321$ indices are exceptional. [Evertse, Schlickewei and Schmidt, Theorem 1.1](https://arxiv.org/pdf/math/0409604#page=2) gives
```math
 N\le321+\exp\left(42^{21}(d+|S|+2)\right).
```
Thus every infinite set of positive indices has infinite stripped rank. Also $a_n\sim (96/25)2116^{2n}$ and $a_n\le60^{c(L_n)}$ from Wirtinger assignments. Hence $c(L_n)$ grows linearly in $n$ and the powers of two attain precision $2\log_2 c+O(1)$.

I reran the 2760-entry enumeration by total multiplicity from [the table](strategy.md) and joined the two boundary tables directly. The first two counts were $2017201$ and $23568498826801$. I also adapted [the Laurent arithmetic](check.py) in memory to verify the bracket identity, extreme degrees, content and Taylor term for $1\le n\le16$.

For every fixed $0<\epsilon<1$, eventually the powers of two satisfy precision at least $\lceil(1+\epsilon)\log_2(c+2)\rceil$. This rules out a rank bound at those thresholds. It does not decide a threshold at slope two without additive loss, or finiteness on the exact unit fiber.
