# Independent review of disk cuts and multiplicities

I reviewed [the proposed proof](geometric.md) and the open-complex, cut and
pair-splitting arguments of [cuts, §§1–6](../jones-moment-04/cuts.tex)
against [the target](target.md), starting from the supplied notes at the
sibling revision `1cef0bf`. I saw the proposed proof before reconstructing it.
The mathematical checks below use the cube formulas directly. Finite tests
reuse the project's saddle implementation, so they are separate checks of
the gluing and rank arguments only.

**Verdict.** Propositions 1 and 2, (4), and the arbitrary-disk extension
are valid over $\mathbb F_2$. The claim for many groups admits an improvement
to *every* threshold $t\ge0$, with a potentially smaller cost. I give the
proof below. The filtration also extends to many groups cut out of one
classical diagram. I find no missing hypothesis for the stated disk results.
The extensions here are my arguments, subject to further review.

These are upper estimates for actual torsion counts. No estimate here
controls $\log h(K)$ by $o(c(K))$ uniformly for all oriented classical
knots in $S^3$ with $V_K=1$, or by $C\sqrt N\log(2+N)$ through cost $N$.
The exact Jones condition enters at the signed interval sum only.

## Integral and graded ingredients

Take $R=\mathbb F_2[u]$, $H=u^2$, $\deg u=-1$ in full quantum degree.
A circle has basis $1,X$ of degrees $1,-1$, an open arc has scalar
generator of degree zero, and a cube edge gains one in the state shift.
After localization the two vectors $v_0=u+X/u$ and $v_1=X/u$ have
degree zero. They multiply diagonally with coefficient $u$, and
$\Delta(v_i)=u v_i\otimes v_i$. In either direction the conversion
requires at most one factor $u^{-1}$ per converted circle. Evaluating
a circle at $iH$ sends $v_j$ to $u[i=j]$, and the split creates
$X+(1-i)H=u v_i$. These formulas work for the reverse saddle too.
They include the quotient by the marked dot. Thus all comparisons made
in this basis descend after clearing the stated denominators, since the
chain groups are free.

A localized coloring has an invertible cube direction for each monochrome
crossing. The surviving colorings have opposite ports of different colors at
every crossing, with just one smoothing there. A knot cut at a mark has
one such coloring, fixed by starting with zero and toggling on each of the
$2N$ passages. Further cuts with these prescribed colors leave no unpinned
closed strand, so each factor again has free rank one. This also handles
crossingless strands. All torsion is $u$-primary.

In a homogeneous basis each nonzero scalar entry is a monomial.
Choosing a least-power entry permits homogeneous row and column clearing.
The adjacent differentials have zero components on that pair by
$d^2=0$ and injectivity of the monomial. Iterating proves the required
graded splitting, also over $\mathbb F_2[H]$ before extension. Thus a
positive $H$-bar of length $a$ becomes a $u$-bar of length $2a$ and
contributes two distinct mod-$H$ generators in degrees $(i,2j)$ and
$(i+1,2j+2a)$. The tensor of bars $u^x,u^y$ splits as two bars of
length $\min(x,y)$ by clearing the smaller monomial in the two-generator
Koszul complex. Hence $r_t$ multiplies, including at zero. The
square-root estimate of *cuts* is unnecessary for these deductions.
Its displayed induction uses $6\sqrt2+48\sqrt{2/3}<48$, conditional
on the cited separator size, and bounds only maximum length.

## Sector comparison, including all thresholds for several groups

Open the marked edge first, keeping two zero pins. Partition the crossings
into groups and cut the $m$ additional edges joining different groups.
One may insert degree-two subdivisions to keep pieces with no crossings.
For a disk with $2k$ intersections the mark is one intersection, so
$m=2k-1$. Denote the original marked complex by $C$, the tensor product
for the distinguished cut colors $\alpha_*$ by $D_*$, and orient the
multigraph of groups by the knot traversal on the $m$ edges.

**Strengthening.** Let $S$ be any set of edges whose removal leaves
no directed cycle, and $b=|S|$. There are maps of quantum degree $-b$
in each direction between $C$ and $D_*$ whose composites are homotopic
to $H^b$ on both sides. In particular
\[
 r_{t+2b}(C)\le r_t(D_*),\qquad
 r_{t+2b}(D_*)\le r_t(C) \quad(t\ge0).
\]
A vertex ordering and its reverse give such a set with $b\le\lfloor
m/2\rfloor$ by taking the cheaper set of backward edges. This last
comparison assumes no cut loops. Any loops cut deliberately must be
included separately. The disk bound follows with $b=k-1$.

**Proof.** Checkerboard shade the whole projection and orient each segment
with black on its left. Around a crossing these arrows alternate in and
out. Either smoothing therefore gives consistently directed paths. Reversing
the arrows of color one in the distinguished coloring gives precisely the
knot orientation, up to overall reversal. Indeed opposite ports initially
point both in or both out and their distinguished colors differ.

