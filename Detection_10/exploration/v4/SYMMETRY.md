# Threefold symmetry of a six-point plat

Number six equally spaced points around the equator of a ball. Let $\lambda$
advance them one step by rotation and let $\rho=\lambda^2$. A *trivial
three-string tangle* consists of three arcs simultaneously parallel to
disjoint arcs on the boundary. We retain the boundary marking, so distinct
trivial tangles need not be isotopic relative to the boundary. Call $T$
*symmetric* if $\rho T$ is isotopic to $T$ relative to the boundary.
This requires no invariant choice of the three parallelism disks.

**Theorem.** The projective bracket distinguishes symmetric trivial
three-string tangles up to isotopy relative to the boundary. If two
such tangles on the same marked sphere glue to a knot, its normalized
Jones polynomial is one only if it is an unknot.

In fact we obtain a span formula. The same proof gives a test on a single
tangle, which rules out geometric symmetry for any realization of the
candidate below. The distinction between symmetry of a tangle and symmetry
of its bracket is essential.

## An invariant family of three boundary arcs

A meridian is an essential simple closed curve on the six-punctured
sphere bounding a properly embedded disk in the ball disjoint from $T$.
Here essential excludes both null-homotopic and peripheral curves.
A trivial tangle has meridians, for example the boundary of a small
neighborhood of one of its three boundary arcs. More precisely, push
the interior of the neighborhood past the corresponding strand in its
parallelism collar. Each side of any meridian has an even number of
endpoints, since the disk separates the ball and misses the strands.
Thus the split is two and four.

