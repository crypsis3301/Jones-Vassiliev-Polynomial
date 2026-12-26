# Quantitative review of simultaneous tether counts

I started from [the target](target.md) at revision `9886e08473f894aaa4a4941c458e15037a510631`, [the standalone paper](../prime-jones-distribution/prime-jones-distribution.tex) (I) at the stated hash, and the proposals in [distribution.md](distribution.md), [explore.md](explore.md) and [tether.md](tether.md). I was given the five-slot and depth-summation proposals in advance. I checked the argument using the order-three alternative in [rigid-review.md](rigid-review.md). The references to classification theorems below use the statements recorded in that review.

**Conclusion.** The proposed five-slot proof works. Splitting each corrected turn value into two differences improves five to four. In the notation below, the number \(J\) of exterior JSJ pieces satisfies \(J\le\exp(O(1+D_4))\). For every fixed finite test list \(S\), including the empty list, take the fresh prime \(m>3\) and positive integral cost \(C\) of I, Lemma 7, for \(t_*=-2\bmod m\). Write \(B_N(m,h)\) for the number in \(P_N(S)\) with \(v_m(V_K(-2))<h\). For each fixed \(0<\delta<1/4\), with natural iterated logarithms and \(h_X=\lfloor(\log^{(3)}X)^\delta\rfloor\), I obtain
\[
 \frac1X\sum_{1\le N\le X}\frac{B_N(m,h_X)}{P_N(S)}
   =O_{S,\delta}\!\left(\frac1{\log^{(4)}X}\right).
\]
This includes the proposed range \(\delta<1/5\). The prime types are oriented in the oriented sphere, ordered by minimum crossing number, with empty ratios zero. The same estimate holds for the all-genus numerator \(U_N\) and, by eventual monotonicity, for \(h_N\) in place of \(h_X\) with any fixed convention at small \(N\).

## A reference can be one directed tether

In one minimum diagram per knot use the simultaneous displaced family of crossing intervals and triangulating diagonals of I. For that family let \(d_k\) count unordered \(k\)-element subsets of admissible tethers up to simultaneous oriented pair equivalence, \(D_l=\sum_{k=1}^l d_k\) and \(W_z=\sum_{k\ge1}z^k d_k\). Admissibility means exclusion from the interior of every trivial one-string ball as in [tether.md](tether.md). In particular every nonperipheral tether is admissible. The number \(b_l\) of ordered directed list types of length at most \(l\), with repetitions and the empty list allowed, satisfies
\[
 b_l\le 1+l(2l)^lD_l .
\]
After recording the support one can specify a member and direction in each slot. Displacement preserves each individual path class with endpoints free on the exterior torus.

I use three facts proved in [explore.md](explore.md). Every piece has a centered diagram triangle. At a composing vertex \(V\) with \(r\ge2\) children, cyclic order \(f\) has a deck-invariant alternating primitive \(q\) modulo \(L=2r-2\) on pairs of incident directions at a lift \(v\). Finally there is no real, stabilizer-invariant alternating function on those pairs having coboundary \(f\) on all centered triangles there. For the last fact, such a function would pull back to a finitely supported one-cochain in the piece-group cover of the diagram. Different endpoint directions force the lifted edge path through \(v\), giving finite support modulo its stabilizer. Alternation kills all noncentered disk sums. This contradicts the nonzero compactly supported class restricted to that diagram.

Write \(i=[d]\), \(j=[e]\) for the quotient edge labels of an active directed turn \(d\to e\), with parent label 0. Record the three directed sides of a centered triangle in cyclic order, starting with the side bearing this turn. If its directed side goes from outer leaf 1 to outer leaf 2, the median is at distance
\[
                 (d_{12}+d_{13}-d_{23})/2
\]
from the start along this side, using the three tree lengths. Although individual paths can be transported with different deck adjustments, this formula transports the marked position on the first path, including its two incident directions, under a common pair map. In particular it transports the quotient vertex and both labels.

