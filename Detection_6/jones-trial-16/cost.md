# A crossing bound from prime tangle diagrams

Trial 16 uses [trial 15](../jones-visibility.tex)
(SHA-256 starting with `475f6143`) and revision
[ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76c90e6d98f90120aca6980a79e43abd7a)
of the Jones project. Its [two-cutoff estimate](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/ab17fb76c90e6d98f90120aca6980a79e43abd7a/Detection_4/jones-unit-counts.tex)
has its sharper form for diagram genus at most $g$ and $N\ge 2^{15g}$.
The less restrictive corollary still incurs a genus-dependent cost. We seek
bounds even where the genus can grow linearly.

## Result and gap

For oriented classical knot types in $S^3$, distinguishing distinct mirrors,
write $c(K)$ for minimal crossing number. The following bounds are proposed
with proofs below. They have been checked by the author of this note.

```math
\sum_K (10.101)^{-c(K)}<\infty,\qquad
\sum_{K:\, V_K=1} (10.1)^{-c(K)}<\infty .
```

In particular the number of oriented nontrivial prime Jones units through
$N$ crossings is $o(10.1^N)$ by dominated convergence after dividing
the count by $10.1^N$. This improves the numerical base available by
applying [Stoimenow, Theorem 1](https://stoimenov.net/stoimeno/homepage/papers/nlpol.pdf)
for arbitrary prime links, $(91+\sqrt{13681})/20=10.39829\ldots$.
The comparison concerns the bounds, without a claim of literature priority.

The desired $Z_N\to0$ of trial 15 remains open. The estimates above
permit a single prime unit and all its powers. Section 6 below gives
a lower bound of **10 for the exponential base of this particular
counting procedure**, even if all algebraic sums outside the rational
class were discarded. This is a limitation of the majorant, with no
corresponding lower bound asserted for actual knot types.

## 1. Tangle descriptions

A projection is diagrammatically prime if a circle meeting it transversely
in two points always has a side without crossings. First take a minimal
knot diagram with this property and at least two crossings. Removing a
small disk about any crossing gives a prime tangle diagram with the four
ends marked. A circle separating crossings in the remaining disk would
contradict primeness in the sphere. Disconnectedness would make the
removed crossing nugatory, impossible by minimality. Indeed disconnected
pieces must each carry two ends, and the two pairs cannot interlace in
the disk. Reclosure needs at most two choices of crossing and then at
most two choices of orientation.

Use the projection hierarchy and the basic polyhedral generating function
of [Sundberg and Thistlethwaite, §2, pp. 335–339 and (3)](https://msp.org/pjm/1998/182-2/pjm-v182-n2-p06-p.pdf).
Only the projection decomposition is used. One can assign alternating
data to the projection for this step and then restore the actual
crossings. The hierarchy builds a tangle by single crossings, horizontal
or vertical sums, and substitutions into the slots of basic polyhedral
templates. Consecutive sums in the same direction are flattened. Thus
a horizontal sum has at least two summands, each a single crossing, a
vertical sum or a polyhedral substitution. The same statement holds with
the axes exchanged. The generating function for the basic templates
with a weight $w$ per slot is

```math
Q(w)=\frac{(1-4w)^{3/2}+2w^2-10w-1}{2(w+2)^3}
      -\frac2{1+w}-w+2,\qquad Q(1/4)=1/540 .
```

The coefficients are nonnegative. The smallest template has five slots,
from the rooted tetrahedron via its octahedral medial graph with one
vertex deleted. There is just one such template.

At a horizontal sum, flype every single crossing to the right. The
identity moves a horizontal half-twist past a tangle while turning the
tangle over by a half-turn about the horizontal axis. It holds with either
choice of half-twist and arbitrary crossing data inside the tangle.
Opposite half-twists cancel and so cannot both be present in a minimal
diagram. This is the collection step of [Stoimenow, proof of Theorem 1](https://stoimenov.net/stoimeno/homepage/papers/nlpol.pdf).
One need only produce a description of every diagram up to isotopy.
No classification of flypes for nonalternating knots is used. Children
can be described after any required flips, which preserve the two
sum directions. We call the resulting integer twist the free twist.

## 2. Rational children and their costs

Use [Conway's classification in Kauffman and Lambropoulou](https://arxiv.org/abs/math/0311499)
with horizontal twist $+1$ acting by addition of 1 and quarter-turn acting
by negative reciprocal. Flips about the horizontal or vertical axis
preserve the rational tangle type. We use rational descriptions for the
following syntactic class. A pure horizontal twist of length at least
two and a nonzero horizontal free twist with exactly one previously
designated vertical rational child are designated horizontal rational.
Exchange axes for vertical rational. Remaining sums are kept separately,
even when their tangle happens to be rational.

In a horizontal sum a designated vertical rational child has fraction
$\pm p/q$ with $0<p<q$ coprime. Let $L(p,q)$ be one plus the number of
subtractions of the smaller number from the larger needed to reach
$(1,1)$. This is the sum of the positive continued fraction entries,
and there is a diagram of this cost. In particular,

```math
L(p,q)=L(q-p,q),\qquad
L(p+mq,q)=m+L(p,q)\quad (m\ge1).
```

The first identity follows by one subtraction in each pair and symmetry.
If a free twist is present, every designated vertical rational child must
have the same sign as that twist. Otherwise bring one free crossing next
to that child by flypes. The two together have fraction of magnitude
$(q-p)/q$ and admit a replacement costing one fewer crossing. The child
cost used here equals $L(p,q)$ by induction from pure twists, using the
second identity for same-sign addition and symmetry for rotation. This
also proves inductively that a horizontal rational sum has magnitude
greater than one, as required after exchanging axes. All replacements
are relative to the four ends.

For one sign, the proper fractions form a binary tree starting at
$(1,2)$ with children

```math
(p,p+q),\quad(q,p+q).
```

Each step increases $L$ by one. Subtract and reorder to recover the
unique parent. Hence their generating function in crossing weight $x$
is $R=x^2/(1-2x)$. Count them by endpoint connectivity. In a horizontal
sum the type with even denominator pairs the two left ends and the two
right ends. The odd-odd type pairs diagonal ends, and even numerator
pairs top and bottom horizontally. This parity rule follows as well by
tracking a horizontal half-twist and a quarter-turn from the trivial tangle.
Let $E$ count the even denominators and $O=R-E$ the odd denominators.
The two odd-denominator classes each have weight $O/2$. Indeed a parent
with one even entry gives one of each odd-denominator class and an
odd-odd parent gives two even-denominator children. Thus

```math
E=\frac{x^2(1-x)}{1-x-2x^2},\qquad O=R-E .
```

## 3. Three local exclusions

1. **Endpoint pairs.** Two even-denominator rational children in one
   horizontal sum force a closed component inside it. In fact between
   the right cap of the first and the left cap of the second the
   intervening tangle is completely closed. This also works if the two
   caps are adjacent. Exchange axes for a vertical sum.

2. **The octahedron.** The five-slot template consists of a central slot,
   four equatorial slots in a cycle, spokes to the center and one external
   end per equatorial slot. The two cycle edges are opposite at each
   equatorial slot. If all four slots pair opposite ends, the cycle is
   a closed component, regardless of the central substitution. Count
   only the forbidden choices given by single crossings and designated
   rational children of diagonal type. Their total weight at one slot is
   $D=2x+2O$ by the two signs and two axes. If $W$ counts all available
   children, the polyhedral contribution is bounded by $Q(W)-D^4W$.
   This remains a series with nonnegative coefficients when expressed
   in the classes of children. Its five-slot term is $(W^4-D^4)W$.

3. **Fox colorings for units.** For a horizontal sum, among designated
   rational children of fractions $\pm1/3,\pm2/3$ at most one is
   allowed for a unit. Indeed any of these tangles permits arbitrary
   constant color $a$ on the left pair and arbitrary constant color $b$
   on the right pair in a Fox 3-coloring. For $\pm1/3$ the three vertical
   twists act trivially on the top color pair over $\mathbb F_3$, since
   the elementary map $(a,b)\mapsto(2a-b,a)$ is the identity plus a
   square-zero matrix. The inverse works too. For $\pm2/3$ append a
   horizontal twist to $\mp1/3$, which preserves equal colors at the
   right. With two such children, color the intervening portion constantly
   one and the exterior constantly zero, using the two children to
   interpolate. The joining arcs suffice when they are adjacent. This
   gives a nonconstant coloring, whereas
   [Przytycki, Theorem 1.13](https://matwbn.icm.edu.pl/ksiazki/bcp/bcp42/bcp42120.pdf)
   gives exactly $3|V_K(e^{\pi i/3})|^2=3$ colorings for a unit, all
   constant. Again the vertical rule follows by rotation.

## 4. A convergent majorant

Let $P$ count the polyhedral substitutions and $X$ the horizontal sums
outside the designated rational class. The vertical count is the same.
Put $B=X+P$. The full and polyhedral weights satisfy the majorant recursion

```math
W=2x+4R+2X+P,\qquad P=Q(W)-D^4W .
```

Use $T=0$ for all knots and $T=2x^3$ for units. This last weight is
for the two positive proper fractions of denominator three, with one
copy per allowed sign. For $j=1,2$ put

```math
a_j=B+j(O-T),\qquad b_j=jE,\qquad d_j=jT,
```
```math
S_j=\frac{a_j^2}{1-a_j}
+(b_j+d_j)\left(\frac1{(1-a_j)^2}-1\right)
+\frac{2b_jd_j}{(1-a_j)^3}.
```

Here $S_j$ counts ordered sequences of length at least two. Arbitrarily
many ordinary children of total weight $a_j$ are allowed, at most one
child of weight class $b_j$ and at most one of class $d_j$. In the last
term both exceptional classes occur, in either order, separated and
flanked by three possibly empty sequences. The sum recursion is

```math
X=S_2+\frac{2x}{1-x}(B+S_1).
```

Without a free twist both rational signs are available. With a nonempty
free twist only one sign is available. The case with one child then uses
only $B$, since a sole designated rational child would produce another
designated rational sum. Pure twists have already been counted.

For a supersolution set

```math
W_*=\tfrac14,\quad P_*=\tfrac1{540}-D^4/4,\quad
X_*=(\tfrac14-2x-4R-P_*)/2 .
```

Both $P_*,X_*$ are positive and the right side of the sum recursion
at them is strictly below $X_*$. The following exact check was run in
Python. The two margins exceed $2.96\cdot10^{-6}$ and $8.95\cdot10^{-6}$,
respectively.

```python
from fractions import Fraction as F
for x, unit in [(F(1000, 10101), False), (F(10, 101), True)]:
    R = x*x/(1-2*x)
    E = x*x*(1-x)/(1-x-2*x*x)
    O = R-E
    T = 2*x**3 if unit else 0
    D = 2*x+2*O
    P = F(1, 540)-D**4/4
    X = (F(1, 4)-2*x-4*R-P)/2
    B = X+P
    def S(j):
        a,b,d = B+j*(O-T), j*E, j*T
        return a*a/(1-a)+(b+d)*(1/(1-a)**2-1)+2*b*d/(1-a)**3
    assert P > 0 and X > 0 and O >= T and B+2*(O-T) < 1
    margin = X-S(2)-2*x/(1-x)*(B+S(1))
    assert margin > F(895 if unit else 296, 10**8)
```

Iterate from $X=P=0$ with the rational series already available.
The recursion is increasing in $X,P$ throughout the rectangle bounded
by the supersolution, since $W\ge D$ and the remaining coefficients
of $Q(W)-W^5$ are nonnegative. Iteration counts descriptions of increasing
depth and stays bounded by $W_*=1/4$ in total, proving convergence.

## 5. From diagrams to all types and the visibility exponent

Let $\mathcal A$ consist of oriented nontrivial types having some
diagrammatically prime minimal diagram, restricting to units for the
second bound. Deleting a crossing and reclosing as in Section 1 gives
$\sum_{K\in\mathcal A}x^{c(K)}\le4xW\le x$.
Split any minimal diagram at diagrammatic connected sums until each
piece is diagrammatically prime. Each resulting diagram is minimal for
its own type, since a cheaper diagram could be connected to the other
pieces. No positive-cost piece can be an unknot. For a unit every piece
is a unit by multiplicativity, span additivity and the two normalizations
at 1 used in trial 15. Thus every oriented knot under consideration has
a description as a multiset from $\mathcal A$ with cost exactly its
minimal crossing number. Each multiset determines a unique oriented
connected sum. Hence

```math
\sum_K x^{c(K)}
\le \prod_{K\in\mathcal A}(1-x^{c(K)})^{-1}
\le \exp\left(\frac{x}{1-x}\right).
```

The sum on the left includes the unknot and has the corresponding unit
restriction when applicable. We used diagrammatic splitting only, so no
general additivity of crossing number is needed.

As a consequence, the trial 15 classification of the weighted sum works
at the smaller power index $n=\lceil\lambda N^5\rceil$ for any fixed
$\lambda>4\log(10.101)$, for example $\lambda=10$, with the detection
case bounded by $O(e^{-cN})$. To see this, take $J=N$. For a diagram
of $c$ crossings the two extreme smoothing circle counts satisfy
$s_A+s_B\le c+2$. Switch a spanning tree of the connected all-A state
graph first, merging to one circle, then increase by at most one per
remaining switch. At height $i$ the number $s$ of circles is at most
both $s_A+i$ and $s_B+c-i$. Up to a common shift the reduced quantum
degrees lie in $[i-(s-1),i+(s-1)]$, hence the half-quantum span is at
most $(c+s_A+s_B-2)/2\le c$.

The penultimate inequality in the trial 15 separation proof gives
uniformly for nonunits

```math
kp_n\ge\ell^{-1}-N^2/n-2\sqrt3 N^2/(\ell^2\sqrt n)
       \ge (1-O_\lambda(N^{-1/2}))/\ell .
```

Since $k\ell\le2N^2$, this implies
$np_n^2\ge(\lambda/4-o(1))N$. Summing $y e^{-y}$ over at most
$O(10.101^N)$ types now costs $O(e^{-cN})$, also including the unknot.
The finite-prime Fourier asymptotics in trial 15 only require $n$ to
grow fast enough to absorb their fixed exponential error after the
polynomial rescaling, which holds here. The same holds on the fixed
finite lists used when there are infinitely many primes.

## 6. A numerical obstruction

The majorant still includes descriptions with a single basic polyhedral node
ranging over all template sizes above five, with arbitrary independent choices of a single
crossing or designated rational tangle at each slot. That subseries is

```math
(Q(w)-w^5)\bigg|_{w=2x+4R=2x/(1-2x)} .
```

The branch at $w=1/4$ persists after deleting any fixed finite number
of template sizes. Since $2x/(1-2x)$ reaches $1/4$ at $x=1/10$ with
positive derivative, the subseries has radius $1/10$. This proves the
base-10 obstruction for any majorant retaining these independent
choices, including one that imposes all possible restrictions solely
on nonrational sums. The counted descriptions include diagrams that can
fail minimality, connectivity and the Jones condition. Reducing this
floor requires constraints on unbounded polyhedral templates or on
the joint assignments to their slots.

Even a subexponential count would allow all powers of one prime unit.
For such a prime the trial 15 shell weight of its powers tends to
$A_P\log 2>0$. No bound here excludes this contribution.
