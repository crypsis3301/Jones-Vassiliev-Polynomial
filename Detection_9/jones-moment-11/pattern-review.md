# The fixed pattern and its top coefficient in every color

**Review scope.** I checked the prescribed-knot part of [family.md](family.md) against [target.md](target.md) at the stated project baseline `9886e08473f894aaa4a4941c458e15037a510631` and Notes 09–10. I take the companion construction and the data that it matches to the unknot as separate inputs. The coordinator suggested proving nonvanishing by the first possible order at $A=1$ in the spin model. I checked that argument and give a factorization avoiding any convention for signs of linking numbers. The resulting knots are certified **nonunits**. Neither global detection nor finiteness of prime Jones units follows.

## Result

For every oriented knot $K$ there is a fixed pattern $P$ of geometric wrapping two and winding zero, with $P(U)=K$. For every nontrivial companion $H$ the untwisted satellite $J=P(H)$ is prime and the multiplicity for fixed $P$ is bounded. Its genus and unknotting number are bounded in terms of $K$, its bridge number is at most $2b(H)+O_K(1)$, and a surface for it has the same Seifert form as a fixed surface for $K$. In particular $\Delta_J=\Delta_K$. Its exterior maps with degree one to the exterior of $K$ preserving peripheral markings and inducing a surjection of groups. For every target group for which all representations of the companion group are cyclic, pullback is a bijection of the two representation sets.

Suppose $H$ has a reduced alternating diagram with $c$ crossings and at least $c/3$ crossings of each sign. For all sufficiently large $c$,
$$
\operatorname{span}_t V_J=3c+O_K(1),\qquad c(J)\ge 4c-O_K(1).
$$
If $H$ also has a zero-writhe diagram with $c+e$ crossings, then $c(J)\le 4(c+e)+O_K(1)$, and $e=o(c)$ itself suffices to guarantee the sign condition for large $c$. Thus the requested $4c+O_K(k^2)$ estimate holds under the supplied asymptotics. The lower bound has a **constant** error independent of $k$. For $H=C\#(-C)$, where $-C$ is the reversed mirror of a nontrivial alternating knot $C$ of crossing number $c_0$, we get $c(J)=8c_0+O_K(1)$ and a ribbon concordance from $K$ to $J$.

## Choosing and closing the stack

For every nontrivial oriented prime factor of $K$, choose two Wirtinger meridians that do not commute. They exist because the meridians in a diagram generate and a nontrivial knot group is nonabelian. Take short arcs at their endpoints and a ball consisting of a neighborhood of the basepoint, two thin fingers along the basing paths from above the diagram, and the small end neighborhoods. These paths can be disjoint except at the basepoint. The short arcs in the resulting ball are a trivial pair with disjoint cap disks. The complementary ball contains two through arcs from one marked cap to the other.

This tangle has no local knot. Otherwise a local knot ball, disjoint from the removed ball, would carry the whole prime factor. The complementary ball would then have a single trivial arc. Its complement has cyclic group and contains both based meridian loops, contradicting noncommutation. Mark the two removed caps as top and bottom, choosing the individual endpoint orders so that the through strands are straight in their endpoint permutation and the left strand is oriented downwards. Half twists within a cap disk allow these choices without changing the oriented closure or the local-knot property.

Stack these tangles with three or four copies of the tangle $S$ in [Note 10, the five-crossing insertion](../jones-moment-10/composition.tex). The latter is a horizontal join of vertical braid boxes $\sigma^2,\sigma^{-3}$ with the two inner ends joined above and below. Its arcs have straight through pairing and its two-cap closure is the ordinary braid closure of $\sigma^{-1}$, the unknot. For $K=U$ omit the prime-factor tangles. Capping the ends of the whole stack gives the oriented connected sum, by the twice-punctured joining disks completed to spheres.

Turn the stack through a quarter turn to obtain $E$. Its two arcs now have the same-side pairing, one returning at the bottom and one returning at the top. Its annular closure is $P$. The two runs along the core point oppositely, yielding winding zero. Cutting at their seam gives exactly $E$. The satellite with a zero-framed long knot $H$ inserts its two parallel arcs along these runs. The number of copies of $S$ is specified below.

## Primality and bounded multiplicity

Use the branched-cover description of [Note 10, the stack and JSJ sections](../jones-moment-10/composition.tex), including its references to Bleiler's prime tangle criterion and the Smith conjecture. A two-string tangle without local knots is either rational or prime. Indeed, a separating disk would split it into two trivial one-string tangles. Each rational summand has solid-torus cover whose meridian is at positive distance from the filling slope $\mu$ of the marked cap pair. Filling at $\mu$ gives a knot double cover with finite first homology.

