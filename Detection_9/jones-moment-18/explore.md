# Explorer working note

Starting point is Jones-Vassiliev-Polynomial 9886e08473f894aaa4a4941c458e15037a510631 and prototype Notes 08–17. The question is whether a nontrivial ordinary Jones unit exists, especially whether a positive finite number of oriented prime units is possible.

Independent route recorded before archive consultation. Cut two short arcs from a hypothetical unit K and regard the resulting tangle as an element of the two-strand Temperley–Lieb algebra. One closure has known value and the complementary channel has an unknown coefficient x. Try to construct a connected prime closure with several copies of the tangle by making the total polynomial independent of x. In particular, examine crossings between copies that force off-diagonal contractions to cancel. If a universal template is impossible, identify exactly what algebraic cancellation would have to occur for the actual value of x.

## Comparison and change of direction

This initial route overlaps [Note 16](../jones-moment-16/operation.md), [Note 09](../jones-moment-09/closures.tex) and [Note 10](../jones-moment-10/composition.tex). A fixed rule accepting all cuts would already work on prepared cuts of the unknot. There is no construction here of such a rule. The following alternative extends the reflected bracket in [Note 17](../jones-moment-17/curvature17.tex) and uses the commutator idea from [Note 15A, Theorem 6](../jones-moment-15/matrices15.tex). It deals with every width. Its examples admit simultaneous tests on all exterior identifications. This is a candidate proof for review.

## An obstruction at each width

Fix any integer $n\ge2$, any $\alpha$ with $\alpha/\pi$ irrational and
$$
 \pi/(n+1)<\alpha<\pi/n.
$$
Choose $A=i e^{i\alpha/2}$, $t=A^{-4}$, $d=-A^2-A^{-2}=2\cos\alpha$. For a ball tangle $T$ on $2n$ endpoints, write $H(T)$ for the bracket of its reflected double with one circle divided out. It is real and independent of the marking since a change of marking cancels along the seam. Reflection on a tangle includes complex conjugation of the bracket coefficients at this parameter. Mirroring preserves $H$.

**Proposition.** If two such unmarked tangles $T,W$ satisfy $H(T),H(W)<0$, every knot gluing $J$ satisfies
$$
 |V_J(t)|^2\ge H(T)H(W).
$$
When both signs are negative, a product greater than one forbids every unit gluing. This holds on every cut of every connected summand of a unit, by multiplicativity and the value and derivative at one.

**Proof.** Identify the space of $2n$-point matchings with $TL_n$ by putting $n$ points on top and $n$ below. Its form is $\operatorname{tr}(X^*Y)/d$ for the ordinary unreduced planar trace. Here $*$ reflects top to bottom and conjugates coefficients. The following details give a direct check of the signature. Use the path model with endpoints $j\ge0$ after $n$ steps of size one starting at zero and staying nonnegative. Put $D_j=\sin((j+1)\alpha)/\sin\alpha$. On paths $p$ each $e_i$ acts only when $p_{i-1}=p_{i+1}=k$, with entries for intermediate heights $a,b$ given by
$$
 (e_i)_{a b}=\sqrt{D_a D_b}/D_k
$$
when the paths agree outside position $i$. All heights involved are $\le n-1$, with $D_j>0$ there. These matrices are real symmetric, $e_i^2=d e_i$ by $D_{k-1}+D_{k+1}=dD_k$ with $D_{-1}=0$, and disjoint changes commute. In $e_i e_{i+1} e_i$ the middle height after the first change is forced to equal $p_{i+2}=l$, and after the second change the new height at $i+1$ must be $k$. The middle coefficient $D_k/D_l$ cancels the extra $D_l/D_k$ from the two outer factors. The other adjacent relation is identical in reverse order.

The image is the direct sum of full matrix algebras on the paths with common endpoint. To check this inductively, the previous algebra supplies the projection onto each given prefix of length $n-1$. For a prefix ending above zero, sandwich $e_{n-1}$ with that projection. The result is a nonzero multiple of the projection onto the unique returning extension, separating the two choices. At zero there is just one choice. Thus all individual projections occur, starting with the unique path at length one. Single-height changes joining two valid paths have nonzero matrix entries. At fixed endpoint these moves connect all paths, since moving a down-step to the right across an up-step repeatedly gives the path with all up-steps first. Sandwiching between the projections and multiplying gives matrix units. The sum of squares of the path counts is the Catalan dimension, by joining the first path with the reverse of the second. This proves faithfulness.

The weighted trace $\sum_j D_j\operatorname{Tr}_j$ is the planar trace. Appending an idle string multiplies the sum by $d$. Closing with $e_{n-1}$ instead preserves the trace on $TL_{n-1}$, since the last step is forced to return from height $b$ to $k$ and the weight $D_k$ cancels the denominator of $D_b/D_k$. These two rules and cyclicity specify the trace inductively, using the diagram spanning set $TL_{n-1}+TL_{n-1}e_{n-1}TL_{n-1}$ (also obtained inductively by reducing repeated occurrences of $e_{n-1}$ with the adjacent relations).

