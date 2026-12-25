# An exponential saving for the unit condition on polyhedral templates

Trial 21, developer. Baseline revision `1cef0bf04425265b9c0c4023190469d831350e9f` of Jones-Vassiliev-Polynomial. Paths below refer to that repository. The argument uses the diagram grammar of Detection_6/jones-trial-16/cost.md (C), the proof and independent review in Detection_6/jones-trial-17/genus.md (G) and genus-review.md, and the signed checkerboard formula of Detection_4/jones-face-tests.tex §4. The calculations are in [growth_check.py](growth_check.py). This is a self-checked proof proposal.

## Conclusions

Let $Z_N$ have exactly the index, unoriented convention and weight of Detection_6/jones-intervals.tex. Let $\mathcal U$ be the oriented types of classical knots in $S^3$ satisfying $V_K=1$, distinguishing distinct mirrors. I obtain

$$
\sum_{K\in\mathcal U}9.855^{-c(K)}<\infty,\qquad
\sum_{N\ge1}9.855^{-2N}Z_N<\infty.
$$

In particular $Z_N=o(9.855^{2N})$. For the second assertion the nonunits contribute $O(e^{-bN^2})$ by the separation bound in §3 of the interval paper. A unit of crossing number $c$ occurs only for $N\ge c/2$ and each weight is at most one. Sum the geometric tail first.

There is also a strict improvement in the **exponential growth rate of descriptions** from a determinant test inside arbitrarily large basic polyhedral templates. This holds even after imposing the white triangle tests and the earlier Fox filter on sums. The numerical estimate and strict comparison are separate. The comparison does not require a numerical optimization to detect an improvement. Neither compares the true growth rates of two sets of knot types.

The target $Z_N=O(N^D)$ for some fixed $D$ along an unbounded sequence, equivalently finiteness of the prime units, remains open.

## The class counted

Use the rooted tangle grammar of C §§1–4 with a prescribed checkerboard coloring, after a crossing is deleted from a diagrammatically prime piece. Use a single choice of rational representative per designated fraction. Keep the restrictions on free twists, on two even denominators in a sum, and on the four equatorial slots in a five-slot template. Also keep the C §3 Fox restriction on two denominator-three children of a sum. This last test uses $V=1$. The resulting grammar overcounts and does not otherwise test global connectivity or minimality. Use the following stronger version of the white triangle test in G.

Each basic polyhedral template is the medial map of a simple 3-connected plane graph with one distinguished edge corresponding to the deleted crossing of that template. Take **white** vertices in this Tait graph. At a degree-three white vertex avoiding the distinguished edge, test the three slots whenever each is either a single crossing or a pure twist with its short end at that white sector. A twist of length at least two has a single crossing at either short end and more than one crossing on either long side. The three short ends or singles thus give a genuine white triangular region. Permit just the two cyclic height comparisons. Equivalently the three checkerboard signs at its corners agree, since the comparison of incoming and outgoing triangle edges is read with the white region on the same side all the way round.

To justify this use of twists, choose the black-face-maximal minimal diagram and split it as in G §1. A pure twist in the designated rational list comes from an actual pure twist in the projection hierarchy. Indeed a nonempty free twist added to a proper nonintegral rational child has nonintegral fraction, and the vertical case is its rotation. A pure sum of single crossings already has a common sign by minimality. Thus a tested region was present before rational normalizations. Turns of entire children at ancestor sums preserve short ends, checkerboard colors and feasibility of the move, as in G. A white Reidemeister III move would increase the black count. This proves necessity for the chosen representatives.

Write $F$ for this class of descriptions, including both possible outer colorings, and $F(x)$ for their ordinary series by crossing cost. Each child coloring is determined by the parent. Let $H$ be the subclass with the twelve-edge pattern below forbidden at every polyhedral node. Every required unit piece has a description in $H$ after deletion, by the argument below. The reconstruction and Euler product in C §5 apply whenever the series of the relevant descriptions converges at some $0<x<1$. There are at most two closing crossings and two orientations. Each positive-cost piece has weight at most $x$. No crossing additivity assumption is needed.

## Numerical bound for F

At a polyhedral slot the weight of singles and favorable pure twists, summing over both signs, is

$$
p=2x+2\sum_{\ell\ge2}x^\ell=\frac{2x}{1-x}.
$$

Only one axis is favorable for a specified white sector. The two favorable signs have equal weight. Thus with slots padded to weight $w$, a white triangle fails with probability $3(p/w)^3/4$. The Cauchy–Schwarz argument of G §2 still applies because a slot belongs to at most two white triangles. A template with $t$ such triangles therefore has total weight at most $w^k z^t$ whenever $z^2\ge1-3(p/w)^3/4$.

