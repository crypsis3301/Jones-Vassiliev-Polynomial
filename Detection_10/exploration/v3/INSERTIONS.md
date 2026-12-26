# A five-strand insertion detected in every knot

Put five parallel arcs in a ball in $S^3$. Join their ten endpoints by
any classical tangle outside the ball so that the result is a knot.
The knot may run along some of the arcs in opposite directions.
Replace the five arcs by a power of one of the pure braids
$Z$ or $D=[W,Z]$ from [the braid certificate](../../math_explorer/compatibility.py).
Here $W$ is on the first four strands and $[a,b]=aba^{-1}b^{-1}$.
Write $K_n$ for the resulting knot when the inserted braid is $U^n$.

**Theorem.** For each fixed exterior and each $U\in\{Z,D\}$, the ordinary
Jones polynomials $V_{K_n}$ are pairwise distinct for $n\in\mathbb Z$.
For $n\ne m$ their difference at $q=1$ has order $3$ or $4$ for $Z$,
and $10$ or $11$ for $D$. The order depends only on $U$ and the pairing
of endpoints outside the ball.

In particular, for any $g,\beta\in B_5$ with $\widehat\beta$ a knot,
the closures of $gU^ng^{-1}\beta$ have pairwise distinct Jones
polynomials. The two factors $g,g^{-1}$ can be included in the exterior.
If $\widehat\beta$ is the unknot, every $n\ne0$ gives a polynomial
different from $1$. The argument treats a single varying power.
It leaves open the possibility of cancellation between several insertions.

To see why it suffices to check finitely many pairings, consider the
first two possible coefficients of the difference divided by $n-m$.
The first is always a multiple of a fixed integer $M$. An exterior
crossing change alters the next coefficient only by a multiple of $M$.
For every knot pairing where the first coefficient vanishes, the next
one has nonzero residue.

## The exact trace for an exterior tangle

Use $x=A^{-2}$, $q=x^2$, $\delta=-x-x^{-1}$ and $t=q-1$.
The bracket of a positive braid crossing is $A(1+x e_i)$, where $e_i$
joins positions $i,i+1$ at both ends and a closed circle contributes
$\delta$. Write $\rho(\sigma_i)=1+x e_i$ in the five-strand
Temperley–Lieb diagram algebra. Its inverse is $1+x^{-1}e_i$.
Products are read from left to right, acting on row states.
Close diagrams with the reduced trace $\tau$, so a union of $c$
circles evaluates to $\delta^{c-1}$. The oriented Jones polynomial
uses the correction $(-A^3)^{-\operatorname{wr}}$.

For both words the signed number of crossings between **each** pair of
strand labels is zero. This can be checked by starting with the five
labels in order, adding the sign of each letter to the count of the
two labels it crosses, then swapping them. The labels return to their
starting order and all ten counts vanish. Consequently the scalar
power of $A$ removed in passing to $\rho$ is $1$. Reversing one of the
strands changes the signs for its incident pairs and leaves the total
writhe zero. The same statements hold for every integral power.

Draw the exterior as a second five-input, five-output tangle $T$ so
that closing the product gives the desired link. This is just a choice
of boundary coordinates on the complementary ball. Denote its bracket
element, including the crossing scalars, by $E_T$. Allow closed
components in $T$ for the moment. Give the link with identity insertion
an orientation and carry it to every power by purity. Its writhe $w$
in these diagrams is independent of the power. Let $\rho_a$ denote
the action on link states with $a$ through strands, discarding terms
with fewer through strands, and use the same subscript for a diagram
element acting on that space. We claim the exact identity

$$
\begin{aligned}
\Delta_T(n,m)
&= V_{T[U^n]}-V_{T[U^m]}\\
&=(-A^3)^{-w}
\operatorname{tr}\!\left(
  (\rho_1(U)^n-\rho_1(U)^m)(E_T)_1
\right).
\end{aligned}
\tag{1}
$$

