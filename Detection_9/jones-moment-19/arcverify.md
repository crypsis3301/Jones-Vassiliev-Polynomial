# Verification of the short tether count

I used [the Note 19 target](target.md) and [the diagram argument](genus.md) at the supplied baseline 9886e08473f894aaa4a4941c458e15037a510631. I took the stated properties of $b$ as hypotheses. I also checked the input and counting implications for [the marker construction](mark.md). The construction of $b$ and the orbifold recognition theorem for the markers are separate dependencies.

**Result.** For every oriented diagram of a nontrivial knot $K$ of genus $g$, put $L=4g-2$. Among the vertical crossing arcs and a disjoint family of region diagonals one can choose $s$ pairwise inequivalent nonperipheral tethers satisfying
$$
 L\le (s+1)3^s\le 6^s.
$$
One may use just the number of distinct nonzero values of $b$ modulo $L$ up to sign. Arbitrary finite multisets on these sites admit simultaneous disjoint representatives with bounded additive diagram cost per copy for a fixed finite menu in fixed local markings. An optional improvement of the numerical estimate is given below.

## The chain in the exterior

Place the knot over its immersed projection in a product neighborhood of the projection sphere. In small crossing boxes take straight horizontal strands at heights $\pm h$. The connected plane graph has open disk faces. Use their abstract boundary walks, retaining every occurrence of a vertex. For example one can thicken the connected graph on the sphere, use the complementary disks of the thickening, and extend them back by edge strips and corner sectors. This convention also treats a face meeting the same crossing more than once.

Open each corner of a face to the vertical interval between its strands. In a sector use polar radius $r$ and angle parameter $0\le t\le1$ measured from the lower to the upper strand, with height $h(2t-1)$. The side $r=0$ is the interval. Away from these sectors extend heights continuously from the remaining boundary over the disk, keeping the surface a graph in the open face. One can take height constant in the transverse direction in an edge collar away from the boxes and interpolate in overlapping collars.

It is convenient to replace $K$ by its circle of normal directions, the real oriented blow-up, which is homeomorphic to the usual exterior. Each polygon then extends to a singular disk there. Near the lower corner the transverse horizontal displacement from the lower strand is $O(rt)$ and the vertical one is $2ht$, so the limiting normal direction as $(r,t)\to(0,0)$ is vertical. The upper corner is the same with $1-t$. Thus each vertical side has the same endpoints on the torus in all four incidences. The other sides lie on the torus and project to their respective strands. Possible coincidences of vertical sides of a single disk cause no difficulty for chains.

Orient all faces by the sphere and take the integral index of the projected knot on faces, with left index minus right index one along each oriented edge. It exists by the usual winding number after choosing infinity off the diagram. The weighted oriented sum of the polygon boundaries projects along the torus to each oriented strand once. The vertical terms cancel. Indeed neighboring intervals have opposite orientations around the four sectors, and the sums of opposite indices are equal, since the index jumps across each of the two oriented strands independently. Thus the boundary in the exterior is a cycle on the torus of longitude coefficient $+1$, irrespective of its meridian coefficient.

For a face with $d\ge3$ vertical sides use a triangulation of the abstract $d$-gon in which each intervening torus side is treated as a vertex. Spread all ends incident to such a vertex over distinct interior points of the torus side in their cyclic order, with disjoint projected chords except at the former ideal vertices, where the spreading separates them. On opposite incidences of one strand use different endpoint positions. The result is a subdivision by diagonals into disks with three non-torus sides alternating with torus paths. For $d=1,2$ keep the original disk. Each diagonal occurs twice with opposite signs and with the same weight. By the graph construction each is an embedded arc with a simple projected interior in its open face. The ends project to regular points of the diagram.

## The integral obstruction

Fix a basepoint and one boundary basing path for each endpoint, used at every incidence. Label each side by its based group element, using the reverse basing at the finish. Torus paths have labels in $P$. Labels around each disk multiply to one. Read a torus path together with the preceding non-torus side as a single group element. Their $b$-values add exactly, and the sum around the disk has absolute value at most one. For three such elements $u,v,z$ the sum is $b(u)+b(v)-b(uv)$, and for one or two it vanishes. This proves the required bound even with monogons, bigons or repeated labels.

