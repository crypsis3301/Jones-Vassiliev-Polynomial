# What a cut of a connected power can remove

I use the target in [target.md](target.md), the sibling project at
`1cef0bf04425265b9c0c4023190469d831350e9f`, and
[pairing.tex, §§16–22](../jones-moment-05/pairing.tex). The objective is
to show that every oriented classical knot in the three-sphere with
ordinary Jones polynomial one is the unknot. It suffices that the
logarithm of its reduced mod-two Khovanov rank $h$ be sublinear in
minimum crossing number along connected powers of each fixed unit.

I find an obstruction to gaining an exponent by cutting a power. On the
standard drawing, **every** set of $o(n)$ cut points leaves the same
exponential rate on every homology page, even before applying the last
gluing map. If there is a cut point on a joining arc, arbitrary numbers
of cuts admit an exact product formula. Both claims apply to all knots.
Moreover, on **any drawing** with an incompressible four-point cut,
all but one prime summand can be placed locally in the two
tangles. This leaves compressible cuts and the geometry of an
individual prime as the cases to study.

## Exposure filtration and local knots

Work over $k=\mathbb F_2$ at $H=0$, with $A=k[X]/X^2$. For a drawing
$D$ and a nonempty finite set $P$ of points off the crossings, use the
reduced complex, in the quotient convention, marked at $a\in P$.
In a smoothing call a circle exposed if it meets $P$. Filter by the sum
of the degrees $+1,-1$ of the labels $1,X$ on **unmarked exposed**
circles only. The increasing filtration $F_j$ is spanned by vectors
of degree at most $j$. The differential is filtered. In fact, on
merging two circles the output is exposed exactly when at least one
input was exposed, and the dual description holds on splitting.
The multiplication and comultiplication tables give drops $0,1,2$,
including the reduced maps.

Write $e_r(D,P)$ for the total dimension of page $E_r$, with $E_1$
taken after the degree-preserving differential. For a four-point disk
cut, at most one unmarked circle is exposed, since every exposed
circle meets the disk boundary at least twice. Thus $E_2=E$ of §21,
$d_2=T$ and $e_3=h$.

**Local insertion lemma.** Changing the mark within $P$ gives a
filtered chain isomorphism. Tying a long knot $J$ into any segment
disjoint from $P$, with no new cut points in the insertion, tensors
the filtered complex up to filtered chain homotopy by a vector space
of dimension $h(J)$ in filtration zero. Every $e_r$ for $r\ge1$ and
every corresponding differential rank is multiplied by $h(J)$.
The other two gradings can be kept by using the graded reduced
homology of $J$ as the vector space.

For the proof define $\nu$ on an unreduced smoothing to be the sum of
the derivatives $X\mapsto1,\ 1\mapsto0$ on its circles. It commutes
with the differential. For multiplication this is the Leibniz rule,
and for comultiplication it follows from
$\Delta(1)=1\otimes X+X\otimes1$ and $\Delta(X)=X\otimes X$.
Moreover $\nu^2=0$ and
$\nu X_a+X_a\nu=1$, where $X_a$ acts by the dot at $a$.
The quotient by $X_a$ therefore identifies with $\ker\nu$ by the
section $[z]\mapsto\nu X_a z$. In particular the map to reduction
at $b$ is $[z]_a\mapsto[\nu X_a z]_b$, with inverse interchanging
$a,b$. If they are on the same circle it is the identity in this
smoothing. Otherwise input label $X_b$ transfers to label $X_a$.
For input $1_b$ the leading term has label $1_a$ and each correction
has $X_a$ and one other derivative. The loss of two on the exposed
circle compensates any increase on the differentiated circle. The
same check applies to the inverse.

For insertion write $U(J)$ for the unreduced complex of the closed
local knot with point $p$ on its closing segment and $R(J)=U(J)/X_p U(J)$.
There is an $A$-linear chain isomorphism
$$
 A\otimes_k R(J)\longrightarrow U(J),\qquad
 f\otimes[z]\longmapsto f(X_p)\nu X_p z .