Here $\operatorname{tr}$ is ordinary matrix trace. To see why the
coefficient of that trace is exactly one, first consider the other
two spaces. The action with five through strands is trivial on every
braid. The space with three through strands has a basis indexed by the
position $i=1,\ldots,4$ of its single adjacent cup. Identify this
basis with the row vectors $x^i(f_i-f_{i+1})$ in the unreduced Burau
space, where $f_i$ are the standard rows. The positive Burau block
$\left(\begin{smallmatrix}1-q&q\\1&0\end{smallmatrix}\right)$
at $j$ multiplies the $j$th basis vector by $-q$, adds $x$ times
that vector to its immediate neighbors, and fixes the rest. This
is precisely the three-through-strand action. The [integral Burau
check](../v2/PROOF.md) for $Z$ therefore gives $\rho_3(U)=I$
for $Z$ and for its commutator with $W$.

It follows that $\rho(U^n)-\rho(U^m)$ is supported on diagrams with
one through strand. Indeed, the five-through-strand coefficient vanishes.
The three-through-strand diagrams, indexed by their two cups, act on
that space as matrix units multiplied on the left by the Gram matrix
with diagonal $\delta$, adjacent entries $1$, and other entries zero.
Its determinant has leading term $\delta^4$, so vanishing of the
action forces all those diagram coefficients to vanish over
$\mathbb Q(A)$. The one-through-strand span is an ideal, so the same
support conclusion holds after multiplying by $E_T$.

Cut a one-through-strand diagram into its two link states $i,j$.
If gluing states $a,i$ produces $\ell$ circles and one remaining arc,
the diagram sends row $a$ to $\delta^\ell$ times row $j$.
Only $a=j$ contributes to its trace. Closing the diagram gives exactly
those circles and the additional circle from the arc, hence the same
value under $\tau$. By linearity this proves (1).

## Two coefficients

Use the one-through-strand states in the following order. Each tuple
lists the partners of positions $1,\ldots,5$, with $0$ at the free end.

$$
(0,3,2,5,4),\quad(0,5,4,3,2),\quad(2,1,0,5,4),\quad
(2,1,4,3,0),\quad(4,3,2,1,0).
$$

Conjugate all matrices by $S=\operatorname{diag}(1,x,x,1,x)$,
using $S\rho_1 S^{-1}$. This leaves traces unchanged.
For a letter of sign $\epsilon$, a state with the indicated pair
already joined gets factor $-q^\epsilon$. Otherwise keep the state
and add the state obtained by joining the pair and reconnecting its
old partners. The added coefficient from row $a$ to column $b$ is
$x^{\epsilon+p_a-p_b}$, where $p=(0,1,1,0,1)$. It is $1$ or
$q^\epsilon$. Thus all braid entries are integral Laurent polynomials
in $q$. We use this basis below.

The first finite calculation is

$$
\rho_1(U)=I+t^d J+t^{d+1}K+O(t^{d+2}).
$$

The table gives $d$ and the modulus $M$ used below.

| $U$ | $d$ | $M$ |
|---|---:|---:|
| $Z$ | 3 | 72 |
| $D$ | 10 | 276480 |

Fix $n\ne m$ and put $r=n-m$. Since $2d\ge d+2$, subtracting
the two powers simply multiplies the displayed nonconstant terms
by $r$, also for negative powers. In particular $\Delta_T(n,m)$
vanishes through degree $d-1$ for **every** exterior link diagram.
For expansions take $A=(1+t)^{-1/4}$ with constant term $1$.
Write $a_T,b_T$ for the coefficients of $t^d,t^{d+1}$ in
$\Delta_T(n,m)/r$.

## A finite list of exteriors

Label the endpoints $0,\ldots,4$ on one side and $5,\ldots,9$ on
the other. Enumerate pairings by matching the least unused endpoint
with each possible partner and recursing. Each pairing has $k$ pairs
on each side, where $k=0,1,2$, and $5-2k$ pairs across.