Fix orientations of the geometric edges once. Since $b(P)=L\mathbb Z$ and $b$ adds exactly at both peripheral ends, the residue of an edge value modulo $L$, taken up to sign, is unchanged by reversing the edge, changing basings, and applying any allowed symmetry of the oriented knot pair. The last assertion uses the stipulated invariance of $b$. A nonzero residue implies nonperipherality. Choose one real $y_i$ per distinct nonzero residue up to sign. For each geometric edge $e$ choose **once** a sign and an integer $k_e$ so that
$$
 b(e)=\epsilon_e y_{i(e)}+Lk_e,
$$
omitting the first term for a zero residue. Use negatives for the reverse orientation, also in the case of order-two residues. This convention ensures exact cancellation of the two terms separately.

Each disk now contributes a row of an integral matrix $A$ of signed occurrences and an integral entry of $w$ from the shifts and based torus paths. With $a$ the column of face indices repeated on subdisks,
$$
 \|Ay+Lw\|_\infty\le1,\qquad \|A_j\|_1\le3,\qquad
 a^t A=0,\qquad a^t w=1.
$$
For the last identity all edge shifts cancel and only the based torus paths remain. The basing paths cancel in their total boundary homology since the weighted torus chain is a cycle. Its longitude coefficient is one and $b(m)=0$. Thus $w$ lies outside the real column span.

Take $r=\operatorname{rank} A\le s$, choose $r$ spanning columns and adjoin $w$. Some $r+1$ rows have nonzero integral determinant. Replace the last column there by $Ay+Lw$, multiplying that determinant by $L$. Every last-column cofactor has absolute value at most $3^r$ by Hadamard, proving $L\le(r+1)3^r$. Rank zero would give $L\le1$ by the same argument with the empty minor, impossible for $g\ge1$. Now $s+1\le2^s$ gives the claim.

## Simultaneous drawing and recovery

After fixing all diagonals, shrink the crossing boxes to miss them. A vertical interval can be slid into a sector by
$$
 (x,y,z)=(u\delta(1-v),u\delta v,h(1-2v)),
 \qquad 0\le u,v\le1,
$$
with the upper strand along $x$ and the lower along $y$. Here $u$ is isotopy time. Interior heights remain strictly between the two strands. The projected arc at time one cuts off a corner without changing the crossing. The endpoint slides extend over the pair by isotopy extension, preserving orientations. Choose the local coordinates and heights in the smaller boxes for this formula.

All projections now admit mutually disjoint small disk neighborhoods with only two very short strand segments in each, one across either end. By the local graph description, heights there straighten to the planar two-cap model carrying the transverse connecting arc. Arbitrarily many parallel connecting arcs in this model, with separated ends, have disjoint narrower disks. Each alone slides to the original by an isotopy of the oriented pair supported in the large neighborhood. Hence repetitions retain their individual classes and nonperipherality. Transfer a fixed diagram to each little disk with the prescribed cap marking. No crossings are introduced outside these disks. Finitely many choices of the ends, local orientations and fixed menu give a uniform cost $C$ per copy. This uses no global framing adjustment. It would not bound arbitrary changing boundary twists.

For a nontrivial prime input, a sphere in the complementary ball system meeting $K$ twice cuts off a trivial one-arc ball. That ball contains no drilled ball. Otherwise a tether lies in the trivial one-arc ball, whose truncated exterior retracts to the meridional annulus of the arc, contradicting nonperipherality. A sphere disjoint from $K$ cuts off a ball missing all drilled balls on the side missing $K$. The argument works for every multiplicity and does not require that the individual lifts be homotopically essential in the double cover.

In particular the systems satisfy the geometric hypotheses of [mark.md](mark.md). Assuming its recovery theorem for determinant-one primes, different multisets of $k\ge1$ sites on a fixed chosen diagram give different oriented output types. A recovered pair homeomorphism preserves the individual residue up to sign of every arc, so it preserves the multiplicity at each chosen site. Different input types are already distinguished by recovery of the oriented knot. Thus the multiplicity factor is $\binom{s+k-1}{k}$ at cost at most $c(K)+C_p k$ on a minimum diagram, or $\binom{s}{k}$ for subsets. This implication concerns outputs of determinant $p^k$ and yields no new Jones-unit outputs or upper bound on the input Khovanov rank.

