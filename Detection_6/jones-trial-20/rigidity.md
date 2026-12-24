# Exact Jones units and the finite coloring actions of braids

Use [ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76c90e6d98f90120aca6980a79e43abd7a) and the group and braid conventions of [the simultaneous congruence argument](quantum.md). The following argument works over the generic Laurent field. It uses no changes in twist parameters and requires no initial knot with a second successful closure.

For a classical knot $K$ let $a(K)=|\mathrm{Hom}(\pi_1Y_2(K),A_5)|$. Write **F** for finite prime support of these integers on all nontrivial prime knots with ordinary normalized Jones polynomial identically one. On arbitrary knots with that identity the support is the same, by [multiplicativity and factorization](../jones-trial-19/transfer.md).

## Dichotomy

On $k$ strands compare two braid actions.

* The **full generic bracket** is the invertible element of $\mathrm{TL}_k(\mathbb Q(A))$ given by $\sigma_i\mapsto A\,1+A^{-1}e_i$ with loop value $\delta=-A^2-A^{-2}$. We compare elements up to a nonzero scalar.
* The **color action** on $A_5^k$ uses the adjacent update $(x,y)\mapsto(xy^{-1}x,x)$. There is no quotient on these tuples.

**If in any degree two braids agree projectively in the first action and disagree in the second, then for every integer $j\ge0$ there is a classical knot with**
```math
                           V_K=1,\qquad a(K)=1+240j.
```
The knots realizing these precise counts are not asserted to be prime. Every prime $p>5$ then divides a count on a nontrivial **prime** Jones unit, by choosing $j$ modulo $p$ and factoring the knot. No prime at most five ever divides such a count. Thus omitting even **one** prime $p>5$ forces the color action in **all** degrees to factor through the projective generic bracket braid image.

One gets a stronger count list $1+120j$ if a discrepancy occurs on tuples of double transpositions in $A_5$ or tuples of transpositions in $S_5$, with ordinary Hurwitz action $(x,y)\mapsto(xyx^{-1},x)$. In particular **F** forces all three actions to factor. This conclusion needs no nonconstant coloring of an existing unit.

There is a precise version on the smaller module of planar pairings of $n=2m$ points. Write $J_n$ for this generic braid representation, $X_H$ for the generating Hurwitz orbit modulo automorphisms defined below, and $\rho_H$ for its permutation action. For each of three targets $H$, if
```math
                  \ker(\mathbb P J_n)\not\subseteq\ker \rho_H
```
for unbounded even $n$, then the indicated whole list of counts occurs, with step $240$ for $W$ and $120$ for the other two. In particular under **F**, for all sufficiently large even $n$ all three permutations of orbits are determined by **one projective matrix**. None is determined by reducing that matrix in any finite commutative quotient of the coefficient ring, even if one chooses a different quotient in each degree.

## How the count splits

Take the orbifold group $D=\Gamma\rtimes\langle\mu\rangle$ with $\Gamma=\pi_1Y_2(K)$ and $\mu$ a meridian of order two. In this paragraph assume determinant one, so $\Gamma$ is perfect. For each row let $e_H$ count the surjections from $D$ sending meridians into the indicated class, modulo automorphisms preserving that class.

| $H$ | Class | Size |
|---|---|---:|
| $G=A_5$ | double transpositions | 15 |
| $S=S_5$ | transpositions | 10 |
| $W=(G\times G)\rtimes\langle s\rangle$, with $s$ swapping factors | $L(x)=(x,x^{-1})s$ | 60 |

Then
```math
       a(K)=1+120(e_G+e_S+2e_W).                              \tag{1}
```
Indeed every nontrivial map to $G$ is onto, and each kernel accounts for $120$ maps. Conjugation by $\mu$ acts on these kernels. For each fixed kernel the induced order-dividing-two automorphism of $G$ is conjugation by a unique nonidentity involution in $S_5$ as in [the three-target calculation](quantum.md). This extends the quotient uniquely to the corresponding row $G$ or $S$. Conversely the image of $\Gamma$ on a surjection to $S$ is $A_5$ by the abelianization and index, and on a surjection to $G$ is $G$. Simultaneous conjugation by $S_5$ realizes all changes of identification with $G$. These yield the fixed kernels once each.

A moved pair gives a surjection to $W$ by using the two quotient maps exchanged by the deck action. Conversely the image of $\Gamma$ under any such surjection is $G^2$ by abelianization and index. Its two projections give distinct exchanged kernels. This unordered pair is intrinsic since the two simple factors are the minimal nontrivial normal subgroups of $G^2$. Its intersection is the kernel of the whole surjection from $D$, since the other coset maps outside $G^2$. Two surjections with this same kernel differ by an automorphism preserving the meridian class. This proves (1).

## Large alternating groups and the unknot closure

