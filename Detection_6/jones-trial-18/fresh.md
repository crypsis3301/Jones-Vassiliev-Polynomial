# Trial 18 independent exploration

## Before reading prior strategies

The target is finiteness of nontrivial prime classical knots in $S^3$ with normalized ordinary Jones polynomial 1. The proposed intermediate target is an absolute bound on the multiplicative rank of the counts $\#\mathrm{Hom}(\pi_1 Y_3(K),G)$ as $K$ varies through these primes, independent of the finite group $G$. Here $Y_3$ denotes the cyclic triple branched cover.

My initial route is to treat finite group counts as braid traces via the meridional conjugacy class of a 3-cycle in a wreath product. The first test is whether even the cyclic counts, given by the Burau representation at a cube root, can descend to the ordinary Jones trace or its full skein quotient. In characteristic $p$ a determinant to exponent $p-1$ detects nonsingularity over $\mathbf F_p$. It is worth separating the loss of information in a *linear* trace from that in the original nonlinear condition $V_K=1$. A different first test is to use all Taylor coefficients at 1 to control the Conway value at a cube root. The order-two coefficient gives a congruence modulo 9, and one needs to understand if this actually iterates.

## A limitation of approximating the full identity

The frozen reference is [ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76). Its [cyclotomic argument](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/ab17fb76/Detection_4/jones-two-skill.tex) detects each fixed nonunit as the order grows. [Trial 17](../jones-trial-17/explore.md) already supplies the wreath-product formula, the congruence and a counterexample to using just two specializations. The following test takes the cyclotomic and Taylor conditions together and allows arbitrary prescribed orders.

**Proposition.** Choose any finite product $F$ of cyclotomic polynomials with arbitrary repetitions, any finite list of ring maps from $\mathbb Z[t^{\pm1}]$ into finite commutative rings, and any finite list of finite groups $H$. There are infinitely many distinct nontrivial prime knots $K$, all of bridge number at most four, satisfying simultaneously

* $F\mid V_K-1$ and every listed map sends $V_K$ to 1,
* $\det K=1$ and $H_1(Y_3(K);\mathbb Z)=0$,
* $A_H(K)=1$ for all listed targets and all finite solvable targets.

Here $A_G$ denotes the count in the question. Consequently the supremum of the multiplicative ranks for this relaxation is infinite by the single-group theorem of Trial 17, even after stripping primes dividing the target order and any fixed finite set of other primes. The target witnessing large rank is allowed to depend on the tests and the desired rank. All knots built below are certified Jones **nonunits**.

### Four-braid construction

Write $T=(\sigma_1\sigma_2)^3$, $U=\sigma_3^2$, and $\delta=\sigma_1\sigma_2\sigma_3$ in $B_4$. For $m>0$ put
```math
 W_1=[T^m,U^m],\qquad W_{k+1}=[U^m,[T^m,W_k]],\qquad
 K_{k,m}=\widehat{W_k\delta},
```
where $[a,b]=aba^{-1}b^{-1}$. Each $W_k$ is pure and has exponent sum zero. Thus the closures are knots. The closure of $\delta$ is the unknot by successive destabilizations.

Use the bracket representation with writhe normalization and rescale each braid generator to $b_i=-t^{-1/2}\sigma_i=1+E_i$. Concretely with $t=A^{-4}$, the normalized crossing is $-A^{-2}1-A^{-4}e_i$ and $E_i=A^{-2}e_i$ for the cup-cap diagram $e_i$. Hence
```math
 E_i^2=-(1+t)E_i,\qquad E_i E_{i\pm1} E_i=t E_i,
```
and distant generators commute. The scalar rescaling cancels on $W_k$. For the images under this rescaling, denoted by the same letters,
```math
 (T-1)(T-t^3)=0,\qquad (U-1)(U-t^2)=0.
```
Indeed $D=b_1b_2b_1=b_2b_1b_2$ has $DE_1=-t E_2E_1$ and symmetrically $DE_2=-t E_1E_2$. Thus $T=D^2$ acts on both $E_1,E_2$ by left multiplication by $t^3$, and $T-1$ is a sum of nonempty words in these two letters. The second identity follows from $U-1=(1-t)E_3$.

Take $m$ divisible by 6 and all orders of roots in $F$. For $R=T,U$, with $a=3,2$ respectively, the identity gives
```math
 R^m-1=(R-1)\sum_{j=0}^{m-1} t^{aj}.
```
At any prescribed root $\xi\ne1$, at least one of $\xi^3,\xi^2$ differs from 1, so at least one power is the identity there. At 1 both are the identity, since the $b_i$ become involutions. In particular the exceptional roots for the two twists do not overlap. The commutator $W_1-1$ vanishes at each root. Each further pair of commutations raises its vanishing order by at least one, by
```math
 [a,b]-1=((a-1)(b-1)-(b-1)(a-1))a^{-1}b^{-1}.
```
Taking $k$ at least the maximum multiplicity in $F$ gives the claimed divisibility upon closure. Closure has no pole at nonzero roots, as is clear from the bracket in $A$. Divisibility descends to integral Laurent polynomials by monicity.

