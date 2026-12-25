# Trial 21 verification of the cancellation argument

I checked [strategy.md](strategy.md) and [strategy_check.py](strategy_check.py) against the target in [CONJECTURE.md](CONJECTURE.md) at the supplied baseline `1cef0bf04425265b9c0c4023190469d831350e9f`. The target is a polynomial upper bound for $Z_N$ on an unbounded sequence, equivalently finiteness of oriented nontrivial prime Jones units. I reviewed the rank argument and finite example, taking the equivalence as given. The conditional signing bound and the counterexample to local pairing for the prescribed order both hold. They leave finiteness open.

## Independent derivation

For the joining set $S$ the planar neighborhood has Euler characteristic $|V|-|S|$ and $k(S)$ components. Thus the loop factor has exponent $2k(S)+|S|-|V|-1$. A bridge left out raises this by one from its included state. A loop included raises it by one from its excluded state. Consequently their summed weights are $-A^{-3s_e}$ and $-A^{3s_e}$ respectively. Processing from largest to smallest, contracting the larger tree edges turns an omitted edge into a loop exactly when its tree path has no smaller edge. Deleting the larger omitted edges makes a tree edge a bridge exactly when no smaller edge crosses its fundamental cut. These observations recover the claimed $a_T,w_T$ even with loops and parallel edges.

A unit bracket up to writhe normalization leaves one term after pairing opposite signs at equal powers. Write $D$ for the binary matrix with rows $x_T+x_U$ on pairs and $X$ for the matrix with columns $x_T$. The integer half-difference matrix reduces to $D$ since $w_T\equiv 2x_T-\mathbf1\pmod4$. If $u\in\ker D$, then $X^tu$ is constant on each pair, and its sum is the entry on the unmatched tree. It follows that $C=XX^t+bb^t$ sends $\ker D$ into $(\ker D)^\perp$. Thus $\operatorname{rank} C\le 2\operatorname{rank}D$ by counting image dimensions on this kernel and a complement. Lifting an odd minor gives the same lower bound for the rational rank of the half-differences.

For the reduced incidence matrix $B$, odd tree count makes $BB^t$ invertible over the binary field. Factoring the weighted determinant gives
$$
\sum_T\prod_{e\in T}(1+z_e)
 =\det(I+\operatorname{diag}(z)P),\qquad P=B^t(BB^t)^{-1}B .
$$
Linear and squarefree quadratic terms show $b=\operatorname{diag}(P)$ as a vector and $C$ is $P$ with diagonal cleared. Writing $u=u_0+u_1$ by the two classes of $b$, the equation $Cu=0$ reads $Pu_0=(I-P)u_1$. These are in complementary spaces, so vanish separately. The nullity is therefore the cycle dimension supported on $E_0$ plus the dual cycle dimension supported on $E_1$. Subtraction gives the stated rank sum. This derivation needs no identification with the interlacement matrix.

Deleting and contracting outside a retained set cannot raise its rank, by the contraction rank formula and submodularity. Apply this also in the dual, where deletion and contraction trade places. A simple 3-connected plane minor and its dual are simple planar graphs. Every connected subgraph on $v\ge 2$ vertices has at most $3(v-1)$ edges, including the two-vertex case. Summing over both restricted sets gives $\operatorname{rank}C\ge k/3$. Fixing the pairing and order fixes the rational equations. Free signs uniquely determine pivot coordinates when solutions exist. This proves the $2^{m-\lceil k/6\rceil}$ bound per pairing.

## Independent enumeration

I ran the submitted checker and separately calculated the full bracket by smoothing states, signed determinants by reduced Laplacians, and tree activities by fundamental paths. The following details allow reconstruction without the author's tree expansion as a monomial filter.

* For the given edge order, use bit masks $S$ for joining states and $s$ for negative signs. The excess circle count $l(S)=2k(S)+|S|-8$ ranges from 0 to 9. Exactly 1805 masks have zero excess. Their edge frequencies are 760 on each rim edge and 703 on each spoke. Thus the rank formula gives $4+8=12$ since the dual spokes form two disjoint pentagons. Odd tree count implies the medial is a knot by the mod-two bracket test. The displayed graph has degrees four and five, taking its vertices as white as in [growth.md](growth.md). The dual is cubic.
* Put $A=2^{32}$. Initialize an array indexed by $S$ with $(-1)^l(A^4+1)^l A^{18-2l}$. For each bit replace every zero-bit and one-bit pair $(x,y)$ by $(x+A^2y,A^2x+y)$. The resulting entry at $s$ is $A^{33}\langle D_s\rangle$. Each shifted polynomial has integer coefficient norm at most $2^{15+9}$, so equality to a signed power of $A$ is exact by reduction modulo $A$ and division successively. For a knot a monomial gives unity after normalization since $V(1)=1$ and $V'(1)=0$.
* With first sign positive, 1945 reduced signed Laplacian determinants have absolute value one. There are 1455 monomials. For every such signing I checked the activity sum against the state-sum value. Lexicographic matching gives 1205 distinct pairings with binary rank 13 on 500 signings and 14 on 955. Exactly 755 signings have a tree with no opposite-sign exchange neighbor in a balanced degree.
* At negative indices $4,8,9,12$ the bracket is $-A^{-3}$. At degree $-7$ each sign occurs 115 times. The indicated tree is negative. Its exchange neighbors have counts $(n_-,n_+)$ of $(5,5),(2,0),(4,5),(1,0),(0,2),(1,0)$ at degrees $-11,-7,-3,1,5,9$ respectively. The degree must be entirely paired, so this tree requires an exchange of more than one edge.

## Scope

For several signings and one fixed order, grouping by the entire tuple of exponents gives the exact common-pairing criterion. Each group requires at least its absolute imbalance in unmatched terms and opposite-sign matching attains that minimum. The example disproves the universal single-exchange rule for a prescribed order. It leaves open a choice of order adapted to the signing. The first missing implication toward the target is control of the union over possible pairings. Even that on each shadow would still require a bound after accounting for different shadows and repeated representations of the same knot. This review establishes no bound on the number of prime unit types.