Only $D_n$ is negative and that block is one-dimensional. This proves signature $(\operatorname{Cat}_n-1,1)$. After choosing the markings and conjugating one vector the absolute value of their Hermitian pairing is $|V_J(t)|$, since the writhe correction has modulus one. The orthogonal complement of a negative vector is positive definite. Decomposing the other vector into its projection and orthogonal part proves the proposition. At $n=2$ [Note 17](../jones-moment-17/free.md) gives the stronger sign-free version.

## Making the obstruction large while preserving finite tests

**Claim.** Fix the width and angle above, a finite list of roots of unity, an order $D\ge0$, and an ideal $I$ with finite quotient in $\mathbb Z[t^{\pm1}]$. There is a sequence of tangles $T_m$ on $2n$ points with the same connectivity as $n$ vertical strings and diagrams of $O(m)$ crossings, with $T_0$ the vertical strings. Simultaneously for **every** boundary identification $f$ yielding a knot $K_{m,f}=T_m\cup_f T_m$, these properties hold.

* $K_{m,f}$ agrees with $K_{0,f}$ on all ordinary Jones derivatives through $D$ at the specified roots, every finite-type invariant through order $D$, and every reduced colored Jones polynomial modulo $I$. One may always include $-1$ in the list.
* There are $c>0$, $\lambda>1$ independent of $f$ such that $|V_{K_{m,f}}(t)|\ge c\lambda^m$ for all sufficiently large $m$, with the same threshold for every $f$.
* For each fixed $f$ the minimum crossing number is $\Theta_f(m)$ and the total reduced mod-two Khovanov rank is at least $c\lambda^m$. Every knot can serve as $K_{0,f}$ by choosing a large enough width, for example the width of a braid closure with stabilizations as needed.

### One two-string tangle

The needed tangle $B$ has identity connectivity. Its Temperley–Lieb eigenvalues are $a$ on the through component and $1$ on the cup component, with $|a|>1$. Insertion of $B$ preserves the indicated tests for any exterior giving a knot. A harmless common framing factor is removed throughout.

Use a four-braid $h\sigma_3$ with endpoints 2 and 3 joined at both top and bottom, leaving strings 1 and 4. For $h=1$ this is the identity up to one curl. The braid $h$ will be pure. The top cup on the two remaining ends puts the four-strand system in the total label-zero block. Thus if $h$ acts identically in this block, the cup eigenvalue after removing the fixed curl is one.

The desired comparison braid is $g=\sigma_1^{2k}\sigma_3^{-2k}$. It acts identically in the top block, and in the label-zero block because $e_1=e_3$ there. For $h=g$ the two-strand tangle consists of two vertical two-braids side by side with their inner ends joined above and below. Its through coefficient up to phase, setting $x=-A^{-4}$, $j=2k$, is
$$
 a_j=(x^j+x^{1-j}-x-x^{-1})/d .
$$
Indeed vertical braid powers have coordinates $(1,(x^j-1)/d)$ up to phase in the basis $(1,e_1)$. Swap the coordinates of the two powers $j,1-j$, multiply by stacking, and swap again. This is the rotated pair also used in [the concurrent four-point argument](cuts.md). If $x=e^{i\beta}$, $u=\cos((j-1/2)\beta)$, then
$$
 |a_j|^2-1=\frac{4}{d^2}
 (u-\cos(\beta/2))(u-\cos(3\beta/2)).
$$
Both cosines are strictly less than one. Even $j$ give dense phases, so some $k$ gives $|a_j|>1$.

### Approximation in the only remaining block

Write $\delta=(\sigma_1\sigma_2)^3$. Choose a positive integer $L$ as specified below. Let $H_0$ be the normal subgroup of $B_4$ generated by all
$$
 [\delta^{Lp},\sigma_3^{2Lq}],\qquad p,q\in\mathbb Z,
$$
and put $H_{r+1}=[H_r,H_r]$. These groups consist of pure braids with all pairwise linking numbers zero, since the generators are commutators of pure braids and conjugation just permutes the labels. They act identically on the label-zero and top blocks, since $\delta$ is scalar there. This last assertion also holds generically in $A$. In the label-zero space the first three strands have total label one, and in the top space they have label three.

