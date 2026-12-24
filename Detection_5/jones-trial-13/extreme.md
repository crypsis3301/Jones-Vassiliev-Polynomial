# Which extreme rows can hide homology?

Developer note, Trial 13. Baseline [Trial 12](../jones-trial-12/RESULTS.md) and Jones–Vassiliev–Polynomial at dcdfcce1. This is a self-checked, partly computer-assisted argument. No literature priority is claimed.

The goal for every classical knot in the three-sphere is to force a nonconstant term of $F=V_K(q^2)$ from nonzero reduced mod-two Khovanov homology in any quantum grading other than zero. The following gives a sharp obstruction at either **diagram** boundary. A knot's actual homology can begin strictly inside both boundaries.

## Claim

Take any connected diagram with $c$ crossings, $a,b$ all-A and all-B circle counts, and $n_+,n_-$ oriented crossing counts. Consider either reduced cube bound
$$
L=n_+-2n_- -a+1,\qquad U=2n_+-n_-+b-1 .
$$
At the chosen end form the bipartite interlacement graph of the self-chords of the corresponding state, as described below. Let $r$ be the binary rank of its rectangular incidence matrix between the two parts. Then
$$
 r\le g_T(D)=(c+2-a-b)/2 .
$$
If homology at this end is nonzero and its Euler coefficient vanishes, then $r\ge4$. At $r=4$ its total rank is exactly two. After deleting vertices with neighborhoods containing those of another vertex in the same part, until no such pair remains, its incidence matrix must be the following up to permutations and transpose. Columns are given by their row supports.
$$
 \{1,5\},\quad\{2,5\},\quad\{3,6\},\quad\{4,6\},\quad\{1,2,3,4\}.
$$
In particular a unit has zero homology at every noncentral diagram boundary with $r\le3$, irrespective of its overall diagram genus. At rank four the six-by-five pattern must already occur as a submatrix for a hidden row. There must be at least eleven self-chords in this case. The two classes occur in cohomological degrees $3-n_-,4-n_-$ at $L$, or $n_+-3,n_+-4$ at $U$.

## From diagrams to path matrices

It suffices to treat $L$, since mirroring exchanges ends. Use a connected plane checkerboard graph on $v$ vertices. Partition its edges into $P,N$ so that the all-A state consists of boundaries of a neighborhood of the spanning subgraph $P$. These are checkerboard types, independent of oriented crossing signs. Write $k(S)$ for the component count on all vertices. For any edge set $S$ the boundary count is
$$
 d(S)=2k(S)-v+|S|
$$
by planarity. Thus $a=d(P)$, $b=d(N)$, and $g_T=v+1-k(P)-k(N)$.

Flipping a self-chord increases the boundary count by one. The possible flips from $P$ are exactly deletion of a bridge of $P$, or insertion of an edge of $N$ with both ends in one $P$ component. Two deletions or two insertions always give two additional circles. For a deletion and insertion the increase is two exactly when the insertion avoids the bridge cut. Equivalently the chords interlace exactly when the insertion crosses that cut, by tracing a circle after splitting at the first chord. This proves bipartiteness. Contracting the nonbridges of $P$ leaves a forest. Each column of the interlacement matrix records the unique forest path of the corresponding insertion. The transpose also has a forest path representation by using the other checkerboard shading, which exchanges deletions and insertions by plane duality. These properties survive arbitrary row and column deletions by contracting discarded forest edges and omitting unwanted paths.

For the rank bound let $W_P,W_N$ be the binary vertex incidence spans of the corresponding edge sets. Their sum has dimension $v-1$, so their intersection has dimension $g_T$. Each eligible insertion has incidence in this intersection. Evaluating the bridge cuts is linear on it and gives precisely the matrix columns.

## From the boundary complex to a finite test

For a set of $s$ flips to contribute at $L$, all $s$ must split circles and all labels must be lowest, with the usual reduced shift. This holds exactly for independent sets in the interlacement graph. Indeed no ordering can afford even one merge. Conversely deleting the selected bridges and inserting the edges that avoid all their cuts gives $a+s$ circles. Over the two-element field each allowed split sends the lowest label to the tensor of two lowest labels, also on the marked component. The row is therefore the augmented simplicial cochain complex of the independence complex up to shift. Its rank and Euler vanishing can be computed using reduced homology.

An isolated vertex makes the complex a cone. If $N(u)\subseteq N(w)$ within one part, delete $w$. Sending $w$ to $u$ gives a simplicial retraction contiguous to the identity after inclusion, hence a homotopy equivalence. Repeating preserves the row ranks and cannot increase matrix rank. The graph with no vertices contributes a single class and cannot exhibit cancellation.

