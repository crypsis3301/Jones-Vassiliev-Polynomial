# Independent review of the crossing count

I reviewed [the candidate](explore.md) at the [round 11 baseline](target.md), checkout 9886e08473f894aaa4a4941c458e15037a510631 and local Notes 08–10. I read the candidate and [Note 04](../../Detection_7/jones-moment-04/analytic.md) before reconstructing the move and count. I subsequently used the [earlier independent review](../../Detection_7/jones-moment-04/count-review.md) and its interval code for the unchanged tree calculation. I take the projection hierarchy and basic template enumeration, rational tangle classification and dissection–tree correspondence as inputs, in the forms cited in Trials 16 and 17. All checks were local.

**Verdict.** The proposed estimate holds for the minimum crossing number \(c(K)\) of oriented classical knots in \(S^3\), counting distinct mirrors and reversals. Both the sum of \(8.998^{-c(K)}\) over all types and that of \(8.997^{-c(K)}\) over \(V_K=1\) converge. This improves the project-wide 9.19 estimate of Note 04. The longer calculation and five-slot refinement below give
\[
 \sum_K 8.995^{-c(K)}<\infty,\qquad
 \sum_{K:V_K=1}8.993^{-c(K)}<\infty .
\]
The question whether every unit is trivial, and even whether only finitely many nontrivial prime units exist, remains open.

## Checking the geometry

Use the candidate's recursive splitting. A strictly cheaper diagram for any summand in a diagrammatic split would give a cheaper connected sum. Thus both pieces have minimum costs, their costs add to the original one and, at a genuine split, each cost is positive and smaller. Choose a minimum diagram and coloring maximizing the number of black regions and then the number of white bigons anew at each node. This terminates with diagrammatically prime pieces admitting both maxima. For a unit both summands are units by multiplicativity, the Laurent unit property and \(V(1)=1,\ V'(1)=0\). No inheritance of a bigon maximum under splitting is needed.

At the selected trivalent white vertex the three incident slots are distinct. Make the two exposed end crossings \(A,B\) consecutive along a horizontal strand, with the third slot \(C\) below. The template supplies a disk around the region and these parts of its three slots, with two upper leads, the endpoints of the moving strand on the sides, and two lower leads. The end crossings have their common white region between them and below the horizontal strand. Its white quadrant is southeast at \(A\) and southwest at \(B\). Thus opposite checkerboard signs mean the horizontal strand is over at both, or under at both. In the appropriate half-ball it is an unknotted boundary-parallel arc, with the rest of the tangle in the other half-ball. The [overpass isotopy](../../Detection_7/jones-moment-02/overpass.md) moves it to cross the lower two leads of \(C\), fixing the endpoints. This preserves both the knot and the crossing count.

A connected projection reaching all boundary ends separates all consecutive boundary sectors, by taking an embedded spanning tree reaching the ends. This applies on both sides of the move. Consequently the exterior sector identifications and colors stay fixed. Inside the disk, the regions consist of the interiors of \(C\) and one extra region between \(C\) and the moving strand. The latter changes from white to black. A path from the fixed boundary to any region in \(C\) crosses the old and new moving arcs with opposite parities, so every internal color of \(C\) reverses. Thus the black gain is \(1+W_C-B_C\), where \(W_C,B_C\) count its internal faces.

For \(|2/3|\), the collected form has two joints on perpendicular axes, hence one internal face of each color. The gain is one. Collection suffices, since at a horizontal joint just the facing sectors become a new region and their color is fixed, and turning a child during a flype interchanges equally colored sectors. This preserves the primary maximum. One may expose the two crossings separately for each vertex test. The same observation proves the old equal-sign test on three exposed crossings.

For the unexposed double twist, the two white sides of \(C\) each have two corners. These are the **top and bottom** sides in the move picture, a quarter-turn from the local convention where the white ends are left and right. Its lateral sides have one corner apiece. Its internal black bigon becomes white, with zero net gain in black regions. The extra region on each side of the move has four corners. Starting between the two upper leads and going clockwise, I obtain

