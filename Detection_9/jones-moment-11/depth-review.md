# Verification of simultaneous approximation

**Verdict.** The strengthened construction in [depth.md](depth.md) works with the corrected [word](word-review.md) and [pattern](pattern-review.md) arguments. I read those three notes before reconstructing their proofs. I used [the target](target.md), the local Jones baseline at `9886e08473f894aaa4a4941c458e15037a510631` and the dependencies identified below. I treated the earlier family proposal as superseded. Two further consequences are that cyclic cover degree can be unrestricted and the actual reduced Khovanov ranks of the approximants have a stretched exponential lower bound.

For each fixed oriented knot $K$, all sufficiently large integers $N$ admit at least $\exp(.08N)$ prime types $J$ up to mirror and reversal with
$$
 N<c(J)\le N+O_K(1),\qquad \operatorname{span}_t V_J=3N/4+O_K(1).
$$
They agree with $K$ on the root tests through $h=\lfloor N^{1/3}/100\rfloor$ and all finite type tests through $d=\lfloor N^{\alpha}/1000\rfloor$, $\alpha=\log_2\varphi$, $\varphi=(1+\sqrt5)/2$, even after applying any additional knot pattern. They have the stated peripheral degree-one maps with pullback bijections for finite target groups of exponent at most $h$, the same Seifert matrix on chosen surfaces, and uniformly bounded genus, bridge number and unknotting number depending on $K$. The rate $.038$ allows a ribbon concordance $K\to J$. All outputs are nonunits for large $N$. This does not exclude a hypothetical isolated Jones unit or imply any count of actual prime units.

## Words and framing

Take $k$ the least power of two greater than $h$. The following reconstructs the precise wrapped tree used here. For sign $\epsilon$ and letter $X$ with other letter $Y$, conjugate a commutator by $X^{4\epsilon}$. With leaves $i,i+1$ take its arguments $Y^{8i\epsilon},X^{8(i+1)\epsilon}$. For larger sets split the consecutive labels into halves, using a wrapped $Y$ node of sign $\epsilon$ on the first and one of sign $-\epsilon$ on the second. The resulting word starts $X^{4\epsilon}$ and ends in a run of $X$ of sign $-\epsilon$. At the bottom the last run merges with the wrapper. Higher adjacent blocks merge only equal signs. Every run has magnitude at least four. The $R$ node of sign $+$ on all $k$ leaves gives $U$. Its length is
$$
 k\sum_{i=1}^k 8i+8\sum_{a=0}^{\log_2 k-1}4^a
 =4k^2(k+1)+8(k^2-1)/3.
$$
Deleting every copy with one prescribed leaf label makes the word trivial, by induction on its ancestors.

