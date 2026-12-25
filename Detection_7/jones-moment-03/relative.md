# Uniform concentration among minimum resolutions

Researcher A, independent starting approaches before reading project arguments.

For a shadow with n crossings write M for assignments representing knots of
crossing number n and B for the members of M with Jones polynomial 1. The
question is uniform decay of |B|/|M|. A counterexample needs arbitrarily large
shadows with |B| at least a fixed positive fraction of |M|. A single knot
undetected by Jones would not by itself furnish such a sequence.

I first considered comparing B to the adequate assignments using cyclic flats
of the Tait graph. For instance, at a trivalent vertex a mixed coloring
necessarily gives a bridge in one color. A connected cubic Tait graph therefore
has just the two alternating assignments among the two-sided adequate
assignments. This makes any unrestricted anti-concentration estimate with
that denominator delicate. A second idea was to use the determinant, which
is a signed spanning-tree sum, after forcing signs on parallel twist blocks by
minimality. A third was to exploit a minimum diagram's tangle restrictions
and try to reassign a tangle in a way forcing minimality of the new diagram.
Preservation of minimality under arbitrary local reassignments has no
initial justification.

## Result after comparison with revision 1cef0bf and the two local papers

Fix a classical shadow with $n>0$ and $M>0$ minimum resolutions. Write $U$
for the number with $V=1$ among these. Let $G$ be the interlacement graph.
Twins are vertices with equal neighborhoods outside the pair, allowing
either mutual adjacency. This is an equivalence relation when equality is
included. Indeed if $i,j$ and $j,k$ are twin pairs then all three internal
adjacencies agree. Each class is a clique or an independent set, and
between classes all or no edges occur. Let $q$ be the number of classes.
Use writhe signs throughout. Here $q$ counts twin classes only. In transfer.tex the same letter counts prime units.

**Proposition.** There is an absolute $C$ such that
$$
 U\le C2^q/\sqrt q .
$$
In fact this bounds the number of class-constant assignments with
$V(-1)=1$ and any prescribed pair $f=[h^2]V(e^h),\ g=[h^3]V(e^h)$.
The same conclusion holds with $|V(-1)|=1$.
If $r$ mutually nonadjacent nonsingleton clique classes have the same
neighbors in $G$ outside the classes, then
$$
 U\le 2^{q-r}
$$
for $r\ge2$. For this last bound even $V(-1)=1$ alone suffices on the
class-constant cube. Fixing all other signs leaves at most one signing of
the $r$ classes. No restriction on the amount of twisting is required.

The [shadow paper at 1cef0bf](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/1cef0bf04425265b9c0c4023190469d831350e9f/02-shadow-bounds/JVP_shadow_bounds.tex)
proves that twins of opposite writhe signs can be removed by a flype and a
Reidemeister II move, after splitting diagrammatic sums if necessary. To
recall why, the four gaps made by the two chords pair into opposite gaps.
Every other chord has its ends in one gap or in opposite gaps, so the two
unions of opposite arcs miss one another in the projection. In a connected
interlacement component the two arcs joining the two crossings in one such
union give either an empty bigon or a two-arc tangle across which to flype.
An isolated chord is nugatory. Thus minimum resolutions are class-constant.
This step is the only use of minimality in the upper bounds.

### The signed determinant determines a collection of signs

View $G$ also as its zero-diagonal adjacency matrix over $\mathbb F_2$.
For bit vectors $d$ of length $n$ there is the identity
$$
 V(-1)=
 \sum_{G+\operatorname{diag}(d)\ {\rm nonsingular}}
 \prod_{v:d_v=0} (\mathrm i\epsilon_v).
 \tag{1}
