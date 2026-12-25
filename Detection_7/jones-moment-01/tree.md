# Summability at base 9.52 by counting white triangles

For all oriented classical knot types in the three-sphere with $V_K=1$, distinguishing distinct mirror images, I obtain

$$
 \sum_{V_K=1} d^{-c(K)}<\infty,\qquad
 \sum_{N\ge0}d^{-N}\sqrt{(N+1)\widetilde E_N}<\infty
 \qquad(d=9.52).
$$

The second series uses the [all-knot phase moment](../jones-distribution/jones-arithmetic.tex) with additive cost. This improves the base $9.855$ in [Trial 21](../jones-trial-21/growth.md). The proof counts assignments of signs jointly, averages over both the deleted edge and planar duality, and counts marked trees using the incoming contour at each node. The Jones-specific input is the earlier Fox coloring test. The estimate remains exponential. Finiteness of $\liminf_N\widetilde E_N$ is open.

## Input from the previous counts

Use the [tangle hierarchy and exclusions](../../Detection_6/jones-trial-16/cost.md) of Trial 16, the [template-to-tree bound](../../Detection_6/jones-trial-17/genus.md) of Trial 17 and the [short ends of pure twists](../jones-trial-21/growth.md) of Trial 21. The [review of Trial 17](../../Detection_6/jones-trial-17/genus-review.md) checks the map correspondences and multiplicities. Here are the facts used.

* Choose a checkerboard-colored minimum diagram with the most black regions. Split at diagrammatic connected sums. Each piece realizes its own crossing number, attains the same black-region maximum for its type and is a Jones unit. A feasible third Reidemeister move on a white triangle would increase the black count.
* Delete one crossing in each positive-cost piece. For either prescribed outer coloring, a basic template with $k$ slots corresponds to a rooted simple 3-connected plane map with $k+1$ edges. Take the vertices to be white regions. A directed root edge designates the deleted crossing. Each degree-three vertex disjoint from that edge gives one test on three distinct slots. The classes of templates for the two prescribed outer colorings are related by a quarter-turn. The entire map class is available as an upper bound in either convention.
* Call a slot exposed if it is a single crossing or a pure twist with short ends at the white sectors. The two white sectors are opposite, so the same property and the same checkerboard sign apply at both ends of an edge. If all three slots of a test are exposed, the three signs must agree. This is the necessary condition from Trial 21. It is valid through the flypes and relative rational replacements in the hierarchy.
* At $x=1/d$, the total exposed weight is $p=2x/(1-x)$, half of each sign. Pad every slot to a common budget $w$ with dummy unexposed choices. All designated rational choices are included from the start. They have one-axis, one-sign weight $R=x^2/(1-2x)$, with even-denominator part $E=x^2(1-x)/(1-x-2x^2)$ and odd-denominator part $O=R-E$. Singles and designated rationals pairing opposite ends have total weight $D=2x+2O$ per slot.

## Conditional counting of signs

For a fixed map, choose the slots independently according to their padded weights divided by $w$. Put $f=p/w$. A test is active if all its incident slots are exposed. Given the exposure indicators, form the subgraph induced by active vertices. For a connected component with $a$ vertices and $e$ internal edges, all $3a-e$ incident slot signs must agree. They are independent fair signs. Distinct components use disjoint sign sets.

This vertex set is proper, since both root endpoints have no test. Every nontrivial edge cut has size at least three by 3-connectivity (also by dual simplicity), so $3a-2e\ge3$. The conditional probability of passing this component is

$$
 2^{1-3a+e}\le 2^{-3a/2}.
$$

If there are $t$ tests in all, the probability of passing is at most the expectation of the product over their vertices of $2^{-3I/2}$, where $I$ denotes the indicator of activity at that vertex. Each independent exposure variable occurs in at most two factors. Applying Cauchy–Schwarz successively in each variable bounds this expectation by the product of the individual quadratic means. Thus the slot assignments have total weight at most $w^k z^t$ whenever

$$
  0<z\le1,\qquad z^2\ge 1-\tfrac78 f^3.
$$

The remainder of the counting proof requires only the assignment bound $w^kz^t$ for $k\ge7$.

## Small templates

For $k=5$ the map is a tetrahedron. The two tests share the central edge opposite the root. Each uses two of the four equatorial edges and the pairs are disjoint. If all four equatorial slots pair opposite ends the equator closes a component, so exclude at least the designated diagonal choices of total mass $D^4$. When the center is unexposed, the resulting mass is at most $(w-p)(w^4-D^4)$.

For an exposed center with its sign fixed, each pair passes with weight $w^2-3p^2/4$. Within the designated diagonal choices, at least $D^2/4$ per pair passes. Indeed the exposed diagonal choices split equally by sign and all choices involving an unexposed slot pass. The resulting bound for $k=5$ is

