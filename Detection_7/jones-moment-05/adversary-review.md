# Independent review of cut multiplicities and the feedback-arc bound

I reviewed [adversary.md](adversary.md) and the feedback-arc argument of
[geometric-review.md](geometric-review.md) against [target.md](target.md),
using [cuts §§1–4](../jones-moment-04/cuts.tex) and the supplied local notes
based on sibling revision `1cef0bf`. I read the proposed proofs before
reconstructing them. **All four claims pass.** The four-point lower bound is
an equality, and the balanced family has an explicit balanced split where
the distinguished sector alone has rank one. I give both deductions below.

The target is uniform $\log h(K)=o(c(K))$ for oriented classical knots in
$S^3$ with $V_K=1$, where $h$ is reduced mod-two Khovanov rank and $c$
is minimum crossing number. Both families consist of unknots, so all
unit tests hold and $h=1$, $c=0$. They obstruct estimates on intermediate
data in presentations with many crossings. Neither the sublinear target
nor the proposed $C\sqrt N\log(2+N)$ bound through minimum cost $N$ is
decided here.

## The first-page estimate

Use $R=\mathbb F_2[u]$, $H=u^2$. Open the mark with two pins of color
zero. Cut intergroup edges and let $D$ sum all matching color sectors.
Let $k$ count previously unmarked circles opened in a smoothing and
$b\ge\max k$. Each such circle must leave and return to a group, so
$\lfloor m/2\rfloor$ suffices for $m$ additional intergroup cuts.
Localization leaves exactly one free class, since the mark determines
all colors by toggling at each visit to a crossing. All other compatible
colored cubes have an invertible direction over $R[u^{-1}]$. Thus the
torsion is $u$-primary. In particular $e=\dim H(D/uD)$ is one plus
twice the number of positive bars.

A useful planarity check for arbitrary groups is to restore every cut,
close the mark and resolve all other crossings. An outside connection of
opposite ports would leave the remaining opposite ports to be connected
in the same complementary disk, impossible. Consequently a local saddle
at two through arcs changes the pairing and merges or splits exposed
components in the parent. There is no exceptional one-arc switch here.

Filter the reduced $H=0$ parent by the sum of $+1,-1$ label degrees on
these $k$ circles. Its degree-preserving differential uses the ordinary
internal saddles, evaluation at zero for an internal circle merging
into a boundary arc, and insertion of $X$ for the reverse. The other
terms of the latter operations change $1$ to $X$ and drop degree by two,
or vanish at the mark. Boundary merges and splits drop degree by one.
Thus at fixed matching tuple $p$ the first page consists of the tensor
of the local all-zero mod-$u$ homologies in those matchings, say $V_p$,
with $2^{k(p)}$ copies. This equals the number of compatible colorings
since the marked path is fixed. The mod-$u$ maps in each compatible
copy are identical. It follows that
$$
 e=\sum_p 2^{k(p)}\dim V_p\le 2^b\prod_T r(T),\qquad
 h\le e-2r,
$$
where $r$ is the rank of the boundary differential on this page.

For its merge blocks $M_k$ take all-$1$ sources and targets at $k,k-1$.
For split blocks $S_k$ take all-$X$ sources and targets at $k,k+1$.
The singleton at zero is used once as a row and once as a column.
On the selected submatrix no cross terms occur. An all-$X$ merge
vanishes, and a split from all-$1$ with $k>0$ gives mixed labels,
including when it splits the marked component. Hence the sum of these
block ranks is at most $r$.

On $H(D/uD)$ the coefficient of $u$ induces the first Bockstein.
Its rank $a_1$ counts length-one bars by elementary splitting.
Each fixed-color merge is a row restriction of $M_k$ after padding
incompatible columns with zeros. Indeed target compatibility imposes
equality on the merged components and implies source compatibility.
This holds also on homology as the constant complexes split by pairing.
Choose independent columns spanning $M_k$ from bases of individual
$V_p$. Each chosen column can contribute to at most $2^k$ such restrictions.
Dually each spanning row for $S_k$ can contribute to at most $2^{k+1}$.
Subadditivity gives $a_1\le 2^b r$, proving
$$
 h\le e-2\lceil a_1/2^b\rceil.
