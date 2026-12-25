# Review of the single-insertion criterion

I reviewed [force.md](force.md) and [force.py](force.py) against [the target](target.md) and the local snapshot `1684ecf3224a358500fe43f5c55e726e53ecd396`. I read the candidate before reconstructing the braid. I used the local statements of the cited topology and Khovanov results. In particular the finiteness of conjugacy classes of strong inversions in the reference to Watson is an external input whose original text I did not inspect in this local review.

**Verdict.** The conditional implication checks out with those inputs. It admits a stronger formulation. Let $B$ be the complementary tangle after removing its local knots, with the marking and possible mirror fixed. If $B$ is nonrational and $B\cup S_0$ is a unit, then **every** $B\cup S_n$ is a nontrivial prime unit of rank exactly $h(B\cup S_0)$, and every knot type occurs only finitely many times. The rank equality holds for every fixed complement making a knot, without any Jones or essentiality hypothesis. The two key points are that the split resolution works in the complement of the crossing ball and that $K_0$ has determinant one with a nonunit polynomial.

## Diagram and rank

In signed indices on the twelve strands the four blocks of the middle braid $[[X,Y],[Z,W]]$ are
\[
 X=(3,2,2,3),\qquad Y=(4,5,5,4),\qquad
 Z=(8,7,6,5,5,6,-7,-8),\qquad W=(9,10,10,9).
\]
For instance the first two letters of $Z$ bring the single fifth core over to the seventh position beside the doubled third core. After the loop they are undone. The entire middle word has length 80. Each of these four blocks is pure and the oriented writhe of their commutator vanishes for any orientation on the incoming strands.

Just below the initial crossing the bottom matching pulled back through the last shuffle is
\[
 (1,4)(3,5)(6,7)(8,10)(9,12)(11,2).
\]
The top pairs there are $(1,2)(3,4)(5,7)(6,8)(9,10)(11,12)$. This gives the stated trace. The two variable pairs both lie on the long arc of $S_n$, the short one following the bottom $(6,7)$ cap through the pure braid. Both variable pairs are antiparallel in every knot closure. The shuffle contributes zero, the initial crossing contributes $-1$, and the opposing full turns cancel. Consequently $w(K_n)=-1$. With identity in the crossing ball the writhe is zero.

Each doubled pair follows a thin strip disjoint from all other strips through the cable. A cap on the pair can slide through this strip, leaving the remaining cabled braid with the corresponding core forgotten. Deleting core one, three or six kills respectively $X$, $Y$ or $W$, hence the commutator. No internal twist on a surviving pair is introduced because the cabling uses parallel sides with zero internal winding. In the identity filling the cap on $(5,6)$ deletes core three. The same pullback in the straight braid gives the same result. In either outer four-position block, after the middle braid is straightened the two outside strands pass over the inside ones and join at the inner bottom cap. With the two top caps this gives an overpassing arc which slides to a cap on the inner pair above the twists. The turns become curls. Hence the identity filling gives one unknot.

Now give the two variable sites arbitrary independent integral full twists. Cut one pair transversely and put caps on both sides. The lower cut cap deletes the associated core through the middle braid. The cut block's overpassing arc and upper cut cap enclose a separated unknot after untwisting the curls. The intact block reduces to an arc. **All these moves take place outside the initial crossing ball.** With $B$ in that ball the remaining component can be knotted. It is one component because both sides of the cut lie on the long arc, travel in opposite directions and the original closure is a knot. With the initial crossing it is an unknot since that crossing curls against the lower cap.

