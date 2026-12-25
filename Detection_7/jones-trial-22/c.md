# C. Common spheres for independent rational tangle replacements

**Status.** The ordinary Jones detection and prime finiteness questions remain open here. The independent [opening](c-opening.md) proposed a way to turn a single hypothetical unit into a tangle with two known closures. There is a topological obstruction to that step. It extends to independent choices at arbitrarily many sites. The sphere argument uses the determinant alone. The full polynomial enters in identifying *constant Jones factors* and in computing the bracket at every other filling from the corner writhes.

## Statement

Take a link diagram with the interiors of $m\ge1$ disjoint four-ended balls left open. At each slot choose two rational tangles with distinct meridian slopes in the double branched cover. Call the resulting $2^m$ independent fillings corners. Suppose all corners are knots $K_x$ of determinant one.

* If the exterior double branched cover is irreducible, some corner is prime or the unknot. One may select slots in any order, always retaining an irreducible partial cover.
* If every corner is composite, the exterior contains a sphere meeting the strands twice which either cuts off a nontrivial knot common to all corners or separates the slots into two nonempty groups. The latter sphere gives a connected sum formula $K_x=J_{x_I}\#L_{x_{I^c}}$ for each filling, allowing trivial summands. Orientations may need reversing on individual summands. A sphere separating slots need not be a nontrivial decomposing sphere in every filled knot.
* If also $V(K_x)=P$ identically for all corners, each side of any such split has constant normalized Jones polynomial on its own choices and their product is $P$. If $P=1$, both sides are Jones units. In particular, if the smallest number of nontrivial prime factors of a corner is $r$, then one can achieve this minimum by choosing $r$ prime factors from fixed exterior factors and prime corners of independent pieces, each with a constant Jones polynomial on its piece. An exterior factor can be split directly into primes.

Here the last assertion for fixed factors means a separate constant polynomial for each prime factor. The prime knots selected in distinct pieces can coincide. No assertion is made that a single Jones unit supplies these independent replacements.

## Why one can keep the cover irreducible

