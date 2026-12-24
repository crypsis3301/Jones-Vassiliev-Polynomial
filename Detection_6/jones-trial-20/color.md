# A common shadow and the Jones state sum on a marked region

The target at [ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76) and [Trial 19](../jones-trial-19/RESULTS.md) is finite prime support of $a(K)=|\mathrm{Hom}(\pi_1Y_2(K),A_5)|$ on all classical knots with $V_K=1$ identically. This remains open. Here is an obstruction to using linear inequalities on a single shadow with a marked region. It extends [the four-polynomial average](../jones-trial-19/exact.md) from the closed Jones polynomial to the entire Jones state sum in that region, with its actual coloring distribution fixed.

## Statement

For each $n\ge1$ a single shadow has four resolutions $D_i$ representing prime knots of Alexander polynomial one and a fifth resolution $D_0$ representing the unknot. They agree on a two-strand box $B_n$ with $90n$ crossings. At most 54 crossings lie outside it. The four nontrivial knots have the same count
```math
                     a_n=1+600\cdot121^n .
```
The prime divisors of these counts form an infinite set. For the four nontrivial resolutions, base at the first input of $B_n$. The multiset of restrictions of all based colorings to **all semiarcs** of $B_n$ is identical, including multiplicities. Here semiarcs are cut at overpasses as well as underpasses. Even the exterior extension counts at every boundary assignment realizable inside $B_n$ agree.

Let $L_i$ be the bracket functional of the exterior on the entire two-strand skein over $\mathbb Q(A)$, with a loop worth $\delta=-A^2-A^{-2}$, the single circle normalized to one, and the fixed writhe correction of $D_i$. Then
```math
                   \frac14\sum_{i=1}^4 L_i=L_0.                        \tag{1}
```
Consequently the same exact average holds separately for every partial or complete smoothing in $B_n$, retaining the original writhe factors. Equivalently one can give the two resolutions of every crossing in the box independent formal weights and compare every coefficient. The four ordinary Jones polynomials are individually nonconstant.

This rules out strict linear separation of the unknot's **entire marked bracket data** from these four examples, even with the shadow, marked diagram, based coloring multiset there, and count fixed for the examples. The separating functional could depend arbitrarily on those common data. For instance one can weight each smoothing separately by an arbitrary statistic of the restricted colorings. The comparison uses those same weights on the reference bracket. The actual unknot has only the constant based coloring. Also (1) is stronger than the scalar unity condition, which by itself would only give $L_i([B_n])=1$. This construction gives no unity example and does not exclude nonlinear tests or tests using the exterior signs or colors individually.

## The common diagram

