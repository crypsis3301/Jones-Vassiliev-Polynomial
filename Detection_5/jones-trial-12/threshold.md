# A finite matching test for the full Jones polynomial

Take any classical knot diagram and add two Reidemeister I curls. Choose one whose $0\to1$ change splits off a small circle, the other whose change merges one. Mark the small arc of the merging curl. Write $c$ for the new crossing count, $c\ge2$. Let $G$ be the graph of nonzero differential entries of the reduced enhanced-state cube over $\mathbb F_2$, forgetting direction. Let $J$ be the sum of absolute values of the coefficients of the ordinary Jones polynomial, normalized to one on the unknot. In the Cartesian power $G^{\square n}$, let $a_n$ denote the minimum number of uncovered vertices of a matching.

**Theorem.** For every integer $n\ge256c^2$,
$$ a_n=J^n . $$
Every edge belongs to some maximum matching. In particular $V_K=1$ if and only if there is a matching leaving a single vertex uncovered at that power. When $V_K=1$, any vertex on the majority side of the unique unbalanced component can be that uncovered vertex.

The number of tensor factors in this statement is polynomial in the crossing count. The graph itself can be exponentially large. This is an equivalence of mathematical tests, without a computational efficiency claim.

## Proof

Use [connectivity](hall.md) and its [independent check](hall-review.md). The half of the cube with an isolated marked circle is the unreduced cube on the other diagram. It has no singleton quantum row after adjoining the other half. Indeed every state of the joined half has a neighbor in the isolated half. In the isolated half a state with both labels on the remaining circles has an incident edge by exchanging unlike labels on neighboring circles. All labels $1$ on the remaining circles allow the marked merge. All labels $X$ there allow an incoming differential at any one-bit, since both $X$ and $X\otimes X$ have preimages under the respective local maps. If all bits are zero, the unmarked split curl allows an outgoing split. Thus every component has at least two vertices.

Every component has at most $V=4^c$ vertices, since there are $2^c$ resolutions and a smoothed knot has at most $c+1$ circles including the fixed marked circle. Every vertex has degree at most $2c$, since each crossing contributes at most two enhanced neighbors.

Use the product flow in [the matching proof](hall.md), for a word of $n$ such components. We make all constants explicit. For one component let $L$ be its graph Laplacian, $P(t)=\exp(-tL)$, $\chi$ its two-color function and $\eta$ its mean. Put $\epsilon=1/(8c)$. By contraction and $\|L\chi\|_\infty\le4c$, the signed heat value $\chi(w)(P(t)\chi)(w)$ is at least $1-4ct$ on $[0,\epsilon]$. At $\epsilon$ write
$$
 P(\epsilon)=e^{-1/4}\sum_{j\ge0}\frac{(1/4)^j}{j!}(I-L/(2c))^j .
$$
The matrix in parentheses is stochastic. The zeroth term gives same-color mass at least $e^{-1/4}$ and the first gives opposite-color mass at least $e^{-1/4}/(8c)$ at every vertex. Consequently $\|P(t)\chi\|_\infty$ and $|\eta|$ are at most $u=1-1/(8c)$ for $t\ge\epsilon$. The first positive eigenvalue is at least $1/V^2$. For a mean-zero vector, connect a minimum and maximum by a path and use Cauchy–Schwarz, bounding its squared norm by $V$ times the squared range and the squared range by $V$ times the graph energy. Thus
$$
 \|P(t)\chi-\eta\|_\infty\le V^{1/2}e^{-t/V^2}.
$$

As in the product lemma, at every vertex the signed potential is at least
$$
 \frac{1}{8c(n+1)}-\epsilon u^n - n u^{n-1} V^{5/2}
 \ \ge\ \frac{1}{8c(n+1)}-2n e^{-(n-1)/(8c)}4^{5c/2}.
$$
Indeed the first term bounds the integral of $(1-4ct)^n$ on $[0,\epsilon]$ from below, and the last integral uses the telescoping product. This is strictly positive. To see it, $n(n+1)e^{-(n-1)/(8c)}$ decreases for $n\ge256c^2$. At the left endpoint the logarithm of $16c n(n+1)e^{-(n-1)/(8c)}4^{5c/2}$ is bounded above by
$$
 14+5\log c+1/8 + (5\log 2-32)c<0,
$$
using $\log c\le c-1$.

The resulting positive edge flow, normalized as in the product lemma, saturates every vertex of the smaller part and gives an equal weight at most one at each vertex of the larger part. If the parts differ in size by $d>0$, add $d$ dummy vertices on the smaller side, each joined to every larger-side vertex with weight the reciprocal of the size of that larger side. This fills every deficit. A doubly stochastic matrix is a convex combination of permutation matrices supported on its positive entries. For completeness take a perfect matching by Hall's condition, subtract its minimum weight on that matching, and iterate on the residual equal row and column sums until zero. Every positive edge therefore occurs in some perfect matching. Dropping the dummies proves the edge assertion, and when $d=1$ it proves the choice of uncovered vertex.

Each component of $G$ is exactly one quantum row. Each component in the product has signed imbalance given by the product of the row Euler characteristics. Thus the sum of absolute imbalances is $J^n$, and the matchings just constructed attain it. A knot with $J=1$ has a single monomial, necessarily one by value and derivative at one. For such a knot only the word of $n$ copies of the quantum-zero row is unbalanced, by exactly one.

## Exactly what would still have to be proved

At $n=256c^2$ choose the tensor differential matrix over $\mathbb F_2$ and let $M$ be its dimension. In a near-perfect matching orient each edge by the differential, obtaining $(M-1)/2$ source labels and as many distinct target labels. Group the matchings by their source set and target set. The following are equivalent on a unit.

1. Some group has odd size.
2. Some submatrix on disjoint source and target sets of that size has odd determinant.
3. The knot is the unknot.

Indeed a determinant counts the corresponding matchings modulo two, and the [square-zero rank argument](planner.md) gives the maximal disjoint minor of size equal to the differential rank. That rank equals $(M-h^n)/2$ where $h$ is the reduced mod-two Khovanov rank of the original knot. Apply [Kronheimer and Mrowka](https://arxiv.org/abs/1005.4346) and universal coefficients. If the knot were nontrivial, no group would be odd, although the union of the groups would cover every graph edge. The graph result alone gives no upper estimate on those cancellations.
