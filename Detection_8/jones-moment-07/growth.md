# A split resolution from a nonsplit tangle

Candidate proof, developed against the local snapshot 1684ecf3224a358500fe43f5c55e726e53ecd396. The input is conditional throughout. No hypothetical knot or tangle is known to exist here.

Write $H$ for the crossingless two-row matching and $D$ for the two-column matching. Suppose a ball contains two proper strings with matching $H$, no circle components, bracket a signed Laurent monomial times $H$, and **no disk separating the strings**. In particular the two-index nonnugatory antiparallel hypothesis in [the earlier prime families proof](../../Detection_4/02b-primefamilies.tex) supplies this input. We use $h$ for total reduced Khovanov dimension over $\mathbb F_2$.

## Result

The input forces a locally unknotted, nonsplit tangle $A$ with the same matching and skein, whose closure by the horizontal caps is a split two-component link. All its band twists are Jones units of a single rank $r>1$, with pairwise distinct nontrivial unoriented prime knot types on both sufficiently distant tails together. In particular, for **every** real $s$ the sum of $h(P)^{-s}$ over oriented prime units diverges. This includes the original reciprocal sum. The abscissa is $+\infty$.

For every $k\ge2$, there is a single rank with at least order $N^k$ primes through crossing number $N$. These ranks tend to infinity with $k$. See [nested counts](growth-counts.md).

## Preparing a nontrivial loop

Remove local knots from the given tangle. The denominator closure is a knot with Jones polynomial a monomial, hence one by its value and derivative at one. Each extracted summand has the same property by span additivity. Thus local removal preserves the bracket condition up to units of the Laurent ring. It terminates by genus additivity for the denominator closure. It preserves absence of a separating disk. Indeed if one exists after removal, shrink the site of reinsertion along its string into a tiny ball off that disk, and insert the local knot there. Call the result of all removals $T$.