Apply the marked-tree bound of G §§2–3 with

$$
x=200/1971,\quad w=.2611,\quad z=.7175,\quad b_*=.7224,\quad c_*=.2031,\quad M=72.
$$

For reproducibility put $h=1+w(1+b_*+c_*)$, $u=1+w(1+b_*+c_*)^2$. The two inequalities checked are

$$
b_*\ge wh[u-(1-z)w(1+b_*)],\qquad
c_*\ge w[u(u-h)-(1-z)hw(1+b_*)b_*].
$$

Use G's unweighted initial segment $Q_k=[s^k]Q(s)$ from C §1 and its tail bound with $C_m$ the Catalan numbers. With $R=x^2/(1-2x)$, $E=x^2(1-x)/(1-x-2x^2)$, $O=R-E$, set

$$
P=\sum_{k=5}^M Q_k w^k
+\frac{3w^3}{M}\left(u-1+b_*+c_*-2\sum_{m=1}^{M-3} C_mw^m z^{m-1}\right)
-(2x+2O)^4w,\qquad X=\frac{w-2x-4R-P}{2}.
$$

The five-slot subtraction comes solely from the unweighted segment. Put $Y=X+P$, $T=2x^3$, $a_j=Y+j(O-T)$ and

$$
S_j=\frac{a_j^2}{1-a_j}+j(E+T)\left((1-a_j)^{-2}-1\right)
+\frac{2j^2ET}{(1-a_j)^3}.
$$

These are the ordered sequences with at most one even-denominator and one denominator-three rational child, counting $j$ available signs. C §4 requires

$$
X\ge S_2+\frac{2x}{1-x}(Y+S_1).
$$

The three slacks exceed $0.000014$ by exact arithmetic. With the same budgets and $T=0$ the last slack is negative. Induction on grammar depth as in G §5 now bounds $F(x)$ by $2w$ and gives the claimed numerical result.

## A forbidden pattern supported entirely on singles

In the white Tait graph of a template, use outer vertices $4,5,6$ and inner vertices $0,1,2,3$, all distinct. The following twelve edges must be single crossings, excluding the distinguished edge.

$$
01,\ 12,\ 23,\ 30,\ 13,\qquad
04,\ 14,\ 24,\ 25,\ 35,\ 36,\ 06.
$$

These are **all** edges incident with the inner vertices. Give $14$ negative checkerboard sign and all the others positive, or reverse every sign. On the four inner vertices put $v=(1,-1,1,-1)$, extended by zero outside. The signed Laplacian $L$ applied to this vector on vertices $0$ through $6$ gives, up to overall sign,

$$
Lv=(6,-3,6,-6,-3,0,0).
$$

The inner white regions are untouched by any external substitutions or reclosure because every incident slot is a single and none is the deleted crossing. They are distinct internal regions. Identifying outer regions only sums their rows, and additional crossings away from the inner regions contribute zero. Thus the whole diagram has a nonconstant Laplacian kernel modulo three. Ground a region of value zero. The reduced determinant is divisible by three, impossible since its absolute value is $|V_K(-1)|=1$. This formula also holds with the checkerboard colors exchanged by planar tree duality.

The pattern is compatible with the one-component test. Add the three positive edges of the outer triangle. The reduced determinant is $399$ by the checker. Modulo two the signs do not matter and the tree count is odd, so the medial diagram has one component. Indeed the unsigned tree count modulo two is the bracket at $A=1$ modulo two because the loop factor is $-2$ and one-circle states correspond to spanning trees. Crossing changes preserve this value, which vanishes for links of at least two components by comparison with the unlink. The completed graph is simple and 3-connected by the attachment argument below. All white degrees are at least four. Deleting an outer edge as root gives an example in $F$ failing the new test.

## Strict loss in the exponential rate

Let $s(D)$ be the sum of the slot counts $k$ over all polyhedral nodes of a description $D$, and $n(D)$ its total crossing cost. I claim

$$
\sum_{D\in H}x^{n(D)}(1+x^{12}/10^6)^{2s(D)/5}\ \le\ F(x)
\qquad(x>0).
$$

In each face of degree $d$ of each rooted template pack $\lfloor d/3\rfloor$ disjoint triples of consecutive boundary vertices using a fixed deterministic order. Simple 3-connected maps have simple facial cycles. The number of sites is at least $\sum d/5=2(k+1)/5$ per template. For any subset of sites insert the patch above with $4,5,6$ the three old vertices in boundary order. Draw the inner cycle with $13$ inside, and the seven spokes in the annulus in the displayed boundary order. These disks can be placed in disjoint collars of the chosen boundary paths in each face. The new vertices have degrees $4,4,4,5$ in the order $0,1,2,3$. The enlarged graph is simple and 3-connected. After up to two vertex deletions the old graph remains connected, and each surviving inner component reaches a surviving outer vertex. For two inner deletions each survivor has a spoke, for one the cycle becomes a path with at least two distinct outer neighbors, and for zero the intact cycle has three. This also proves the statement for the triangle completion above using its connected surviving outer clique.