For each label \(i\) used by active turns at \(V\), choose one directed reference path from the tether family exiting a lift of \(V\) through \(i\). Reversal on a centered triangle supplies such a path even for an entering label. Let \(p_i\) sum \(q\) on all visits over \(V\) through the **first** such exit inclusive. Transfer \(q\) to all lifts by deck translation. The sum is unchanged by changing the lift of the path. Set \(p_i=0\) at unused labels.

For a symmetry preserving \(V\), the transformation of \(q\) is
\[
 q(\phi d,\phi e)=\epsilon q(d,e)+\psi(j)-\psi(i),\qquad \epsilon=\pm1 .
\]
Indeed the difference after allowing the cyclic-order sign is a vertex coboundary. Its potential changes under deck maps by a character vanishing on the boundary stabilizers, which generate the piece group. Thus it descends to labels. Equivariance gives the same potential differences at every lift of \(V\). The first visit enters through 0, and every excursion between successive visits returns by its exit label, since the quotient graph is a tree. Therefore a transported prefix ending with exit \(i\) has sum \(\epsilon p_i+\psi(i)-\psi(0)\) when the prefix is the chosen one. In an equivalence matching the central triple and the reference slot for \(i\), the transported reference really does stop at the target's first specified exit. The map already carries \(V,i\) to their prescribed targets and preserves the order of visits. Repeated visits, \(i=0\), equal entering and leaving labels and repeated list members cause no ambiguity.

Consequently the central triple and both reference slots determine
\[
                      q'(d,e)=q(d,e)+p_i-p_j
\]
up to sign in comparisons at \(V\), since the two potential differences cancel. This proves the five-slot claim without requiring any global equivariance of the references.

## Four slots suffice for the determinant

On the first side of the central triple, let \(a\) sum \(q\) over visits above \(V\) strictly before the marked turn and \(b=a+q(d,e)\). Under transport the sums become
\[
       \epsilon a+\psi(i)-\psi(0),\qquad
       \epsilon b+\psi(j)-\psi(0).
\]
If this is the first visit, then \(a=0,\ i=0\), as required. Use
\[
                  q'(d,e)=(p_i-a)-(p_j-b).
\]
Each difference on the right is determined up to sign by the central triple and its own single reference, with one bit distinguishing the two positions. Let \(s_V\) count the distinct nonzero residues of these differences up to sign. There are at most \(2b_4\) such residues. The two differences need not transform with a common sign in separate comparisons.

To ensure consistency in the determinant argument, choose **once per stabilizer orbit of an unordered active direction pair** an orientation and a witnessing occurrence. Express \(q'\) there as a signed sum of at most two chosen residue representatives modulo \(L\), replacing zero by the empty sum. Use this same coefficient vector on the entire directed orbit and its negative on the reverse. The stabilizer cannot exchange two directions, since in the torsion-free base surface group its square would fix two distinct cusps and hence be trivial. This convention works for residues of order two. The vector selected at one occurrence is used even if other occurrences would yield different expressions. This is legitimate because \(q'\) itself is invariant and alternating.

Take real representatives \(y\) of the \(s_V\) residues. Form one row per centered triangle by summing the vectors of its turns. Then
\[
             Ay+Lw=u,\qquad w\ \text{integral},\quad
             u_\nu=\pm1,\quad \|A_{\nu,*}\|_1\le6 .
\]
Here \(u\) records cyclic order, since the corrections \(p_i-p_j\) telescope. If \(w\) were in the real column space, \(Az=u\) would have a solution. Using the fixed coefficient vectors with \(z\) on active pairs and zero elsewhere yields the forbidden real alternating function. Thus for \(k=\operatorname{rank}A\) we can append \(w\) to a column basis and select a nonzero integral minor of order \(k+1\). Replacing \(w\) there by \(u\) multiplies the determinant by \(L\). Expansion and Hadamard give
\[
              2r-2=L\le(k+1)6^k\le(s_V+1)6^{s_V}.
\]

## Summing over depths

