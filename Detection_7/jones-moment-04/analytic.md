# Global unit count via diagram insertions

Independent starting idea (before archive comparison). For the target at
1cef0bf and rounds 01–03, look for a fixed open tangle which cannot occur
in a size-minimizing presentation of a unit, or replace a local choice of
tangle with a strictly preferred choice. Use positive generating functions
to count the resulting reduction in exponential growth. For a connected
sum tangle with nonconstant Jones polynomial the obstruction is immediate
by multiplicativity, so the main issue is to implement a gain against the
existing counting model. Even an exponential improvement to the count
would leave the proposed liminf inequalities open.

## Proposed global upper estimate

For all oriented classical knot types in the three-sphere, including the unknot, the certificate below gives
$$
  \sum_K 9.19^{-c(K)}<\infty .
$$
In particular $B_N=o(9.19^N)$ by dominated convergence and the same bound holds for all knot types. This is an absolute upper bound on distinct types. The earlier short-interval ratio with $s=\lceil\log N\rceil$ is still uncontrolled. A sparse infinite list of primes is compatible with these estimates.

Inputs at revision 1cef0bf are Detection_6/jones-trial-16/cost.md §§1–4 and jones-trial-17/genus.md §§1–3. The local papers are the tangle and operator arguments of [moment](../jones-moment-01/moment.tex) §§5–9 and the comparison series in [transfer](../jones-moment-03/transfer.tex) §§16–23. What follows independently modifies the slot and triangle counts.

### 1. More tests from the free twists

As in the earlier papers choose a minimum diagram maximizing black regions, split at diagrammatic connected sums and work with a positive-cost piece. This piece is minimum and maximizes black regions for its type. It is a unit whenever the original knot is a unit. Delete one crossing for the tangle decomposition, recording its sign. Retain the distinction between a designated rational child and all other children by the original syntax. The checking of exposed triangles takes place in the whole reclosed diagram.

In a horizontal sum the left and right boundary sectors have the same color. Each joint between successive children contributes one new interior region of this color and no other new interior region. Indeed a connected four-ended projection separates its four boundary sectors, as seen from a subtree joining the ends. The top and bottom sectors concatenate through the joint, and the two facing sectors form the new region. The same observation applies to a crossing as one child. Consequently moving a free crossing to either end by flypes preserves the black count. The intervening children turn over about the horizontal axis, interchanging equally colored sectors. Vertical sums have the rotated rule. A reflection of the diagram together with switching the crossing information preserves feasibility of interior moves. The collected form of a designated rational tangle already gives the continued fraction ending in a pure twist of length at least two, with signs forced by minimality. Collection and recursive collection suffice to put it in that form.

Call a sum exposed if its two ends along the sum axis are white and it has a nonempty free twist. Count singles as exposed too. At either end one can exhibit a free crossing with the same checkerboard sign by moving a twist there. For any one eligible triangle in the white map prepare its three distinct slots separately. The move disk then exists in a maximum-black drawing, so the three signs must agree by the earlier white Reidemeister III test. This is a necessary condition for every eligible triangle individually. It does not require all the end crossings to be simultaneously in place.

### 2. One sign choice given residues and number of negatives

In a horizontal sum with no free twist, specify the residues $r_i\in(0,1)$ modulo one of the $m$ proper rational children and the number $k$ of negative children. The signed fractions are $r_i$ or $r_i-1$. Every choice of $k$ negative positions can be reached. To interchange a positive and a negative, insert a cancelling pair of opposite horizontal crossings in the intervening row, slide to the indicated children by flypes and absorb the two twists there. One child loses one in its fraction, the other gains one. For a twist on the left use the rational flip invariance or the same flype to put the twist on the right. Turns of intervening children preserve axes and interior black counts. The two proper complements have the old cost by $L(a,b)=L(b-a,b)$ in trial 16. This is a replacement relative to the four ends. Vertical sums use the same argument after turning the frame.

