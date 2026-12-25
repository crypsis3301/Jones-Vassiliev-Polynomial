# Geometric counting attempt

## Starting question and independent approach

For all oriented classical knot types with Jones polynomial 1 and minimum crossing number at most N, let B_N count types with unit weight including U. For s=ceil(log N), the goal is finite liminf of (N/s)(B_N-B_(N-s))/B_N, or a liminf below one. A counterexample to the first claim requires infinitely many distinct prime units and one to the second requires a nontrivial unit. No additivity of crossing number is assumed.

My initial approach after reading the target alone is to count minimal representatives by local obstructions. At the level of signed plane maps one can discard reductions and local connected sums with a trefoil. A better estimate may come from forcing a unique representative in local flip or flype orbits and counting the legal simultaneous assignments. Another candidate is to condition on a large number of local twists and bound the point mass at trivial Jones by exposing many independent signs. An exponential improvement would concern the absolute count only unless the cost of the transformed type can be kept inside the unit locus.

## Result after comparison with the baseline

I use 1cef0bf, `jones-moment-01/moment.tex` §§5–9 and `jones-moment-03/transfer.tex` §§16–22. The old count already included restrictions on triangles, sums, fractions and Fox colorings. The old extra saving at the exact determinant-one description radius was subexponential. The following relative estimate is exponential and persists after both prescribing the entire Jones polynomial to equal one and imposing local crossing minimality up to any fixed size.

A *disk* here meets a knot projection transversely at four regular boundary points and has no crossings on its boundary. It is reducible if the two-string tangle inside is isotopic rel boundary in a ball to a diagram with fewer crossings. The test at level $L\ge 0$ excludes reducible disks containing between one and $L$ crossings, inclusive. A minimum diagram passes every level. A one-component diagram cannot have a separate closed strand inside such a disk.

**Claim.** Use the exact ordered descriptions of transfer Part IV, including the closing crossing and both boundary colors. Filter them to $V=1$ and impose the level $L$ test on the resulting closed diagram. Write $D_L$ for their generating series by cost, $r_L$ for its radius, and $\rho$ for the original determinant-one comparison radius in transfer. For odd $h\ge 5$ put $m=3h-1$. Whenever $m>L$,
$$
  1/9.4\le\rho\le r_L < r_L(1+2r_L^m)^{1/400}\le r_m \le \sigma <0.96,
  \qquad \sigma^3(1+\sigma^{36})=1.
$$
In particular for every fixed $L$ there is $b_L>0$ such that
$$
      \sum_{K:V_K=1} (r_L e^{b_L})^{c(K)}<\infty .
$$
The same argument works for the original determinant-one class without specifying $V=1$, using determinant-one knots for the conclusion. In that version $r_0=\rho$. The tests are on representations, while the final sum counts distinct oriented types.

For example one may take $b_L=\log(1+2r_L^m)/800$. An auxiliary comparison with ordinary diagrams below has a larger explicit increment relative to its own radius. Neither comparison gives a nontrivial short-interval ratio bound.

### Two unknotted fillings of a polyhedral template

Embed a bipyramid on the cycle $0,\ldots,h-1$, with poles $A,B$ on opposite sides. Its $3h$ edges are $R_i=i(i+1)$, $A_i=Ai$, $B_i=Bi$ with indices taken modulo $h$. It is simple and 3-connected. After any two deletions either an intact rim is left or the remaining rim vertices have a common pole and both surviving poles are connected through a rim vertex. All vertices have degree at least four.

Take its medial graph, coloring the sectors corresponding to original vertices white. At each edge its four flags are the pairs consisting of an endpoint and an incident face. A passage through the crossing switches both entries. The next edge shares the current corner, with its vertex and face unchanged. Denote a face by $(P,i)$ if it contains $P,i,i+1$.

Start at $R_i$ on the outgoing flag $(i,(P,i))$. The crossings until the next rim crossing are $P_i,P_{i-1},R_{i-2}$. At this new rim crossing the outgoing flag is $(i-2,(Q,i-2))$, $Q$ the other pole. Thus after every three steps the rim index decreases by two and the pole alternates. Since $h$ is odd, the first return of the directed flag takes $6h$ steps. A 4-regular graph on $3h$ vertices has $6h$ edges, and a straight-through circuit uses each of its edges once before returning. This is a one-component shadow.