In the second construction set $a'=ab,b'=a^{-1}b^{-1}=a^{-1}(a')^{-1}a$. If $a,b$ do not commute then $a'\ne1$. In the free group, commuting $a',b'$ would force coincident translation axes, so $a$ would preserve the axis of $a'$. Its stabilizer acts faithfully by translations, whence $[a,a']=1$, impossible. This proves nontriviality throughout. Next $a''=aba^{-1}b^{-1}=[a',b]$. Since the second new entry is conjugate to the inverse of the first, the commutator rule for integral augmentation ideals gives both entries at depth at least $F_{n+1}$ by induction, starting with depths $1,1$ at stages zero and one. In fact for $n=\lfloor\log_2(N/4096)\rfloor$,
$$
 F_{n+1}\ge\varphi^{n-1}\ge\varphi^{-14}N^\alpha>N^\alpha/1000 .
$$
This proves the precise power law without relying on an external estimate for this recursion.

The freely reduced $a_n$ uses both generators for $n\ge2$ by abelianization. After substituting $R^4,L^4$, each end forbids at most one value of $b$ for conjugation by $L^b$. Thus some $b\in\{4,8,12\}$ leaves $L$ runs at both ends with all magnitudes at least four. Conjugate by $R^{-4}$ to get $V$. It costs at most $4\cdot 2^n+32$. The three seams of $W=UVU^{-1}V^{-1}$ merge with signs $-,+,-$, respectively. Its outer runs are both $R^4$. Its augmentation depth after any homomorphism on the pure braid group is at least $k+F_{n+1}$ by the same commutator rule.

Let $w$ be the length and $s$ one plus the number of changes of sign. For $g=LRRR\,u\,LLLL$ of length $m$, $T=gWg^{-1}$ is pure with every signed pair count zero, since these counts are additive on pure braids and conjugation permutes them. Consequently the plat writhe is zero for the specified cap directions. To convert $T$ to an alternating word, leave off the final $L^{-1}$. With $D=\sigma_1\sigma_2\sigma_1$, we have $XY^{-1}=YD^{\epsilon_X}$, $DXD^{-1}=Y^{-1}$ for unequal letters and $\epsilon_R=1,\epsilon_L=-1$. Thus each transition consumes one letter from each side and adds one singleton, interchanging and sign-flipping the suffix. There are enough letters at both sides even at consecutive transitions. Its contribution to the final $D$ power is $\epsilon_X$ times the original sign on the left. This equals the weight on the right, so inversion negates the total weight. Inside $W$ the total is zero. The sole transition out of $W$ contributes $+1$. The resulting positive part ends in $L^{a_2}$, $a_2\ge3$, from the second run of $g$. Since $LD=RL^{-1}$, restoring the omitted letter gives
$$
 T=P_+L^{-2},\qquad |P_+|=2m-1+w-s=:c.
$$
Here $P_+$ starts with $g$ and ends in $R$. The last two crossings against cap $23$ have oriented signs $-1,-1$. Removing them gives writhe $2$ and retaining them gives a preferred diagram of cost $c+2$.

The alternating plat of $P_+$ has minimum cost $c$. In the two-dimensional cap calculation of [the word review, §3](word-review.md), the outer letters leave row $(q^{-1},q)$ and column $(1,1)^t$. Each interior $R$ lowers the first coordinate's minimum exponent by one and each $L$ raises the second coordinate's maximum by one, with no negative coefficients. The final row extends both extremes, giving span $c$ in $t$ and proving minimality by the diagram span inequality. At $q=1$ the column from $P_+(0,1)^t$ in the shear representation determines all its letters by Euclidean subtraction, including the terminal $R$ at equality. It recovers the full initial $g$. Schubert's classification in the marking of the word review loses at most four fractions per type. The omitted terminal power was essential for this recovery.

## Matching and cyclic covers

The pure-braid augmentation estimate survives blackboard cabling, conjugation by a possibly nonpure braid and reflection. A pure braid can be changed to the identity by crossing changes and braid isotopy, since imposing $\sigma_i=\sigma_i^{-1}$ gives the symmetric group. A product of $d+1$ augmentation generators therefore gives a sum of alternating resolutions at $d+1$ distinct boxes, with the same endpoint permutation in all terms. Closing with any fixed tangle reads this as an integral relation among knots. This gives agreement for abelian-group-valued invariants. The double $C\#(-C)$ uses two boxes to be replaced successively. Original and final diagrams use preferred framing, and no invariant is required to be framing-independent on singular intermediate tangles. The same pair-count cancellation gives equality of writhe in all final cablings.

At a root of exact order $3\le j\le h$, use the bracket modulo zero closed pairings. As checked in [the word review, §5](word-review.md), the projector recursion uses only inverses of $d_r$ up through $r=j-2$. The last projector $f_{j-1}$ has zero trace and kills all turnbacks, hence dies in this quotient. Repeated splitting of $f_r\otimes1$ gives a decomposition at every width. The full ribbon twist on each remaining summand has scalar $(-1)^r A^{r(r+2)}$ of order dividing $4j$. A double crossing of two bundles is the total twist with both internal twists removed, so the $8j$-crossing leaf disappears at arbitrary width. At order two, apply the Alexander satellite formula and $V(-1)=\Delta(-1)$ to the composite pattern, of winding zero even after applying any additional pattern. The bare companion would fail this test. Order one is immediate.

For the finite group test, the square of the Hurwitz action on two geometric meridians is simultaneous conjugation by their product up to inversion. If $\exp G\mid 4j$ for any $1\le j\le k$, the corresponding leaf acts trivially on every tuple. The whole braid acts trivially, and the cap relations give exactly the cyclic tuples $(a,a^{-1},a,a^{-1})$. Every representation of the companion factors uniquely through abelianization, including for the double because its meridian is shared. On replacing the companion exterior by the unknot exterior, its boundary map extends by abelianization in the circle coordinate and contraction in the disk coordinate. This gives relative degree one by the boundary degree. The remaining pattern exterior is unchanged, and van Kampen gives the surjection and representation bijections with both peripheral curves preserved.

**No loss for cyclic covers.** The wreath argument is valid in its claimed range. More directly, in the satellite exterior the meridian of the companion has linking number zero with the satellite by winding zero. The abelianization therefore vanishes on its entire exterior and on the seam torus. For every $r\ge1$ the cyclic $r$-fold cover has $r$ separate copies of the companion exterior attached to the common lifted pattern exterior, connected because it contains a meridian of the satellite downstairs. The lifted degree-one map replaces each copy separately. The graph of these pieces is a tree, so van Kampen and unique factorization of each companion representation give the bijection for the same $G$ with **no condition on $r$**. Filling along the lift of the $r$th meridian power imposes the same relation on the common piece, giving the branched version too. This also works after applying a further pattern.

## The fixed pattern, primality and ribbon transfer

For each oriented prime factor of $K$ the two removed based meridians can be chosen noncommuting, since all diagram meridians generate. Their small ball formed with disjoint thin fingers contains both loops. A local knot in the complementary tangle would account for the whole prime factor and leave a trivial arc in the ball on its other side. Both loops would belong to a cyclic group there, a contradiction. Mark the through arcs with straight pairing and consistent orientation. Stacking these tangles and the extra copies of $S$ gives the desired oriented connected sum on capping, as every joining disk becomes a two-punctured sphere. Rotation produces opposite returning runs in the annular closure.

For the topology I used the prime tangle criterion and branched-cover arguments of [Note 10](../jones-moment-10/composition.tex). The auxiliary two-box $S$ has unknot cap closure. A rational such tangle would have filling slope distance one and thus be a through braid up to marked isotopy, with monomial identity coefficient. The actual coefficient $A^9-A^5-A^{-7}$ rules this out. The joining annuli have fiber slope given by the cap, and their collars yield a product of a punctured disk with a circle. Rational slots fill at nonfiber slopes because the cap fillings have finite first homology. At least three $S$ slots and the outside boundary remain, giving an irreducible, boundary-incompressible Seifert piece. The prime slots glue along incompressible tori. The other side, two parallels of a nontrivial long knot $H$, has unknot cap closure (the boundary of a strip), ruling out local knots. Either arc by itself closes to $H$, ruling out rationality. Gluing the two irreducible covers gives an irreducible closed manifold containing an incompressible torus, proving nontriviality and primality using the Smith conjecture. This includes composite $H$. Once geometric wrapping two is shown below, [Trial 16, §1](../../Detection_6/jones-trial-16/satellite.md) bounds multiplicity for this fixed pattern. Prime decomposition recovers $C$ from the double up to mirror and reversal.

Winding zero supplies a surface in the pattern torus. The change of the linking pairing descends to the homology of the torus, where it vanishes on parallel cores by preferred framing. This verifies the Seifert matrix assertion. A fixed null-homotopy to an unknot in a ball gives a fixed number of crossing changes. The two parallel bridge presentations with fixed tangle on a monotone interval give a bounded bridge number, since $C$ and its double have at most two and three bridges respectively.

The doubled knot bounds the round-ball ribbon disk of [the pattern review](pattern-review.md). Parametrizing by the long arc $x(u)$ and an interval coordinate $t$ shows that $|x(u)|^2+t^2$ has critical points only at $t=0$, of indices zero or one. Transverse radial ends make the boundary smooth there, and taking a single small disk around an interior point at the origin gives the ribbon annulus from the unknot. A gradient trajectory rising all the way through this annulus exists by avoiding the stable trajectories of the finitely many saddles. A thin strip about it is level-preserving in product coordinates. The surface normal framing extending the lower preferred framing gives the upper preferred framing by linking invariance. Two sufficiently close push-offs of the complementary rectangle preserve the Morse indices, and the fixed tangle on the strip has no time critical points. The matching product collars glue into a single annulus because the prescribed pattern closes to a knot. This checks the direction $K\to J$.

## Top coefficient and minimum crossing costs

Use $d_A=-A^2-A^{-2}$ and write the straight stack operator as $a e/d_A+b(I-e/d_A)$. At one each crossing simply swaps spins and a through arc has even bend count. The two input signs give the same product of bend signs, hence $a(1)=b(1)=\pm1$. The ratio $b/a$ for $S$ is $A^{-4}+A^8-A^{12}$ with derivative $-8$ at one. Thus three and four copies give different first derivatives of the total ratio, so choose one making it nonzero. Rotation gives identity coefficient $f=(a-b)/d_A$ with a simple zero at one, preserved by any fixed framing adjustment. Nonzero $f$ implies a nonconstant annular bracket because only the identity closes to two essential circles. This rules out wrapping zero, and parity and the actual cut force wrapping two.

To test the all-colors step I checked the spin rule directly. With cup $|+-\rangle-A^2|-+\rangle$ and cap $-A^{-2}\langle+-|+\langle-+|$, the two crossings swap the labels with weight one at one. The only extra terms have distinct input labels and leave them in projection order, with coefficients $A-A^{-3}$ on $+-$ or $A^{-1}-A^3$ on $-+$ respectively. Each such choice changes the labels on both physical strands and costs at least one power of $A-1$. With all boundary labels positive, the matrix entry extracts the identity pairing. The $2j$ returning arcs of the $j$-parallel each have odd bend count and each must receive at least one change. At order $j$ every arc receives exactly one, excluding self-crossing changes. Conservation of the sum of signs at a crossing forces pairing a bottom arc with a top arc, since each bottom arc needs total change $-2$ and each top arc $+2$ when measured in increasing height. Other crossings follow physical strands with unit weight at one. Thus after fixing a pairing the states reduce bijectively to independent first-order states on the selected pairs. Removing all other strands leaves exactly the same two arcs up to small parallel displacement and boundary reindexing. Consequently
$$
 [ (A-1)^j ] f_j = j!\, f'(1)^j\ne0
$$
and all lower orders vanish. No cancellation is possible between different matchings. The monic change from parallels to annular Chebyshev colors makes this the leading Taylor term of the coefficient of companion color $2j$. Every pattern coefficient has $A$-support in $[-Bj^2,Bj^2]$ for fixed $B=B_K\ge1$ by counting crossings and state circles in each parallel.

Write $a=c(H)$, so $a=c$ or $2c$. The reduced alternating diagrams have both crossing signs in counts at least $a/3$ for large $a$. I used the adequate equalities of [Note 09](../jones-moment-09/adequate-review.md) and the general diagram upper bounds from parallel smoothing and the twist correction. Each endpoint function $D(i)$ (maximum degree or negative minimum) on the companion is $2a_\mp i^2+2(s_{A,B}\mp \operatorname{wr})i$. At $i=2$ each is at least $16a/3-4a$, and their sum is $12a+8$. Thus $\operatorname{span}_t V_J=3a+O_K(1)$ by dominance over the fixed color zero term. For $j\ge2$ and $0\le i\le2j-2$,
$$
 D(2j)-D(i)\ge(2j-i)((2a/3)(2j+i)-2a)\ge 2aj/3 .
$$
With $j=\lfloor a/(6B)\rfloor$ this exceeds $2Bj^2$ for large $a$. Both extremes of the highest color survive. The general bound on a minimum diagram of $J$, using the state-circle sum at most $c(J)+2$, then gives
$$
 2c(J)j^2+2(c(J)+2)j\ge 8aj^2+4(a+2)j,\qquad
 c(J)\ge4a-(2a-2)/(j+1).
$$
The upper bound is $4a+O_K(1)$ from the preferred diagram of cost $c+2$ or the writhe-zero alternating doubled diagram of cost $2c$. The $O_K(1)$ is uniform over all the words used here.

## Counts and tests

Since $k\le 2h$ and $2^n\le N/4096$, the length satisfies
$$
 w\le(64/10^6 + 8/4096)N+O(N^{2/3})<N/100
$$
eventually. Choose $m$ least with $pc-D_K>N$, where $p=4,8$ respectively and $D_K$ is a uniform error in the crossing bounds. The step size is $2p$ and $m$ grows linearly, so both the crossing interval and Jones span have the asserted constant errors. Since $c\le2m+w$, we have $m>.119N$ or $m>.057N$. Multiplying by $\log 2$ gives rates strictly larger than $.08$ and $.038$ respectively before constant losses. The choices of $u$ give $2^{m-8}$ fractions, and all multiplicities already charged are bounded independently of $N$.

For determinant-one targets, deleting all failures counted by [rarity.md](rarity.md) costs at most $\exp(.014(N+O_K(1)))$. The wider margin in [the rarity review](rarity-review.md) also suffices. The width-two threshold obtained by substituting $d=3$ in Trial 25 is $240h_{\rm ext}+864\ell+4$. In higher width the Trial 26 inequalities give $C\le4X/420$ already at $d=6$, improving thereafter. The rooted-map encoding loses $\log(512)$ per exterior crossing, so both cited rates for the construction survive deletion. For $K=U$, the Alexander polynomial is one, forcing the same for every nonzero-winding companion by the satellite formula. Thus its cyclic branched covers have trivial first homology, giving F1. The order-ten tests, $a_2$ and the first four Jones Taylor coefficients follow from the matched data. Together with F2 this gives C2 for the retained outputs. The signature vanishes and the universal torsion bounds in Note 04 apply as for all knots. No equality of full Khovanov homology is claimed.

## Actual reduced Khovanov ranks

Write $Q=t^b(V_J-V_K)\in\mathbb Z[t]$ with $Q(0)\ne0$. For large $N$ the span proves the difference nonzero. Its degree $L=O(N)$ follows from the ordinary bracket diagram bounds including writhe normalization and $K$ fixed. Put $D=d+1$. The orders below $D$ vanish at one by finite type agreement. Indeed the skein relation expresses a crossing difference as a linear combination with coefficients vanishing at one, and iterating on distinct crossings proves the Taylor assertion. Taylor's integral remainder on $\theta\mapsto Q(e^{i\theta})$ gives
$$
 |Q(e^{i\theta})|\le \|Q\|_1\min\{1,(eL|\theta|/D)^D\}.
$$
Here $D\le L$. Jensen's formula bounds the mean logarithm from below by $\log|Q(0)|\ge0$. Integrating the displayed inequality on $|\theta|\le D/(eL)$ and using the trivial bound elsewhere gives
$$
 \log\|Q\|_1\ge D^2/(\pi e L).
$$
The reduced mod-two Khovanov rank dominates the coefficient one-norm of the Jones polynomial by the graded Euler characteristic. Consequently on both families
$$
 \dim_{\mathbb F_2}\widetilde{Kh}(J)\ \ge\ \exp(\Omega(N^{2\alpha-1}))-\|V_K\|_1 .
$$
This estimate concerns the constructed nonunits only.

## Independent checks

Run `python3 -IB jones-moment-11/dep11_check.py` from the prototype root. The [script](dep11_check.py) passed 319 examples with $k=2,4,8,16$ and $2\le n\le11$, including widths outside the asymptotic regime. It checks every single-label deletion in the wrapped tree, truncated noncommutative Magnus expansions through $n=6$, end-run adjustments, transition weights, shear matrices and braid exponents, both writhes, Euclidean recovery and counts. The calculations are finite consistency checks. The estimates and the unrestricted cover assertion use the proofs above.
