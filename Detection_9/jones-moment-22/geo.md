# Geometry exploration, round 22

I read only target.md and the research skill before this entry. The objective is the unshifted density of Jones-unit oriented prime types among all determinant-one oriented prime types through the same crossing bound. The frozen revision is 9886e08473f894aaa4a4941c458e15037a510631.

## Independent starting route

For a minimal diagram, look for discs cutting off three or more strands where a crossing-neutral replacement preserves the integral homology of the twofold branched cover. On the boundary genus-two surface of a three-strand tangle it suffices to preserve the kernel of the map to the internal first homology for a rational tangle. This allows a larger stabilizer than four-point mutation, which also preserves the ordinary Jones polynomial. The main tests are whether any such replacements exist on short ubiquitous patterns and whether enough distinct prime outputs can be certified from the resulting Jones polynomials or decompositions. In particular a half twist on three strands and its inverse differ by a full twist with action minus the identity on a handle. A generic exterior couples this handle to the other one, so the two choices need not preserve the determinant. A double full twist would act trivially on homology but costs twelve crossings. Long one-sign twist subwords cannot be presumed to occur. An alternative counting argument would concatenate many independent inputs at a bounded overhead per input. Its limiting obstruction is a potentially summable deficit in the number of units relative to the exponential rate at sparse large sizes.

## Comparison after reading Papers II and III

The initial replacements need both an occurrence theorem and a way to recognize their outputs as prime types. I found neither for arbitrary Jones units. Paper III's recognized replacement uses up to fourteen extra crossings per site in the determinant-only case. Even a much larger multiplicity of recognizable placements does not directly remove those extra crossings. Below is a separate simplification of one stage of the geometric counting estimate.

### Projected walks

Use the displaced family, the admissible arcs and \(B=b_2\) of [III, Sections 2 and 3](../jones-moment-21/fixed-fields.tex). Let \(J\) be the number of JSJ pieces of a prime knot. For directed admissible tethers from this family consider their projected reduced walks starting and ending at the root in the finite JSJ tree. In the notation of III these are the sequences \(v_0,e_1,v_1,\ldots,e_l,v_l\). Then the number of distinct such walks is at most
\[
              B\max(1,J)^B \le \exp(O((1+D_2)^3)).
\]
This estimate does not involve the index of the pure symmetry subgroup.

Indeed, partition by the full singleton type of the directed tether. Each part has a common length since a pair homeomorphism preserves the splitting up to isotopy. The projected walk is unaffected by translating a lifted segment or changing the basings at its outer ends. For any ordered pair in one part with distinct projected walks, record the index of their first differing edge. This index is determined by the full directed pair type, since both walks are carried by the same tree automorphism, even if it permutes all children at a vertex. Hence there are at most \(B\) possible first differing indices. Retain just the edges at those indices for each walk. Two different walks in the same part differ in one of the retained entries. Each such position has at most \(J\) possibilities when decoding the walk from its prefix since the current vertex is known. Equivalently, at each first-difference index one may simply retain the new vertex. There are at most \(B\) parts. III's Proposition 5 and \(B\le 1+32D_2\) now give the displayed bound. The empty walk and the tree with a single vertex are included.

### Why this does not yet improve the asymptotic bound

In III, Lemma 7, different local double cosets can occur over one projected walk. At a composing vertex, a map fixing the walk may permute unused child labels in the free group of the base. Its substitution on homogeneous terms need not be the identity. The bound above does not control these actions or the resulting fibers. The earlier pure-index loss may still enter these fibers. In particular I do not obtain a double exponential bound on the number of knot types.

There is another apparent saving in the valence estimate of III, Proposition 5. In one centered triangle the potentials of the three boundary labels cancel in the sum around the triangle. The remaining differences of prefix values at an individual corner use only the ordered directed pair at that corner and a bounded longitude adjustment. This saves the separate position parameter for the row itself. However the nonexistence of a real solution in the minor argument requires that the formal expressions give a single alternating assignment on the active turns, or at least a compactly supported primitive on actual lifted edges including those in noncentered triangles. Independent variables for the corner differences do not supply this consistency. The quadratic loss in that argument remains.

These observations are self-checked only. The projected walk bound concerns one intermediate set, with no claimed global improvement on III. Equal-bound pointwise convergence, finiteness, and detection remain open here. Work stopped at the coordinator's request for the partial assessment.
