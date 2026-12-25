# Independent review of the 9.19 estimate

## Verdict

I checked [analytic.md](analytic.md) and [analytic.py](analytic.py) against the local [moment argument](../jones-moment-01/moment.tex), §§5–9, and the supplied baseline 1cef0bf, especially [trial 16](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/1cef0bf04425265b9c0c4023190469d831350e9f/Detection_6/jones-trial-16/cost.md) §§1–5 and [trial 17](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/1cef0bf04425265b9c0c4023190469d831350e9f/Detection_6/jones-trial-17/genus.md) §§1–3. I read the proposed argument before reconstructing the proof. I also wrote an independent interval certificate that does not call either supplied counting program.

With the two qualifications below, the calculation proves
\[
   \sum_{K} (100/919)^{c(K)} < \infty
\]
for **all oriented classical knot types in the three-sphere**, with actual minimum crossing number and with the unknot included. Thus both the full count through $N$ and the restricted count $B_N$ are $o(9.19^N)$.

Two sentences in the version reviewed need qualification.

* In §1 the positive-cost pieces are units **if the original knot is a unit**. The all-knot calculation uses $T=0$ and does not need a Jones hypothesis.
* In §2 it is the **paired** redistribution with the intervening flips that preserves the external pairing. A single fraction change in isolation can alter it. For example, $1/3$ and $-2/3$ give opposite and horizontal pairings respectively. The paired operation is an isotopy relative to the ends of the entire row.

Neither correction changes any count. The argument relies on the cited projection and tree correspondences and on the classification of rational tangles. I checked their applications here, without reproving those external theorems.

## The diagram choices

