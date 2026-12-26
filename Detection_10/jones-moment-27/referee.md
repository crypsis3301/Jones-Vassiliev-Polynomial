# Independent report on Paper IX

**Verdict.** Theorems 1 and 2 check out, including the revised finite ring assertion for every satellite and the paragraph on adaptive choices of orders. I found no unresolved inference in these claims. I first read [the manuscript](simultaneous-tests.tex) alone, reconstructed the main tangle calculations and topology, then checked the relevant parts of [Note 11 at 86ed386](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/86ed3865ded031693776f7a9decb3c9e98f73b95/Detection_9/jones-moment-11/approximation.tex) and the cited topological results. This report covers the general proof and its application to detection. I have not assessed priority in the literature.

The original target is that every classical knot in \(S^3\) with \(V=1\) is isotopic to the unknot. The paper proves optimal growth rates for two finite tests of **polynomial equality** at a fixed target. For \(K=U\), all the constructed competitors have \(V_J\ne1\). The implication from polynomial equality to knot triviality remains open.

## The cycle

At each seam the upper cup of one block and the lower cap of the next carry the path from position 3 through 2 to 1. This visits every block in a single oriented component. The boundary directions are up, down, up. The three twisted strands have directions down, up, down, giving writhe \(2n\). In the presence of the input cup the ribbon twist on the triple passes through that cup to the remaining strand by naturality. The residual individual curls disappear in the unframed category. A local copy of the oriented long knot carried out of \(S\) can be kept on the component during these isotopies. Tying it back after simplifying the rest has the same effect. Thus any nonempty set of erasures recovers \(K\), including for a noninvertible target.

I get the cup and cap contraction
\[
 (I,e_1,e_2,e_1e_2,e_2e_1)
 \longmapsto (e_1e_2,e_2,e_1,e_2e_1,I).
\]
The two-state block of the image of \(f_3\) is
\[
 \begin{pmatrix}0&d-d/h\\0&-u/h\end{pmatrix}
\]
and its through coefficient is \(1/h\). In particular the contracted identity has diagonal \(1,0\). The two-state trace and \(u\) times the scalar give \(d^2,d,d,1,1\) on the five basis elements, as required for reduced closure. The writhe correction on the negative triple twist converts the eigenvalues to \(1,t^{3n}\). The product trace gives exactly
\[
 V_J-V_K=a_S\bigl((-u)^k+u\bigr)\prod_i p_{n_i}.
\]
Descending the two arcs by crossing switches preserves the corrected specialization at \(A=1\), giving \(a_S(1)=1\). Grouping Laurent exponents modulo four is valid because the formula puts \(a_S\) in \(\mathbb C(A^4)\). The leading coefficient of the difference at \(t=1\) is \(\bigl((-2)^k+2\bigr)\prod_i n_i\), nonzero for \(k\ge2\). The lower bound at \(-1\) follows one factor at a time from even indices.

## Independent check of the binary choice

The only net permutation is \((34)\). The outer strand at 1 remains through. The other runs from bottom 4 to top 3, through its join to top 2, back to bottom 2, through its join to bottom 3 and up to top 4. There is no closed component. The directions at the four-strand interfaces are up, up, down, down. The rightmost crossing interchanges two downward strands and has writhe \(+1\). The three-strand full twist has writhe \(2-2-2=-2\). The two crossings conjugating it in \(Y\) cancel in writhe. Thus the part outside \(B\) has writhe \(-1-2i\).

The full twist enclosing three punctures induces a peripheral Dehn twist on the sphere with four marked points. Its mapping class is trivial with unframed marked points, as are the two conjugates used at opposite ends. The argument only requires absorption into a **capped ball**. One can identify the added braid collar with a straight collar by following the moving points and then undo the resulting boundary map by an isotopy relative to the marked points on the cap side. After absorption the top inner arc caps \(B\). The exterior return arc and lower join cap its other end with one curl. This establishes unknot cap closure by isotopy, independently of Jones polynomial detection.

I reproduced the matrix proof. In the one-cup module \(e_j=b_j b_j^t G\), \(g^{-1}=I+z^{-1}e_3\), \(Gp=\kappa b_3\), and \(lgb_2=d+z=-1/z\). These give \(lP=0\), \(Pgb_2=zp\), \(Rgb_2=0\), \(lRb_2=\kappa\) and \(lRp=z\kappa(1+\kappa/z)\). Correcting writhe gives \(I+\ell P,I+\ell R,-zg\) in the stated order. The constant term is \(1+\ell\kappa/d=1-m_0\). The slope for choice 1 divided by that for choice 0 is \(1+\ell z^3 d(1+\kappa/z)=1-x+x^3\).

I also ran an independent exact Laurent expansion on the full four-strand matching basis. For reproduction, start with the identity, stack the letters from right to left using \(A^{\pm1}I+A^{\mp1}e_j\), and insert either \(I\) or \(e_2\) at the slot for \(B\). For \(e_j\), pair the two top ends and connect their previous partners, multiplying by \(d\) if the ends were already paired. Join 2 and 3 at each end by the same rule. Multiply by \((-A^3)^{1+2i}\). The results for arbitrary corrected input basis vectors are

