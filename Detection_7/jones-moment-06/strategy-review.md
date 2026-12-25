# Independent verification of the cut and insertion argument

I reviewed [strategy.md](strategy.md) against [the target](target.md) and
[round 05, §§18–22](../jones-moment-05/pairing.tex), with sibling baseline
`1cef0bf04425265b9c0c4023190469d831350e9f`. I read the candidate before
reconstructing its proof. I found no gap in the stated factorization or
page comparisons. They apply over the field of two elements at $H=0$.
In particular, the incompressible sphere argument allows arbitrary
drawings. It does require minimization over **all** decompositions with
two nontrivial factors.

## Filtered maps

Let $F$ count $+1$ for a label $1$ and $-1$ for $X$ on exposed unmarked
circles. In the quotient convention the marked label is $1$ of reduced
degree zero. On unmarked circles a merge or split with all incident
circles exposed drops $F$ by one. If just one circle on each side is
exposed, it either keeps its label or changes from $1$ to $X$. With
no exposure the drop is zero. The marked merge evaluates the other
label at zero, and a marked split creates $X$ on the other circle.
Consequently these latter drops are one if the other circle is exposed,
zero otherwise. This check works in both saddle directions separately.
For a disk with four crossing-free boundary points the grades lie in
$[-1,1]$. The differential on the second page is exactly the map
$T$ of round 05, §21, since lifting a top class by a middle correction
leaves the bottom term $\partial_2 x+\partial_1 y$.

For each reduction point $a$ the unreduced derivative sum $\nu$ satisfies
$\nu^2=0$ and $\nu X_a+X_a\nu=1$. Commutation with a split follows
by applying the two output derivatives to $\Delta(1)$ and $\Delta(X)$,
giving respectively zero and $1\otimes X+X\otimes1$. The merge is the
product rule in characteristic two. Thus $\nu X_a$ descends to the
quotient and is the identity on $\ker\nu$. Projection from that kernel
to any other reduction is inverse to its corresponding section. For
distinct marked circles with $b$ initially labeled $X$, only the
derivative on $b$ survives the projection to reduction at $b$, leaving
$X$ on $a$. For $1$ on $b$, differentiating $a$ preserves the weight.
Every other surviving term loses two on $a$ relative to the old $1$ on
$b$ and gains at most two elsewhere. The same computation with the
points exchanged gives the filtered inverse. Both points must belong
to the exposure set for this argument.

For an inserted long knot $J$ at $q$, the chain group identification
over $A=\mathbb F_2[X]/X^2$ uses multiplication on the shared circle.
A saddle there respects the identification by
$\Delta(uv)=(u\otimes1)\Delta(v)=(1\otimes u)\Delta(v)$ and
associativity. This also works after taking the marked quotient.
The chain section $\nu X_p$ at the closing point of $J$ gives, in the
ordinary smoothing coordinates of the inserted cube, the change of
basis
$$
 1+X_q\otimes\sum_{c\ne c_p}\partial_{X_c}.
$$
The correction squares to zero, vanishes when the shared circle is
marked, and acts on internal circles of $J$ of weight zero. On the
shared circle it never increases the weight. The change and its inverse
are therefore filtered. With the marked label normalized to degree
zero it also preserves the two usual gradings. Contracting the reduced
complex of $J$ to its homology over the field costs no filtration.
This gives the claimed tensor identity for the differentials from
$E_1$ on, including $T$.