| Boundary sector color | Black | White | Black | White | Black | White |
|---|---:|---:|---:|---:|---:|---:|
| Before | 2 | 1 | 2 | 2 | 2 | 1 |
| After | 2 | 2 | 1 | 2 | 1 | 2 |

Only the white sectors opposite the common region at \(A,B\) could lose a bigon. For single slots these come from neighbors of the tested vertex in the completed white map. Each neighbor has degree at least three. Every incident slot contributes at least one corner to the region in the reclosed projection, including the external tangle at the deleted edge.

Here is a check of that last assertion for nested templates. The external tangle contains at least the original removed crossing. Any disconnected four-ended subdiagram in a knot projection consists of two components with two boundary ends each. A component with crossings can be isolated by a two-point cut. Thicken the component inside its disk, cut back the two end collars a little and fill the holes. The other component reaches the boundary and stays in the exterior. With crossings also on the complementary side this would violate diagrammatic primeness. Thus the external tangle is connected, as are the substituted slots. A boundary sector without a corner would require a separate crossing-free arc. Each neighbor therefore contributes at least three corners to its resulting white region. Neither endangered sector is a bigon, proving a strict secondary gain.

This last test must be applied in the initial, doubly maximizing drawing. Direct single slots and direct cost-two designated twists already have these shapes there. Transformations of an ancestor sum may turn the entire polyhedral child by reflection with crossing switches, preserving the end colors, the tested kinds and the equality relation of the signs. The proper-fraction replacements at a sum only replace designated children of that sum, so cannot alter one of these direct slots in isolation. This justifies transporting the necessary condition. An argument requiring arbitrary flypes to preserve the secondary maximum would have a gap.

## Transfer and computation

The proof of Note 04 §2 works after the new tie choice. In a sum without free crossings, any two opposite proper signs can be interchanged at their fixed residues by inserting a cancelling pair, turning the intervening row by flypes and absorbing the two changes. The pair as a whole preserves the external pairing. Each complementary cost agrees by \(L(a,b)=L(b-a,b)\). At each parent choose a signed vector maximizing the internal black count in the rational children, with the specified tie rule. The order, inherited colors, residues and number of negatives determine the choice. The rest of the row has unchanged black count. This yields at most \(m+1\) vectors with \(m\) proper children and retains the primary maximum. With free crossings the sign is forced as in Trial 16. Normalizing parents first permits turned children to be described in their resulting frames. The degree-three conditions are necessary separately and hence hold jointly on the description.

For the seven states of the candidate let \(I\) be the admissible indicator and \(p_i\) the padded probabilities. In the independent [checker](cr11.py) the only failures are when two exposed signs differ and the third is exposed, is state 5, or is state 4 with both exposed slots single. Form the kernels
\[
 A_{ij}=\sum_k p_k I(i,j,k),\qquad
 B_{ij}=\sum_{k,l}p_kp_l I(i,k,l)I(j,k,l).
\]
With \(D_p=\operatorname{diag}(\sqrt{p_i})\), the two-leg operator is \(D_p A D_p\) and the three-leg Gram matrix is \(D_p B D_p\). The checker tests both signs of \(zc\,D_p^{-2}\pm A\) and the upper bound \(z^2D_p^{-2}-B\) by rational positive pivots. It evaluates the scalar and vector norms and three required traces by direct summation. The candidate's positive-vector criterion is also valid by simultaneous similarity to the symmetric matrices. The path contraction and bridge argument in Note 04 §3 uses only these quantities. In particular the two terminal pairs each contract one common edge by simplicity. The proper cut bound guarantees enough degree-two vertices in each source or sink block, including a triangle attached by one bridge.

The remainder of Note 04 §§4–6 is independent of the state labels. The profile reduction \(SEEE\to E\) retains the terminal corner and hits it. Available reductions are disjoint, so one can reduce the last displayed stem of \(uSE^{a+2}\) first for \(a\ge2\), with the hit strictly before the last corner. This justifies transporting the old offset \(a\) to the new offset \(a+2\). A stem at a mixed black node cannot end at a marked white vertex, since such an endpoint would acquire a half-edge or be an outer vertex. Thus at least two changes in the cyclic neighbor list charge boundary edges, each charged at most twice. The marked-tree bound and its squared version apply. The older interval implementation uses a reachable grammar, substitution of an upper vector for the root cap, upper coefficients in the finite sum and lower coefficients in the tail subtraction.