| Input | Choice 0 through | Choice 1 through | Reduced cap for either |
| --- | --- | --- | --- |
| \(I\) | \(1\) | \(1-A^4+A^8+A^{20}-A^{24}\) | \(1\) |
| \(e\) | \(-A^2-A^{14}\) | \(-A^2-A^{14}\) | \(d\) |

The second row through entry equals \(d(1-m_0)\). With \(a+db=1\) this yields \(1-m_0+m_i a\) again. At \(t=3/2\) the two contraction ratios are positive with sum \(572/729<1\). Disjoint images identify the outermost choice, then inversion recovers each preceding one. Only words of equal length are compared. The crossing count per letter is \(9+6i\).

## Primeness

Filling \(W\) by \(e\) propagates a cup all the way around, yielding the unlink. A local knot would persist in an unlink component. Were the cover of \(W\) a solid torus, its \(S^1\times S^2\) filling would be meridional and the distance-one \(I\) filling would give \(S^3\). [Sakuma, Theorem 4.8](https://arxiv.org/pdf/2002.00564#page=29) then contradicts the nonzero difference for \(S=I\) and \(K=U\). A separating disk in a tangle without local knots would separate two boundary-parallel arcs, giving a rational tangle. [Bleiler, Lemma 1.2](https://msp.org/pjm/1982/100-2/pjm-v100-n2-p02-s.pdf#page=3) applies with exactly the two conditions used here.

Opening a prime factor at two noncommuting based meridians rules out a local knot, since otherwise both loops lie in a trivial arc exterior and commute. The endpoints of each cap can be ordered to realize the desired orientation. Joining disks completed to spheres exhibit the connected sum after capping. For the fixed \(F_1(I)\), a half twist at a cap lifts to a Dehn twist along its slope. The orbit of the straight meridian consists of all distance-one slopes. The [classification of rational tangles, Theorem 1](https://arxiv.org/pdf/math/0311499#page=3) therefore makes any rational example with unknot cap a twisted through pair. Its through coefficient would be a signed monomial, contradicted by the first row of the table and its derivative at \(1\).

The collar product in the branched cover follows by matching the cap slopes on lifted joining annuli in a chain. Its base has one hole per slot. A rational slot has meridian transverse to the fiber, since a meridional cap filling would give infinite first homology. After these fillings at least three inner holes and the outer boundary remain. The Seifert piece is irreducible with incompressible boundary, and gluing the prime slot covers and the outside cover preserves these properties at the remaining boundaries. The closed cover is irreducible and contains an incompressible torus, excluding \(S^3\). A nontrivial connected sum lifts to a connected sum with both summands nontrivial by the same branched-cover theorem. This proves primeness also for \(K=U\).

## Uniformity and cost

The preferred framing correction cancels each variable writhe separately. Parallel crossings scale its signed contribution by \(w^2\), also at curls. Width zero is constant. For positive width the unframed variable differences are pure braid differences after peeling off individual curls. Telescoping gives one crossing difference in each box, preserving the knot matching in every resolution. This works for all abelian coefficient groups. With consistently based disk meridians a full twist conjugates by the product, so any multiple of \(\exp(G/Z(G))\) acts trivially on every tuple. The internal bundle twists satisfy the same condition, and unique extensions preserve the generated subgroup.

At exact order \(j\ge3\), \(d\ne0\), and only \(d_0,\ldots,d_{j-2}\) are inverted in constructing projectors up to \(P_{j-1}\). The last projector vanishes in the trace quotient. The summand decomposition there and naturality of ribbon twists give exponent dividing \(4j\) at every width. At order two the determinant comparison uses the [satellite Alexander formula, Petkova, Theorem 3](https://arxiv.org/pdf/1212.4529#page=3), with winding parity deciding the companion argument, and \(V(-1)\equiv1\pmod4\) fixes the sign.

The revised ring proof is valid for **every common pattern**. A block \(4E\) gives every complex order dividing \(E\), hence integral Laurent divisibility by \(t^E-1\) by monic division. For a finite local ring of size \(q^s\) with residue size \(q\), the maximal ideal has index \(q\), so every unit has order dividing \((q-1)q^{s-1}\). The product decomposition covers arbitrary finite commutative rings, including nilpotents. For each \(q\) the sum of the indices telescopes to less than \(4F\). The prime power count gives \(O(F^2/\log F)=O(m)\).

The budget is uniform in the pattern and can absorb \(24m\) extra crossings for prescribed orders. With \(m=\lfloor N/C\rfloor\), choose \(C\) large and then \(b\) small enough that \(bN<m-1\), \(bN<m/3\), \(bN<m\log 2\), \(b\sqrt N\le L\), and \(b\sqrt{N\log N}\le F\) eventually. The span estimate forces \(c(J)\ge m/3\) once \(m>3c(K)\). The Taylor and totient upper bounds use the same span estimate, with \(25(2-\pi^2/6)/2>3\). For deterministic queries on the listed tests, prescribe the extra orders on the target path before constructing the family. Agreement forces the same transcript inductively. This argument depends on the sum of distinct additional orders and the stated restriction on what information the procedure sees.

Finally, the crossing consequence uses only linearity of reduced gluing and the value one at the tested parameters. At least one circle is present after gluing, so the argument covers \(d=0\) as well. It excludes those tests on the constructed examples. It gives no existence result for a successful crossing on an arbitrary nontrivial prime, which is the unresolved step toward detection along this route.