Delete a crossing and retain its four ports as the outer boundary of a tangle. At $R_0$ the two outgoing flags have vertex 0 and opposite faces. The incoming flag on the next visit has vertex 1 and the same face as the first outgoing flag. Thus this deletion pairs ports sharing a face. At $A_0$ the two occurrences are as the first spoke after $R_0$ and second spoke after $R_1$. In these occurrences the directions of switching the vertex are respectively $0\to A$ and $A\to 0$. Deleting it therefore pairs ports sharing a vertex. There is no closed strand after either deletion. The two root choices supply both adjacent pairings in either prescribed outside coloring. Each rooted tangle is a basic polyhedral substitution with $m$ single slots. The white triangle tests are empty and the five-slot test does not apply.

Order the two strands and choose a direction on each. Make every crossing over on its first visit along this ordered traversal. This gives the ordinary crossing-free tangle of that pairing up to isotopy rel boundary. To see it, place the first strand strictly above the second in the interior and give each a strictly decreasing height away from short endpoint collars. These heights realize the indicated crossing data. Move the interiors to disjoint planar chords with the same endpoints, keeping strictly ordered heights during the planar deformation. The short boundary collars can be kept out of the deformation by taking the chord interiors and the moving paths in a smaller convex disk. Flatten after the projections are disjoint. We can now insert an identity for either sum direction with cost $m$. Reversing all signs gives another choice. No skein identity or assumption about Jones detection is needed.

The companion `geometry_check.py` traces the two open strands at each root for every odd $5\le h\le101$. It covers each surviving slot twice. This checks conventions independently of the general argument.

### Edge cuts and local minimality

For a closed shadow use the underlying embedded 4-regular graph. The following facts keep the old local tests valid under insertion.

1. The medial graph of any of the basic 3-connected templates is 4-edge-connected. The dual is the radial graph joining original vertices to incident faces. It is simple, since face boundaries in a 3-connected plane graph are simple cycles. A cut of size two would give a dual cycle of length two, and all cuts are even. For the bipyramid, every cut of size four isolates a vertex on one side. Indeed a four-edge cut is minimal and so gives a dual four-cycle. The two vertices of the bipyramid in such a cycle are on two distinct common triangular faces. They are endpoints of an edge, and these are its two incident faces. The cycle bounds a single medial vertex. The dual cut statement also follows by tracing the cut in the dual, where every degree is even, and using simplicity and bipartiteness.

2. A tangle is completed by joining its four ports to a fresh vertex. The completions in the description grammar are 4-edge-connected. For a single this is a pair of vertices joined by four edges. Before substituting children, a sum completion is a cycle of doubled edges, and the polyhedral case follows from point 1. Substitution splices two completions at a vertex of each, removing the two vertices and joining the four corresponding pairs of half-edges. This preserves 4-edge-connectivity. A cut splitting just one summand is a cut in its completion, since all vertices of the other summand are on one side. A cut splitting both has at least two internal cut edges in each summand. Indeed if $a$ of the four attaching ports are on one side of the split in a summand, at least $\max(a,4-a)$ internal cut edges are forced by putting its completing vertex on the two sides in turn. A cut separating the two summands has size four. These cases prove the assertion inductively. Closing the root with a crossing gives the same completed graph.

3. Insert one of the identity tangles at two distinct edge segments in an empty disk running along a boundary pair of a child or sum. The exterior completion is 4-edge-connected. A cut separating any two old vertices has at least as many edges as its counterpart before insertion, by smoothing the new completing vertex back to the two original edges. A singleton completing vertex has degree four. For the uses here the two segments lie on distinct edges. They cross a tangle boundary with a nonempty set of vertices on both sides. Every such boundary cuts four distinct edges by 4-edge-connectivity. For a corner at a crossing its two incident edges are also distinct.

4. Write $G$ for the interior vertices of the inserted gadget and $E$ for all exterior vertices. No four-edge cut can split both $G$ and $E$. In point 2 equality would require $a=2$ and just two internal cut edges in $G$. Both parts of $G$ would then give size-four cuts in the completed bipyramid with the completing vertex placed on the opposite side. Each part would have to be a singleton by point 1, impossible since $|G|=m\ge14$. If only $G$ is split, the side disjoint from $E$ must be a singleton by the same argument.