$$
Indeed use the normalized bracket at $A=e^{\pi\mathrm i/4}$. The loop
factor vanishes. The oriented smoothing at a positive crossing contributes
$-A^{-2}=\mathrm i$ after normalization, and at a negative crossing
$-A^2=-\mathrm i$. The other smoothing contributes one in both cases.
To count state circles assign bits to their arcs. There is a common
jump $x_v$ at the two visits to $v$ as one reads around the original
oriented circle. Equating the first incoming bit to the second outgoing
bit for the oriented smoothing gives $(Gx)_v=0$. Equating the two incoming
bits for the other smoothing gives $(Gx)_v=x_v$. Conversely these equations
and one initial bit specify the coloring. Thus exactly the nonsingular
choices have a single state circle.

Let $A_1,\ldots,A_r$ be as in the proposition with $r\ge2$, and let
$N$ be their common external neighborhood in the full graph. Each size
$m_j=|A_j|$ is odd. For two noninterlacing chords the number of common
neighbors is even, since the two disjoint traversal arcs cut off by
the chords close locally to immersed loops whose mod-two intersection
number on the sphere is zero. This gives $|N|$ even. Each chord has
even degree by the same argument applied to the two loops obtained
by smoothing that crossing. Hence $m_j-1+|N|$ is even.

Within a clique at most one bit of $d$ can equal one, since two would
give identical rows. Retain one vertex, selecting the vertex with bit
one if present. Eliminate the other $m_j-1$ vertices by a Schur
complement. Their block $I+J$ with $J$ all ones is its own inverse in
even size over $\mathbb F_2$. All external columns to that block,
including the column from the retained vertex, are constant. Thus the
Schur correction vanishes because $\mathbf 1^\top(I+J)\mathbf 1=0$.
The retained diagonal is zero or one, with respective weights
$$
 (\mathrm i\epsilon_j)^{m_j},\qquad
 m_j(\mathrm i\epsilon_j)^{m_j-1}.
$$
In the first case there was only one original bit pattern. In the
second there were $m_j$. Two retained zeros from different classes
give equal rows, hence cannot occur. For each fixed outside assignment,
(1) therefore gives
$$
 V(-1)=a\prod_j m_j+
   \sum_j b_j\epsilon_j\prod_{k\ne j}m_k,
 \qquad a,b_j\in\mathbb Z. \tag{2}
$$
The coefficients before taking real parts are Gaussian integers and taking
real parts suffices since $V(-1)$ is real.

For knots $V(1)=1$ and $V^\prime(1)=0$, so $V(t)-1$ is divisible by $(t-1)^2$ in the integral Laurent ring. Hence $V(-1)\equiv1\pmod4$ and absolute determinant one forces the signed value $+1$.

If $V(-1)=\pm1$ is possible the $m_j$ are pairwise coprime. At either
fixed target reduction modulo $m_j$ shows that the multiplier of
$\epsilon_j$ is invertible modulo $m_j$. As $m_j\ge3$ is odd this recovers
one sign uniquely. This proves the second bound. In particular the sizes
of nonsingleton clique classes in any such collection must be distinct
whenever the shadow admits a class-constant determinant-one resolution.

### A linear coefficient of the cubic Jones term

We use the Fourier coefficients and the descending-diagram calculation in
the [same shadow paper](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/1cef0bf04425265b9c0c4023190469d831350e9f/02-shadow-bounds/JVP_shadow_bounds.tex).
Write $w(T)$ for zero, one or two according as a triple spans at most one
edge, a path or a triangle. On the original cube
$$
 f=C_0-\tfrac34\sum_{uv\in E(G)}\epsilon_u\epsilon_v,
 \qquad
 g=\sum_v L_v\epsilon_v-
 \tfrac34\sum_{|T|=3}w(T)\prod_{v\in T}\epsilon_v.
 \tag{3}
