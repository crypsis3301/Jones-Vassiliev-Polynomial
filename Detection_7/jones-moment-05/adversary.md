# Rank at a cut, and cancellation on the unknot

I used the target in [target.md](target.md), [cuts.tex §§1–4](../jones-moment-04/cuts.tex), and the sibling checkout at 1cef0bf. The target is uniform $\log h(K)=o(c(K))$ on all oriented classical knots with $V_K=1$, with $h$ the reduced mod-two Khovanov rank. It would suffice to have this on powers of each fixed unit. I have no counterexample or proof of that assertion. The bounds below are on actual homology and require no Jones assumption. The obstructions use unknots, so satisfy every invariant test on units. Their crossing counts measure drawings, never minimum crossing numbers.

The comparison is with the exponent estimate in cuts.tex, the four-point disk tests in [geometry.md](../jones-moment-04/geometry.md), the relative bracket in Detection_4/09-tangles.tex and the formal examples in Detection_5/jones-widths.tex. I did not find these multiplicity statements in those sources. These are research arguments with small independent calculations, without a literature priority claim.

## Rank estimate

Work over $\mathbb F_2$ with $H=u^2$ as in cuts.tex. Open a marked point on a knot and cut the edges between groups of crossings. Use $D$ for the sum of tensor products with matching endpoint colors, the mark prescribed zero. Let $b$ bound the number $k$ of unmarked circles opened in a smoothing, so $b\le\lfloor m/2\rfloor$ suffices for $m$ additional intergroup cuts. Put
$$
 e=\dim H(D/uD),\qquad a_1=\#\{\text{elementary torsion bars of }D\text{ of }u\text{-length }1\}.
$$
The free rank of $D$ is one by localization. Then
$$
 h(K)\le e-2\lceil a_1/2^b\rceil,
 \qquad e\le 2^b\prod_T r(T),
$$
where $r(T)$ is the mod-$u$ homology rank of child $T$ with all ends zero. **For $b\le1$ one can replace the divisor by one**, giving
$$
 (h(K)-1)/2\le\#\{\text{bars of }D\text{ of }u\text{-length at least }2\}.
$$
In particular this applies to a four-point cut with a mark on one of the four wires. The trefoil cut into its three individual crossings has $b=2,e=15,a_1=7,h=3$, so this last estimate fails in general. Indeed every single-crossing tensor summand has only free or length-one bars.

### Filtration proof

At $H=0$ filter the reduced parent by the total quantum label degree on the $k$ opened circles, counting $1$ as $+1$ and $X$ as $-1$. The marked arc has degree zero. The differential never increases this degree. Between exposed components a merge or split drops it by one. A merge with an interior circle has degree-preserving part evaluation at zero and a split releasing one has degree-preserving part insertion of $X$. The extra terms drop degree by two. Interior saddles are unchanged. Thus the associated graded differential is the open mod-$u$ differential. It preserves the pairing of all endpoints, since open reconnections have coefficient $u$. At fixed pairings the exposed label space has dimension $2^k$, equally counted by compatible cut colorings. The first page therefore has dimension exactly $e$, and summing over pairings proves the product bound. Write $r$ for the rank of its first differential, induced by the boundary degree drop of one. Hence $h\le e-2r$.

At this first page write $M_k$ for the matrix of merges from the all-$1$ label summand at $k$ to the all-$1$ summand at $k-1$. Write $S_k$ for splits on the all-$X$ summands from $k$ to $k+1$. Here all-$1$ means the algebra unit on every unmarked exposed circle. At $k=0$ the label space is a singleton used as merge target and split source. These are disjoint diagonal blocks of a submatrix. A merge from all-$X$ vanishes, and a split from all-$1$ for $k\ge1$ retains at least one $1$ and creates at least one $X$. Thus
$$
 r\ge\sum_k(\operatorname{rank}M_k+\operatorname{rank}S_k).
$$

