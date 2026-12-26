# Verification of sparse systems and local presentations

I checked [the candidate](site.md) at SHA-256
`b49fbb2d92ab11663d8cbe80cd50c35db60b161975adf462cee4cf23225ef7e7`.
The baseline is [the Round 23 target](target.md), revision
`9886e08473f894aaa4a4941c458e15037a510631`.
All four manifest digests and the individual TeX digests agree with the
supplied snapshot. I read the candidate and reconstructed the proof from
the local sources before looking at the other Round 23 approaches.
I use the geometric and insertion theorems of Papers I–IV as inputs.
This review checks the new implications and their hypotheses. It does
not independently reprove the external rigidity, branched-cover or
separator theorems.

## Result

The positive implications in [site.md](site.md) hold. Count oriented
nontrivial prime types in the oriented three-sphere by minimum crossing
number. In a chosen minimum diagram with the simultaneous family of
[II, §2](../jones-moment-20/jones-all-genera.tex), let \(s\ge1\) be
the minimum number of nonperipheral directed tethers needed to cover
the cutting edges by their projected walks. Let
\(W(x)=\sum_{k\ge0}d_kx^k\) with \(d_0=1\) and with equivalence of
the entire embedded unordered system under one oriented pair map.
For every \(0<x<1\) and \(\eta>0\) there is \(\delta>0\) such that
for all sufficiently large \(n\), at most \(e^{\eta n}\) prime types
at exactly \(n\) have some such choices with
\(s+\log W(x)\le\delta n\).

For each fixed test list \(S\) in [IV](../jones-moment-22/ordered-products.tex),
write \(\lambda_S=\lim P_N(S)^{1/N}>1\). The prime Jones units
admitting a choice with \(s\le\delta c(K)/2\), for sufficiently
small fixed \(\delta=\delta(S)>0\), have cumulative upper exponential
rate strictly below \(\lambda_S\). The same holds for all prime units
whose composing vertices have stabilizer orbits of children bounded
by a fixed \(B\), with a gap allowed to depend on \(B,S\). This
includes all primes without composing vertices. The denominator
throughout is the full \(P_N(S)\). No lower bound for the growth
of the denominator within the chosen subclass is needed or obtained.

The last unconditional estimate in the candidate bounds a pruned
tree. It leaves open the unrestricted rate gap, the unrestricted
pointwise share and Jones detection.

## Anchors and based labels

The definition of \(s\) uses only family members. The generation
argument of II §5.1 gives \(s\le\max(1,J-1)\). For each cutting
edge upstairs the vertex on the far side has a group element moving
that edge. Its action sends the base leaf to the other side. A word in
diagram letters and the peripheral group joining these two leaves has
a segment crossing the edge. When \(J=1\), generation and nonabelianity
give at least one nonperipheral letter. Nonperipheral implies
admissible by II §2.

Suppose a symmetry fixes the anchors as directed tethers. After
straightening the splitting, each directed segment between outer leaves
is preserved up to a common deck translation of its two ends. This uses
free-end homotopy, which is unaffected by the straightening or the short
displacement. The induced map fixes each position of the directed
projected walk, including repeated visits. Coverage fixes every cutting
edge. By the two inclusion kernels in II §3.3 the action on each
cutting torus is \(\pm I\) and it is \(I\) at the outer boundary.

For a turn we can correct the lift for that particular segment so that
both incident edges are fixed. The incoming positive sign acts trivially
on the actual stabilizer of that edge. The stabilizer is abelian and
its normalizer equals itself, by the edge-intersection argument of
II §5.3. At a hyperbolic turn put the incoming fixed cusp at infinity.
The lift of the rigidity isometry centralizes two independent
translations, hence acts by a translation there. The distinct second
fixed cusp forces that translation to vanish. Thus the outgoing sign
is positive. At a Seifert turn the same nontrivial central fiber lies in
both boundary groups. Its incoming action forces the outgoing sign.
Propagate along each walk from the outer leaf. Different deck corrections
give the same signs downstairs. This justifies removing the index factor
in II §5.3 for comparisons already fixing directed anchors.

