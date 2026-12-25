# Linear Jones precision and the weighted interval

Trial 21. Baseline [1cef0bf](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/1cef0bf04425265b9c0c4023190469d831350e9f). The target concerns the exact ordinary Jones identity, and the examples in this note are certified nonunits. This is an obstruction to replacing a condition in an upper bound for the whole interval.

## Statement

For all sufficiently large integer $N$ and every integer $1\le L\le \lfloor N/64\rfloor$ there are at least

$$
             c_0\,2^{(2N-76L)/4}/N^2
$$

distinct unoriented **prime** knots $K$ with $N<c(K)\le 2N$, $\Delta_K=1$, and
$$
 0\ne V_K-1\in 2^L(t-1)^{6L-2}(t+1)^{3L-2}\mathbb Z[t^{\pm1}].
$$
The largest power of two dividing all coefficients of $V_K-1$ is exactly $2^L$. The constant $c_0>0$ is absolute. In particular one may take $L=\lfloor N/64\rfloor$. At this precision the count is $\gg 2^{13N/64}/N^2$. The lower bound grows exponentially even with a fixed positive fraction of the crossing budget in each test.

Here is a precise consequence for the global weighted sum. Keep the same index $n=256[2(2N+1)]^6$, the same probability distribution on half-quantum rows of the $n$ mirror pairs, and the same weight $y e^{-y}$ with $y=np^2$. Change visibility to mean that the corresponding coefficient of the Jones polynomial of the total knot is nonzero **modulo** $2^L$. One may also restrict the interval to types with the stated Taylor agreement at the two signs, Alexander polynomial one and primeness. The resulting sum is at least
$$
             c_1\,2^{(2N-76L)/4}/N^4.
$$
In particular this grows exponentially. The original $Z_N$ counts all these examples with exponentially suppressed weights by [Trial 15](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/1cef0bf04425265b9c0c4023190469d831350e9f/Detection_6/jones-visibility.tex). We do not infer a lower bound of this kind on $Z_N$.

## A multiplicative operation on tangles

Use $t=A^{-4}$ and $\delta=-A^2-A^{-2}$. At a site with two opposite orientations, use $I$ for the vertical pairing and $F$ for the horizontal pairing. Use the writhe-corrected bracket of a tangle, taken before any closure, with each disjoint circle contributing $\delta$. On closing a full knot or link use one fewer loop factor. For a vertical tangle of two through arcs with top and bottom capped closure the unknot, its bracket $fI+gF$ satisfies $f+\delta g=1$. Thus it is $I+gX$ with $X=F-\delta I$. We will preserve both the **topological** cap condition and the through pairing.

Use the three-site exterior in [Trial 18](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/1cef0bf04425265b9c0c4023190469d831350e9f/Detection_6/jones-trial-18/higher.md) with the single Brunnian braid $[\sigma_1^2,\sigma_2^2]$. Here are full conventions for repeating the small computation in [check.py](check.py). Put twelve vertical strands in order $a_i,b_i,c_i,e_i$ for $i=1,2,3$. Cap consecutive pairs at the top. At the bottom cup the pairs $b_i,c_i$ and $e_i,a_{i+1}$ cyclically. Direct $a_i,c_i$ down and $b_i,e_i$ up. Shuffle the five singles $a_1,e_1,a_2,e_2,a_3$ to the left, keeping their order and passing them under the pairs, leaving $e_3$ on the far right. Apply the braid doubled without internal twists on the three pairs $b_i,c_i$, then undo the shuffle. There are $12+32+12=56$ crossings and writhe zero. The three sites are on $a_i,b_i$ below the inverse shuffle.

For the multilinear bracket of the exterior we have
$$
 P(I+x_1X,I+x_2X,I+x_3X)=1+H x_1x_2x_3.
$$
Indeed if a site has $I$, its bottom cup on $b_i,c_i$ slides up through the parallel crossings by Reidemeister II moves, deleting that pair. Deletion of any strand trivializes the commutator and the remaining shuffles cancel. The remaining sites are then capped. With actual through tangles this gives a connected sum of their capped closures, hence an unknot for our inputs. Algebraically any remaining $X$ is killed by a cap. This also follows from the eight direct bracket evaluations below.

Fill the first two sites with such tangles and view the complement of the last site as a new tangle, turning it by a quarter turn to make its pairing vertical. Indeed filling the last site with $I$ gives one component, so there is no closed component or vertical pairing in the complement. A diagonal pairing would join ends directed the same way relative to its boundary. Thus its pairing is horizontal before turning. Its capped closure is exactly the filling with $I$. Reversing the global orientation if necessary does not change the writhe. Pairing this exterior with a formal third input $I+xX$ gives $1+(1-\delta^2)g_{\rm out} x$ by the two closure evaluations. Therefore
$$
             g_{\rm out}=R g_1g_2,\qquad R=H/(1-\delta^2).