$$
 P_5=(w-p)(w^4-D^4)+p\big((w^2-3p^2/4)^2-D^4/16\big).
$$

There is no template at $k=6$. For $7\le k\le18$ put $m=k+1$. For a plane map with $v$ vertices and $a$ degree-three vertices let $h$ count edges joining two degree-three vertices. On choosing a uniformly random directed root edge let $J$ count its degree-three endpoints. Then $t=a-J$, $\mathbb E J=3a/m$, and $\Pr(J=2)=h/m$. For $b=1/z-1$ this gives

$$
 \mathbb E z^t=z^a(1+3ab/m+hb^2/m).
$$

Simplicity and the cut bound give

$$
 h\le h_*(v,a)=\min\left\{\binom a2,\left\lfloor\frac{3a-3{\bf1}_{0<a<v}}2\right\rfloor\right\}.
$$

The sum of degrees gives $a\ge4v-2m$. Write $U(v)$ for the maximum of the last expectation with $h$ replaced by $h_*(v,a)$ over $\max(0,4v-2m)\le a\le v$. The dual has $m+2-v$ vertices. Each of the two vertex counts is at least $\lceil(m+6)/3\rceil$ by planarity and simplicity. Consequently the mean of $z^t$ over all rooted maps is at most

$$
 B_m=\max_{\lceil(m+6)/3\rceil\le v\le\lfloor(m+2)/2\rfloor}
 \frac{U(v)+U(m+2-v)}2.
$$

Indeed the orientation-preserving automorphisms of an unrooted map act freely on directed edges, since fixing one fixes each successive edge in the rotations and then all edges by connectivity. Every rooting orbit therefore has the same size within this map. Planar duality permutes rooted maps and exchanges the vertex counts, which justifies averaging the two bounds even for self-dual maps. This estimates each prescribed outer coloring separately. Let $Q_k$ denote the unweighted counts from [Trial 16, §1](../../Detection_6/jones-trial-16/cost.md). The contribution at these sizes is bounded by $\sum_{k=7}^{18}Q_kw^k B_{k+1}$.

## The contour of a large template

