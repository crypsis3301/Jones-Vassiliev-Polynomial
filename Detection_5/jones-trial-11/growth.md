# A sixth-root test for simultaneous Jones-unit twists

Starting point is Detection_4 at `dcdfcce1e3889396c889ecd871b7abbe9cff4740`, especially
[the filling theorem](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/dcdfcce1e3889396c889ecd871b7abbe9cff4740/Detection_4/02-filling.tex)
and [the coedge formula](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/dcdfcce1e3889396c889ecd871b7abbe9cff4740/Detection_4/02a-directions.tex).
The target is whether every classical knot in $S^3$ with $V=1$ is unknotted.
I do not settle this, or even rule out positive growth. I obtain an exact
integer cancellation test for every candidate line. A geometric example
below separates it from the full Alexander polynomial along the line and
the fourth-root Jones test on the entire grid.

## The condition

Start at a unit and mark $r$ disjoint antiparallel two-strand twist sites.
Use signs with full-twist multipliers $u_i=t^{2n_i}$. Write
$V_{K(n)}(t)=F(t;u_1,\ldots,u_r)$, with $F$ multiaffine, by the
turnback projectors in the starting notes. Its coefficients are regular
at $\omega=e^{\pi i/3}$ since the loop value there is $-\sqrt3$.
Take a Seifert surface with the sites in bands and coedges $p_i$.
A diagram exposing the sites with an inverse pair at each zero strip
supplies such a presentation, or one can use any such band surface directly.
With $P$ the column matrix of the coedges, $Q$ the symmetrized Seifert
form and $\epsilon$ the common twist sign, set

$$
Q(n)=Q+2\epsilon P\operatorname{diag}(n)P^T,\qquad
H=P^TQ^{-1}P .
$$

The first identity follows by counting signed passages through the
bands. The base determinant has modulus one, so $H$ is integral.
In the next definitions reduce the matrices modulo three. Put

$$
C=\operatorname{im} H\subset\mathbb F_3^r,\qquad
q(Hy)=y^THy,\qquad W_v(c)=\sum_{i:c_i\ne0}v_i\in\mathbb Z .
$$

The quadratic form $q$ is well defined and nonsingular on $C$, as
one sees by quotienting the domain of $H$ by its radical.
Use $\zeta=\omega^2$ and $\beta=(2\epsilon)^{-1}\in\mathbb F_3$.

**Theorem.** For any integral vector $v$ one has

$$
F(\omega;z^{v_1},\ldots,z^{v_r})
=\frac{\sum_{c\in C}\zeta^{\beta q(c)}z^{W_v(c)}}
       {\sum_{c\in C}\zeta^{\beta q(c)}}. \tag{1}
$$

If $V_{K(mv)}=1$ for all integers $m$, then at every nonzero integer
$w$ the set of vectors of weight $W_v=w$ has **equal numbers** of
vectors of quadratic value $0,1,2$. Equivalently the corresponding
projective points can be partitioned into triples with all three values.
In particular each such fiber has size divisible by six. These conditions
are equivalent to the specialized identity in (1) being one.

The weight in this assertion is integral even when all the rates have
the same residue modulo three. Merely evaluating the actual knots at
$\omega$ tests the right hand side only at $z^3=1$.

### Proof