On $H(D/uD)$ the first Bockstein, induced by the coefficient of $u$, has rank $a_1$ by elementary decomposition. Its only terms are exposed reconnections. For fixed colors and merges it is $M_k$ restricted to compatible target rows and source columns. Indeed all four ports must have the same color, automatic for a compatible merged target. The degree-zero complexes and the induced maps inside the pairing spaces are independent of the colors. Whenever a row is compatible, all columns supporting it are compatible, since the source partition of the cut points refines the target partition. Thus restricting rows alone suffices. Fix a column basis of $M_k$ chosen among columns in the individual pairing spaces. The restrictions of these columns span after each row restriction. Each basis column is compatible for only $2^k$ color assignments, bounding the sum of the restricted ranks by $2^k\operatorname{rank}M_k$. Dually use a row basis for splits and the factor $2^{k+1}$. This proves $a_1\le2^br$. For $b=1$ every reconnection involves the marked arc and all cut colors are forced zero on any such edge. The sum of ranks then has no factor loss. In fact the two maps are the same two blocks on both sides, giving $a_1=r$.

## Four points can hide exponentially many bars of length two

Write $x=\sigma_1,y=\sigma_2$, $B=xy^{-1}$ on three strands from top to bottom. Take $B^nB^{-n}$ with a cap on strands 12 at the top and 23 at the bottom. Join the remaining two ends by an exterior wire. This is the unknot since the braid cancels and the caps are different. Cut between the braid blocks and once on the exterior wire, marking that cut. Each child is a two-string tangle in a disk. For $3\mid n$, the **unique color sector of $D$ with a free class** has at least
$$
 \frac{F_{2n-2}F_{2n-1}-1}{2}
$$
bars of $u$-length exactly two. Here $F_0=0,F_1=1$. In particular keeping only this sector and discarding all the length-one bars still leaves exponential multiplicity in the $4n$ crossings. The displayed four-point upper bound can overestimate actual parent multiplicity by this much.

### Computing the matching ranks

Label the matching of a child by the adjacent pair among the three junction ends that it caps, in order 12, 23. With all endpoints zero the two mod-$u$ ranks for the upper and lower tangles are respectively
$$
 (F_{2n-1},F_{2n}),\qquad (F_{2n},F_{2n+1}).
$$
For the lower bound, at $A=\exp(i\pi/4)$ and $q=-A^{-2}=i$, the bracket loop value is zero. In each fixed matching the graded Euler sum at $q$ equals the corresponding relative bracket coefficient up to a phase. Indeed a smoothing of cube height $j$ with $l$ interior circles contributes $(-q)^j(q+q^{-1})^l$ apart from a common factor. The usual grading has degree zero on open arcs. Its absolute value after summing is at most the homology rank. The same proof works with endpoints in different faces.

For clarity, the turnbacks $e_1,e_2$ at loop value zero act by $iE_{12},-iE_{21}$, satisfying the Temperley–Lieb relations. Thus $x,y$ act up to phase by
$$
 X=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
 Y=\begin{pmatrix}1&0\\-1&1\end{pmatrix},\qquad
 G=XY^{-1}=\begin{pmatrix}2&1\\1&1\end{pmatrix}.
$$
A cap on the top acts by rows $(0,1),(-i,0)$ respectively and one on the bottom by columns $(i,0)^t,(0,1)^t$ respectively. These conventions follow by applying each turnback, giving zero for an identical pair and the new cap otherwise. The words yield $(0,1)G^n$ and $G^{-n}(0,1)^t$. Taking absolute coordinates in cap order gives the two pairs above.

For the matching upper bound build each child from its cap toward the junction. Let $R_j$ be its open rank at matching $j$, and $L_j$ the reduced rank after capping pair $j$ at the frontier and joining the remaining end to the side wire, marked there. Adding a crossing at pair $i$ gives
$$
 R'_i\le R_i+L_i,\quad R'_j\le R_j,\quad
 L'_i=L_i,\quad L'_j\le L_j+L_i\quad(j\ne i).