$$
The rotation takes place in the projection sphere. No new crossing, reflection or framing adjustment is required. One may move the exterior disk into the standard disk by an orientation preserving identification of the punctured sphere with its boundary marked, interchanging the two basis pairings.

For the choice of braid generator $A I+A^{-1}F$ the coefficients of $R$ starting at exponent $-38$ in steps of four are
$$
      (1,-4,5,-1,-7,13,-10,0,10,-12,6,1,-4,3,-1).
$$
Inverting the convention inverts $A$. The polynomial has order two at both $A^4=1$ and $A^4=-1$. To verify the calculation without a skein simplification, start with just the top matching of coefficient one. For each crossing keep the matching with factor $A^{\pm1}$ and add the matching obtained by cupping its two positions with factor $A^{\mp1}$. The cup joins the former partners or produces a loop factor if those positions were paired. For $X$ use factors $-\delta,1$ instead. Closing the first five bottom cups leaves a single arc so there is no final loop factor. This is the finite Laurent recurrence in the program.

## The starting tangle and iteration

Use the rotated pair $B=T+T'$ in [the Trial 18 tangle proof](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/1cef0bf04425265b9c0c4023190469d831350e9f/Detection_6/jones-trial-18/skein.md), where $T=((((1/2)+1)*2)+(-3))*2$ in the horizontal sum and vertical stacking notation of [Eliahou and Fromentin](https://arxiv.org/pdf/1610.05560). Here $T'$ reflects across the horizontal axis keeping the overpasses. The pair has 20 crossings, opposite orientations and writhe zero. Each 10-crossing half has through pairing after rotation and capped bracket a monomial, as follows also by multiplying the two bracket pairs in the program. Its capped closure is a knot, so after writhe normalization this monomial must be one by the value and derivative at one. It is an unknot by [Tuzun and Sikora's verification through 22 crossings](https://researchconnect.buffalo.edu/en/publications/verification-of-the-jones-unknot-conjecture-up-to-22-crossings/). The capped closure of the stacked pair is the connected sum of these closures.

Write $g_B$ for its $F$ coefficient. Its coefficients in steps of four starting at $-26$ are
$$
 (2,-8,18,-30,36,-30,12,12,-30,36,-30,18,-8,2).
$$
Its content is two, and the vanishing orders at $A^4=1,-1$ are four and one. Combining $L$ copies by any full binary tree of the preceding operations therefore gives a two-strand tangle $D_L$ with at most $76L-56$ crossings, capped unknot and
$$
                 g_L=R^{L-1}g_B^L .
$$
It has content $2^L$ by Gauss's lemma and the two orders are $6L-2,3L-2$. The cost adds at every internal vertex. No input is copied in using the operation.

## Inserting a companion

Close $D_L$ by the two sides of a zero-framed long companion $J$ with opposite orientations, in place of the plain caps. More precisely plug this two-parallel into the disk complementary to $D_L$, with the straight matching giving the caps of $D_L$. This defines a winding-zero pattern $P_L$ with $P_L(U)=U$. The capped parallel by itself bounds the embedded band, hence has bracket $I+g_JX$. Let $W(J)$ be the reduced bracket of the zero-framed two-parallel closed along its strands. We have
$$
 W(J)=\delta+(1-\delta^2)g_J,\qquad
 V_{P_L(J)}-1=g_L(W(J)-\delta).
$$
These formulas follow by the same two pairing evaluations as before. The pattern admits a meridian disk meeting it twice, once in each direction. Nontriviality of the polynomial for the companions below rules out wrapping zero since a pattern in a ball is independent of its companion. Hence the wrapping number is two. The Alexander satellite formula gives $\Delta=1$ because of winding zero and $P_L(U)=U$.

For any nontrivial companion the output is prime. Indeed no local knotted arc can lie in the pattern, since it would split off a summand of $P_L(U)$. The companion torus is incompressible by positive wrapping and nontrivial companion. A decomposing sphere in minimal position with the torus has only essential intersection circles on the torus by the innermost disk argument. An innermost such curve on the sphere bounds a disk meeting the knot at most once, impossible by incompressibility outside or wrapping two inside. A disjoint sphere would split a local summand inside the solid torus. See the details in [Trial 16, Section 1](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/1cef0bf04425265b9c0c4023190469d831350e9f/Detection_6/jones-trial-16/satellite.md).

Choose $J=A_1\#\overline{A_2}$ with $A_i$ hyperbolic two-bridge knots of $m$ crossings, having reduced alternating diagrams of the same writhe. The diagram for $J$ has $u=2m$ crossings and writhe zero. It is adequate on both sides, as each summand is alternating and joining the diagrams joins just one state circle from each. Its all-A and all-B circle counts $s_A,s_B$ sum to $u+2$. The blackboard two-parallel realizes the zero framing, has $4u$ crossings and is adequate with circle counts $2s_A,2s_B$. Indeed each all-A smoothing of a parallel crossing block gives the two parallels of each smoothing arc. The small crossings touch either different copies of a state circle or copies of the two distinct original circles. The same argument applies at B. See also [Futer, Kalfagianni and Purcell, proof of Lemma 6](https://arxiv.org/pdf/1002.0256).

Consequently the extreme exponents of $W(J)$ in $A$ are $4u+4s_A-2$ and $-4u-4s_B+2$, both with unit coefficients. The first switch merges two circles and every subsequent switch increases the circle count by at most one, so the extremes come from the two uniform states alone. They survive subtraction of $\delta$. In particular $W(J)-\delta$ has content one and span $12u+4$. This proves nonconstancy, and Gauss's lemma gives the claimed exact coefficient precision. The factorization implies the integral divisibility in the statement since $t=A^{-4}$, with powers of $t-1,t+1$ monic. Moreover the coefficient at $t^0$ in $V_K$ is odd, whence
$$
 c(K)\ \ge\ \mathrm{span}_t V_K
 \ \ge\ \mathrm{span}_t(V_K-1)
 =27L+3u-13 .
$$
Here $52L+56(L-1)$ is the $A$ span of $g_L$. The first inequality follows by the extreme state bound for a connected diagram.

## Counting distinct prime outputs

By [Ernst and Sumners' formula, reproduced by Suzuki on p. 7](https://arxiv.org/pdf/1606.04677), there are at least a constant times $2^m$ two-bridge knots even up to mirror image. Excluding the torus knots removes at most a constant per $m$, and the remainder are hyperbolic by the alternating hyperbolicity theorem. Pigeonhole the $2m+1$ possible writhes and take unordered pairs in one class. This gives at least a constant times $2^{2m}/m^2$ choices.

The multiplicity bound is uniform even though the pattern varies with $L$. Fix $L,m$ during this comparison. In the companion exterior the two hyperbolic knot exteriors are attached to a composing space. On gluing the pattern exterior along its outer torus, the multiset of hyperbolic JSJ piece types is the union of the fixed multiset of the pattern exterior with precisely the two companion exterior types. Indeed both gluing boundaries are incompressible. The pattern exterior is irreducible by positive wrapping and is not a product by wrapping two. Only adjacent Seifert pieces with matching fibers can merge, leaving the hyperbolic pieces unchanged. This is the usual JSJ gluing rule, see [Budney, Proposition 4.31](https://arxiv.org/pdf/math/0506523). Subtraction of the fixed multiset thus recovers the two companion exterior types, even in case of repetitions. By knot complement determination these recover the unordered pair up to mirrors. We selected one representative per mirror class.

Take $m=\lfloor(2N-76L)/8\rfloor$. The diagram has at most $76L-56+8m\le2N$ crossings. Conversely $27L+6m-13\ge 3N/2-30L-19\ge 33N/32-19>N$ throughout the stated range for all large $N$. The pair count proves the assertion.

## Weight of the examples and scope of the obstruction

When $V_K\equiv1$ modulo $2^L$ the same holds for the entire mirror power. Its sole visible row in the modified statistic is zero. Hence $p$ is the probability of equality of two independent sums of $n$ samples from the row law of $K$. This is at most $2/\sqrt n$ by the zero-atom argument of [Trial 15, Section 4](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/1cef0bf04425265b9c0c4023190469d831350e9f/Detection_6/jones-visibility.tex), which only uses nontriviality of the knot. Each row law has range of length at most $2N$. Indeed a height-$k$ state of a connected $c$-crossing diagram has at most $\min(s_A+k,s_B+c-k)$ circles. Its reduced quantum gradings up to a common shift are within the number of circles minus one of $k$. Thus the half-quantum span is at most $(c+s_A+s_B-2)/2\le c$. Each sum has variance at most $nN^2$. By Chebyshev, mass at least $3/4$ lies on at most $4N\sqrt n+1$ consecutive integers. Cauchy–Schwarz gives $p\ge(3/4)^2/(4N\sqrt n+1)$. Thus $np^2\le4$ and $np^2e^{-np^2}\gg N^{-2}$ uniformly. This proves the second assertion.

Conversely, for a knot of $c\le2N$ crossings, every coefficient of $V_K$ has magnitude at most $2^{2c}$ by the bracket state sum with at most $2^c$ states and at most $c+1$ circles per state. Hence a coefficient test of $V_K\equiv1$ modulo $2^{4N+1}$ already forces exact unity. This upper bound refers to testing the original knot polynomial directly. The necessity of linear order for this type of screening follows from the examples. There is no claim that one must use this screen or that these examples contribute substantially to the original $Z_N$.