To realize a pairing, form two lists $\pi,\eta$ of the labels on
the respective sides, subtracting five on the second side. First
list each side's internal pairs consecutively, in order of their
smaller labels. Append the two ends of each remaining pair to the
respective lists in order of the first end. Write $P(\pi)$ for a
positive permutation braid ending with the initial labels in order
$\pi$. Construct it by moving the desired label left into each
successive position. Use the element

$$
R=P(\pi)\left(\prod_{j=1}^k(\sigma_{2j-1}-1)\right)P(\eta)^{-1}
$$

in the normalized braid action, with an empty product for $k=0$.
Since $\rho(\sigma_i)-1=x e_i$, this represents a single tangle up
to a monomial. Its cups and caps join the first $2k$ labels of each
list consecutively, and the other labels are joined across in order.
Of the $9!!=945$ matchings, a pairing gives a knot exactly when
adjoining the five straight arcs makes the graph connected.

Put $\rho_1(R)=B+tC+O(t^2)$ and compute

$$
u=\operatorname{tr}(JB),\qquad
v=\operatorname{tr}(KB+JC).
$$

The omitted monomial and the writhe correction have product with
constant term $\pm1$. Hence $a_T=\pm u$ on this representative and
when $u=0$ we have $b_T=\pm v$.

The second finite calculation gives $M\mid u$ for all 945 pairings.
The following counts concern just the 384 knot pairings. A residue
in the last column is listed up to sign, with its multiplicity in
parentheses.

| $U$ | $k$ | Knot pairings | $u\ne0$ | $v\bmod M$ when $u=0$ |
|---|---:|---:|---:|---|
| $Z$ | 0 | 24 | 8 | 24 (16) |
| $Z$ | 1 | 240 | 112 | 12 (40), 24 (64), 36 (24) |
| $Z$ | 2 | 120 | 88 | 36 (32) |
| $D$ | 0 | 24 | 22 | 138240 (2) |
| $D$ | 1 | 240 | 234 | 46080 (6) |
| $D$ | 2 | 120 | 118 | 138240 (2) |

Both calculations can be reproduced by
[the integer verifier](../../math_explorer/insertions.py) from the
project root.

~~~sh
python3 -B -m math_explorer insertions
~~~

For an independent implementation multiply the letter matrices above
modulo $t^{d+2}$ using $q=1+t$ and
$q^{-1}=1-t+t^2-\cdots$. Check the identity through degree $d-1$
before extracting $J,K$. Only degrees zero and one are needed for
the representatives. No test at a finite set of numerical values of
$q$ is involved.

## Passing to an arbitrary exterior

Two tangles in the complementary ball with the same endpoint matching
and the same number of closed components differ by isotopies and
crossing changes in that ball. Indeed, match the components, then
homotope the arcs relative to their endpoints and the circles freely
in the ball. A generic one-parameter homotopy has only isolated
transverse double points, each giving a crossing change. We can
therefore compare any exterior with the chosen representative and
as many split trivial circles as necessary. Orient the reference
consistently with the given strands.

Apply the oriented skein relation at an exterior crossing to both
insertions and subtract. With $T_0$ the oriented smoothing it gives

$$
q^{-1}\Delta_{T_+}-q\Delta_{T_-}
=(x-x^{-1})\Delta_{T_0}.
$$

All three differences start in degree at least $d$, even when the
smoothing changes the number of components. Since
$x-x^{-1}=t+O(t^2)$, the first two coefficient equations are

$$
a_{T_+}=a_{T_-},\qquad
b_{T_+}-b_{T_-}=2a_{T_-}+a_{T_0}.
$$

The first equation transfers $a_T$ from a representative to every
tangle. Each split trivial circle multiplies its value by
$\delta(1)=-2$. We conclude $a_T\in M\mathbb Z$ for all exteriors,
including the smoothings. The second equation now transfers $b_T$
modulo $M$ along the same crossing changes.

For a knot there are no extra circles. If its representative has
$u\ne0$, the first equation gives order $d$. Otherwise the last
column of the table gives $b_T\ne0$ and order $d+1$. Multiplication
by the nonzero integer $r$ preserves this order, proving the theorem.
