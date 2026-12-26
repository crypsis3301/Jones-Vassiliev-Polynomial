# Joint crossing tests on minimum diagrams

I use the [target](target.md) and its frozen baseline through Note 29.
[Note 28](../jones-moment-28/README.md) gives a necessary condition
$L=1$ for a Jones unit. It implies $D=0$.

* There are arbitrarily large **minimum diagrams of nontrivial prime
  knots of determinant one** passing jointly at **all** crossings. On the
  very same knots one can expose linearly many failures while staying
  minimum. These knots have positive curvature.
* With **zero curvature as well**, a tabulated minimum diagram passes
  jointly at four consecutive crossings around a quadrilateral, and
  another passes along three
  consecutive crossings of the knot even with the matching restricted
  to reflection in the predicted unit degree. Neither diagram admits a
  Reidemeister III move. Other crossings do detect these nonunits.

## Agreement across crossings

Use the common PD normalization of [Note 26](../../Detection_9/jones-moment-26/census.py),
$z=A^{-2}, t=z^2, d=-z-z^{-1}$. For a set $S$ of crossings put

$$
 X_i=([z^i]a_e)_{e\in S},\qquad
 Y_i=(-[z^{i-3}]b_e)_{e\in S},\qquad
 X_i-Y_i=w_i\mathbf1.
$$

In fact gluing gives the same reduced bracket $-z^{-1}W$ for every cut,
where $W=\sum_iw_i z^i$. All crossings have expansion $(1,z)$ in their
cyclic PD order. Retain a common phase across cuts.

Write $s=W(1)$ and $h=W'(1)/s$. If $V=1$ then $W=sz^h$ and $s=\pm1$.
Hence the multisets of $X_i,Y_i$ have to agree except for one replacement
$Y\mapsto Y+s\mathbf1$. This **joint** test implies all separate sorted
tests on $S$. One may further require that $X_h,Y_h$ be the replaced
pair, since $V'(1)=0$ fixes the index even for a nonunit. Call this the
anchored test. Common zero padding is understood.

Choose $e_0\in S$ and partition the indices by the vectors

$$
 C_i=([z^i](a_e-a_{e_0}))_{e\in S}.
$$

The same vectors result from $Y_i$ by subtracting its chosen
coordinate. The anchored test is equivalent to equality of the scalar
multisets at $e_0$ in each class after deleting the pair at $h$, together
with the required step at $h$. Indeed the scalar and $C_i$ reconstruct
each whole vector. In particular every class after removing $h$ must
have $\sum w_i=0$. If the columns $C_i$ distinguish all indices of
nonzero $w_i$ off $h$, passage forces a unit. A new crossing can refine
this partition only where its differences separate indices.

## A family separating the diagram quantifiers

**Proposition.** Let $m=3k+r\ge5$ be coprime to six, $r=1,2$. The
standard diagram of $T(3,m)$ passes the joint test at all $2m$ crossings.
For every $0\le j\le k$ there is a minimum diagram of this same knot with
exactly $j$ crossings having $(L,D)=(3,-2)$ and all others $(1,0)$.
One can get there by at most $3j$ Reidemeister III moves.