$$
Indeed the through smoothing keeps the old open complex and the turnback smoothing gives matching $i$ with the old capped reduced complex. Its free frontier cap is a scalar arc. For the capped ranks the $i$ closure removes a curl, and the other closure has the two stated resolutions. These rank inequalities follow by the cube exact sequence. The first crossing of the upper block is a curl on the cap, leaving ranks $(1,0)$ and the same capped ranks as the bare cap. Directly its open two-state complex is evaluation or insertion of $X$, of rank one between dimensions one and two. The next crossing, at the other pair, gives both open ranks at most one and both capped ranks one. Indeed without the curl the two closures are single crossing unknots, and the turnback for the open recurrence uses a single unknot closure. The lower block starts immediately at the other pair and gives these same initial values. From then on the crossing indices alternate. The inequalities maintain upper bounds $R_i\le f_i,L_i\le f_j$ with $i\ne j$, starting at $f_1=f_2=1$ and updating $f_i\gets f_i+f_j$ at crossing $i$. This gives exactly the Fibonacci upper bounds.

### Which bars survive

For $3\mid n$, both blocks have trivial strand permutation. Each strand has an even number of crossing visits, since its position changes by one per visit. Starting all three strands at color zero and flipping on both strands at every crossing returns all three to zero. This agrees with the caps and mark and is the unique surviving coloring after localization, by the single-component argument of cuts.tex. Thus all cut endpoints have color zero in that sector.

On either open child the coefficient of $u$ can only interchange the two matching spaces. Indeed in a disk a saddle reconnecting open arcs without changing any circle switches the matching. A single arc reconnecting to itself without a circle would require a path pairing opposite ports outside the crossing while the other two reach the common exterior boundary, impossible by planarity. The first Bockstein homology on that child has dimension at least the absolute difference of the two ranks. On the tensor product this differential is the tensor differential, so its homology has dimension at least $F_{2n-2}F_{2n-1}$. This counts one free generator and two per bar of length at least two. The reverse cut maps kill all torsion of $D$ by $u^2$ because $b=1$ and the parent unknot has none. This proves the claim.

## Every balanced cut with few edges can be expensive

There are unknot diagrams of $N=24n+2$ crossings passing all four-point disk tests through $N-2$, such that for **every** partition into groups of at most $2N/3$ crossings with $m=o(N)$ edges between groups,
$$
 e\ge \prod_T r(T)\ge (2+\sqrt3)^{N/18}\exp(-O(m)).
$$
The constants are absolute and any edge can be marked. This controls the first page, with no assertion about the survivor sector alone for these diagrams.

Put
$$
 P=xyx^{-1}y^{-1}x,\qquad Q=yxyx^{-1}yx^{-1}y^{-1}.
$$
Both equal $y^{-1}x^2$ by $xyx=yxy$. Take the ordinary braid closure of
$$
 (PQ)^n (P^{-1}Q^{-1})^n xy^{-1}.
$$
This reduces to the closure of $xy^{-1}$, the unknot by two destabilizations. The generator indices alternate cyclically. Each crossing is joined to its neighbors at distances one and two in both directions, so the graph is the square of the cycle. Every four-edge cut isolates one crossing. Indeed a nonempty proper subset has an even positive number of cyclic transitions. If there are at least four, zero distance-two transitions would require the alternating partition, with $N$ cyclic transitions. If there are two, both sides of size at least two would force four more at distance two. This also rules out smaller cuts. A four-point disk with one to $N-2$ crossings can therefore have only a singleton, with four distinct attaching edges and the diagonal pairing, impossible without a crossing.

### Recovering a braid interval

Take connected components of the induced graph on each group, temporarily ignoring the mark. The all-zero rank factors over these components. A component occupies an interval in cyclic order, with only isolated single-vertex holes. Indeed two consecutive missing vertices break the distance-one and distance-two connections, and at least one such gap exists for each group because it omits at least $N/3$ vertices and $m=o(N)$. Use the maximal stretches between these gaps, beginning and ending at included vertices. The number of components is at most the number of cyclic transitions and the total number of holes is at most $m$. Each hole has two adjacent transitions and each transition can serve at most two holes.

