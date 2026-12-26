# Verification of projected counting

I started from [the Round 25 target](target.md) and used the candidate
[reduction](reduction.md), digest
`7121eb7ad8e68fbbc8b6dca60c41bb4c5c3248072f5575bb22e3cbf0035cea98`.
The baseline is the revision and manifests in the target. I reconstructed
the argument using [V §§2–5](../jones-moment-23/exponential-gap.tex),
[II §§2–5](../jones-moment-20/jones-all-genera.tex),
[III §2.2](../jones-moment-21/fixed-fields.tex) and the composing star of
[IV §2.1](../jones-moment-22/ordered-products.tex).

**Verdict.** The projected counting theorem follows with the details below.
The first missing justification in the candidate is the passage from
maps to the commutator subgroup of the target to arbitrary maps to the
target in the recovery of the quotient. There are two short repairs.
One also needs a single convention for the cut in reading all corners.
The commutator repair is already present in the recovery lemma of
[the manuscript](all-knots.tex).

## Statement checked

Fix a crossing threshold \(H\). Suppose \(B=J\#R\) is an oriented knot,
\(J\) is prime, all primes of \(R\) have crossing number at most \(H\),
and \(v_3\|\Sigma_3(J)\|\) is positive and strictly larger than
\(\pi\ell(\Delta(D)*\mathbb Z)\) for every prime \(D\) of crossing number
at most \(H\). Here \(\Gamma(K)=\pi_1 X_K/\langle\!\langle\mu^3\rangle\!\rangle\)
and \(\Delta(K)=[\Gamma(K),\Gamma(K)]=\pi_1\Sigma_3(K)\) as in II §5.4.
Allow \(R\) trivial. For any \(0<x<1\) and \(\eta>0\) there is a
\(\delta>0\) independent of \(H\) such that for each fixed \(H\) and
all sufficiently large \(n\), at most \(\exp(\eta n)\) such types \(B\)
admit an \(n\)-crossing drawing with the choices in the candidate and
\(\log W(x)\le\delta n\). Each \(d_k\) counts classes of the single
retained decorated part for one chosen positive maximal splitting per
subset. Use the simultaneous V diagram family and, from one first
anchor cut, keep as active all projected based letters outside
\(\{\lambda^a\mu^b: |a|\le1,\ b\in\mathbb Z\}\). Set \(d_0=1\) and
\(W(x)=\sum_k d_k x^k\). The proof permits arbitrary choices of these
splittings and arbitrary diagrams.

## Recovering the abstract target group

For a normalized Alexander polynomial \(A_D\), \(A_D(1)=1\). At a
primitive cube root \(\zeta\), \(A_D(\zeta)\ne0\) since \(\Phi_3(1)=3\).
By the [Fox formula](https://www.math.twcu.ac.jp/~mok/10/proc/28Tange.pdf)
the order of \(H_1(\Sigma_3(D))\) is the norm of \(A_D(\zeta)\).
It is congruent to \(1\bmod 3\) by reduction modulo \(1-\zeta\).
In particular \(b_1(\Delta(D))=0\).

The cover of \(J\) is irreducible by
[Boileau–Paoluzzi, proof of Lemma 1(a)](https://arxiv.org/pdf/math/0702783#page=4).
Positive simplicial volume rules out finite fundamental group.
The closed orientable irreducible cover is therefore aspherical.
A homomorphic image \(I\) of \(\Delta(D)\) inside \(\Delta(J)\) is finitely
generated with first Betti number zero. If of infinite index, it gives
a noncompact cover with a connected compact core by
[Scott's theorem](https://msp.org/pjm/1996/172-1/pjm-v172-n1-p07-s.pdf).
The boundary has first Betti number zero by half lives, half dies, so
consists of spheres. In this irreducible cover each bounds a ball.
If \(I\ne1\), no such ball contains the core, whose inclusion is
\(\pi_1\)-injective. Filling the outside balls then gives a compact
boundaryless submanifold of the connected noncompact cover, impossible.
If of finite index, the resulting closed aspherical cover has simplicial
volume at least that downstairs, by finite-cover multiplicativity.
Its group receives an epimorphism from \(\Delta(D)*\mathbb Z\), killing
the free generator. The source is finitely presented with \(b_1=1\).
[Agol–Liu, Theorem 4.1](https://arxiv.org/pdf/1006.5262#page=17)
applies also to empty boundary and contradicts the strict volume bound.
This excludes nontrivial \(I\), and \(J\) itself cannot be in the small list.

For an intermediate quotient
\(\Gamma(B)\twoheadrightarrow Q\twoheadrightarrow\Gamma(J)\)
over the projection, define \(N_H(Q)\) to be the normal closure in \(Q\)
of all images of maps \(\Delta(D)\to[Q,Q]\) for the small list.
Every such image dies in \(\Delta(J)\). The meridional amalgam, with
\(\mu^3=1\) imposed, shows that killing each actual residual
\(\Delta(D)\) in \(\Gamma(B)\) gives exactly \(\Gamma(J)\). Their
images lie in \([Q,Q]\), so
\[
                  Q/N_H(Q)\cong\Gamma(J).
\]
This construction is intrinsic. Alternatively, to use every map into
\(Q\) as in the candidate, compose into \(\Gamma(J)_{\rm ab}=C_3\).
The norm congruence above makes the composite trivial. Rational
\(b_1=0\) alone would leave this point open. By II §5.4 the group
determines at most eight oriented prime types, using
[Boileau–Paoluzzi, Theorem 1(ii)](https://arxiv.org/pdf/math/0702783#page=2)
and the closed manifold recognition statement there. Positive volume
already excludes the finite cyclic exception.

## The comparison after capping

Write \(G=\pi_1 X_J\), \(P=\langle\mu,\lambda\rangle\) and
\(U=\langle\mu\rangle\). In each detached one-string exterior replace
the knotted arc by the trivial arc. On the boundary torus preserve
the attaching annulus, identify the strand annuli in positive order,
and choose the meridional twist to send the zero-linking longitude
to the zero-linking longitude. This boundary map extends to the solid
torus of the trivial arc. Its class after retraction to a circle
extends in \(H^1\) by abelianization, and the collar realizes the
prescribed boundary values. Combining these maps gives \(p:X_B\to X_J\)
of degree one by the boundary degree. On groups it is the meridional
projection, surjective with kernel normally generated by the commutators
of residual summand groups.

The rooted composing star identifies the prime children up to permutation
and conjugacy. Thus the projection kernel is intrinsic. For any splitting
sphere, refine the two ordinary summands to prime decompositions. The
group on the side without \(J\) maps to the meridian cyclic group
based on that side. A tether there can be compared with the boundary
path over the intervening interval of strand. Closing the two paths
in that side projects to a meridian power. The signed longitudinal
displacement of the interval and the difference of the two basings
both have absolute value less than one turn. Their integral sum is
\(0,\pm1\), including when the interval contains the cut. This excludes
every active tether on that side. It follows for a whole positive
system that all selected tethers lie in the part containing \(J\).
The unmarked parts are primes by maximality and the shrinking of
trivial caps in [the splitting argument](composite.md).

In all encodings retain a first projected nonperipheral anchor and
mark its directed start as the cut. Such an anchor exists since \(P\)
and the projected letters generate the nonabelian \(G\). Capping
removed intervals preserves the cyclic order of all retained feet.
It sends each forward basing to the forward basing in the capped knot
up to meridians. This follows from the oriented identifications of
strand annuli, even when the forward interval crosses several caps.
Projecting the residuals still present gives the original quotient.

To compare two retained parts, use a single pair map respecting the
marked cut and the systems. It transports the retained based labels
simultaneously by II §2.2. Its induced action on the quotient belongs
to the group \(\mathcal A\) of based automorphisms of \(G\) induced
by oriented pair maps of \(J\), allowing conjugation by \(P\).
Indeed the unique large child is preserved on aligning the composing
stars. The child map preserves its positive meridian, the common fiber,
and extends over filling as an oriented pair map by IV §2.1. Paths
between the outer basepoint and the child change the resulting action
only by peripheral conjugation. The image of the composing space is
generated by the meridian and the surviving child longitude. If the
retained part is prime the claim follows directly. In either case
we obtain one element of \(\mathcal A\) matching all directed labels
\(UyU\). Conjugations by \(\lambda\) must be kept in this action.

Each element of \(\mathcal A\) fixes \(P\) pointwise and acts on the
lifted JSJ tree with the distinguished leaf \(L_0=P\) fixed. Straighten
a pair map by isotopy tracking the basepoint, then use a peripheral
deck correction if needed. The action is unique. A nonabelian vertex
stabilizer fixes just that vertex since the edge stabilizers are
abelian, and the outer leaves are \(G/P\). Thus composition agrees on
the tree and on labels. A deck correction does not affect the walk in
the quotient tree or turn classes modulo deck translation.

## Visibility in the pullback

At a lift \(v\) of a piece of \(X_J\) let \(A_v\) be its stabilizer.
Use the cover \(M=\widetilde X_J/A_v\) and the nonzero class
\(c\in H_c^2(M,\partial M;\mathbb R)\) of II Lemma 5. This extension
by zero of a piece class is nonzero because inclusion of that piece induces an
isomorphism on \(H_1\), by the defining subgroup of the cover.
The map
\[
      f:N=X_B\times_{X_J}M\longrightarrow M
\]
is proper since the inverse image of a compact \(C\) is closed in
\(X_B\times C\). The domain is connected by surjectivity of \(p_*\).
A generic interior point of \(M\) has preimages corresponding bijectively
to those of the point downstairs, with identical local degrees. Thus
\(f\) has degree one also for relative locally finite fundamental
classes. The cap product formula gives
\[
       f_*(f^*c\frown [N,\partial N])=c\frown[M,\partial M]\ne0.
\]
The class \(f^*c\) survives restriction to the lifted diagram complex.
Indeed all components of its complement are open balls by II §2.1,
and dual blocks give vanishing of \(H^2_c(N,Y_N;\mathbb R)\) for this
lift \(Y_N\) by II §3.2.

For the evaluation, use simplicial approximation as a map of pairs
with the source diagram and target tori subcomplexes of their respective
triangulations. The regular source cover for \(\ker p_*\) has deck group
\(G\) and maps equivariantly to \(\widetilde X_J\). Pull back the plane
labels used in II. Each boundary plane has a single target plane label.
On each off-torus diagram edge reset interior labels to that of its
chosen initial endpoint, using a prism between assignments. For every
simplex or prism type downstairs, the hull of all its plane labels
in the target tree is finite. A translate contributing a nonzero
triple must have \(v\) in the translated hull. For a chosen vertex
of the hull there is at most one translation modulo left \(A_v\)
taking it to \(v\). Hence the cochains and prism corrections have
finite support in \(N\). Integrating within a characteristic disk
by the primitive \(f_v(o,\cdot,\cdot)\) of the direction cocycle
\(f_v\) leaves the three endpoint directions, or zero on a monogon
or bigon. The finite-support passage back from simplicial cochains
to disk values is precisely II Lemma 5.

In particular some projected triangle is centered at every piece
lift. At a composing lift, the cyclic-order sums cannot be realized
by an invariant alternating assignment to active turns. Extending
such an assignment by zero on other pairs and evaluating it on
endpoint directions of diagram edges would give a finite-support
primitive by the same hull argument. Contributions off center cancel
by alternation. This is both parts of V §2.1(a).

## Orbits and the number of pieces

Use the **same first anchor cut** in every projected directed coset
and every corner integer. In III §2.2 the cut moves to the start of
one of the two sides. With a fixed cut the corner factor calculated
from the extended basings is still \(\lambda^a\mu^b\), \(|a|\le3\)
by II §2.2. For outgoing sides \(y,z\) the paths have endpoints
\[
               (L_0,yL_0),\qquad (L_0,\lambda^a\mu^b zL_0).
\]
At a nonroot center the paths share their second edge. No nonzero
meridian power fixes that edge by the noncomposing root calculation
in III. Given representatives and \(a\), this determines \(b\).
If a comparison sends \(y,z\) to \(\mu^u y'\mu^{u'}\) and
\(\mu^w z'\mu^{w'}\), translate by \(\mu^{-u}\). The new exponent
is \(b+w-u\), necessarily the target exponent by uniqueness.
This recovers the ordered tripod modulo common deck translation,
also for repeated cosets. Every side involved here is active because
its endpoint leaves differ.

For V §2.2 take the ambient action of \(\mathcal A\) on ordered
tuples of four based cosets and an integer, or on nonroot vertices.
Use subgroups stabilizing specified directed cosets individually.
Choose geometric witnesses in the fixed family even for repeated
cosets. For \(h\) fixed witnesses and \(s\) selected tuples or pieces
the union has at most \(1+h+4s\) tethers, including the cut anchor.
Matching a decorated part with the cut, flags of fixed directed starts
and V's two lists of paired starts costs \(O(1+h+s)\) extra bits.
The corner intervals on each side before displacement have disjoint
interiors. Keeping multiplicities in unary and recording the phase
of cyclic pairing, order of each pair and its bounded integer still
works after capping, since the list of retained feet has the same
cyclic order. The flags for fixed witnesses are read in their one
fixed order from the cut.

The reference \(w_i\) at a composing piece is chosen as the first
directed start exiting by \(i\) in the full active family. Its
occurrence is included for every record requiring it. Consequently
the first such retained start agrees with the full choice. A
comparison matches this reference since it transports every retained
walk and the label \(i\) of the distinguished turn. The ambient
coset action itself needs no action on the ordered list of starts.
This proves the encoding implication even if the available tuples
are not invariant under \(\mathcal A\). Let \(N_s\) count the orbits
under the specified stabilizer represented by sets of \(s\) available
tuples or by sets of \(s\) nonroot pieces, respectively. Then
\[
 N_s\le W(x)x^{-1-h-4s}\exp(O(1+h+s)),\qquad
 \sum_s e^{-Cs}N_s\le W(x)e^{C(h+1)}
\]
for a sufficiently large \(C=C(x)\).

I checked the subsequent uses of these orbits as follows.

* In V §3 the action at a composing piece preserves or reverses
  cyclic order with one sign. Stabilizing a tuple preserves its
  ordered triple, hence has positive sign. Each touched child is
  fixed by the walk positions. The missing-child primitives depend
  only on that piece. Uniqueness up to label potentials follows
  because the surviving cusp generators form an abelianization
  basis. Reference prefixes telescope under transport, so \(C_k\)
  transforms by the sign alone for matched tuples. A common
  reference per label cancels around every triangle. The obstruction
  above excludes having a stabilizer orbit of size \(>0.9m\) for
  every record, since the three large orbits at each triangle would
  intersect. It also excludes exact joint distributions for all
  triangles with the prescribed common marginals.
  The finite-system compactness argument uses only the orbit bound
  \(d\), the number of frequency vectors and the marginal errors
  \(2d/(m-d)\). It remains uniform in \(H\).
* In V §4 fix \(q\) composing parents by centered pairs and then
  \(t\) records by their entries. This costs at most \(2q+4t\)
  fixed cosets in addition to the cut. The geometric charging for
  the \(0.9m\) splits and the subsequent orbit gains gives
  \(t\le 11r/M_0+1\) for \(r\) children and V's threshold \(M_0\).
  The product count of choices uses conjugacy of stabilizers in
  the ambient group. Even if tuples from different lists coincide,
  each member of the resulting set splits fewer than \(A\) current
  orbits in that case, giving multiplicity at most \(A^k\) for
  \(k\) lists as in V. Thus \(\log W\ge2r/M_0-4C(q+2)\) after
  increasing \(C\) to absorb the fixed cut cost. Fixing pairs for
  large parents and their children now costs \(O_x(1+\log W)\).
* The remaining recursion applies to the actual rooted tree of
  \(J\). At a hyperbolic parent the incoming torus has linear action
  \(\pm I\) by its two inclusion kernels. Rigidity and the abelian
  translations of index at most two bound the permutation order
  on a child orbit of size \(d\) by \(2d^2\). Composing orbits
  now have bounded size. The weighted subtree color count therefore
  has the two lower bounds \(Z_w\) and \(Z_w^d/m_O\) of V §4.2.
  Its induction gives a positive uniform lower bound per vertex
  on the logarithm at the root. Applying the encoding estimate to
  nonroot subsets proves \(j\le C_x(1+\log W)\) for the number
  \(j\) of pieces of \(J\).

## Anchors, compression and constants

Projected letters and \(P\) generate \(G\). For each lifted cutting
edge a group element at the far endpoint moves it and sends \(L_0\)
across it. A concatenation of translated generator segments must
therefore use that edge. Choose covering anchors as in II §5.1,
keeping the first one, for \(1\le s\le j\).

An automorphism fixing their directed cosets fixes every quotient
tree position along the walks. At each anchor separately a deck
correction fixes its segment. Torus signs propagate from the positive
outer sign along it. At a hyperbolic turn the lifted rigidity isometry
centralizes the incoming cusp translations and fixes a second cusp,
so is the identity. At a Seifert turn the fiber common to the two
stabilizers forces equal signs. Thus all signs are positive. Conjugate
once by a meridian power to fix the first segment. The noncomposing
root argument of II §5.3 now fixes the root group and all incident
edges. For each other anchor the second edge forces the left meridian
power to vanish, and applying the same argument to its inverse kills
the right power. This fixes every segment simultaneously. The graph
of turns on boundary components is connected at each visited piece
by the parent-to-child walks. II §5.2 then gives trivial outer base
action at composing pieces. The two fixed cusps remove inner ambiguity
and boundary signs exclude fiber shears as in II §5.3. The visited
stabilizers generate \(G\) by the connected union and backtracking
argument there. Undoing the one correction preserves every \(U\)-double
coset. This reasoning uses only the based action and geometric tree
action already obtained.

On the actual \(n\)-crossing diagram use the incidence graph and
separator of V §5 at scale \(M\), giving \(O(1+n/\sqrt M)\) runs,
patches and exceptional disks. Start with the II presentation of
\(\Gamma(B)\), impose each inactive substitution with \(|a|\le1\)
and meridian exponent modulo three, then identify active generators
within a patch if their actual images in \(\Gamma(J)\) agree. These
are extra quotient relations. They hold after projection, so eliminating
names gives an intermediate group \(Q\) of the required kind.

For an internal relation two directed active labels at a corner allow
at most nine target values each. After choosing signs, positions and
bounded peripheral factors, the third value is forced in \(\Gamma(J)\).
For each sign there is at most one such active name in the patch.
An inactive occurrence has boundedly many words. With at most one
active occurrence the same equation bounds the word count outright.
This uses equality in the target, without requiring equality in the
original group.

Let \(a_i\) count distinct ordered pairs in run \(i\) as in V. For
any \(q\) runs with positive counts select one pair independently in
each. Include the anchors and flag their directed starts. Mark selected
starts with unary multiplicity. Reading from the first anchor groups
the selected starts into consecutive pairs in the fixed order of the
chosen runs. Capping preserves this order. Equal decorated parts with
the same flags give one comparison fixing all anchor labels, hence all
chosen pairs. Therefore
\[
                 \sum_{i\ {\rm chosen}}\log a_i
                     \le\log W+C_x(s+q).
\]
Taking only runs above a sufficiently large constant threshold leaves
\(O_x(s+\log W)\) such runs, each with \(O(M)\) pairs. This gives
\(O_x(1+n/\sqrt M+M(1+\log W))\) words and names after duplicate
internal words are discarded. Retain all exceptions and use cut
incidence ports exactly as in V. The contracted plane graph has
\(O(1+n/\sqrt M)\) edges and each patch has \(O(M)\) local entries.
The total bit length is
\[
               O_x\!\left((1+n/\sqrt M+M(1+\log W))\log(2M)\right).
\]
Choose \(M\) large, then \(\delta\) small, both independently of \(H\),
to make the length at most \(\eta n/(2\log 2)\) for large \(n\).
For fixed \(H\) there are only polynomially many possible residual
multisets. Each multiplicity is \(O(n)\), already by additive Seifert
genus and the Seifert surface of the drawing. Multiplying the string
count by this polynomial and eight gives the claimed bound.

This verifies the assigned implication starting at the volume hypothesis.
Construction of the high-volume factor, packing and charging are separate
steps. The counting theorem by itself does not settle the unknot question
or produce any new prime unit.
