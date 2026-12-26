# A quotient Alexander restriction from an arbitrary rotation axis

Independent explorer, Note 13. Starting input was the target with the research instructions. Before reading the archive I proposed extracting restrictions on cyclic covers using low-level fusion at order five, then testing what remains at integral specializations. The double-cover value, the ordinary-color transfer and the Casson formula were already in Trials 19, 22 and 24. I switched to covering a *different* component, a symmetry axis. Comparison is with the specified archive at 9886e08473f894aaa4a4941c458e15037a510631 and local Notes 08–12. This is a candidate proof for review.

## Claim and scope

For every oriented classical knot $K$ with $V_K=1$, consider **every** disjoint rotation axis of prime power period $N=p^a>1$. Denote the quotient knot by $Q$ and the image axis by $B$, oriented so their linking is positive. Write $t$ for the meridian variable of $Q$ and $x$ for that of $B$. The older [periodicity theorem](../../Detection_1/JVP_unity_extensions.tex) gives odd winding $\lambda\equiv\pm1\bmod 2pN$. Here is an additional restriction on the two-variable Alexander polynomial. Center $D(x)=\Delta_{Q\cup B}(-1,x)$ to be invariant under $x\mapsto x^{-1}$. Then
$$
                 D(1)\not\equiv0\pmod p,\qquad
    D(x)/D(1)\equiv1\pmod{(x-1)^{2N}}\quad\text{over }\mathbb F_p.
    \tag{1}
$$
For example, if its span in $x$ is below $2N$, the centered polynomial is constant modulo $p$. This concerns the abelian cover of the quotient link exterior. It imposes no wrapping bound. There is no assertion that an arbitrary nontrivial prime unit has a symmetry. In particular neither global detection nor prime finiteness is proved.

For period three I obtain a ribbon knot of Alexander polynomial one failing (1), even with quotient winding one. It gives exponential populations violating (1) inside the frozen C2 plus Note 05 tests. The amplified witnesses are composite. No claims about attainable values of ranks, improved population bounds on actual units, or novel prime exclusions follow. The prior *annular Jones congruence* itself already rejects these witnesses. The new part is its independent Alexander formulation and strict comparison to the specified tests, with no claim of independence from all earlier Jones results.

## Annular specialization

Let $L$ be any nonempty oriented annular link, with signed total winding $l$. Use the annular Kauffman bracket $F_L(A,z)$ multiplied by $(-A^3)^{-w}$, where $w$ is diagram writhe. A contractible circle has value $\delta=-A^2-A^{-2}$ and a core has value $z$. Let $B$ denote the axis. Write $\nabla$ for the Conway potential with a common first color for $L$ and second color for $B$. With $A=e^{\pi i/4}$ and $z=i(u-u^{-1})$,
$$
             F_L(A,z)=i^{l-1} z\,\nabla_{L\cup B}(i,u).
             \tag{2}
$$