Among those choices take the one maximizing the combined number of internal black regions of the designated rational children, breaking ties by earliest negative positions. The gain per changed child is determined by its residue and inherited coloring. All joint regions, the outside, and the numbers of black regions in other children are unchanged. Since the original coloring was maximal, this prescription keeps it maximal. The procedure can be run from parents to children, prior to normalizing any turned nonrational child. The denominators remain fixed and the parent stays undesignated, so restrictions at ancestors are respected. The simultaneous changes at the two summands preserve the external pairing of the row by the relative isotopy. A single change can affect that pairing. The rational children themselves have no polyhedral tests. Every chosen description therefore satisfies all the restrictions in §1 and has at most $m+1$ choices for this sign vector.

### 3. The boundary of a group of triangle tests

Take *any subset* of the eligible white vertices of degree three in a template, call its size $t$, and let $b$ be the number of edges joining this subset to its complement in the completed white plane map. The root endpoints are never selected. For slot weight $w$ and exposed weight $p$ balanced by sign put
$$
 f=p/w,\qquad h=1-f,\qquad s=f/2,\qquad
 B=1-3f^2/4,\quad C=1-f^2.
$$
Use the triangle tensor in moment §6. Each leg has state probabilities $(h,s,s)$ for inert, plus and minus. A selected vertex accepts an inert state anywhere or a constant nonzero triple. We give a bound $w^k z^t c^b$ for the template with $k$ slots, for parameters $0<c,z<1$ satisfying the following checks.

Contract out all unselected vertices first, leaving the unit leg vector $(\sqrt h,\sqrt s,\sqrt s)$ on each boundary leg. In a component of the induced selected graph let $j$ be a vertex's degree there.

* For $j=0$ the scalar is $1-3f^3/4$. Require it to be at most $zc^3$.
* For $j=1$ the squared vector norm is $h+fB^2$. Require this to be at most $(zc^2)^2$.
* For $j=2$ let $P_2$ be the symmetric matrix of the remaining two legs. With a zero state on either leg its entry is the product of the two square roots of the probabilities. Equal nonzero states give $s(h+s)$, opposite states give $sh$. In the basis of the zero state and the normalized symmetric and antisymmetric sign vectors the matrix has blocks
$$
 P_2=\begin{pmatrix}h&\sqrt{hf}\\ \sqrt{hf}&s(2h+s)\end{pmatrix}\oplus(s^2).
$$
* For $j=3$ use the $3$ by $9$ matrix $T$ of moment §6 or its transpose. Its Gram matrix in the same basis is
$$
 G_3=TT^\top=\begin{pmatrix}h&\sqrt{hf}B\\ \sqrt{hf}B&s(B+C)\end{pmatrix}\oplus\big(s(B-C)\big).
$$

Require
$$
 \|P_2\|\le zc,\qquad \|G_3\|\le z^2,\qquad
 \operatorname{tr}(P_2^3)\le (zc)^3,\qquad
 \operatorname{tr}(P_2^4)\le(zc)^4,\qquad
 \operatorname{tr}(P_2^2G_3)\le (zc)^2z^2
$$
where the norms are Euclidean operator norms. The earlier path insertion proof orders the vertices of a 2-connected graph between any distinct terminals so all other vertices have a neighbor on each side of the order. One may start with a path between the terminals.

Here is how to contract every component. Process vertices in order as in moment §6 using the norm of the map from incoming to outgoing legs, tensored with identities on unchanged indices. At a vertex of degree two or three having neighbors on both sides of the order this costs at most $zc$ or $z$ respectively. The scalar and degree-one checks above work without restrictions on the order.

Suppose first the component is 2-connected, with no bridges. There are at least three edges to untested vertices by 3-connectivity of the full map. These are at distinct degree-two vertices. Choose two of these vertices as terminals. If the component has just three vertices, its contraction is $\operatorname{tr}(P_2^3)$. For four or more vertices process the first two as one vector and the last two as one covector. The first two vertices are adjacent since the second vertex must have an earlier neighbor, and there is just one edge between them by simplicity. For degrees $(2,2)$ the squared vector norm is $\operatorname{tr}(P_2^4)$, and for $(2,3)$ it is $\operatorname{tr}(P_2^2 G_3)$, by contracting along their common leg. The same holds in reverse order for the last pair. This pays the claimed separate prices for all four vertices.

