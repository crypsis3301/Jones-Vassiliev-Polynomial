# Pair systems control the JSJ tree

I use the definitions and piece lemmas of [the second manuscript](../jones-moment-20/jones-all-genera.tex) at the hash in [target.md](target.md). I was given the proposal at the end of [quant-review.md](../jones-moment-20/quant-review.md). The proof below develops it and uses the distance so obtained a second time. This is a proposed strengthening of Proposition 6, conditional only on the same diagram, JSJ, visibility and composing-piece facts as there.

**Claim.** For any diagram of a nontrivial prime knot with the simultaneous displaced family of the manuscript,
\[
 J\le \exp\big(O(1+D_2^2)\big).
\]
All constants are absolute. Only nonperipheral tethers are required here. The same argument gives \(J\le\exp(O(1+D_3))\). The claim bounds the tree. Further work on based labels is needed to deduce a knot-type bound from pairs.

## Locating the median with a pair

Write \(L_0\) for the outer leaf over the chosen boundary plane, \(R\) for its incident root lift and \(P=\langle\lambda,\mu\rangle\) for its stabilizer. For each occurrence of a centered triangle at a **nonroot** piece take any corner, and direct both adjacent off-torus sides \(y,z\) out from this corner, in a specified order. The marked pair uses their displaced representatives. Both are nonperipheral. The same physical tether can appear twice, in either direction.

Use as cut the initial displaced foot of \(y\). From a point in its meridian circle base the displaced feet as in the manuscript, going forward less than one turn along the oriented knot, with displacement zero at the cut. Write \(x_y,x_z\) for the based elements. Repeated feet may use the same basing. Extend each basing to its original foot by tracing the displacement backwards. Moving the truncated interval and its two feet through the displacement is a homotopy, so the resulting original based elements agree with the displaced ones. Let \(B_y,B_z\) be these extended initial basings. Let \(c\) be the original torus side of the corner, oriented from the start of \(y\) to the start of \(z\). Record the integer \(a\) in
\[
                     B_y c B_z^{-1}=\lambda^a\mu^b\in P.
\]
Only \(|a|\le3\) is needed. Indeed basing the original feet directly gives absolute exponent at most one, since the difference of the two forward displacements has absolute value less than one and the strand subinterval contributes at most one. Extending over the short displacements changes the two original basings by at most one longitudinal turn apiece, also when a foot crosses the cut. Free meridian choices do not change \(a\).

Lifting from the basepoint along \(B_y\), then around the corner, puts the two directed paths in the tree at
\[
 [L_0,x_yL_0],\qquad
 [L_0,\lambda^a\mu^b x_zL_0].
\]
Indeed changing from the basing \(B_z\) to \(B_yc\) multiplies its lifted endpoint by the displayed peripheral element. The last vertex of their common initial segment is their median with the third side. It projects to a nonroot piece, so their **second** edges, those immediately after \(L_0R\), coincide. This remains true if the quotient walk visits the root several times.

For any second edge at \(R\) different from \(RL_0\), no nonzero power of \(\mu\) stabilizes it. As in the root argument in the manuscript, the stabilizers of two different directions at a hyperbolic root intersect trivially. In the Seifert root cases they intersect in the regular fiber group, whose slope on the exterior torus has nonzero longitude degree. Primeness rules out a composing root. Consequently, for fixed based paths and fixed \(a\), there is at most one integer \(b\) making the second edges agree.