The tangle $S$ has no local knots by its unknot closure and is nonrational. A rational tangle with this cap closure would have meridian at distance one from $\mu$, since the filling gives $S^3$. All such slopes arise from the trivial through pair by integral powers of a half twist of the top two ends, by the classification of rational tangles and the Dehn twist action on the cover. Its bracket coefficient of the identity pairing would be a signed monomial, whereas for $S$ it is $A^9-A^5-A^{-7}$ by the two-box expansion in Note 10. Hence $S$ is prime.

In the double cover of the stack the joining disks lift to annuli. Thickening those annuli with boundary collars yields the product of a disk with one hole per summand and a circle. The circle is the cap slope on each inner torus. Fill the rational slots first. The fibration extends over the nonfiber fillings, possibly with exceptional fibers. At least three inner boundary tori and the outer torus remain, so the resulting Seifert manifold is irreducible with incompressible boundary. Gluing in the remaining irreducible, boundary-incompressible prime tangle covers preserves these properties. Rotation only changes the outer marking.

The parallel pair for $H$ has unknot cap closure, since it bounds the long ribbon after capping. It has no local knots. It is nonrational for a particularly simple reason. Either individual arc closes along the ball boundary to $H$, whereas each individual arc in a rational tangle is trivial. Thus the parallel tangle is prime whenever $H\ne U$, without a degree estimate. Gluing the two covers gives an irreducible closed manifold containing the incompressible joining torus. It is not $S^3$, and decomposing the knot into two nontrivial factors would decompose its cover nontrivially. This proves primality, including for composite companions.

The nonzero highest annular coefficient proved below for $j=1$ rules out a disjoint meridian disk, which would place the pattern in a ball. Parity and the exhibited cut now give wrapping exactly two. The multiplicity assertion follows from [Trial 16, Section 1](../../Detection_6/jones-trial-16/satellite.md). For these inputs one can also recover the hyperbolic pieces directly. The nonsplit, non-Hopf pattern-and-axis exterior is fixed. A hyperbolic companion adds precisely its exterior to the multiset of hyperbolic pieces. A connected sum of two hyperbolic companions adds their two exteriors, since only adjacent Seifert pieces can merge at the composing space. Cancelling the fixed multiset and using complement determination suffices up to reversal and reflection in both cases.

## A nonzero first derivative

In $TL_2$ use $d=-A^2-A^{-2}$, identity $I$, turnback $e$ and $p=e/d$. Write the raw bracket of a through tangle as $a p+b(I-p)$. At $A=1$ both eigenvalues are equal to the same nonzero sign for a straight endpoint permutation. In the spin realization below crossings act as swaps. Along each through arc the number of bends is even. Each bend interchanges the two labels, with weights differing by a sign between the two choices of incoming label. The product over an even number of bends is the same sign for either initial label. The operator is therefore a signed identity. Both $p$ and $I-p$ act nontrivially at this point.

The two eigenvalues multiply in the stack. For a copy of $S$ the ratio $b/a$ is $\rho=A^{-4}+A^8-A^{12}$, with $\rho(1)=1$ and $\rho'(1)=-8$. Write $R$ for the product of the ratios of the prime-factor tangles, taking $R=1$ in the empty case. Among $l=3,4$ choose one with $(R\rho^l)'(1)\ne 0$. For the whole stack, rotation exchanges the two planar basis pairings, so the coefficient $f(A)$ of $I$ in $E$ is $(a-b)/d$. Thus $f(1)=0$ and $f'(1)\ne0$. A fixed change of framing multiplies the bracket by a signed monomial, preserving this simple zero.

## All colors by matching cable strands

Choose a blackboard diagram for $E$ giving zero framing on its annular closure evaluated on $U$, adding fixed curls if needed. Use $f$ for this diagram. Let $f_j$ be the identity-pairing coefficient in its blackboard $j$-parallel, cut with $2j$ inputs and $2j$ outputs. Then
$$
 f_j(A)= j!\, f'(1)^j (A-1)^j+O((A-1)^{j+1}).                 \tag{1}
$$

Here is a check directly in the bracket calculus. Use cup $|+-\rangle-A^2|-+\rangle$, cap $-A^{-2}\langle+-|+\langle-+|$ and the crossings $A I + A^{-1}e$, $A^{-1}I+A e$, reading upward. The two straightening identities hold and the loop is $d$. The matrix entry from all $+$ to all $+$ is exactly the identity-pairing coefficient, since every other planar pairing has a bottom cap.

