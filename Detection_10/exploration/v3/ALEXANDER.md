# All finite Jones jets with a fixed integral Alexander module

Fix a knot $K\subset S^3$. Use $V_U=1$ for the unknot and put $s=q-1$.
A jet through degree $N$ means reduction of $V(1+s)$ in
$R_N=\mathbb Z[s]/(s^{N+1})$. Write
$$
 F(q)=(q+1)(q^2+q+1)(q^2+1),\qquad F(1)=12.
$$

**Theorem.** For every $N\ge 0$, the set of Jones jets of knots with
integral Alexander module isomorphic to that of $K$ is exactly
$$
 V_K(1+s)+s^3 F(1+s) R_N.                                      \tag{1}
$$
Every jet in (1) is realized by $K\mathbin{\#}D$, where $D$ is smoothly
doubly slice and has trivial Alexander module. These realizations are
$S$-equivalent to $K$ and invertibly concordant from $K$.

More precisely, for $3\le d\le N$, the jets in (1) agreeing with $K$
through degree $d-1$ form
$$
 V_K(1+s)+s^d F(1+s) R_N.                                      \tag{2}
$$
They can be realized keeping **all** finite-type invariants of degree
less than $d$ fixed. In particular, the possible first differences in
degree $d$ are exactly the nonzero multiples of **12**.

The coefficient condition in higher degrees is the ideal in (1).
It would be too restrictive to require every changed coefficient
separately to be divisible by 12. For example, $F(1+s)$ starts with
$12+30s$. We will realize each successive correction by a connected
sum. A single two-loop graph surgery gives the smallest positive
step in each degree, and a half-twist gives the negative step.

## Why the factor is necessary

The normalized symmetric Alexander polynomial $\Delta_K$, with
$\Delta_K(1)=1$, is determined by the integral Alexander module. We
recall how the first Jones coefficients and the value at $-1$ depend
on this polynomial. Use the skein relation in the form
$$
 V_+-V_-=(q^2-1)V_-+q(q^{1/2}-q^{-1/2})V_0.                    \tag{3}
$$
At $q=-1$, choosing $q^{1/2}=i$, this becomes the Conway relation at
$z=-2i$. The normalizations agree on unlinks, so for knots
$V_K(-1)=\nabla_K(-2i)=\Delta_K(-1)$, where $\nabla$ denotes the
Conway polynomial.

At $1$ an $r$-component link has value $(-2)^{r-1}$. Its first
derivative is zero for knots and $-3\,\mathrm{lk}$ for two components.
For these formulas and the evaluations $V_K(e^{2\pi i/3})=1$ and
$V_K(i)\in\{1,-1\}$ see
[Nikkuni, Lemma 2.1 and Remark 2.3](https://arxiv.org/pdf/1602.02584#page=4).
At a crossing of a knot, extraction of $[s^2]$ in (3) gives
$1+\tfrac12(-2)-3\,\mathrm{lk}(L_0)=-3\,\mathrm{lk}(L_0)$.
The Conway skein relation gives the change $\mathrm{lk}(L_0)$ of
$[z^2]\nabla$. Indeed the linear coefficient of the two-component
Conway polynomial changes by one at a mixed crossing and vanishes
on split links. Any two-component link can be split by mixed crossing
changes. Reducing the knot to the unknot now gives
$$
 [s^2]V_K(1+s)=-3[z^2]\nabla_K(z).
$$

Consequently equal Alexander polynomials force the Jones difference
to vanish to order at least three at 1. Its value at $i$ is divisible
by $(i-1)^3$ in $\mathbb Z[i]$, excluding both $2$ and $-2$. The
values at $i$ therefore agree. Together with the evaluations at
$-1$ and a primitive cube root, this gives divisibility by
$(q-1)^3 F(q)$ in $\mathbb Z[q^{\pm1}]$. One can clear Laurent powers
and divide by the distinct monic cyclotomic factors with the indicated
multiplicities. Extra vanishing at 1 simply raises the exponent of
$q-1$. In the truncated ring the same conclusion follows successively
from the nonzero constant term $F(1)=12$ and torsion-freeness of
$\mathbb Z$.

No hypothesis at a primitive sixth root is needed. In fact the trefoil
and its mirror have isomorphic cyclic Alexander modules with order
$q^2-q+1$, but $q+q^3-q^4$ and its reciprocal take opposite nonzero
values at $e^{\pi i/3}$. Even if one imposes this cyclotomic factor
on a difference, $\Phi_6(1+s)=1+s+s^2$ is a unit in $R_N$.

For comparison, [Nikkuni, Theorems 1.2 and 1.3](https://arxiv.org/pdf/1602.02584#page=2)
gives the divisor $(q-1)^d\Phi_3(q)\Phi_4(q)$ for $C_d$-equivalent
knots, $d\ge3$, and pairs realizing precisely this difference up to
sign. Those differences are nonzero at $-1$. Here we keep the whole
integral Alexander module fixed and aim to attain the additional
factor $q+1$ at the level of finite jets.

## What one graph surgery realizes

Use a Jacobi diagram on an oriented circle. Its graph off the circle
is connected, with trivalent vertices carrying cyclic orders and
univalent vertices, called legs, placed at distinct points of the
circle. Its degree $d$ is half the total number of these vertices.
The number of loops means the first Betti number of this graph
*without* the circle.

Thicken the graph to a simple graph clasper on the unknot $U$. Place
one small disk at each leg, pierced once by $U$, and route the
connecting bands disjointly in three-space with the specified cyclic
orders at the nodes. Every leg is a disk-leaf and there is at least
one. Equivalently, in the complement use leaves with these disks as
simple caps. Surgery gives a knot $U_G$ in $S^3$.

We use two separate facts about this construction.

* **The degree and the sign.** In the Vassiliev filtration on the
  free abelian group of knots, $U_G-U$ has degree at least $d$ and
  represents the diagram up to sign modulo degree $d+1$. A half-twist
  on an edge reverses the sign. See
  [Habiro, §8.2, diagram (15)](https://arxiv.org/pdf/math/0001185#page=69)
  for the realization map and
  [Conant–Teichner, §2.4, Proposition 2.7 and Lemmas 2.10, 2.12, 2.13](https://arxiv.org/pdf/math/0209075#page=9)
  for the filtration, sign, STU relation and simple clasper realization.
  We give [a direct signed-puncture proof](SURGERY.md) of the
  multiplicity and the sign used here. This avoids relying on the
  printed sign calculation in the proof of their Lemma 2.12.
  In particular the bracket of a single connected clasper is the
  difference of two actual knots. With several components the general
  bracket would be an alternating sum.
* **The topology.** For a simple clasper with at least two loops,
  surgery preserves $S$-equivalence, the equivalence of Seifert
  matrices under integral congruence and elementary enlargements and
  reductions. In particular it preserves the integral Alexander
  module. With at least one loop and no fork, surgery also yields an
  invertible concordance from the original knot to the new one. A fork
  is a node with two incident legs. See
  [Garoufalidis–Levine, Theorems 3 and 6, pp. 688–689](https://arxiv.org/pdf/math/0102102#page=2).
  Here invertibility means that a return concordance makes the composite
  the product on the original knot. For the unknot as source this
  means exactly that $U_G$ is smoothly doubly slice. Neither a half-twist
  nor a change in the order of the legs alters these graph hypotheses.

For clarity, the Vassiliev filtration in degree $d$ is generated by
alternating resolutions of $d$ double points. The diagram map on chords
takes precisely this alternating sum. Its extension by STU replaces
a trivalent vertex adjacent to the circle by a difference of the two
orders of attachment. The realization fact identifies the symbol of
a single surgery with this map, with no factorial. Thus to compute
$[s^d](V_{U_G}-1)$ it suffices to compute the degree-$d$ Jones weight
on the diagram.

## The Jones weight in this normalization

At each double point equation (3) supplies a factor of $s$. This
shows immediately that $[s^j]V(1+s)$ is of finite type at most $j$.
For a degree-$d$ chord diagram the coefficient in degree $d$ of its
alternating resolution is
$$
 \sum_{S\subseteq\{1,\ldots,d\}}
      2^{d-|S|}(-2)^{c(S)-1},                                  \tag{4}
$$
where $c(S)$ counts circles after oriented smoothing at the points
of $S$, retaining the original strand connections elsewhere.
Indeed the first coefficients of the two factors on the right of
(3) are 2 and 1.

Let $P$ interchange the factors of $\mathbb C^2\otimes\mathbb C^2$.
Contract the tensor $2I-P$ on each chord, multiplying matrices in
circle order and taking half the ordinary trace. Choosing $-P$ on
$S$ switches the successors at each of those pairs of points. The
result has $c(S)$ index loops, each contributing 2, and sign
$(-1)^{|S|}=(-1)^{c(S)-1}$ because each switch changes the number
of circles by one. This is exactly (4).

For the three Pauli matrices
$$
 \sigma_1=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
 \sigma_2=\begin{pmatrix}0&-i\\i&0\end{pmatrix},\qquad
 \sigma_3=\begin{pmatrix}1&0\\0&-1\end{pmatrix},
$$
put $X_a=i\sigma_a/\sqrt2$. Direct multiplication gives
$$
 2I-P=\tfrac32 I_2\otimes I_2+\sum_{a=1}^3 X_a\otimes X_a,
 \qquad
 [X_a,X_b]=-\sqrt2\sum_c\varepsilon_{abc} X_c,
$$
where $\varepsilon_{123}=1$ and $\varepsilon$ is alternating.
STU takes the difference of two matrix products, hence a commutator.
The scalar matrix commutes with everything, and the displayed
commutator has no scalar part. On a connected graph with trivalent
vertices the scalar term therefore disappears. Equivalently one can
expand by STU down to chords, reversing the expansion with this
commutator rule. Each edge carries one of the three labels, each node
contributes $-\sqrt2\,\varepsilon_{abc}$ in cyclic order, and each leg
contributes $X_a$ to the normalized trace around the circle. Cyclic
symmetry of the node tensor lets one use any incident edge as output.
An overall diagram sign will be immaterial since both signs occur.

## One two-loop graph in each degree

Start with a theta graph, two vertices joined by three paths.
Put $m=d-2\ge1$ additional nodes along the first path and one along
the second. Attach one leg at each additional node. Leave the third
path as a single edge. Call the legs on the first path $h_1,\ldots,h_m$
from left to right and the remaining leg $y$. Arrange the legs on
the oriented circle in the order
$$
 h_1,\ y,\ h_2,\ldots,h_m .
$$
For $m=1$ the order is just $h_1,y$. This graph $G_d$ has $m+3$
nodes, $m+1$ legs, degree $d$, two loops and no fork.

Only labelings with three different colors at every node contribute.
Fix the left endpoint colors $(a,b,c)$ in path order. The third path
retains $c$ and the second must change color, so the right endpoint
colors are $(b,a,c)$. Along the first path the labels are precisely
walks
$$
 p_0=a,\ p_1,\ldots,p_m=b,\qquad p_{j-1}\ne p_j
$$
on three colors. The leg at each step gets the remaining color.

To see the effect of placing $y$ second, use cyclic order incoming
edge, outgoing edge, leg at each added node. For a step from $u$ to
$v$ with remaining color $k$, the product of the node factor and
leg matrix is
$$
 -\sqrt2\,\varepsilon_{uvk} X_k=-\sigma_u\sigma_v .
$$
Write $p=p_1$. The tail $h_2,\ldots,h_m$ telescopes by
$\sigma_j^2=I_2$. The product around the circle is therefore
$$
 (-1)^{m+1}
 \underbrace{\sigma_a\sigma_p}_{h_1}
 \underbrace{\sigma_b\sigma_a}_{y}
 \underbrace{\sigma_p\sigma_b}_{\text{tail}}.
$$
For $m=1$ the last factor is $I_2$ since $p=b$. If $p=b$, the six
matrices multiply to $I_2$. If $p=c$, their product is
$(\sigma_a\sigma_c\sigma_b)^2=-I_2$. Thus the two possible first
steps contribute opposite signs, independently of the later steps.

Let $M$ be the three-by-three matrix with zero diagonal and ones
elsewhere. The number of walks beginning with $a\to b$ minus the
number beginning with $a\to c$ is
$$
 (M^{m-1})_{bb}-(M^{m-1})_{cb}=(-1)^{m-1},
$$
because $M$ acts by $-1$ on the plane of coordinate sum zero.
The two endpoint tensors, both in path order, have product $-2$.
Summing normalized traces over the six initial color choices yields
$$
 6\cdot(-2)\cdot(-1)^{m+1}\cdot(-1)^{m-1}=-12.
$$

It follows that a single surgery on $U$ using $G_d$, with the edge
twist chosen for the desired sign, yields $D_d^+$ or $D_d^-$ with
$$
 V_{D_d^\pm}(1+s)=1\pm12s^d+O(s^{d+1}).                       \tag{5}
$$
Both knots are smoothly doubly slice and $S$-equivalent to $U$.
Their differences from $U$ lie in filtration degree $d$, which is
preserved by taking connected sum with any fixed knot. Hence the
replacement $K\mapsto K\mathbin{\#}D_d^\pm$ preserves all finite-type
invariants of degree below $d$.

## Realizing a jet

Take a requested jet in (2) and start with $K$. Suppose the current
knot agrees with the request below degree $j$, with $d\le j\le N$.
Its module is still the prescribed one, so by necessity the residual
difference belongs to $s^3F(1+s)R_N$. Vanishing below $j$ forces
the residual coefficient in degree $j$ to be $12b$ for an integer
$b$. Take the connected sum with $|b|$ copies of the appropriate
sign in (5), using index $j$. This changes the coefficient by $12b$
since the current constant term is one. Lower coefficients remain
unchanged. After degree $N$ we have the desired jet. The same
construction starting at 3 proves (1), with nothing to change if
$N<3$.

Every correcting summand has trivial integral Alexander module and
is $S$-equivalent to the unknot. The resulting connected sum has the
asserted form $K\mathbin{\#}D$. The sum $D$ is doubly slice by taking
connected sums of the unknotted two-spheres along their equatorial
knots. Equivalently, the individual surgeries
can be made successively in local unknot summands of $K$, so the
invertible concordances from the surgery theorem compose in the
required direction.

The construction concerns finite Taylor data. It gives no fixed
braid index, no realization by a specified braid subgroup, and no
passage from a sequence of finite jets to equality of full Jones
polynomials for one knot.
