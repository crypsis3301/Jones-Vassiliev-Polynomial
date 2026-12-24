# From the Jones polynomial to asymptotically optimal matchings

For a classical knot diagram $D$ in the sphere, add a single Reidemeister I curl and put the mark on the short arc that lies on the separate small circle in one resolution. Use the ordinary reduced Khovanov cube over $\mathbb F_2$ in the enhanced-state basis, with the marked circle labelled $X$ in $\mathbb F_2[X]/(X^2)$. Call this based diagram $D^+$. The superscript denotes the extra curl and allows either crossing sign. Write $F$ for the normalized graded Euler characteristic of this complex. It is the ordinary normalized Jones polynomial up to the conventional substitution of the grading variable (and possible signs of the variable). Put $J=\sum_j|[q^j]F|$.

Take the tensor product of $n$ copies of this complex. In the undirected support graph of its differential let $a_n$ be the minimum number of unmatched vertices. Write $s_n$ for rank of the total differential, $\mu_n$ for maximum matching size and $b_n=\mu_n-s_n$. All calculations refer to the given basis. The following statements apply to **every** knot diagram.

**Theorem.** There are constants $C,d$ depending on the fixed drawing such that
$$
 J^n\le a_n\le C(n+1)^d J^n,\qquad
 \lim_{n\to\infty}a_n^{1/n}=J .
$$
In particular a Jones unit has polynomially many unmatched generators at worst. If each nonempty quantum row has at least two generators, then $a_n=J^n$ for all sufficiently large $n$.

**Implication for the planner.** The matching premise in the [initial plan](planner.md) suffices on one marked presentation of each knot. The theorem proves that version. The companion parity premise is open. The rank argument of the plan gives, with $h$ the total reduced Khovanov dimension,
$$
 h^n=a_n+2b_n .
$$
Consequently for a unit either $h=1$ and $b_n=0$ for all $n$, or $h>1$ and $2b_n/h^n\to1$. Rank one is equivalent to the unknot by [Kronheimer and Mrowka](https://arxiv.org/abs/1005.4346) and universal coefficients, since the Euler characteristic at one is one. This calculation isolates why a matching bound alone cannot finish detection.

## Connectivity within each quantum degree

First use the **unreduced** cube of $D$. At a fixed resolution $S$ with $k$ circles the quantum degree, after a common shift, is $|S|+\#1-\#X$. Thus the permitted levels are all integers of the common parity in $[|S|-k,|S|+k]$. At each change from 0 to 1 both interval endpoints are nondecreasing, one fixed and the other increasing by two.

At one resolution form a graph on its circles with a joining edge at each crossing incident to two different circles. It is connected because restoring all crossings gives the connected projection. Across such an edge labels $1,X$ can exchange positions by a walk of length two in the differential support. For a merge, both map to $X$. For a split, both occur in $\Delta(1)$. Thus the enhanced states of this resolution and degree are connected in the full degree graph since adjacent swaps permute the labels on a connected graph.

Any two resolutions permitting a given degree are connected by permitted single-bit changes. At a current resolution if only additions or only deletions remain to reach the target, use monotonicity and the two feasible endpoints. If both remain, an addition is possible unless at the lower endpoint, and a deletion is possible unless at the upper endpoint. The endpoints are different since $k\ge1$. Each move strictly decreases Hamming distance. Between adjacent feasible resolutions there is a nonzero differential entry at that degree. For a merge the common levels exclude the all-$X$ input, so one can arrange a $1$ on a merging circle. For a split every input has a nonzero image. These facts prove connectivity.

In the reduced cube of $D^+$ the half with the isolated marked circle is the unreduced cube of $D$ with a fixed grading shift. Every enhanced state of the other half has an incident edge to that half. At a merge use $m(X,1)=X$ and at a split use $\Delta(X)=X\otimes X$. The map has quantum degree zero with the shifts. Hence each nonempty reduced quantum row is connected in the support graph. There are no edges between different quantum rows.

## Matching in products of bipartite graphs

Here is a general lemma. Fix a finite list of connected finite bipartite graphs with at least one edge. Any Cartesian product of sufficiently many members of the list, repetitions allowed, has a matching covering its smaller part. The threshold is uniform over the words on the list.

For each factor $G_i$ take its two-color function $\chi_i=\pm1$, graph Laplacian $L_i$ (degree minus adjacency), mean $\eta_i$ of the coloring and heat operator $P_i(t)=\exp(-tL_i)$. On the product put $\chi=\prod_i\chi_i$, $\eta=\prod_i\eta_i$, orienting a color so that $\eta\ge0$. The product Laplacian is the sum of the commuting coordinate Laplacians. For $l$ factors its potential
$$
 f(v)=\int_0^\infty \left(\prod_{i=1}^l (P_i(t)\chi_i)(v_i)-\eta\right)\,dt
$$
satisfies $Lf=\chi-\eta$ by differentiation and exponential convergence. We claim that $\chi(v)f(v)>0$ uniformly for all large $l$.

Choose $M$ and $\epsilon>0$ uniform over the finite list such that $\chi_i(w)(P_i(t)\chi_i)(w)\ge1-Mt>0$ on $[0,\epsilon]$ by differentiability. Without subtracting the mean, the signed integral there is at least $\int_0^\epsilon(1-Mt)^l\,dt$, of order $1/l$. The mean correction has absolute value at most $\epsilon \rho^l$ for some $\rho<1$ since the individual means are strictly within $(-1,1)$. On $[\epsilon,\infty)$ all individual heat values have absolute value at most some $u<1$. Indeed at $\epsilon$ each heat matrix is strictly positive and stochastic, by expanding $\exp(\epsilon(cI-L_i))e^{-c\epsilon}$ for $c$ larger than every vertex degree, and the later operators are stochastic contractions. The same $u$ bounds the means. Each heat value differs from its mean by at most $A e^{-\gamma t}$ uniformly, by the spectral theorem on each connected factor. Telescoping the product bounds the absolute tail by $l u^{l-1} A e^{-\gamma\epsilon}/\gamma$. Both error terms are $o(1/l)$, proving the claim.

Orient edges from $+$ to $-$. Each edge has positive flow $f(v_+)-f(v_-)$. Its total incident weight at each $+$ vertex is $1-\eta$, and at each $-$ vertex it is $1+\eta$. Divide by $1+\eta$. Every subset of the minus side now has at least as many neighbors as vertices, by summing these weights. Hall's theorem proves the lemma.

## From the lemma to the rate

Write $G$ for the support graph on one copy. Homological parity colors it. In a tensor power an edge changes one enhanced basis coordinate, so the support graph is exactly the Cartesian power. Its components are indexed by words in the components of $G$. Each has signed imbalance equal to the product of the signed imbalances of its letters. The sum of absolute imbalances over the components of the power is $J^n$ by quantum-row connectivity. This lower bound on unmatched vertices applies to every matching.

Let $u$ be the number of singleton components and $v$ the total number of vertices in nonsingleton components. Singleton factors do not change the underlying component graph of a product. All words with at least the threshold $l_0$ nonsingleton factors attain their imbalance by the lemma. The remaining words have at most
$$
 \sum_{j<l_0,\ j\le n}\binom nj v^j u^{n-j}
$$
vertices, with the usual empty product convention. If there are no nontrivial factors the lower bound is exact already. Otherwise $u\le J$ and $J\ge1$, proving the theorem. If $u=0$ the displayed error vanishes eventually.

For general diagrams without the specified curl the same product lemma gives the sum of absolute component imbalances as the exponential rate when that sum is positive. It need not follow by just grouping generators of equal quantum degree in an arbitrary basis.