## Optional improvement of the matrix estimate

Here is a stronger independent bound under just the matrix hypotheses above.
$$
 L\ \le\ \min\{3\sqrt e\,(s+1),\,1024\}\,2^s .
$$
Together with the elementary estimate this gives at least $\max\{\log_6 L,\log_2 L-10\}$ sites. The argument below uses $e$ for the base of natural logarithms.

**Reduction to one dependence.** Choose a real row dependence pairing nontrivially with $w$ with support minimal by inclusion. The supported rows are minimally dependent. Any dependence on a proper subset would pair trivially with $w$ and could be subtracted with a scalar to remove a supported row. Write $t+1$ for their number and select $t\le s$ columns spanning their column space. This preserves all row dependences and the error bound after changing the real vector of variables. The case $t=0$ gives $L\le1$, so assume $t\ge1$. Divide any row of the form $\pm3e_j$ by three, including its $w$ entry. Now $d w$ is integral for $d=3$, or take $d=1$ if there were no divisions. Continue using $A,w$ for this smaller system.

Let $D$ consist of the rows with two nonzero entries of magnitudes $2,1$. If all rows have that form, reserve one of them outside $D$. Write $R$ for the remaining rows and $m=|R|\ge1$. Apart from the possible reserved row, each row of $R$ has only unit entries on its support of size at most three, or is a singleton of magnitude two. Regard $D$ as the edges of a multigraph on the $t$ columns. Its rows are independent, so every connected component has at most as many edges as vertices. Each is a tree, possibly isolated, or has exactly one cycle. These statements remain true on deleting any edge.

**Bounding cofactors.** Let $c_i$ be the signed determinant on deleting row $i$. Consider the graph of the surviving $D$ rows. For a component with one cycle, expand in its edge rows using all its columns. Removing pendant vertices successively extracts factors of absolute value one or two. The cycle of length $\ell\ge2$ then contributes $|2^a\pm 2^{\ell-a}|$, since only the two consistent matchings contribute. The determinant for the whole component is bounded by two per edge, except possibly for the cycle factor $2^\ell+1$, costing a ratio $1+2^{-\ell}$.

For each $\ell$, let $b_\ell$ count components of the **original** $D$ graph with this exceptional cycle factor of length $\ell$. The integer
$$
 F=\prod_{\ell\ge2}(2^\ell+1)^{\max(0,b_\ell-1)}
$$
divides every $c_i$. Deleting one row can destroy at most one original cycle and creates none. Even after dividing by $F$, the total excess over two per edge is bounded by
$$
 \prod_{\ell\ge2}(1+2^{-\ell})\le\sqrt e .
$$
Indeed at a length with at least one exceptional cycle, the surviving excess is at most one such ratio after the division.

For a tree with $h$ edges expand its rows leaving one column free. There is one matching for each choice of free root, matching every edge to its child column. The signed minors divided by $2^h$ form a kernel vector $u$ on that tree. All entries are nonzero with magnitude at most one and at most one exceeds $1/2$. In fact a value exceeding $1/2$ requires every edge to use its coefficient of magnitude two, and changing the root reverses at least one edge. Extend $u$ by zero outside the tree. After extracting $2^h$ for every such tree the remaining determinant has entries $R_j u$ for the remaining rows and one column per tree. This follows directly by Laplace expansion, using the signed maximal minors for the possible free columns of each tree block. Equivalently, put the tree blocks in disjoint consecutive column intervals and expand their exterior products against the remaining rows.

Each projected row has Euclidean norm at most two, except for a reserved row which has norm at most three. To see the bound for three unit entries, on one tree their sum in absolute value is at most $1+1/2+1/2$. On two trees the squared norm is at most $(3/2)^2+1=13/4$, and on three at most three. Smaller supports satisfy the same bounds, with a singleton of magnitude two contributing at most two. In particular any ordinary row supported after projection on at least two trees has norm at most $2\rho$ for $\rho=\sqrt{13}/4<1$.