For clarity, the subsequent step really uses the based statement.
Choose the cut at the initial foot of the first anchor. The based action
fixes \(P\) and each anchor label \(HyH\), \(H=\langle\mu\rangle\).
An inner meridian correction fixes both endpoints of the first segment.
The root is noncomposing, so II §5.3 fixes its group and star. No
nonzero power of \(\mu\) fixes the second edge of any nonperipheral
segment, by trivial intersection at a hyperbolic root or nonzero
longitude degree of the fiber at a Seifert root. Applying this to the
other anchors and their inverses fixes their segments simultaneously.
For each piece, excursions of a projected walk return along the same
quotient edge. Paths reaching all child edges therefore give a
connected graph of turns on the boundary components, the exact
hypothesis used for composing pieces in II §§5.2–5.3. Those arguments
fix the stabilizers of all visited pieces. The connected union of
the segments covers the quotient tree, hence its vertex stabilizers
generate the whole group by the backtrack cancellation in II §5.3.
Undoing the meridian correction acts trivially on every \(H\)-double
coset. No enumeration of the full symmetry group is involved.

## Presentation and cuts

* [I, §4.1](../prime-jones-distribution/prime-jones-distribution.tex)
  and II §§2.1–2.2 use one original interval at a crossing, four
  sector incidences, and distinct diagonal feet spread along strands.
  The displaced intervals used in systems return by short endpoint paths
  to read the original disk relations. This preserves the chosen based
  elements. Passing to \(\Gamma=G/\langle\!\langle\mu^3\rangle\!\rangle\)
  gives at most nine values per label. Between successive letters
  the absolute longitude exponent is at most three and the meridian
  exponent reduces modulo three. Each inadmissible letter has a true
  peripheral substitution with absolute longitude exponent at most one.
  These bounds hold with one common cut, even when it crosses a short
  displacement. The global relations are the peripheral commutator
  and \(\mu^3\).
* The shadow, diagonals and face centers define a connected plane
  multigraph. There are at most \(4n\) diagonals by summing face
  lengths. A crossing has at most four shadow and four incidence
  ends. A diagonal midpoint has two diagonal and two incidence ends,
  its endpoint has two shadow and one diagonal end, and a face center
  has at most three incidence ends. A radial edge for every occurrence
  can be drawn in the abstract disk before boundary identifications.
  Repeated vertices permit parallel edges and preserve these degree
  bounds. In particular diagonal endpoints across the strand from
  a disk can subdivide its boundary without increasing its number
  of off-torus incidences.
