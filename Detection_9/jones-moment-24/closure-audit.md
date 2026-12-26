# Independent check of the closing lemma

I checked Section 2 of [the draft](jones-jets.tex) against the [Round 24 baseline](target.md). I used the reflected product and splitting arguments of [I, §§5–6](../prime-jones-distribution/prime-jones-distribution.tex), the marker and ideal calculation of [III, Proposition 9 and §6.1](../jones-moment-21/fixed-fields.tex), and the open row, reading and seam arguments of [IV, §2](../jones-moment-22/ordered-products.tex) as inputs. I read the proposed proof and these dependencies without consulting the development notes.

**Verdict.** The lemma holds as stated, conditional on those inputs. For every fixed test list and every \(k\ge1\), the same auxiliary knot \(L_k\) works for every oriented word of length at least three, including both choices of final twist. The cost in addition to the letters is at most \(C(S)+4k\), the determinant is multiplicative, the old evaluations agree when the determinant is one, and the number of words per oriented output is at most \(2c(J)\) for fixed \(k\). The proof needs only one choice avoiding the outside fiber. The optional strengthening below explains why either one can be used. This checks the closing operation only. It gives no implication by itself about the existence of a nontrivial Jones unit.

## Local calculation

Fix one horizontal marker \(H\) with the old tests and an eligible extra field as in IV. One may use a primitive element in characteristic two with order greater than the common period and six. All constants from this marker are fixed before \(k\) or the word is chosen.

Write \(z=-A^3\). Direct multiplication gives
\[
 [2]=A^2 I+(1-t)e,\quad e[2]=z^{-2}e,\quad
 B=(1-t^{-1})I+A^{-2}e,\quad eB=-(t+t^{-1})e .
\]
The left return arc in \(B\) joins the two distinct strands of a through pairing. This gives one returning arc on the left and the other on the right, without forming a circle. Rotation and the even twist give the through pairing again. With \(I\) in place of \(H\), each layer cancels by \(R^2([-2])+[2]=I\). Hence the final rotation gives the caps and the optional twist gives only curls on these caps. In either diagram, inserting \(H\) at the innermost site is a single replacement in a knot to which III applies. This proves preservation of the old evaluations except for complex \(-1\).

As a bracket map \(F(I)=I\) and \(F(e)=-(t+t^{-1})[2]\). For \(H_j=\alpha_j I+\beta_j e\), this gives
\[
 \beta_k=((t+t^{-1})(t-1))^k\beta_0.
\]
At \(A=1\), the closures of \(H\) against \(e,I\) have values \(\sigma,-2\sigma\) with \(\sigma=\pm1\). The closures are drawn without extra crossings and the writhe parities therefore coincide. The equations \(\alpha_0-2\beta_0=\sigma\), \(-2\alpha_0+\beta_0=-2\sigma\) at this point force \(\beta_0(1)=0\). Thus \(\beta_k\) vanishes through order \(k\).

Let \(w_K,w_L,w_J\) be the diagram writhes of the capped row, the untwisted replacement on the empty row, and the actual output with twist choice \(u\in\{0,1\}\). The empty row paired with \(e\) is one crossingless circle. Applying the two closure functionals modulo \((A-1)^{k+1}\) gives
\[
 V_{L_k}\equiv z^{-w_L}\alpha_k,\qquad
 V_J\equiv z^{-w_J-2u+w_K}\alpha_k V_K .
\]
There is no division by \(\alpha_k\). The residual exponent \(m=w_L-w_J-2u+w_K\) satisfies \((-1)^m=1\) by evaluation at one. Differentiation in \(A\) gives \(3m=0\), since \(k\ge1\) and every knot has zero first derivative at \(t=1\). This proves the same scalar for both choices, even for different orientations of the strands at the site. Since \(t=A^{-4}\) has nonzero derivative there, the difference has the required order in \(t-1\). Clearing Laurent denominators and dividing by the monic power proves integral divisibility.

## Homology and the seams

Use the section circles \(x_0=x_1+x_2\) and fiber \(f\) of I. At each step the old boundary surjects onto infinite cyclic homology with kernel \(I\). Eliminating its generator leaves \(x_1=0\). The rational filling imposes \(2x_2+f=0\), so \(x_0=x_2\) generates and the kernel of the new boundary map is \((1,2)\). Applying \(U_2\) sends it to \(I\) and sends \(f=(1,0)\) to \((2,1)\). The final turn and optional twist send the kernel to \(e\) and the fiber to \((-1,2)\) or \((3,2)\). The cap filling and either replacement therefore give the same first homology after eliminating the replacement generator. The empty row gives determinant one. At determinant one the congruence \(V(-1)\equiv1\bmod4\) resolves the exceptional complex argument. Each layer costs four crossings, and \(C(S)\) can include the two optional crossings.