5. Suppose the input has more than $L$ vertices and passes level $L$, with $m>L$. In a disk tested at this level the vertices inside form a proper nonempty set $S$. Its edge cut has size exactly four, since the boundary has four intersections. All four are single intersections with the four cut edges. Points 3–4 show that $S$ is a singleton of $G$ or contains only old vertices. A single crossing has the diagonal pairing and cannot be replaced at cost zero. In the old-vertex case $S$ is a proper subset of the old vertices since $|S|\le L$. Smoothing the identity back to two arcs cannot increase the size of the cut of $S$, and that size must remain four. Hence no new edge with both endpoints in $S$ is produced. The tangle on $S$ is unchanged. In detail, $S$ and its complement are connected on each side of a four-edge cut, since a disconnected side would require at least eight cut edges. A regular neighborhood of the induced embedded graph on $S$ can be filled in all faces except the one containing its connected exterior. Its four attaching arcs then give the same tangle disk up to boundary reparametrization. Smoothing outside $S$ preserves these four arcs and the induced graph. The old level test excludes any reduction there. This proves preservation of the level test for one insertion and hence for any finite sequence of them.

The same proof shows that a complete descending bipyramid diagram of size greater than $L+1$ passes level $L$ by itself. Its only possible nonempty proper tested sides are singletons.

### A strict increase in radius

First $r_L<1$. For arbitrarily large odd $j$ take a descending unknot on the full $j$-gonal bipyramid and designate a closing crossing. The remaining $3j-1$ slots are singles. At any subset of slots replace the single by a horizontal sum of a fixed identity gadget of size $m>L$ and that crossing as the free final twist. All these descriptions still pass the level test and represent the unknot. The slots are ordered in the rooted template, so different subsets give different descriptions, up to at most a polynomial factor even if root conventions have residual symmetry. For $x>0$ these choices contribute at least
$$
    x^{3j}(1+x^m)^{3j-1}/O(j).
$$
As $x$ increases to 1 this grows exponentially in $j$ for fixed $x$ sufficiently near 1. The lower bound $r_L\ge\rho$ follows from inclusion and the unit determinant condition.

Now take a description counted in $D_m$ of large cost $n>m$. Its sites are all sum nodes and all single slots of polyhedral nodes. A sum is viewed with its free twist compressed and its designated rational children expanded according to the usual continued fractions. At any chosen sum prepend a polyhedral identity in its axis. At each site choose independently between a fixed descending assignment and its mirror. At a chosen single slot replace it by a sum of the identity and the original free single crossing. Each operation adds $m$ and preserves the actual oriented knot type. It preserves the test at level $L$ by points 3–5. It does not need to preserve the test at level $m$.

The syntax of transfer is preserved. Inserting at a sum or inside its rational child can remove a rational designation, never add one. The denominator exclusions and forced signs still hold. A pure twist may become unexposed, which only weakens the white test. A single replaced by a nonrational sum is unexposed in the original grammar. The five-slot exclusion can only relax. All inserted polyhedral nodes meet their own tests. Simultaneous insertions can be performed from the deepest sites up.

Every original subtree with the signed identity pattern would already give a reducible disk of cost $m$, excluded by the input test. Recognize the inserted nodes by their polyhedral template, all single slots and the prescribed descending signs or their mirrors, with the specified choices for both axes and boundary colors. No ancestor of an insertion can newly be an all-single polyhedral node, and no new proper descendant is polyhedral. Thus the recognized nodes are exactly the insertions. The parent of a recognized node has exactly two summands for a wrapped single and at least three for insertion into an old sum, counting free twists by their number of crossings. Thus the old description, marked sites and choice of signs at each site are recoverable. Delete the new summands, or collapse the sum of identity and free crossing back to a single where indicated. The old rational designations are syntactic and recover automatically.

For clarity about the number of sites, let $u,v,p$ count sum nodes, single polyhedral slots and polyhedral nodes. Total polyhedral slots lie between $5p$ and $p+u+v$, giving $4p\le u+v$. Write $s=u+v$ and $R=u+v+p\le 5s/4$. Ordered tree shapes cost at most $4^R$ choices. Local node labels need at most $16^R$ choices, covering the axis and free sign or the node kind and single sign. The basic templates cost at most $4^R$ choices in total since a node with $k$ slots has at most $4^k$ rooted templates by $Q(1/4)<1$ in moment §7, and the sum of their slot counts is at most $R$. The root color and closing sign contribute a constant. Nonnegative free lengths at total cost at most $n$ have at most $\binom{n+u}{u}$ choices. Thus, up to polynomial factors for the size parameters, the sparse part with $s<n/400$ has growth base at most
$$
      H=(401/400)(401\cdot 1024)^{1/400}.
$$
Indeed $256^R\le 1024^s$ and $\binom{n+u}{u}\le (401/400)^n401^u$ by the binomial theorem.

Let $a_n$ count the other inputs from $D_m$. For $0<x<r_L$ recovery summed over all subsets of sites gives
$$
    D_L(x)\ \ge\sum_{n>m} a_n x^n (1+2x^m)^{n/400}.