Use the top matching $(12)(34)\cdots(n-1,n)$ and the shifted bottom matching $(23)(45)\cdots(n,1)$. For the three rows, use the braid orbit $X_H$ of generating tuples of product one modulo simultaneous class-preserving automorphisms that contains all generating tuples paired at the top. Let $T_H,B_H$ be the top and bottom paired subsets. They are disjoint since the union of those two matchings is a single circle. The [monodromy argument](quantum.md) gives, for large even $n$,
```math
   \rho_H(B_n)\supseteq\mathrm{Alt}(X_H),\qquad
   |X_H|=\Theta(|C_H|^n),\qquad
   |T_H|=|B_H|=\Theta(|C_H|^{n/2}).
```
For the additional row $S$ the same [Roberts–Venkatesh theorem and Proposition 5.2](https://math.stanford.edu/~akshay/research/full.pdf#page=11) apply. Its derived group is simple, every nontrivial normal subgroup contains it, the quotient splits with order two, and the transpositions are one $A_5$-orbit generating $S_5$. A centralizing permutation is a centralizing even one times a power of the transposition. As for $W$, commutators of lifts with these generators therefore satisfy condition E. Paired tuples have the same lift invariant and their images give the claimed orbit. Here $B_n$ denotes the braid group, distinct from the bottom subsets $B_H$.

For a braid $\beta$ closing to a knot,
```math
                   e_H=|\rho_H(\beta)T_H\cap B_H|.           \tag{2}
```
This is the Wirtinger rule with involutory meridians. Generation is preserved, each top tuple propagates uniquely, and the action on the generating tuples by simultaneous automorphisms is free.

## From one moved orbit to prescribed intersections

Fix $n$ large and let $N=\ker(\mathbb P J_n)$ in $B_n$. If its image in one of the three permutation actions is nontrivial, normality forces that image to contain the whole alternating group. Indeed the alternating group is simple with trivial centralizer in the symmetric group. Restrict now to $N\cap P_n$, with $P_n$ the pure braid group. The alternating group cannot disappear, since otherwise it would be a section of the strand permutation group of order $n!$, too small. Take the derived subgroup $D_n=[N\cap P_n,N\cap P_n]$. Its projections on the three rows are either trivial or the full alternating group. Moreover the combined image is the direct product of the nontrivial projections. These simple groups have different orders for large $n$, so the assertion follows by Goursat's lemma and induction.

In one active row choose an even permutation sending $T_H$ to a set meeting $B_H$ in exactly $j$ elements. This is possible once $|T_H|\ge j$, $|T_H|\ge2$ and $2|T_H|<|X_H|$, with parity corrected by a transposition preserving the chosen set. Ask for the identity permutation in the other rows. Realize these instructions by $\beta\in D_n$. The plat is a knot by purity. Its unnormalized bracket equals the bracket of the unknot, since $J_n$ sends all elements of $N$ to scalars and sends their commutators to the identity **over the Laurent field**. Every pairwise signed crossing sum is zero for a commutator of pure braids, so the writhe also vanishes. Thus $V_K=1$ identically, in particular the determinant is one. Equations (1) and (2) give the promised integer. If the row is active in unbounded degrees, $j$ is arbitrary.

## From an arbitrary tuple to a moved orbit

Suppose a braid in the projective kernel in the full generic algebra on $k$ strands moves a tuple. In row $W$, conjugation of $L(y)$ by $L(x)$ gives $L(xy^{-1}x)$, so we can use the row's Hurwitz action in all three cases. Embed the braid on the first $k$ of $n$ strands, for every sufficiently large even $n$. It remains scalar on the pairing module by horizontal juxtaposition of identity strands. To obtain a point of $X_H$ starting with the given $k$ entries $x_i$, begin with adjacent pairs $x_1,x_1,\ldots,x_k,x_k$ followed by a tail of pairs generating $H$, padding with further pairs if needed. Use inverse Hurwitz moves to bring the first of each subsequent pair left through the leftovers, unchanged. The front is now the desired tuple, with the generating tail untouched. Moving the front while fixing the tail cannot be lost modulo automorphisms. This proves activity in all sufficiently large degrees, completing the first assertion by taking the quotient braid of the original two words.

Finally the rank of the pairing module is at most $2^n$. By [the finite linear group estimate](quantum.md), no subgroup of its reduction over a finite commutative ring has a section isomorphic to $\mathrm{Alt}(X_H)$ for large $n$, since even the smallest class has size ten. The same holds for any finite product of reductions. Thus the stated factorization in the missing-prime case would give genuine finite quotients of the generic braid images which cannot be obtained by any finite ring reduction.

The result does not assume that a projective discrepancy exists. A single unit determines just the value of a cap-to-cap matrix coefficient after writhe normalization. That is weaker than membership in the projective matrix kernel. The argument does not promote such an equality to a matrix equality.
