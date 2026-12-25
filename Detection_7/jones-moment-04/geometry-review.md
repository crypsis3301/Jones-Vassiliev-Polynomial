# Independent review of the geometric radius gap

## Verdict and scope

I checked [geometry.md](geometry.md) and [its script](geometry_check.py) against [transfer, §§16–17 and 21–22](../jones-moment-03/transfer.tex), [moment, §§5–9](../jones-moment-01/moment.tex) and the marked-end conventions in [cost, §§1–3](../../Detection_6/jones-trial-16/cost.md). I used the local snapshot identified in [target.md](target.md) as 1cef0bf plus the three moment rounds. I read the proposed argument and reconstructed the steps below. The inherited inputs are the projection hierarchy, coverage by minimum descriptions and the numerical majorant of transfer §17. I reran the numerical certificate.

**The stated gap and obstruction hold.** The following refinements use the same definitions. Let $r_L$ be the radius for ordered exact Jones-unit descriptions with the four-point disk test through $L$. Let $s_L$ use the unrooted oriented sphere diagrams with 4-edge-connected shadows in the last section of geometry. For odd $h\ge5$, $m=3h-1>L$, I obtain
\[
 \begin{split}
 1/9.4\le\rho\le r_L
 &<r_L(1+8r_L^m)^{1/256}\le r_m\le\tau<0.94,\\
 0<s_L&<s_L(1+8s_L^m)\le s_m\le\tau,\qquad
 \tau^6(1+4\tau^{36}+2\tau^{72})=1 .
 \end{split}
\]
Here $\tau$ is the unique positive root. The same conclusions hold for the determinant-one filter alone. The radii are nondecreasing in $L$. Strict increase is proved for the displayed jumps, with no such assertion for arbitrary consecutive levels. For instance, $r_0=r_1$ since every proper one-crossing side is irreducible and finitely many small costs do not affect a radius.

There is also a stronger numerical consequence at the specific input $x_0=5/47$. Put $y=x_0(1+8x_0^{14})^{1/5}$. Then
\[
 \sum_{K:V_K=1}y^{c(K)}<\infty,\qquad B_N=o(y^{-N}).
\]
This counts all distinct oriented classical types, including the unknot. The proof also gives the same upper bound over determinant-one types. The improvement in the numerical exponential base is very small. The short-interval liminf question for $s=\lceil\log N\rceil$ remains open.

## Identity tangles and eight choices

In the medial projection the outgoing rim flag $(i,(P,i))$ passes through spokes $P_i,P_{i-1}$, then leaves $R_{i-2}$ with the other pole. Odd $h$ gives exactly $2h$ such blocks before returning to the original flag. Straight-through travel partitions the undirected edges into circuits, and the $6h$ traversed edges exhaust the shadow. At a deleted rim crossing the two paths pair flags sharing a face. Both departures use endpoint 0 at $R_0$, and arrivals switch both coordinates from the respective departures. At a deleted spoke the two occurrences switch the endpoint in opposite directions, giving pairs sharing an endpoint. Once the white sectors are fixed, these supply the two different adjacent pairings. They implement either required axis. The full white graph has minimum degree four. Neither the white tests nor the five-slot test restricts the new node.

The two paths meet at some surviving crossing. Otherwise they give two nonempty disjoint projection pieces each attached to the removed crossing by two edges, contradicting 4-edge-connectivity proved below. There is no loop at the removed crossing. The following counts improve the two choices in the proposal.

* For a spoke root, the two occurrences are in positions 1 and 2 modulo 3 in the block traversal. The two open words therefore have different lengths, since equal lengths would put the occurrences $3h$ steps apart. At least one strand has a self-crossing, since two strands with only mutual crossings have equal lengths.
* For a rim root, **both** strands have a self-crossing. Each word contains one spoke pair following each rim edge, since $h$ steps of rim index $-2$ traverse every index. If consecutive rim indices $i,i+1$ use the same pole, their pairs repeat spoke $P_i$. Avoiding repetitions requires a two-coloring of an odd cycle.

Put one strand above the other and use descending data within each strand. The order controls all mutual crossings. Reversing the direction on a self-intersecting strand changes all its self-crossings independently of the other choices. The diagrams are rel-boundary identities. Indeed the two interiors can occupy disjoint height intervals, each strictly monotone between short collars. Inside a smaller disk they may be deformed to chords, since distinct heights prevent collisions. The chords have noninterlacing endpoints and may then be flattened. These auxiliary directions are independent of the orientation of the closed knot.

This supplies eight distinct signed assignments at a rim root and at least four at a spoke root. At a spoke root place the template also by a half-turn in the marked disk. It preserves the required pairing and boundary color. The two marked white sectors exchange degrees $h$ and $4$ on completion, so the two rooted templates are distinct. Transfer uses fixed slot frames and directed roots as in moment §7. Thus eight choices are available even for the spoke pairing. For ordinary diagrams the rim root can always be used since no white tests are required.

## Why small disks survive simultaneous insertion