$$
The recovery argument works across all $n$, since the number of recognized nodes and the resulting cost determine $n$. Thus the series of these inputs has radius at least $r_L(1+2r_L^m)^{1/400}$. By the uniform obstruction proved independently below, $r_L<0.96$. The integer inequality
$$
   (401\cdot24)^{400}(401\cdot 1024)3 <(400\cdot25)^{400}
$$
shows $H\cdot0.96\cdot3^{1/400}<1$. Hence the sparse part has larger radius still, proving the claimed increment.

The argument is compatible with the stronger rational sorting rule if that rule is used. Without a free twist, choose which rational children are negative by decreasing gain of black regions when changing from the positive to the negative proper representative of the fixed residue, breaking ties by position. Deleting some designated children, with their signs, leaves the same order among the others for the remaining number of negatives. The gain for each remaining position is unchanged because only its fixed boundary color and proper fraction enter. It is also compatible with exposing every sum whose free twist presents a short white sector. The free twist and axis of any existing sum remain unchanged. A newly wrapped single either keeps its old sign for that test or becomes unexposed. These compatibility observations concern the insertion and require no assumption that the strengthened syntax covers all minimum types for the original claim above.

### Returning to distinct types

For $r_L<y<r_m<1$ choose the splitting of a maximum-black minimum unit diagram as in transfer §17. Each nonempty diagrammatically prime piece is a minimum representative of a unit, and its description is still minimum since its cost did not increase. It passes the test at every level, including $m$. The sum of $y^{c(P)}$ over distinct oriented piece types is at most $2D_m(y)$. Each piece weight is at most $y<1$, hence the multiset product
$$
  \prod_P (1-y^{c(P)})^{-1}
$$
converges. Each full type can be assigned one such multiset and different types cannot share it, since a multiset determines its oriented connected sum. The chosen piece costs add by splitting the drawing. This proves the asserted estimate with $b_L=\log(y/r_L)$, including the empty multiset for $U$. For determinant one alone the same proof uses multiplicativity of the absolute determinant.

### A uniform obstruction even if the disk test size grows

In fact the increasing sequence of radii stays bounded away from one. Define $\sigma$ by $\sigma^3(1+\sigma^{36})=1$ in $(0,1)$. I claim
$$
       \sup_L r_L \le \sigma < 1 .
$$
This concerns the exact unit description series. Even a test up to the size of the entire diagram minus two has this obstruction.

Start from a bipyramid on an odd rim of length $j>30$. At each rim edge independently either leave both incident triangular faces alone, or fill both with copies of a seven-gonal bipyramid whose outer face is $(A,0)$ and whose edge $R_0$ matches the chosen rim edge. Identify the boundary triangles, adding only the edges not on those triangles. Each filled pair adds 36 edges. The resulting graph is still a simple plane triangulation and is 3-connected, also seen by deleting at most two vertices and using a surviving common vertex at each triangular gluing. Every degree is still at least four.

Here is a direct binary calculation of connectivity. For vertex labels $x$ over $\mathbb F_2$, the Laplacian equation at $v$ is $\sum_{w\sim v}(x_w+x_v)=0$. On the original bipyramid the rim equations say $x_{i+2}=x_i+a+b$ for pole labels $a,b$. Iterating $j$ times gives $a=b$, then all rim labels agree by oddness. The pole equation forces the common rim label to equal $a$.

On one patch write $x,y,a$ for its boundary labels at $0,1,A$. The interior equations have the unique solution, in order $2,3,4,5,6,B$,
$$
        (a,x,a+x+y,y,a,a+x+y).
$$
Indeed adding the equations at $2,4,6$ fixes $B=a+x+y$, after which the equations at $2,6$ give the entries at $3,5$. Those at $3,5$ express $2$ and $6$ in terms of $4$, and the pole equation fixes $4=B$. Substituting, the three extra boundary currents from the new edges are $(x+y,x+y,0)$. The pair of fillings at the same rim edge contributes zero. All interior values are forced, so the kernel on the enlarged graph still consists of constants.

For completeness, this kernel condition implies that the medial shadow is one immersed circle. Label each immersed component independently by a bit and give each medial edge its component label. These labels are differences of region potentials. One can integrate them along dual paths because their sum at every crossing is zero and the faces of a spherical dual generate its cycle space. Denote the white potentials by $x_v$ and the black by $y_F$. At the crossing corresponding to edge $uv$ with incident faces $F,G$, opposite labels coincide, giving $x_u+x_v=y_F+y_G$. Summing at $u$ gives the Laplacian equation. Thus $x$ is constant and by dual connectivity $y$ is constant. Every component label must agree, proving the assertion.