For a component with bridges, delete all bridges. Each remaining part is a single vertex or a 2-connected graph. Every surviving edge lies on a cycle, and a cut vertex of a nonsingleton part would need at least four such incident edges. The parts make a tree joined by the bridges. Orient this tree toward one leaf and process in that order.

* Each singleton part with at least two incident bridges has an incoming and an outgoing bridge. A singleton leaf has degree one.
* In a nonleaf 2-connected part choose the endpoint of one incoming bridge and that of the outgoing bridge as terminals. These vertices are distinct by the degree bound. They have an earlier and a later neighbor in the full order, as do the intermediate vertices of the part.
* In a source leaf which is 2-connected take the outgoing bridge endpoint last, and a degree-two vertex first. Such a vertex exists since the whole part must have at least three edges leaving it in the full map and only one is a bridge of the tested component. Its first pair uses exactly the vector estimate above, valid also for a three-vertex part as the bridge endpoint is last. The last vertex has both earlier neighbors and the outgoing bridge. The terminal leaf is handled in reverse.

This gives the claimed $w^k z^t c^b$, as every missing internal leg pays one factor of $c$. The argument uses no restriction on the shapes of clusters of tests.

### 4. Finding boundary edges in a binary tree

Keep the opening and dissection correspondence of moment §8, coming from trial 17. A template of size $k$ opens into a dissection of a hexagon in the angular quadrangulation. Its tree has $n=k-3$ trivalent nodes, $n+2$ stems and the two colors of the quadrangulation. The white inner vertices that stay trivalent during closure are eligible tests. Mark any certified subset of them. Call a black node mixed if one or two of its original three tree incidences lead to marked white neighbors. A stem is counted as leading to an unmarked vertex. Indeed local closure attaches its far end to a vertex acquiring a new half-edge, and completion attaches the remaining stems to outer vertices. Neither endpoint so acquired is marked.

Read the neighbors of a mixed black vertex cyclically in the final angular quadrangulation. The original three incidences are present, including completed stems, and so this list contains both marked and unmarked vertices. At least two consecutive pairs have different marks. Each pair corresponds to the edge of the white map crossing that angular face. It joins a tested vertex to an untested vertex, and it cannot be the deleted root edge. Each such edge has at most two black incidences, since each angular face has two black corners. Thus $b$ is at least the number of mixed black nodes. In particular if $t$ denotes the number of marks and $j$ the number of mixed black nodes, the template probability bound is $z^t c^j$.

### 5. Truncated contour

A profile is a bit mask whose bit $a$ for $0\le a\le L$ certifies that the corner after $a$ more consecutive edge traversals $E$ is protected from local closures. Bit zero concerns the present corner. An unset bit makes no assertion. For a stem $S$ and a traversal $E$ the rules are
$$
 E(v)=\lfloor v/2\rfloor,\qquad
 S(v)=7+\sum_{2\le a\le L-2} v_a 2^{a+2}
$$
where $v_a$ denotes bit $a$. Start at the chosen stem with mask 7. The first three bits after a stem are the protected suffixes $S,SE,SEE$. For $a\ge2$ a run $SE^{a+2}$ reduces by $SEEE\mapsto E$ to $E^a$. The reduction lands strictly before the corner at the end of the run. No closure from earlier in the word can cross this stem before the displayed reduction, and closures elsewhere before it commute with it. Thus protection after $a$ traversals in the old profile certifies protection after $a+2$ following the new stem. The induction may be applied to any cyclic occurrence of the prefix, retaining the one specified run of traversals. Only positions present in the contour are used. This proves both transitions, with truncation only forgetting certificates.