$$
For $b\le1$ every switch involves the mark and forces every cut color
zero. The only nonzero boundary blocks possible are $M_1,S_0$, also
the two Bockstein blocks, so $r=a_1$. In particular $(h-1)/2$ is then
bounded by the number of $u$-bars of $D$ of length at least two.
The three-singleton trefoil test gives $(b,h,e,r,a_1)=(2,3,15,6,7)$
and excludes that strengthening in general.

## Four points give exact multiplicities

Use the capped braid $B^nB^{-n}$, $B=xy^{-1}$, in the proposal. Cancellation
leaves the two different end caps connected by the straight braid and
exterior wire, hence the unknot. With the exterior wire marked, $b=1$.
The localized gluing maps clear with one factor of $u$ each way, so
$u^2$ kills all torsion of $D$ by factoring through the torsion-free
parent homology. This uses the full sum of color sectors.

For the all-zero children, in cap order $12,23$ the mod-$u$ ranks are
$$
 (F_{2n-1},F_{2n}),\qquad (F_{2n},F_{2n+1}).
$$
Here is my check of the matching computation. The graded Euler sum at
$q=i$ kills interior loops and gives, up to phase, each matching's
relative bracket coefficient at $A=\exp(i\pi/4)$. Each modulus is at
most the corresponding homology dimension. With $e_1=iE_{12}$,
$e_2=-iE_{21}$ the braid acts projectively by
$G=\left(\begin{smallmatrix}2&1\\1&1\end{smallmatrix}\right)$.
The top cap row $(0,1)G^n$ and bottom cap column $G^{-n}(0,1)^t$
give these numbers after taking absolute coordinates in the respective
cap bases. The row basis is $(0,1),(-i,0)$ and the column basis is
$(i,0)^t,(0,1)^t$.

Conversely, growing from the cap at a crossing of index $i$, the
through resolution preserves the open complex, and the turnback adds
only the old reduced $i$-closure in matching $i$. Closing at $i$ removes
a curl, and closing at the other index $j$ has the two old closures as
resolutions. Thus open upper bounds $f_i,f_j$ and closure upper bounds
$f_j,f_i$ update by $f_i\gets f_i+f_j$. An initial curl on the top
cap preserves open ranks, since evaluation or insertion has rank one
between dimensions one and two. At the first opposite-index crossing
both closures are unknots after removing that curl and both open ranks
are at most one by resolution. This starts the recurrence at $(1,1)$
after two top crossings or one bottom crossing. Alternation proves the
matching upper bounds.