For any cut colors $\beta$ occurring in a colored smoothing, the edges
of color one in the checkerboard orientation balance at each group, since
each through path has equal colors at its ends. Retain fixed old pins in
these balances. Subtract the balances for $\alpha_*$ from those for
$\beta$. The disagreeing edges form a balanced directed subgraph of the
knot-oriented graph. The contributions of old pins cancel. A nonempty
balanced directed graph contains a directed cycle. Consequently agreement
on $S$ forces $\beta=\alpha_*$.

In any smoothing compatible with $\alpha_*$, each old unmarked circle
that opens gives a directed closed walk of cut edges. Indeed all cut
colors on it coincide, so the reorientation either reverses all these
edges or none. Distinct opened circles have disjoint such edge sets.
Each uses an edge of $S$. Thus the localized identification restricted
to this sector and its inverse need at most $b$ denominators. On
incompatible states the restricted maps are zero. After multiplying
each by $u^b$, obtain integral maps $f:C\to D_*$ and $g:D_*\to C$
with $fg=H^b$. On $C$ one has the literal identity
\[
 gf=\prod_{e\in S}
 \begin{cases}X_e&\alpha_*(e)=1,\\ H+X_e&\alpha_*(e)=0.\end{cases}
\]
Both sides act after localization as $H^b$ times the same sector
projection, by uniqueness on $S$.