$$
These follow by taking mixed skein differences and using mirror parity.
For a vertex $v$ let $d_u$ now denote the signs of the descending
resolution from just before a chosen visit of $v$. Moving the base point
past that visit changes only $v$, with both resolutions unknotted. By (3),
$\sum_{u\sim v}d_u=0$. In the analogous identity for $g$, average
over the two choices of visit. Among the other signs exactly the neighbors
flip, eliminating paths rooted at a leaf. The ordinary sum of products
over all neighbor pairs is $-\deg(v)/2$ by the preceding balance.
The extra copy for triangles remains, yielding
$$
 \tfrac43 L_v=-\deg(v)/2+
   \sum_{\{u,w\}\in E(G[N(v)])}d_ud_w.
 \tag{4}
$$

For two different classes $A,B$ in a collection as above, restricting the
cyclic word to these classes gives, after choosing the cut and numbering,
$$
 a_1\cdots a_m\ a_1\cdots a_m\ b_1\cdots b_l\ b_1\cdots b_l .
$$
Indeed the two visits of every chord missing the entire clique $A$
are in a single gap of $A$. Interlacement within $B$ forces the same
gap for every member. Every member of $N$ has one visit between the two
displayed runs of $A$ and one between the runs of $B$, since it must
interlace every displayed chord. Consequently the descending signs on
$N$ are the same for all first visits in $A$, and simultaneously negated
for the first visits in $B$. Products within $N$ are independent of
the choice of visit even for second visits. Thus
$H=\sum_{\{u,w\}\in E(G[N])}d_ud_w$ is common to the collection.

For $v=a_j$, let $e_i$ be the sign of $a_i$ for descent from the start of
the displayed word. At the first visit to $a_j$ neighbor balance reads
$$
 0= -\sum_{i<j}e_i+\sum_{i>j}e_i+\sum_{u\in N}d_u .
$$
Subtracting consecutive identities gives $e_{j+1}=-e_j$. Odd $m$ gives
$\sum_{u\in N}d_u=0$, and the sum of descending signs on the other
$m-1$ members of $A$ is zero as well. In (4) the cross term vanishes
and the internal neighbor-pair term is $-(m-1)/2$. This gives
$$
 \tfrac43 L_v=-(m-1)-|N|/2+H .
$$

Now fix all signs outside the collection. In the class variables its
members have no mutual edges, so $g$ has degree at most two. Write
$\beta_A$ for its linear coefficient at $A$. A triple entirely inside
$A$ contributes with weight two, and one member of $A$ together with
two fixed vertices has total weight times sign product independent of
the choice of that member or class. A member of $A$ with two members
of a different class in the collection is isolated in that triple.
Therefore
$$
 \frac{4\beta_A}{3m}
  =D-(m-1)-\frac{2}{m}\binom m3
  =D-\frac{m^2-1}{3} \tag{5}
$$
with a common $D$. In particular $g$ cannot be constant on any face
leaving two such classes free if a determinant-one resolution exists.
To see this one may fix every remaining sign except the two in question,
then apply (5) just to that pair. Only existence of a determinant-one
resolution somewhere on the class cube is needed for distinct sizes.

### Uniform count

