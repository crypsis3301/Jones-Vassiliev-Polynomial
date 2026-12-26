# Separating children of a composing piece

Developer argument, self-reviewed against the Round 23 baseline
9886e084 and Papers [II](../jones-moment-20/jones-all-genera.tex)
§§3–4 and [III](../jones-moment-21/fixed-fields.tex) §2. This is a
local ingredient for counting simultaneous systems in the Jones-unit
growth problem. It does not by itself compare the growth rates.

## Statement

Use the displaced family of diagram tethers of II for a nontrivial
oriented prime knot. Let \(V\) be any composing piece with \(r\)
children, and let \(S\) be **any** subset of \(m\ge20\) children.
There are at most **three directed admissible tethers** and a partition
of \(S\) into cells of size at most \(9m/10\) such that each cell is
preserved setwise by every oriented knot-pair symmetry fixing \(V\),
\(S\) setwise and the directed tethers individually. A second result
below counts distinct distributions of the cell sizes when the number
of cells stays bounded. No subgroup transitivity is required.

## A real primitive after excluding one boundary

At a lift \(v\) of \(V\), use the directions \(\mathcal D\), their
boundary labels \([d]\in\{0,\ldots,r\}\) with parent 0, and cyclic
order \(f\) of II. The action on directions factors through the free
group \(G=\pi_1 F\) of the planar base, since the fiber fixes all
directions. Put \(L=2r-2\). Take the invariant primitive \(q\)
modulo \(L\) of II §4.1, so its sum around each triple is \(f\)
modulo \(L\). For each child \(k\) independently put
\(\mathcal D_k=\{d:[d]\ne k\}\).

There is an invariant alternating real function \(q_k\) on
\(\mathcal D_k^2\) with
\[
             \delta q_k=f,\qquad q_k\equiv q\pmod L .
\]
The order and directions here are the original ones. We do not fill a
hole or identify any surviving directions.