For a symmetric matrix $B$ over $\mathbb F_3$ set
$G(B)=\sum_x\zeta^{\beta x^TBx}$, with $x$ ranging over its whole
coordinate space. Diagonalization gives a factor $3$ per zero and
$\pm i\sqrt3$ per nonzero diagonal entry. Write $b(n)$ for the
nullity of $Q(n)$ over $\mathbb F_3$. By
[Rolfsen's presentation of the first homology of the branched double cover](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/rolfsen.pdf#page=225)
by the symmetrized Seifert matrix, and
[Lickorish and Millett, Theorem 3](https://web.math.ucsb.edu/~millett/Papers/1986Millett6LickorishCommMathHelv.pdf#page=2),
both

$$
A(n)=V_{K(n)}(\omega),\qquad B(n)=G(Q(n))/G(Q)
$$

belong to $\{\pm(i\sqrt3)^{b(n)}\}$. Here the Gauss sum ratio uses
that the base is nonsingular. Only the sign ambiguity remains.

On every coordinate line, with the other integer arguments fixed, each
of $A,B$ has the form $a+b\zeta^{n_i}$. For $A$ this follows from
$F$. For $B$ it follows from $(p_i^Tx)^2\in\{0,1\}$ and the choice
of $\beta$. Hence each triple of consecutive values satisfies
$X_0+\zeta X_1+\zeta^2 X_2=0$. Two such triples that agree up to
individual signs must agree up to a common sign. Otherwise adding or
subtracting the equations isolates a single nonzero term. Thus
$A/B$ is constant along each axis and equals one at the origin.

Consequently interpolation in the independent $u_i$ gives

$$
F(\omega;u)=G(Q)^{-1}\sum_x
 \zeta^{\beta x^TQx}\prod_{i:p_i^Tx\ne0}u_i .
$$

Group by $c=P^Tx$. If $c\notin C$, there exists $y\in\ker H$
with $y^Tc\ne0$, since $H$ is symmetric. Translation by $Q^{-1}Py$
fixes that fiber and multiplies its sum by $\zeta^{2\beta y^Tc}\ne1$,
so it vanishes. For $c=Hy$, the same translation from the zero fiber
introduces the constant factor $\zeta^{\beta y^THy}$. Evaluation at
$u=\mathbf1$ normalizes the common factor, giving (1).

A genuine unity line gives the Laurent identity $F(t;z^v)=1$
*before specialization*, by infinitely many distinct substitutions
$z=t^{2m}$ over the rational function field. At the sixth root,
each nonconstant coefficient of (1) vanishes precisely when all
three counts agree, by $1+\zeta+\zeta^2=0$. When they do, the constant
is fixed by $z=1$. Nonzero vectors pair under negation. This proves
the theorem.

## Consequences for the active columns

First freeze all sites with $v_i=0$, removing their columns from $P$
and recomputing $H$ on the remaining sites. Assume the line consists
of units. Ignore zero columns of $H$ modulo three. Group its other columns if
they agree up to sign, writing $s_j$ for each class sum of rates.
Zero columns never contribute to the weight.

* Let $k$ be the rank modulo three. There must be at least $3^{k/2}$
  vectors in $C$ of weight zero, since their phase sum is the whole
  Gauss sum, of that modulus. In particular if no nonempty subset of
  active rates sums to zero, $3$ divides **every** entry of $H$.
  The zero-weight vectors span dimension at least $\lceil k/2\rceil$.
  If $k$ is even and their span has dimension exactly $k/2$, they
  comprise the entire span and all phases there agree with that of the
  origin. Hence this span is totally isotropic. Equality of weights
  on the entire span then forces the rates to sum to zero on each
  class of proportional nonzero coordinate functionals restricted to
  that span. Indeed the functions $\mathbf1_{\ell(c)\ne0}$ for
  distinct projective functionals $\ell$ are linearly independent
  since the character expansion below has disjoint nonconstant
  frequencies.
  A sharper count follows when $G_q=\sum_{c\in C}\zeta^{\beta q(c)}$
  is not positive real. Write $N_j$ for the number of zero-weight
  vectors of phase $\zeta^j$. When $k$ is odd,
  $G_q=\pm i\sqrt3\,3^{(k-1)/2}$, so $N_1+N_2=2N_0$ and
  $|N_1-N_2|=2\cdot3^{(k-1)/2}$. This requires at least
  $3^{(k+1)/2}$ zero-weight vectors. For $G_q=-3^{k/2}$ one has
  $N_1=N_2=N_0+3^{k/2}$, requiring at least $3+2\cdot3^{k/2}$
  since $N_0\ge1$.
* In any rank, $\sum_{H_{ii}=1\bmod3}v_i$ and
  $\sum_{H_{ii}=-1\bmod3}v_i$ must both vanish as **integers**.
  To check this, differentiate at $z=1$ in the Gauss sum over $x$.
  Insert
  $\mathbf1_{a\ne0}=(2-\zeta^a-\zeta^{-a})/3$.
  Completing the square gives the normalized contribution
  $\frac23(1-\zeta^{-H_{ii}/(4\beta)})$ at coordinate $i$.
  The two nonzero possible contributions are independent over $\mathbb Q$.
* In rank one, the unique $s_j$ must vanish. Indeed there is just
  one projective point. In rank two with anisotropic $q$, **every**
  $s_j$ must vanish. In split rank two they must all vanish except
  possibly one class with $H_{ii}=0\bmod3$. Each of these descriptions
  is necessary and sufficient for (1) to equal one at that rank.

For the rank-two assertion include all four possible column directions,
assigning absent classes sum zero. The bilinear form of $q$, normalized
by dividing its polarization by two, pairs $c$ against $He_i$ to
give $c_i$. Hence on the projective line perpendicular to direction $j$
the weight is $S-s_j$, where $S=\sum s_j$. For an anisotropic form
there are no isotropic points, so all weights are zero, forcing
$S=4S$ and all sums zero. A split plane has two isotropic points
and one point of each nonzero value by writing the form as a product
in suitable coordinates. If any weight is nonzero then exactly three
points share it and the fourth is isotropic of weight zero. Its
perpendicular direction is itself and its sum is $S$, leaving three
equal sums adding to zero. The converse follows by the same count.

**One rate of the minority sign.** Let $p$ and $m$ denote the counts
of positive and negative rates on exact support. The rational rank of
$H$ is at most $2\min(p,m)$. Indeed with $D=\operatorname{diag}(v)$
the matrix determinant lemma gives $\det(I+2n\epsilon DH)=1$ by
constancy of the determinant on the whole line. Thus $DH$ is nilpotent.
The real symmetric matrices $D^{-1}+tH$ are nonsingular for every real
$t$, so they have fixed inertia $(p,m)$. Positive and negative definite
subspaces of $H$ retain their signs for large positive $t$ and reverse
them for large negative $t$, giving the bound. Rank modulo three is
no greater.

In particular, with exactly one negative entry, if $H$ is nonzero
modulo three, some nonempty set of positive entries must sum exactly
to the absolute negative rate. They and the negative entry constitute
one whole projective class of columns modulo three. Any other
nonzero columns must lie in a single isotropic class. In fact the
rank-one and rank-two tests require at least one occupied class of
sum zero, and two disjoint such classes are impossible.

**Finite exceptional indices.** If (1) differs from one, let $L(z)$
be its right hand side minus one. For each $a=0,1,2$, at most
$\operatorname{ord}_{z=\zeta^a}L$ integer indices $m\equiv a\bmod3$
can give units. Indeed multiply $F(t;z^v)-1$ by a fixed power of $z$
to clear negative exponents. Each finite collection of distinct unity
indices gives distinct factors $z-t^{2m}$ over the rational function
field. Their product is monic, so division stays regular at $\omega$
and specialization preserves all those factors with multiplicity.
Powers of $z$ do not affect the three orders. In particular, for
ternary rank one and nonzero class sum there are at most three units,
with no second index divisible by three, since $L$ is a nonzero
multiple of $z^{s_1}-1$.

## A geometric separation from the Alexander and fourth-root tests

The following marking on an unknot has a line with $\Delta=1$ at
every index and $V(i)=1$ even on the full independent grid. Every
single-coordinate subfamily through the origin consists of unknots.
The line passes every numerical sixth-root test at the actual indices,
yet fails (1).

Use a planar disk with five holes, arranged as five disjoint annular
lobes joined by thin strips into a tree. In each lobe attach an
orientable band from its inner boundary to its outer boundary in the
upper half-space. Use $a_i$ for the core loop of this band returning
along a short radial path on the lobe and $b_i$ for the annular core.
Put a full-twist parameter $n_i$ in a narrow segment of the annulus
away from that radial path and the joining strips. Each segment presents
two antiparallel boundary strands. Initially all annuli are flat.

In bases $a,b$, up to transposition, the Seifert matrix can be made

$$
S(n)=\begin{pmatrix}M&I\\0&\epsilon\operatorname{diag}(n)\end{pmatrix},
\qquad
M=ub^T+bu^T,\qquad
u=(1,2,2,0,3)^T,\quad b=(0,0,0,1,0)^T.
$$

Here $b$ without a subscript is the displayed column. To see the
realization, a push toward the lower half-space of each flat annular
core bounds a disk disjoint from all core loops at the origin. The
opposite linking block follows by the single intersection, with signs
chosen by orienting the loops. Start with disjoint unknotted upper
bands, each a short arch, and extend them by untwisted fingers to a
common braid box above the disk, disjoint outside the box and trivial
when the box is the identity. In the box use products of full pure
twists of the fourth band and band $j\ne4$, repeated $u_j$ times
with signs chosen for the indicated linking number. Each generator
is a full twist of a pair joined by an arc missing the other points.
It changes just that pair's linking by one. Use zero individual
framings, transporting ribbon widths without rotation in the braid
box. Thus the upper block is $M$ and deletion of the fourth band,
or retention of just the fourth band, leaves trivial framed arches.
The variable annular segments affect only the last diagonal block.

Whenever $n_j=0$, compress along $b_j$ using its disk just below
the lobe. Cutting the lobe along the core and capping both sides
leaves the upper band attached to the rest at only its outer end
and capped at its inner end by a disk. This is a disk attached along
an interval, so retract it along itself, forgetting that upper band
even if it was braided with the others. The disks and twist segments
for distinct lobes can be taken disjoint. At the origin this gives
a disk. On any coordinate axis it leaves at most one upper band, a
trivial arch of zero framing. Its core with the radial return bounds
the vertical disk under the arch, with interior disjoint from the
surface, since the variable segment is away from the return. Compression
again gives a disk. This also explains why a single-site check at
the origin misses this example.

The intersection basis is symplectic and every $a_i$ has zero
self-linking. Thus the quadratic enhancement has Arf invariant zero
on the whole grid, giving $V(i)=1$ by
[Lickorish and Millett, Theorem 1](https://web.math.ucsb.edu/~millett/Papers/1986Millett6LickorishCommMathHelv.pdf#page=2).
Writing $x=t+t^{-1}-2$, block elimination in
$t^{1/2}S-t^{-1/2}S^T$ gives

$$
\Delta_{K(n)}(t)=\det(I+\epsilon x\operatorname{diag}(n)M)
=1-x^2 n_4(n_1+4n_2+4n_3+9n_5).
$$

For $v=(1,1,1,1,-1)$ this is identically one. The base compression is
$H=-2M$. Modulo three its image has basis $u,b$ and the two nonzero
column classes have rate sums $3,1$. The split plane test fails.
Directly the vectors $su+tb$ give $q=2st\bmod3$, and (1) becomes

$$
1-\frac23(1-z^3)(1-z).
$$

This is one at all $z^3=1$ and is nonconstant. There are at most
four unity indices, at most two in the zero residue class (including
the origin), and at most one in each other residue class.

## Why a class cancellation need not follow in rank three

Consider the same planar construction with seven holes and arbitrary
symmetric integer $M$. Pure twists between upper bands prescribe its
off-diagonal entries, and full twists within those bands prescribe its
diagonal. Compression at the origin still gives an unknot. Take

$$
B=[\,2I_3\mid (1,\pm1,\pm1)^T\,],\qquad
D=\operatorname{diag}(-1,-1,-1,1,1,1,1),\qquad
R^{-1}=\begin{pmatrix}0&1&0\\1&1&0\\0&0&-1\end{pmatrix},
\qquad M=4B^TRB .
$$

The last four columns of $B$ use all sign choices. The rows are
orthogonal for $D$ and each has signed norm zero, so $BDB^T=0$.
Thus $v=\operatorname{diag}(D)$ gives $(DM)^2=0$ and the Alexander
polynomial is identically one along the line. Even diagonal entries
of $M$ imply Arf invariant zero on the entire grid as above. Formal
specialization of $F$ at $i$ is therefore identically one by interpolation
on $\{\pm1\}^7$.

Modulo three, $H=-2M=B^TRB$, so $C=\{B^Tx:x\in\mathbb F_3^3\}$
and $q(B^Tx)=x^TR^{-1}x$. All seven column directions are distinct
and nonzero. For $x$ of support size $1,2,3$ the last four coordinates
of $B^Tx$ have respectively $4,2,3$ nonzero entries. Hence the
only nonzero weight is three on the three coordinate directions in
$x$, where the quadratic values are $0,1,-1$. This passes (1)
exactly with **no** projective class of total rate zero.

This example concerns the simultaneous necessary tests. I do not
claim the seven-site line has constant Jones polynomial. The example
shows why the rank-two conclusion needs more input for general lines.
The accompanying `growth_check.py` checks 11,250 plane examples, sums over
the $3^{10}$ original variables' assignments for the five-site Gauss
sum, and verifies the seven-site matrix and weight calculations.

## Remaining obstruction

The test gives no restriction beyond the determinant when $H$ vanishes
over the integers, in particular on same-sign lines and on a single
site. Nor does a zero class sum modulo the projective grouping prove
that two sites cobound an annulus. It would take an additional
topological argument to turn these necessary conditions into the
reductions in the filling theorem. I have no implication from an
arbitrary positive-growth line to a nonlocal two-arc matching identity,
or from failure of detection to positive growth. These are separate
gaps.