For clarity the argument now uses $TL_4$ at the chosen irrational angle, even when $n<4$. The path positivity calculation for $TL_n$ above need not hold for $TL_4$ then. Instead use the three-dimensional label-two module with basis $b_1,b_2,b_3$ consisting of one cup at the indicated adjacent pair and two continuing strings modulo fewer through strings. In this basis the real symmetric form $G$ has diagonal $d$, adjacent entries one and distant entries zero. Its determinant $d(d^2-2)$ is nonzero. We have $e_i=b_i b_i^*G$ and $P_i=e_i/d$ is an orthogonal projection with respect to $G$. This follows directly by stacking the three cup diagrams. The remaining two blocks are the two planar matchings with form $\left(\begin{smallmatrix}d&1\\1&d\end{smallmatrix}\right)$ and the scalar through block. These give the full algebra also at this angle. For instance use the preceding path calculation with complex square roots of the nonzero $D_j$, taking products of separately chosen square roots instead of square roots of products, and use the same matrix-unit argument. The link-state modules of dimensions two and three are irreducible by the nondegenerate cup forms, since products of cup projections give every rank-one basis matrix in the paired basis. Their dimensions distinguish them.

Up to phases, $\sigma_i$ acts by $1+(x-1)P_i$. On $\operatorname{span}(b_1,b_2)$ the operator $\delta$ acts by $A^{-6}$, on its orthogonal complement by $A^6$. Indeed $\sigma_1\sigma_2$ on this span has trace $-A^{-2}$ and determinant $A^{-4}$, from $\sigma_i=A+A^{-1}e_i$. Its cube is $A^{-6}$. On the complement $e_1,e_2$ vanish. The same trace calculation applies in the label-zero module. Denote the projection onto that complementary line by $P$. Then $[P,P_3]\ne0$, since $b_3$ is neither in the plane nor perpendicular to it, and the plane is nondegenerate.

Let $\mathfrak k_r$ consist of the matrices $X$ for which $\exp(sX)$ lies in the closure of the image of $H_r$ on this module for every real $s$. This is a real Lie algebra, by taking products with step $1/m$ for sums and commutators with step $1/\sqrt m$ for brackets and then taking $m$th powers. It lies in $\mathfrak{su}(G)$ by the determinant and the form. Irrationality allows arbitrary phases on $P$ and $P_3$ in the generating commutators, independently, since scalar phases cancel. The same commutator limit therefore puts $[iP,iP_3]\ne0$ in $\mathfrak k_0$.

Normality and powers of each $\sigma_i$ give invariance of $\mathfrak k_0$ under conjugation by $\exp(isP_i)$, hence under bracketing with $iP_i$. The latter matrices generate $\mathfrak u(G)$. To check this after complexification, take the first and second brackets of $P_i$ against $P_j$ for adjacent indices. Using $P_i P_j P_i$ proportional to $P_i$ gives both $P_iP_j$ and $P_jP_i$ separately. Their brackets give the distant rank-one matrices too, since $b_1$ and $b_3$ are orthogonal. Together with the projections these span all $b_i b_j^*G$ over $\mathbb C$. Thus $\mathfrak k_0$ complexifies to a nonzero ideal of $\mathfrak{sl}_3(\mathbb C)$ and is all $\mathfrak{su}(G)$ by simplicity. The commutator limit puts $[\mathfrak k_r,\mathfrak k_r]$ in $\mathfrak k_{r+1}$, so all equal $\mathfrak{su}(G)$ by perfectness.

In particular $g$ belongs to the closure on this block. It acts by $\exp(i\theta(P_1-P_3))$ for $e^{i\theta}=x^{2k}$, since the two projections are orthogonal. Agreement on the other two blocks was exact. Thus for any chosen $L,r$, some $h\in H_r$ approximates $g$ closely enough that the through coefficient of the partial closure still has modulus greater than one.

### The tests and the choice of $L,r$

As in [Note 15A, proof of Theorem 6](../jones-moment-15/matrices15.tex), choose $L$ a common multiple of the orders of the $A$ values over the prescribed roots. At each such $A$, either the eigenvalues $A,-A^{-3}$ of a fundamental crossing are distinct, so $\sigma_3^{2L}=1$, or $A^4=-1$. In the second case use
$$
 (\delta-A^6)(\delta-A^{-6})=0
$$
with distinct roots, giving $\delta^L=1$. The displayed identity holds in $TL_3$ by the generic two blocks calculated above and hence specializes coefficientwise. All $H_0$ elements therefore equal the identity at these points in the ordinary tangle algebra. At each point $A_0$ the elements of $H_r$ equal the identity modulo $(A-A_0)^{2^r}$, since orders of agreement add in a commutator. Choose $2^r>D$. Arbitrary closure is linear in the ordinary tangle algebra, including for the reduced bracket at $d=0$ where each matching closes with at least one circle before removing one. Writhe changes by zero because pairwise linking numbers vanish, regardless of orientations through the braid. The map $A\mapsto t$ has nonzero derivative there. This proves the jet claim.