For the sequence count put \(r=O-T,\ h=(1-Y-r)^{-1}\). Allowing lengths zero and one for a moment gives total mass \(h+(E+T)h^2+2ETh^3\). Marking one rational child gives
\[
 r(h^2+2(E+T)h^3+6ETh^4)+(E+T)h^2+4ETh^3.
\]
Subtract \(1+Y+E+O\) from the mass and \(E+O\) from its marked counterpart. These reproduce \(F(1)\) and \(F'(1)\). The even-denominator prohibition follows by tracing a closed component. For units the two fractions per sign with denominator three allow arbitrary constant Fox colors on each end pair independently, by the order-three twist action modulo three and the complementary horizontal twist. Two such children would give a nonconstant coloring, impossible at determinant one. Thus \(T=2x^3\) for units and \(T=0\) for all knots. The free budget bounds each sign separately and the no-free budget pays the marked plus unmarked sum. All padded categories therefore dominate the corresponding totals by induction on depth.

## Five-slot refinement

At a direct slot write \(D,W,B\) for pairing opposite ends, pairing at the two white sectors, and pairing at the two black sectors, respectively. Leave all undesignated sums and polyhedral substitutions unspecified (\(U\)). The following table refines the padded weights. A repeated row applies to each sign separately.

| State | \(D\) | \(W\) | \(B\) | \(U\) |
|---|---:|---:|---:|---:|
| 0 or 1 | \(x\) | 0 | 0 | 0 |
| 2 or 3 | \(O/2\) | \(O/2\) | \(E\) | \(H/2\) |
| 4 | 0 | \(2x^2\) | 0 | 0 |
| 5 | 0 | 0 | \(2x^3\) | 0 |
| 6 | \(O\) | \(2E-2x^2\) | \(O-2x^3\) | \(w-2x-4R-H\) |

Indeed, a vertical proper fraction with white sectors left and right gives \(W\) at even denominator, \(B\) at even numerator and \(D\) when both entries are odd. Rotating to make the rational child exposed interchanges \(W,B\). The two odd-denominator classes each have mass \(O/2\) per sign and axis. The unspecified part of state 6 is \(2X+P-H\), exactly the unused nonrational budget, including padding. Forgetting the last three columns separately and combining them gives the same designated diagonal test as in the candidate. For a fixed central state \(i\), independent choices on the two tested pairs of the equator have passing mass \(m_i(a)^2\), of which \(m_i(d)^2\) has every equatorial pairing diagonal. The subtraction is valid on the padded classes, including when some classes contain unused weight.

To strengthen that test, label the two trivalent white vertices away from the root \(u,v\) and its endpoints \(s,t\). In cyclic order the four equatorial slots are \(us,ut,vt,vs\), numbered \(0,1,2,3\). The center is \(uv\). The medial graph inside the tangle has eight internal edges, four spokes from the center to the numbered slots and four rim edges joining successive slots. Each numbered slot also has one external end. The two tested pairs are \((0,1),(2,3)\).

Make an auxiliary graph with the eight internal edges as vertices. At a known slot join two such vertices precisely when the corresponding internal ends are paired there. Ignore pairings leading out of the disk and add no joins at unspecified slots.

* At the center, \(D\) joins spokes \(02,13\), \(W\) joins \(01,23\), and \(B\) joins \(12,30\).
* At a numbered slot, \(D\) joins its two rim edges. For \(W\) the spoke joins the rim edge toward the other slot sharing its white endpoint \(u\) or \(v\), the next slot for an even index and the preceding slot for an odd index. For \(B\) it joins the opposite rim choice.

The graph has maximum degree two. A cycle is a closed link component entirely inside the tangle, since each pairing used in it is forced. At least the four exterior ends remain, so this cannot occur in a knot. The all-diagonal equator is one such cycle. Other cycles include a triangular one through the center and slots 0 and 1 when all three have pairing \(W\). The checker rejects precisely the detected cycles by successively joining components, rejecting a join within a component. For fixed center state \(i\) and ordered pairing labels \(r,s\), it first sums the two-slot masses passing \(I(i,j,k)\) at those labels. It then multiplies the two pair totals and the center weight, retaining only acyclic assignments. This is an upper bound with nonnegative coefficients in the refined slot masses. It needs no constraints at other template sizes.

As a separate finite check, I followed the paired ends directly from each of the sixteen internal edge ends, stopping at an exterior or unknown end or upon return to the start. Of the \(4^5=1024\) tuples of pairing labels, 90 contained a forced cycle. The cycle routine agreed on each tuple. These are unweighted tuples before imposing the sign indicators.

## Exact checks and endpoint

I reran the [original 9.19 check](../../Detection_7/jones-moment-04/analytic.py) and the [candidate certificates](exp11_count_plus.py). At 9.19 the free and no-free slacks are about \(1.92538\cdot10^{-5}\) and \(1.76015\cdot10^{-5}\). The independent [cr11.py](cr11.py) uses neither supplied counting program. With \(w=.28986,\ z=.51934,\ c=.92041\) and profile lengths 6 and 4 (squared bound through size 45), the independent cap is \(1.2924611762859282\) rounded. At size cutoff 78 the tail is about .000107709238594612, and the total for sizes at least seven is about .001316468485695220. The first three lines below agree with the supplied program to the displayed precision. The final line adjusts \(H\) alone beyond the proposed unit certificate.

| Base | Scope | \(H\) | Free slack | No-free slack |
|---:|---|---:|---:|---:|
| 9 | all | .000775 | .0000088014 | .0000300712 |
| 8.998 | all | .000760 | .0000042575 | .0000070696 |
| 8.997 | units | .000760 | .0000114816 | .0000122093 |
| 8.996 | units | .000747 | .0000037112 | .0000061817 |

The no-free slack for all knots at 8.997 with \(H=.000760\) is negative, about \(-.0000119027\). This is a failure of that particular parameter choice. For a longer certificate keep \(w,z,c\) and the squared estimate fixed. Extend the main series through 150 tree nodes, corresponding to template size 153. The tail is about .00003390207771924, and the total for sizes at least seven is strictly below .00127343. Use that last rational upper bound in every row of this table.

| Five-slot test | Base | Scope | \(H\) | Five-slot budget | Free slack | No-free slack |
|---|---:|---|---:|---:|---:|---:|
| Equator | 8.996 | all | .000743 | .000282472662 | .0000033084 | .0000090715 |
| Equator | 8.994 | units | .000733 | .000281740916 | .0000057803 | .0000052023 |
| All forced cycles | 8.995 | all | .000737 | .000265560593 | .0000046973 | .0000049182 |
| All forced cycles | 8.993 | units | .000724 | .000264834376 | .0000041755 | .0000040481 |

To reproduce from the workspace root, run the following commands with assertions enabled.

~~~sh
python3 -IB jones-moment-04/analytic.py
python3 -IB jones-moment-11/exp11_count_plus.py
python3 -IB jones-moment-11/cr11.py
~~~

At \(x\) equal to the reciprocal of each certified base, the piece mass is bounded by \(8xw\) by choosing the root coloring, closing crossing and orientation. Every knot in scope has a multiset of such oriented pieces with exact total cost. A multiset determines one oriented connected sum, and every positive-cost piece has weight at most \(x\). The whole series is therefore bounded by \(\exp(8xw/(1-x))\), including the unknot. Dividing the through-\(N\) count by the corresponding base to the power \(N\) and applying dominated convergence proves the little-oh bound. In particular the prime unit count is \(o(8.993^N)\), also after any additional restriction on reduced Khovanov ranks. There is no bound here on an individual rank or any new individual knot exclusion relative to Trial 26 C2. Even one formal prime at every positive cost gives a convergent Euler product for any base above one. The estimate does not supply descent or prime finiteness.