* Use [the separator estimate](../../Detection_7/jones-moment-04/cuts.tex), lines
  184–186, on the underlying simple graph of a patch of size \(m>L\).
  Isolate separator vertices and take connected components on either
  side. Bounded original degree means \(O(\sqrt m)\) edges are cut.
  Along a vertex's chain of recursive calls \(m\) drops by a fixed
  factor, so the sum of the \(O(1/\sqrt m)\) charges is \(O(1/\sqrt L)\).
  Thus \(b=1+\#\text{cuts}=O(1+n/\sqrt L)\), with at most \(b\)
  connected patches. Contract a spanning tree inside each patch and
  remove uncut internal edges. The connected multigraph left has
  \(b-1\) edges. As in [the plane-map encoding](../jones-moment-11/rarity.md),
  a rooted spanning tree, the interleaving of extra half-edges with
  its contour, and their noncrossing matching cost \(O(b)\) bits.
  Loops are paired half-edges as well. When there is one vertex, use
  just the cyclic half-edges and matching. The resulting traversal
  numbers vertices and ports, so no global permutation is transmitted.
* Put each shadow cut outside the displacements and diagonal feet.
  Order the runs starting at the first anchor foot, putting that
  foot in the following run. Each run's feet belong to one patch,
  since following the uncut shadow stays in that component. The
  anchor cut can split a run inside a patch. A cut on a strand
  meets at most one corner interior per side, since subdivision
  partitions each side of the strand. At the extra cut one may
  additionally discard all disks incident to the chosen variable
  and the nearby displaced crossing if present. Displacements are
  taken so short that their endpoint motions pass no other foot.
  It follows that \(r\le b+1\) runs and \(O(b)\) exceptional disks
  suffice, including every disk with a cut incidence. An exceptional
  disk is kept in the presentation and omitted from the pair estimate.

## Counting internal words

After identifying admissible variables of equal actual \(\Gamma\)-value
inside each patch, a specified value has at most one such local name.
The two outward labels at a chosen corner, together with bounded
choices of representatives, signs, peripheral factors and position
in the relator, force the third value by solving the word in the
group. The case where that occurrence repeats a letter only adds a
consistency requirement. An inadmissible occurrence has boundedly
many replacement words. With at most one admissible occurrence,
the same argument bounds all words per patch by an absolute constant.
Thus the number of internal words in a patch is at most a constant
times one plus the sum of its \(a_i\).

For any fixed set \(Q\) of \(q\) runs with \(a_i>0\), choose
independently one representative of a pair of each selected label
type, giving \(\prod_{i\in Q}a_i\) choices. The union with the
anchors has at most \(s+2q\) distinct tethers. For each system class
use one representative and transport to it the marked first anchor
foot, all anchor-start bits and the multiplicities of selected starts
at each foot. There are \(O(s+q)\) feet and \(2q\) total multiplicity,
so there are at most \(\exp(C(s+q))\) records. Any ambiguity in the
transport can be resolved by taking an arbitrary one. Two identical
records give an oriented system comparison. It preserves the cyclic
order from the distinguished foot, matching the fixed directed
anchors one by one. The remaining multiplicity list, read from that
same foot, splits into consecutive pairs for the runs in \(Q\) in
their fixed order. One start at a foot determines the entire directed
tether. Multiple starts there repeat it, even if it is an anchor.
Thus the based-label argument forces the original pair choices to
agree. This proves
\[
 \sum_{i\in Q}\log a_i\le\log W(x)+C_x(s+q),
\]
using \(\sum_{k\le s+2q}d_k\le x^{-(s+2q)}W(x)\).
Neither the set \(Q\) nor positions of inactive runs need be sent.
They are fixed within this one diagram before forming the product.

Take \(Q=\{i:a_i>A\}\) with \(\log A>C_x+1\). Then
\(q\le\log W+C_xs\). Each active run contributes \(O(L)\) since
its patch contains at most \(L\) face centers. The others contribute
at most \(Ar\). This order of applying the cutoff matters. Applying
the inequality first to all runs would give an unwanted \(Lr\)
term.

Only equalities true in the original \(\Gamma\) are used for local
elimination. They are redundant and preserve its isomorphism type.
After discarding syntactically repeated internal words within patches,
each surviving local generator occurs in a surviving raw word.
Keep all exceptional words, including repetitions, and do no free
reduction. This gives \(O_x(b+L(s+\log W))\) words and local names
in total. At a cut incidence send the source name or peripheral
replacement at the source port, and use the terminal port number
as a reference in the word. Identify the direction of the cut and
flag unused edges. Each patch has \(O(L)\) names, words and ports,
so their local indices, counts and delimiters cost \(O(\log(2L))\)
bits per item. The plane map pairs the ports. The decoder needs
neither the original diagram nor an algorithm for deciding the
equalities in \(\Gamma\).

Consequently the total length is at most
\[
 C'_x(1+n/\sqrt L+L(s+\log W))\log(2L).
\]
By II §5.4 the commutator subgroup of \(\Gamma\) is the threefold
cyclic branched-cover group. The finite nontrivial cyclic exception
is ruled out there by the linking pairing and the order-three deck
action. The cover determination and prime-twin bound then give at
most eight oriented types per group. First choose \(L\) so the
\(n/\sqrt L\) contribution in natural logarithms is below
\(\eta n/3\), then choose \(\delta\) so the \(L\delta n\)
contribution is below \(\eta n/3\). The remaining constant, the
number of shorter bit strings and the factor eight fit for large
\(n\). This proves the existential count by choosing one witness
per type.

## Orbit series

For each nonroot piece choose a centered triangle by II §3.2 and
one of its corners. Lifts of a fixed diagram disk differ by deck
translations, so a single disk cannot serve two distinct projected
centers. Both outward tethers are nonperipheral. For the ordered pair
\(y,z\), [III, §2.2](../jones-moment-21/fixed-fields.tex) reads
their paths from a local cut at the first start as
\([L_0,x_yL_0]\) and \([L_0,\lambda^a\mu^b x_zL_0]\)
with \(|a|\le3\). They agree on the second edge since the projected
median is nonroot. For a given \(a\) this fixes \(b\) by meridian
freeness there. Under a pair map the correction aligning the first
path changes \(b\) by the difference of starting meridian powers.
The same uniqueness aligns the second path. Thus the projected
median is transported by the map. Different pairs may require
different cuts and deck corrections, which all descend to the same
map on the quotient tree.

For \(t\) marked vertices the resulting union has at most \(2t\)
tethers. Within either side of the oriented knot, the chosen corner
intervals have disjoint interiors. In parameter order a displaced
crossing foot replaces a single visit and every incidence of that visit
moves together. No other foot passes it, and ends of diagonals on
opposite sides are distinct. The cyclic orders needed for the two
lists therefore persist. On a representative system store per-foot
multiplicities in the two lists, one starting occurrence per nonempty
list, and one integer \(a\) per pair. Choosing a cut in each cyclic
list at the beginning of a pair recovers two consecutive starts per
corner. At a shared start the directed tether is the same, so even
the order of identical copies is immaterial. Unary multiplicities
and the choices of starting occurrences cost \(O(t)\) bits, including
possible rotations. Equal records imply an equivalence carrying the
marked vertex set to the other set. This bounds the number of
orbits, with an absolute \(D\), by \(D^t\sum_{k\le2t}d_k\).
The empty set uses its one empty record.

The root is fixed. Interchanging the nonnegative sums gives
\[
 Z(T,z)\le\frac{1+z}{1-Dz}\sum_{k\ge0}d_k(Dz)^{\lceil k/2\rceil}
       \le\frac{1+z}{1-Dz}W(x)
 \qquad (0<Dz\le x^2).
\]
This argument needs equivalence of entire systems and retains actual
vertex orbits. Individual distances alone would not give this bound.

## Recursion and pruning

At a hyperbolic vertex the stabilizer acts through cusp-preserving
isometries by rigidity. The incoming torus has linear action
\(\pm I\), with positive sign at the outer boundary. Its horotorus
restriction is faithful on the isometry image, since a lift of an
isometry acting trivially there can be corrected by a deck translation
to fix a horosphere pointwise. The positive subgroup acts by translations
and is abelian. If its orbits on a given full child orbit split in two,
conjugation by a negative element inverts translations and therefore
preserves their point stabilizer subgroups. Those stabilizers already
coincide within each positive orbit by commutativity. Hence the
translation image on \(d\) children has order at most \(d\) and the
full image at most \(2d\). The assertion concerns the induced image,
so elements acting only farther down do not inflate the bound.

For a child orbit \(O\) of \(v\), arbitrary transporters in the
stabilizer of \(v\) identify each child with a representative \(w\).
Their discrepancy under any map is in the stabilizer of \(w\).
Consequently the child subset orbit under that stabilizer is a
well-defined color. Every assignment of colors can be realized
independently in the disjoint descendant trees. Forgetting correlations
between orbits gives a surjection to the product of assignment orbit
sets, preserving total cardinality including the root bit. In particular
\[
 Z_v\ge(1+z)\prod_O F_O,\qquad
 F_O\ge\max(Z_w,Z_w^d/m_d).
\]
The first lower bound for \(F_O\) includes the empty assignment once
and each nonempty color on just one child. The second divides the
total weight by an upper bound for orbit size. Take \(m_1=1\),
\(m_d=2d\) for hyperbolic parents and \(m_d=d!\) for composing
parents of orbit sizes \(d\le B\). Other parents have at most one
child.

Here are explicit checks on uniformity in the induction. Write
\(h=\log(1+z)>0\), \(H_v=\log Z_v\). Take \(a>0\) bounding
\(\log m_d/(d-1)\) for \(d\ge2\). Choose an integer \(d_0>B\)
large enough that \(\log(2d)\le hd/2\) for \(d\ge d_0\).
Then \(c_0=\min(h/2,h/d_0)\) works in
\(\log F_O\ge c_0d\). With \(A=2a+1\), if \(H_v\le2A\)
then the height is at most \(2A/h\) and the degree throughout is
at most \(2A/c_0\). Denote the resulting size bound by \(M\).
For \(H_v>2A\) and no child above \(2A\), use
\(H_v\ge A+(h+c_0d_{\rm tot})/2\) and
\(|T_v|\le1+Md_{\rm tot}\). If a child is above the threshold
then every member of its orbit is. Inductively that orbit contributes
at least
\[
 d(A+c|T_w|)-a(d-1)\ge A+cd|T_w|.
\]
Every small orbit contributes at least \(c_0d\) and the current vertex
contributes \(h\). Taking \(0<c\le\min(h/2,c_0/(2M),h/M)\)
works for both cases and also gives \(H_v\ge c|T_v|\) below
threshold. Choosing \(z=x^2/(2D)\) now proves the claimed lower
bound for \(\log W\), with the additive constant depending only on
\(x\).

For arbitrary composing multiplicities, retain \(k=\min(d,B)\)
children from an orbit. Multisets of \(k\) colors remain
distinguishable after padding with \(d-k\) empty colors, even
after quotienting by all permutations of the original orbit.
The same proof uses \(\max(Z_w,Z_w^k/k!)\) with retained degree
\(k\). Descendants are pruned to equal sizes within each orbit
by transporters. Induct on the original \(H_v\) and the retained
sizes only. No invariant embedding of a pruned tree or symmetry
action on that tree is needed. Keeping fewer positive numbers of
children also works, or just use monotonicity of retained size.

## Rate comparison and endpoint

For each type select a minimum diagram and family witnessing the
small-anchor condition when possible. [IV, §3](../jones-moment-22/ordered-products.tex)
allows any one family per type. With \(R=\lambda_S^{-1}\),
marker cost \(C=C(S)\) from III, and \(x=R^C/2\), set
\(N=0,u=1/2,z=R\) in IV's weighted insertion lemma. Units have
valuation zero. Summing each type over all budgets and multiplying
by \(1-R\) gives
\[
 \sum_{K\text{ prime unit}}R^{c(K)}W_K(x)
 \le \sum_{K\in\mathcal P(S)}R^{c(K)}\le1 .
\]
For \(S=\varnothing\), III §5.2 gives \(C=14\). III §6.1 uses
admissible systems including peripheral admissible arcs and restores
the whole system simultaneously, which is required here.

Choose \(0<\eta<\log\lambda_S\), then the corresponding
\(\delta>0\). The small-anchor population at exactly \(n\) is
bounded for large \(n\) by \(e^{\eta n}+\lambda_S^ne^{-\delta n/2}\).
The cumulative upper root is at most
\(\max(e^\eta,\lambda_S e^{-\delta/2})<\lambda_S\).
For the bounded-orbit population, the lower bound
\(\log W\ge cJ-C_x\) and \(s\le J\) imply that
\(\log W\le\epsilon n\) forces \(s+\log W\le\delta n\)
for large \(n\) if \((1+1/c)\epsilon<\delta\). Replace
\(\delta/2\) by this \(\epsilon\) in the same split. IV gives
the lower root limit for the full denominator, hence also
exponential decay of the equal-budget ratio for these numerators.

The first unsupported implication for unrestricted primes is replacing
the covering anchor cost by the retained tree size in the presentation
estimate. A free symmetric action on \(d\) leaf children gives just
\(\sum_{j=0}^d z^j\) for their subset orbits. This tests the abstract
recursion only. It does not produce a counterexample among prime
diagrams. Likewise, identifying generators of equal image in a desired
quotient only gives an intermediate group surjecting onto it. In
general \(F(a,b)\to\mathbb Z\), \(a\mapsto1,b\mapsto2\), already
has nontrivial kernel and no generator identifications. I would read
the last paragraph's warning in this general sense. For the specific
child erasures I have neither a normal-generation proof nor a diagram
counterexample. The candidate makes no deduction requiring either.