No new degree-three white vertex arises, and any surviving old degree-three test is unchanged. The five-slot restriction either persists unchanged or ceases to apply. The inserted signs are fixed by the chosen coloring and the old slots, sum restrictions, and distinguished edges persist. Thus every output lies in $F$.

After $m$ insertions the output has at most $250000m$ labeled pattern occurrences. In fact an occurrence must use a new inner vertex in some inner role. If all its inner vertices are old, a touched one increased from degree at least three by at least two, so at most one such vertex could be touched, in the unique degree-five role. Each added edge at that vertex leads to a new vertex which would then be in an outer role. Every outer role in the pattern touches at least two inner vertices, forcing a second old inner vertex to have been touched. This is impossible. If none were touched, the pattern was already present in $H$. Now choose a new vertex in at most $4m$ ways, its role in four ways, then the other three inner vertices along a spanning tree and the outer vertices by one adjacency each. There are at most $5^6$ choices, proving the bound.

Marking the actual $m$ insertions recovers the input and sites by deleting their inner vertices. Each ordered outer triple specifies its facial path uniquely in the original rotation system, since the middle vertex has degree at least three. Rooting fixes map symmetries. Hence the multiplicity at fixed $m$ is at most $\binom{250000m}{m}\le(10^6)^m$. For a given output different values of $m$ might be possible. To handle this, count **all subsets** of candidate occurrences that could be the insertions. If $m_0$ is the least possible positive value, the number of candidates is at most $250000m_0$ for that same output. An output from $m=0$ has no occurrences and cannot arise otherwise. For the other outputs the total weighted multiplicity is at most

$$
\sum_{m\ge m_0}\binom{250000m_0}{m}10^{-6m}
\le 2^{-m_0}(1+2\cdot10^{-6})^{250000m_0}\le1.
$$

Summing over subsets of sites gives the claim.

Let $\rho$ be the convergence radius of $F$. We have $1/9.855\le\rho\le3/20$. For the upper bound consider single templates with $k>5$ and only singles and designated rational substitutions. Choose a common checkerboard sign for all exposed singles or favorable pure twists. Each slot retains mass $x+4R-x^2/(1-x)>1/4$ at $x=3/20$. Both white sectors of a slot are opposite, hence the favorable axis is the same for both. In a pure twist the checkerboard signs are constant along the twist, as is seen by following the bigons. These choices pass all retained tests and the template series $Q$ diverges at this slot mass.

At $x=3/20$ the penalized sum $\sum_{D\in F} x^{n(D)}10^{-s(D)}$ is finite. Drop both triangle and Fox tests, keep the even denominator test, and take $X=.01$, $P=.001$. The slot weight $(2x+4R+2X+P)/10$ is below $1/8$, so its template series is at most $Q(1/4)/32=1/17280<P$. The sum recursion with $T=0$ has slack above $.002$.

For strict separation the preceding upper bound on $\rho$ is **strict**, since the slot mass is strictly above $1/4$ and is continuous. Choose $\epsilon>0$ with $(3/20)10^{-\epsilon}>\rho$. Descriptions with $s(D)<\epsilon n(D)$ already converge at $(3/20)10^{-\epsilon}$ by the penalized estimate. For the rest in $H$, the insertion inequality gives convergence at $x(1+x^{12}/10^6)^{2\epsilon/5}$ for every $0<x<\rho$. Choose $x$ sufficiently close to $\rho$ to exceed $\rho$. This proves $\rho_H>\rho$, hence a strict growth-rate reduction by the root test. In particular the argument includes a single unbounded template carrying only single crossings. The same insertion comparison separately applies to this latter class since insertions preserve it and $s=n$.

## What prevents a polynomial conclusion

The determinant test rules out entire assignment patterns, but many single-crossing signings still survive. For example all positive checkerboard assignments on templates with $k>5$ pass every retained test including pattern avoidance. This alone leaves a copy of the tail of $Q(x)$ in $H$, with radius $1/4$. The descriptions are an overcount and give no lower bound on actual units. Thus these filters on their own cannot supply a polynomial estimate. A further bound must control the surviving descriptions or the types they represent. Even the asserted numerical summability permits an abstract free commutative monoid with one generator of additive cost $3j$ for every $j\ge1$ by convergence of the corresponding Euler product.
