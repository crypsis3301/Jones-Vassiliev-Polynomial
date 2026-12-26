# Referee check of the simultaneous determinant obstruction

I checked the proposed construction for [Experiment 12](target.md), based on
9886e08473f894aaa4a4941c458e15037a510631 and Notes 08–11. I had the
author's proof outline and scripts, [adverse.md](adverse.md) and the braid
identities in [joint.md](joint.md) before reconstructing the proof. This
review concerns the construction and numerical certificates.

**Verdict.** The construction works with the constant cases in the
integer search handled as below. For every determinant-one knot diagram
with at least one crossing, one fixed crossing pattern, positioned to
respect the checkerboard and mirrored according to the original sign,
protects both smoothings at every crossing and all shorter replacements
in every two-crossing projection-edge disk. All these outputs have
determinant different from one. The pattern has 141,376,284 crossings.
There is also a version depending on the diagram for arbitrary knot
determinant \(D\), avoiding both \(1\) and \(D\). All the inserted
patterns are crossing tangles relative to the four ends. A prime reduced
projection stays prime and reduced. The statement about primeness needs
the hypothesis on the starting diagram or a prior choice of such a
presentation.

## The five and twelve tests

At \(A=e^{\pi i/4}\), only bracket states with one circle survive. In a
connected plane diagram a shaded spanning subgraph thickens to a plane
surface with boundary count equal to its component count plus its cycle
rank. Thus the surviving subgraphs are trees. All have the same size,
and changing an included positive edge to a negative one changes its
relative weight by a sign. Up to one common unit phase the answer is
the signed spanning tree sum. This argument also applies after
reconnections by counting the compatible trees of the exterior.

The three shaded intervals of an edge disk give the five noncrossing
partitions of three objects. Let \(L\) be the original signed reduced
Laplacian, \(e,f\) the two incidence columns pointing out from the
common region along that edge, and \(s,t\) their signs. Write
\(a,b,c\) for the entries of their symmetric inverse pairing and
\(d=ac-b^2\). Normalizing the tree sums by \(\det L\), the polynomial
with variable weights \(x,y\) is

\[
 u+vx+wy+dxy,\qquad
 u=1-sa-tc+st d,\quad v=a-t d,\quad w=c-s d.
\]

These coefficients count no merger, the two one-edge mergers, and
the full merger. The remaining merger uses the incidence \(e-f\).
Its value is \(z=v+w-2b\). Indeed the mixed cofactor on removing
both edges remains \(b\) in the original normalization. To see it,
add \(h(ef^T+fe^T)\) at the same time as removing the edges. The
two-by-two determinant term has factor \(st-h^2\), while the trace
term contributes \(2bh\). This works even for singular deleted
matrices. If two intervals already belong to one exterior region,
the corresponding forced cycle has zero tree coefficient, as required.

With a single crossing between distinct arcs, the disjoint arc cuts off
two consecutive ends. Each of its six positions has two choices of
overpass. The two smoothings are a pair merger and either no merger or
the full merger. Equivalently one inserts a signed tree edge before
or after a pair merger. Hence the twelve numbers, up to sign, are
\(X\pm Y\) for \(X\in\{u,d\}\), \(Y\in\{v,w,z\}\). A self-crossing
on a single strand gives a removable curl, since no other strand with
boundary ends can lie in its loop. Closed strands cannot give a knot.
The determinant of each output is the absolute value of its listed
number times \(D=|\det L|\).

[cb12bracket.py](cb12bracket.py) builds projected arcs from braid
columns and traces the exterior smoothing states directly, keeping
Gaussian integer weights. It compares the sorted five and twelve
absolute bracket values separately to the Laplacian formula on 69
windows of eight diagrams, including parallel edges and repeated
exterior regions. All 1,173 comparisons pass. The input determinants
were \(3,1,1,5,3,5,75,5\). This checks signs and conventions on
instances. The tree argument supplies the general implication.

## Relative topology and signs

For \(W\) the braid check reduces to the conjugate of
\(\sigma_1\sigma_2\sigma_3\sigma_4\) by
\(\sigma_3^{-4}\sigma_1^{-4}\). In the partial trace on strands
3–5 the conjugator on strands 3 and 4 slides through the closing
arcs and cancels. The power of \(\sigma_1\) stays outside the trace.
Three successive right destabilizations leave the conjugate of
\(\sigma_1\) by a power of itself, hence the same crossing.