Use the complete hyperbolic metric in the conformal class of the punctured
round sphere. The rotation $\rho$ is an isometry. Essential simple closed
curves have unique length-minimizing geodesic representatives in their
isotopy classes, and only finitely many closed geodesics have length
below any fixed bound. See [Farb and Margalit, Chapter 1, Propositions
1.3, 1.6 and 1.10](https://euclid.nmu.edu/~joshthom/teaching/ma589/farbmarg.pdf)
and [Closed geodesics and their intersections, Theorem 2.21](https://pranav.ksom.res.in/notes/teichmuller/1-03-closed-geodesics).
The meridian property is unchanged under isotopy in the punctured sphere
by extending the motion into a collar away from $T$. Choose a shortest
geodesic meridian $c$ of length $L$. Since $T$ is symmetric, the two
rotates of $c$ are shortest geodesic meridians too.

**Two distinct shortest geodesic meridians are disjoint.** Suppose two
of them meet, and put their bounding disks $D,D'$ in transverse position.
Discard circle intersections by taking a circle innermost on $D'$,
replacing the subdisk it bounds in $D$ by a displaced copy of that
innermost disk, and repeating. This does not change either boundary or
introduce intersections with $T$. The remaining intersection arcs cut
$D'$ into disks. At least two outermost pieces have boundaries consisting
of one intersection arc and a subarc of $\partial D'$. Their boundary
subarcs have disjoint interiors, so one such subarc $\xi$ has length at
most $L/2$. This includes the case of a single intersection arc.

Glue that piece to the half of $D$ cut off by the same intersection arc
whose boundary subarc $\eta$ on $\partial D$ is shorter, choosing either
in a tie. This gives an embedded disk missing $T$ with simple boundary
$\xi\cup\eta$ of length at most $L$. The loop cannot be null-homotopic,
since otherwise the two geodesic segments would lift to segments with
the same endpoints in the hyperbolic plane and hence coincide. It cannot
be peripheral by the even split for a disk missing $T$. Rounding the
transverse corners shortens this meridian strictly, a contradiction.

A fixed $c$ would give a $\rho$-invariant two-element subset of the six
points. Thus the orbit has three members. Their two-point sides are
disjoint disks on the sphere. Indeed a nesting would give parallel curves
and hence identical geodesics. None of the disks contains a pole of the
rotation. The three meridians bound disjoint disks in the ball missing $T$,
by the same innermost-circle replacement, adding one disk at a time.
They cut off three disjoint balls each containing a single strand.

Each strand is boundary-parallel in its own ball. To see this, forget
the other strands for a moment. Choose a parallelism disk in the original
ball with boundary arc in the specified two-point side. We may prescribe
that arc because all simple arcs on a sphere joining just two marked
points are isotopic relative to those points, and the isotopy extends
through a collar keeping the strand fixed. The parallelism disk now
meets the separating disk only in circles. Remove them by innermost-disk
replacement. What remains lies in the single-strand ball, where there
are no other strands. We can therefore take one boundary arc and its
rotates, and push them slightly into the ball to represent $T$.

## The two simultaneous twists

Write
$$
v=(12)(34)(56),\qquad u=(23)(45)(61).
$$
Let $P$ be the product of the three positive half twists along the
short equatorial intervals of $v$, and $Q$ the corresponding product
for $u$. We claim every symmetric trivial tangle is the image of $u$
or $v$ under a word in $P,Q$ and their inverses.

Identify the sphere minus the poles with $\mathbb C^*$ so that the
six points are the sixth roots of unity in cyclic order, starting at
$1$. The quotient by $\rho$ is $z\mapsto z^3$. The three disjoint
boundary arcs above project to one embedded arc joining $1$ to $-1$.
Indeed the rotation permutes the arcs freely, so projection is injective
on each and the endpoints lie in different orbits.

Every such arc is obtained up to isotopy from the upper semicircle by a
motion of the unordered pair of endpoints in $\mathbb C^*$ returning to
that pair. With endpoints free one can shrink an embedded arc along
itself, move the small arc along a path and expand along the target arc.
This isotopy extends to the surface by extending the velocity field
near the moving interval. The resulting action on arc classes depends
only on the homotopy class of the endpoint motion. Indeed evaluation
of ambient homeomorphisms at the marked pair has local sections given by
moving the two points in disjoint small disks. These give local product
charts for the evaluation map, so homotopic motions have terminal
maps isotopic relative to the marked pair.

There is a short calculation of generators for these motions. Use the
sum $s$ and product $p$ of the unordered pair as coordinates. The
configuration space is
$$
\{(s,p)\in\mathbb C\times\mathbb C^* : s^2\ne 4p\}
$$
with base point $(0,-1)$. Projection to $p$ is a bundle, trivialized
locally by rescaling $s$ with a square root of $p$. A generator of the
base fundamental group lifts to the loop $(0,-e^{2\pi i r})$ for
$0\le r\le1$, a rotation by a half turn. The remaining generators
can be taken in the fiber over $-1$ by the homotopy sequence. They
are small loops around $2i$ and $-2i$ based along the imaginary axis.
For example, on $s=2i\sin\theta$, $0\le\theta<\pi/2$, the roots are
$e^{i\theta}$ and $-e^{-i\theta}$. They approach one another along
the upper semicircle. A small loop around the collision exchanges
them by a half twist, since the difference of the roots is
$\sqrt{s^2+4}$. The other generator works along the lower semicircle.

Lifting these motions to the six points gives $\lambda$ and the two
simultaneous twists $P,Q$, allowing either sign. The full preimage of
the upper semicircle represents $v$. Since $\lambda$ interchanges
$u,v$ and conjugates $P,Q$ to each other, all rotations can be moved
to the initial tangle. This proves the claim. Conversely these operations
commute with $\rho$, and hence all tangles in the claim are symmetric.

## An extreme degree that cannot cancel

Use the [six-point matching conventions](../../jones-moment-28/exact.md)
with $x=-A^{-2}$, $t=x^2$, $d=x+x^{-1}$ and $D=d^2$.
Denote the other three noncrossing matchings by $z_1,z_2,z_3$ and
put $S=z_1+z_2+z_3$. Rotation by $\rho$ cycles these three and fixes
$u,v$. Write a vector in the fixed space as
$$
a u+h v+x k S.
$$
We work projectively and choose the lifts $R_i=I-xE_i$ for positive
half twists, where $E_i$ reconnects consecutive endpoints and gives
a factor $d$ on a pair already joined. Indices are cyclic. A rigid
rotation simply permutes the matchings. These actions follow by the
two smoothings in the bracket and agree with the tangle motions up to
a common framing and crossing monomial, which does not affect spans.

In coordinates $(a,h,k)$ the two signs of $P$ act by
$$
\begin{aligned}
 P(a,h,k)&=\big(a,\ (2t-t^2)a-t^3h+3t^2(1-t)k,\ -a-tk\big),\\
 P^{-1}(a,h,k)&=\big(a,\ (2/t-1/t^2)a-h/t^3+
                   3(1/t-1/t^2)k,\ -(a+k)/t\big).
\end{aligned}
$$
For example, in $P u$ the single reconnections give $-xS$, the three
double reconnections give $3x^2v$ and the triple gives $-x^3dv$.
Also $Pv=-t^3v$. Each $z_i$ has one pair in $v$, so
$Pz_i=-t z_i+x^3(1-t)v$. The inverse follows by using
$I-x^{-1}E_i$. Interchange $a,h$ before and after these formulas
to get $Q,Q^{-1}$. Thus starting from $u$ or $v$ all three
coordinates lie in $\mathbb Z[t^{\pm1}]$.

Freely reduce the word, reading in order of application. Discard
initial letters that preserve the starting caps projectively ($P^{\pm1}$
on $v$ or $Q^{\pm1}$ on $u$). Let $\deg$ be the highest exponent
of $t$, with $\deg 0=-\infty$, and put $M=\max(\deg a,\deg h)$.
After any nonempty prefix the following bounds hold.

| Last letter applied | Bounds and leading ratio |
|---|---|
| $P$ | $\deg h\ge \max(\deg a,\deg k)+2$ |
| $P^{-1}$ | $\deg a=\deg h+1$, $\deg k\le\deg h$, $\displaystyle\lim_{t\to\infty}k/h\in\{-1/2,-1,0\}$ |
| $Q$ or $Q^{-1}$ | Interchange $a$ and $h$ in the corresponding row. |

Here is the induction, keeping track of the change in $M$.
The first $P$ on $u$ gives $(1,2t-t^2,-1)$, a gain of two.
The first $P^{-1}$ gives $(1,2/t-1/t^2,-1/t)$, a gain of zero.
The first twists on $v$ follow by swapping the two coordinates.

* Applying $P$ after $Q$, the leading term of the new $h$ comes
  from $-t^2a$, a gain of two. After $P$ or $Q^{-1}$ it comes from
  $-t^3h$, a gain of three. In each case $a$ and the new $k$ have
  degree at most the new $M-2$.
* Applying $P^{-1}$ after $Q$ or $P^{-1}$, the new $h,k$ have
  leading terms from $2a/t,-a/t$ respectively. The gain is zero.
  After $Q^{-1}$ we have $\deg a=M-1$ and $r=\lim_{t\to\infty}k/a$
  in the stated three-element set. Dividing the new $h,k$ by $a/t$
  gives limits $2+3r,-(1+r)$. The first never vanishes and
  $r\mapsto -(1+r)/(2+3r)$ cycles the three values. Thus the
  new $M$ is the old $M-1$, and the ratio condition persists.

These are all cases up to swapping $P,Q$. In particular every
symmetric trivial tangle, including either initial matching, satisfies
$$
                         \deg k<\max(\deg a,\deg h).                 \tag{1}
$$
Equivalently the $x$-degree of the common coefficient $xk$ is
strictly below the larger $x$-degree of the other two coefficients.
The latter comparison is unchanged by any common nonzero rational
factor in $x$.

Moreover, after any nonempty reduced prefix **both** $a$ and $h$ are
nonzero. The first letter gives this directly. A negative letter gives
it by the two finite degrees a unit apart. A positive letter retains one
of the nonzero coordinates and gives the other strictly higher degree.

Now suppose two symmetric trivial tangles have proportional brackets.
Apply the same word in $P,Q,\lambda$ and their inverses to bring the
first to $u$. Its bracket line and that of the transformed second tangle
still agree, since every operation acts invertibly. Reduce the word for
the second tangle as above. It must be empty, since the bracket of $u$
has $h=0$. Its starting matching must be $u$. The discarded letters
preserve the marked starting tangle by isotopy, because each turns a
cap over in its own small ball. This proves the first assertion.

## Span of the closure

Put one symmetric tangle in the position $u$ by applying the same
boundary homeomorphism to both balls. This is possible by the description
above using $P,Q,\lambda$, and preserves symmetry of the other tangle.
The gluing changes only by a homeomorphism of the pair. The second
tangle is a word on $u$ or $v$ as before. Discard also terminal
$Q^{\pm1}$ letters, since each fixes the closing caps $u$ up to
isotopy. If the word is empty the two possible gluings are the
three-component unlink and the unknot.

A nonempty remaining word $W$ ends in $P^{\pm1}$ in order of
application. With the chosen lifts, closing gives
$$
 F_W=(u,W\text{ applied to the initial matching})
     =(t+2+t^{-1})a+h+3(t+1)k.
$$
This uses the value $d^{c-1}$ for a matching closure with $c$ circles.
By the two rows above $\deg F_W=M$ for final $P$ and $M+1$ for
final $P^{-1}$. Let $\widehat W$ reverse all signs, keeping the
order. In the matching basis this replaces $x$ by $x^{-1}$, so
$F_{\widehat W}(t)=F_W(t^{-1})$. It follows that
$$
 \operatorname{span}_t F_W=M(W)+M(\widehat W)+1.
$$
The first letters together contribute two to the sum of the two
$M$'s. Each successive pair of adjacent letters in $W$ contributes
one more if it switches between $P$ and $Q$ and keeps the same
sign (gains $2,-1$ in the induction). Every other adjacent pair
contributes three more (gains $3,0$ in some order). Thus for length
$n\ge1$ and $j$ switches with unchanged sign,
$$
                    \operatorname{span}_t F_W=3n-2j\ge n+2.
$$
The normalized Jones polynomial of a knot differs by a monomial
factor, possibly with a sign. Hence the nonempty case cannot give
Jones polynomial one. This proves the theorem.

## Application to the proposed vector

Take the five coefficients $(a,h,z,z,z)$ in order $u,v,z_1,z_2,z_3$,
where
$$
\begin{aligned}
h&=1-3t+3t^2-3t^4+3t^5,\\
f&=t^2(1-2t+2t^2-t^4+2t^5-t^6),\\
a&=(1+2h-3f)/D,\qquad z=(f-h)/d.
\end{aligned}
$$
Here $k=z/x=(f-h)/(t+1)$. The leading terms of $a,h,k$ are
$3t^7,3t^5,-t^7$, respectively. This violates (1).

Consequently any braid $\beta$ carrying $v$ projectively to this
vector would give a trivial tangle $\beta v$ with the same bracket
as its rotate up to scalar, yet distinct from its rotate relative
to the boundary. Equivalently $\beta^{-1}\rho\beta$ would preserve
the bracket line of $v$ and move the marked tangle $v$. It would
even preserve its endpoint pairing. Indeed at $x=1$ the candidate
equals $v$, and specialization of a projective braid translate here
is valid because the braid matrices are invertible at $1$ and the
candidate is regular and nonzero there.

For the [specialization argument](../../jones-moment-28/exact.md#why-these-vectors-cannot-be-braids),
send each matching to the product of $X_iY_j-Y_iX_j$ over its pairs,
ordered from odd $i$ to even $j$. At $x=1$, $I-E_i$ acts on these
products by transposing the adjacent variables at positions $i,i+1$.
On a paired factor this is a sign change, and on two factors it is the
two-by-two determinant identity. Thus the product for the permuted
pairs is proportional to that for $v$. The determinant factors are
irreducible by primitivity and linearity in one variable, and distinct
unordered pairs give nonassociate factors. Unique factorization gives
the pairing of $\beta v$ as $v$, which $\rho$ preserves.

This leaves realization by a general braid open. The theorem needs
geometric symmetry of both marked tangles. A fixed bracket vector
alone supplies no such isotopy in this argument.