The shell between consecutive seams is the reflected product with the \(1/2\) box filled. Its cover fibers over an annulus with one order-two point, with base group \(\mathbb Z*C_2\). The marker base group is \(C_P*C_q\) with coprime \(P,q\ge3\). Both have negative orbifold Euler characteristic and trivial center. The finite surface cover argument in IV gives irreducibility and boundary injection. Gluing to the row from IV preserves both relevant conclusions. The closed cover is irreducible and contains an injected torus group, giving a nontrivial prime output by IV. The covering character on the open row is fixed because strand meridians normally generate in the ball. Thus its lifted pieces are independent of the twist choice.

All new cuts are pillows. Their lifted tori and the old lifted cuts inject after gluing. A kernel downstairs would lift to a kernel upstairs. There is no adjacent product since each new shell has nonabelian cover group, the marker has one boundary and the old cuts were essential and nonparallel in the row. Thus the enlarged system consists of essential nonparallel cuts. At an inner seam the shell fiber has distance one from the old kernel, while the facing fiber has distance \(2\) for the preceding shell or \(Pq\) for the original marker, by III's slope computation. These distances are measured on the same torus before changing the outer marking. The two final slopes are distinct, so at least one avoids the unique adjacent row fiber whenever required by IV.

The adjacent lifted row piece cannot be a solid torus by boundary injection. If it were a torus product, the connected invariant seam lift would force the involution to preserve both ends. The product action argument of IV would give a product downstairs, already excluded.

If a subsystem drops a seam, the seam remains essential in its enlarged piece. A Seifert fibration of this piece would lift. The closed cover has zero first homology modulo two, so every embedded closed connected surface separates and there is no Klein bottle. The bases upstairs are orientable. As in I and IV, cut vertically at the omitted seam and then at the remaining omitted lifted tori. A horizontal torus would intersect a regular fiber with nonzero algebraic intersection, and a boundary-parallel torus can be put in a vertical collar. Pull the fibration back relative to previous boundaries at each step. Both original neighbors then inherit fibrations agreeing at the seam. The center of each Seifert group fixes its fiber, contradicting the slope mismatch. A non-Seifert neighbor is likewise impossible. Keeping all seams leaves only the old minimality question, settled by IV.

**Optional strengthening.** In fact one can arrange the old splitting so that either outside slope works. Begin with IV §2.2's central Seifert piece \(D\) after attaching all solid boxes. Cut at each nonsolid box and use minimal cuts inside those boxes. The initial cuts are essential and nonparallel by the same injection and product checks. The central cover has nonabelian group, and each nonsolid box has one boundary. Discard cuts to a minimal subsystem. The lifted outer piece contains \(D\) upstairs. If this outer piece is Seifert, cut its fibration vertically along the omitted nonsolid box boundaries as above. Its restriction to \(D\) has the unique fiber of \(D\), since the base group in IV §2.2 is centerless. The outer fiber is consequently the original cap slope. Both final fibers have distance two from that slope. The two-choice argument in the draft already suffices.

## Recovery

Fix the intrinsic splitting of an oriented output. Starting at a proposed terminal copy of \(H\), its single boundary forces the first edge. Each of the next \(k\) layers has exactly two boundaries, forcing the continuation through its other boundary. Thus for fixed \(k\) a successful starting piece identifies the entire replacement ball, even if the row contains further pieces of the same types. Its outer homology kernel is intrinsic. The meridian-preserving affine extension of IV §2.3 over the cap solid torus preserves the core and hence the undirected connector. The unchanged exterior strands fix the orientation of the restored sum. IV §2.1 gives at most two words, since reversing the connector reverses the visit order and tether directions together. Turning an input box about its horizontal axis is an ambient rotation transporting the orientation. No independent choice of knot reversal is introduced.

If \(r\) terminal balls qualify, shrink in collars to make their interiors and boundaries disjoint. III §6.1 applies after forgetting markings and directions but retaining ambient orientation. It gives \(g^r\mid V_J\bmod p\). This reduction has value one at one, and \(g(0)\ne0\), so \(r\deg g\le\operatorname{span} V_J\le c(J)\) by IV. The resulting bound \(2r\le2c(J)\) includes both twist choices and all word lengths together.
