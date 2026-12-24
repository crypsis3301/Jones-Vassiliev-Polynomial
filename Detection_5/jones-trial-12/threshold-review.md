# Independent check of the finite matching test

The baseline is Detection_4 at `dcdfcce1`. The goal is to decide whether every classical knot in the three-sphere with ordinary normalized Jones polynomial one is the unknot. I reconstructed [the matching argument](hall.md) and [its explicit bound](threshold.md) from those files before checking the rank convention in [the planner](planner.md). I also checked the tensor factorization in [the gauge argument](gauge-review.md). I use the existing reduced Khovanov inputs in the planner, including unknot detection in rank one. I did not reverify the external detection theorem.

**Verdict.** Both matching results hold. At $n\ge256c^2$ in the specified two-curl presentation the minimum number of unmatched vertices is $J^n$. Every edge occurs in some maximum matching, and on a unit every majority vertex of the unique unbalanced component can be left unmatched. These are separate choices of matching. The first missing inference for detection is odd cardinality of some class of near-perfect matchings with prescribed source and target sets. A connected example below shows why even the stronger matching conclusions do not imply it for general based complexes.

## Geometry and degree

For an unreduced resolution with $k$ circles at height $t$, the levels $t-k,t-k+2,\ldots,t+k$ share a parity independent of the resolution. Flipping a zero to a one raises just one endpoint by two. Fix a level and two admissible resolutions. If both directions of change are needed, all additions are feasible away from the bottom endpoint and all deletions are feasible away from the top endpoint. Since $k\ge1$, one direction always works. If only one direction is needed, monotonicity between the two admissible resolutions suffices. This produces a path reducing Hamming distance at every step.

Within each such resolution, restore crossings between distinct circles to obtain a connected incidence graph, using connectivity of the knot projection. An edge transposition of unlike labels is realized through a common image $X$ or common preimage $1$, depending on the direction. Edge transpositions generate the symmetric group. Across a feasible merge there is at least one $1$ available since the bottom input level disappears. Place it at the merge. A split always has an output. These walks connect the entire unreduced level.

With the curl marked on its small loop, the isolated half fixes precisely one $X$ and otherwise gives the unreduced complex up to shift. Every vertex in the joined half connects to the isolated half by $m(X,1)=X$ or $\Delta(X)=X\otimes X$. Hence the nonempty quantum rows coincide with the connected components. In the two-curl construction choose the marked curl to merge, and the other curl to split, using disjoint local arcs. Both kinds of curls exist by interchanging the crossing choices. In the isolated half, mixed labels have a transposition walk, and all $1$ labels allow the marked merge. For all $X$ labels, any one-bit gives an incoming arrow by $m(1,X)=X$ or $\Delta(X)=X\otimes X$. If there is no one-bit, the other curl splits $X$. This also covers a crossing-free initial diagram. No singleton remains.

## Constants and positive weights

At most $c+1$ circles occur by changing the original knot pairings at the $c$ crossings one at a time. The mark fixes one label. Thus component size is at most $V=4^c$. Each local input or output has at most two possible neighbors at a given crossing, so $1\le\deg w\le2c$.

For the symmetric graph Laplacian $L$, the semigroup $P(t)=e^{-tL}$ is stochastic. Its action on the sign vector $\chi$ differs from $\chi$ by at most $4ct$ in sup norm, by integrating $-P(t)L\chi$. At $\epsilon=1/(8c)$ the Poisson expansion with transition matrix $I-L/(2c)$ gives mass at least $e^{-1/4}$ on the initial sign and $e^{-1/4}/(8c)$ on the opposite sign. Both exceed $1/(16c)$, giving $\|P(t)\chi\|_\infty\le u=1-1/(8c)$ thereafter, also bounding the mean in modulus. For mean-zero $z$, the path between extrema gives
$$
\|z\|_2^2\le V(\max z-\min z)^2\le V^2 z^\top Lz.
$$
The Euclidean norm of the initial deviation is at most $\sqrt V$, so the sup error from the mean is at most $\sqrt V e^{-t/V^2}$.