For an isotopy inside either tangle, [Bar–Natan, §§4–5](https://arxiv.org/pdf/math/0410495)
provides local chain equivalences and homotopies compatible with gluing.
Resolve their cobordisms into saddle, birth and death events in the
move region. The saddle check above applies, and a born or dying
circle at its critical event lies away from the cut. Dots preserve
or lower weight. A dot at the marked point commutes through every
event by the shared-circle identities, so the homotopies also descend
and are filtered. This proves invariance for moves relative to the
boundary, which suffice for presenting a local knot as a small insertion.
No invariance under an arbitrary change of boundary parameterization
is needed.

## Incompressible four-punctured sphere

Write $C$ for the sphere and $S$ for a minimizing decomposing sphere.
Any intersection curve has the same parity of punctures on a disk of
either sphere, by intersection with the knot modulo two. A curve
innermost among those bounding an empty disk on $C$ gives a disk $D$
with interior disjoint from $S$. The corresponding empty disk $B$ on
$S$ need not be innermost. The sphere $D\cup B$ misses the connected
knot, which lies on the side containing the rest of $S$ because that
rest meets the knot. Pushing across the opposite ball removes the
curve and any intersections on $B$, preserving the decomposition.
With such curves eliminated, an innermost empty disk on $S$ would
compress $C$.

Thus every remaining circle separates the two punctures on $S$ and
cuts off a once-punctured disk on $C$. Take one such disk with interior
disjoint from $S$. It separates a summand ball $A$ into balls carrying
arcs $A_1,A_2$. Their closures have connected sum the closure of $A$,
so at least one, say $A_1$, is nontrivial. The complementary factor
$A_2\# B'$ remains nontrivial because $B'$ was the other nontrivial
factor. This uses [genus additivity and prime decomposition](https://stanford.edu/~sfh/knot.pdf#page=15).
Round the new sphere toward the retained $A_1$ ball along the common
boundary circle and push its disk off $C$ into that ball. The new
intersection count is bounded by the count on the retained open disk
of $S$, hence strictly smaller. The decomposition may change, as
allowed by the minimization.

Once $S$ misses $C$, replace the knotted arc on the side away from $C$
by a trivial arc. Any compression after replacement avoids a sufficiently
small subarc ball there. Reinsertion inside that ball recovers the
original pair up to isotopy fixing $C$, contradicting incompressibility.
This permits induction. For the unknot a transverse spanning disk with
minimal circular intersections has no such circles by empty-disk
surgery on $C$ followed by the innermost compression argument on the
spanning disk. The two remaining arcs have an outermost disk. The
frontier in its ball of a small neighborhood of this disk cuts off
exactly the two endpoints of the boundary-parallel strand and misses
both strands, a compression.

Hence there is a residual prime $Q$. For $K=J^{\# n}$ with $J$
nontrivial, the exposed complex on each page $r\ge1$ factors by a
space in filtration zero of dimension $h(J)^n/h(Q)$, by prime
uniqueness and the insertion result. This dimension is divisible by
$h(J)^{n-1}$. The same divisibility holds for each filtration layer
after forgetting the two usual gradings, and for the rank of $T$.
The residual cut can vary. The argument does not give a bound on the
size of its pages.

## Standard diagrams and tests

Deleting $n-s$ unvisited copies costs exactly $h^{n-s}$ on every
homology page. The remaining chain dimension is $L^s$ and its terminal
dimension is $h^s$, including $s=0$. This gives the uniform logarithmic
error at most $|P|\log(L/h)/n$ and the four-point survival fraction at
least $(h/L)^4$. When a joining point is available, marking it gives
the tensor filtration in every smoothing. Over a field the page maps
for the tensor product obey the Leibniz rule, giving the asserted
product by induction. Adding a joining point while retaining the old
mark shifts the identity by at most one in each direction. The two
homogeneous lifts compose to $u^2$, so the number of bars of length
at least $r+2$ on one side is at most the number of length at least
$r$ on the other. The free ranks agree, giving both page inequalities.

I reran `python3 -IB jones-moment-06/strategy_check.py` from the
workspace root. It passed all 5,264 subsets with 25,536 mark choices
and counted 910 drop-two pairs once per subset. I also rebuilt the
two-trefoil cube independently and computed ranks of maps between
filtered subcomplexes. To reproduce, number crossing ports clockwise
from northwest, starting at zero. Join the pairs
$(11,12),(10,1),(3,4),(2,5),(7,8),(6,9),(23,0),(22,13),(15,16),
(14,17),(19,20),(18,21)$. At each crossing pair local ports $01,23$
at bit zero and $03,12$ at bit one. Mark port 1 and expose ports
$1,13$, then also 0. For each increasing bit change keep labels on
unchanged circles, and increase the number of $X$ labels by one on a
split, zero on a merge, omitting outputs marked $X$. There are 225
reduced generators.

Let $D_i$ be the differential restricted to $F_i$, and $p_i$ projection
to the levels above $i$. For $i\le j$ the induced homology image rank is
$$
 b_{ij}=\dim F_i-\operatorname{rank}D_i-\operatorname{rank}D_j
             +\operatorname{rank}(p_iD_j),
$$
by subtracting the dimension of $F_i\cap\operatorname{im}D_j$ from
the cycles at level $i$. The rows below list the upper triangle of
$b$ from the lowest occupied level upward.

| Exposed ports | Rows of image ranks | Pairs of drops 1 and 2 | First three pages |
|---|---|---|---|
| $1,13$ | $(6,1,0)$, $(5,4)$, $(9)$ | $5,1$ | $21,11,9$ |
| $1,13,0$ | $(1,0,0,0,0)$, $(5,0,0,0)$, $(6,4,4)$, $(8,8)$, $(9)$ | $8,0$ | $25,9,9$ |

The multiplicity born at $i$ and killed at $j>i$ is
$b_{i,j-1}-b_{i-1,j-1}-b_{ij}+b_{i-1,j}$. Thus the unaugmented disk
cut has exactly one last pair. Opposite edges of the chosen bigons
lie on the common face after gluing, so a thin neighborhood of a
connecting path there realizes the two effective points by four ends.

## Scope of the result

The checked advance is a restriction on how gluing can cancel
multiplicity. It leaves compressible cuts on arbitrary drawings and
the size of prime factors uncontrolled. Nothing here gives a Jones-based
upper bound on $h$ or rules out a nontrivial prime unit. The requested
uniform sublinear bound, finiteness of oriented prime exceptions and
global detection remain open in this argument.