For precision the following is the entire weighted tree rule at argument $w$, with one artificial final traversal back from the root. At input $i$, process each of the two children in order. At current state $a$ an empty child returns $S(a)$ with weight one and mark zero. A nonempty child starts with input $E(a)$ and returns its output including the traversal back. If the two returns are $u,v$, the output of the node is $E(v)$.

* A white node has proposed mark $p\in\{0,1\}$ and requires $p=i_0u_0v_0$, the product of the three bits for the three corners. Its black child calls pass $p$ as the mark of their parent. Multiply by $w z^p$.
* A black node takes as parameter the mark of its white parent, zero for a root stem. Its calls can take either mark on each nonempty white child. Multiply by $w$ and also by $c$ unless parent and both child marks are all equal.

At the tree root use input $E(7)=3$ and sum over the outputs of both white variants and the black variant with parent mark zero. Using 3 instead of 7 at that first corner drops one future bit and is safe by monotonicity of the transitions. An empty root is excluded. Write $A_n(w,z,c)$ for the resulting size-$n$ weight, including $w^n$. The recursion has nonnegative coefficients. Guessing a white mark in the recursion introduces no ambiguity since the returns are determined by the unmarked tree and its entry state.

### 6. Template totals

Let $Q_k$ be the unweighted numbers of templates from moment §7. Let $P_k$ denote a bound on the padded slot weight of the assignments at size $k$. There is no size six. For $k\ge7$ any of the following may be used, with the contour length $L$ allowed to vary from line to line.
$$
 P_k\le Q_k w^k,\qquad
 P_k\le\frac{3w^3}{k-1}A_{k-3}(w,z,c),\qquad
 P_k\le\sqrt{\frac{3Q_k w^6}{k-1}A_{k-3}(w^2,z^2,c^2)} .
$$
In fact each template gives $k-1$ choices of distinguished stem, and the multiplicity of the colored tree is at most three as in moment §8. The probability of surviving all tests is bounded for every such choice separately. Apply the same count to its square and then Cauchy–Schwarz over the $Q_k$ templates to get the last bound.

For $7\le k\le18$ we also use the duality average of moment §7 with the following change. For $t$ eligible vertices take all of them. Set $F(0)=1$, and for $t>0$ set
$$
 F(t)=z^t c^{\max(3,3t-t(t-1))}.
$$
The exponent is a lower bound on the boundary by simplicity and 3-connectivity. With $m=k+1$ edges and $v$ white vertices maximize
$$
 \frac{(m-3a+l)F(a)+(3a-2l)F(a-1)+lF(a-2)}m
$$
over $\max(0,4v-2m)\le a\le v$ degree-three vertices and $\max(0,3a-m)\le l\le\min(\binom a2,\lfloor(3a-3{\bf1}_{0<a<v})/2\rfloor)$ edges joining two such vertices. Omit zero terms. The three counts are precisely root edges with zero, one or two degree-three endpoints. Pair this maximum at $v$ with that at $m+2-v$ and maximize the pair mean over $\lceil(m+6)/3\rceil\le v\le\lfloor(m+2)/2\rfloor$. Multiplying by $Q_k w^k$ gives the fourth bound.

For $k>N$ sum the second bound with denominator replaced by $N$. With $U$ a rational cap on the tree sum the tail is bounded by
$$
 \frac{3w^3}{N}\left(U-\sum_{n=1}^{N-3}A_n(w,z,c)\right).
$$

### 7. Slot budgets and transfer to distinct knot types

Keep the earlier one-axis, one-sign rational weights
$$
 R=\frac{x^2}{1-2x},\qquad E=\frac{x^2(1-x)}{1-x-2x^2},\qquad O=R-E.
$$
Here $E$ means the even-denominator part. Let $H$ budget the one-axis undesignated sums with nonzero free twist. Let $X$ budget all undesignated sums on that axis, and $P$ all polyhedral substitutions. Put
$$
 w=2x+4R+2X+P,\quad p=2x+2R+H,\quad
 D=2x+2O,\quad G=2x+O .