The product heat kernel factors. Integrating its sign vector minus its mean gives a potential $f$ with $Lf=\chi-\eta$ on the product, where $\eta$ is the product mean. The signed early integral before mean subtraction is bounded below by
$$
\frac{1-2^{-(n+1)}}{4c(n+1)}\ge\frac{1}{8c(n+1)}.
$$
The mean costs at most $\epsilon u^n$ there. On the tail, replace one factor at a time by its mean to bound the integrated error by $nu^{n-1}V^{5/2}$. Together the costs are at most $2n e^{-(n-1)/(8c)}4^{5c/2}$. The logarithmic derivative of $n(n+1)e^{-(n-1)/(8c)}$ is negative from $256c^2$ onward. At that endpoint the log of the ratio of this error bound to the early lower bound is at most
$$
\log(16\cdot256\cdot257)+5\log c+1/(8c)+(5\log2-32)c<0,
$$
using $\log(16\cdot256\cdot257)<14$ and $\log c\le c-1$. Thus $\chi f>0$ everywhere. For any finite list of nonsingleton connected bipartite graphs, choosing an integer $c$ large enough to bound degrees by $2c$ and orders by $4^c$ recovers the qualitative product lemma as well.

Write $p\ge q$ for the two side sizes. Taking the larger side positive, potential drops divided by $1+\eta$ are strictly positive and sum to $q/p$ on each larger-side vertex and one on each smaller-side vertex. Each of $p-q$ added vertices supplies $1/p$ to every larger-side vertex. Decomposing the resulting doubly stochastic matrix by repeated Hall matchings and minimum-weight subtraction uses every positive entry. Removing the added vertices proves both extension statements, including the freedom to expose any specified larger-side vertex when $p-q=1$.

In tensor powers no edge cancels, since only one coordinate can change. Each word of quantum rows gives one component with multiplicative signed imbalance, so summing absolute values gives $J^n$. For the one-curl case, $u_0$ singleton rows contribute $u_0\le J$. Words with $j$ nonsingleton letters account for $\binom nj v^j u_0^{n-j}$ vertices, where $v$ is the total nonsingleton order. Summing over $j$ below a fixed threshold costs a polynomial times $J^n$. If $u_0=0$, there is no such cost eventually. A single Jones monomial of norm one must be one by the knot value and first derivative at one. In that case only the constant word of the normalized degree-zero row has nonzero imbalance, of modulus one.

## Rank, parity and gauge

For differential $d$ of rank $s$, the span of $s$ coordinate vectors with independent images intersects $\ker d$ trivially. Since $\operatorname{im}d\subseteq\ker d$, projecting the image away from those coordinates is injective. Thus some order-$s$ minor has disjoint row and column sets. Over $\mathbb F_2$ its determinant counts exactly the parity of matchings with those targets and sources. With total size $M$ and one-copy homology rank $h$, tensor homology gives $2s=M-h^n$. Consequently $2b_n=h^n-a_n$. On a unit beyond the explicit threshold this becomes $2b_n=h^n-1$. An odd near-perfect class is equivalent to $h=1$, hence to the unknot by the inherited theorem.

For nonzero weights over a characteristic-two field, a directed square in different coordinates has exactly two length-two paths between its extreme vertices. Squaring to zero forces equal path products. The equality persists for arbitrary traversal using inverse weights on backward edges. In a fixed coordinate slice, a two-step path with endpoints in the slice cannot leave it by strict increase of the changing coordinate's grading. Restriction therefore gives a differential. Divide by the pulled-back weights from the root slices. Reordering the steps of any based loop by coordinate preserves the ratio product and leaves a concatenation of root-slice loops, all of ratio one. Path products now define a diagonal basis change. Restriction also detects equivalence of the slices. This verifies the bijection of gauge classes and, by tensor homology and independent choices in distinct components, the minimum $m^{(n)}=m^n$. This check concerns the factorization only.

## A connected control at every power

Suppose two bipartite graphs each admit a probability distribution positive on every edge with uniform endpoint marginal on each side. Their Cartesian product has the same property. Each side of the product consists of two sign classes. Pick a class on each side independently with probability proportional to its size. The two selected classes differ in one coordinate. Choose the common coordinate uniformly on its specified side and choose an edge of the other graph by its distribution, independently. Conditional on the classes, each endpoint is uniform in its class. All product edges occur with positive probability. This proves closure under arbitrary finite products by induction. Multiplying probabilities by the smaller side size gives the weights used in the dummy-vertex argument.

Now take the all-ones map $\mathbb F_2^3\to\mathbb F_2^2$ in consecutive degrees zero and one, all in quantum degree zero. Its graph is $K_{3,2}$ with the uniform edge distribution. It has a single nonsingleton row and imbalance one, so the preceding construction proves both extension conclusions at **every** positive power. Yet the differential has rank one, $h=3$, and $2b_n=3^n-1$. Every near-perfect class has even size. This is an abstract based complex. No realization by a knot is asserted, and the original detection problem remains open here.
