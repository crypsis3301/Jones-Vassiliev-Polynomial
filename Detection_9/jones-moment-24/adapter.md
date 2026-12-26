# An ordered closure preserving Jones jets up to a fixed factor

This is a proposed extension of [IV, §2](../jones-moment-22/order.tex)
at the [Round 24 baseline](target.md). It uses the conventions and
reflected product of [I, §§5–6](../prime-jones-distribution/prime-jones-distribution.tex)
and the marker and ideal argument of
[III, §§5–6](../jones-moment-21/fixed-fields.tex).

## Statement

Fix the tests $S$ of IV and one horizontal marker $H$ of III for an
eligible ideal $\mathfrak m=(p,\widetilde g)$, with $r=\deg g$ and
crossing cost $C$. Alternatively take the marker of I with its extra
field argument, and take $g$ to be the minimal polynomial of that
argument over its prime field. Choose one letter of IV per oriented
nontrivial prime. For every integer $k\ge1$ there is a fixed knot
$L=L(H,k)$ of determinant one passing $S$, of cost at most $C+4k$,
and a map of all ordered words of length $\ell\ge3$ to oriented
nontrivial prime knots $J$ such that, for $K=\#_i K_i$,
$$
\begin{aligned}
c(J)&\le C+4k+\sum_i c(K_i),&
\det J&=\det K=\prod_i\det K_i,\\
V_J(x)&=V_K(x)\quad(x\in S),&
V_J&\in\mathfrak m,\\
V_J&\equiv V_L\prod_i V_{K_i}
\pmod{(t-1)^{k+1}(t^2+1)^k}.
\end{aligned}
$$
Each $J$ has at most $2c(J)/r$ preimages over all lengths and input
costs together. For order zero one can simply use one layer. The
factor $V_L$ need not have trivial jet. In fact both $V_L$ and $V_J$
vanish at the extra field argument, so neither is identically one.

## One layer and the jet

Write $R$ for a quarter turn, $U_j(T)=R(T)+[j]$, and $e$ for the two
vertical caps. Start at $H_0=H$ and set
$$
B=R([-2]),\qquad H_{j+1}=F(H_j),\qquad F(T)=U_2(T+B).
$$
The rational box $B$ has fraction $1/2$ and pairing $e$. For a tangle
paired as $I$ with no internal circle, its two strands join through
the left cap of $B$, and the right cap gives the other strand.
Turning and twisting twice restores pairing $I$ without a circle.
The four extra crossings of $F(I)$ cancel in opposite pairs since
$R^2([-2])=[-2]$ up to planar isotopy. Use $R(H_k)$ instead of the
two caps in the ordered closure of IV. This gives the claimed cost
and permits exactly the old orientations on the row. Use the same
replacement on the crossingless horizontal row $I$ to define $L$.
Before replacement this closure is an unknot.

At every old test except complex $-1$ one can replace the innermost
$H$ by $I$ in the full knot by the marker property, including writhe
normalization. Successive cancellation of $F(I)$ finishes the
comparison. The innermost ball also forces the extra zero for any
exterior. The complex sign follows below from homology.