Take a maximum matching of size $k$ in the graph of classes. Every
matching edge gives a nonzero mixed coefficient of $f$, namely
$-3m_im_j/4$. If $k\ge q/40$, fixing fewer than $k$ signs cannot make
$f$ constant. [Kwan and Sauermann, Theorem 1.1](https://arxiv.org/pdf/2312.13826#page=3)
bounds the mass of any value of a degree-at-most-two polynomial of fair
signs by $C_1/\sqrt k$ under exactly this nonconstancy condition.

Otherwise the $2k$ matched vertices cover all edges. The remaining
$q-2k$ classes form an independent set $I$. They have at most $8k+1$
distinct neighborhoods. To see this, retain just one chord from each
class, draw the noncrossing chords of $I$ in a disk, and mark the $4k$
endpoints of the cover chords on the boundary. In the dual tree of the
noncrossing subdivision, a chord gives an edge whose removal partitions
the marked points. The partition determines its neighbors. Prune unmarked
leaves and suppress unmarked degree-two nodes. Deleted edges gave only
the empty neighborhood and suppressed paths give just one partition each.
With at most $4k$ marked nodes, the reduced tree has at most $8k$ edges
by the degree sum. This also covers no marks by allowing just the empty
neighborhood.

Fix the cover signs. On $I$, $g$ has degree at most two by (3). Within
each neighborhood at most one class is independent internally (including
singletons), since two such classes would have merged as twins. By (5)
at most one nonsingleton clique per neighborhood can remain free on
any face making $g$ constant, provided some class-constant assignment has
determinant one. If none exists there is nothing to prove. Thus fixing
$g$ requires specifying at least
$$
 q-2k-2(8k+1)=q-18k-2
$$
variables. For $q\ge 8$ and $k<q/40$ this is at least $q/4$.
Apply the same quadratic theorem conditionally and average over the cover
signs. Enlarging the constant handles smaller $q$. This finishes the proof.

## Bounds on the conditional fraction and the remaining gap

Let $\mathcal M\subseteq\{-1,1\}^q$ consist of the actual minimum
assignments and $M=|\mathcal M|$. For a set $F$ of classes write $t_F(y)$
for the size of its fiber in $\mathcal M$ with outside signs $y$. Define
$L_F$ to be the smallest of the following applicable ceilings.

* Always allow $2^{|F|}$.
* If the induced class graph on $F$ has a matching of size $k_F>0$, allow
  $C_1 2^{|F|}/\sqrt{k_F}$ by (3) and the quadratic theorem.
* If $F$ is independent in the class graph and has $b_F$ different full
  neighborhoods among its nodes, allow $C_1 2^{|F|}/\sqrt{|F|-2b_F}$
  when the denominator is positive, by (5) and the quadratic theorem.
* If $F$ consists of the nonsingleton clique classes of a single
  repeated neighborhood as in (2), with $|F|\ge2$, allow one.
* For the full set of classes allow $C2^q/\sqrt q$.

Each ceiling holds for every assignment outside $F$. Thus there is the
direct conditional estimate
$$
 \frac UM\ \le\ \min_F \frac1M
  \sum_{y:t_F(y)>0}\min\{t_F(y),L_F\}.
$$
The same proof allows different free sets on disjoint cylinders partitioning
the class cube. For a repeated neighborhood the right side is at most
the number of distinct outside patterns occurring in $\mathcal M$, divided
by $M$. This can save even when $M/2^q$ is exponentially small.
In particular, if $U/M\ge\eta>0$, each such neighborhood has mean
nonempty fiber size at most $1/\eta$ under uniform outside patterns.
Also $M\le (C/\eta)2^q/\sqrt q$. These restrictions strengthen the
joint bound in [the earlier paper](../jones-moment-02/shadows.tex)
when many crossings collapse. For example an unbounded $q\le n/2$
allows exponentially smaller $M$ than the earlier $2^n$ normalization.
When $q=n$ the earlier superpolynomial joint bound is stronger for the
full cube.

The estimates use only the determinant and the first two possibly
nonzero Jones coefficients. They omit the signature constraint and
give no new exclusion of an individual knot passing those three tests.
The triangle argument in [the counting paper](../jones-moment-01/moment.tex)
optimizes over diagrams of the same knot, so its white-triangle sign
restriction cannot simply be imposed on every minimum resolution of a
given shadow.

**Verdict.** Uniform decay among minimum resolutions remains open. None
of the arguments controls how small the nonempty fibers may be. In
particular all the estimates allow a sparse set of minimum resolutions
containing a mirror pair of exceptional signings. They also give no
vanishing bound from the number of crossings alone when $q$ stays
bounded. The independent adequate-diagram strategy at the start has
no general lower bound overcoming these losses. The proof above is a
self-reviewed partial result, based on the indicated archive formulas
and the stated quadratic theorem.