For the eight-strand box the letter expansion in [joint.md](joint.md)
is a braid relation with a commuting conjugating chain. After undoing
it, the word is \(H^{-1}(\sigma_1\cdots\sigma_6)\sigma_7H\).
The conjugator uses only the six strands closed on the left, so it
cancels through their trace. Successive left destabilizations leave
\(\sigma_7\). The four-strand box closes strands 1 and 4 separately
on their respective sides. Undoing the five-letter braid relations
leaves \(\sigma_2^a\sigma_1\sigma_2^{b-a}\sigma_3\sigma_2^{1-b}\).
Both side curls disappear independently and the middle exponent sums
to one. These are unframed isotopies relative to all four ends.

For the first two boxes one shades odd sectors with sector zero on
the left. The trace identifies the chosen top and bottom sectors.
Splitting them back apart moves exactly the occurrences of that sector
from the last central generator through the end to a new vertex.
This is the backwards scan of [barrier12.py](barrier12.py). In the
four-strand box it is the even sectors that are shaded. The left
and right rails are different vertices, with a new central vertex
at each occurrence of index 2. In all three boxes the open central
generator has positive shaded sign. A crossing of opposite shaded sign
is realized by switching all the crossings. To send a specified corner
to any of the four positions keeping the pair of shaded sectors, one
can reflect horizontally or vertically or both. For a single reflection
also reverse heights to preserve the crossing and its shaded sign.

## Inverse pairing and joins

Use the inverse of the box Laplacian with one pole grounded. The
pole difference has inverse pairing 1 with itself, checked over the
integers. Thus the interior block is invertible by the cofactor
formula, and its Schur complement is 1. For a new edge \(i\) let
\(g_i\) be its pairing with the pole difference and \(F_{ij}\)
its pairing with \(j\) after subtracting \(g_i g_j\). Completing
the square separates the interior fluctuations with inverse pairing
\(F\) from the exterior pole voltage. When a crossing of shaded sign
\(s\) and diagonal \(a\) is replaced, the inverse pairing in the
box is therefore

\[
 sF_{ij}+g_i g_j a.
\]

All untouched exterior pairings are unchanged. Across two distinct
boxes the pairing is the old mixed entry times the two gains, up
to incidence signs. This follows from the same separation since
interior fluctuations from different boxes have zero pairing. The
result also holds when poles coincide in the exterior, by restricting
the separated form to zero pole difference. In the normalized
coordinate \(p=sa\) a descendant has value
\(S_i(F_{ii}+g_i^2p)\), where \(S_i\) is the sign in the unmirrored
box. A global negation of all signs multiplies the inverse pairing
by \(-1\) and preserves the absolute list of tests.

For \(W\) the four terminals are \(35,306,5,309\), with three
internal neighbors each and no internal terminal-terminal arcs.
The two trace arcs between terminals disappear on opening. When an
old terminal \(i\) is replaced, an internal join to an old neighbor
\(j\) now touches a terminal \(\ell\) of the child. Set
\(H_{ij}=F_{ij}+g_i g_j p\). In the positive parent convention the
data at the new join are

\[
 S_i F_{\ell\ell}+g_\ell^2H_{ii},\qquad
 \pm g_\ell H_{ij},\qquad H_{jj},
 \qquad\text{with signs }S_iS_\ell,S_j.
\]

The scripts include both incidence signs. The matrix of the
\(p\)-terms has rank at most one, so all seventeen expressions are
affine. The same holds inside a single box. At the next level the
only replaced terminal is 306 on the continuing outside leg. The
three other terminals remain in place, so the joins already certified
survive. Every final window is thus ordinary inside a box, a join
of this kind, or on an original arc of the presentation just before
the \(W\) insertions.

On the last kind of arc one step at both ends sends \(p\) to
\(9p-26\) at each end, and the mixed entry to \(\pm9b\).
The signs at the two crossings are preserved. At depth \(n\), put
\(x=9^n\). The two normalized diagonals are
\(13/4+x(p-13/4)\), with their respective starting values, and
the mixed entry is \(\pm xb\). At \(x=0\) the seventeen values \(C\)
satisfy \(|16C|\le403\), \(|16C|\ne16\), and each is zero or of
absolute value greater than one. For \(D=1\) all starting entries are
integral. Multiplication by 16 clears denominators and reduction
modulo \(729\) at depth three excludes both signs of one. For general
\(D\), for each of 17 tests, two incidence signs and four targets
\(\pm1,\pm1/D\), the polynomial in \(x\) has degree at most two
and nonzero constant after subtracting the target. Thus at most 272
depths can fail. The choices can be made separately on each arc
because each terminal serves just one such arc and the untouched
exterior data are invariant.

