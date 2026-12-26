# Testing overlapping cuts on one diagram

This is an adversarial check of [the target](target.md) at revision
9886e08473f894aaa4a4941c458e15037a510631 with Notes 08–11.
The target asks for a smaller **nontrivial** Jones unit from a
nontrivial unit of least crossing number, or a direct resolution.
The following obstruction concerns a proposed inference from the Jones
equations alone. No global object exclusion is claimed.

## Prime projections with no shorter local unit filling

For each integer \(n\ge0\) there is a \(320+6n\) crossing diagram of
the unknot with prime projection and both of the following properties.

* At every single crossing both smoothings have determinant different from one.
* At **every** projection edge, take a small disk around the edge and its
  two incident crossings. All five crossingless and all twelve one-crossing
  six-ended replacements have determinant different from one.

In particular every two-crossing overpass and underpass in these diagrams
fails the shorter-filling test. These windows share the very same diagram.
Every bracket identity from cutting and recombining this input holds
exactly. A unit knot filling requires determinant one since its Jones
evaluation at \(-1\) has absolute value one. The test allows a change of
pairing and ignores orientation restrictions on the proposed replacement.
An internal closed component of a replacement cannot yield a knot.

### Braid and topology

Use the signed five-strand braid word \(W\) printed in
[adv12check.py](adv12check.py), with positive integers denoting Artin
generators and negative integers their inverses. Insert \(n\) copies of
\(1,2,1,-2,-1,-2\) immediately after the first eight letters and take
ordinary braid closure. The inserted word is the identity by the braid
relation.

Write \(q=\sigma_3^{-4}\sigma_1^{-4}\), \(\delta=\sigma_1\sigma_2
\sigma_3\sigma_4\). To check \(q^{-1}Wq\delta^{-1}=1\) start with its
340 letters. Move negative letters past positive ones by taking the first
negative-positive pair. Cancel inverses and commute distant generators.
For neighboring indices replace \((-i,j)\) by \((j,i,-j,-i)\), valid
by the braid relation. This gives 96 letters. Negate all letters, a braid
group automorphism, and do the same again. The result is empty. Thus the
closure is the closure of \(\delta\), the unknot by successive
destabilizations. The finite check uses only explicit braid equalities.

For each horizontal position in the braid, all crossings involving
that position form a cycle in the projection graph, using the closing
arc. The five cycles partition the edges. A nonconstant two-coloring
of the vertices with at most two edges between colors can have at most
one nonmonochromatic cycle. Neighboring cycles share vertices. If all
cycles are monochromatic they all have the same color. If a single
cycle uses both colors it must be internal, and the cycles to its left
and right must have opposite colors. The number of color transitions
on it is then the number of transitions in the cyclic word of the two
neighboring generator indices, ignoring signs. For \(W\) these three
counts are \(62,104,120\). Inserting letters cannot decrease them.
This proves the absence of a two-edge cut, hence primeness of the
projection. There are no loops, since every column has several vertices.
In particular the diagrams are reduced.

### Determinant computation

Shade the sectors at odd positions black, numbering the sectors from
zero on the left. The signed black Tait graph has one edge per crossing.
At odd generator \(i\) the edge joins the sectors immediately above
and below that crossing and has sign \(\operatorname{sgn}(g)\) for the
signed letter \(g\). At even \(i\) it joins the sectors to left and
right and has opposite sign. Simultaneously reversing all signs gives
the same absolute determinants. These rules implement the two possible
checkerboard signs by rotating the crossing through a quarter-turn.

Use the signed reduced Laplacian \(L\). The absolute cofactor is the
determinant by the Goeritz formula, or by expanding the bracket at loop
value zero. In that expansion the states with one circle correspond
to spanning trees, since a regular neighborhood of the selected planar
edges has one boundary component exactly for a spanning tree. The ratio
of smoothing weights for including and omitting an edge is \(i\) or
\(-i\) at \(A=e^{\pi i/4}\), with common phase on trees of the fixed
size. This also explains the use of zero when no spanning tree exists.
The original cofactor is a sign and \(L\) is invertible over the integers.