At each finite ring take $m$ also divisible by the multiplicative order of the image of $t$ times the characteristic of the ring. The geometric sums above vanish, so both powers are identity. This computation passes to closure even in small characteristics by adjoining an invertible fourth root $A$ of $t^{-1}$ via a monic equation, a free extension containing the original ring.

### Exact coefficient proving distinctness

Use $h=t-1$. At $h=0$ the $b_i$ give an image of the adjacent transpositions in $\mathbb Z[S_4]$. We use permutation expressions for their images. Since $b_i^2=1+h(1-b_i)$, to first order
```math
 T=1+h(3-P)+O(h^2),\qquad U=1+h(1-Q)+O(h^2),
\quad P=(12)+(13)+(23),\quad Q=(34).
```
For the first expansion use $T=b_1^2(b_2 b_1^2 b_2^{-1})b_2^2$. Now use Lie brackets in the group algebra and put $C=[P,Q]$. Direct multiplication gives
```math
 C=(134)+(234)-(143)-(243),\qquad [Q,[P,C]]=-2C.
```
Induction by the commutator identity yields
```math
 W_k=1+h^{2k} m^{2k}(-2)^{k-1} C+O(h^{2k+1}).
```
Closing the term $C\delta$ at $A=1$ gives $-6$. In fact the two positive permutations in $C$ times $(1234)$ are four-cycles and the two negative ones give transpositions. The permutations in $C$ are even so their generator rescaling contributes sign $+1$, and $\delta$ here uses the original normalized crossings. At 1 the Jones value for $s$ components is $(-2)^{s-1}$ by crossing changes. This gives $2-2\cdot4=-6$. Thus
```math
 V_{K_{k,m}}(1+h)=1-6(-2)^{k-1}m^{2k}h^{2k}+O(h^{2k+1}).
```
For fixed $k\ge1$ the positive multiples $m$ allowed above give infinitely many different Jones polynomials.

### Primality and finite targets

At $-1$ the $T^m$ identity holds since $m$ is even. Hence $V_K(-1)=1$ and the determinant is 1. A closed four-braid has bridge number at most four by closing the four monotone strands with return arcs. A nontrivial summand would have determinant 1 by multiplicativity and thus bridge number at least three. Indeed the double branched cover of a two-bridge knot is a union of two solid tori, since a trivial two-arc tangle lifts to a solid torus. If the cover has trivial first homology, the meridians meet once up to isotopy and the union is $S^3$, forcing the unknot by the Smith conjecture as in Trial 17. Two nontrivial summands would require bridge number at least five by [Schubert's formula, proved by Schultens](https://arxiv.org/abs/math/0111032). Thus these knots are prime.

At a primitive cube root the Burau matrix of $\sigma_3$ has minimal polynomial dividing $(x-1)(x+t)$, by the two-strand block $\left(\begin{smallmatrix}1-t&t\\1&0\end{smallmatrix}\right)$. Thus $U^m$ is the identity there since $3\mid m$, and $W_k\delta$ has the same specialized Burau matrix as $\delta$. The [Burau closure formula](https://www.mit.edu/~anser/files/burau.pdf#page=3) has denominator $1-t^4\ne0$ there, so the Alexander value agrees with that of the unknot up to a Laurent unit. The [cyclic cover order formula](https://msp.org/gt/2002/6-1/gt-v6-n1-p14-p.pdf#page=4) gives order 1. Every solvable image of a perfect group is trivial.

Finally for each prescribed $H$ use the finite group $H^3\rtimes C_3$ with the factor rotation. Braid generators act by invertible Wirtinger updates on quadruples of elements, hence by permutations of a finite set. Require $m$ divisible also by the orders of the permutations for $T,U$ for each such $H$. The action of $W_k\delta$ then equals that of $\delta$. Fixed quadruples with first meridian fixed to the rotation count $A_H$ by Trial 17, so the answer is 1.

## Remaining issue

The examples work in every neighborhood of the polynomial 1 defined by finitely many cyclotomic divisibilities and finite-ring evaluations, even with perfect triple-cover groups. One cannot infer a uniform rank bound from any such neighborhood, or from such a neighborhood augmented by finitely many prescribed target counts equal to 1. The knots vary with the neighborhood. Exact equality would require vanishing of the displayed later coefficient too. Nothing here bounds rank on the intersection, and I have no proof of the original finiteness assertion.