The radial dual argument in point 1 applies to every simple plane triangulation here. Two distinct faces sharing two vertices share the edge between them, and all four-edge cuts isolate one medial vertex. Thus every disk of cost between one and the diagram cost minus two, with four transverse boundary points, contains just one crossing if it exists. A descending assignment gives the unknot, with all white tests vacuous and no sum nodes. The original poles are the only vertices of degree greater than 30. An old rim vertex belongs to at most four patches and gains two edges per patch, while an interior vertex has degree at most seven. The common neighbors of the poles are precisely the old rim vertices. Their induced cycle recovers the binary word of choices up to rotation and reversal, by checking for added vertices in the original faces. Different rim lengths are distinguished as well.

Choosing one root per diagram and a fixed boundary coloring, we therefore have for $x>0$
$$
        D_L(x)\ \ge\!
        \sum_{\substack{j>30\ \mathrm{odd}\\3j>L+1}}
               \frac{x^{3j}(1+x^{36})^j}{2j}.
$$
At $x=\sigma$ the right side diverges. This proves the claimed obstruction. It is entirely due to many representations of one knot. It gives no lower bound for the number of distinct nontrivial units.

### Ordinary diagrams without the ordered grammar

There is an explicit variant independent of the described syntax. Let $E_L$ count unrooted oriented knot diagrams on the oriented sphere up to orientation-preserving map equivalence, having 4-edge-connected shadow, exact $V=1$, and passing level $L$. Write $s_L$ for its radius. These counts are at most exponential, e.g. by the spanning-tree contour encoding of transfer Lemma 2 with crossing signs. The preceding bipyramid family also gives $s_L<1$.

For $m=3h-1>L$ as above take an input of cost $n>m$ counted by $E_m$. At each crossing the two outward half-edges are consecutive, since opposite half-edges form a strand. Choose any subset of crossings. Insert an identity of cost $m$ at the two outgoing edges of each chosen crossing in a small neighborhood of that corner. The crossing itself remains in place. This is a simultaneous collection of disjoint operations. The output belongs to $E_L$ by the cut argument.

In the output, every reducible four-end disk with exactly $m$ vertices has the vertex set of one inserted copy. Indeed, with any fixed copy as $G$, the output outside it has a 4-edge-connected completion by applying its insertion last. A disk of size $m$ cannot split this $G$ by point 4, since more than $m$ vertices remain outside $G$. If it contains any copy it equals that copy. If disjoint from all of them, the disk would persist under successive smoothing as in point 5, contradicting the input level. Conversely each copy is reducible. A four-edge cut determines the tangle up to boundary reparametrization as above, so the output determines the copies and their through pairings. Simultaneously contracting them recovers the input. The two incoming edges at each copy both come from its chosen crossing, which identifies the chosen subset. No neighboring insertion intervenes on these two edges because insertions occur only at outgoing ends.

Automorphisms of the embedded connected map act freely on its directed edges, so an input of cost $n$ has at most $4n$ such automorphisms. It follows that, writing $e_{m,n}=[x^n]E_m$,
$$
    E_L(x)\ \ge\sum_{n>m}\frac{e_{m,n}}{4n}x^n(1+x^m)^n,
    \qquad s_m\ge s_L(1+s_L^m).
$$
The same multiset transfer yields an upper bound $\limsup_{N\to\infty}B_N^{1/N}\le 1/[s_L(1+s_L^m)]$. Minimum diagrammatically prime pieces have 4-edge-connected shadows, since a size-two edge cut in a plane Eulerian diagram would exhibit a circle separating nonempty crossing sets. This version gives an explicit increment in terms of its own comparison radius. There is no assertion that $s_L$ is as large as the radius of the ordered grammar.

### Remaining obstruction and checks

The absolute exponential improvement at every fixed comparison radius leaves the short-interval numerator uncontrolled relative to the accumulated number of distinct types. The inserted identities preserve the knot itself and increase diagram cost without raising minimum cost. No reduction from an interval type to a cheaper distinct type follows. The explicit family of patched bipyramids rules out reaching radius one by exhausting these four-boundary-point tests in this comparison, even with the exact Jones condition. It does not rule out methods using more global minimality or a stronger quotient of presentations.

The baseline dependencies are the description coverage, numerical estimate and splitting in transfer and moment. The new arguments above are self-checked proofs subject to review. Run `python3 -IB jones-moment-04/geometry_check.py` from the project root for the finite port traces and the independent patch computation over all boundary assignments.
