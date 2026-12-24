# Independent verification of the exact-genus count

I reviewed [genus.md](genus.md), SHA-256 `d3708d264e94ec1cbeb7836c91905a518fc93453878362000037e0a8c1230765`, with [Trial 16's recursion](../jones-trial-16/cost.md) and the [baseline at ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/ab17fb76c90e6d98f90120aca6980a79e43abd7a/Detection_4/01-counts.tex). I saw the candidate proof before reconstructing it. I checked the external correspondences and used a second formula for the numerical coefficients.

**Verdict.** I find no gap in the four convergence estimates for all oriented classical knot types in $S^3$, counting distinct mirrors separately. Write $c$ for minimum crossing number and $g$ for ordinary Seifert genus. Then $\sum_K d^{-c(K)}u^{c(K)-2g(K)}$ converges for the four pairs in the table below. A summability strengthening for the exact-genus count follows at the end. The finiteness of the set of nontrivial oriented prime knots with $V_K=1$ stays open.

## Which diagrams must pass the tests?

In a Reidemeister III disk, each of the six boundary segments between consecutive endpoints belongs to a different local region on both sides. Any further identifications of these regions occur outside the disk and are unchanged. The interior triangle changes color, as can also be seen in the three-strand braid pictures $121$ and $212$, where its position switches between adjacent gaps. A white triangle with a feasible move thus contradicts maximal black face count among colored minimum diagrams. For three local strands the eight assignments give tournaments on three vertices. Exactly the six transitive tournaments admit a consistent height order and the move.

On splitting a minimal diagram into two positive-cost drawings, minimality holds for each by replacement. The black count of the whole equals the sum of their counts minus one. Replacing a drawing by one with a larger black count is possible with the same orientation of each knot. Along the oriented replacement the left color changes at each crossing passage, so an arc matching the required color can be chosen. Inducting through the splits proves the triangle restriction even for triangles made visible by splitting.

The [Sundberg–Thistlethwaite hierarchy, pp. 335–339](https://msp.org/pjm/1998/182-2/pjm-v182-n2-p06-p.pdf#page=7) applies to the underlying projection of each piece after one crossing is deleted. A separating two-point circle would contradict diagrammatic primeness, and disconnectedness would exhibit a nugatory crossing. The alternating data used to describe the projection can be discarded. The [free-crossing collection, pp. 5–6](https://stoimenov.net/stoimeno/homepage/papers/nlpol.pdf#page=5) works by the geometric flype with either crossing sign. At a horizontal sum the top boundary sectors of all summands have the same color as the top sector of the sum, and similarly for the other three sectors. A turn about the horizontal axis exchanges top with bottom, which have equal colors, and reverses all height comparisons in any internal test disk together. A vertical sum has the rotated argument. Consequently the surviving white triangle tests inside a polyhedral child of a sum are retained. Rational normalization uses disks disjoint from tested triangles. Color propagation requires a choice only at the outermost disk.

## From slots to a marked tree

For a fixed boundary coloring, the bijection with rooted simple 3-connected maps on $k+1$ edges is [Sundberg–Thistlethwaite, Fig. 7 and (3)](https://msp.org/pjm/1998/182-2/pjm-v182-n2-p06-p.pdf#page=8). A quarter-turn interchanges the boundary conventions and permutes templates. In [Fusy, Poulalhon and Schaeffer (FPS), Theorem 3.1](https://arxiv.org/pdf/0810.2608#page=7) the primal vertices are called black, whereas in Fig. 7 they come from white regions. Relabel the two colors together so that throughout this review white means diagram white. The root quadrangle represents the deleted crossing. Deleting its root edge and rerooting as in [FPS, Lemma 5.1](https://arxiv.org/pdf/0810.2608#page=18) puts all four corners of that quadrangle on the hexagon. There are $k+3$ vertices by Euler's formula, hence $m=k-3$ interior vertices. Each interior degree-three white vertex has three distinct incident quadrangles avoiding the deleted crossing and gives an eligible triangle.

For each rooted dissection one may mark each of the $m+2$ stems of its opening. The second correspondence in [FPS, Theorems 4.7–4.8](https://arxiv.org/pdf/0810.2608#page=12) has exactly three possible hexagon roots per bicolored stem-rooted tree before restricting to undecomposable dissections. Both colors of the root node are included. This is the justification for $3/(m+2)$ with $2C_m$ unweighted trees. Counting the two colors again would give an erroneous factor of two.

In [FPS, Section 4.1](https://arxiv.org/pdf/0810.2608#page=8) a local closure consumes the contour substring $SEEE$, leaving one $E$ and adding a half-edge at the terminal corner. For an original suffix $SE^i$ ending at a corner, $0\le i\le2$, no reduction touching any of these symbols can start earlier because it would have to consume a second stem. Nor can it start later within the suffix. A first touching reduction therefore runs past the corner and seals it off. If none occurs, completion attaches the remaining stems to the outer hexagon. Neither case increases degree there. The entry corner of the proposed right child has $SE$ or $SEE$ from the sibling and the descent. A return corner has $S,SE,SEE$ according to the length of the returning right spine. The test protects all three corners. As a check I generated all 23,713 ordered nonempty rooted binary trees through ten nodes and repeatedly reduced the first cyclic $SEEE$, retaining the terminal vertex label on the new $E$. No terminal label belonged to a marked node. At ten nodes the histogram of marks over both root colors was $(2885,12058,13259,4866,519,5)$ starting at zero marks.

For a black root, the uncorrected choices of children in the two classes are $UH$ and $U(U-H)$ with the notation of the draft. Eligible white right children need a left sibling in $H$. They contribute $s(1+b)$ in the first class and $s(1+b)b$ in the second. Reweighting these subsets by $z$ proves both recursions with nonnegative coefficients. The tree supersolution slacks are $0.000609055361145$ and $0.00182094613997619$. Marks can depend on the chosen stem. The inequality $z^t\le z^{\#\text{marks}}$ holds for each choice of that stem, which suffices for the multiplicity argument.

In a filled slot of mass $w$ each single has probability $x/w$. A triangle fails with probability $6(x/w)^3$. Each variable occurs in at most two factors. Integrating one variable by Cauchy–Schwarz replaces both affected factors by their individual conditional quadratic means, preserving the other variable sets up to deletions. A lone factor is paired with one. Iteration gives the product of the individual quadratic means over all variables. The smallest slack in $z^2\ge1-6(x/w)^3$ is greater than $0.00684$. This accounts for all overlaps without requiring independent tests.

## The rational substitutions and ordinary genus

[Conway's classification and the flip identity in Kauffman–Lambropoulou, Theorem 1 and Lemma 2](https://arxiv.org/pdf/math/0311499) justify the relative rational replacements. With positive proper fraction $p/q$, subtracting once from $(p,q)$ and $(q-p,q)$ gives the same unordered pair. Opposite-sign addition of a free crossing therefore shortens the diagram. The binary fraction tree has two children per parent, with both children of odd denominator precisely when the parent has one even entry. The odd-denominator children then split equally between even and odd numerators. Thus $R=x^2/(1-2x)$ and $O=2x(R-O/2)$, agreeing with the stated $O,E$. Two even-denominator children in a horizontal sum close a component between their inward caps. The four opposite pairings on the equator of the five-slot template close its equatorial cycle.

In any fixed grouped description of a knot the connected cycle of paired ends determines all arrows up to reversal, independently of the group resolutions. All the specified rational tangles have no closed components. For opposite pairs the incoming ends are adjacent. If both are on top, the vertical triple twist is parallel and the horizontal triple twist antiparallel. The other possibilities follow by rotations or reversal. The two antiparallel bigons give two separate Seifert circles. For left and right pairs, the extra crossing forming $\pm3/2$ from $\pm1/2$ swaps the ports on the right and reverses the arrow there inside the double twist. Exactly one of the two lengths gives an antiparallel double twist. The two possible sign-summed bounds are
```math
2x^2+2ux^3,\qquad 2ux^2+2x^3.
```
Their difference is $2x^2(1-u)(1-x)\ge0$. This explains why the first is a common bound after including circles. Rotate for the other adjacent pairing. The grouped choices have the same status for every retained test. Bounding the sum over all resolutions also bounds any subset representing minimal diagrams.

The counted circles are disjoint, and a smoothed arc at the restored crossing is on a further circle. For $r$ counted circles, the Seifert surface thus gives $2g(K)\le c-s_D+1\le c-r$ on a chosen minimal representative. The power of $u$ is bounded above by $u^r$. This direction is essential for ordinary genus. It gives exactly the discounts $J,D$ in the draft.

## Independent tail and recursion check

I used [FPS, Theorem 5.4](https://arxiv.org/pdf/0810.2608#page=20) in place of the radical expansion. Set $v_0=1$, $d_1=d_2=2$, $d_{m+2}=6C_m/(m+2)$ for $m\ge1$, and $v_i=-\sum_{j=1}^i d_jv_{i-j}$. Then $Q_k=2(-1)^{k-1}-v_{k-1}$ for $k\ge2$. For $k=5,\ldots,12$ this gives $1,0,4,6,24,66,214,676$. The sum through $100$ is $0.0025009236362281534$. The remaining $m\ge98$ have $m+2\ge100$, and each initial coefficient of $A$ is at least $2C_m z^{m-1}$ since the root is unmarked. Subtraction through $m=97$ gives a tail bound of $0.00043837854887538406$ and $L=0.0029393021851035375$ to displayed precision.

The five-slot contribution uses the full $w^5$ before removal of $D^4w$. All designated rationals are present at every depth, so padding by dummy nonsingles leaves the forbidden mass intact. The independent check used $X_*=(w-P_*-2x-4(R-x^2-2x^3)-2x^3(1+u^2)-4(x^2+ux^3))/2$ and subtracted the empty and singleton sequences from $(1-a_j)^{-1}+jE(1-a_j)^{-2}$ to obtain $S_j$. The table gives rounded values from rational arithmetic. Slack is the left side of the sum recursion minus its right side.

| $d$ | $u$ | $P_*$ | $X_*$ | Slack |
|---:|---:|---:|---:|---:|
| 9.95 | 1 | .0024798712 | .0014739009 | .0001193590 |
| 9.90 | 3/4 | .0024781930 | .0016448220 | .0002267402 |
| 9.85 | 1/2 | .0024742965 | .0017054896 | .0002560350 |
| 9.80 | 1/4 | .0024680357 | .0016506550 | .0002043067 |

Both budgets are positive and $a_2<1$. Thus depth induction closes. The exterior rational has no discount, giving $8x(w+J)$ with the two crossing choices, orientations and colors. Each oriented piece has weight at most $x$. [Ordinary genus additivity, Rolfsen, Chapter 5, Theorem 14](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/rolfsen.pdf#page=137) makes the weights multiplicative on the actual diagram splittings, which already preserve total crossing cost. Taking all multisets bounds the full sum by $\exp(8x(w+J)/(1-x))$.

## Exact slices and the remaining gap

For $h=g(P)>0$ and $N_n=nc(P)+\lceil\sqrt n\rceil$, the slices $g(K)=nh$ are disjoint. On the counted slice,
```math
d^{-N_n}u^{N_n-2nh}=d^{-c(K)}u^{c(K)-2g(K)}(u/d)^{N_n-c(K)}.
```
Summing and using the maximum of four reciprocals bounded by their sum gives the slightly stronger conclusion
```math
\sum_{n\ge1}\frac{F_P(n)}{\min_{(d,u)}d^{N_n}u^{-(N_n-2nh)}}<\infty.
```
The unweighted claim through $N$ follows by dominated convergence with $u=1$.

The missing inference is an upper bound polynomial in $n$ along an unbounded subsequence for at least one hypothetical $P$, as in [the Trial 16 criterion](../jones-trial-16/FINITENESS-ROUTES.md). The proof has never imposed $V_K=1$. Even with the strengthened summability, an abstract free monoid on generators of additive costs $3j$ and genera $j$, $j\ge1$, has convergent products $\prod_{j\ge1}(1-(u/d^3)^j)^{-1}$. For its first generator the exact slices count all partitions of $n$. Already the choices of multiplicities $0,\ldots,\lfloor n/(2+\cdots+(r+1))\rfloor$ at sizes $2,\ldots,r+1$ and filling with ones give growth at least a constant times $n^r$ for each fixed $r$. This is a logical obstruction to using these bounds alone. It makes no assertion of existence of a prime Jones unit.