To check transport, let a pair map carry the ordered directed displaced pair to another one with the same \(a\). It carries the cut to the new cut. In the normal circle bundle the forward basings go to forward basings modulo meridian paths. Transport the basepoint in the cut meridian circle. This gives a based isomorphism fixing the two peripheral generators in the corresponding coordinates and taking each \(x_e\) to \(\mu^{u_e}x'_{e}\mu^{v_e}\). One can straighten near the radial feet as in the basing section of the manuscript and then isotope in the exterior to respect JSJ, keeping track of the basepoint. Equivalently, lift the isotopy starting with the chosen based lift. It preserves the chosen outer leaf and gives the same equivariant action on endpoint planes. There is no need for the map to carry the original disk or the original displacements.

Postcompose the lifted map with the target deck translation \(\mu^{-u_y}\). This fixes the target outer leaf and takes the first path exactly to the indicated target first path. Its second path now ends at
\[
                     \lambda^a\mu^{b+u_z-u_y}x'_zL'_0 .
\]
It shares the prescribed second edge with the target first path. The actual target occurrence has this property too, so uniqueness forces \(b+u_z-u_y=b'\). Thus the lifted pair of paths is transported together. In particular the distance \(n\) from the initial leaf to the median along the first side is determined by the ordered directed pair type and \(a\). The argument includes repeated members, equal initial feet and a reversed occurrence. A root center need not have a common second edge and is excluded from this assertion.

Let \(\mathcal N\) be the set of integers \(n\) so obtained over **all** nonroot centered triangles, corner choices and side orders of this diagram. Hence
\[
                    |\mathcal N|\le 7 b_2 .
\]
The number of occupied depths is at most \(1+7b_2\) by visibility, since the same pair and integer \(a\) determine the quotient depth as well. Here and below \(b_l\) counts ordered directed lists of length at most \(l\), with repetition. We can restrict it to nonperipheral members.

## Using the position with another pair

Once \(n\) is known, a comparison may discard \(z\) entirely. Any symmetry matching the first directed side to another transports its tree path up to deck translation, hence matches the vertex at distance \(n\) and the ordered entering and leaving directions there. Even if the quotient piece occurs repeatedly, the specified path position is unique. In particular **a first side, one arbitrary auxiliary tether, and one integer in \(\mathcal N\)** give at most
\[
                          B=b_2|\mathcal N|\le 7 b_2^2
\]
codes for these comparisons. Alternatively retaining both outward sides, the auxiliary and \(a\) gives at most \(7 b_3\) codes.

Choose one vertex of maximum child count at each occupied depth. At a chosen hyperbolic piece \(V\) fix a directed tether \(w_V\) passing through it, using a side of a triangle centered there. For each child \(W\) take a directed side \(y\) centered at \(W\), with its median position \(n\), and record \(((y,w_V),n)\) up to ordered directed equivalence on the pair. This also works for the hyperbolic root since every child is nonroot. Each code determines the child depth, so it is used at only one chosen parent. A comparison takes the specified child to the other and fixes the auxiliary directed tether. After a deck adjustment the tree map fixes one chosen lift of the auxiliary path pointwise, by its ordered endpoints. Take one visit to \(V\) on that path. The lift of \(V\) and its two different incident directions at that visit are fixed. This adjustment does not change which child is matched in the quotient.

The hyperbolic argument of the manuscript now gives at most two children per code. More explicitly, rigidity realizes the actual automorphism on this fixed vertex stabilizer by a lifted isometry, absorbing an inner discrepancy into the lift. The two fixed directions give fixed parabolic points. At the first, placed at infinity, the action on the translation lattice is \(\pm I\) by the torus homology argument, with positive sign on the outer torus. Putting the other point at zero removes translation, leaving only \(z\mapsto\pm z\). These determine the cusp permutations. Fixing a source child for each code bounds its possible images by two. Thus for the number \(t_V\) of codes there are at most \(2t_V\) children and \(\sum t_V\le B\).

At a chosen composing piece \(V\), necessarily nonroot, use the invariant alternating primitive \(q\) modulo \(L=2r-2\) and the prefix corrections of the manuscript. For each used label \(i\), fix a directed reference \(w_i\) exiting over \(V\) via \(i\), and sum \(q\) through its first such exit to obtain \(p_i\). At an active turn on a directed side \(y\) at position \(n\), write \(i,j\) for the entering and leaving quotient labels and \(u_-,u_+\) for its prefix sums over \(V\) before and through the turn. Use separately the two codes
\[
             ((y,w_i),n),\qquad ((y,w_j),n).
\]
Each determines the depth of \(V\), so within a kind a comparison preserves the chosen piece. It carries the relevant label and therefore the reference's *first* such exit to the corresponding first exit. Under the transformation of \(q\) by a sign and a difference of potentials, both \(p_i,u_-\) pick up the same potential \(\psi(i)-\psi(0)\), and both \(p_j,u_+\) pick up \(\psi(j)-\psi(0)\). Indeed the first entry is by the parent and consecutive visits are separated by excursions returning via their exit label. Hence the two codes specify respectively \(p_i-u_-\) and \(p_j-u_+\) up to sign. Their difference represents the corrected primitive \(q'=q+p_i-p_j\). Counting nonzero residues up to sign separately by kind gives \(\sum s_V\le 2B\).

The determinant step of the manuscript is unchanged. Fix a signed expression in these residues once per unordered active turn orbit with one orientation, and use its negative on the reverse. Distinct cusp lifts cannot be interchanged by a surface deck element. This gives an alternating assignment even for residues of order two. The centered triangle equations have integral rows of norm at most six in \(\ell^1\), right sides \(\pm1\) modulo \(L\), and no real solution with those exact right sides by visibility. The minor argument yields \(2r-2\le(s_V+1)6^{s_V}\).

The other pieces have at most one child. Multiplying the maxima, each increased to one when zero, bounds every level size. Summing the logarithms and including the number of levels gives
\[
                       J\le (1+7b_2)\exp(O(1+b_2+B)).
\]
Using the list bound of the manuscript proves both claims with the two choices of code count.

## Limits of this argument

For singletons the three side lengths still give at most \(b_1^3\) candidate positions, hence a depth bound. They do not supply a common map carrying a side and its chosen auxiliary reference. Separate transports need not have the same potential at a composing vertex. Likewise a map matching a child occurrence need not fix the hyperbolic parent anchor. This identifies the missing inference for this method and does not disprove singleton properness. For pairs the quadratic loss arises from choosing the position and the auxiliary pair independently. No linear bound in \(D_2\) is claimed here.