The radial dual of the medial of a simple 3-connected plane map is simple and bipartite. A nonempty proper cut has an even dual subgraph, so has size at least four. For a triangulation, a cut of size four is a dual four-cycle. Its two original vertices lie on two common triangular faces and hence on their common edge. These are exactly its two incident faces. The four-cycle surrounds a single medial vertex on one side, including when the triangulation has separating triangles.

A completed sum before substitution is a doubled cycle, and a completed single has four parallel edges. In a splice deleting one degree-four vertex from each completion, a cut splitting both surviving parts uses at least $\max(a,4-a)$ internal edges of each part, where $a$ counts its ports on one side. This follows by placing the deleted vertex on each side in turn. A cut splitting only one part is a cut of its original completion. Separating the two full parts costs four. This proves the required connectivity inductively. At an insertion the exterior capped by one vertex also has this property. Smoothing the cap cannot increase any cut separating old vertices, and the cap alone has degree four since the two segments are on distinct edges. The latter holds at a proper subtree boundary by the four-edge minimum, and at a corner by absence of loops.

A size-four cut splitting both the new gadget and its exterior would force two internal cut edges and two ports on each side in the gadget. Each of its two parts would be a size-four side of the completed triangulation opposite the cap and the other part. Each would then be a singleton, impossible for $m\ge14$. If only the gadget splits, its side away from the exterior is a singleton. Hence a tested disk with $1\le |S|\le L<m$ and more than $L$ exterior vertices either isolates one new vertex or contains only old vertices. The singleton has diagonal pairing, impossible with zero crossings.

In the latter case smoothing the gadget outside $S$ preserves cut size four by the old connectivity, so no pair of stubs from $S$ can be joined together. The four boundary intersections are exactly the four cut edges, each used once. Each side is connected, since two components would cost at least eight cut edges. A regular neighborhood of the induced graph on $S$, filled except at the face containing the exterior, gives the same marked tangle up to boundary reparametrization before and after smoothing. In particular no new reduction appears. This applies inductively even at nested sites.

## Recovery and the series estimate

Use canonical expanded rational chains, compressing free twists. Prepending a polyhedral identity at a sum leaves its free twist last. A wrapped single gives an undesignated sum. At ancestors rational designation and exposure can only be lost. The denominator, sign and equator tests persist. The new nodes are recognizable as the chosen signed all-single polyhedra. Such a subtree in an input of cost $n>m$ would already violate level $m$. A changed ancestor cannot become an all-single polyhedron. At a recognized node its parent has two summands for a wrapped single and at least three for an old sum, counting free crossings separately. Removing all recognized patterns uniquely recovers the old tree, its cost, selected sites and choices. This argument uses only the original transfer grammar.

For $u$ sums, $v$ single slots and $p$ polyhedral nodes, $5p\le u+v+p=R$. With $k=u+v$, the tree, node labels and templates cost at most $4^R16^R4^R\le1024^k$ up to a constant for closure and color. Indeed total slot count is at most $R$, and $Q(1/4)=1/540$ in moment §7 gives the template bound. Free lengths have at most $\binom{n+u}{u}$ choices. For threshold $k<n/d$, the binomial theorem at $1/d$ gives the sparse growth bound
\[
 H_d=(1+1/d)\big((d+1)1024\big)^{1/d}.
\]
Polynomial factors in the size parameters have no effect on this bound. If $a_n$ counts the other inputs, for $0<x<r_L$,
\[
 D_L(x)\ge\sum_{n>m}a_n\big[x(1+8x^m)^{1/d}\big]^n.
\]
Consequently $r_m\ge\min\{H_d^{-1},x(1+8x^m)^{1/d}\}$ also at $x=r_L$ by taking limits. The obstruction below and the integer checks give $d=256$ uniformly. Even the original bound $r_L<0.96$ allows eight choices with $d=400$. For $L=0,m=14,x=x_0$ use $d=5$ to obtain $r_{14}\ge y$.

For ordinary oriented diagrams choose any set of crossings and insert at their two consecutive outgoing ends. In the output every reducible side of size $m$ is one copy. Indeed any chosen copy can be inserted last. A side of size $m$ cannot split it by the cut analysis since the exterior has more than $m$ vertices. A side disjoint from all copies persists upon smoothing them and would contradict level $m$ of the input. The identified sides determine the through pairings and the original selected crossings by their two incoming edges. Any output isomorphism descends to the recovered input. For each fixed induced isomorphism the matching of the two incoming darts at every copy is forced. A prescribed dart determines the entire map isomorphism by the rotation system, so no extra ambiguity in the sign choices remains. The input automorphism group has size at most $4n$, giving
\[
 E_L(x)\ge\sum_{n>m} \frac{[z^n]E_m(z)}{4n}\,[x(1+8x^m)]^n .
\]
The polynomial divisor leaves the radius unchanged. Positivity of $s_L$ follows from the plane map contour bound with crossing data.

## A stronger obstruction using the same patch

