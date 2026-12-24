# Keeping a prescribed count on hyperbolic prime knots

Use the setup of [the exact alternative](rigidity.md) and [the approximation theorem](quantum.md) at ab17fb76. In both constructions the **precise counts themselves** can be realized by infinitely many different hyperbolic prime knots with a fixed bridge bound and unbounded genus. In the former construction the conclusion is conditional on the specified discrepancy in a braid action. The latter construction is unconditional and gives only the stated finite Jones tests. We change the gluing of the entire punctured bridge sphere by conjugation, with no local twisting hypothesis.

## Distance lemma

Let $n=2m\ge6$ be sufficiently large. Write $P_n$ for the pure braid group and $X_H$ for the three finite sets of generating involution tuples modulo simultaneous automorphisms in [rigidity.md](rigidity.md). Let $M\triangleleft B_n$ lie in $P_n$ and suppose that some $h\in M$ acts nontrivially on at least one $X_H$. For any prescribed $\beta\in M$, there are $\beta_i\in M$ inducing the same three permutations as $\beta$ for which the shifted plat bridge distances tend to infinity.

In fact these Hurwitz actions descend to the mapping class group of the $n$-punctured sphere. A product-one tuple defines a homomorphism of the punctured sphere group with the puncture loops marked by the class. Changing the base path acts by common conjugation. The action up to simultaneous automorphisms is precisely the braid action by adjacent Hurwitz moves, with the direction convention chosen accordingly. The disk braid group maps onto this mapping class group, since the exchanged adjacent punctures can be taken on a chain and every orientation-preserving mapping class can be represented fixing a small disk away from the punctures. Thus $h$ acts nontrivially on the punctured sphere. It moves a point of the space $\mathcal P$ of projective measured laminations. Indeed a pure class fixing every curve is trivial. To see this on the sphere, a simple arc between two punctures determines the boundary of a twice-punctured disk, and the arc in that disk is determined up to isotopy by its endpoints. For $n\ge6$ the small side is distinguished. Fixing these curve classes therefore fixes the individual edges of an ideal triangulation, and straightening the edges then the triangles gives the identity.

Let $D_1,D_2$ be the top and bottom disk sets, using a convention where distance for $\gamma$ is the curve graph distance between $\gamma D_1$ and $D_2$. Regard the curves as points of $\mathcal P$. The closures of the disk sets have empty interior by [Ichihara and Ma, Theorem 4.3](https://arxiv.org/pdf/1605.07267#page=5). Use a pseudo-Anosov mapping class $f$ with attracting point $a$ and repelling point $b$ satisfying
```math
 a\notin \overline{h^{-1}\beta D_1}\cup\overline{D_2},\qquad h b\ne b .
```
These are nonempty open conditions on the two endpoints. Use [Maher, Lemma 3.4](https://arxiv.org/pdf/0809.4881#page=20) for the full mapping class group. Lift $f$ to a braid, and if necessary replace it by a positive power acting trivially on the three finite sets. The two endpoints do not change.

With group products acting from right to left, take
```math
                         \beta_i=f^i h f^{-i} h^{-1}\beta .
```
Normality gives membership in $M$ and the finite actions are unchanged. By [north-south dynamics on compact subsets](https://gauss.math.yale.edu/~dk929/doc/papers/ChoiKim_ML.pdf#page=17), $f^{-i}$ sends $\overline{h^{-1}\beta D_1}$ uniformly to $b$. Applying $h$ sends it near $hb\ne b$. A fixed compact neighborhood there avoids $b$, so applying $f^i$ sends it uniformly to $a$. In particular any sequence of curves in $\beta_iD_1$ converges projectively to $a$.

If the distance stayed bounded along a subsequence, take paths of a common bounded length to $D_2$ and pass to projective subsequential limits at every vertex. Consecutive limits have zero geometric intersection by continuity after normalizing representatives. The attracting lamination is filling and uniquely ergodic, so the only projective measured lamination with zero intersection with it is itself. Induction forces the last vertex limit to be $a$, contradicting the choice of $a$. This proves the lemma.

All the shifted plats are knots because the braids are pure. Use [Iguchi and Koda, Section 1.3, equation (2) and the remark after Theorem 1.3](https://arxiv.org/pdf/2105.00631#page=4) to compare the ordinary disk distance with the Bachman–Schleimer distance allowing arcs. The latter tends to infinity as well. The [independent review](prime-review.md) also gives a direct coarse comparison. By [Bachman and Schleimer, Corollaries 6.1 and 6.2](https://arxiv.org/pdf/math/0308297#page=13), the knots are hyperbolic for sufficiently large distance and have genus tending to infinity, since the arc-and-curve distance is at most twice the ordinary genus plus one. Hyperbolic knots are prime.

## Applications

* In the exact construction take $M=[\ker(\mathbb P J_n)\cap P_n,\ker(\mathbb P J_n)\cap P_n]$. It is normal, pure, and active on the chosen alternating factor. Every member already has the full Jones identity on this plat. The distance lemma preserves the three permutations and hence the precise count (1) of [rigidity.md](rigidity.md). For any allowed $j$, choose one sufficiently large active $n$ and obtain infinitely many hyperbolic prime units with that count and bridge number at most $n/2$.
* For fixed $r,I,h$ in [quantum.md](quantum.md), take its final subgroup obtained by intersecting the specified derived group with the kernel of the bracket reduction and the kernel on all transposition tuples. It is normal in the braid group, pure and active on $X_G$ and $X_W$. Its elements have the prescribed Jones congruences and determinant one. Use the distance lemma on the constructed braid. The same $m=m(r)$ works for every required precision, but the actual knots may vary with precision.

A nontrivial count is not needed for the distance lemma. In the case $r=0$ of the second application use a nontrivially acting element of the subgroup for $h$, independently of the target braid $\beta$.
