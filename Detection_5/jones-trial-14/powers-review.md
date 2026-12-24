# Verification of tensor powers

**Verdict.** [Powers](powers.md) holds for the separate formal tests in [Models](models.md), starting from the supplied dcdfcce1 material. This is compatibility for every $n\ge1$ given a single formal completion. The universal conjecture asks whether every classical knot with normalized Jones polynomial one is trivial. The new conclusion concerns possible tests for that implication. It excludes no further knot and supplies no counterexample.

## Genuine connected sums

I checked [Ozsváth and Szabó, Theorem 7.1 and its proof, pp. 43–44](https://arxiv.org/pdf/math/0209056#page=43). Use the summand formula in the statement, in which the two factors have indices 1 and 2. In $S^3$ use the normalized Alexander filtration, additive on tensors. In the Laurent complex over $\mathbb F_2[t^{\pm1}]$ take each generator $x$ at $(0,A_x)$. A filtered term $x\mapsto t^u y$ lifts to
$$
 x\longmapsto U^u V^v y,\qquad v=A_x-A_y+u.
$$
Both exponents are nonnegative. For fixed endpoints the second exponent is determined by the first, so cancellation of terms before lifting is respected. The two exponents add along paths and on tensors. This lifts the differential, inverse maps and filtered homotopy identities. For a map of Maslov degree $q$, $M_y-2u=M_x+q$, hence
$$
 (M_y-A_y)-(u+v)=M_x-A_x+q,\qquad A_y+u+v\equiv A_x\pmod2.
$$
The ordinary connected-sum grading is normalized by the surviving degree-zero class at first filtration zero, which tensors to degree zero. Thus the specialization $U=V=W$ gives the graded equivalence used in Models. This uses chain homotopies directly, so specialization requires no flatness. The argument needs no compatibility with an involution on connected sums.

## Independent calculation

Tensoring an elementary contractible pair with any complex leaves it contractible by tensoring its contracting homotopy with the identity. The remaining tensor differential vanishes modulo $W$, proving minimality. On any tensor block of elementary pairs and singletons, choose a shortest pair $a\to W^e b$ and denote the remaining differential by $D$. Then $D=W^e L$ and $L^2=0$. For every remaining basis vector $z$ replace $bz$ by
$$
 b'z=bz+aLz.
$$
This shear is homogeneous and invertible. The differential sends $az$ to $W^e b'z$ and kills $b'z$. The same proof works with Bar–Natan weights, preserving $i$ and weighted $j$. This explains why picking the shortest nonsingleton factor gives the correct bar lengths even when individual lengths differ. Ties are harmless. The all-singleton block gives the sole free generator.

Exactly the tensor blocks whose factors are singletons or have length at least $k$ contribute to $B_k$. Counting their dimensions gives $B_k^n$, including one free generator. Summing $(B_k^n-1)/2$ counts total length. When $R>1$ the first $m$ terms contribute the whole limit after division by $R^n$. For $R=1$ total length stays zero. The formal dimension, signed Euler polynomial and extrema of the two gradings follow by ordinary tensor multiplication. The five-row bound is for a fresh completion of each power. The compatible tensor construction has span $nJ$.

## Example and checks

[Hedden, Proposition 7.1 with iteration index one](https://msp.org/gt/2007/11-4/gt-v11-n4-p08-p.pdf#page=57) gives the figure-eight double directly. At levels $0,-1$ the three Alexander ranks are $(2,5,2)$ and $(2,4,2)$ respectively. In each level the top injection and bottom surjection give ranks at least two in each parity direction for the linear equal-variable coefficient. Its square is zero, so both ranks are exactly two. This accounts for eight length-one pairs and the survivor at level zero. The [earlier formal blocks](../../Detection_4/05-colors.tex) have $h=17,J=4,w=1$. Translating the paired vertices by $(i,j)\mapsto(i+2,j+2)$ while fixing the isolated origin puts them in the five rows of Models, preserving all jumps, both graded comparisons and Euler cancellation. Thus $2T_n=17^n-1$. The Floer input is genuine. The formal Euler polynomial does not determine the actual Jones polynomial of these knots.

Run `python3 -IB jones-trial-14/powers_check.py` at the Detection_5 directory. All 60 checks passed. The [script](powers_check.py) computes binary ranks after reduction modulo $W^q$. The homology dimension of a free singleton plus pairs is $q+2\sum_e\min(q,e)$, so its first difference measures $B_q$ independently of the tensor splitting. Tests include contractible pairs, unequal lengths, ties, the free singleton alone and the rank-17 case through the third power.