A cheaper drawing of any piece in a split minimum diagram would lower the total cost. Gluing two checkerboard diagrams merges one region of each color. Either required color beside an oriented gluing arc is available in a positive-cost piece since the color switches when passing through a crossing. Consequently an improved black count on any piece would improve the whole drawing. Deletion at a crossing of a diagrammatically prime positive-cost piece gives the connected prime projection used in trial 16. The hierarchy, rooted simple 3-connected maps and their series are those of [Sundberg and Thistlethwaite, §2, especially pp. 336–338 and (3)](https://msp.org/pjm/1998/182-2/pjm-v182-n2-p06-p.pdf). Only the hierarchy of the projection is required. Crossing data can be restored independently.

For a horizontal row, a connected plane subtree containing the four ends separates the boundary sectors. At each joint exactly the two facing regions form a new interior region, of the left and right sector color. Top and bottom boundary sectors concatenate. A flype across a child reverses it top to bottom, switches crossing information in its reflection and preserves this color assignment and the interior black count. This proves invariance under collecting or redistributing the free crossings. The vertical version follows by rotation. Minimality forces common free sign and the compatible signs of the rational children by the earlier complementary-fraction shortening. A designated rational child collected recursively has a continued fraction whose final twist has length at least two. Its absolute proper fraction specifies this form uniquely, by the Euclidean algorithm. Thus its black count in collected form depends only on the fraction and boundary coloring.

A free twist facing the white sector can supply a crossing at either end with the same checkerboard sign. The opposite white sectors of a crossing give the same sign, since a half-turn interchanges them. For each eligible triangle use the three distinct slot disks to display just its three corners. Their white region is then an actual triangle. Six relative strand orders allow Reidemeister III and would raise the black count. Only the two cyclic comparisons remain, corresponding to equal checkerboard signs. Each test is necessary on the chosen description, even if realizing a different test requires a different placement of the free twists. The deduction does not require a simultaneous realization.

For redistribution write a portion of a row as $A+U+B$ with $A$ positive proper and $B$ negative proper. Insert $[-1]+[1]$ immediately after $A$, then slide $[1]$ across $U$ to obtain
\[
  (A+[-1])+U^{\rm hflip}+([1]+B).
\]
This uses the arbitrary-tangle flype identity and the rational flip lemma of [Kauffman and Lambropoulou, pp. 10–12](https://arxiv.org/pdf/math/0311499). The two new proper fractions are $A-1,B+1$. A reversal of the two signs works in the other order. Each complementary cost agrees by one Euclidean subtraction and symmetry. The other children retain their axes, their rational fractions where applicable, and their black counts. The new diagrams have the same joint count. Repeating swaps reaches every sign assignment with a fixed number of negatives. Maximizing the black count over the rational children and breaking ties by positions thus gives exactly one selected sign vector per residue list and negative count whenever such a row occurs. No data about $U$ is needed to choose the sign vector. The new choices are made from the parent down, so a turned child can be normalized in its new frame. The parent remains undesignated with no free twist and the whole row retains its boundary pairing. Ancestor tests survive. This gives the factor $m+1$ on rows with $m$ rational children.

## The tensor bound

With weights padded by class, let $I(i,j,k)$ be the allowed-triple indicator and $\pi=(h,s,s)$. Contraction against untested endpoints integrates out their independent states. If $a_i=\mathbb E_{j,k} I(i,j,k)$, then $a=(1,B,B)$. The scalar and the squared one-leg norm are $\sum\pi_i a_i$ and $\sum\pi_i a_i^2$. For two and three surviving legs, the independent check uses the matrices
\[
 A_{ij}=\pi_j\mathbb E_k I(i,j,k),\qquad
 B'_{ij}=\pi_j\mathbb E_{u,v} I(i,u,v)I(j,u,v).
\]
Conjugating by $\operatorname{diag}(\sqrt{\pi_i})$ gives respectively $P_2$ and $G_3$ of the proposed proof. The same similarity preserves traces of mixed products. All operations on $A,B'$ use rational numbers. The checker tests both signs of the spectral bound on $P_2$ by leading principal minors, and the upper bound on the positive semidefinite Gram matrix. In the supplied script the one-sided eigenvalue bound on $P_2$ suffices since its entries in the original basis are nonnegative, giving $|v^\top P_2v|\le |v|^\top P_2|v|$.

For the component argument, the induced graph has maximum degree three. A connected bridgeless nonsingleton part is 2-connected because a cut vertex would require at least two incident edges in each of two separate blocks. The selected set avoids the root endpoints, so every nonempty part is proper in the full graph. Three-edge-connectivity supplies at least three edges leaving it. In a nonsingleton part without bridges to other tested parts this supplies three distinct degree-two vertices. With one bridge to another part there are still at least two such vertices available. Two distinct terminals in a 2-connected part admit the required ordering by inserting paths between already placed vertices.

At a source or sink of the order, grouping two adjacent vertices contracts precisely one common edge by simplicity. For degrees two and two the grouped vector has squared norm $\operatorname{tr}(P_2^4)$. For degrees two and three this is $\operatorname{tr}(P_2^2G_3)$. A three-vertex bridgeless component costs $\operatorname{tr}(P_2^3)$. A three-vertex leaf block can instead use a pair at one end and the bridge endpoint at the other. Orienting the bridge tree toward a leaf ensures every nonsingleton internal block has distinct terminals with an incoming and outgoing bridge. Singleton blocks of degree at least two then have neighbors on both sides. This covers isolated vertices and one-edge components as well, by the scalar and one-leg tests. At intermediate steps all bypassing legs carry identity operators. Multiplying the bounds pays $z$ per test and $c$ per missing incident leg, with each boundary edge paid once.

## Closure, marks and multiplicity

The cited [Fusy, Poulalhon and Schaeffer, §§3–5](https://arxiv.org/pdf/0810.2608) give the angular correspondence, the colored stem multiplicity in Theorem 4.8 and the opening injection in §5.2. The full angular map has $k+1$ faces and $k+3$ vertices. Deleting its root edge exposes six boundary vertices, leaving $k-3$ inner vertices. Both endpoints of the original white root edge lie on that boundary. A distinguished stem gives $k-1$ choices per opened rooted object, with at most three preimages per **colored** rooted tree, because only three placements of the required color occur on the hexagon. Both root colors of the tree are included.

A useful precise formulation of the profile invariant labels each contour letter by its terminal corner. On a cyclic word, replace $SEEE$ by an $E$ retaining the last label and record a hit there. Two different available reductions are disjoint because neither can begin inside the other's run of traversals. They commute with their recorded labels, and the length drops each time. Thus the final set of hit labels is independent of order.

For a prefix $u$ and a certified offset $a$, in any cyclic occurrence of $uE^a$ within one turn the last label receives no hit. Following a new stem, the offsets $0,1,2$ are safe because a reduction crossing the stem must start there and run past these labels. Appending a traversal shifts all certified offsets down by one, dropping offset zero. For $a\ge2$, reduce the last displayed stem in $uSE^{a+2}$ first. The hit occurs strictly before the final label, and the surviving word contains $uE^a$ with the same final label. This proves the stem transition by induction, including when the preceding profile is applied to a partially reduced word. Truncation and dropping one bit on root entry only discard certificates. There is no mark test after the artificial final return. Completion attaches remaining stems to the outer boundary. Consequently all three protected corners imply degree three throughout closure.

A stem at a black node ends either on the boundary or at a white vertex that receives a new half-edge. It cannot end at a mark. A mixed black node therefore has both kinds of neighbors in the completed angular map, even after further incidences are inserted. Two or more transitions in its cyclic neighbor list give boundary edges of the chosen white subset. Each such edge can be charged at only its two black corners. This proves $b\ge j$ with the stated mixed count $j$. The deleted white root edge is never charged. For each distinguished stem separately, the same survival probability is bounded by $z^t c^j$. Summing over stems, or first squaring and then applying Cauchy–Schwarz over templates, gives both tree bounds of §6.

## Remaining budgets and numerical checks

For small templates the three root counts sum to $m$, with single incidence count $3a-2l$. The lower bound $l\ge3a-m$ makes the zero-incidence count nonnegative. Simplicity and the proper-cut bound give the stated upper limits and the boundary estimate for $F(t)$. Directed-root orbits have the same size within a fixed map because an orientation-preserving map automorphism fixing one dart is trivial. Duality pairs the two vertex counts. The independent code expands the generating series by a binomial convolution and checks these ranges by filtering candidate incidences.

The favorable axis contributes exactly one copy of the per-axis rational list for each sign. Among diagonal rationals this gives exposed mass $O$ after summing signs. Hence $G=2x+O$, $D=2x+2O$, $p=2x+2R+H$. For the five-slot case the independent calculation enumerates all six classes at each of the four equatorial slots, using the three exposure states and the two designated diagonal statuses. It removes the forbidden closed equator before summing the two triangle tests. For larger templates only the exposed state is needed. Any unused mass may be padded separately to the class caps. In particular the free-twist estimate holds separately per sign before padding.

At $T=0$, put $Y=X+P$ and $d=1-Y-O$. The unmarked sequence and its derivative are
\[
 F(1)=(Y+O)^2/d+E(d^{-2}-1),\qquad
 F'(1)=(E+O)(d^{-2}-1)+2EOd^{-3}.
\]
These follow by distinguishing one rational position, with at most one even denominator. The free twist contributes $2x(Y+F(1))/(1-x)$. Induction on finite hierarchy depth uses the full rational lists throughout. The script [count-review.py](count-review.py) uses independently rounded caps $P=.00158$, $X=.001162$ and allows extra inert padding to $w=.28207$. It generates the reachable productions using sets of offsets, verifies an upper vector by substitution, and rounds the coefficient convolutions outward at scale $10^{40}$. The tail subtracts **lower** bounds for the first 75 coefficients. The finite part uses upper bounds. A separate [finite check](count-review-contour.py) runs direct cyclic reductions on every rooted ordered binary tree through ten nodes, checking every protected corner and both colorings. It compares the two exact initial generating series against the reachable productions. These finite tests supplement the inductive proof.

To see why pruning the tree system is valid, start with the empty child and add every possible parent state whenever both child states are already present, stopping after a full pass with no changes. Induction on height includes every finite tree, even when its subtrees need different numbers of passes. Each production is recorded once. Given the parent state and ordered child states, each intermediate profile is determined, including the stem transition for an empty child. Thus there is no multiplicity to recover when identical productions from different passes are merged. The height bound uses the whole resulting nonnegative polynomial system.

Run from the workspace root.

```sh
python3 -IB jones-moment-04/analytic.py
python3 -IB jones-moment-04/count-review.py
python3 -IB jones-moment-04/count-review-contour.py
```

| Quantity | Supplied certificate | Independent interval certificate |
|---|---:|---:|
| Main system entries | 900 | 805 reachable |
| Root cap | 1.345490487747186 | 1.345490487746835 |
| Five-slot term | .000357030152394352 | .000357030152394352 |
| Polyhedral estimate before rounding the budget | .001569470574820746 | .001569470574820439 |
| Free-twist slack | .0000192537713282 | .0000181597742819 |
| No-twist slack | .0000176015159682 | .0000111043476772 |

The independent slot slack is about $1.88317\cdot10^{-6}$. All reported decimals are for inspection. The inequalities are checked with integers and fractions. The direct finite test covered 23,713 tree shapes, found no protected corner hit, and reproduced both coefficients at every size through ten.

I also compared every exact finite coefficient from the supplied program to the independent intervals. All 75 main and 42 squared coefficients lay inside, with maximum interval widths $3.06\cdot10^{-38}$ and $2.3\cdot10^{-39}$ respectively. The two calculations agree exactly for all template counts through 78 and all duality bounds through 18. This cross-check can be reproduced separately.

```sh
python3 -IB - <<'PYTHON'
from runpy import run_path
a = run_path('jones-moment-04/count-review.py')
b = run_path('jones-moment-04/analytic.py')
w,z,c = map(a.get, ('w','z','c'))
assert [q for k,q in a['counts'](78)] == list(b['baseline']['template_counts'](78))
for k in range(7,19):
    assert a['small'](k+1) == b['small'](k+1,z,c)
for L,p,n in [(4,2,42),(6,1,75)]:
    _,lo,hi = a['series'](L,p,n)
    v = b['coefficients'](b['system'](L,w**p,z**p,c**p),n)
    assert len(v) == len(lo) == len(hi) == n+1
    assert all(l <= t <= h for l,t,h in zip(lo,v,hi))
    print(n, float(max(h-l for h,l in zip(hi,lo))))
PYTHON
```

## What follows

One crossing for reclosure and at most two choices each for color, crossing sign and orientation give piece mass at most $8xw$. Use only piece types appearing in a chosen maximum-black splitting. Their multisets determine oriented connected sums. Costs add in those chosen drawings and each positive piece has weight at most $x$. The multiset product is therefore at most $\exp(8xw/(1-x))$, without any assertion of general crossing additivity. Dividing the cumulative counts by $9.19^N$ gives the little-oh estimate by dominated convergence.

The first missing inference for the original problem is a relative bound on the mass appearing in the last $\lceil\log N\rceil$ crossings. An abstract free commutative monoid with one prime in each positive degree has convergent Euler product at $100/919$ and infinitely many generators. The all-knot bound does not prove prime finiteness or Jones detection.