For a compact orientable irreducible manifold with a single torus boundary, two distinct Dehn fillings with torsion-free first homology cannot both be reducible. Indeed [Gordon, Theorem 6.9(iii)](https://arxiv.org/pdf/math/9704223#page=24) forces a summand with nonzero finite first homology in at least one filling. The lens space case in that theorem also has this property by [Theorem 4.1 and (Sc)](https://arxiv.org/pdf/math/9704223#page=8), since the Scharlemann cycle has length at least two. First homology of a summand is a direct summand of first homology. This covers distance one too.

Let $M$ be a connected compact orientable irreducible manifold with $k$ torus boundary components, with two slopes at each as above, and all complete choices integral homology spheres. We show the two choices on the next torus $T$ cannot both give reducible manifolds, even when $k>1$. Fix one designated choice $s_i$ on each other torus. Glue to each other torus a copy of
$$
 C=F\times S^1,\qquad F=\text{a once punctured torus},
$$
taking $\partial F\times\{*\}$ to $s_i$. Take orientation reversing gluings. These pieces are irreducible with incompressible boundary by the product description. For instance their interiors have universal cover $\mathbb R^3$ and the boundary subgroup injects by the surface group presentation. For $k>1$ each torus in $M$ is incompressible, since compressing a torus in an irreducible manifold would exhibit a solid torus with no other boundary. Gluing across incompressible tori preserves irreducibility by the innermost circle argument. The resulting manifold $N$ has boundary $T$ alone. For $k=1$ take $N=M$.

For either choice $a$ on $T$, Mayer–Vietoris gives
$$
 H_1(N(a);\mathbb Z)\cong
 H_1(M(a,s_2,\ldots,s_k);\mathbb Z)
 \oplus \bigoplus_{i=2}^k H_1(F;\mathbb Z)
 \cong\mathbb Z^{2(k-1)}
$$
after numbering $T$ first. In each cap the boundary of $F$ maps to zero and the fiber to a free generator. The two boundary relations kill $s_i$ and eliminate that generator. The remaining two generators from $F$ are free, and the graph of attachments is a tree.

An essential sphere in $M(a)$ stays essential in $N(a)$. A nonseparating sphere stays nonseparating. On either side of a separating sphere, a side receiving no cap is unchanged and a side receiving a cap has nonzero first homology from its surface generators by the same calculation. Thus no side becomes a ball. Applying Gordon to $N$ proves the step. Iteration gives an irreducible complete choice.

In our setting, a rational tangle lifts to a solid torus and the unfilled exterior lifts to the same connected manifold for all choices. The cover is specified by sending each branch meridian to the nonzero element of $\mathbb Z/2$ in the punctured three-sphere with strands removed. These meridians normally generate because the sphere with the balls removed is simply connected. The closed covers are integral homology spheres by $|H_1(\Sigma_2(K))|=|V_K(-1)|$ [as used in the baseline](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/1cef0bf04425265b9c0c4023190469d831350e9f/Detection_4/02b-primefamilies.tex). A composite knot gives a reducible cover, since the double cover respects connected sums and a nontrivial knot has cover different from the sphere by [Sakuma, Theorem 4.8](https://arxiv.org/pdf/2002.00564#page=29). This proves the first assertion.

## Descending the sphere and iterating

If all corners are composite, the exterior cover is reducible. By [Dunwoody's equivariant sphere theorem](https://www.math.unl.edu/~mbrittenham2/classwk/990s18/public/3-manifolds/dunwoody.1985.blms.-.an.equivariant.sphere.theorem.pdf#page=1) there is an essential sphere invariant under the covering involution or disjoint from its translate. Use the piecewise linear version with the lifted triangulation. A disjoint pair projects to a sphere away from the branch set. In any full filling the entire knot lies on one side, hence so do all slots, each of which meets the knot. The other side is an empty ball lifting to two balls, a contradiction.

On an invariant sphere a free involution would give an embedded projective plane in the three-sphere. A reflection would give a fixed circle, impossible since the exterior branch set is a collection of proper arcs by the knot hypothesis. Thus the sphere involution has exactly two fixed points and quotient a sphere meeting the branch set twice. This also follows by taking a triangulation of the sphere invariant under the involution, observing that its fixed set has no circles, and using the Euler characteristic formula for a branched double cover. Locally at an isolated fixed point the link in the ambient space is a sphere on which the involution rotates by a half turn, with the link of the invariant sphere a free invariant circle separating the two poles. The quotient is therefore a transverse meeting up to local straightening.

Cut at the quotient sphere and close each side by an unknotted arc. The independent knot fillings on the two sides give the stated sum. If one side has no slots, its knot is nontrivial since a trivial arc has ball cover. A proper arc is trivial if its closure by an unknotted arc is trivial, by the usual disk argument for connected sums. If both sides have slots, the formula follows directly by the two-point cut. No closed component can remain on either side for an allowed filling.

Each side still has determinant one at every corner by multiplicativity. For equal full polynomials, fix the choices on one side and cancel its nonzero Jones polynomial to see that the other side has constant polynomial. The same argument applies with sides exchanged. If $P=1$, the factors are Laurent monomials and equal one by $V(1)=1$ and $V'(1)=0$ for knots. Repeat the splitting on any piece having all corners composite. This terminates by induction on the lexicographic pair (number of slots, minimum number of prime factors), since splitting into two nonempty groups lowers the first entry and stripping a fixed nontrivial factor lowers the second. For a piece with a prime or trivial corner the minimum is already attained by a prime or trivial corner. Minimum prime counts add because the choices are independent.

## Exact bracket test

Draw fixed framed diagrams in all slots and fix the exterior diagram. Write $w(x)$ for the writhe of the resulting knot, independent of its orientation. For any slot partition $I,J$ realized by an exterior two-point sphere, the matrix of brackets $B_{u,v}$ indexed by the choices in $I,J$ has rank one over $\mathbb Q(A)$. Indeed cut the framed link at the sphere. Each relative bracket with two endpoints is a scalar times the unique crossingless arc. The gluing of the two arcs contributes a fixed framing factor, independent of either choice. This argument does not require the separating sphere to be visible in the projection.

When all normalized polynomials equal $P$, the bracket with unknot value one is
$$
 B_{u,v}=(-A^3)^{w(u,v)} P(A^{-4}).
$$
Rank one forces $w(u,v)+w(u',v')=w(u,v')+w(u',v)$ for all choices by cross multiplication. In particular form a graph on the slots by joining two whenever their mixed second difference of writhe is nonzero at some setting of the other slots. A connected graph excludes every nonempty split. Thus if all corners are composite with this exact equality and determinant one, a connected graph forces a common nontrivial local knot. For $P=1$ that knot is itself a Jones unit. The writhe implication itself is topological. Even for unequal polynomials, the connected sum formula makes the matrix of normalized polynomials rank one across a genuine split, giving the same cancellation. There is no converse proved here.

The extra information from equality on all corners is that the writhe test computes the rank of the *entire* framed gluing form across any proposed partition. In fact the entire form can be recovered. Let $D_i(A)$ be the determinant of the two bracket columns at slot $i$ in the crossingless basis $H,D$ of horizontal and vertical pairings. These determinants are nonzero. To see this, set $A=e^{\pi i/4}$ so the loop value is zero. For a rational column $uH+vD$, the projective coordinate $s=iv/u$ starts at zero on $H$, changes to $s+1$ on horizontal addition of $AH+A^{-1}D$, and to $-1/s$ on a quarter rotation. The first rule follows from $D^2=0$ for horizontal composition at this value and $H$ being its identity. These are also the meridian slope rules in the pillowcase convention with $H$ of slope zero, choosing the sign so the indicated half twist adds one. Indeed a half twist lifts to a Dehn twist parallel to the vertical pairing and the rotation swaps the axes with one sign. These moves and their inverses generate rational tangles. Hence distinct meridian slopes give independent columns already at this specialization.

Consequently the corner brackets are entries in a product basis over $\mathbb Q(A)$. With equality they are completely specified by $P$ and the writhes. Given any other framed inputs $T_i$, expand each in its two columns by Cramer's rule. Multilinearity then gives
$$
  P(A^{-4})\ \mid\ \Bigl(\prod_i D_i(A)\Bigr)\langle T_1,\ldots,T_m\rangle_{\mathrm{exterior}}
  \qquad\text{in }\mathbb Z[A^{\pm1}].
$$
For the two crossingless choices per site all denominators are one. For $P=1$ this divisibility alone is empty, although the interpolation formula still specifies the form. In particular the mixed writhe test then certifies rank one across a partition exactly when all mixed differences across that partition vanish. Sufficiency follows by telescoping coordinate differences along paths in each block. This is a statement about the bracket form, without a claimed converse yielding a sphere.

## Test of the opening and comparison

Already at one slot an unknot corner and any composite determinant-one corner are impossible. The unknot filling makes the cover a knot exterior in the three-sphere. For a nontrivial surgery knot [Gordon, Theorem 6.5](https://arxiv.org/pdf/math/9704223#page=21) forces a nontrivial lens summand in a reducible surgery. For a trivial surgery knot any integral homology sphere filling is the three-sphere. This refutes the proposed unknot versus doubled knot construction at any distance. More generally a cube of determinant-one knots containing an unknot and a composite must contain a prime, by following a path between the two.

The frozen [prime-family argument](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/1cef0bf04425265b9c0c4023190469d831350e9f/Detection_4/02b-primefamilies.tex) uses the distance bound for reducible fillings along a one-parameter strip after removing fixed summands. The above uses the homological alternative even at distance one and caps the additional boundary components to allow independent slots. [Trial 21](../jones-trial-21/RESULTS.md) gives a necessary algebraic condition at a single cut. A single polynomial equality does not by itself give the independent corners here. The general Jones conjecture and finiteness of its prime exceptions have therefore not been reduced to the independent-corner case. No assumption about a second successful twist is available for a given knot.
