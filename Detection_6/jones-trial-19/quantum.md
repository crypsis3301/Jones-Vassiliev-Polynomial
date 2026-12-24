# Quantum invariants of the cover and an exact linear obstruction

Starting from [ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76) and [Trial 18](../jones-trial-18/double.md), the question is whether finitely many rational primes suffice for all
```math
a(K)=|\mathrm{Hom}(\pi_1Y_2(K),A_5)|
```
on nontrivial prime classical knots satisfying $V_K(t)=1$ identically. I do not obtain this bound. I get a cover restriction and a sharp obstruction to linear extraction from the *whole* polynomial. The obstruction concerns formal sums only.

## What the entire Jones polynomial determines linearly

Let $F$ be freely generated over $\mathbb Z$ by all nontrivial prime knots of determinant one. Extend $V$ and $a$ linearly to $F$. Then
```math
                        a(\ker V)=120\mathbb Z.
```
Thus even allowing a different integral linear formula for each modulus, the moduli for which $a$ can be recovered linearly on these generators are exactly the divisors of $120$. The same conclusion holds for affine formulas. This tests an approach that would first recover the finite-group invariant from the ordinary quantum invariant, then specialize to one.

Indeed, by the [homology-sphere argument](../jones-trial-18/double.md) each nontrivial map is onto, since all proper subgroups of $A_5$ are solvable. The free action by postcomposition of $\mathrm{Aut}(A_5)=S_5$ on surjections yields $a(K)\equiv 1\bmod 120$. Also $V_K(1)=1$, so coefficient sum recovers this residue, and any relation among the Jones polynomials has total coefficient zero.