In the integral group ring of the pure four-braid group, $h-1$ lies in the $2^r$th power of its augmentation ideal by the same commutator argument. The pure braid group is generated by conjugates of squares of crossings, by the symmetric group presentation. Expanding by telescoping expresses each pure braid minus one as a sum of single crossing differences with braid factors. Products give alternating differences at $2^r$ sites with the same permutation, and any exterior yielding a knot therefore has the same finite-type tests through order $D$. These arguments apply one insertion at a time.

For completeness the finite-ring argument uses Habiro's expansion as in [Note 15A, pp. 21–22](../jones-moment-15/matrices15.tex). In a nonzero quotient let $b$ be the order of $t$. It suffices to control the reduced colors $J_j$ for $1\le j\le b$, since the expansion uses coefficients independent of $j$ multiplying
$$
 \prod_{i=1}^k(t^j+t^{-j}-t^i-t^{-i}),\qquad 0\le k<j.
$$
Reduction replaces $j$ by its representative in $[1,b]$, with later terms vanishing at the factor indexed by that representative.

Set $S=\mathbb Z[A^{\pm1}]$, free of rank four over $\mathbb Z[t^{\pm1}]$. In $TL_{4(j-1)}(S)$ take the $S$-span $C_j$ of the untwisted $(j-1)$-parallel images of pure four-braids. This is a unital algebra finite as a module by Noetherianity, so $C_j/IC_j$ is finite. Enlarge $L$ by the orders of the images of $\sigma_3^2$ and $\delta$ in the finitely many unit groups. Their conjugates inside the four-braid group also satisfy the resulting congruences, because parallel cabling conjugates the algebra to itself. Thus all the $H_r$ elements reduce to the identity in each such quotient.

The colored closure functional for a fixed exterior can first be formed over the fraction field by inserting the usual $(j-1)$-strand projectors, reducing by the quantum dimension and correcting only the exterior framing. It is $S$-valued on $C_j$ because on each pure braid generator of this span it gives the integral reduced $J_j$ of a knot multiplied by a framing monomial, by naturality of cabling and the projectors. The knot condition persists for every pure substitution. For $h$ the extra framing vanishes. Consequently the reduced colors agree modulo $IS$ and hence modulo $I$ by freeness. This avoids division by a specialized quantum dimension over a finite ring. A zero quotient imposes no constraint.

### Repetition and bounds

Form $T_m$ by repeating $m$ times a layer placing $B$ on each successive pair of adjacent strands, in order. The top-to-bottom connectivity and the preceding tests persist. On the path spaces of $TL_n$ the single factor divided by $a$ acts as
$$
 (1-P_i)+a^{-1}P_i,\qquad P_i=e_i/d .
$$
This is a contraction, strict on any vector with nonzero $P_i$ component. Equality of norms through a whole layer requires every $P_i$ to kill the initial vector, since an equality step fixes the vector. On a block below the top there is no such common nonzero vector. It would span a copy of the through module, contradicted by the full matrix-algebra decomposition. By compactness the normalized layer has norm at most some $\rho<1$ on all these blocks. On the top block it is exactly one. The trace formula gives
$$
 H(T_m)=|a|^{2m(n-1)}\big(D_n/d+O(\rho^{2m})\big).
$$
The leading constant is negative. Applying the proposition to two copies gives the lower bound with $\lambda=|a|^{2(n-1)}$ and $c=-D_n/(2d)$ for large $m$. No choice of gluing enters the constants or the threshold.

For each fixed gluing a diagram costs $O_f(m+1)$ crossings. Conversely $|V_J(t)|\le\|V_J\|_1\le\exp(3 c(J))$ by the elementary bracket expansion in [Note 13](../jones-moment-13/levels.tex). The coefficient mass is at most the total reduced mod-two Khovanov rank by graded Euler characteristic and the triangle inequality. These prove the two size statements. For any prescribed knot, represent it as a braid closure and absorb its braid into a boundary marking of one trivial tangle. This realizes it at $m=0$. In particular all the finite tests may start at the unknot.

## What is still missing

The higher-width condition is necessary on **every** cut. It has content at every width even among fixed-seam knots passing arbitrarily prescribed finite lists of the tests in the claim. These lists are fixed before making $B$. They need not include the tests with growing thresholds or the geometric condition on every summand in the [frozen comparison](../jones-moment-17/target.md). No strict exclusion against that full comparison is claimed. The lower size estimates are for the constructed nonunits, with no primeness claim. There is no change in the established crossing or reduced-rank thresholds of actual nontrivial units or the count of oriented prime units through $N$ crossings.

The first unresolved step toward detection is to force a violating cut on every nontrivial knot. Inserting $B$ generally changes the knot, and the approximation argument supplies no operation preserving the full polynomial of a given unit while changing its prime factors. In fact on the two prepared sides the growth bound forbids that use of the operation. Neither detection nor the possibility of a finite positive number of prime units is decided.
