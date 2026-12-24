# The double cover removes the abelian and central contributions

Use the [Trial 17 cover argument](../jones-trial-17/explore.md) and the [finite-group lemma](perfect.md). We work with classical knots in the three-sphere as in [the baseline](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76c90e6d98f90120aca6980a79e43abd7a). For a unit $K$, write $M_K=Y_2(K)$ and $\Gamma_K=\pi_1 M_K$. This time the source satisfies
```math
 H_1(M_K;\mathbb Z)=H_2(M_K;\mathbb Z)=0.
```
Indeed the determinant is $|V_K(-1)|=1$ and gives the first homology order by the [cyclic cover formula](https://msp.org/gt/2002/6-1/gt-v6-n1-p14-p.pdf#page=4). Use Poincaré duality for the second group.

## Finiteness for a fixed cover

For a nontrivial prime knot the double cover is irreducible and is not $S^3$. The latter is the Smith conjecture. For the former use the [equivariant sphere theorem](https://www.math.unl.edu/~mbrittenham2/classwk/990s18/public/3-manifolds/dunwoody.1985.blms.-.an.equivariant.sphere.theorem.pdf). An essential sphere disjoint from its translate would map to a sphere disjoint from the knot, bounding a ball on the side away from the knot. Its two lifts would bound balls. An invariant essential sphere acted on freely would give an embedded projective plane in $S^3$. An orientation-reversing restriction with fixed circle would put the entire branch locus on the boundary of a quotient disk, making it trivial. In the remaining case the sphere descends to a sphere meeting the prime knot twice, so one side is a trivial arc in a ball, whose lift is a ball. These cases exclude an essential sphere.

We need **finitely many knots for each fixed double cover** in this homology-sphere setting. A uniform bound on that number is unnecessary. Here are the relevant inputs. We consider smooth covering involutions up to conjugacy by homeomorphisms. A conjugacy descends to an equivalence of the quotient pairs, with at most a finite further ambiguity from mirror and orientation choices.

* For nonempty JSJ decomposition use [Flapan's finiteness theorem for manifolds with nontrivial characteristic decomposition](https://doi.org/10.1016/0166-8641(86)90053-2).
* A closed orientable irreducible homology sphere with no JSJ tori is hyperbolic or Seifert fibered by geometrization. In the hyperbolic case use the [geometrization of finite actions by Dinkelbach–Leeb](https://arxiv.org/abs/0801.0803), rigidity and finiteness of the isometry group. In the spherical case lift the action to a finite group on $S^3$ of order $2|\Gamma_K|$, with a specified index-two deck subgroup. The same finite-action theorem linearizes it. There are only finitely many groups and subgroup markings of this order and finitely many real representations of dimension four up to orthogonal equivalence. The quotient pairs therefore range over a finite set.
* In the remaining Seifert case the base surface is $S^2$ since homology surjects onto that of the underlying base. The multiplicities of the singular fibers are pairwise coprime, since a common prime of two orders would give a nontrivial cyclic quotient of the base orbifold group by sending the two cone generators to opposite generators. There are at least three cone points since the fundamental group is infinite with trivial abelianization. The base is hyperbolic. The Euclidean triangular orders and the four order-two points are excluded by coprimality, and a spherical base would give a virtually cyclic group with infinite central fiber or a finite group. An infinite central fiber of finite index is impossible by transfer to that infinite cyclic subgroup, which on it is multiplication by its index. Thus the regular fiber generates the center, because the hyperbolic base orbifold group has trivial center. It is characteristic. Use [Meeks–Scott's invariant fibration theorem as recalled here](https://mat.uab.cat/~porti/main.pdf#page=66) to make each involution fiber preserving. The finite-conjugacy assertion for such involutions on a fixed closed orientable Seifert manifold with orientable base is the input used at the end of [the proof of Lemma 5.11 here](https://arxiv.org/pdf/2510.12372#page=25). We only need that assertion, without any bound uniform over manifolds.

## Rank criterion

Let $b_2$ count distinct profinite completions of $\Gamma_P$ for nontrivial prime Jones units $P$. Finiteness of $b_2$ is equivalent to finiteness of those primes by the preceding argument and [Xu's Theorem D](https://arxiv.org/pdf/2410.16002#page=5). For any fixed nonabelian finite simple $S$ we obtain
```math
 b_2=\sup_G\mathrm{rank}_{\mathbb Z}
   \left\langle \#\mathrm{Hom}(\Gamma_P,G):
        P\text{ a nontrivial prime Jones unit}\right\rangle
```
over the perfect centerless finite targets with unique simple quotient $S$ of [the group theorem](perfect.md). The generated group is inside the positive rationals under multiplication. The same equality holds counting distinct values or removing the prime powers specified there.

Indeed, for any finite list of distinct source types a relation holding for every target group would equate homomorphism counts on two connected sums with different multisets of irreducible factors. The double cover respects knot sums as in the odd-degree proof. The finite-quotient and completed decomposition argument of [Trial 17](../jones-trial-17/explore.md), using [Xu's Theorem 4.1](https://arxiv.org/pdf/2410.16002#page=20), rules this out. Apply the group theorem to this list. The upper bound follows directly from dependence on the profinite completion.

## Which targets are invisible?

Every image of $\Gamma_K$ is perfect. Hence for any finite $H$ one may replace $H$ by the terminal member of its derived series without changing any count. In particular all solvable targets give one. Also **each map lifts uniquely through every finite central extension** of the target. To see this take an extension with abelian kernel $C$ and pull it back along the map. Its class in $H^2(\Gamma_K;C)$ is zero. Indeed a classifying space for $\Gamma_K$ is obtained from $M_K$ by attaching cells in dimensions at least three to kill higher homotopy. Restriction in degree two is therefore injective into $H^2(M_K;C)=0$ by the universal coefficient theorem. Equivalently the factor set of a section is a coboundary, so correcting the section gives a homomorphism. Two lifts would differ by a homomorphism to $C$ and thus coincide. One can in particular divide a target by its center without changing any count.

These are exact restrictions on all units. Their input from the Jones polynomial is just the determinant. The missing inference is a bound uniform in the remaining perfect groups. An analysis confined to abelian or central changes of target cannot supply it.