By Hadamard these estimates give $d|c_i|/F\le3\sqrt e\,2^t$, since $d=1$ when there is a reserved row. The vector $c/F$ is an integral dependence and its pairing with $dw$ is a nonzero integer. Pairing the error vector with it proves
$$
 L\le \sum_i d|c_i|/F\le 3\sqrt e\,(t+1)2^t .
$$

**Removing the linear factor.** First project the full $R$ onto the tree kernels of the original $D$. This gives $m$ rows on $m-1$ columns. They are minimally dependent, since a dependence of the projections lifts to a dependence modulo the row span of $D$. For $m\ge2$ the column support graph is connected when columns meeting a common row are joined. Otherwise the full dependence splits over components, and no column is zero by full column rank. Each row can join at most three columns, so at least $(m-2)/2$ rows have projected support of size at least two. Deleting an $R$ row costs at most one of these. Deleting a $D$ edge preserves every old projected support in the following sense. A tree that splits gives two new columns, and its old kernel vector is a linear combination of the two new ones. Thus each old nonzero entry leaves a nonzero entry on at least one of its descendant trees. Other tree columns are unaffected. This gains a common factor
$$
 \eta=\rho^{\max(0,(m-4)/2)}
$$
in the cofactor bound. For $m=1$ the factor is one.

It remains to sum over $D$ deletions. Call a vertex special if touched by $R$ or of degree different from two in $D$. Every vertex has at least two incidences among all rows by minimal dependence. Hence the sum of positive deficits $2-\deg_D$ is at most $3m$. Since $\sum(\deg_D-2)=2-2m$, at most $m+2$ vertices have degree at least three. There are at most $4m+2$ special vertices. Every component of $D$ meets $R$ by minimal dependence. Suppressing nonspecial vertices partitions the edges into paths between special vertices, allowing both ends equal. The number of paths is at most $(4m+2)+1-m=3m+3$, by subtracting one edge per suppressed vertex.

On a path with edges $1,\ldots,n$, delete edge $j$. The $n-1$ internal columns force all surviving path edges to match toward the gap, by expansion from the gap outward. Let $\beta_j$ count the forced coefficients of magnitude one. This gives an extra factor $2^{-\beta_j}$ in the cofactor bound. Indeed one can strip those internal columns before the tree and cycle calculation. No $R$ entry is removed, the forced edges are pendant after the deletion, and all other cycles are unchanged. On each remaining tree the restriction of the former tree kernel to the remaining vertices is still proportional to its new kernel, so the projected support bound also persists.

For $j<k$, the edges strictly between the gaps make opposite choices, whence $\beta_j+\beta_k\ge k-j-1$. Thus at most $2a+2$ gaps have $\beta_j\le a$ for each nonnegative integer $a$. This gives
$$
 \sum_j 2^{-\beta_j}
 =\sum_{a\ge0} 2^{-a-1}\#\{j:\beta_j\le a\}\le4 .
$$
Consequently
$$
 L\le 3\sqrt e\,2^t\eta\,[m+4(3m+3)]\le1024\,2^t .
$$
For the last inequality take $x=\max(0,m-4)$. Then $\eta=(13/16)^{x/4}\le e^{-3x/64}$ and $(13m+12)\eta\le64+13\cdot64/(3e)$.

As a separate check I enumerated both possible locations of the unit coefficient independently on every edge for all path lengths from one to fifteen. For a binary word $u$ of length $n$ use $\beta_j=\#\{i<j:u_i=1\}+\#\{i>j:u_i=0\}$. At length fifteen the largest sum of $2^{-\beta_j}$ was $3.9765625$. No tested path exceeded four.

**Sharpness of the leading logarithm for these hypotheses.** Take $s\ge2$, $y_i=2^{i-1}$ and $L=2^s+2$. Use rows $y_1$, $2y_i-y_{i+1}$ for $1\le i<s$, and $2y_s+y_1-L$. The residuals are $1,0,\ldots,0,-1$. The first $s$ coefficient rows are an integral basis of determinant $\pm1$, so the final row with weight $-1$ extends to an integral dependence with $a^t w=1$. All row norms meet the required bound. Thus the leading coefficient of $\log_2 L$ cannot be increased from the displayed matrix hypotheses alone. This example makes no assertion of realization by knot diagrams.