Here are details to fix phases. Use the conventions in [Cimasoni, introduction, relations RII–RV and Propositions 3 and 5](https://www.unige.ch/~cimasoni/Commentarii.pdf). The potential is the two-color Alexander polynomial in the squared variables up to monomial and sign for our two-component application. Positive Hopf has potential one. The normalizations on the two sides of (2) give the same skein relation $G_+-G_-=2iG_0$ at an oriented crossing of $L$, since $A^{-2}=-i$, $t=A^{-4}=-1$ and $l$ stays fixed. In particular equality reduces by crossing switches and induction on crossing count to totally descending diagrams with ordered, based components. Resolve a crossing that needs to be switched, keeping the smoothed term as an instance with fewer crossings.

For clarity about that basis, choose a basepoint at a component's unique outermost radius after a small perturbation. Assign earlier components to pass above later ones and earlier visits to a self-crossing to pass above later visits. The components separate by height. In its own slab a component can descend strictly away from a short return arc at the basepoint. The return can be made vertical and kept at the outer edge. The rest is a path with interior at smaller radius. Any homotopy of the path there relative to its ends gives an isotopy by using strictly decreasing height. Thus only the winding matters for this descending representative. Winding zero gives a split trivial circle. A positive winding $m$ can be represented by the annular closure of $\sigma_1\cdots\sigma_{m-1}$, with the first strand passing above all the others on its first lap. Take strand one on the outside. Negative winding uses the same unoriented diagram traversed backwards. With the axis included these height-separated links are connected sums along the axis, as seen by compactifying a separating horizontal plane including its point at infinity on the axis. The bracket multiplies, and the potential multiplies with one extra factor $u-u^{-1}$ per joining by Proposition 5. This agrees with the factors in (2) because $z=i(u-u^{-1})$.

For a positive winding $m$, that axis pair is $T(2,2m)$ with coherent orientations. Indeed the curve on the boundary of the axis neighborhood goes once along its longitude and $m$ times along its meridian, so is the $m$-framed parallel. Its potential $H_m$ at $(i,u)$ obeys
$$
 H_0=0,\quad H_1=1,\quad H_m=zH_{m-1}-H_{m-2}
$$
by the two-color double-crossing relation RIV. At the indicated $A$, a normalized positive braid generator is $iI+e_j$, with $e_j$ the cup-cap. Writing $R_m$ for its indicated word's closed bracket gives
$$
 R_1=z,\quad R_2=iz^2,\qquad R_m=iz R_{m-1}+R_{m-2}\quad(m\ge3).
$$
Indeed choosing $I$ at the last letter separates a core. Choosing $e_{m-1}$ with $I$ at the previous letter creates a contractible circle and gives zero. Choosing both turnbacks deletes the final two strands by following the joined end arc, giving the shorter closure. Thus $R_m=i^{m-1} zH_m$. Reversing the winding component leaves $R_m$ unchanged and replaces $H_m$ by minus the potential with $i$ replaced by $-i$, by Proposition 3. The recurrence gives factor $(-1)^m$, as required. This proves (2), including the case of split circles by vanishing on both sides.

## From the lift to (1)

For the odd-winding quotient write $F_Q=z f(t,z^2)$ with integral Laurent coefficients in $t=A^{-4}$. To recall the older proof, the essential circle count is odd by mod-two homology, and the writhe-normalized exponents after substituting $\delta$ for every circle are all $2\bmod4$ by the oriented smoothing and the effect of one smoothing change. On removing the odd essential factors the remaining exponents are divisible by four. Modulo $p$, nonfixed smoothing orbits upstairs vanish and each invariant state comes from a quotient state. Contractible circles lift $N$-fold and each essential circle lifts to one circle. Hence
$$
 \delta V_K(t)\equiv F_Q(A^N,\delta)\pmod p.
$$
Cancelling $\delta$ before specialization gives $f(t^N,2+t+t^{-1})=1$. The powers of $2+t+t^{-1}$ through exponent $N-1$ are independent over $\mathbb F_p(t^N)$, by distinct pole orders modulo $N$. Therefore $y^N-(2+t+t^{-1})$ divides $f(t,y)-1$ over $\mathbb F_p[t^{\pm1},y]$, by monic division and Frobenius. This is precisely the input in the archived periodicity proof.

Now take $t=-1$. Thus $f(-1,y)\equiv1\bmod (p,y^N)$. By (2) with $x=u^2$, $f(-1,2-x-x^{-1})$ is the centered $D(x)$ up to sign. It is symmetric, nonzero at one modulo $p$, and the variable substitution is $-(x-1)^2/x$. This gives (1). The older specialization at $t=1$ uses only the winding. The one at $-1$ retains nontrivial topology when the winding is one.

## A test on a period-three ribbon knot

Begin with an axis $B$ and core $C$ forming a positive Hopf link. Birth a split untwisted unknot $E$ in a small ball adjacent to a short segment of $C$. Fuse $C$ to $E$ by a band. For the reference band use a trivial short band missing the interior of a small spanning disk of $E$, so the output is still the core in the annulus. Make the following modification to that band.

Use a horizontal disk times a height interval with three vertical arcs of $B,C,E$. The arc of $B$ is central, the other two are close to one another off center. The return arc of $E$ can be outside the disk, in the same sector as $C,E$. The reference band has a short middle stretch running monotonically in height next to $C,E$, between the two attachment regions outside the slab. The other portions of $C,E$ can be kept out of this cylinder. For example use a short rising segment of a circle linking the vertical axis, with the remaining circle running around the outside and above and below the slab. Use a small adjacent vertical oval for $E$ with its return just outside the cylinder. A slight perturbation places the two attachments in the continuation of the slab, one below and one above. An untwisted reference strip can run between the two rising segments, detouring slightly to put the moving point immediately alongside their pair. Orient $E$ compatibly with fusion. Arrange the vertical meridians $a,c,d$ of $B,C,E$ based at the moving point so $cd$ is the positive boundary of a disk enclosing just the pair. Use positive geometric loops around points, so the meridian of $E$ may have inverse orientation relative to the fusion. We account for this below.

Replace the middle of the band by a thin strip with center tracing the based disk word
$$
 W_0=a[a^3,(cd)^5]a^{-1},\qquad
 W_{j+1}=[c,W_j]\ (0\le j<4),\qquad W=W_4,
 \qquad [v,w]=vwv^{-1}w^{-1}.
$$
Height is strictly monotone during the word. The strip uses the product framing of each motion, with inverse motions framed inversely. Use base paths to the feet of the reference band parallel to its core, so $W$ is the change of the band path, based as above. Reversing the convention of reading a band path uses the inverse whole motion. We take it in the direction for the relation $d_o=Wc_oW^{-1}$ between oriented meridians. The endpoint meridians can be based by disjoint paths from the moving point to the pair of punctures in the disk, chosen inside the small sector apart from their continuations along the strands. These are precisely the geometric meridians used above up to the orientation choices. Equivalently one can choose the based paths first in this sector and let the short ends of the reference strip follow them. This leaves the reference fusion trivial.

Call the output $Q$. It has linking one with $B$. Let $K_*$ be its connected lift in the three-fold branched cover of the axis, again a three-sphere. The lifted movie births three split circles and fuses them to the lifted core. Thus $K_*$ is ribbon. The following checks separate ordinary from equivariant data.

### Alexander calculation

For the exterior $W'$ of the quotient concordance, including the product axis, take coefficients in $\Lambda=\mathbb Z[t^{\pm1},x^{\pm1}]$ as above. The bottom exterior $X_-$ is the Hopf exterior. Its abelian cover is contractible. Relative to $X_-$ the complement has just a one-handle for the birth and a two-handle for the fusion. In the cover the relative differential is, up to a Laurent unit,
$$
 g=1-(1-t)D_{d_o}W,
$$
where $D_{d_o}$ is the Fox derivative with respect to the oriented new meridian followed by abelianization. Indeed the new relation is $Wc_oW^{-1}d_o^{-1}$, whose derivative is $(1-t)D_{d_o}W-1$. This can also be read directly by counting translated runs over the birth handle in the boundary of the band handle. The conjugation follows by transporting the meridian along the band. The word has zero abelianization in additive notation. Here $g\ne0$ since $g(1,x)=1$.

For detail on the order, the reverse relative handle complex for the top $X_+$ has a three-handle mapping to a two-handle by $\bar g$, with the bar inverting both variables. Turning the handles upside down interchanges attaching and belt intersections and inverts deck translates, giving this transpose with involution. The vertical boundary is a product, so either relative description uses just the corresponding end. This is the cellular duality in [Milnor's duality proof](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/duality.pdf). The bottom and whole covers are connected. The lower relative sequence gives $H_2(W';\Lambda)=0$ and $H_1(W';\Lambda)=\Lambda/(g)$. The upper sequence gives
$$
 0\longrightarrow \Lambda/(\bar g)
 \longrightarrow H_1(X_+;\Lambda)
 \longrightarrow\Lambda/(g)\longrightarrow0.
$$
Thus $\Delta_{Q\cup B}(t,x)\doteq g\bar g$, by lifting the last generator for a triangular presentation. No choice of torsion normalization enters.

At $t=-1$ both vertical meridians of the pair have value $-1$. The derivative of $d_o^{-1}$ is $-d_o^{-1}$ and specializes to one, just like that of $d_o$. Consequently $D_{d_o}((cd)^5)=-5$. Also $D_{d_o}(a)=D_{d_o}(c)=0$. The inner commutator contributes $x^3-1$ times the derivative of $(cd)^5$, conjugation contributes $x$, and each outer commutator contributes $-2$. Hence
$$
        g(-1,x)=1+160x(x^3-1).
$$
If the inverse whole motion is used, $160$ changes sign and the same argument works. The symmetric product is centered and has value one at $x=1$. Over $\mathbb F_3$ its difference from one starts in degree **four** in $x-1$. Indeed the linear-in-160 term after taking the product is
$$
             160(x-x^{-4})(x^3-1),
$$
of order four since $1+4$ is nonzero modulo three. The quadratic term has order six. This violates (1), which requires order at least six. In particular $V_{K_*}\ne1$.

For the lift, take the three copies of the birth and fusion handles, and fill the axis. In the pre-fusion exterior with these lifted circles the lifted band words are trivial as elements of the fundamental group. In fact the lift of $a^3$ bounds a meridian disk after filling, since $a$ uses a path to a small circle about the center and returns along that path. The lift of $cd$ has no sheet change. The inner commutator therefore lifts to a null loop on every sheet, as do the conjugate and the outer commutators. This statement is about homotopy in the exterior of the pre-fusion strands. It does not claim that the bands are trivial by isotopy. The reference bands and birth circles lie in disjoint sectors. With basing along those bands the new relations equate each oriented birth meridian with a meridian of the old core. Thus the three by three relative abelian differential is an identity up to units. Both relative complexes are acyclic and the bottom unknot infinite cyclic cover is contractible. Hence $\Delta_{K_*}=1$. This also follows from the knot's ribbon presentation by the same two relative sequences. In particular the determinant is one and signature zero.

### Root and Taylor tests

In the branched cover of the slab a strip motion lifts simultaneously to three disjoint motions of pairs of strands. All the other vertical strands stay fixed. Lifting the paths with their strip framings is multiplicative, allowing permutation of the three strips for the letter $a$. The letters $c,d$ give pure braids and $a^3$ is pure. The stacked word $W$ therefore lies in the fifth lower central subgroup of the pure braid group on the lifted strands. In fact the inner commutator has pure inputs as well. Conjugation preserves purity. Four further commutators suffice even if one counts $W_0$ only as a pure braid.

At $t=e^h$ each pure braid acts as the identity modulo $h$ in the bracket algebra with $A=e^{-h/4}$, since at $A=1$ the crossings square to the identity. For matrices or algebra units $1+O(h^b),1+O(h^c)$ the commutator is $1+O(h^{b+c})$ by subtracting the products in opposite orders. Writhe agrees with the reference motion on the actual oriented strands since the word is a commutator of pure braids, so all pairwise algebraic crossing sums vanish. Closing and dividing by the unknot value, nonzero at one, proves $V_{K_*}(e^h)=1+O(h^5)$. This gives the Taylor agreement and the Conway coefficient $a_2=0$ also follows from $\Delta=1$.

At a primitive fifth or tenth root of $t$ the lifted motion of $(cd)^5$ is trivial for bracket evaluations. The disk enclosing the pair $C,E$ avoids $B$, so the motion separates into three copies. Each copy makes five full passages of a two-strand strip around a two-strand bundle of fixed strands, with the product framings. A full passage is the twist of all four strands with the two internal twists removed. In the framed convention of [Note 11, projector and twist proof](../jones-moment-11/approximation.tex), $\Theta$ on label $j$ acts by $(-1)^j A^{j(j+2)}$. On two and four strands only even labels $0,2,4$ can occur, so the fifth powers act by one since $40\mid5j(j+2)$ and $A^{40}=1$. The projectors through four exist at both root orders, or one can discard the negligible summand at order five. This uses the product framing, with no spin of the moving strip relative to the fixed disk coordinates. Hence the inner commutator and then the entire motion evaluate as identity. The earlier writhe check removes any framing ambiguity for the closed knot. The reference lift is the unknot. At $-1$ the determinant gives absolute value one and the sign is positive since $V(-1)\equiv V(1)-2V'(1)=1\bmod4$. This completes C0.

## Comparison with C2 and Note 05

All crossing bounds here concern minimum crossing number $c$. Let $h$ be total reduced mod-two Khovanov rank.

For each sufficiently large integer $n$ use [Note 11, Theorems 1 and 8](../jones-moment-11/approximation.tex) at target $U$. They give at least $\exp(.08n)$ distinct prime $J$ with $n<c(J)\le n+B$, $\operatorname{span} V_J=3n/4+O(1)$, $h(J)>\exp(.16n)$, $\Delta_J=1$, signature zero and the root and Taylor tests in C0. Here $B$ and the error are fixed, and the angle and Taylor cutoffs exceed the C0 tests for all sufficiently large $n$. Use these knots to form
$$
                  K(J)=K_*\#J\#J\#J .
$$
Tie the three local copies into small disjoint balls in one free orbit of the order-three rotation on $K_*$. This preserves the symmetry and changes the quotient to a local sum with one $J$. The quotient link polynomial gains only $\Delta_J(t)=1$, by connected sum along that component, or by the potential product of Proposition 5. The violation of (1) therefore persists, with the same axis linking one. Prime factorization recovers $J$ by cancellation of the fixed summands of $K_*$. This argument also works after identifying reversals by selecting one orientation per type.

* C0 follows by multiplicativity and the calculations above. Every $K(J)$ has Alexander polynomial one. Thus it satisfies [F1](../../Detection_7/jones-trial-25/01/VERDICT.md) in every presentation. Indeed if $K(J)=P(L^{\#s})$ with nonzero winding $m$, the companion factor $\Delta_L(t^m)^s$ divides one in the satellite formula. Hence $\Delta_L=1$ and the double-cover peripheral quotient in that test is trivial.
* By subadditivity $c(K(J))\le c(K_*)+3n+3B$. For a prescribed large integer $X$ choose $n=\lfloor(X-c(K_*)-3B)/3\rfloor$. At most $\exp(.014X)$ determinant-one knots through crossing cost $X$ fail [F2](../../Detection_7/jones-trial-25/02/VERDICT.md) in any presentation, by [Note 11, Proposition 11](../jones-moment-11/approximation.tex). Since $.08/3>.026>.014$, at least $\exp(.026X)$ distinct knots remain for all sufficiently large $X$. A constant factor for orientation choices makes no difference to these strict inequalities.
* Additivity of Jones span and the usual span bound give $c(K(J))\ge 9n/4-O(1)\ge 3X/4-O(1)$. Rank multiplicativity gives $h(K(J))\ge h(J)^3>\exp(.159X)$ eventually. The occupied reduced quantum span, in half-quantum coordinates, is at least the Jones span, hence exceeds four. Thus these knots meet the rank and large-span alternative of [Detection 5](../../Detection_5/README.md), with no small-span case. The Floer interval comparisons for knots and [Note 04, Theorem 1](../../Detection_7/jones-moment-04/cuts.tex) on torsion apply to actual knots. Together with signature zero and the Taylor agreement, this checks the extra tests in [Note 05](../../Detection_7/jones-moment-05/target.md). No input assumes a candidate's Euler polynomial identically one.

Alternatively the period-three example alone gives infinitely many composite witnesses without the approximation theorem. Take $K_*^{\#(3m+1)}$, with local powers in a free orbit. The same verification works, except that F2 follows directly from the [Trial 26 root estimate](../../Detection_7/jones-trial-26/asymptotics.md). The number of distinct roots stays bounded and span grows without bound. This yields $c=\Theta(m)$, $h=h(K_*)^{3m+1}$ and $h(K_*)>1$ since a rank-one Euler polynomial would be a monomial and then constant by the value and derivative at one.

All these comparisons are relative to the stated tests. The congruence uses only a reduction of the Jones identity, so its violation is not evidence that one needs all Jones coefficients to exclude a particular example. Finiteness of the prime exceptions would require controlling knots with no such axis as well. For instance, introducing a rotation by taking a cyclic orbit of local copies of an arbitrary unit merely puts that unit in the quotient as a local summand, and the specialization of its Alexander factor is already one up to sign. Thus this way of manufacturing a symmetry gives no contradiction.

## Unproved continuation

One way to seek prime witnesses would be to start with a periodic satellite pattern of winding one whose three-fold lift has no local summands, with the root, Taylor and Alexander properties above. Use connected powers of a fixed Alexander-trivial companion in a free orbit. For F2 one could replace the target polynomial in the Trial 26 Wronskian argument by its expansion into a fixed number of functions $a_j J_j^n$. Away from zero and infinity only the fixed zero and pole set of the companion functions would enter. This would require checking the width-dependent constants, especially at small widths, and handling shared bases in minimal linear dependences. Neither the required no-local-summand assertion for the pattern nor that extension of the F2 argument is proved here.

Checks here are algebraic self-review only, including both possible inversions of the band word, both orientations of the vertical arc of the born circle, the two low winding bases of (2), and the distinct roles of homotopy and isotopy in the lifted ribbon movie. The original questions stay open. No claims of external verification or literature priority are intended.
