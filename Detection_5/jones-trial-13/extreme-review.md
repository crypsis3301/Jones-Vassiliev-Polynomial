# Independent review of the extreme rows

I checked [the claim](extreme.md) against [Trial 12](../jones-trial-12/RESULTS.md) and the local Jones–Vassiliev–Polynomial source at `dcdfcce1e3889396c889ecd871b7abbe9cff4740`. The target for classical knots is to deduce some nonconstant term of $F_K=V_K(q^2)$ from $H_j(K)>0$ at any $j\ne0$, where $H_j$ denotes total reduced mod-two Khovanov dimension in that row. One may assume $[q^0]F_K=1$. The boundary theorem passes review. The final section below gives a further test of its limitations even under this central hypothesis.

## Geometry and homology

For a connected plane checkerboard graph a regular neighborhood of a spanning subgraph $S$ is a union of planar surfaces of Euler characteristic $v-|S|$ in total, with $2k(S)-v+|S|$ boundary circles. A deletion raises the count precisely for a bridge. An insertion raises it precisely for endpoints in the same component, loops included. For several such operations, delete first. Each deletion raises the count. Every insertion then raises it precisely when none of the deleted bridges lies along its forest path. This is also the pairwise noninterlacement criterion since splitting a circle separates the endpoints of a second self-chord exactly when they alternate. In the dual graph the complementary spanning subgraph has the same boundary circles, and each flip exchanges insertion with deletion. Thus *both* directions of the path test are necessary. Contracting discarded forest edges preserves paths on the surviving edges, possibly making some paths empty.

The binary incidence image of each spanning subgraph has dimension $v-k(S)$, and the two images sum to the full connected image. Their intersection therefore has dimension $v+1-k(P)-k(N)=g_T$. The eligible insertion vectors belong to both images and each row tests the parity on one side of its bridge cut. This proves the rank bound including loops and parallel edges.

At the lower bound any merge or higher label costs at least two quantum degrees. The surviving all-lowest-label generators have a unit split differential for every allowed addition, including at the mark. Thus cube height $s$ corresponds to augmented simplicial degree $s-1$. Removing the vertex with the larger neighborhood is valid by the indicated contiguous retraction. The empty graph has one augmented class. An isolated vertex makes a cone. Otherwise, after folding, both sides are nonempty. The stars on the second side have all intersections contractible since a simplex extendible by each vertex separately is extendible by their union. The Mayer–Vietoris shift therefore applies, also when the intersection consists solely of the empty face. The two pairs of tetrahedra for the surviving pattern intersect as claimed, and the last edge adds a cycle. This gives cube heights three and four. Mirroring negates both gradings and exchanges the bounds.

## Coverage of the finite test

I read [the program](extreme_check.py) and reran `python3 -IB jones-trial-13/extreme_check.py` with assertions enabled. All four lines agree with the table. In particular 105317 reduced rank-four matrices yielded 1838 cases with Euler zero and nonzero homology, then 40 and 24 after the two geometric filters. This part is computer-assisted.

* A full-rank factorization identifies each family with distinct nonzero vectors after folding. The row orbits under binary additions cover all possible spanning families because swaps are products of additions. The column search uses every nonzero dual vector, whose evaluation on the spanning rows is injective. Recursing in the original column order discards only comparable pairs and prefixes too short even with all remaining columns. The row test and rank test therefore cover all reduced possibilities.
* Complementing a support and enumerating all its nonzero submasks gives the nonempty faces of the intersection. Adding the empty face once explains the test for alternating sum $-1$. The boundary vectors include the singleton-to-empty-face differential. The direct-sum homology formula follows from square zero.
* In a realizing forest the common edges of two paths are consecutive along each. For any retained order, reverse the path if necessary and use its actual endpoints. The solver's partial forest maps to this realization injectively on edges. Two different vertices already connected by a path cannot have the same image, since that would give a nonempty closed trail in a forest. Thus the same-component check never blocks this choice. The length cutoff only weakens the filters. The final comparison fixes the smaller side of each $5$ by $6$ matrix, permutes it and sorts the opposite supports. There is no reliance on sufficiency of a geometric filter.

## Direct medial check of the example

The example function assigns the matrix explicitly. I checked it separately by tracing the diagram. Number edges from 0 in the order $P$ then $N$ given in the note. A counterclockwise rotation system in vertex order is

