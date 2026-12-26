# First Jones run · mathematical record

The target is ordinary Jones detection for all classical knots in $S^3$, with $V_U=1$. It remains **open in this work**. The following arguments concern a proposed proof method and a proposed counterexample construction. Their verification included independent model review and exact calculations. They have no external peer review or claimed priority.

## 1. A lower bound for the number of signs needed to complete a diagram

Fix an oriented knot shadow of $n>0$ labelled crossings. Write $s_i=\pm1$ for crossing signs. A diagram is minimal if its crossing count is the crossing number of the knot it represents. The knots in the next statement may differ.

**Proposition.** Mark $d$ of the crossings. Suppose every choice of the other signs extends, by choosing the marked signs, to a minimal diagram. Then $n\le 2d^2$. If the extensions can all be taken with the same second Taylor coefficient $[z^2] V(1+z)$, then

$$
d\ \ge\ n^{2/3}/7 .
$$

**Proof.** A descending assignment represents the unknot, so $d=0$ is impossible. Cut the traversal circle at the $2d$ marked visits. Keep empty gaps. Every unmarked crossing gives an edge between the gaps of its two visits.

There are no loops and no two edges with the same endpoints. In either case the [overpass argument in Note 2](../../../Detection_7/jones-moment-02/shadows.tex#L122), with interval length allowed up to $2n$, prescribes signs in the unmarked gaps that shorten every completion. For a loop, take an innermost pair of visits and draw the intervening arc as a single overpass. Its ends can be joined in the common quadrant. For two links between gaps free of loops, take two consecutive mutual crossings along one gap. The two subarcs between them are simple and have disjoint interiors. Prescribe the longer subarc, including the two ends, to pass over everything. Slide it along the shorter one. With $a\ge b$ interior crossings on the two arcs this uses at most $b+1$ new crossings in place of $a+2$. The extra crossing allows a change of side of the shorter arc. None of the prescribed visits is marked. Simplicity now gives $n-d\le {2d\choose 2}$.

Let $E$ consist of pairs of crossing labels whose visits alternate on the circle. With $s_i$ the writhe signs, the [top-coefficient computation in Note 2](../../../Detection_7/jones-moment-02/shadows.tex#L206) gives

$$
[z^2]V(1+z)=C-\frac34\sum_{\{i,j\}\in E}s_i s_j .
$$

Indeed the coefficient is quadratic in the positive-crossing bits, with mixed difference $-3$ on alternating pairs and zero otherwise. Changing bits to signs divides these coefficients by four. The first derivative is zero on knots, so the mirror rule $t\mapsto t^{-1}$ makes the quadratic coefficient invariant under reversing all signs. This removes the linear terms.

Let $e$ count the pairs in $E$ wholly outside the marked set. Their sign product sum equals $e$ for all positive exterior signs. It has mean zero for random exterior signs, so another choice makes it nonpositive. Extend both choices to the specified common coefficient. At most $dn$ pairs involve a mark, and each can offset a difference of at most two. Thus $e\le 2dn$.

Place the $v=2d$ gap vertices in cyclic order on a circle and draw the $m=n-d$ edges as straight chords. Every pair of crossing edges has four distinct endpoints, alternating in the gap order, so its two labels interlace. Count pairs even when several crossings coincide. Their number $X$ is at most $e$.

Deleting at most one edge per crossing pair gives a noncrossing convex graph, with at most $2v$ edges by triangulation. Retain each vertex independently with probability $p$. The same bound on the induced drawing gives $p^4X\ge p^2m-2pv$ after taking expectations. For $n\ge 7d$ use $p=3v/m\le1$ to obtain

$$
\frac{m^3}{108d^2}=\frac{m^3}{27v^2}\le X\le2dn .
$$

As $m\ge6n/7$, the asserted constant follows by cubing. If $n<7d$ the bound follows from $n\ge1$. This proves the proposition.

**Application to the proposed polynomial certificate.** Let $f$ be a nonzero multilinear polynomial over any field on the binary resolution cube. Its degree is $d$. Choose the variables of a degree-$d$ monomial as marks. Every assignment of the other variables leaves that monomial's coefficient unchanged, so has a completion with $f\ne0$ by uniqueness of multilinear interpolation. If the support consists of minimal diagrams with a given Jones polynomial, the proposition applies even if $f$ is in characteristic two. The sign comparison of Jones coefficients is carried out over the rationals separately.

In particular, if the support gives one fixed knot $K$ and $d<n^{2/3}/7$, then $c(K)<n$. This works for every $n>0$. It uses only a second coefficient. For $n\ge2^{2500}$ it covers the [pilot's logarithmic degree threshold](../../theorem-crawler-pilot/README.md) for strict shortening. The pilot under that stronger degree hypothesis gives the larger saving $c(K)<n-n^{1/3}$. No claim of the larger saving is needed here.

**Limitation.** No construction of such a polynomial from exact unity was obtained. In a minimum diagram of a first nontrivial unit the same lower bound holds for support restricted to nontrivial units. Allowing the unknot destroys that inference. In particular the constant polynomial one on a shadow of curls is supported on units.

## 2. A family of proposed counterexamples excluded by an integral calculation

The input comes from the two braid blocks for $J$ in [Qiuyu Ren, Section 2.2](https://arxiv.org/pdf/2609.11084#page=4). The geometric wrapping result there concerns an annular knot. Here we test a specific operation on its ingredients.

Let $T_k$ be the four-input, four-output tangle obtained by inserting a cup at positions 3 and 4 of six, acting by

$$
(\sigma_2^{-1}\sigma_1^k\sigma_2^{-1})(\sigma_4\sigma_5^{-k}\sigma_4),
$$

and capping at 3 and 4. The original word has $k=3$. Allow arbitrary ordinary tangles $X:2\to4$ and $Y:4\to2$. Expand in the two-strand Kauffman bracket basis

$$
YT_kX=F I+G e ,
$$

where $I$ has two through strands, $e$ is the turnback, and a circle has value $\delta=-A^2-A^{-2}$. The coefficients are Laurent integral. The proposed operation kills the through term **identically**, then closes the two strands in an annulus and embeds this annulus about any companion, with any framing.

**Proposition.** If $F=0$ as a Laurent polynomial and the resulting closure is a knot $K$, then

$$
(k+2)\ \mid\ 3V_K(-1).
$$

At $k=-2$ the assertion means the right hand side vanishes. In particular $k=3$ forces $5\mid V_K(-1)$. A Jones unit requires $k+2\in\{-3,-1,1,3\}$. This necessary condition does not construct an example. Even $k$ already leaves a closed internal component since the six-strand permutation is then the identity.

### Why a finite search gives a statement for every integer

Use the five planar matching diagrams for each side of the cut. For the first three, insert a cup at positions $1,2,3$ respectively, where the position denotes the left endpoint. For the last two, pair the two exterior ends and use $(12)(34)$ or $(14)(23)$ on the four-point side. Reflect these diagrams for the other side. Each of the 25 basis results has even Laurent powers. Put $u=A^2$, $D=u\,d/du$. Derivatives are taken **before** evaluation.

We compute values and derivatives together by setting $u=i(1+\epsilon)$ with $\epsilon^2=0$. Then $\delta=-2i\epsilon$. After stripping the scalar $A$ powers, which cancel, the two variable blocks are powers of $I+u^{-1}e_1$ and $I+u e_5$. Since $e_j^2=\delta e_j$, all terms of binomial degree at least three vanish. For every integer $k$, including negative ones, the two coefficients of $e_j$ become

$$
-ik+ik^2\epsilon,\qquad ik+ik^2\epsilon .
$$

This follows by adding the linear and quadratic binomial terms. The values $F(i),G(i)$ are therefore polynomials in $k$ over $\mathbb Z[i]$ of degree at most two, and $DF(i)$ has degree at most three. Here the argument $i$ denotes the value of $u$.

The [search program](../../math_explorer/sweep.py) computes the three matrices at $k=0,1,2,3$ by exact Laurent expansion. It interpolates their coefficients, finds all common integer roots of the entries of the first matrix, and solves for a scalar dependence of the other two there. At $k=-2$ its [coefficient record](law.json) gives

$$
F(i)=0,\qquad G(i)=4H,\qquad DF(i)=6iH,
$$

where $H_{12}=H_{21}=H_{23}=H_{32}=1$ and all other entries vanish. For a direct reproducible calculation without interpolation, use the following from the prototype root.

~~~python
from math_explorer.sweep import DEFAULT, sample
print(sample(DEFAULT, -2))
~~~

Every crossing uses $\sigma_j=A I+A^{-1}e_j$ or its inverse. Joining endpoints produces a factor $\delta$ per detached circle. The [matching implementation](../../math_explorer/rencheck.py) retains all integer coefficients. As a check on conventions, an entry linking cup 1 to cup 2 for $k=3$ gives $F=A^{-10}-A^{-6}-A^6+A^{10}$ and $G=A^{-8}-2A^{-4}+3-2A^4+A^8$.

Consequently $F(i)$ and $3G(i)+2iDF(i)$ vanish entrywise at $k=-2$. They are divisible by $k+2$ in $\mathbb Z[i][k]$. For arbitrary $X,Y$, use $A=\zeta_8=e^{\pi i/4}$ and the integral operator $L=A\,d/dA$, equal to $2D$ on the even powers. By the product rule, $3G+iLF$ at $\zeta_8$ is still divisible by $k+2$ in $\mathbb Z[\zeta_8]$. Terms differentiating either external coefficient have a basis factor $F(\zeta_8)$, already divisible by $k+2$.

When $F$ is identically zero, $LF=0$. Annular closure of $e$ is a contractible circle, so normalization by one circle cancels that factor before evaluation. Thus $V_K(-1)$ is $G(\zeta_8)$ times a framing unit. The divisibility descends to the integers because a rational algebraic integer is integral. If $k=-2$ the identity directly gives $3G(\zeta_8)=0$. This proves the proposition.

**Scope.** The restriction to separate input and output tangles matters. No conclusion about arbitrary external wirings follows. Vanishing only at the chosen root of unity would not kill the derivative. The observer must also distinguish the four-through coefficient of $T_k$ from the two-through coefficient $F$ after adding $X,Y$.

### Exhausting the parameters with four-through cancellation

The coefficient of the four-through identity of $T_k$ vanishes exactly for $k=-1,3$. Work over $\mathbb Q(A)$. The factor $(I+u^{-1}e)^k$ equals $I+((1+u^{-1}\delta)^k-1)e/\delta$, and $1+u^{-1}\delta=-u^{-2}$. The other power has reciprocal eigenvalue $-u^2$. Thus the coefficient has the form $a+bz+cz^{-1}$ for $z=(-u^2)^k$, with $a,b,c$ independent of $k$. These $z$ are distinct. Direct expansion at $k=-1,0,3$ gives respectively $0,-A^6-A^{-6},0$. After multiplication by $z$ this nonzero quadratic has no other roots. One can reproduce the three computations with the following code.

~~~python
from math_explorer.rencheck import _block, _expand
from math_explorer.sweep import DEFAULT, instantiate
identity = (4, 5, 6, 7, 0, 1, 2, 3)
for k in (-1, 0, 3):
    print(_expand(_block(identity, instantiate(DEFAULT, k))).get(identity, {}))
~~~

For $k=-1$ there is an actual two-strand cut. Applying the braid relation to each triple rewrites the middle braid as
$(\sigma_1^{-1}\sigma_5)(\sigma_2^{-1}\sigma_4)(\sigma_1^{-1}\sigma_5)$.
The two outer factors pass through the middle cap and cup on the unused strands, each becoming $\sigma_1^{-1}\sigma_3$. Between them the newborn arc meets the capped arc twice, passing over at both crossings. Removing the empty bigon leaves $e_2$. Hence $T_{-1}=(\sigma_1^{-1}\sigma_3)e_2(\sigma_1^{-1}\sigma_3)$. This factorization does not preclude knotting in the attached tangles.

The only other parameter with the first cancellation is $3$, already excluded for the proposed second cancellation with unit closure. This explains why varying the middle powers alone cannot give a new example of this particular kind.

### A direct test outside the separated construction

The [wiring search](../../math_explorer/wiring.py) starts with $T_3$, takes all words of length zero, one or two in the sixteen signed cyclic adjacent crossings around the eight endpoints, and adds two planar caps leaving four endpoints. There are 28 distinct cap sets per word. These are instructions, potentially with repetitions of the same tangle. The [full record](wiring.json) contains 7,644 cases, including those with closed components. Exactly 32 have bracket one planar pairing up to a framing unit. All 32 have framing exponent zero, the corresponding physical pairing, and no closed components.

Here the geometric check comes from an independent theorem. Each resulting tangle has at most twelve crossings. Close it in turn with the two other endpoint pairings, using at most one extra crossing. These are knots with the brackets of the corresponding closures of the planar model, hence with normalized Jones polynomial one. Both closures have at most thirteen crossings. They are unknots by the [Tuzun–Sikora verification through 22 crossings](https://arxiv.org/abs/1606.06671). The two distinct unknotting closures imply rationality by [Nogueira and Salgueiro, Remark 4.6](https://arxiv.org/pdf/2110.15645#page=13). The rational slope is determined by the projective bracket, as in [Sikora, Sections 6–7](https://doi.org/10.4153/S0008414X23000755). Thus every hit is the planar model up to isotopy fixing the boundary.

This verifies the rejection of the candidates without interpreting a bracket match as an isotopy test. It also gives a stopping rule. On this criterion alone, searching for a nonplanar tangle with the bracket and pairing of a planar model at or below 21 crossings cannot work by the same two closures. Above that threshold the cited 22-crossing check alone no longer answers both tests.

## 3. What the proof graph is allowed to infer

Ordinary Jones, third color, and the full sequence are normalized on the unknot. Implications between their unity tests compose on the same knot. If a test detects the unknot then triviality under it forces every other normalized test. Thus the planner must keep reverse implications without allowing cycles to prove their premises.

If any nontrivial unit exists, its connected powers are units by multiplicativity and have distinct prime decompositions. Bounded crossing number permits only finitely many knot types by finite diagram enumeration. Hence those powers have unbounded minimum crossing numbers. No assumption of additivity of crossing numbers is made.

The four-point test from [Round 37](../../jones-minimality-37/README.md) requires two successful replacements. The [eight-crossing lab record](braid4.json) gives a descending assignment with polynomial one on a shadow for which the minimum size of a vertex cut separating at least two crossings on each side is six edges. A circle with four intersection points cannot do this. The descending assignment is an unknot. This refutes a claim about all unit presentations and says nothing about the existence of a first nontrivial unit.

The proof library explicitly labels older research claims as inputs. The planner tests logical dependencies. Each new mathematical argument above received independent model checks. Neither those checks nor proof-plan replay constitute formal verification of knot theory.