At a crossing the tensor can be expanded into the term following the physical strands, swapping the two labels with a weight equal to one at $A=1$, and possibly one further term. In the latter the adjacent labels are distinct and they travel straight in the projection instead of being swapped, so the labels change along **both physical strands**. Such a choice costs a factor $A-A^{-3}$ on input $+-$ for the first crossing, or $A^{-1}-A^3$ on input $-+$ for the other. Call it a defect. At a bend the two labels must be opposite.

Each of the $2j$ returning arcs has an odd number of bends. With $+$ prescribed at both ends it needs at least one defect along it. At order $j$ each arc has exactly one and there can be no self-defect. The two arcs at any defect must be of opposite types. To see this, count $+$ as $1$ and $-$ as $-1$ on an upward leg. Along a bottom-returning arc, the total change of weight at crossings, summed as outgoing minus incoming with respect to height, must be $-2$. Bends contribute zero and the two boundary inputs have weight $2$. A top-returning arc needs $+2$. Each defect conserves the joint weight of its two strands.

Consequently the order-$j$ contributions split by bijections between bottom and top arcs. For a given bijection, all crossings between distinct pairs are ordinary swaps at $A=1$, carrying weight one independently of the labels. Deleting other pairs leaves for each matched pair precisely the first-order calculation with one defect. Conversely independent choices on the isolated pairs uniquely assemble, with these unit swap weights. Each isolated diagram is a single push-off of each of the original two arcs and has the same framed diagram after shrinking the displacements and reordering vacant boundary positions. In particular its first-order coefficient is $f'(1)$. Multiplication over pairs and summation over bijections give (1).

As a finite check, [ptr11_spin.py](ptr11_spin.py) computes the full spin sum modulo $(A-1)^{j+1}$ on the raw rotated five-crossing tangle. For $j=1,2,3,4$ it gives zero below order $j$ and leading coefficients $4,32,384,6144$, agreeing with $j!4^j$.

Write $e_0(z)=1$, $e_1(z)=z$ and $e_{i+1}(z)=ze_i(z)-e_{i-1}(z)$ for the annular Chebyshev basis, with $z$ the core. Write $E_i(H)$ for the unreduced zero-framed evaluation on $H$. The pattern colored with $e_j$ yields
$$
 E_j(J)=\sum_{\substack{0\le i\le 2j\\i\ {\rm even}}} p_{j,i}(A) E_i(H).
$$
The coefficient $p_{j,2j}$ is exactly $f_j$. Lower parallels in the monic $e_j$ use fewer than $2j$ cut strands. In the $j$-parallel only the identity pairing can close with $2j$ essential circles, and the change to the Chebyshev basis is monic. Thus the highest coefficient is nonzero for **every** $j$. There is a fixed constant $B=B_K\ge1$ with all $p_{j,i}$ supported in $[-Bj^2,Bj^2]$ for $j\ge1$. Indeed the parallels use $O_K(j^2)$ crossings and $O_K(j^2)$ state circles, and the Chebyshev changes have integer entries.

## Crossing-number estimates

Use the diagram bounds and adequate equalities of [Note 09](../jones-moment-09/adequate-review.md). For a diagram with $n=n_++n_-$ crossings, writhe $w=n_+-n_-$ and extreme state circle counts $s_A,s_B$,
$$
\begin{aligned}
 \deg_A E_i &\le 2n_-i^2+2(s_A-w)i,\\
 -\min\deg_A E_i &\le 2n_+i^2+2(s_B+w)i.
\end{aligned}                                                     \tag{2}
$$
Indeed a blackboard $r$-parallel has $nr^2$ crossings and $r s_A,r s_B$ extreme circles by the parallel grid smoothings. Use $0\le r\le i$ in $e_i$ and then the common framing correction $((-1)^i A^{i(i+2)})^{-w}$. For a reduced alternating diagram equality holds at both ends by adequacy, and $s_A+s_B=n+2$. For any connected diagram the sum is at most $n+2$.

Comparing the quadratic coefficients of (2) for the alternating $c$-crossing companion diagram and the zero-writhe $(c+e)$-crossing one gives each signed count at most $(c+e)/2$ and thus at least $(c-e)/2$. In the stated asymptotic range $e=O(k^2)=o(c)$ since $c=2m+w_{\rm word}-s-1$, $w_{\rm word}\ge0$, $s=O(k^2)$ and $k=O(m^{1/3})$. Either endpoint of $E_2(H)$ tends outwards at least as $16(c/3)-4c=4c/3$. Its span is $12c+8$, so the term with $i=2$ at $j=1$ determines both extremes after adding the fixed $i=0$ term. As $E_1(J)=d V_J$ and $t=A^{-4}$, the ordinary Jones span is $3c+O_K(1)$.