~~~
(0 6 11 10) (1 4 0) (2 8 12 7 1) (3 5 2)
(10 9 3) (11 6 4 7) (12 8 5 9)
~~~

The four small triangles lie above the path, the long closing edge below it, and the two digons lie alongside their original edges. At each edge index the four flags are $2u+t$ with $u=0,1$ for the smaller and larger endpoint and $t=0,1$ for the preceding and following sector in the rotation. Join a following flag to the preceding flag of the next incidence cyclically. Inside a crossing toggle $u$ for the unsmoothed knot. For the smoothing toggle $t$ and also toggle $u$ exactly for a present spanning edge. The A smoothing uses $P$ present. Tracing gives one component, with the A smoothing incompatible with the orientation precisely at edges $4,5,10$. Thus $n_-=3$.

Tracing all 8192 smoothings gives $a=1,b=6$ and the two-flip failures across the partition have column masks $17,18,36,40,15,17,36$. Counting states with $1+s$ circles and eliminating their one-flip incidence maps over the binary field gave

| Height | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Generators |1|13|62|136|143|71|15|1|
| Outgoing rank |1|12|50|85|57|14|1|0|

All higher counts vanish. The state sum multiplied by $-q^4$ gives
$$
 F_K=q^6+2q^{10}-2q^{12}+2q^{14}-3q^{16}+2q^{18}-2q^{20}+q^{22}.
$$
Hence the invisible lower row is at $4$, with classes in cohomological degrees $0,1$. At the upper bound $22$ there is one class. Indeed $N$ has no bridge and every $P$ edge meets an isolated vertex of $N$ with its other endpoint elsewhere.

## Both ends can disappear even with central coefficient one

This is a further deduction from the example. Set $Q=K\#\overline K\#T(2,17)$, with the positive two-braid and the mirror denoted by a bar. Its exact polynomial is
$$
 F_Q=F_K(q)F_K(q^{-1})q^{16}
 \left(1+\sum_{j=2}^{17}(-1)^jq^{2j}\right).
$$
Indeed in the two-braid the all-A state has two circles and a nonempty set of $s$ B smoothings gives $s$ circles. Writing $d=q+q^{-1}$ gives $q^{17}(d+((-q^2)^{17}-1)/d)$ for that factor. Neither end of this braid has self-chords. The lowest and highest terms of $F_Q$ are $1$ and $-q^{66}$.

In a diagram sum the two state circles meeting the joining arc become one, with no alternation between chords of different factors. The bounds add and the interlacement graphs are disjoint unions. Equivalently the reduced complexes tensor over the field, since the two marked lowest labels become one and the reduction shifts compensate. Thus $Q$ has $(n_+,n_-,a,b)=(30,13,7,22)$ and bounds $-2,68$. Both boundary matrices have rank four and both rows have dimension two with zero Euler coefficient.

More quantitatively, use $H_4(K)=2$ and $H_j(K)\ge |[q^j]F_K|$ elsewhere. For the mirror reverse degrees, and use absolute coefficients for the braid. Convolving these lower bounds gives
$$
 (H_{-2},H_0,H_2,H_{66},H_{68})(Q)\ \ge\ (2,5,8,7,2)
$$
coordinatewise. For example the central contributions come from $(6,-22,16)$ and $(4,-20,16)$, giving $1+4$. For $Q_n=Q^{\# n}$, $n\ge1$, the constant coefficient stays one and the highest term is $(-1)^nq^{66n}$. Yet
$$
 H_0(Q_n)\ge [x^0](2/x+5+8x)^n
 =[x^0](4/x+5+4x)^n\ge \frac{13^n}{2n+1}.
$$
The equality substitutes $x/2$. The symmetric coefficients are largest at zero since $4/x+5+4x=1+4(x^{-1}+1+x)$ and convolution by the three-term interval preserves symmetric unimodality. For every $1\le k\le n$ the rows
$$
 H_{-2k}(Q_n)\ge {n\choose k}2^k5^{n-k},\qquad
 H_{66n+2k}(Q_n)\ge {n\choose k}2^k7^{n-k}
$$
are invisible to Euler coefficients. Choose the $k$ factors at the indicated boundary and the others at the adjacent occupied Jones degree. At each diagram bound the dimension is exactly $2^n$ and the matrix rank is $4n$.

These knots rule out forcing visibility at either homological extreme, or even within any fixed distance of those extremes. They have surviving nonconstant terms. The global question still requires a reason that cancellation cannot occur simultaneously in every noncentral row.