For two crossings joined by a projection edge, let \(e,f\) be reduced
incidence columns directed out of the black vertex along that arc,
with signs \(s,t\). Set

\[
 (e,f)^T L^{-1}(e,f)=\begin{pmatrix}a&b\\b&c\end{pmatrix},
 \qquad d=ac-b^2.
\]

At one crossing the deletion and contraction values divided by the
original cofactor are \(1-sa,a\). For the pair put

\[
 u=1-sa-tc+st d,\quad v=a-t d,\quad w=c-s d,\quad z=v+w-2b.
\]

The five zero-crossing values, up to signs, are \(u,v,w,z,d\).
Indeed the three black boundary intervals of the disk can remain
separate, merge in any of three pairs, or all merge. With the original
edges removed, give the two edges variable weights \(x,y\).
The new reduced determinant divided by the original is
\[
 1+(x-s)a+(y-t)c+(x-s)(y-t)d
   =u+vx+wy+dxy
\]
by the determinant lemma. Coefficients count spanning trees after
the corresponding contractions. The third pair merges via incidence
\(e-f\), giving \(v+w-2b\) by taking the cofactor quadratic form of
the edge-deleted matrix. Its mixed entry is still \(b\) after dividing
by the original cofactor. Indeed the derivative of the determinant
in the direction \(ef^T+fe^T\) is \(2b\) in the same normalization,
since the determinant of the two-by-two update
\(\left(\begin{smallmatrix}-s&h\\h&-t\end{smallmatrix}\right)\)
has no linear term in \(h\). A merge already made outside the disk
creates an extra cycle in the black surface and contributes zero,
as does its tree coefficient.

For one crossing, the extra disjoint strand joins two consecutive
ends. There are six choices, each with two hands. Smoothing the crossing
moves between one pair merge and either no merge or full merge.
Equivalently add a signed edge before any merger or between two blocks
after a pair merger. The twelve values are therefore
\[
        X\pm Y,\qquad X\in\{u,d\},\quad Y\in\{v,w,z\}.
\]

The code builds the graph and lists adjacent ordered incidences by
following each column cyclically. It inverts \(L\) modulo \(1000000007\)
and excludes both residues \(1,-1\) for every value. No recovery of
the determinant from a bounded residue is needed. Running
\(\texttt{python3 -IB adv12check.py}\) verifies the braid reduction,
transition counts, and respectively \(11520,11736,11952\) tests for
\(n=0,1,2\). The auxiliary [search script](adv12search.py) records a
way of finding the word, starting with the construction of the joint-cut
researcher. Only the certificate is used in the proof.

For larger \(n\), a window involves at most two copies of the inserted
identity braid. Remove all unused copies. Each removal is an isotopy
outside the replacement. If the chosen edge passes through a copy on an
unused strand, the braid relation takes place on the first three strands
and that strand stays untouched. An edge on the first three positions
cannot traverse a whole copy without meeting a crossing. Thus the
result is one of the certified windows with at most two copies.

## Consequence for descent

The all-site existence assertion fails even on arbitrarily large reduced
prime projections if its premises use only unity and the compatible
identities at the indicated cuts. This is independent of the number of
roots tested, since the input is exactly an unknot. There is no assertion
about separated pairs, larger windows, or reductions with preliminary
isotopies. In fact successive braid moves suffice to simplify these knots.
Note 10 classifies rules across changes of cut, while this example tests
all the specified overlapping cuts on a fixed diagram. The restriction
of Note 11 on a fixed pair of tangles still permits an isolated success.

The examples have crossing number zero. They do not address a premise
of nontriviality or global crossing minimality. A descent argument must
bring in further information to force the shorter filling and must still
preserve nontriviality on that same output. Neither Jones detection nor
finiteness of prime exceptions follows.