It suffices even to assume there is no **horizontal** separating disk. That property also survives removals. Then the full-twist denominator fillings of $T$ are pairwise distinct for all sufficiently distant indices by [KLMWZ, preprint Theorem 5.3](https://arxiv.org/pdf/2109.14049#page=15). Since all are determinant-one knots by substitution, $T$ could not be rational. A separating disk of any slope together with local unknottedness would make it rational.

Use the row construction of the earlier proof with two $T$ boxes and a vertical braid of one full turn, joining corresponding ends cyclically. Write $K$ for this knot. On replacing both $T$ by $H$ one gets an unknot with a capped braid. Thus $V_K=1$. The torus over the boundary of either $T$ box is incompressible in the branched double cover of $K$. Only the following part of the earlier construction is needed.

* By [Bleiler, Lemma 1.2](https://msp.org/pjm/1982/100-2/pjm-v100-n2-p02-s.pdf#page=3) the two tangle covers have incompressible boundary, since $T$ is locally unknotted and has no separating disk.
* Before inserting the three boxes the cover of the connecting region is a circle times a pair of pants. In the cyclic model the solid torus outside the row lifts twice. Each straight two-strand gap lifts to an annulus times an interval joining the two lifts along longitudinal annuli. Thus the base is two disks joined by three strips with three boundary circles, one per box. The regular fiber runs around a pair in a column. The braid filling on the third boundary has distance two from that fiber, giving an annulus base with one cone point of order two. Both leftover boundary tori inject on fundamental groups. For instance modulo the fiber the group is $\mathbb Z*C_2$, in which both boundary loops have infinite order, and the fiber itself has infinite order by the Seifert presentation.
* The normal form for free products with amalgamation now gives the required injections. No recognition of a JSJ graph is needed at this stage.

Let $\lambda$ be the loop around the two upper ends on the sphere of the first box, pushed a little outside the box. It is nontrivial in $\pi_1(S^3\setminus K)$. Its two lifts are essential simple loops on the incompressible torus above, by the standard pillowcase double cover. A null-homotopy in the complement would lift and remain one in the branched cover. After replacing that box by $H$, the loop bounds an embedded disk comprising the separating disk in the box and a short collar. The disk misses the knot. All later modifications outside that box can be kept away from the short collar except at the designated loop.

## Realizing the band

Put two copies $K_1,K_2$ in disjoint balls as a split link $L$. Use the loops $\lambda_1,\lambda_2$ just constructed. Begin with a standard connecting arc $c$ from a small exposed segment of $K_1$ to one of $K_2$, missing all four tangle boxes. Arrange the row diagrams so these segments lie on the outer closing arcs facing each other, with $c$ running straight across the gap. After substituting $H$ in every box this is the usual arc for connected sum of two unknots. Its narrow band, with any number of full twists, gives an unknot. Indeed the capped braids can be straightened away from the attaching segments. Two disjoint spanning disks joined by the band give a disk.

Use basepoints $x_i$ just off the two attaching segments, truncating $c$ at those points. Via $c$, van Kampen identifies the link group at $x_1$ with $G_1*G_2$, where $G_i$ is the knot group based at $x_i$ in its own ball. Modify two short subintervals of the middle of $c$, in the order **2 then 1** as one moves from $x_1$ to $x_2$.

For interval $i$ run a narrow embedded strip out to a short interval on $\lambda_i$. Replace the short interval of $c$ by the two long sides and the complementary arc on $\lambda_i$. To choose the strips, run their cores in the gap, then into the respective ball and up to the loop, avoiding all four boxes and missing the collars up to their ends. They can be disjoint from each other and from the remaining arc by general position for curves in dimension three, followed by taking sufficiently narrow strips. The two cores can first pass on opposite sides of the gap. Each core stays out of the other component's ball. The union of the gap with its own ball has the fundamental group of that factor after deleting the link, since the gap between the disjoint enclosing balls is simply connected. Consequently the resulting arc $\gamma$ satisfies
\[
   [\gamma c^{-1}]=g_2g_1=:w,\qquad g_i\in G_i\setminus\{1\}.
\]
Indeed each $g_i$ is the corresponding loop, in either orientation, based along the original arc and its strip. We compose paths from left to right.

Thicken $\gamma$ to a sufficiently narrow band away from the boxes. After all four substitutions the two detours are removable by disjoint embedded disks. Each is the strip used to form that detour together with the spanning disk of $\lambda_i$. Its interior misses the substituted link and the remaining core. Isotopy across both disks returns the core to $c$. The framing then differs only by a number of twists along the standard arc. This argument works for every extra full twist. Each resulting knot $J_m$ therefore has bracket a signed monomial after restoring the original boxes by skein linearity, and $V_{J_m}=1$.

## The band exterior cannot split horizontally

Suppose a sphere splitting $L$ meets the full connecting arc $\gamma$ transversely just once. Choose the truncation points $x_i$ close enough to the attachments that they and the little meridians there miss this sphere. Moving them closer along the unchanged ends of the two arcs only transports all based groups together. Let $U_i$ be the image subgroup for the side containing $K_i$, based at $x_i$ near its attachment. It is normally generated **within itself** by the meridian $\mu_i$ there. Filling the disjoint boundary sphere by an empty ball gives the ordinary knot complement without changing fundamental group. We have $\mu_i\in G_i$ with the original factor based at $x_i$.

For any $U\le G*F$, the subgroup $U\cap G$ is a free factor of $U$. To see this, take spaces with groups $G,F$ joined by an interval and take the connected based cover for $U$, with basepoint on the $G$ side. It is a graph of connected spaces joined by intervals. Choosing a spanning tree and using van Kampen makes the group of the based vertex space, namely $U\cap G$, a free factor. Applied at $x_i$ this gives $U_i\le G_i$, since killing $U_i\cap G_i$ kills its normal generator and would preserve any complementary factor.

Using the hypothesized sphere and the arc crossing it once, van Kampen now forces
\[
 G_1*G_2=\langle U_1,wU_2w^{-1}\rangle
 \ \le\ \langle G_1,wG_2w^{-1}\rangle .
\]
Here $U_2$ is transported by $c$ into the original coordinates, so using $\gamma$ instead conjugates it by $w$. The right-hand group misses each nonidentity element of $G_2$. In an alternating product of nontrivial factors from $G_1$ and $wG_2w^{-1}$, each latter factor expands as
\[
        g_2g_1\, b\,g_1^{-1}g_2^{-1},\qquad 1\ne b\in G_2.
\]
There is no cancellation with adjacent $G_1$ factors. This contradicts generation.

Use the standard band ball, a small thickening of the band with the two attaching arcs of $L$ inside as horizontal caps. A horizontal splitting disk in its exterior would complete across the ball by the middle cross section between the caps. Its boundary can first be placed at that standard circle by the definition of horizontal splitting. The resulting sphere splits $L$ and meets $\gamma$ just once, now excluded. Thus this exterior tangle is not horizontally split. Its closure by the horizontal caps is the original split link.

## Ranks, distinctness and extraction

In the conventions of [Kotelskiy, Lidman, Moore, Watson and Zibrowius, preprint §§5–5.1](https://arxiv.org/pdf/2109.14049#page=15), the knots are the $1/(2m)$ fillings, possibly after reversing the index. Theorem 5.6 puts all Khovanov components at slope zero. Each pairs with the filling arc with rank its length, independent of $m$, by the calculation of Lemmas 5.4–5.5. Theorem 5.7 gives pairwise distinct unoriented knot types for every integer $m$. These conclusions use the established split-closure implication only. Equivalently one may use the growth and split formulas of [round 06](../../Detection_7/jones-moment-06/unrolling.tex).

Remove any local knots in the band exterior. The extracted summand $J$ is fixed for all indices, including orientation when chosen consistently, and is a unit. The residual knots $Q_m$ remain units. Their common rank is $r=h(J_m)/h(J)$ by the reduced connected-sum tensor product. The residual exterior still cannot split horizontally, since reinsertion away from a splitting disk preserves such a disk. Its horizontal closure is still split. To see this for each removal, put a splitting sphere transverse to the boundary of the local knot ball. Every intersection circle bounds a disk on the sphere disjoint from the link and therefore has linking number zero with the component. It cannot separate the two punctures on the ball boundary. Take a puncture-free disk innermost there and surger the sphere. At least one resulting sphere still separates the two components by mod-two intersection with a joining arc. Iterate to make the sphere disjoint from the ball, then remove the local knot there. A sphere contained in the ball could not separate the components. Apply Theorem 5.7 again for pairwise distinct residual knots.

Call the residual exterior $A$. If its bracket is $xH+yD$, the normalized denominator closures at every full twist have a constant term and a second term proportional to $t^{\pm2m}$, by the two turnback projectors. Taking out the fixed writhe factor gives the equations $x+\delta y=1$ and $(\delta x+y)/\delta=1$ in the normalized coordinates, with $\delta=-A_{\rm br}^2-A_{\rm br}^{-2}$. Thus $x=1,y=0$ in those coordinates. This is the two-closure computation from the earlier proof.

A separating disk of any slope in $A$ would give a rational tangle because there are no local knots. Its knot fillings here would all be unknots, since two-bridge knots of determinant one are trivial. This contradicts distinctness. The branched double cover of $A$ is therefore irreducible with incompressible torus boundary by Bleiler. Its filling slopes have pairwise distance $2|m-n|$ for $m\ne n$. A composite filling knot gives a reducible cover by connected sum and the branched-cover form of the Smith theorem. [Gordon and Luecke's reducible filling distance bound](https://doi.org/10.1016/0040-9383(95)00016-X) allows at most one such index, as in the earlier extraction proof. At most one index could give the unknot by distinctness, and a nontrivial knot has $h>1$ by [Kronheimer and Mrowka](https://arxiv.org/abs/1005.4346) and universal coefficients. Thus $r>1$ and in fact no index gives the unknot.

The proof assumes a nonsplit tangle with the indicated skein. A single ordinary unit attached as a local knot on a strand supplies no such input. In particular, the argument gives no unconditional decision about ordinary Jones detection or the convergence asked in the target.


## Why local knot substitution alone is insufficient

Suppose one forms $K$ by inserting a single knotted arc in an unknot. The outside of the insertion ball with the remaining trivial arc deleted has fundamental group $\mathbb Z$ generated by a meridian. It still injects into the complement after the substitution by an unknotted arc. Thus an exterior loop which dies after that substitution was already trivial in the outside group. This prevents the loop argument above from exploiting a lone ordinary unit by the same local insertion. It does not preclude a different method from a lone unit.