$$
The exposed slots have budget $p$ since just one sum axis has white ends. The total designated diagonal weight including singles is $D$, and the exposed part of it is $G$, since within each sign and axis the odd-odd fraction weight is $O/2$. All these exposed weights split equally by sign. For the $H$ budget the sign split follows by the upper bound per free sign below. Use separate padding for each class up to its budget. Inert slots include the $X-H$ part on either axis. The designated rational list can be included at all depths.

For the five-slot template use
$$
 P_5=(w-p)(w^4-D^4)+p\left[(w^2-3p^2/4)^2-(D^2-3G^2/4)^2\right].
$$
This is the same two-test calculation as in moment §7, now retaining the exact exposed weight within the forbidden all-diagonal equator of designated choices. With an exposed central crossing sign the mass per pair is $w^2-3p^2/4$, and that within the designated diagonal choices is $D^2-3G^2/4$. Add $P_5$ to the bounds of §6 to get $P$.

For the remaining sequence bounds put $Y=X+P$, $T=2x^3$ for units and $T=0$ for arbitrary knots. These are the same two cases as in moment §9. Two even-denominator children in one sum force a closed component. For units two denominator-three children would admit a nonconstant Fox 3-coloring, so there is also at most one of those. Within one sign, these two exceptional weights are $E$ and $T$. Use $u$ to count all designated rational children, putting
$$
 a(u)=\frac1{1-Y-u(O-T)},\qquad
 F(u)=a(u)-1-Y-u(O-T)+u(E+T)(a(u)^2-1)+2u^2 ETa(u)^3 .
$$
This counts sequences of length at least two with one fraction for each residue and the same two exceptional restrictions. For example when both exceptional children occur there are two orders and three gaps for arbitrary ordinary children. With no free twist, the coefficient of $u^m$ is multiplied by $m+1$ by §2. With free twist the sign of each rational child is forced, and a single remaining child must be undesignated. Thus it suffices to check
$$
 X-H\ge F(1)+F'(1),\qquad
 H\ge \frac{2x}{1-x}(Y+F(1)).
$$
The second bound splits equally according to the free sign. It bounds each sign separately, whether or not the tie rule in §2 gives sign symmetry of the underlying list. All these inequalities refer to actual masses of allowed children bounded separately by category. Induction on depth now applies using the fixed padded lists in every template.

There are at most two choices each of outer color, closing sign and orientation. Thus positive-cost pieces have total mass at most $8xw$ at these budgets. Each chosen splitting of a minimum drawing adds the displayed crossing costs and determines a multiset of oriented types of pieces. Every multiset determines one connected sum. Each positive-cost piece has weight at most $x<1$, so the multiset series is bounded by $\exp(8xw/(1-x))$, including the empty multiset. No crossing additivity for arbitrary connected sums is used.

### 8. Reproduction and scope

Run `python3 -IB jones-moment-04/analytic.py` from the workspace root. The exact certificate uses $x=1/9.19$, $w=.28207$, $z=.59849$, $c=.93356$, $H=.00073$, $T=0$. Use $L=6$ for the first tree bound and its tail, with $N=78$. For the squared estimate use $L=4$ through size 45. The 900-entry main system has a rational supersolution at denominator $10^{15}$ found by rounding up in height iteration and checked by substitution. Its root cap is 1.345490487747186. Exact integer convolution with the common weight denominator raised to the number of nodes gives the finite coefficients. The square root bound is rounded up with integer arithmetic. The polyhedral total is approximately .001569470574820746. Both final slacks exceed $10^{-5}$ even without the Fox test.

This is a counting bound for the entire class. The weaker unit-only input with the previous Fox exclusion is unnecessary for this base. In particular the improvement need not reflect a smaller proportion of units. The first unsupported step toward prime finiteness would be to infer any upper bound on the relative final interval from the absolute estimate. For example an abstract free monoid with one formal prime of cost $2^i$ at each $i\ge1$, with additive costs, satisfies the same convergence by the Euler product but has infinitely many primes. No actual family of knot counterexamples is asserted.
