# Review of C

**Verdict.** I verified the conditional statements in [C](c.md) against the setting of [Trial 22](STATE.json), frozen revision `1cef0bf04425265b9c0c4023190469d831350e9f`. No substantive repair is needed. The obstruction concerns actual rational replacements with *all* independently chosen corners knots of determinant one. The Jones conclusions about constant factors and recovery of the bracket from writhes additionally require the same normalized polynomial at every corner. Neither hypothesis on a whole family follows here from a single identity $V_K=1$. Both [questions](CONJECTURE.md) remain open.

## Irreducibility after filling

[Gordon, §2](https://arxiv.org/pdf/math/9704223#page=2) assumes a compact orientable irreducible manifold with torus boundary. The sphere case of the graph hypotheses is explained on page 3. There is no atoroidality requirement. In [Theorem 6.9(iii)](https://arxiv.org/pdf/math/9704223#page=24), distinct reducible fillings force either nonzero finite first homology in a summand or a lens summand. The latter is genuine torsion by [Theorem 4.1 and (Sc)](https://arxiv.org/pdf/math/9704223#page=8). A length-one cycle would be a trivial loop in an intersection graph, excluded by essentiality of the intersection arcs. Thus torsion-free homology of both fillings precludes simultaneous reducibility, including at distance one.

Choose the next torus arbitrarily. For every remaining torus take a basis $(s_i,t_i)$ with $s_i$ a designated corner choice. Let $F$ be a once-punctured torus. In the cap $F\times S^1$ the images are $0$ and a signed fiber generator. Its two surface homology generators survive freely. For $k>1$ all boundary tori before filling are incompressible, since a compressed torus in an irreducible manifold would cut off the whole manifold as a solid torus. The cap boundary is incompressible since the boundary commutator has infinite order in $\pi_1(F)$. The cap is irreducible by the product structure. Gluing along these tori preserves irreducibility by disk exchange on an intersecting sphere. The one-boundary manifold $N$ thus meets Gordon's hypotheses before choosing the slope $a$ on the next torus.

The attachment graph is a tree, so Mayer–Vietoris gives
$$
H_1(N(a))=
\big(H_1(M(a))/\langle s_i\rangle_{i>1}\big)
\oplus \mathbb Z^{2(k-1)}
$$
up to isomorphism. The quotient vanishes by the hypothesis on complete fillings. This calculation works on either side of a separating sphere as well, without requiring that the quotient vanish there. Each side receiving any cap has positive first Betti number. A side receiving none stays unchanged. Thus an essential sphere survives, including a nonseparating one since its complement stays connected. If both partial choices were reducible their capped versions would contradict Gordon. For $k=1$ the same argument uses no caps. All remaining complete choices still satisfy the hypothesis after choosing an irreducible partial filling, proving the iteration.

## The quotient and prime counts

A four-ended rational ball lifts to a solid torus by taking the product model of two trivial arcs and changing the boundary marking. The exterior cover is connected because of nontrivial meridional monodromy. The determinant formula gives integral homology spheres at the corners. Connected sums lift to connected sums and the cover of each nontrivial summand differs from $S^3$ by [the branched covering theorem in Sakuma, Theorem 4.8](https://arxiv.org/pdf/2002.00564#page=29). Hence all composite corners force a reducible exterior cover.

[Dunwoody, Theorem 3.1](https://www.math.unl.edu/~mbrittenham2/classwk/990s18/public/3-manifolds/dunwoody.1985.blms.-.an.equivariant.sphere.theorem.pdf#page=7) applies to the simplicial deck action after subdivision. A disjoint orbit projects to an ordinary sphere avoiding the branch set. All slots meet any one complete knot and are disjoint from the sphere, so the opposite ball contains neither strand nor slot. Its lift contradicts essentiality.

For an invariant sphere, a free action would embed $\mathbb{RP}^2$ in $S^3$. A fixed curve would close into a circle, impossible among the proper branch arcs. For isolated fixed points the quotient surface $Q$ is closed with $2=2\chi(Q)-f$, where $f>0$ counts fixed points. Thus $Q=S^2$ and $f=2$. Locally its link is the quotient of an invariant circle missing the two axis points. The two complementary disks upstairs must each contain a pole, since each is preserved and a disk self-map has a fixed point. The descended circle separates the poles, giving a transverse crossing of the branch arc through the sphere after straightening.

Closing each side by a trivial arc gives a knot for every assignment on that side, since a closed component would persist in a complete corner. A slot-free side closing to an unknot would have a boundary-parallel arc by cutting a spanning disk along the sphere after removing intersection circles. The lifted ball would contradict essentiality. With slots on both sides, prime counts add and independent choices minimize each side simultaneously. Constant Jones factors follow by fixing either side and cancelling in the Laurent ring. A unit factor $t^n$ has $n=0$ by the derivative at one, with its sign fixed by the value there. Splitting either decreases the slot count or removes a fixed positive prime count. Orientation reversals do not affect these conclusions.

## Interpolation and the opening

At $a=e^{\pi i/4}$ the horizontal twist and quarter-turn act on $(u,v)$ by
$$
(u,v)\longmapsto (au,a^{-1}u+av),\qquad (u,v)\longmapsto (v,u).
$$
Both are invertible. Starting from $(1,0)$ therefore avoids a zero vector even at infinite slope. The coordinate $iv/u$ changes by addition of one and negative reciprocation. An independent check uses [Kauffman and Lambropoulou, Theorem 1 and §4.1, Lemma 8](https://arxiv.org/pdf/math/0311511#page=21). Equal projective columns would give equal fractions, hence isotopic rational tangles relative to the marking, hence the same lifted meridian. This proves column independence without fixing the slope sign.

Writing $c_{i0},c_{i1}$ for the columns and $z_i$ for an input, take $b_{i0}=\det(z_i,c_{i1})$ and $b_{i1}=\det(c_{i0},z_i)$. Then
$$
\left(\prod_i D_i\right) B(z_1,\dots,z_m)
=P(A^{-4})\sum_x(-A^3)^{w(x)}\prod_i b_{i,x_i}.
$$
In particular all denominators are one when the *chosen corner basis* is $H,D$ at each site. Arbitrary rational pairs can give nonunit determinants. Invertible changes of basis in each block preserve matrix rank. A two-point sphere gives rank one by the one-dimensional skein space of a ball with two endpoints, with framings fixed in a common collar. For equal polynomials, the $2\times2$ minors vanish exactly when the corresponding sums of writhe exponents agree. Vanishing mixed coordinate differences gives $w(u,v)=w(u,0)+w(0,v)-w(0,0)$ by summation. This proves the stated rank criterion with no geometric converse.

Finally [Gordon, Corollary 6.7](https://arxiv.org/pdf/math/9704223#page=21) directly excludes an unknot and a composite determinant-one knot as distinct one-slot closures. The unknot cover puts the other filling in the setting of surgery on a knot in $S^3$. This retires that construction in [the opening](c-opening.md). It leaves the possibility of a prime unit untouched and supplies no bound on the number of oriented prime units.
