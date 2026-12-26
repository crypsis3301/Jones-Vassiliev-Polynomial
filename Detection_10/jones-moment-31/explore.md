# Explorer, round 31

The target and baseline are in [target.md](target.md). I read the target and
skill first. My independent route is to use the punctured torus directly.
Shrink the vertex disk of a genus-one Seifert surface. Its two bands then
form a framed two-string tangle with an interlaced attachment at the disk.
Fuse the oppositely directed sides of each band into the trivial and
adjoint channels. The four terms for the fundamental boundary should
involve two individual third colors and an adjoint two-string tangle
evaluated against a fixed crossing at the disk. The Alexander-one condition
allows the two self-framings to be zero, with the off-diagonal pairing
fixed. Test whether the equality for the boundary isolates the adjoint
two-string channel, and whether unitarity gives a rigid equality case.
The risk is that knotted bands require intermediate cups and caps, so that
their colored tangle is not itself a unitary braid operator.

## Reduction for every surface in the question

The following is an internal proof candidate. The reference for separate
bands is [Note 15](../../Detection_9/jones-moment-15/satellite15.tex), especially its
discussion of the rotated parallels. Here the two strips can be entangled.
Use the generic Kauffman bracket with loop value $d=-u^2-u^{-2}$, variable
$q=u^{-4}$ and fundamental braid $uI+u^{-1}e$. Set $D=d^2-1$ and $Q=q^2$.

Take a framed pure two-string link $S$ in a rectangle, viewed as a ball.
Give its individual closures zero framing and the two-component closure
linking zero. Above it place one positive exchange of the **bands**, with
each band carrying its ordinary ribbon framing. Thus the two strips
connect opposite corners of the rectangle. At the four corners attach
their ends to a disk in the complementary ball whose boundary follows
the rectangle. The arcs of the disk between successive corners are the
remaining parts of the boundary knot. Call the knot $K(S)$. The diagram
of the disk here means the four arcs running around the outside, with the
disk itself on the other side of the separating sphere. The untwisted
reference $K(I)$ is an unknot. Draw the doubled exchange as a grid of two
horizontal and two vertical strands, the horizontal pair passing above
the vertical pair. The four outside arcs make the four corner crossings
removable curls. Equivalently either core
on the surface bounds a compression disk on its free side in this
one-exchange picture.

This model covers every genus-one Seifert surface with Alexander polynomial
one. Indeed its Seifert matrix $M$ has determinant zero by the coefficient
of $t^2$ in $\det(tM-M^{\mathsf T})$. Choose a primitive right kernel vector,
complete to an oriented basis, and use the fact that the skew part is
unimodular. In this basis one off-diagonal entry is zero and the other
is $\pm1$. Adding a multiple of the first vector to the second kills its
diagonal entry. Interchanging the two vectors and negating one, if
necessary, realizes either choice of the zero off-diagonal entry for a
fixed skew form. Oriented bases are realized by homeomorphisms of a
punctured torus, since twists around a standard pair act by elementary
matrices generating $\mathrm{SL}_2(\mathbb Z)$. Use the corresponding
disk and two strips. In the reference picture the cores cross once at
the disk and once outside. The two choices of push-off at the disk give
linking numbers zero and $\pm1$, and both self-linkings vanish. Match
this matrix by the basis choice just made. Removing a small ball around
the disk leaves two ribbon arcs in a ball. Factor off the prescribed
exchange at the ends by inserting its inverse and itself. The rest is
a pure string link. Compared with the reference picture its two changes
of diagonal entries are the individual framing changes, and its two
changes of mixed entries are both the linking of this string link, up to
the same orientation sign. This follows by summing crossings in the
string link box, with the fixed disk and exchange unchanged. Thus all
three changes vanish. Conversely the conditions on $S$ preserve the
reference Seifert form. Stacking $m$ copies preserves them as well.

Let $A,B$ be the reduced third colors of the individual closures and
$C$ that of the plat joining the two top ends and the two bottom ends
of $S$. All have zero framing, since for the plat the mixed writhe
changes sign and its sum is zero. Let $T$ be the scalar on $f_2$ of
$S$ colored on both strings by $f_2$, the two-strand Jones–Wenzl
projector. Here we use the multiplicity-free decomposition
$f_2\otimes f_2=f_0\oplus f_2\oplus f_4$ over $\mathbb Q(u)$.
The scalar on $f_0$ is $C$ by closing with the coevaluation and
evaluation of $f_2$ and dividing by $D$. Then for all $m\ge1$,

