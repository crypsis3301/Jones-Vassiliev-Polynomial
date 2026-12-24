# Integral gluing at every disk cut

I worked from `dcdfcce1e3889396c889ecd871b7abbe9cff4740`. The target is that every classical knot \(K\subset S^3\) with normalized ordinary Jones polynomial \(V_K=1\) is an unknot. I use the full polynomial throughout. This argument does not prove the target.

## A necessary condition using cheaper knots

Cut a knot diagram along a circle transverse to \(2k>0\) edges, counting intersections with multiplicity. Let \(T\) be the inside with \(n\) crossings, \(E\) the outside with \(m\) crossings, and \(H\) the pairing of the ends by the actual arcs of \(T\). Neither side contains a closed component. Allow **any** pairing \(H\), including a crossing pairing.

There are \(b_k=\binom{2k}{k}/(k+1)\) exterior diagrams \(X_M\), indexed by planar matchings \(M\), depending only on \(H\) and choices at the boundary. All \(T\cup X_M\) are knots. Writing \(c_M\) for the number of cycles in the union of the two abstract matchings \(H,M\), each \(X_M\) uses \(c_M-1\le k-1\) crossings. In \(R=\mathbb Z[t^{\pm1}]\) we have
\[
 V_{T\cup E}\in \big(V_{T\cup X_M}:M\text{ planar}\big).
\]
Thus **for every cut of a unit the indicated knot polynomials generate \(R\)**. In particular they have no simultaneous zero at any invertible argument in any field. If \(m\ge k\), all probes are strictly cheaper than the original drawing. If \(H\) is nonplanar, \(c_M\le k-1\) and \(m\ge k-1\) suffices.

For example take a disk around the closure of any face bounded by a simple cycle of \(d\) distinct crossings with no other diagram in the face. A sufficiently small enlargement contains those \(d\) crossings and meets the two remaining half-edges at each corner. Put this disk on the **exterior** side. Then \(k=m=d\). In any least-crossing counterexample, at every such face, all the generators come from strictly cheaper knots. Every generator that equals one therefore represents an unknot. This conclusion uses no hypothesis on the number or growth of units.

In particular every least-crossing counterexample has at least **four** such tests with at most **five** generators each. Indeed, a crossing minimum has no nugatory crossing, since one can untwist the side cut off there without increasing its internal crossing count. Thus there are no loops or cut vertices in the projection graph. A loop cuts off an empty side by connectivity and parity. At a cut vertex the separated pieces each use an even number of incident ends, hence two each, and their ends cannot alternate by planarity. A separating curve through the vertex would make the crossing nugatory. Every face boundary is consequently a simple cycle, allowing bigons. For the number \(f_d\) of faces of length \(d\), Euler's formula for a connected four-valent plane graph gives \(\sum_d(4-d)f_d=8\). Thus \(2f_2+f_3\ge8\), and \(b_2=2,\ b_3=5\). These face tests need not be independent.

## Proof

Use the bracket over \(S=\mathbb Z[A^{\pm1}]\) with a single circle worth one in a closed nonempty diagram and extra circles worth \(\delta=-A^2-A^{-2}\). Embed \(R\) by \(t=A^{-4}\). The spanning-tree construction in [the baseline tangle section](../../Detection_4/09-tangles.tex) uses full twists to keep orientations fixed for comparison with a planar matching. Here we may reorient each knot separately, so a single crossing suffices.

Given \(M\), take the \(c_M\) cycles of \(H\cup M\) as vertices. Each boundary gap between points on different cycles supplies an edge between them. This graph is connected by going around the boundary. At the gaps in a spanning tree put disjoint small rectangles in the exterior collar, containing the two radial leads. Stagger the rectangles radially if two use the same lead. Replace each pair of parallel leads by one crossing of either hand. Both the crossing pairing and the other crossing-free pairing exchange the original connections between two cycles. Any subforest of these operations merges its cycles along the chosen edges, since the next edge always joins distinct components. The full tree gives a knot.

Resolve every added crossing. The term retaining all original leads has coefficient a Laurent monomial \(A^j\) and matching \(M\). Every other term has fewer cycles against \(H\), by the subforest argument. No interior closed circle arises since every merged cycle still uses arcs of \(H\). This is triangular with invertible diagonal over \(S\). Expand \(E\) by smoothings and eliminate the resulting planar matchings with this matrix. Pair with \(T\) and normalize each closure separately by its writhe. All normalization factors are units of \(S\). This gives an \(S\)-linear expression for \(V_{T\cup E}\) in the knot polynomials. Projecting coefficients onto exponents divisible by four gives the desired \(R\)-linear expression, since every knot polynomial belongs to \(R\).

A direct bounded certificate uses extra probes. In every tree rectangle solve the skein expansion for the original parallel leads, obtaining one monomial times a crossing and another signed monomial times the other smoothing. Use these choices independently across the entire tree. All \(2^{c_M-1}\) outputs are knots, still of cost at most \(n+k-1\). For \(C=n+m\) the sum of the absolute coefficient norms of the resulting Bézout multipliers is at most \(2^{2m+k-1}\), and each is supported in
\[
 |j|\le \left\lfloor (6C+5(k-1))/4\right\rfloor
 \quad\text{in the variable }t.
\]
Indeed \(E\) has \(2^m\) states with at most \(m\) extra circles each, so its total coefficient norm is at most \(4^m\) and its exponents in \(A\) have absolute value at most \(3m\). Each rectangle adds at most two to the absolute exponent and doubles the norm at most. The two writhe normalizations cost at most \(3(C+n+k-1)\) in the exponent. Projection cannot increase either bound. For a unit this is an explicit bounded certificate of one.

## Why a cheaper unit does not follow from the ideal

Even on a bigon of a genuine unknot diagram, both generators can be nonunits. Use four points in a square, horizontal matching \(P\), vertical matching \(Q\), and let \(C_+\) twist the two right leads with hand chosen so that
\[
 C_+P=AP+A^{-1}Q,\qquad C_+Q=-A^{-3}Q.
\]
These are the bracket expansion and curl relation. Let \(J\) rotate the square through a quarter turn, exchanging \(P,Q\). Take \(T=C_+^2 J C_+^3 P\), with diagonal endpoint pairing. The two planar matching closures are exactly the two probes, since each already makes a knot. At \(A=e^{\pi i/4}\) we have \(\delta=0\), and, up to a common factor of absolute value one, \(C_+\) acts on coordinates by \((a,b)\mapsto(a,b+qa)\), \(q=A^{-2}\), \(q^2=-1\). Thus \(T\) has coordinates proportional by a phase to
\[
 (3q,1+6q^2)=(3q,-5).
\]
The pairing matrix at \(\delta=0\) exchanges the two coordinates. The absolute Jones values at \(-1\) are therefore \(5,3\), excluding unity for either probe. Yet adding \(C_+^{-2}\) outside \(T\) and closing with \(P\) gives an unknot. The opposite twists cancel and rotating back gives \(C_+^3P\) capped by \(Q\), which removes the three crossings by curls. The two added crossings form the exterior bigon.

The example refutes extraction of a unit generator from this ideal, even for classical closures and a strictly cheaper probe list. It has immediate cancellations, so it does not address a minimum counterexample. I have no argument that the constraints across different faces force a geometric reduction at such a minimum. The global conjecture remains open here.