For opposite ports $p,p'$ the reverse saddle gives
$X_p+X_{p'}\simeq H$. In the colored basis its anticommutator with the
forward edge is $H$ on a monochrome crossing and zero otherwise, just
as $H+X_p+X_{p'}$ acts. Terms from other crossings cancel in pairs.
The integral check above allows descent even at marked arcs. Transport
from the mark gives $X_e\simeq\alpha_*(e)H$. Each factor in the product
is homotopic to $H$, proving the assertion. The same proof can start
on cut pieces with consistent fixed pins on every original strand.

For the disk specifically, equation (2) in the proposal independently
checks out. Each noncrossing pair joins endpoints of opposite parity,
so $\alpha_j\mathbin{\mathrm{xor}}[j\text{ odd}]$ has one one per
pair and its first entry is one. Thus the $k-1$ additional one positions
isolate the sector, giving exactly the claimed product for any feasible
$\alpha$. A sector different from $\alpha_*$ fails at least one selector.

For the rank step, $u^{t+2b}T_C=g(f(u^tT_C))$, where the maps now act
on homology and $T$ denotes torsion. This is a quotient of a submodule
of $u^t T_D$. Over a PID a submodule of an $s$-generated module needs
at most $s$ generators, by lifting to a free module of rank $s$. For
$u$-primary torsion the requisite number is exactly the number of bars
longer than $t$. Interchange the roles for the reverse inequality.
Equivalently, padding sorted length lists by zeros gives
$|2a_s-d_s|\le2b$. On the free quotients the two maps multiply by
monomials with exponents adding to $2b$, so the two free quantum
degrees differ by at most $b$.

## Four points and more general gluings

A useful topological check works even when groups have several boundary
curves. Complete a proposed local smoothing by smoothing all other
crossings and restoring the cuts, including the mark. A path outside
the chosen crossing disk joining opposite ports would separate the
other two in its complementary disk in $S^2$. They must also be joined
there, which is impossible. Thus this exceptional open saddle from the
general table of *cuts* never occurs for these pieces. A change involving
two through arcs switches their endpoint pairing. The remaining cases
are the internal saddle and the split or merge of one internal circle
with a through arc.

Use the all-zero local complexes and filter the ordinary reduced cube
by the sum of the label degrees on unmarked circles that run across
the cuts. The differential never increases this sum. On an internal
merge into a boundary circle the unchanged-label term is evaluation at
zero. On a split it creates the internal $X$. Terms changing the boundary
label go from $1$ to $X$ and lower filtration by two. Both formulas
hold on the marked circle after discarding terms with marked $X$.
Internal saddles leave filtration unchanged. A two-arc switch has
filtration drop one by the reduced multiplication or comultiplication.
Those operations are determined by the changed pairings and the other
pairings in the gluing.

The filtration-preserving part thus gives the tensor differential of
the local constant terms for each fixed matching tuple. The first page
is precisely the space $Z$ in the proposal, with one copy of the
two-dimensional label space per unmarked boundary cycle. The next
differential is the local coefficient of $u$, accompanied by that
boundary merge or split. This statement holds on matching blocks
because the constant differential preserves each matching. It proves
$d_Z^2=0$ and the bidegree-wise bound by $H(Z,d_Z)$, even with more
than two groups if $Z$ uses all their matchings and the mark is among
the cuts. Higher differentials may lower the ranks further.

For four points the only filtration levels are $1,0,-1$. Matched
states have two boundary circles and yield the top and bottom copies
of $M$. Unmatched states have just the marked circle and give $W$.
After constant homology the top-to-middle map is $S_M$ (merge with
the marked circle), the middle-to-bottom map is $S_W$ (split off
$X$). The local first maps square to zero on constant homology by
the coefficients of $u,u^2$ in the local square-zero equation.
Consequently the next page is exactly $E^+\oplus E^0\oplus E^-$
as stated. Its last possible differential has source $E^+$ and
target $E^-$, of bidegree $(1,0)$. Taking homology and splitting
the final filtration over the field yields the asserted bigraded
vector space, without a canonical splitting. Finally
\[
 \dim E=2\dim M+\dim W-2\operatorname{rank}S
 =\dim M+r_1(L_1)r_1(L_2).
\]
The last equality follows from Künneth on the two local first maps,
which cancel precisely length-one $u$-bars. This verifies (3), including
the subtraction of twice the last rank.

## Exact unity and the residual obstruction

Use the half-quantum variable $z$. The sign of the free class is
positive, already by evaluating at $z=1$. For $b\ge1$, sum the signed
intervals $(-1)^i z^j(1+\cdots+z^{a-1})$ over bars of $H$-length
$a\le b$, obtaining $U$. The full identity $V_K=1$ gives
$\|U\|_1\le |j_0|+\sum_{a>b}a$ after moving the other intervals and
dividing the Euler polynomial by $1-z$. This holds for negative $j_0$
as well. At each covered position $j$ the contributing sources lie in
$[j-b+1,j]$ and the targets in $[j+1,j+b]$. Distinct bars use distinct
generators, and each actual bidegree rank is bounded by the corresponding
entry of $E$. The smaller of the two parity counts is therefore at most
the stated parity minimum. Summing counts interval lengths, which
dominate the count of short bars. Hence
\[
 (h-1)/2\le 2P_E+|j_0|+\sum_{a>b}(1+a)
 \le 2P_E+\left\lfloor (|s_*|+b)/2\right\rfloor
   +\sum_{d_s\ge2}(1+b+\lfloor d_s/2\rfloor).
\]
Indeed each long bar requires a distinct $d_s\ge2$ by the sorted
comparison. With $b=1$ this is (4). For the more general gluing above
one can use any positive feedback-set cost in the same windows. With
cost zero the tensor product already gives the exact rank.

The missing estimate is simultaneous control of the parity overlap
and the local bar counts. Even a two-end sum cut reproduces rank
multiplicativity exactly. A bound on individual lengths does not bound
the number of bars. The review therefore supplies no uniform growth
bound or detection conclusion.

## Finite cross-checks

* Reproduced `python3 -IB jones-moment-05/geometric_check.py` (123 knot
  gluings, 93 units, 110 first-page improvements, 44 further drops,
  13 zero bounds on units) and `python3 -IB jones-moment-04/check_cuts.py`
  (194 cubes and 178 cuts in each of the two characteristics).
* For an extra comparison of the many-group claim I used the closed
  braids $(2;111),(3;1,-2,1,-2),(2;11111),(3;1,-2,1,-2,-2,-2)$
  and $(4;1,-2,3,1,-2)$, where the first number is width and repeated
  ones are successive positive crossings. Mark the first edge from
  `check_cuts.braid`, traverse from its first port, and enumerate all
  nontrivial set partitions of crossings. Minimize backward edges over
  all orders of each partition. For every smoothing and labeling of
  its unmarked circles, I checked balance of disagreements and uniqueness
  on those backward edges. On compatible smoothings I checked the
  opened-circle count. I compared Smith lists and free degrees of the
  marked cube before and after pinning all intergroup edges by the
  traversal colors. All 322 partitions passed, with 54,870 colored
  smoothing occurrences and 183 strict savings over $\lfloor m/2\rfloor$.
* For the $Z$ extension I closed concatenations of each ordered pair
  from the width-three list $(1,2),(1,-2),(2,1),(-2,1),(1,-2,1),
  (2,1,2),(2,-1,2)$ and separately from the width-four list
  $(1,2,3),(-1,2,-3),(3,-2,1)$. Use the first closure edge as mark
  and cut all closure and concatenation edges. I canceled local
  constant entries, assembled the first maps with the boundary
  merge/split rule and checked the square and bidegrees. Independently
  I weighted the ordinary closed cube entries by a formal variable
  to the power of their filtration drop and canceled powers zero and
  one. The two resulting bigraded rank tables agreed in all 49
  six-end and nine eight-end cases, including links. Every case had
  a nonzero first map, and 16 six-end cases dropped further in actual
  reduced homology. These extra checks were run in memory.