\[
 V_{K(S^m)}=1+\frac{D}{d^2}
 \left(A^m+B^m-1+Q C^m-(1+Q)T^m\right).                 \tag{1}
\]

**Proof.** The surface framing on its boundary is zero. Thus normalize
the bracket of the doubled tangle with the four outside arcs by $d$.
Decompose each doubled string into $f_0$ and $f_2$ using $e/d$ and
$I-e/d$. This works through cups and caps by naturality of cabling a
framed tangle with an object split as a direct sum. Since $S$ is pure,
the four blocks are preserved, and stacking raises their scalars to
powers. The two vacuum choices together contribute $1/d^2$, since the
exchange on vacuum is trivial and the disk connects the four small cups
into one circle. With the first string in vacuum and the second left
unsplit at $S=I$, the vacuum moves freely past the other string and
the two remaining parallel strands close separately. There are two loops
and a factor $1/d$ from the vacuum projector, giving normalized value
one. This and its reflection give $D/d^2$ for either individual adjoint
choice at the identity.

On the double adjoint block the top two middle fundamental endpoints
are joined by a disk arc. This kills the $f_4$ summand even after the
exchange, which acts by a scalar on each simple summand. On $f_0$ the
exchange has eigenvalue $u^{-8}=Q$, by the inverse twist on $f_2$
(equivalently bend one of the two ribbons over the cup). Before that
exchange the vacuum projector in this block is $ww^*/D$, where the
top vector $w$ on the four fundamental endpoints is
\[
 (14)(23)-d^{-1}(12)(34).
\]
Indeed this is the nested cup projected by $f_2$ on each pair,
with squared bracket $d^2-1$. The disk cap $(23)$ gives
$(d-d^{-1})(14)$ at both ends, leaving one outside loop. Hence the
normalized coefficient including the exchange is
$Q(d-d^{-1})^2/D=QD/d^2$. The last coefficient follows by setting
$S=I$, since the four known contributions and this coefficient sum to
one. This proves (1).

As a check, tying the strips separately gives $C=T=AB$, hence
$V_{K(S)}=1-(D/d^2)(A-1)(B-1)$, recovering the zero condition for
Note 15's construction. For an arbitrary $S$, (1) also determines
$T$ from ordinary knot and third-color polynomials, so in particular
it is regular at $u=1$.

The auxiliary [explore.py](explore.py) composes the four fundamental
crossings and the projectors by gluing planar pairings. It obtains the
middle projector by subtracting the vacuum and the recursively constructed
$f_4$ from the double adjoint projector. The predicted coefficients and
their total passed exact checks at $u=2,3/5,1$ with the sole argument of
the script set to that value. These sample checks supplement the proof.

## Three powers force equality for every power

For the same $S$ the following are equivalent.

1. Three distinct positive integers $m$ give ordinary Jones polynomial
   one for $K(S^m)$.
2. $C=T$ and $\{A,B\}=\{1,T\}$ as multisets.
3. Every positive integer $m$ gives ordinary Jones polynomial one.

Only the first implication needs proof. Work in rational formal series
in $h=u-1$. Write
\[
 a=A-1,\quad b=B-1,\quad c=C-1,\quad t=T-1,\quad
 z=t-c,\quad s=a+b,\quad p=ab.
\]
All four increments have order at least two. For $A,B,C$ this follows
from the standard vanishing of the linear term of normalized knot
colors. One elementary justification is that a crossing difference
of fundamental ribbons is divisible by $h$, also after zero-framing
correction, as is the difference for their fixed cables by telescoping.
Projector denominators for $f_2$ and dimension denominators are units
there. Thus the linear coefficient has zero second crossing difference,
so its first crossing difference depends only on the one-double-point
knot up to crossing changes elsewhere. This is the single chord case,
realizable by a kink, where it vanishes. At $u=1$ the constant is one
by crossing changes and normalization. Now (1) for $m=1$ gives the
same order bound for $t$.