For a remaining matrix with row set $X$ and column set $Y$, the independence complex is the union of the simplex on $X$ and the union of the closed stars of the $Y$ vertices. The latter is contractible since every nonempty subfamily intersects in the star of the corresponding face. The intersection of the two pieces is the complex on $X$ generated by complements of column supports. Mayer–Vietoris thus gives the reduced homology of that smaller complex shifted by one, with the empty-face convention when appropriate.

The [checker](extreme_check.py) enumerates reduced matrices up to rank four. Run from the Detection_5 directory with Python 3.10 or later.

~~~sh
python3 -IB jones-trial-13/extreme_check.py
~~~

* A binary matrix of rank $r$ factors as row vectors times column vectors in dimension $r$, each family spanning. No zero or duplicate vectors are needed after folding. Enumerate row subsets of the nonzero vectors up to invertible basis changes. Elementary binary additions generate the whole group by elimination. The column vectors transform by the inverse transpose, so all their possibilities remain available.
* Generate pairwise incomparable column supports recursively, requiring full rank and incomparable rows. Compute Euler vanishing on the smaller complex above and total reduced rank by binary elimination of the augmented boundary. For a square-zero map on the direct sum this rank of homology equals dimension less twice the map rank.
* In each direction test that all other paths intersect a proposed path in intervals. Next enumerate admissible orders of every path up to reversal. Start with disjoint edges with individually labeled endpoints. Realize each ordered path by identifying consecutive endpoints, always departing the next edge by its opposite endpoint. In the same component an identification must already hold, since a new one would create a cycle. Otherwise try both choices of endpoint. This includes the choices in any realizing forest, even if it has further vertex identifications. A path of length above eight makes the filter skip work conservatively. Neither filter can reject a real matrix for that reason.
* Compare every surviving matrix, up to transpose and permutations, against the displayed pattern. The last step uses permutations of the smaller part and sorts the supports in the other part.

The run gave these counts, which retain some repetitions under permutations.

| Rank | Row representatives | Reduced matrices | Zero Euler | Also nonzero homology | Also intervals | Also paths |
|---|---:|---:|---:|---:|---:|---:|
|1|1|1|0|0|0|0|
|2|2|2|0|0|0|0|
|3|6|40|1|1|0|0|
|4|36|105317|2452|1838|40|24|

All 24 final matrices passed the pattern and rank-two homology assertions. Since folding only lowers matrix rank, this proves the claim for the original diagrams too.

One can read off the degrees by hand. In the smaller complex for the displayed pattern, group the tetrahedra complementary to the first two columns together and those complementary to the next two together. Each pair has a common triangle and forms a contractible piece. The two pieces intersect in the square with edges $13,14,23,24$, giving one class in reduced degree two for their union. The last column adds the edge $56$ with both endpoints already present, creating one class in degree one. The independence complex thus has classes in degrees two and three. Transposing the pattern leaves that complex unchanged. With the empty face at cube height zero, this gives heights three and four, as asserted.

## Sharpness on a knot

Use vertices $0,1,2,3,4$ along a path in that order and add pendant vertices $5,6$ at $1,3$ respectively. These six edges, in path order then pendant order, are $P$. Add $N$ edges
$$
 05,25,26,46,04,05,26 .
$$
Place $5,6$ above the path with their incident triangles, the long edge $04$ below and duplicates parallel. Take the medial diagram with crossings chosen according to $P,N$. Here $a=1$, $b=6$, $g_T=4$, and the matrix is the displayed one with the first and third columns repeated. The checker obtains rank four and reduced homology dimension two. It also sums the states directly. Before the global factor $(-1)^{n_-}q^{n_+-2n_-}$ the result is
$$
 -q^2-2q^6+2q^8-2q^{10}+3q^{12}-2q^{14}+2q^{16}-q^{18}.
$$
Indeed each flip set of size $s$ with $d$ circles contributes $(-q)^s(q+q^{-1})^{d-1}$. At $q=1$ the absolute value is one, so the diagram is a knot. This follows from crossing-change invariance at one and the unlink value of absolute magnitude $2^{\#\text{components}-1}$. Its determinant is 15. The invisible row lies at $L=13-3n_-\ne0$. This example disproves a strategy demanding that every occupied outermost homology row be visible. Other coefficients survive here.

## Remaining step

An exception could have both boundary rows acyclic and all its noncentral homology strictly inside. The interval argument uses the all-split condition, which fails as soon as merges or higher labels enter. At rank four even a genuine diagram boundary can hide nonzero homology. No propagation from such a cancellation to a surviving coefficient elsewhere, and no way of moving an arbitrary interior row to a low-rank boundary, is proved here. The original detection question remains open.