Indeed fix a direction \(o\) and lift the values \(q(o,d)\) to
real numbers \(Q(d)\). The alternating function
\[
             R(d,e)=f(o,d,e)+Q(e)-Q(d)
\]
has coboundary \(f\) and reduces to \(q\). For each free generator
\(g\) of \(G\) the difference
\((R(gd,ge)-R(d,e))/L\) is an integral 1-cocycle on the full simplex
of directions. It equals \(h(g,e)-h(g,d)\) for an integer function
of directions, by integrating from a single vertex. Extend by
\[
 h(1,d)=0,\qquad h(gg',d)=h(g,g'd)+h(g',d).
\]
This is consistent by freeness, using \(h(g^{-1},d)=-h(g,g^{-1}d)\).
The same difference formula then holds for every group element.

For each \(i\ne k\) choose a direction \(d_i\) of label \(i\) and an
oriented boundary generator \(c_i\) of its stabilizer. Their classes
form an integral basis of \(G_{\rm ab}\), since the only relation
among consistently oriented boundary classes is that their sum is
zero. Add to \(h\) the integer character of \(G\) taking each \(c_i\)
to \(-h(c_i,d_i)\), writing \(h_k\) for the result. It still gives
the same differences. Now
\[
    b_k(gd_i)=h_k(g,d_i)
\]
is well defined on \(\mathcal D_k\) because \(h_k\) vanishes at
\(d_i\) on its whole stabilizer. Its increment under \(g\) at \(d\)
is \(h_k(g,d)\). Thus
\[
       q_k(d,e)=R(d,e)-L\big(b_k(e)-b_k(d)\big)
\]
has all the claimed properties.

Any two invariant real primitives on these remaining directions differ
by \(\psi([e])-\psi([d])\). Their difference is first a vertex
coboundary, and the increments of its potential under \(G\) define
a character zero on all the surviving stabilizers, hence zero by the
same basis argument. Consequently if a symmetry fixing \(V\) induces
permutation \(\sigma\) of its labels and sign \(\epsilon\) on base
orientation, then
\[
 q_{\sigma k}(\phi d,\phi e)
      =\epsilon q_k(d,e)+\psi_k([e])-\psi_k([d]).
\]
Transport by deck maps makes this formula valid at every lift with
the same \(\psi_k\) for a given symmetry and \(k\).

## What a list of directed tethers determines

Use the active turns of II, namely turns on sides at medians of
centered triangles. For each label \(i\) used there fix one directed
reference \(w_i\) exiting a lift of \(V\) by \(i\). For \(q_k\), let
\(p_{i,k}\) be the sum through that first exit as in II §4.2,
whenever the reference avoids \(k\). A walk touches a child label
when it traverses the corresponding quotient edge. Each touched
label is fixed by any symmetry fixing the directed tether and \(V\),
because the projected path is fixed position by position.

Take a directed side \(y\) with marked turn \((d,e)\) of labels
\(i,j\). Take also the other side \(z\) directed out of the initial
corner of \(y\), retaining the integer \(a\in[-3,3]\) of III §2.
By the proof of the median lemma of III an equivalence of the ordered
directed pairs with equal \(a\) carries the two paths **together**
after a deck adjustment. In particular it takes the marked turn to
the corresponding turn and transports all three ordered directions
of the tripod. Here \(V\) is away from the root by primeness.
For a symmetry fixing the pair individually the comparison is to the
same occurrence with the same \(a\), so the sign is positive. For
comparisons between occurrences it suffices to allow a common sign.

Write \(u_{-,k},u_{+,k}\) for the sums over visits to lifts of \(V\)
on \(y\) strictly before and through its marked turn. Consider
\[
 \begin{array}{c|c}
 \text{value}&\text{list, with }a\\ \hline
 B^-_k=p_{i,k}-u_{-,k} &(y,z,w_i)\\
 B^+_k=p_{j,k}-u_{+,k} &(y,z,w_j)\\
 C_k=q_k(d,e)+p_{i,k}-p_{j,k}=B^-_k-B^+_k &(y,z,w_i,w_j).
 \end{array}
\]
For each row use only \(k\in S\) untouched by the whole list.
An equivalence preserving \(V,S\) and matching the data takes each
value at \(k\) to \(\epsilon\) times that value at the corresponding
index, in the sense \(B_{\sigma k}^{\prime -}=\epsilon B_k^-\)
and likewise for the other rows. Indeed it matches the relevant
first exits since it matches the labels at the median. Each walk
first enters by 0 and intervening excursions return by the label of
exit. Thus both sums in the first difference acquire the same
potential term \(\psi_k(i)-\psi_k(0)\), also for the empty prefix
with \(i=0\). The second difference works identically with \(j\).
No equivariance of the entire family of references was used.

## The partition

For either three-entry row take touched members of \(S\) as
singletons and group remaining members by equality of the real
value in that row. The positive sign for a fixed pair proves that
each cell is preserved individually. Suppose no such list gives
the asserted balance. In each row there is then a unique real
value attained at more than \(9m/10\) indices of \(S\), counting
the touched indices as unavailable.

Choose once an oriented occurrence per orbit of unordered active
pairs under the piece group. Give it the difference of the two
majority values, extend by invariance and negate on reversal. This
is consistent since no deck transformation interchanges distinct
cusps, by II §4.3. Around each centered triangle the six majority
sets have a common \(k\), since their complements together have size
less than \(6m/10\). At this \(k\) the three signed assignments are
the corresponding corrected \(q_k\) values by deck invariance.
The three prefix corrections telescope, so the sum is \(f\).

This is impossible by the visibility lemma of II §3 and its use in
§4.3. In detail, extend by zero to other pairs and evaluate on the
endpoint directions of lifted diagram edges in the piece cover.
This has finite support since a nonzero edge must pass through \(v\)
and a representative of each of finitely many edge types has a finite
path. Its coboundary gives \(f\) on centered triangles and zero on
all other disks by alternation. Visibility rules out this real
finite-support primitive. This proves the statement.

## The period and the arithmetic of averaging

Where defined, \(C_k\) reduces to the same corrected \(q'=q+p_i-p_j\)
modulo \(L\) for every \(k\). Hence any two such values differ by an
integer multiple of \(L\). Complete missing entries by arbitrary
real lifts of \(q'\) on each oriented representative, respecting
reversal and deck translation. The average over \(S\) is \(q'\)
modulo \(L/m\), hence a primitive there. This alone gives little
control of the partitions. In the determinant argument of II §4.3
one now has \(Ay+(L/m)w=u\) with \(w\) integral. Replacing the last
column \(w\) of a nonsingular minor by \(u\) multiplies its determinant
by \(L/m\). The resulting integer is a nonzero multiple of
\(L/\gcd(L,m)\), which is only 2 when \(m=r-1\). Moreover reduction
modulo \(L/m\) forgets the differences between the entries.

## Counting distinct distributions when there are few cells

Fix an integer \(D\ge1\). Use the four-entry row for each chosen
oriented representative. Suppose each list touches at most \(D\)
members of \(S\) and assumes at most \(D\) distinct values \(C_k\)
on the remaining indices. For \(m>3D\) form the vector of relative
frequencies of these values in increasing order of the real values,
normalizing by the number of untouched indices. Up to reversing
the vector this is invariant under list comparison with the marked
integer \(a\) and \(V,S\) preserved. There are
\(\Omega_D(\log m)\) distinct such vectors as \(m\) grows, even
discarding the single possible vector \((1)\) of constant values.
The claim concerns distributions and does not assert that all these
lists split \(S\) into balanced cells.

For the proof keep both orders distinct when they arise. Write \(N\)
for the number of vectors so obtained before discarding constants,
and introduce one vector of real unknowns \(p_h\) per distinct
vector \(h\), of the same length. Impose \(\sum_i p_h(i)=1\).
For every centered triangle use its three chosen representatives
with signs according to the orientations of the boundary. Denote their
frequency vectors by \(h_1,h_2,h_3\), allowing repeats. For each
\(k\) untouched by all three lists, read the three ranks of \(C_k\)
in the three **representative** orders, without reversing for a
negative sign. Let \(T\) be the set of resulting triples of ranks.
Impose the linear condition
\[
 (p_{h_1},p_{h_2},p_{h_3})
 \ \in\
 \operatorname{span}_{\mathbb R}
 \{(e_i,e_j,e_\ell):(i,j,\ell)\in T\},
\]
where the unit vectors lie in their respective blocks. This is a
system of homogeneous integral equations with row norms bounded by
a constant depending only on \(D\). Indeed take a rational basis of
the annihilator of the displayed integer columns and clear denominators.
There are only finitely many possible block lengths and subsets \(T\)
for fixed \(D\). Identifying repeated variables still gives a bounded
row norm.

The resulting system \(Ax=b\) has no real solution. Otherwise assign
each oriented representative the scalar product of its own increasing
list of real values with the unknown vector \(p_h\) solving the
system. In each triangle, the displayed span condition gives signed
weights on \(T\) with these three marginals. Their total is one by
normalization of any marginal. Each realized tuple gives the signed
triangle sum \(f\) by the prefix cancellation proved above. Taking
the weighted sum gives the same equation on the assigned scalars,
contradicting visibility as before. Positivity of the weights is
unnecessary.

On the other hand, substituting the actual vectors \(x_0=(h)_h\)
gives \(\|Ax_0-b\|_\infty\le C_D/m\). For a triangle the uniform
distribution on indices untouched by all three lists gives a point
of the required span. Each marginal differs in any coordinate from
the corresponding actual vector by at most \(2D/(m-D)\), by deleting
at most \(2D\) further indices. The bounded row norms give the stated
estimate, and normalization holds exactly.

Let \(t=\operatorname{rank} A\le DN\). Choose \(t\) independent
columns of \(A\), append \(b\) and take a nonsingular minor of size
\(t+1\). Its absolute determinant is at least one by integrality.
Replace the last column by \(b-Ax_0\), preserving the determinant.
Expansion down that column and Hadamard's inequality on the other
rows give
\[
              1\le (t+1) C_D^{\,t+1}/m
\]
after increasing \(C_D\ge2\). Thus \(N\gg_D\log m\), and allowing
reversal costs at most a factor two. This argument concerns only
the selected representatives, so it also bounds the number of
distributions available over all such lists.