At each occupied depth choose precisely one piece \(V\) with maximal number of children. The central triple in either kind of four-slot comparison of differences determines the depth of \(V\). Thus \(\sum s_V\le2b_4\) over chosen composing pieces. At each chosen hyperbolic piece fix a directed tether going through it and append the three sides of a centered triangle at each child. For \(t_V\) resulting four-slot types there are at most \(6t_V\) children by the two-fixed-cusps argument of [explore.md](explore.md). The last triple determines the child's depth, giving \(\sum t_V\le b_4\) over these chosen pieces. The two sums can use overlapping types. There are at most \(b_3\) occupied depths. Other pieces have at most one child.

Set the parameters to zero where inapplicable. With \(m_d\) the maximum child count at depth \(d\), we have \(\log\max(1,m_d)=O(1+s_V+t_V)\). Every level has at most \(\prod_d\max(1,m_d)\) vertices, starting from a single root. Hence
\[
                 J\le b_3\exp(O(b_3+b_4))=\exp(O(1+D_4)).
\]
Using the unsplit \(q'\) residues with five slots would give \(J\le\exp(O(1+D_5))\) by the same argument.

## Counting the types passing two bounds

For integer \(M\ge2\) take \(T=\lceil\exp(DM)\rceil\), with \(D\) an absolute constant large enough that \(D_4\le M\) implies \(J\le T\). Impose also \(D_T\le e^{T^2}\). I use the anchor stabilizer argument of [tether.md](tether.md) with one nonperipheral anchor per cutting edge, or one for the single-piece case. For \(1\le s\le\max(1,J-1)\) distinct anchors, we have \(s+1\le T\). The number of based meridian double cosets among diagram letters is at most
\[
           3+s+J!\,2^{J-1}2^{s+1}(s+1)!\,D_{s+1}
                           \le \exp(O(T^2)).
\]
The three extra possibilities use the bounded longitudinal displacement of a tether inside a trivial one-string ball. Thus no crossing number enters the alphabet bound.

Impose \(\mu^3=1\). Each double coset gives at most nine actual elements. Redundant equalities identify the letters having the same image. The torus sides of face relations have longitude exponent of absolute value at most three and meridian exponent reduced modulo three. All relators therefore have absolutely bounded length, including the peripheral commutator and \(\mu^3\). Subsets of these possible words give at most \(\exp(\exp(O(T^2)))\) presentations.

For clarity, the uniform bound per quotient group uses more than qualitative finiteness. Its commutator subgroup is the group of the threefold cyclic branched cover, by the cyclic exterior cover and filling the lift of \(\mu^3\). The cover of a prime knot is closed, orientable and irreducible. If its group were finite cyclic of order \(n>1\), the deck action on it by a unit \(u\) would preserve the nonsingular linking pairing, so \(u^2=1\bmod n\). Since \(u^3=1\), this action is trivial. The commutator subgroup would then be central with cyclic quotient, forcing the full group to be abelian, a contradiction. This excludes the lens ambiguity. By AFW Theorem 2.2 and Boileau–Paoluzzi Theorem 1(ii) as used in [rigid-review.md](rigid-review.md), the cover is determined up to homeomorphism and yields at most two prime knot types before recording orientations, hence at most eight here. The trivial group gives the unique simply connected cover by Poincaré. In particular the total number passing both bounds is at most \(\exp^{(3)}(A M)\) for some absolute constant \(A\).

## Uniform estimates for the growing threshold

The valuation is finite because \(V_K(-2)\in\mathbb Z[1/2]\) reduces to \(V_K(1)=1\bmod 3\). For \(k\ge1,\ h\ge1\) the recovery argument of [distribution.md](distribution.md) gives
\[
 \sum_{\substack{K\text{ counted in }B_N(m,h)}}d_k(K)
                 \le {k+h-1\choose k}\,P_{N+Ck}(S).
\]
I checked the two changes to I, Proposition 8. Admissibility excludes any removed ball from the trivial side of a two-point sphere. Nonvanishing at the fresh argument is used for recognition after the seams have already survived. Instead enumerate terminal one-pillow balls of the two marker types as unoriented strings in oriented balls. Every extra such ball persists on restoring the input, shrinking collars if boundaries touch. This also treats the two sides of a single seam. A collection of \(r\) disjoint such balls contributes valuation at least \(r\). Indeed over a finite free monic lift of the marker field over \(\mathbb Z/m^r\), lift the bracket parameter to a root of \(a^4=(-2)^{-1}\) by successive correction, since \(4a^3\) is a unit. In the modeled charts each bracket lies in \(m\) times its relative module, and multilinear gluing annihilates the product. Framing factors are units and the base ring injects. Hence there are at most \(h-1\) extra balls. Each valid choice of \(k\) balls to restore specifies one input with its entire unordered system by the meridian-kernel argument in I. The count therefore holds uniformly in both indices.

Write \(L_X=\log^{(3)}X\). Choose \(M=\lfloor cL_X\rfloor\) with \(0<c<1/A\). The logarithm of the number passing both bounds is at most
\[
             \exp(\exp(A M))\le \exp((\log\log X)^{Ac})=o(\log X).
\]
Thus \(X^{o(1)}\) types pass. Already \(P_N(S)\gg_S N\) for large \(N\), using one seed and the different insertion multiplicities in I. The passing share is \(O_S(X^{-1/2+o(1)})\) uniformly at \(N\ge\sqrt X\). No exponential lower bound is needed here.

Choose \(0<\eta<1/4-\delta\), \(h=h_X\), \(R=M^{\eta/C}\), \(z=(2hR^C)^{-1}\). Call \(N\) good when \(P_N>0\) and \(P_{N+j}\le R^jP_N\) for all \(j\ge1\). For large \(X\), \(R>e^\beta\) with the absolute exponential upper bound of I. The **finite** interval argument in I, Lemma 3, bounds the number of exceptional starts through \(X\) by
\[
                  O_S(1)+\frac{\beta X}{\log R-\beta}.
\]
Indeed witnessing intervals end by \(X/(1-\beta/\log R)\), and disjoint intervals covering the starts spend at least \(\log R\) per unit of length in the total increase of \(\log P_N\). This step permits \(R\) to vary with \(X\).

At good \(N\) the preceding multiplicity bound gives
\[
 \sum_{K\text{ counted in }B_N(m,h)}W_z(K)
 \le P_N\sum_{k\ge1}{k+h-1\choose k}(2h)^{-k}
 =P_N\big((1-1/(2h))^{-h}-1\big)\le P_N
\]
by Bernoulli's inequality. If \(D_4>M\), then \(W_z\ge z^4D_4\gg M^{1-4(\delta+\eta)}\). If \(D_T>e^{T^2}\), then \(W_z\ge z^TD_T>\exp(T^2/2)\) for large \(X\), since \(\log z^{-1}=O(\log M)=o(T)\). These two failures therefore have combined share \(O(M^{-1+4(\delta+\eta)}+e^{-T^2/2})\) at a good budget. The discarded initial budgets cost \(O(X^{-1/2})\) in the mean. All terms are \(O_{S,\delta}(1/\log M)\) or smaller upon taking, for example, \(\eta=(1/4-\delta)/2\). Since \(\log M\sim\log^{(4)}X\), the claimed rate follows.

The calculation gives no pointwise density statement, finiteness of Jones units, unknot detection, or reduced mod-two Khovanov rank bound. Insertion costs bound displayed crossing counts from above. The comparison restrictions in the target remain unchanged.

## Exploratory possibility outside the estimate

At a nonroot center, two sides from a common corner share their first cutting edge after the exterior leaf. One could try to recover the median from those two sides plus bounded longitudinal basing information. The absence of nonzero meridian powers fixing a second incident lift at a prime root suggests a way to remove the remaining relative meridian ambiguity. I have not used this possible reduction in the verified bound above.