For sharpness let $R$ be the sum of the twelve positive torus knots specified by `plus` below minus the twelve specified by `minus`. Each row is $p\mapsto[q_1,q_2,\ldots]$ for the knots $T(p,q_i)$. All are nontrivial prime knots. For odd coprime $p,q$, the [torus knot formula](https://educ.jmu.edu/~taalmala/OJUPKT/FinalPaper.pdf#page=10)
```math
 (1-t^2)V_{T(p,q)}(t)
 =t^{(p-1)(q-1)/2}(1-t^{p+1}-t^{q+1}+t^{p+q})
```
shows that $V$ involves only even powers, hence $V(-1)=1$. The opposite Jones convention simply inverts $t$.

The double cover is [the Brieskorn sphere $\Sigma(2,p,q)$](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnbries.pdf). Its group modulo the central regular fiber is the orientation-preserving triangle group of orders $2,p,q$. Equivalently, in Milnor's description the commutator subgroup of the central extension maps onto the triangle group since the three orders are pairwise coprime and its abelianization vanishes. Every surjection to $A_5$ kills that fiber. The three generators with product one must have nonidentity images, hence orders $2$, then $3,5$ in some order by coprimality and the possible element orders. If these divide $2,p,q$ respectively, the maps are exactly the isomorphisms from the resulting $(2,3,5)$ triangle group to $A_5$, after permuting cone points as necessary. There are $120$ of them. Otherwise there are none.

This short exact check compares all coefficients after multiplication by $1-t^2$ and identifies the knots with nontrivial maps.

~~~python
from collections import Counter
from math import gcd
plus={3:[13,17,25,41,43],5:[33],7:[11,25,33],9:[13],11:[19,23]}
minus={3:[19,23,31,67],5:[7,27],7:[13,17,31],9:[23],11:[15],15:[17]}
def check(rows):
    P=Counter()
    counts=[]
    for p,Q in rows.items():
        for q in Q:
            assert gcd(p,q)==1 and p*q%2
            e=(p-1)*(q-1)//2
            for i,c in [(0,1),(p+1,-1),(q+1,-1),(p+q,1)]:
                P[e+i]+=c
            if (p%3==q%5==0 or p%5==q%3==0):counts.append((p,q))
    return {k:v for k,v in P.items() if v}, counts
A,X=check(plus)
B,Y=check(minus)
assert A==B
print(X,Y)
~~~

The outputs are $[(3,25),(5,33)]$ and $[(5,27)]$. Thus $V(R)=0$ and $a(R)=120$. Even the number $(a-1)/120$ of distinct kernels on generators cannot be recovered linearly modulo any integer greater than one.

Adjoining the unknot $U$ to the free group makes the exact formal fiber transparent. All $U+nR$ have polynomial one and their extended counts are $1+120n$, realizing every possible residue-compatible integer. Each prime exceeding five divides some positive such integer by inversion modulo that prime. **These are signed formal sums of knots.** Neither positivity of the resulting integer nor the full Laurent identity realizes any $U+nR$ with $n\ne0$ as an individual knot. The argument does not exclude nonlinear recovery, inequalities, or an additional restriction that applies only to actual units.

## A genuine cover implication and its limitation

Write $Z$ for the unitary Fibonacci Reshetikhin–Turaev invariant. For every knot,
```math
 \left|\frac{Z(Y_2(K))}{Z(S^3)}\right|=|V_K(e^{\pi i/5})|.
```
Here is a derivation to specify the normalization. The [Fibonacci modular data, Appendix C.1](https://arxiv.org/pdf/2607.11108#page=47) have labels $1,\tau$, with $\tau^2=1+\tau$, $\phi=(1+\sqrt5)/2$, total dimension $D=\sqrt{1+\phi^2}=2\cos(\pi/10)$, twist $\theta_\tau=e^{4\pi i/5}$, and $S_{11}=1/D$. We use the unitary modular functor cutting rule and [Heegaard gluing formula](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/turaev5.pdf#page=237).

Present the knot as a $2m$-plat with adjacent pairs capped at each end, $m\ge2$. The double cover of the bridge sphere has genus $g=m-1$. The two trivial tangles lift to handlebodies, as cutting along the bridge disks gives the construction from two balls joined along $m$ disks. Each adjacent half twist lifts to a Dehn twist about the lift of the connecting arc, as seen on the double cover of a two-point disk, an annulus. Let $P_i$ project orthogonally onto label $1$ at this curve. Disjoint-curve projections commute. Adjacent curves intersect once and occupy a one-holed torus. On its boundary-label $1$ summand they are rank-one projections on the local torus factor, related by $S$ up to diagonal phases, giving
```math
 P_i P_{i+1} P_i=D^{-2} P_i.
```
On the boundary-label $\tau$ summand both vanish since cutting with label $1$ would give the inadmissible triple $(1,1,\tau)$. The reverse relation follows as well.

Thus $e_i=D P_i$ satisfy the Temperley–Lieb relations at loop value $D$. Choose $A=i e^{-\pi i/20}$, so $-A^2-A^{-2}=D$ and $A^{-4}=e^{\pi i/5}$. The bracket crossing $A I+A^{-1}e_i$ has eigenvalues $-A^{-3},A$ on labels $1,\tau$, with ratio $-A^4=\theta_\tau$ in the order $\tau$ over $1$. It therefore realizes the lifted twist up to phase. Reversing all twist conventions complex conjugates the evaluation.

For the unit vector $v$ of the empty handlebody, the odd curves bound disks, so $E v=v$ for $E=\prod_{j=1}^m P_{2j-1}$. In the abstract Temperley–Lieb algebra $E x E=c(x)E$ for every diagram $x$. Stacking the paired cups and caps shows that $c(x)$ is the unnormalized plat evaluation (each closed loop worth $D$) divided by $D^m$. Consequently the braid's vacuum matrix entry has magnitude $|V_K(A^{-4})|/D^{m-1}$. Writhe correction has modulus one. Heegaard gluing with unit handlebody vectors multiplies this magnitude by $D^g$ when normalized by $Z(S^3)$, since $|Z(S^3)|=1/D$ and the squared handlebody norm is $D^{g-1}$. This proves the formula without asserting that the entire surface representation is a single Jones module.

In particular an actual unit forces the normalized absolute invariant of its cover to be one. This implication uses only one specialization. The [Mullins formula](https://pnp.mathematik.uni-stuttgart.de/igt/eiserm/publications/ribbonlinks.pdf#page=3) also forces the Casson–Walker invariant in that convention to equal $\sigma(K)/4$, using only the first jet at $-1$. Neither calculation bounds the number of icosahedral quotients. In particular the vacuum matrix entry need only have magnitude $D^{-g}$, strictly less than one for $g>0$, so equality in Cauchy–Schwarz cannot imply that the braid fixes the handlebody vector. A step using the full identity on a single knot to control finite-group counts remains missing.