For $j\ge2$ and $0\le i\le 2j-2$ either endpoint function $D$ on the companion in (2) satisfies
$$
 D(2j)-D(i)\ \ge\ (2j-i)\big((2c/3)(2j+i)-2c\big)\ \ge\ 2cj/3 .
$$
Choose $j=\lfloor c/(6B)\rfloor$. For large $c$ this exceeds the required minimum color, and $2cj/3>2Bj^2$. Therefore at both ends the highest-color term dominates the entire sum. The span of a product adds, so putting $n=c(J)$ yields
$$
 2nj^2+2(n+2)j\ \ge\ \operatorname{span}_A E_j(J)
 \ \ge\ 8cj^2+4(c+2)j .
$$
Hence $n\ge4c-(2c-2)/(j+1)=4c-O_K(1)$. The upper estimate uses four crossings per crossing in the zero-writhe companion diagram and a fixed diagram for the exterior tangle. For the reverse-mirror double of an alternating $C$, the connected sum of a reduced alternating diagram and its reverse mirror is again reduced alternating with writhe zero.

## Uniform bounds, group map, and ribbon transfer

A fixed winding-zero pattern bounds an oriented surface in the torus. For instance tube a surface for $K$ away from the complementary axis, joining consecutive opposite intersection points. Zero framing preserves linking numbers between cycles on the surface and their push-offs. One way to see this is to subtract the linking pairings for the two embeddings of the solid torus. The difference descends to a bilinear form on the homology of the solid torus and vanishes on two parallel cores. The same surface therefore gives the claimed genus bound and Seifert form. A null-homotopy in the torus to an unknot in a ball, taken generically, uses finitely many crossing changes, giving a uniform unknotting bound. Two nearby push-offs of a bridge presentation away from a monotone interval, with framing adjustments made monotonically and the fixed tangle inserted there, give $b(J)\le2b(H)+O_K(1)$. See also [Trial 16, Section 4](../../Detection_6/jones-trial-16/satellite.md).

Replace the exterior of $H$ by the exterior of $U$ using the map to $S^1\times D^2$ prescribed on the boundary by the meridian-longitude identification. The circle coordinate extends by abelianization, using a collar to make the boundary exact. The disk coordinate extends by contraction. The boundary degree gives relative degree one. Gluing by the identity on the pattern exterior gives degree one on the whole and preserves the meridian and the preferred longitude, the latter determined by null homology. The induced group map is onto by van Kampen, since the boundary already surjects onto the trivial companion exterior group. If each companion representation into a given group factors through abelianization, the same pushout gives the stated bijection, also equivariantly under conjugation. This property passes to a reverse-mirror connected double because the two summands share a meridian.

Finally $H=C\#(-C)$ has the standard ribbon disk. For example, for the long arc of $C$ in a ball, its product with an interval is a disk in a four-ball with this doubled boundary. One sees a ribbon presentation using the height $|x|^2+t^2$ on the product disk $(x,t)$, after placing the proper arc in a round three-ball with transverse radial ends and reparametrizing the interval above $x$ by $|t|\le\sqrt{1-|x|^2}$. This is the disk in the round four-ball obtained by truncating the product cylinder. Its boundary is the two copies of the arc in opposite hemispheres. For a generic arc the only critical points occur at $t=0$ and have index zero or one. Position the interior of the arc through the origin once so that a small concentric sphere cuts off a trivial disk. The remaining shell gives the ribbon annulus from $U$.

For clarity the preservation of ribbon concordance cited in Trial 16 has the following direct construction. In the ribbon annulus choose a thin monotone strip from one boundary to the other, following a generic rising gradient line from the lower boundary avoiding stable sets of saddles. There are no maxima. Trivialize its normal bundle with preferred framing on the lower boundary, which gives preferred framing above by invariance of linking for disjoint concordances. Choose a tubular neighborhood level in the strip, using the two directions normal to its arc in each level. On the complementary rectangle take two sufficiently close parallel copies. By Morse stability these still have only minima and saddles. On the strip insert the fixed cut tangle level by level, matching ends to the two copies with product collars. This glues a ribbon annulus with ends $P(U)=K$ and $P(H)$, since the pattern is a single knot and the two copies run in opposite directions. In particular the output is ribbon if $K=U$.

The review does not require a ribbon condition for the single-companion family. If one counts doubled companions of the prescribed two-bridge family, prime decomposition recovers the prime input up to bounded ambiguity, with twice the leading crossing cost. In the stated large-crossing regime the outputs are prime nonunits close to a prescribed knot in the separately matched data.