Use [Trial 17, §§2–3](../../Detection_6/jones-trial-17/genus.md) and its [review](../../Detection_6/jones-trial-17/genus-review.md) for the following counting inequality. Opening the angular quadrangulation of a rooted map produces a dissection with $n=k-3$ inner vertices. Choose any of the $n+2$ stems of its binary tree as root. The resulting stem-rooted bicolored plane binary tree has at most three preimages counting the hexagon root. Every inner white vertex of degree three in the dissection is a test vertex. Thus if each marked white tree node certifies such a vertex, and $A_n$ sums $z^{\#\text{marks}}$ over all nonempty stem-rooted trees on $n$ nodes including both colors for the root node, then

$$
 \sum_{\text{templates of size }k} z^t\le \frac{3A_{k-3}}{k-1}.
$$

The marks can depend on the choice of stem. For each such choice the exponent of $z$ on the right is at most $t$.

In contour order write $S$ for a stem and $E$ for traversal of a tree edge. A corner with original suffix $S,SE$ or $SEE$ receives no added half-edge under closure. The first local replacement $SEEE\mapsto E$ touching this suffix would have to start at the displayed stem and run past the corner, so it could not attach at the corner. Completion attaches stems to the outer hexagon. This is the protected corner criterion of Trial 17.

Track the number of consecutive traversals after the last stem, capped at three. At a stem reset to zero. At each traversal increase by one up to three. Start at the chosen root stem. Use initial value **one** instead of zero for the root node's entry. This overestimates the true value until the first new stem and is harmless for a sufficient test. Mark a white node whenever all three states at its corners are at most two. These are its entry state and the states immediately after visiting each of its two children. The three corners are then protected, so its degree remains three.

Here is the full recursion used by [tree.py](tree.py). Let $T_{c,i,j}(s)$ count nonempty trees by node weight $s$ and marks by $z$, with root color $c$, entry state $i$ and output state $j$ including the traversal back to the parent. Both $i,j$ lie in $\{1,2,3\}$. The artificial final traversal for the root does not influence any mark. Put $\sigma(a)=\min(3,a+1)$. For a parent of color $c$ just before visiting a child, define

$$
 L_c(a,0)=1,\qquad L_c(a,h)=T_{\bar c,\sigma(a),h}\quad(1\le h\le3).
$$

The first case visits an empty child, which is one stem. The other visits traverse the entering edge and the subtree. For the two ordered children this gives

$$
 T_{c,i,j}=s\sum_{\substack{0\le h,l\le3\\\sigma(l)=j}}
 L_c(i,h)L_c(h,l)
 z^{{\bf1}_{c=\mathrm{white},\ \max(i,h,l)\le2}},\qquad
 A(s)=\sum_{c,j}T_{c,1,j}(s).
$$

All coefficients are nonnegative. Write $A_*$ for the sum of the same six entries of any nonnegative vector which dominates its image under the recursion at $s=w$. Iteration by height gives $A(w)\le A_*$. With $M\ge19$, use exact tree coefficients through $M-3$ nodes and $k-1\ge M$ for the tail. A budget for the polyhedral substitutions is

$$
 P=P_5+\sum_{k=7}^{18}Q_kw^kB_{k+1}
   +3w^3\sum_{k=19}^{M}\frac{A_{k-3}w^{k-3}}{k-1}
   +\frac{3w^3}{M}\left(A_*-\sum_{n=1}^{M-3}A_nw^n\right).
$$

## Closing the count

Take $d=9.52$, $w=0.26944$, $z=0.64914$, $M=120$. Use the remaining one-axis sum budget $X=(w-2x-4R-P)/2$, and $Y=X+P$. In a sum, at most one designated rational child can have even denominator because a second closes a component. At most one can have denominator three because two permit a nonconstant Fox 3-coloring of the whole diagram, impossible for a Jones unit. This last group consists of $1/3,2/3$ and their negatives, with weight $T=2x^3$ per sign. See [Trial 16, §§3–4](../../Detection_6/jones-trial-16/cost.md) for the coloring and sequences.

When $j$ signs are available, the weight of sequences of length at least two is bounded by

$$
 S_j=\frac{a_j^2}{1-a_j}+j(E+T)\big((1-a_j)^{-2}-1\big)
        +\frac{2j^2ET}{(1-a_j)^3},\qquad a_j=Y+j(O-T).
$$

With no free twist both signs are available. A nonempty free twist forces its sign on the rational children. A single remaining child in that case must be outside the designated rational class. The budget condition is therefore $X\ge S_2+p(Y+S_1)$.

Running `python3 -I jones-moment-01/tree.py` checks the inequalities by rational arithmetic. It rounds the 18 tree entries upward to multiples of $10^{-12}$ during iteration, then verifies the resulting vector by substitution. The entries sum over the two root colors and three possible outputs at entry one to $A_*=1.496984243147$. The polynomial calculation multiplies each size-$n$ coefficient by the denominator of $z$ to the power $n$ to use integer convolution. Rounded values are

| Quantity | Value |
|---|---:|
| Five slots | 0.000306142749 |
| Seven to eighteen slots | 0.000622900734 |
| Nineteen to 120 slots | 0.000448424810 |
| More than 120 slots | 0.000059517221 |
| $P$ | 0.001436985514 |
| $X$ | 0.001022783839 |
| $X-S_2-p(Y+S_1)$ | 0.000019778409 |
| Same difference with $T=0$ | −0.000004824326 |

By induction on hierarchy depth the total slot mass for each prescribed outer coloring is at most $2x+4R+2X+P=w$. Each positive-cost diagrammatically prime piece has at most two colors, two closing crossing choices and two orientations to include, so the sum of weights over its possible types is at most $8xw$. The minimal diagram splits with additive crossing cost. A multiset of oriented pieces determines its oriented connected sum. Since each piece has weight at most $x$, the Euler product over multisets is bounded by $\exp(8xw/(1-x))$. This proves crossing-number summability without assuming crossing-number additivity for general connected sums.

## The all-knot moment

Write $H(j)$ for the number of units with additive cost at most $j$ and $S_j^{\rm phase}$ for their signed sum as in [Jones arithmetic, §§7–9](../jones-distribution/jones-arithmetic.tex). For $0<x=1/d<1$, the additive cost is at least the crossing number, giving

$$
 \sum_{j\ge0} H(j)x^j\le (1-x)^{-1}\sum_{V_K=1}x^{c(K)}<\infty.
$$

The Euclidean norm of the signed sums through $N$ is at most $\sum_{j\le N}H(j)$. Multiplying by $x^N$ and summing costs at most another factor $(1-x)^{-1}$. The smoothing error $\widetilde E_N-E_N=O(e^{-bN^2})$ changes the norm $\sqrt{(N+1)E_N}$ by at most $O(\sqrt{N+1}\,e^{-bN^2/2})$. This proves the second series at the start and hence also $\sum_N (N+1)d^{-2N}\widetilde E_N<\infty$.

The argument leaves exponential freedom in template sizes. For example, filling every slot of a single template with a crossing of the same checkerboard sign passes all the stated tests for $k\ge7$. The unweighted template series still has radius $1/4$ after removing its initial terms. This example concerns descriptions only. It supplies no lower bound on the number of unit knots.