The two resolution marks are on different components, one on the isolated unknot and one on the remainder. Reverse the surgery to get a band joining split knots. [Wang, Theorem 1.8 and Remark 1.9](https://arxiv.org/pdf/2006.01070#page=7) give constant reduced mod-two rank for its full twists. Equivalently, the split corollary and the band formula of [Moment 06](../../Detection_7/jones-moment-06/unrolling.tex) give only terms with $p_\gamma=0$, hence a constant sum. Change each twist number in turn to obtain the exact rank equality. The weaker gluing bound in the candidate also follows from the stated gluing formula. For a pair of nonparallel directions the determinant is bounded by the product of coordinate one-norms. For parallel special lengths $l,m\ge2$ one has $2\min(l,m)\le lm$. Each pair needs only one bound.

In the crossing filling the smoothing of the crossing change that removes one turn is the two-component unlink up to curls. The Jones skein relation gives $V_+-1=t^2(V_--1)$. Opposite turns cancel. The identity and crossing filling functionals are independent over $\mathbb Q(A)$ by the pairing determinant and the nonzero coefficient of the second smoothing. Fixed writhes now give equality of brackets in the marked tangle module. A fixed complement preserves equality by linearity. The normalized Jones polynomials agree since the attachment pairing, exterior orientation and total writhe stay fixed. Mirroring the input also preserves the argument.

## The diagonal preserves both Khovanov gradings

For the stronger statement use the shifted-summand form of Wang's theorem over $\mathbb F_2$. Write $J_B$ for the diagram obtained by replacing $C$ with the identity and removing both outer blocks, keeping $B$ in the initial ball. Each intact straightened block has just one arc joining its lower outside positions. Each cut block has the **same** arc between those positions plus the separated circle. Hence either resolution is precisely $U\sqcup J_B$, independently of all twists. The orientation induced on $J_B$ agrees up to global reversal. The connected-sum contribution in Wang's formula is therefore the same bigraded group for both bands.

Let $P_{a,b}$ denote the normalized bigraded Poincaré polynomial when the exponents of $\sigma_2,\sigma_{10}$ are $2a,2b$, and let $Q$ denote the polynomial of $J_B$. This works separately for reduced and unreduced homology. In the orientation down at position 1, positions 2 and 10 both run up and positions 3 and 11 both run down. Thus adding a positive braid full turn makes two negative oriented crossings at either site. A mirror reverses both signs. If $M$ denotes Wang's shift monomial for this signed full turn, the theorem gives
\[
 P_{a,b}-Q=M^a(P_{0,b}-Q),\qquad
 P_{0,b}-Q=M^b(P_{0,0}-Q).
\]
In conventional cohomological and quantum grading variables $u,q$, a turn adding two negative crossings shifts the complement by $(-2,-4)$, so $M=u^{-2}q^{-4}$, inverted for the mirror. One can leave $M$ symbolic since the same convention is used twice. The base complement for one site is allowed to depend on the other twist count. It cancels through the intermediate polynomial $P_{0,b}$. At $a=n,b=-n$ the combined monomial is one. Equality of the polynomials gives isomorphic bigraded vector spaces, without a choice of compatible maps between the two decompositions. Over $\mathbb F_2$ the usual reduced/unreduced splitting with grading shifts $\pm1$ also transfers the result between the two theories. This strengthens the dimension statement assuming the indicated grading refinement of Wang's theorem.

## Independent finite checks

I started with the shifted bottom caps, reversed the crossing order with signs unchanged, and contracted the adjacent top pairs at the end. For the two-parallel I used signed blocks $(2i,2i+1,2i-1,2i)$ with the sign of the original generator and $i$ its absolute index. Adjacent top caps in zero-based coordinates pair $j$ with $j$ XOR $3$. The shifted bottom caps translate this by two modulo 24. In each contraction delete a paired cap at cost $\delta$ or reconnect its two partners at cost one. At $A=2$ modulo $1000003$, $\delta=749998$. The reverse computation gave the following rows.

| Diagram | $B_1$ | $B_2$ |
|---|---:|---:|
| $U_0$ | 749998 | |
| $K_0$ | 327349 | 814530 |
| $K_1$ | 327349 | 268467 |

A unit with writhe $-1$ would give $B_1=-\delta A^{-3}=156251$ here. I also repeated the single-copy calculation over the Laurent ring, giving the last circle value one and multiplying by $-A^3$. With $t=A^{-4}$ both indices gave extreme terms $2t^{-17},2t^{17}$, constant coefficient $-2780$, $V(1)=V(-1)=1$ and $V'(1)=0$.

There is a short independent determinant check. Start the $n=0$ plat with top colors $(a,a,b,b,c,c,d,d,e,e,f,f)$. Apply $(u,v)\mapsto(2u-v,u)$ for a positive generator and $(u,v)\mapsto(v,2v-u)$ for a negative one. Use the displayed blocks and the initial and final crossings. The bottom differences on consecutive inner cap pairs are
\[
 (a-b,\ b-c,\ c-d,\ d-e,\ e-f).
\]
They force constant colors over every modulus. Hence the reduced Fox coloring group is trivial and the determinant is one. The fixed polynomial gives that determinant for all $n$.

At $A=1$ the Temperley–Lieb generators satisfy $(1+e_i)^2=1$, so the parallel pure full twists give identity matrices. Modulo every power of $z=A-1$ each matrix power is a finite binomial expansion polynomial in the exponent. The modular difference of the two-parallels detects a nonzero Laurent difference, so some rational Taylor coefficient is nonconstant in $n$. Its level sets are finite. Blackboard framing is fixed by $w=-1$, so this proves finite multiplicity of each knot type.

## Double covers and complementary pieces

The unknot filling makes $X_n$ the exterior of the lifted filling core, a knot in $S^3$. **No $X_n$ is solid.** Otherwise gluing the other rational filling would give a genus-one integral homology sphere, necessarily $S^3$. The Smith theorem would make $K_n$ the unknot, contradicting the bracket check. Thus every $X_n$ is irreducible with incompressible boundary.

For a fixed homeomorphism type of this exterior the knot complement theorem fixes the core up to mirror. The deck involution extends over the meridional filling and reverses the core, as seen in the rational tangle cover. By the strong inversion finiteness input cited in [force.md](force.md), there are only finitely many conjugacy classes of such pairs. An equivariant tubular neighborhood gives a quotient exterior tangle for each pair. The meridian $\mu$ and preferred longitude $\lambda$ are now intrinsic up to signs. The crossing filling has distance one from $\mu$ and order one, hence is $\mu+\lambda$ or $\mu-\lambda$ up to sign. For a fixed quotient and fixed slope the rational attachment is unique relative to the boundary by rational tangle classification. Consequently only finitely many $K_n$ types come from the fixed exterior, hence only finitely many indices. This step does require control of involutions if using the proposed route.

For clarity, the same slope calculation classifies the rational complements yielding units. They must have order one, thus slopes $\mu+k\lambda$. Since $\mu$ and $\mu\pm\lambda$ both give knots, the third matching $\lambda$ is that of $S_n$ modulo two. Consecutive slopes are obtained by a half twist at a pair joined by $S_n$, whose ends therefore have opposite orientations. In coordinates taking this matching to the turnback, the normalized half twist has eigenvalues $1,-A^{4}$ or $1,-A^{-4}$ from the ordinary crossing expansion. Hence the normalized polynomial has the form $a+b(-A^{\pm4})^k$ over $\mathbb Q(A)$. At zero it is one, and at one of $\pm1$ it is the nonunit polynomial of $K_n$. Thus $b\ne0$ and only the meridional rational complement gives a unit.

Remove fixed local knots from the complement. Multiplicativity and span additivity make each factor monomial, then $V(1)=1$ and $V'(1)=0$ make each a unit. A remaining nonrational, locally unknotted complement cannot have a separating disk, since such a disk leaves two trivial one-string tangles. The cited prime tangle criterion gives an irreducible cover with incompressible boundary. Gluing it to $X_n$ preserves irreducibility and the torus injection. The branch knot is nontrivial by that injection and prime by the branched connected sum formula and Smith's theorem.

Finally, a fixed closed irreducible integral homology sphere has only finitely many homeomorphism types of sides of incompressible tori. Extend a given torus to an atoroidal splitting and reduce to a minimal JSJ splitting by deleting tori. Uniqueness puts the chosen torus on a splitting torus or inside one piece up to isotopy. An atoroidal piece contributes only boundary parallels. In a Seifert piece a one-sided base curve would lift to an embedded closed one-sided surface, impossible by mod-two homology. Thus the base and fibers are orientable. A horizontal torus would have nonzero signed intersection with a fiber, impossible in a homology sphere. For vertical tori, cut the base along the corresponding curve. Genera, connectedness and the partition of the marked holes give finitely many types relative to the boundary and exceptional disks. If needed mark one extra ordinary disk disjoint from the curves after isotopy. The circle bundle over the punctured base is trivial and these boundary-fixed homeomorphisms lift and extend by the identity. This establishes finiteness of side types even when isotopy classes are infinite. Every fixed resulting branch knot therefore occurs at only finitely many indices.

The nonsplitting alternative of [Moment 02](../../Detection_7/jones-moment-02/tangle.md) supplies an irreducible complementary piece with incompressible boundary. Fill all slots by the same marked $S_0$ or the prescribed mirrors. The repeated-input identity gives a unit and all connected summands are units. Fixing all but one slot of the indicated piece gives a complement with irreducible cover and incompressible boundary by gluing. One may then vary that slot alone by the equal-bracket property. This proves the asserted fixed-rank consequence without assuming the repeated-input identity holds for unequal inputs.

Choosing orientations of infinitely many distinct unoriented primes proves divergence for every real exponent under the criterion. No step derives such a complement from an arbitrary isolated prime unit. Existence of a nontrivial unit, unconditional prime finiteness and unconditional convergence remain open in this argument.