For a component with $s$ holes, complete its interval to the original open three-braid segment, using arbitrary crossing signs in the holes. This just reconnects the cut ends and adds the missing crossings and any missing wires. An extra marked cut internal to that component is rejoined too. The spectral norm of the resulting two-dimensional bracket matrix at loop value zero is at most $2^s$ times the component's all-zero rank. Indeed the sum of absolute matching coefficients of the component is bounded by its rank, as above. Each hole has two unit-modulus smoothing weights. Reconnecting creates either a loop, giving zero, or a single matching for each choice. Each of the five three-strand planar matching matrices $I,e_1,e_2,e_1e_2,e_2e_1$ has norm one. In particular every component has positive rank by invertibility of a completed braid matrix.

### Avoiding cancellation at the junction

Write $M=Y^{-1}X^2=\left(\begin{smallmatrix}1&2\\1&3\end{smallmatrix}\right)$ and $\lambda=2+\sqrt3$. The three consecutive stretches have matrices $M^{2n},M^{-2n},G$. Ignore the entire group containing the first crossing of the negative stretch. For every remaining component, restore each hole with the original sign except at this first negative crossing. If present in the interval it is a hole, and changing $x^{-1}$ to $x$ inserts $U=X^2$ just before $M^{-2n}$.

For all sufficiently large $n$ any such interval of length $L$ has completed matrix norm at least $c\lambda^{L/6}$ for an absolute $c>0$. To see this, extend its ends to whole $P,Q$ or inverse blocks and to the whole $G$ if needed, at bounded cost in norm because the extra words have bounded length and bounded inverse norm. If the interval starts inside the first negative block and omits the junction, use its original sign for the added prefix. Any end factor $G$ can be removed at bounded cost. No stretch is crossed twice at the same junction since $L\le 2N/3+m$ before padding. The sum of the absolute block exponents is at least $L/6-O(1)$, as consecutive pairs of the lengths five and seven have total twelve.

Let $P_+,P_-$ be the two spectral projections of $M$ for $\lambda,\lambda^{-1}$. At the positive-to-negative junction $P_+ U P_-\ne0$ and at the negative-to-positive junction $P_- G P_+\ne0$. Neither $U$ nor $G$ preserves either eigenline of $M$, since the two lines are conjugate over $\mathbb Q(\sqrt3)$ and each rational matrix fails to commute with $M$. For one transition, left and right projection onto the expanding eigenspaces gives exactly the corresponding nonzero matrix times $\lambda$ to the sum of the absolute exponents. For two transitions the middle stretch is a whole power $M^{\pm 2n}$. After left and right projection and division by the same growth factor the result is a composition of the two nonzero maps on lines, plus an error of norm $O(\lambda^{-4n})$ from the other middle eigenspace. This proves the uniform lower bound, including a single uninterrupted power by its spectral radius.

At least $N/3$ vertices remain outside the discarded group. Multiplying the interval estimates, absorbing the bounded factors per component and the $2^s$ costs proves the claim. The all-zero colors contribute to $e$ directly. Also $b\ge2$ for these partitions. One checkerboard smoothing of the alternating-index shadow consists of one long parity cycle of distance-two edges and the triangles on the consecutive triples centered at vertices of that parity. This follows by tracing the two sides of the outer braid strands and the successive triangular gaps. The long cycle is split since confining one parity to a group would force linearly many transitions to the omitted vertices. At least two triangles are split because the others, if all but one, would form an overlapping chain containing all but at most one vertex. At most one split circle is marked. Thus the numerical bound involving $2^b$ above is still exponential here.

## Checks and boundary of the conclusion

Run `python3 -IB jones-moment-05/adversary.py` from the workspace root. The script uses the local cut checker for the elementary cubes. It tests the filtration, the first Bockstein rank and the inequalities on 80 cuts, verifies the four-point matching ranks for $1\le n\le4$ and gets all-zero first Bockstein homology dimensions $0,2,15,104$. It checks the shadow, corrected matrices and a weaker numerical growth inequality on 381,936 intervals. These finite tests complement the arguments.

The examples rule out subexponential control of these intermediate ranks by the unit hypothesis on arbitrary drawings. The second family also rules out obtaining such control by optimizing the balanced cut subject only to the four-point disk tests. Neither applies a lower bound to the final parent rank. Both families admit global simplification. New input controlling actual cancellations or using genuine minimum diagrams is required for this approach, and no improvement specific to the actual rank of Jones units follows here.