**Exactness.** Let $(a,b')$ and $(c,d)$ count the two matching summands
in the homology of the respective all-zero first Bocksteins. Each
Bockstein switches matchings, eliminating equally many generators on
each side. Thus
$$
 b'-a=F_{2n-2},\qquad d-c=F_{2n-1}.
$$
On the parent's first page a matched pair gives two copies in filtration
degrees $+1,-1$, an unmatched pair one copy in degree zero. The two
arrows between adjacent levels are the matched-to-unmatched and
unmatched-to-matched blocks of the tensor Bockstein, by the marked
merge and split formulas. Consequently the middle homology has dimension
$ad+b'c$ by Künneth with the matching parity. The only later possible
arrow goes from $+1$ to $-1$. In fact any marked four-point knot cut
with the matchings ordered consistently on both sides satisfies
$$
 h\ge ad+b'c
 =\frac{r_1(L)r_1(R')-\delta_L\delta_{R'}}2
 \ge\max(0,-\delta_L\delta_{R'}),
$$
where $L,R'$ are the two all-zero children, $r_1$ is first Bockstein
homology dimension, and $\delta$ is the second minus the first matching
rank before taking that Bockstein. The last inequality follows from
$r_1\ge|\delta|$. Here $h=1$, so $ad+b'c\le1$. For $n\ge3$ both
$b',d$ exceed one, forcing $a=c=0$.

The all-zero sector therefore has first Bockstein homology of dimension
$F_{2n-2}F_{2n-1}$. For $3\mid n$, each braid block has trivial strand
permutation and each strand changes position an even number of times.
The toggle coloring is all zero at the junction and agrees with both
caps, so this sector contains the unique free class. Its number of
length-two bars is **exactly**
$$
 \frac{F_{2n-2}F_{2n-1}-1}{2}.
$$
Across all sectors the corresponding number for $n\ge3$ is
$$
 \frac{F_{4n}+F_{2n-2}F_{2n-1}-1}{2}.
$$
Indeed each matched pair allows just one additional coloring. Its
Bockstein vanishes since the two boundary components have different
colors. These extra dimensions sum to
$F_{2n}(F_{2n-1}+F_{2n+1})=F_{4n}$.

## Every small balanced cut in the second family

For $P,Q$ of the proposal the braid relation gives $yP=yQ=x^2$.
The indicated closure reduces to that of $xy^{-1}$, an unknot.
Cyclically alternating indices yield one edge to each vertex at cyclic
distance one or two. For a nontrivial vertex cut the distance-one
transition count is positive even. If it is two and neither side is a
singleton there are four more transitions at distance two. If it is
four, zero distance-two transitions would force a parity partition and
hence $N$ transitions. Thus a four-point disk with one through $N-2$
crossings must isolate one crossing. Its four attaching arcs have the
diagonal pairing and cannot be made crossingless.

With each group of size at most $2N/3$ and $m=o(N)$ intergroup edges,
every group omits two consecutive vertices for large $N$. Otherwise
its at least $N/3$ omissions would supply linearly many transitions.
The induced components are intervals with isolated holes, separated
by gaps of length at least two. The total component count and total
hole count are $O(m)$ by charging adjacent transitions. Opening a
mark on an intergroup edge can change the count of edges by one, which
does not affect this estimate. A gap of two crosses both generator
indices, so an interval even across the braid closure can be opened as
a rectangular three-braid without cutting an internal edge.

The all-zero rank factors over these components, retaining any extra
internal mark cut. Restore that cut and fill $s$ holes with arbitrary
signs. At loop value zero each matching term of the component gives
at most $2^s$ terms of the completed braid, each zero or a unit phase
times a planar matching. The five planar matching matrices have
operator norm one. The preceding Euler argument bounds the sum of
absolute component coefficients by the component rank. Hence the latter
is at least $2^{-s}$ times the completed operator norm and always
positive by invertibility.

Discard the group containing the first negative-block crossing.
For all remaining intervals containing it, it is a hole, so changing
its sign inserts $U=X^2$ before the negative stretch. Here $X$ is the
matrix of $x$. Pad to whole blocks with bounded costs at the ends,
using the original prefix if the interval begins after that junction.
A stretch of length $L$ then contains at least $L/6-O(1)$ powers in
absolute value of $M=\left(\begin{smallmatrix}1&2\\1&3\end{smallmatrix}\right)$,
as the block lengths alternate five and seven. No junction can repeat
since each interval has length at most $2N/3+O(m)$. End factors $G,U$
can be removed at bounded cost.

For $\lambda=2+\sqrt3$ the eigenlines of $M$ are spanned by
$(2,1\pm\sqrt3)^t$. Neither $U$ nor $G$ preserves either line, since
each is rational and fails to commute with $M$. Project onto the leading
lines at the two ends of the product. With one transition the projected
coefficient after division by the full growth factor is nonzero. With
two transitions the intervening stretch has exponent $\pm2n$, so the
same coefficient is a nonzero composition of maps of lines plus
$O(\lambda^{-4n})$. This proves a uniform lower bound of
$c_0\lambda^{L/6}$ for completed norms, also valid for one stretch by
spectral radius. At least $N/3$ vertices remain. Multiplication now gives
$$
 e\ge\prod_T r(T)\ge\lambda^{N/18}\exp(-O(m)).
$$

To check $\max k\ge2$, at odd vertices smooth along the outer and inner
wires and at even vertices pair the two earlier and the two later edges.
This gives the odd distance-two cycle and triangles centered at odd
vertices. A group containing every odd vertex would have linearly many
transitions at omitted even vertices. At least two triangles cross
groups since all but one form a connected chain covering at least
$N-1$ vertices. Opening the mark loses at most one of these exposed
circles. In particular $e-2\lceil a_1/2^b\rceil\ge 3e/4-2$ here.

**Boundary of the result.** For any mark take a horizontal slice through
it in the cyclic braid and a second slice $N/2$ crossings later. The two
groups are equal, and the six crossing edges at the slices leave five
additional cuts after marking. The distinguished colors by position
are $010$ or $101$ throughout, since crossing two adjacent opposite
colors and flipping both restores the original word. In either child
the first turnback in any resolution with a turnback connects unequal
top colors. Only the all-through resolution survives, with scalar
module $R$. Thus this balanced distinguished sector has rank one and no
torsion, even though the full first page grows exponentially.

## Feedback arcs and all thresholds

The extension in [geometric-review.md](geometric-review.md) works.
Use the knot orientation on intergroup edges and choose a feedback arc
set $S$, of size $b$ in this section. Checkerboard arrows with black
on the left alternate in and out at a crossing, so every smoothing
is directed. Reversing the distinguished color-one edges makes the
arrows consistent along the knot, up to a global reversal. For any
compatible coloring the checkerboard flow on color-one edges balances
at every group, including the fixed pins. Subtracting the analogous
flow for the distinguished coloring cancels the fixed pins and gives a
unit flow on the disagreement set in knot directions. Any nonempty
such flow contains a directed cycle. Thus agreement on $S$ singles out
the distinguished sector $D_*$.

Each opened unmarked circle in a compatible distinguished smoothing
gives a directed closed walk, since it has constant color along its
cut edges. Distinct circles use disjoint edges and each hits $S$, so
at most $b$ denominators occur in either direction. The restricted
localized maps scaled by $u^b$ are integral. Their composite on $D_*$
is $H^b$. On the parent it is the product over $S$ of $X_e$ for
distinguished color one and $H+X_e$ for zero, by the selector property.
The reverse saddle gives $X_p+X_{p'}\simeq H$ at opposite ports, since
its anticommutator with the forward edge is $H$ on monochrome states
and zero otherwise. Other edges cancel in pairs. Transport from the
mark makes each selected factor homotopic to $H$.

For each integer $t\ge0$ this factors $u^{t+2b}T_C$ on parent homology
as a quotient of a submodule of $u^tT_{D_*}$, and conversely after
interchanging sides. The minimal number of generators for these
$u$-primary modules counts bars longer than the corresponding threshold
and cannot increase on taking subquotients over this PID. This proves
both sorted comparisons including threshold zero. Taking the cheaper
backward set in an order and its reverse gives $b\le\lfloor m/2\rfloor$
for cuts solely between distinct groups. Deliberately cut loops have
to be included in $S$.

## Computational checks

I reran `python3 -IB jones-moment-05/adversary.py` from the workspace
root. It passed 80 cuts, 381,936 matrix intervals and the four cap
fixtures. I also computed all sector Smith profiles at $n=3$ in memory
using the existing saddle implementation, pivoting on a least $u$-power
and clearing its row and column until no entries remained. The nonempty
sectors below list each child's free rank and numbers of bars of lengths
one and two. No higher lengths occurred.

| Junction colors | Upper | Lower |
|---|---|---|
| 000 | (1,5,1) | (1,8,2) |
| 011 | (0,0,4) | (1,0,6) |
| 110 | (1,0,2) | (0,0,4) |

These give $e=417$, first Bockstein homology dimension $159$, and
seven length-two bars in the distinguished sector out of 79 total.
The unresolved issue is controlling cancellations in actual parent
homology or exploiting genuine minimum diagrams. The verification
assignment ends at these intermediate bounds.