$$
In each smoothing take representatives with label $1_p$. This map
is triangular with identity diagonal. For the drawing $D$ let $q$
be the insertion point, and write $C$ for its reduced complex.
Gluing the local knot gives $C\otimes_A U(J)$ using $X_q$ on $C$.
Indeed in a pair of smoothings the two attaching circles become one,
their labels combined by multiplication, with the marked quotient
imposed if that shared circle contains the mark. The differentials
respect this description by the Frobenius identities.

Consequently $C\otimes_k R(J)$ maps isomorphically to the inserted
complex. In smoothing coordinates the correction to the identity
multiplies the shared circle by $X$ and differentiates an internal
circle of $J$. The latter is never exposed. The correction is
filtered and squares to zero in these coordinates, so the inverse
is filtered too. Contract $R(J)$ to its homology over $k$, in
filtration zero. This proves the lemma.

## All cuts of a standard power

Draw $D^{\# n}$ by tying $n$ disjoint copies of the same long drawing
on a circular strand. Let $L=\dim C_{\rm red}(D)$ denote total chain
dimension, with all gradings summed. This dimension is independent
of mark position. Let $s$ count copies containing a point of $P$
in their interiors. Removing all other insertions gives a cut drawing
$D'$ of the $s$-fold power, with $s=0$ interpreted as the unknot.
By the lemma,
$$
 E_r(D^{\# n},P)\simeq
 \widetilde{Kh}(D)^{\otimes(n-s)}\otimes E_r(D',P),
 \qquad d_r=1\otimes d'_r,\quad r\ge1.
$$
Consequently, simultaneously for all $r\ge1$,
$$
 h^n\ \le\ e_r(D^{\# n},P)
 \ \le\ h^{n-s} L^s,\qquad s\le |P|.
$$
Here $h=h(D)$. The lower bound follows from the limiting page,
and the upper bound uses the product of reduced chain dimensions,
seen by marking a joining arc for the dimension count. These estimates
need no regularity of the cuts. In particular
$$
 \sup_{1\le |P|\le m_n,\ r\ge1}
 \left|\frac{1}{n}\log e_r(D^{\# n},P)-\log h\right|
 \le \frac{m_n}{n}\log(L/h).
$$
For a four-point disk cut the surviving fraction is
$$
 1-\frac{2\operatorname{rank}T}{\dim E}
 =\frac{h^s}{e_2(D',P)}\ \ge\ (h/L)^4 .
$$
For fixed $D$ these fractions lie in a finite set independent of $n$,
since $s\le4$ and $e_2(D',P)$ is an integer at most $L^4$.
If the curve of the original cut runs through a removed disk, $P$
in the smaller drawing simply denotes the surviving points.
No assertion about straightening that curve is needed.

Thus on these drawings no choice of sublinearly many cut points
allows gluing to reduce the exponential rate from any homology page.
A bound on $e_2$ itself along the best such cuts faces exactly the
same exponential rate as the rank problem. A relative estimate on
$T$ is also constrained. On four-point cuts even the best possible
fraction removed stays bounded away from one for fixed $D$.
There is no assertion of a constant uniform over $D$.

## Arbitrarily many cut points

Let $P^+$ add one point on an exterior joining strand, or take $P^+=P$
if there already is one. Close each long copy individually, mark its
closing strand and include there a cut point along with its own interior
cut points, giving $(D_i,P_i)$. Then
$$
 e_r(D^{\# n},P^+) = \prod_i e_r(D_i,P_i)\qquad(r\ge1).
$$
Indeed by mark transport one may mark the joining strand. In every
smoothing the long arcs of the copies form a single marked circle.
All other circles belong to individual copies, with exposure determined
there. The reduced cube is the tensor product with the sum filtration,
including saddles on the shared circle because reducing puts $X=0$
there. The formula follows first on the associated graded and then
by the tensor differential rule and Künneth over a field at every page.

For the original $P$, even when it avoids joining arcs,
$$
 e_{r+2}(D^{\# n},P)\le\prod_i e_r(D_i,P_i),
 \qquad
 \prod_i e_{r+2}(D_i,P_i)\le e_r(D^{\# n},P).
$$
Keep the old mark for both filtrations. At most one additional circle
is exposed, so the identity shifts filtration by at most one in each
direction. For completeness form the free $k[u]$ complex with
differential entry $d_{yx}u^{f(x)-f(y)}$ for filtration degrees $f$.
A map of filtration shift one uses exponent $1+f(x)-f'(y)$.
The two lifted identities compose to $u^2$. Diagonalizing the
filtered differential pairs generators with filtration drops $a\ge0$,
represented over $k[u]$ by $u^a$. This follows by repeatedly pivoting
on a smallest exponent, clearing its row and column homogeneously,
and using $d^2=0$ to split the pair off. Thus $e_r$ is the free
homology rank plus twice the number of torsion exponents at least $r$.
For the torsion modules $M,M'$ the composite gives
$u^{r+1}M$ as a quotient of a submodule of $u^{r-1}M'$, and conversely.
The minimum generator count over the PID gives both inequalities,
as in §18 of the prior paper.

## A difference already at four points

Take the ordinary closures of two positive two-strand braids of
three crossings. On each choose a bigon, remove a segment of one
edge for the sum and keep a point on the other edge. The two bigon
faces join, so a thin disk along a path between the points inside
this face meets the drawing in two short intervals. Its four ends
are equivalent for exposure to the original two points. This disk
gives $(e_1,e_2,e_3)=(21,11,9)$, with $\operatorname{rank}T=1$.
Adding the joining point gives $(25,9,9)$. Thus simply pretending
the common circle is always marked can erase a genuine last map.

[The finite check](strategy_check.py) uses the earlier smoothing and
saddle tables and performs filtration-ordered binary column reduction.
Its output for this example uses edge numbers $1,7$ opposite the
removed edges $0,6$. Run `python3 -IB jones-moment-06/strategy_check.py`
from the workspace root. Across three connected-sum fixtures it
tests 5,264 subsets through six points and 25,536 marked choices,
including 910 pairs of drop two counted once per subset. It tests the
dimension formulas and inequalities. The filtered maps themselves
are proved above.

## An incompressible four-point cut on any drawing

Let $C$ be an embedded two-sphere meeting the knot $K$ transversely
in four points. Assume there is no compressing disk on either side,
meaning a disk disjoint from $K$, interior disjoint from $C$, whose
boundary separates the four points into two pairs. Then one can
obtain $(K,C)$ from $(K_0,C)$, where $K_0$ is prime,
by tying local knots into the two tangles. In particular for
$K=P^{\# n}$ with $P$ prime the complex of the four-point cut from
page one onwards contains $n-1$ tensor factors
$\widetilde{Kh}(P)$ with identity on these factors in the differential.
More generally, for **any** nontrivial $J$ and $K=J^{\# n}$, writing
$P$ for the single residual prime and $T_P$ for its induced cut map,
$$
 \operatorname{rank}T =
 \frac{h(J)^n}{h(P)}\operatorname{rank}T_P,\qquad
 h(J)^{n-1}\mid \operatorname{rank}T .
$$
The same multiplicative and divisibility statements hold for the
dimensions of $E_1,E_2$ and each filtration layer there. Indeed $P$
is among the prime factors of $J$, so $h(P)\mid h(J)$. If the last
map is nonzero, at least $h(J)^{n-1}$ pairs die at the last step.
This conclusion has no hypothesis on the cost or form of the drawing.

Here is a topological proof. If $K$ is composite, choose a decomposing
sphere $S$ exhibiting $K=A\# B$ with both factors nontrivial, transverse
to $C$, disjoint from $K\cap C$,
and minimizing the number of intersection circles among all such $S$.
For any intersection circle, disks it bounds on the two spheres contain
the same parity of punctures, by mod-two linking with $K$.

* An innermost disk of $C$ free of punctures and meeting $S$ only on
  its boundary allows surgery on $S$. The boundary also bounds an
  unpunctured disk on $S$. Replacing that disk by a pushed-off copy
  of the disk of $C$ preserves the decomposition. The two disks
  cobound a ball disjoint from $K$ on the side away from the rest of
  $S$, since the rest contains both punctures and $K$ is connected.
  This reduces the number of circles. Hence no intersection circle
  bounds any unpunctured disk on $C$.
* If one bounded an unpunctured disk on $S$, an innermost such disk
  would now be a compression of $C$, by parity. Hence every circle
  separates the punctures of $S$ and splits those of $C$ as $1+3$.
* If circles remain, choose a once-punctured disk of $C$ bounded by
  one of them and with interior disjoint from $S$. It lies in, say,
  the $A$ ball. Cutting that ball along this disk splits its knotted
  arc into two knotted arcs, so $A=A_1\# A_2$ by capping the new
  arcs on their ball boundaries. At least one $A_i$ is nontrivial.
  Its ball boundary, formed from a disk of $S$ and a copy of the
  cutting disk, gives a decomposing sphere for $A_i$ versus
  $A_{3-i}\# B$. The latter is nontrivial by genus additivity.
  Smoothing and pushing the disk slightly off $C$ removes the
  chosen circle without introducing a new one, a contradiction.

Thus $S$ is disjoint from $C$. The ball of $S$ on the side away
from $C$ contains a local knot in one of the tangles. Replace that
knotted arc by a trivial arc. If a compressing disk for $C$ existed
after this replacement, one could reinsert the local knot in a
small ball on the replacement arc disjoint from the disk, giving a
compression before replacement. Here sliding or shrinking the local
knot along that arc takes place inside the original ball, fixing $C$.
This proves persistence of incompressibility. Induction on the prime
factor count proves the assertion.

For clarity, the unknot cannot be the residual knot. Take a spanning
disk transverse to $C$ minimizing the number of intersection circles.
If a circle bounds an unpunctured disk on $C$, an innermost such
disk is disjoint in its interior from the spanning disk. Intersection
arcs have ends among the four punctures and cannot lie there.
Replacing the corresponding subdisk of the spanning disk and
pushing off decreases the count. Otherwise an innermost circle on
the spanning disk gives a compression of $C$ by parity. Thus only
two intersection arcs remain. An outermost arc cuts off a disk
exhibiting one strand as boundary parallel on that side of $C$,
disjoint from the other strand. A small regular neighborhood of
the disk in this ball meets $C$ in a disk around that arc and
its two endpoints. The rest of the neighborhood boundary is a
compressing disk, a contradiction.

To pass to filtered complexes, use the tangle Reidemeister equivalences
of [Bar–Natan](https://arxiv.org/abs/math/0410495), also cited in
[cuts.tex](../jones-moment-04/cuts.tex). The equivalences and their
homotopies are sums of local cobordisms relative to the strands outside
the move. After gluing, each elementary saddle is filtered by the
same exposure test as above, and births and deaths in the move disk
are on unexposed circles. Dots, if used, never increase exposure.
These maps respect the reduction quotient, since the marked point
lies outside the move. Thus tangle isotopy relative to the boundary
preserves all pages from $E_1$ on, with their differentials. A local
knotted arc in its ball can be drawn as an insertion on a short
segment by shrinking the ball in that tangle. Apply the insertion
lemma and prime uniqueness. For instance for the power of a prime,
$T$ is the tensor of the last map for the residual cut with identity
on the removed factors. The residual cut can itself vary with $n$,
so the finite set of surviving fractions proved for standard drawings
does not follow in this greater generality.

If $C$ is compressible, the compressing disk splits one of the
two tangles into two one-arc balls. After removal of their local
knots this side is a rational tangle, since the two arcs in
their separate balls are boundary parallel. Equivalently it is
a trivial two-string tangle up to a boundary homeomorphism.
The other side can still carry the composite through its closure.
The preceding disjointness proof does not treat that situation.

## Remaining inference

The local insertion lemma is compatible with the entire Jones
identity. Inserting a unit multiplies each ordinary knot filling
polynomial by one and tensors the maps by its homology. The same
holds for ordinary link fillings in connected-sum normalization.
Any universal claim about those maps using only polynomial data
on the exterior needs to control precisely this invisible factor.
No nontrivial unit is constructed here. The obstruction concerns
standard powers and incompressible four-point cuts, with no minimum
drawing hypothesis. The analysis does not give the required upper bound on $h$, an exclusion of any
knot beyond the baseline, or a bound on the number of prime units.