Use the four patterns of [Trial 19](../jones-trial-19/exact.md#four-patterns). In a six-plat with top $(12)(34)(56)$ and bottom $(16)(23)(45)$ use $w$ followed by its inverse. Between them cut out two neighboring parallel strands at positions $k,k+1$. The choices are
```math
 ((2,5,-1,-4,-1,-3,-3,2),3),\qquad
 ((-2,-2,3,-4,3,2,2),1)
```
and their sign reversals. Denote the resulting exterior tangles by $E_i$. The cut strands run oppositely on the unknot, hence each exterior joins the two input ends together and the two output ends together. In a rectangular drawing of the exterior these are two horizontal strings with straight connectivity. Indeed take the complement of the open cut disk on the projection sphere, drawing its boundary as a rectangle with the input pair on the top edge and the output pair on the bottom. This costs no crossings.

Stack the first and second such rectangles **horizontally**, using either the original signs or their negations for the active one. Make the other rectangle trivial by descending signs. This gives the four resolutions, and making both trivial gives the fifth. For the descending choice take the first string over the second everywhere and each string first over at its self-crossings when traversed from left to right. These two strings can be separated into upper and lower slabs, keeping short endpoint collars fixed. Each descending arc straightens there by using strictly decreasing height along its interior, with the collars returning to the boundary endpoints. Thus the inactive rectangles are trivial relative to their endpoints. Writhe correction removes any framing change. In particular the same $16+14$ exterior crossings suffice for all five drawings.

Insert the two zero-framed parallels of the long square knot $S$ followed by the box $B_n$ of two zero-framed parallels of $T(2,15)^{\# n}$. For $S$ use three positive and three negative doubled crossings, hence 24 crossings. For each $T(2,15)$ use the [90-crossing diagram](../jones-trial-19/diagonal.md#a-probe-with-a-trivial-cap-closure) with the framing corrected. The total exterior cost is 54. The all-inactive resolution bounds the ribbon along the whole long companion.

## The relative identity

Write $I$ for straight wires in the direction of the parallel, $E$ for the two caps, $P=E/\delta$ and $Q=I-P$. The zero-framed square-knot parallel has bracket $P+J_3(S)Q$ and writhe zero. In $B_n$ the four doubled crossings at each old crossing have cancelling oriented signs, and the framing correction on the two oppositely oriented strands contributes a writhe of absolute value 30 per summand.

More explicitly, take the usual zero-framed parallel of the writhe-zero long diagram obtained by adding 15 compensating curls before doubling. It has zero writhe and 120 crossings per summand. Straightening the two individual curls at each doubled compensating curl leaves the 30 compensating mutual crossings in the 90-crossing drawing. These Reidemeister I changes multiply every filled bracket by the same unit. Let $\omega$ be the writhe of the actual $B_n$ in the closed orientation. Thus its raw bracket is $(-A^3)^\omega(P+J_3(T(2,15)^{\# n})Q)$ and the common factor in the exterior functionals is $\eta=(-A^3)^{-\omega}$.

Let $c_i$ be the response of the original $E_i$ to $Q$ with its exterior writhe corrected. Its response to $I$ is one. The [explicit five-matching calculation](../jones-trial-19/exact.md#exact-jones-cancellation) gives $c_3(t)=c_1(t^{-1})$, $c_4(t)=c_2(t^{-1})$ and
```math
 \delta^2(c_1+c_3)=-\delta^2(c_2+c_4)
 =4-4s_1+2s_2-2s_4+3s_5-2s_6+s_7,\qquad s_j=t^j+t^{-j}.
```
Since the inactive rectangles disappear after writhe correction, the functional on $X=xP+yQ$ is
```math
        L_i(X)=\eta\big((1-c_i)x+c_i J_3(S)y\big),\qquad L_0(X)=\eta x .
```
This proves (1) in the full two-dimensional skein. In the actual filling $V_{D_i}=1+c_i(J_3(S\# T(2,15)^{\# n})-1)$. Each $c_i$ is nonzero. By the [baseline second-order computation](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/ab17fb76/Detection_1/JVP_unity_extensions.tex#L110-L139) the degree-two coefficient at $t=e^h$ of this third color is $-8(2+28n)$, since the Conway second coefficient of $T(2,15)$ is $3(225-1)/24=28$. Thus no filling is a unit. Winding zero and the trivial companion giving an unknot imply Alexander polynomial one. Wrapping is at most two, even, and positive by the nonconstant evaluation. Any local knot in the pattern would persist for the trivial companion. Thus [the proper satellite lemma](../jones-trial-16/satellite.md#1-a-bounded-number-of-companions-for-a-fixed-pattern) gives primeness.

## The marked coloring multiset

Use the [based correspondence](../jones-trial-19/transfer.md#colors-boundary-and-cyclic-solutions) with underpass rule $x\mapsto yx^{-1}y$. The [parallel enumeration](../jones-trial-19/diagonal.md#a-probe-with-a-trivial-cap-closure) shows that $B_n$ preserves both input colors individually. At input $(x,y)$ the numbers of internal colorings are $1,169^n,169^n,121^n$ for orders $1,2,3,5$ of $xy^{-1}$ respectively. Consequently the realizable boundary is precisely $(x,y)\mapsto(x,y)$.

At this boundary the number of exterior extensions is
```math
 \begin{array}{c|rrrr}
 \mathrm{ord}(xy^{-1})&1&2&3&5\\ \hline
 \text{extensions for each fixed input}&1&0&0&25 .
 \end{array}                                                        \tag{2}
```
Indeed replace $B_n$ by straight wires, retaining the marked inputs. This is the square-knot case $n=1$ of the [Trial 19 group calculation](../jones-trial-19/exact.md#computing-the-group-count). There is one constant coloring. All 600 others have order five at the marked pair, since the square-knot transport is trivial below order five, and the incoming and outgoing differences have the same order. The number 600 is $24[z^2](26+5z+5z^{-1})^2$ modulo $z^5-1$. Changing the base arc amounts to right multiplying all colors by the inverse color there, a bijection preserving the order. Automorphisms from $S_5$ act transitively on the 24 elements of order five. This gives 25 at each based pair, and simultaneous right multiplication gives (2) without basing. Gluing now assigns each internal coloring its fixed multiplicity from (2), proving the assertion for the full multiset and giving $a_n$.

For any finite set of primes, fix the valuations of $a_1$ at them. Choose $n\equiv1$ modulo the multiplicative orders of 121 modulo each corresponding prime power one higher than that valuation, skipping 11, which never divides $a_n$. All those valuations stay fixed along the progression while the counts grow unboundedly. Hence a prime outside the set occurs.

The table restriction in (2) matters. For $p=xy^{-1}$ of order five, prescribe the unrealizable box boundary $(x,y)\mapsto(p^2x,p^2y)$. The first two six-plat exteriors require total shifts 3 and 2 respectively in the [Trial 19 convention](../jones-trial-19/exact.md#computing-the-group-count). There is one assignment per fixed input pair at the required shift by transitivity and the 24 based solutions. The square-knot shift adds to the box shift since left multiplication of both colors by a power of $p$ preserves $p$. Thus the two exterior extension counts are respectively
```math
 [z^1](26+5z+5z^{-1})^2=260,\qquad
 [z^0](26+5z+5z^{-1})^2=726 \qquad (z^5=1).
```
An argument that uses those extra boundary values or the coupling of colors and signs within the remaining 54 crossings is still possible.

I reran the [Trial 19 exact check](../jones-trial-19/exact.md#exact-reproducible-checks) and the [parallel enumeration](../jones-trial-19/diagonal.md#a-probe-with-a-trivial-cap-closure) for one representative of each order, sufficient by transitivity. The two order-five histograms were 24 at shift 3 and 24 at shift 2, and the parallel multiplicities were $1,169,169,121$.