Use $t=A^{-4}$, $d=-A^2-A^{-2}$ and $e^2=de$. In the bracket
$$
B=(1-A^4)I+A^{-2}e,\qquad [2]=A^2 I+(1-t)e .
$$
Thus the linear operation on a relative bracket satisfies exactly
$$
F(I)=I,\qquad F(e)=-(t+t^{-1})[2].
$$
Writing $H_j=a_jI+b_j e$ in this algebra gives
$$
b_k=\big((t+t^{-1})(t-1)\big)^k b_0 .
$$
At $A=1$ the closures of $H$ against $e$ and $I$ have respectively
one and two components, with normalized values $1,-2$ by I, §6.2.
Both normalizing signs equal $(-1)^{\#\text{crossings of }H}$.
Consequently $(a_0+d b_0,d a_0+b_0)$ at $A=1$ is a common sign
times $(1,-2)$ and $d=-2$, whence $b_0(1)=0$.

The writhe of the whole replacement is the same in the two
closures. Indeed in the last layer both strands of $H_{k-1}$ belong
to one arc, so they can only reverse together. The signs on the four
new crossings agree with those of the corresponding oriented
$F(I)$, with sum zero. Final rotation preserves the signs. Write $w$
for this common writhe, and let $\Phi_X$ evaluate a slot against a
row $X$, normalizing by the writhe of that row alone. Then
$\Phi_X(e)=V_K$ for the ordered row, and $\Phi_I(e)=1$. Thus
$$
 V_J - V_L V_K =
 (-A^3)^{-w} b_k\big(\Phi_X(I)-\Phi_I(I)V_K\big).
$$
The difference has order at least $k+1$ at $A=1$ and order at least
$k$ over $t=\pm i$. Since $A\mapsto A^{-4}$ is unramified there,
these are also the orders of vanishing required in $t$. The difference
lies in $\mathbb Z[t,t^{-1}]$, where division by the monic modulus
after clearing Laurent powers is integral.

For a check on the factor take the first 14-crossing marker of III
and $k=2$. With $z=A-1$, direct multiplication gives
$a_2=1-12z+270z^2+O(z^3)$ and $b_2=O(z^3)$. To reproduce this,
use the boxes $R([3])$ and $[-2]$ with $U_1,U_{-1},U_0$ applied
in succession to the latter. Sum the boxes, apply $U_3,U_{-1},U_3$
in succession, then $F$ twice. At each sum multiply pairs by
$(a,b)(c,h)=(ac,ah+bc+dbh)$ and at each turn exchange entries.
The bracket of $L$ is $a_2+d b_2$. Its normalizing monomial must be
$A^{12}$ by $V_L(1)=1$ and $V_L'(1)=0$. This gives
$V_L=1+12(t-1)^2+O((t-1)^3)$, so discarding the factor would
already invalidate the second-order statement.

## Homology and primeness

For each layer use the reflected pair of pants times a circle of
I, §5.3. In section and fiber coordinates $x_0=x_1+x_2,f$, the slope
$(a,b)$ represents $b x_i+a f$. The previous cover has cyclic
homology generated by its boundary with kernel $I=(0,1)$, initially
by the marker lemma. Attaching it kills $x_1$ and eliminates its
generator. Filling the other slot kills $2x_2+f$. Thus first homology
is infinite cyclic generated by $x_0=x_2$, the boundary surjects and
the kernel is $(1,2)$. The marking
$U_2(a,b)=(2a-b,a)$ restores $I$ and sends the outer fiber
$e=(1,0)$ to $(2,1)$. After the final turn the kernel is $e$ and the
outer fiber is $(-1,2)$, as unoriented slopes. Mayer–Vietoris now
gives exactly the homology of the ordinary cap filling for both rows,
as in IV. In particular $\det L=1$. The congruence
$V(-1)\equiv1\bmod 4$ for knots from I, §6.2 fixes the sign of each
odd determinant, proving the remaining test even for arbitrary inputs.

Each layer *between* the old and new boundaries has Seifert cover
over an annulus with one cone of order two, with fiber-preserving
involution by the reflected filling model. Its base has orbifold
Euler characteristic $-1/2$. As in IV the finite surface cover
argument proves irreducibility and boundary injection for each
layer and the terminal marker. Apply IV to the open ordered row,
whose cover is irreducible with incompressible boundary. Gluing
preserves both irreducibility and injection of all seams. The
injected torus group excludes the unknot and the irreducible cover
excludes a nontrivial sum as in IV. Hence $J$ is nontrivial and
prime, and its order-two orbifold is irreducible.

## Recovering the full marked ball

To pin down the outside fiber, start with a possibly nonminimal
toric splitting. In the open row leave all solid-torus box covers
attached to the central reflected product. As in IV, §2, these
fillings have distances $d_i=\det K_i\ge3$. The resulting central
cover $P$ has fiber $e$ on the outside, with base of characteristic
$1-\ell+\sum_{\rm solid}1/d_i<0$.

For clarity, every solid-torus box is rational. Its boundary pillow
cannot inject, since the lifted torus group cannot inject into
$\mathbb Z$. Thus by the incompressibility criterion of BMP,
Corollary 3.20 as used in IV, there is a compressing discal
orbifold. Its essential boundary separates the endpoints into
pairs. Parity excludes a single cone point on the disk, so the disk
misses the strings and cuts the box into two one-string balls.
Both are trivial by box irreducibility, pushing each boundary inward
over short endpoint collars. This is the trivial two-string pair up
to boundary marking. Hence the equivariant rational fillings of I
apply and the quotient of $P$ is Seifert. Cut off every remaining
box and use a minimal toric splitting of its irreducible orbifold.
Include all the seams from the terminal $H$ out to the row.

As in IV, the cuts inject upstairs by boundary incompressibility
and amalgam normal form, then downstairs by the covering character.
There are no intervening product pieces. Inside a remaining box
this follows from minimality and boundary essentiality of its cuts,
and the whole box has only one boundary. The terminal piece has
one boundary. The layers and $P$ have nonabelian cover groups by
their base groups, ruling out pillow products. Thus the cuts are
essential and pairwise nonparallel by the product criterion used in
IV. Take a minimal subsystem giving the requisite Seifert or
atoroidal pieces.

Every seam from $H$ to the row survives. At any inner gluing the
layer fiber on its inner boundary is $e$, at distance one from the
previous kernel $I$. The previous fiber has distance two from $I$
for a previous layer and distance equal to the product of the two
cone orders for $H$, by I or III. At the last seam the outer fiber
$(-1,2)$ differs from the row fiber $e$. All these fibers determine
unique slopes, since the base groups are centerless and the fiber
generates the center upstairs, as in IV.

Indeed an omitted seam remains essential in the enlarged piece, so
that piece would have to be Seifert. Lift its fibration and cut
along the seam and then all other omitted lifted cuts in that piece
as in IV. Every torus injects and separates in the closed cover
since its mod-two first homology vanishes by odd determinant.
Horizontality would give a nonzero algebraic intersection with a
regular fiber. Thus each cut can be made vertical, using a collar
for a boundary-parallel cut. This would induce agreeing fiber slopes
on the two original neighbors, contrary to the computed mismatches.
Uniqueness of the minimal splitting now applies.

In this intrinsic splitting, choose a qualifying terminal $H$ ball,
forgetting its marking. From that leaf there is a unique continuation
through $k$ successive two-boundary pieces for any valid reading.
Their union with the leaf gives the whole replacement ball. Its
boundary homology kernel recovers the cap slope. The extension over
the cap solid torus in IV therefore recovers the oriented sum and
undirected connector, giving at most two words for each chosen leaf.

If there are $q$ qualifying terminal balls, shrink collars to
separate them. They give $g^q\mid V_J\bmod p$ by III, §6.1. For
the field version of I this divisibility also follows directly.
At a chosen $A_*$ over the extra argument, both closure evaluations
of any re-marking vanish, so its two bracket coefficients vanish
by the invertible closure matrix ($d^2\ne1$). Expanding the $q$
balls simultaneously over $\overline{\mathbb F}_p[A,A^{-1}]$
gives order at least $q$ at $A_*$. The field choices of I are of
odd characteristic, so $A\mapsto A^{-4}$ is unramified and this
implies the asserted multiplicity in $t$ by separability. For III
in characteristic two use its full free-extension argument.
Since $V_J(1)=1$, the reduction is nonzero and its span is at
least $rq$. The Jones span bound of IV gives $rq\le c(J)$,
proving the stated multiplicity.

## Other roots and scope

For an even $m\ge2$ use $U_m(T+R([-m]))$ instead. Replace the cone
order two by $m$, the relation by $mx_2+f=0$, the outer turned
fiber by $(-1,m)$, and $4k$ by $2mk$. The same cancellation and
writhe arguments work. From
$[j]=A^j(I+(( -t)^j-1)e/d)$ the multiplier on $b$ becomes
$$
  (t^{-m}-1+d^2)(t^m-1)/d^2 .
$$
It vanishes at all $m$th roots other than $-1$. Hence the same
factorization holds modulo
$(t-1)((t^m-1)/(t+1))^k$. This does not imply equality of the
jets with those of the input product alone. The construction gives
prime comparison knots and no amplification of genuine Jones units.

The layer computations and reduction to the stated topological
inputs are self-reviewed. No external priority claim is intended.