## Numerical verification

The exact inverse checks and braid reduction in
[barrier12.py](barrier12.py) passed. For the version depending on the
diagram the largest absolute intercept of the 13,152 affine tests is
197,595. With \(|p|>197596\) nonconstant tests exceed 1 in absolute
value by integrality of their slopes. Constant tests are integers
different from \(\pm1\). The terminal updates maintain the bound
since every terminal squared gain is at least 9 and its absolute
intercept at most 48. The eight-strand box with \(k=8\) has diagonal
intercept magnitudes from 283,794 to 9,211,866 and squared gains 0 or 1.
Use it for \(|p|>9211866+197596\). For the remaining inputs take
\(k=16\), whose minimum magnitude is 1,384,580,094,744 with the same
gain bound. Both cases give the required strict lower bound.

For the fixed version [cb12roots.py](cb12roots.py) independently
collects integral roots of all affine tests at both targets, including
even the two removed trace arcs. It starts with 131 integers and closes
under inverse images of all four terminal updates until stable, giving
150 integers from \(-711\) to \(6187\) with gaps. Avoiding this set
is sufficient for the internal tests at every depth.

I cross-checked the four-strand inverse data by a path calculation.
Before expansion a middle edge of sign \(x=\pm1\) advances cumulative
resistance from \(h\) to \(h+x\). Its chosen side rail has a pendant
edge of resistance \(-1\) attached at cumulative value \(c=a\) or \(b\).
Write \(\tau=1\) if that attachment occurs earlier, \(-1\) otherwise.
For \(t=h,h+x\) the shorted rail-to-path diagonal is
\(R(t)=\tau(t-c)-1-(t-c)^2\). Indeed the tree path resistance is
\(\tau(t-c)-1\), and shorting the unit total path subtracts the
squared voltage difference. Put \(U=R(h), V=R(h+x)\).
Eliminating the new middle vertex of the five-letter expansion
gives its voltage as the sum of the old endpoint voltages minus
the rail voltage, plus an independent fluctuation of pairing \(x\).
The two old rail differences have mixed pairing
\((U+V-x+1)/2\), since the shorted resistance between them is
\(x-x^2\). This yields the five intercepts
\(U,V+x,2(U+V)+1,U+x,V\), with squared gains
\((h-c)^2,(h+x-c)^2,(2h+x-2c)^2,(h-c)^2,(h+x-c)^2\).
All 437 entries at \((a,b)=(-22,22)\) agree.

For each such crossing the verifier composes its affine map directly
with the candidate child maps in order, first the identity, then
\(k=5,6,7\). An image \(A+B\mathbb Z\) avoids a forbidden integer
if the difference is indivisible by \(B\) when \(B\ne0\), or if
the integer differs from \(A\) when \(B=0\). The latter check is
essential. Both pendant edges give constant 1, a forbidden value.
An early exploratory search using a false-valued sentinel for a
constant hit conflated it with empty preimage. The direct verifier
treats the cases separately. It gives respectively 326, 88, 20, 3
choices, hence \(326+88\cdot291+20\cdot347+3\cdot403=34083\)
crossings. Each takes \(320+12\cdot319=4148\) crossings in the
last stage. All arithmetic checks can be reproduced here with
`python3 -IB cb12roots.py`, `python3 -IB cb12bracket.py` and
`python3 -IB barrier12.py`.

## Primeness and the target

The cyclic index transitions in each braid trace certify at least
four edges in every nontrivial projection cut by the column argument
in [adverse.md](adverse.md). Capping all four open stubs at a new
vertex also has this property. Each separated trace pair contributes
at least one cut edge after capping, and a cut isolating the new
vertex has four. When splicing two such graphs by removing the
designated vertices, if one open side is monochrome in a cut,
cap the other with that color. If both sides are mixed, each has
at least two internal cut edges since capping by a majority color
of its stubs adds at most two. This proves preservation of prime
reduced projections. Any knot has unboundedly many suitable starting
diagrams by taking a braid closure on at least three strands and
appending repeated braid-relation identity words on each adjacent
pair of generator indices.

These diagrams can be simplified by undoing the relative crossing
isotopies. They test the existence of shorter local unit fillings on
arbitrary presentations. They give no descent on a minimum diagram,
no example of a nontrivial Jones unit, and no bound on prime units.