Put $M_j=a^j+b^j+Q(t-z)^j-(1+Q)t^j$ for $j\ge 1$. The three equations
from (1) are $\sum_{j\ge1}\binom{m}{j}M_j=0$. The matrix with rows
indexed by the three $m$ and columns $j=1,2,3$ is invertible by
Vandermonde after factoring out $m$. Thus the equations can be written
\[
 R_i=M_i+\sum_{j\ge4} r_{ij} M_j=0,\qquad i=1,2,3,
\]
with fixed rational constants and finite sums. In the following
intermediate calculation regard $t,z$ as independent variables over
$\mathbb Q[[h]]$. Each $M_j$ is a polynomial in $s,p,t,z$ homogeneous
of weight $j$ when $p$ has weight two and the others weight one.
At zero, $R_1,R_2$ have invertible Jacobian in $s,p$ with diagonal
$1,-2$. They solve uniquely in formal series as
\[
 s=t+Qz+O_4,\qquad p=\tfrac12 Q(1+Q)z^2+O_4,
\]
where $O_k$ here means total degree at least $k$ in $t,z$. Indeed $p$
has no linear term, and substitution into the displayed equations gives
these orders. The solutions specialize to the original $s,p$ by the
same uniqueness in the $h$-adic ring.

Both displayed remainders are divisible by $z^2$. To see this, take
$s=t+Qz,\ p=0$ modulo $z^2$. Every $M_j$ then vanishes by the binomial
formula, and formal uniqueness applies in this quotient too. The same
argument gives $z^2\mid R_3$ after solving. Its cubic term is obtained
from $a^3+b^3=s^3-3sp$, giving
\[
 R_3=z^2\left(\tfrac12 Q(1+Q)\big(3t-(Q+2)z\big)+O_2\right).
\]
If the actual $z$ is nonzero, the second factor vanishes and the formal
implicit-function theorem gives $t=(Q+2)z/3+O(z^2)$, with coefficients
regular in $h$. Consequently
\[
 (a-b)^2/z^2=(s^2-4p)/z^2
 =-2(Q+2)(Q-1)/9+O(z).
\]
The first term has order exactly one because $Q=u^{-8}$. The error
has order at least two. A square in $\mathbb Q((h))$ cannot have odd
order, a contradiction. Thus $z=0$ and the uniqueness just proved
gives $s=t,\ p=0$, as claimed.

In particular, if either component has nontrivial third color, every
three-power example forces the other component to have third color
one and the plat to have precisely the first component's third color.
If both components have nontrivial third color, at most two powers can
work. These are conditional structural conclusions, with no exclusion
claimed against the earlier filters on individual knots.

**Two powers.** If even one of $A,B$ equals one, *two* distinct successful
powers suffice for the same conclusion as three. More generally, two
successful powers with $A,B\ne1$ force $(A-1)(B-1)$ to be a square in
$\mathbb Q[[h]]$. Indeed the first two columns for the two powers are
invertible and the same argument yields $R_1,R_2$ with errors starting
at $M_3$. The modulo-$z^2$ calculation is unchanged. Hence
$p=z^2(Q(1+Q)/2+O_1)$, whose parenthesis specializes to a series
with constant term one and admits a rational formal square root. If
$p=0$ this forces $z=0$, and formal uniqueness again gives $s=t$.
In particular, nonzero products with odd order or nonsquare leading
coefficient rule out any second success.

## Gap at one power

The general equality for one surface only gives
$A+B-1+QC=(1+Q)T$. No other power is supplied by the hypothesis.
Even the completely separated case would require excluding nontrivial
knots with $J_3=1$, by Note 15's incompressibility argument. In the
entangled case a lone equality allows cancellation involving the
adjoint scalar $T$. Formal data $A=B=1+x$, $C=1$, $T=1+2x/(1+Q)$
with nonzero $x$ of order two satisfy it, and are not asserted to be
realizable by a string link. A unitary category at a root of unity does
not supply unitary scalar actions of arbitrary string links, since even
a local knot multiplies a color by its reduced polynomial. In addition,
the $f_4$ scalar of $S$ has vanished from (1), while on coloring the
boundary by $f_2$ its two parallel sides allow $f_4$ already on each
individual band. No implication $V=1\Rightarrow J_3=1$ or unknot
detection is proved here.