We use the classical primeness of nontrivial torus knots, also used in
[Note 26](../../Detection_9/jones-moment-26/integral-factors.tex#L358). To check minimality,
the standard torus Alexander formula has span $2(m-1)$. Thus the knot
genus is at least $m-1$. The knot is nontrivial of determinant one by
the computation below, hence cannot be a closed braid on at most two
strands. A two-strand braid knot with exponent $l$ has determinant $|l|$
and is trivial for $|l|=1$. By [Yamada's theorem as used in the sibling](../../Detection_4/06-isolation.tex#L76),
every diagram has at least three Seifert circles. Seifert's algorithm
therefore requires at least $2m$ crossings.

### Appending a full twist

Use positive letters $1,2$ for the PD convention of
[pairs.py](pairs.py), allowing a global mirror. Thus letter $i$ has
element $c_i=E_i+zI$ in the three-strand Temperley–Lieb algebra. At a
removed letter the exterior coefficients $a,b$ give values $da+b,a+db$
on inserting $E_i,I$ respectively. Use the trace with one loop divided
out. Let

$$
 M=c_1c_2,\qquad
 P=I-\frac{d(E_1+E_2)-(E_1E_2+E_2E_1)}{d^2-1}.
$$

The relations $E_i^2=dE_i$ and $E_iE_{3-i}E_i=E_i$ give
$E_iP=PE_i=0$, $\operatorname{tr}P=d^2-2$, and

$$
 M^3=I+(z^6-1)P.
$$

For the last identity, $ME_1=zE_2E_1$ and
$ME_2E_1=-E_2E_1-z^{-1}E_1$. Hence $M^2+M+I$ annihilates the span of
these two basis words on the left and also their right multiples, which
include $E_1E_2,E_2$. Thus $M^3(I-P)=I-P$, and $MP=z^2P$.

Append a full twist to a positive word of length $2m$, keeping a marked
old letter. The changes of its two insertions are $0$ and
$z^{2m-1}(z^6-1)(d^2-2)$, since every other old letter acts by $z$ on
$P$. Solving for the coefficients gives

$$
 \Delta a=z^{2m-1}(1-t)(1+t^2),\qquad
 \Delta b=z^{2m-2}(1-t^4).
$$

### The standard word

All marks in the cyclic word $(12)^m$ give the same pair. Cyclic
rotation and interchanging the two generator labels preserve both
insertion traces, and these traces determine the pair. For $m=3k+r$,
$k\ge1$, the result is

$$
 \begin{aligned}
 a_m &= z-z^{2m-1}+
           \sum_{j=0}^{k-1}(-z^{2r+6j+1}+z^{2r+6j+3}),\\
 b_m &= -z^{2m}+
           \sum_{j=0}^{k-1}(z^{2r+6j-2}-z^{2r+6j}).
 \end{aligned}
$$

Indeed $m=1,2$ give $(0,-z^2),(z-z^3,-z^4)$ by inserting $E_1,I$ at
the first letter and tracing. Applying the full twist formula gives the
display by induction. The terms in each line have distinct exponents.
Thus $a$ has $k+1$ coefficients of each sign and $-z^3b$ has $k+1$
positive and $k$ negative coefficients, all of magnitude one. Even for
all crossings together the joint replacement is $\mathbf0\mapsto-\mathbf1$.

The actual closure has

$$
 W=a_m+z^3b_m=z(1-t^{m-1}-t^{m+1}).
$$

It is a nonunit with determinant one for odd $m$. The alternating
moments of $-1+t^{m-1}+t^{m+1}$ at orders $0,1,2$ are
$1,2m,2m^2+2$. Thus the curvature is $2(m^2-1)$ by
[Note 26](../../Detection_9/jones-moment-26/census.md). In fact $h=4m+1$ lies outside
the support of $W$, so the anchored test already catches this family.

### Changing minimum diagrams

In $j$ of the consecutive blocks $121212$ substitute the following equal
positive braid word according to $r$.

| $r$ | Replacement | Moves | Unique detected letter, counted from one |
|---|---|---|---|
| 1 | $212212$ | $121212\to212212$ | 2 |
| 2 | $221221$ | $121212\to212212\to212121\to221221$ | 3 |

Each arrow uses one braid relation. Away from a marked block all
substitutions can be undone in its exterior. A mark outside every changed
block therefore has the standard pair. For a mark inside a changed block,
commuting the unchanged full twists in the cyclic trace leaves just that
block followed by $(12)^r$, with $k-1$ full twists appended.

The twelve starting checks, six each for $m=4,5$, are in
[pairs.txt](pairs.txt). They are finite state sums over at most nine
other crossings, verified twice by [pairs.py](pairs.py) using the packed
cut and the direct state enumeration. For example the detected letter at
$m=4$ gives

$$
 (2z-2z^3+z^5-z^7,\ -z^{-2}+2-z^2-z^8).
$$

To see why the scores then stay fixed, all starting pairs have last term
$-z^{2m-1}$ in $a$ and $-z^{2m}$ in $b$, with every other exponent in
$b$ below $2m-2$. The full twist cancels that last term in $a$ and
replaces it by three signs $-,+,-$ in increasing order. In $b$ it adds
one positive and one negative term without overlap. The endpoint
properties persist, and both lists gain one $+1$ and one $-1$. This
preserves $L$ and $D$. The twelve checks and induction prove the
proposition. In particular $\sum_e D_e=-2j$ at **exactly** minimum cost.

## Two examples with both screens and no available III move

Use [Note 26's table and minimum-diagram attribution](../../Detection_9/jones-moment-26/census.md),
the [DT data](../../Detection_9/jones-moment-26/census.tsv) and the half-edge face
convention of [Note 29](../jones-moment-29/adverse.md). Both are
18-crossing hyperbolic rows with mask $88681$. Number the crossings
from zero. In each, the face walk $(13,25,42,30)$ visits vertices
$(3,6,10,7)$ cyclically. Of those four adjacent pairs only $10,7$ share
two edges. They bound a bigon with face walk $(29,43)$. In each diagram
the strand following labels $12,13,14,15,16$ visits crossings $6,10,7,3$
consecutively. It takes the bigon edge labeled $14$ between $10$ and
$7$, while the quadrilateral uses the other edge of that bigon.

* Row 525, **fIPHNaDkRmgqoEjBlC**. The joint test on $(3,6,10,7)$ leaves
  only the replacement $(5,5,5,5)\mapsto(4,4,4,4)$. The two triangular
  faces have walks $(15,71,33)$ and $(39,51,59)$. The anchored test
  detects the nonunit since $w_{10}=0$ and $h=10$.
* Row 491, **fIPHNaDkRmgoqEjClB**. On $(6,10,7)$ the replacement is
  $(-7,-6,-6)\mapsto(-8,-7,-7)$. Moreover
  $X_{10}=Y_{10}-\mathbf1$ at $h=10$ and $X_i=Y_{20-i}$ for **every**
  $i\ne10$. Thus preserving the distance from the predicted unit degree
  still misses simultaneously. The only triangular face has walk
  $(4,32,68)$.

Every edge of these triangles goes from an overpass to an underpass.
A III move would need an edge with two over ends and an edge with two
under ends. There is no reducing I or II move either. In both examples
the specified vertices are precisely the ones passing the individual
test. The script checks determinant one, zero curvature, agreement with
the tabulated nonunit up to inversion, and the joint vector equalities.
The polynomial and face checks use the PD alone. Primeness and minimality
here rely on the table as in Note 26.

Replay from the Detection_10 directory with

~~~sh
python3 -IB jones-moment-30/pairs.py | cmp - jones-moment-30/pairs.txt
~~~

This self-reviewed calculation rules out deducing a local reduction from
adjacent agreement or from agreement around an arbitrary single
quadrilateral. It does not decide the all-crossing test under both
screens, or exclude any new objects under the frozen comparison. Jones
detection, prime finiteness and growth remain open.