For the seven-gonal patch with boundary $(0,1,A)$ labeled $(x,y,a)$, the interior rim equations at $2,4,6$ sum to $B=x+y+a$. The equations at $2,6$ then give $3=x,5=y$ in vertex-label notation. Those at $3,5$ and the pole equation give $2=6=a,4=B$. The extra currents are $(x+y,x+y,0)$. Thus **any two adjacent old faces** can be filled as a pair by placing $R_0$ on their common edge. Their responses cancel over $\mathbb F_2$ independently of the third vertices. The old odd bipyramid has only constant harmonic labels by iterating $x_{i+2}=x_i+A+B$ and using a pole equation. Each patch extends them uniquely.

For clarity, assigning independent component bits to medial edges gives differences of dual vertex potentials. The dual face sums vanish by opposite equality and spherical face boundaries span the cycle space. White potentials satisfy the binary Laplacian by summing the crossing equalities around a vertex. Their constancy forces black potentials constant by connectivity of the original dual. All component bits coincide, hence the shadow has one component. It admits a descending unknot assignment. The simple 3-connected triangulation and minimum degree four survive each triangular gluing, so these descriptions are admissible and pass all disk tests through their actual cost minus two.

For $j=2q+1>30$ group the first $2q$ consecutive rim edges into $q$ blocks of two. The four faces incident to each block form a square of adjacencies, with two rim edges and two spokes as shared edges. Choose any matching in each square and fill each matched face pair. The possibilities have weights $1,4x^{36},2x^{72}$ for zero, one or two matched pairs. The poles remain the only vertices of degree above 30. An old rim vertex gains at most five edges in each of at most four patches, so its degree is at most 24. The common neighbors of the poles recover the original rim cycle. In each filled old triangular disk the three boundary vertices have degrees $4,4,7$ within that disk, determining the selected edge opposite the degree-seven vertex. This recovers the entire matching up to at most $2j$ dihedral choices. For uncolored diagrams the two Tait graphs cannot be confused, since only the dual is cubic.

Both series therefore dominate, for all sufficiently large $q$ depending on $L$, the sum of
\[
 \frac{x^3}{2(2q+1)}
   \big[x^6(1+4x^{36}+2x^{72})\big]^q .
\]
This diverges at $\tau$. Restricting to pairs across rim edges recovers the original obstruction $\sigma$. The proof also works if the tested level for each diagram is its cost minus two. These are many descriptions of the unknot. There is no corresponding lower bound on nontrivial types.

## Distinct types and checks

By transfer §17, splitting a maximum-black minimum diagram gives minimum diagrammatically prime pieces covered by the ordered grammar. They pass every level. The determinant-one version uses the same proof since the Fox exclusion only needs determinant one and absolute determinant is multiplicative. For $0<t<r_m<1$ the sum of $t^{c(P)}$ over distinct positive-cost oriented piece types is at most $2D_m(t)$. Each weight is at most $t$, so the multiset product converges. Each multiset determines its oriented connected sum, and costs add in the chosen splitting. This uses no general crossing additivity. The same reasoning applies to ordinary diagrams, since a two-edge cut would separate a diagrammatically prime drawing. In particular $r_{20}>r_{14}\ge y$ gives convergence at $y$ itself. Dominated convergence applied to $y^N B_N$ proves the stated little-oh estimate.

I reran `python3 -IB jones-moment-04/geometry_check.py` and `python3 -IB jones-moment-03/enumerate.py`. The original checks passed, with transfer slack about $9.738\cdot10^{-7}$. The following additional checks also passed from the project root. Each crossing's first visit identifies which of its two occurrences goes over.

```python
from fractions import Fraction as F
from itertools import product
from runpy import run_path

trace = run_path("jones-moment-04/geometry_check.py")["trace"]
for h, spoke in product(range(5, 102, 2), (False, True)):
    a, b = trace(h, spoke)
    assert set(a) & set(b)
    signs = set()
    for i, j, k in product((0, 1), repeat=3):
        strands = [list(enumerate(a)), list(enumerate(b, start=len(a)))]
        if i: strands[0].reverse()
        if j: strands[1].reverse()
        if k: strands.reverse()
        first = {}
        for word in strands:
            for index, crossing in word:
                first.setdefault(crossing, index)
        signs.add(tuple(sorted(first.items())))
    assert len(signs) == (4 if spoke else 8)

x = F(5, 47)
assert (6*x/5)**5 * 6*1024*(1+8*x**14) < 1
assert (F(257, 256)*F(47, 50))**256 * 257*1024*9 < 1
assert (F(401, 400)*F(24, 25))**400 * 401*1024*9 < 1
t = F(47, 50)
assert t**6*(1+4*t**36+2*t**72) > 1
```

The first missing implication for the original target is control of new *distinct types* in the final $\lceil\log N\rceil$ crossing levels relative to $B_N$. The recoverable operations preserve the exact type while increasing presentation cost. They give no comparison to distinct types of smaller minimum cost.
