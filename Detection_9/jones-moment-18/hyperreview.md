# Independent check of the cyclic-stack obstruction

I reviewed [the proposed proof](hyper.md) for the [global target](target.md) at Jones-Vassiliev-Polynomial 9886e08473f894aaa4a4941c458e15037a510631 plus Notes 08–17. I reconstructed the argument from the supplied files, checking the local inputs in [Note 17](../jones-moment-17/curvature17.tex), its [JSJ review](../jones-moment-17/jsjreview.md), [Note 15B](../jones-moment-15/satellite15.tex) and its [review](../jones-moment-15/refereeB.md). I used the background theorems there as inputs.

**Verdict.** The cyclic-stack exclusion and its implications for every nontrivial prime factor of an ordinary unit hold. For the writhe bound one should explicitly take the untied diagram with the total vertical power concentrated in one slot. An optional strengthening below identifies the remaining single fixed Seifert vertex with preserved fiber orientation as an even cable of winding at least four.

## Stack and normalization

Take a vertical trace of a cyclic stack of rational two-string tangles, arbitrary signed vertical twists, and zero-framed pairs of parallel copies of long knots **running along the stack**. Assume the closure is a knot with ordinary polynomial one. Arbitrary re-marking of a parallel is outside this statement. A rational factor with through magnitude zero is the cup-cap by rational classification. Cutting there and capping between consecutive factors expresses the knot as the sum of individual cap closures. A second non-through endpoint pairing would already disconnect the closure. Each parallel cap bounds its strip, and each rational cap is a rational knot of determinant one by multiplicativity, hence trivial. The empty remainder gives the unknot too.

Write $x=-t=-A^{-4}$, $u=x-1$, $d=A^2u$, $s=-u^2/x$, $v=1-s$. In the bracket $aI+bE$ use $c=A^2b$, $F=a+uc$. The relation $E^2=dE$ makes $a,F$ multiplicative. The reduced vertical trace is $da+b=(F-va)/d$. A positive vertical crossing acts up to $A$ by $U(a,c)=(a,a+xc)$. Its inverse on $(a,b)$ up to $A^{-1}$ is $(a,A^2a+x^{-1}b)$. Swapping $a,b$ before and after this inverse gives $L(a,c)=(x^{-1}a+c,c)$ with scalar $A^{-1}$. In particular the counts of these two letters have **opposite** signs in the phase.

For one parallel, capping gives the boundary unknot with zero writhe, so $F=1$. The unreduced two-strand trace less the empty diagram gives the unreduced third color, namely $d^2a+db-1=(d^2-1)a$. Hence $a=J_3$ in the zero-framed convention of Note 17 §7. For $J=\prod_H J_3(H)$, the integral expansion of Note 15B §4 gives
\[
J-1\ \in\ (X_3-X_1)\mathbb Z[t^{\pm1}],\qquad
 X_3-X_1=(t-t^{-1})^2(t+t^{-1})=-8u^2+O(u^3).
\]
This factor also vanishes twice at $x=-1$. All these claims persist under inversion of the Jones variable.

With no cup-cap, remove the vertical braids of through magnitude one and reduce each other slope by integral vertical shifts to $0<r_i/p_i<1$. Keep the signed total power $n$ of all the braids and shifts. The $k$ remaining factors are built by the two shears, starting with $U(1,0)=(1,1)$ and reversing subtractive Euclid. They require at most $p_i$ crossings apiece since subtraction decreases the maximum at each step to one. Put
\[
 a=\prod a_i,\qquad F=x^n\prod(a_i+uc_i),\qquad
 P_J=(F-vaJ)/u,\quad D=\prod p_i,\quad B=n+\sum r_i/p_i .
\]
The reduced bracket after removal of the common scalar is $P_J$. Untying the parallels gives $P_1$, and both values at $x=1$ equal $DB$ since $v=1+O(u^2)$ and $J=1+O(u^2)$. Thus $|DB|=1$. A common divisor of two $p_i$ would divide $DB$. Mirroring reverses all determinant slopes, so we may use $DB=1$ throughout. For $k\ge1$, $-k<n<1$.

For estimating the writhe, concentrate the signed total $n$ in one slot of the **untied** diagram. Any earlier distribution gives the same $P_1$ by multiplicativity. The new closure is a knot since its determinant is odd, by Note 17 §2. All such diagrams yield the same normalized polynomial since a signed monomial relating two knot polynomials is fixed by their value one and first derivative zero at $t=1$. No knot isotopy from redistributing twists is needed. For $k\ge1$ this chosen diagram has at most $T=\sum p_i+k-1$ crossings. If $e$ counts $U$ minus $L$ plus $n$, its bracket is $A^{e-2}P_1$. Writhe $w$ gives a signed $x^{-m}$ multiplier with
\[
 m=(e-2-3w)/4\in\mathbb Z ,
\]
since the normalized polynomial of a knot lies in $\mathbb Z[t^{\pm1}]$. The same multiplier normalizes $P_J$ because its value and derivative at $x=-1$ agree with those of $P_1$. Equivalently a zero-writhe core contributes zero writhe on doubling, for either relative orientation. At $x=1$ the unit condition now forces $P_J=x^m$.

Set $R=x^{-m}P_1$ and $\ell=R'(1)$. Subtraction gives
\[
 R-1=x^{-m}va(J-1)/u,\qquad
 \ell\in8D\mathbb Z,\qquad
 \ell=0\ \Longrightarrow\ [u^2]R\in D\mathbb Z .
\]
The plus sign is forced by $P_1-P_J=va(J-1)/u$. When $\ell=0$, substituting $u=e^{i\theta}-1$ gives curvature $-2[u^2]R$.

## Uniform bound and finite arithmetic

Write $\mu_i=a_i'(1)/p_i$, $L_0=\sum p_i^{-2}$. For $\lambda_i=1+uc_i/a_i$, the rational identity $|\lambda_i|^2=v+s/|a_i|^2$ on $x=e^{i\theta}$ gives
\[
 \log\lambda_i(e^h)=(r_i/p_i)h+(1-p_i^{-2})h^2/2+O(h^3).
\]
Indeed the real quadratic term at $h=i\theta$ is half that of the log squared modulus, and the coefficients in $h$ are real. Thus $F/a-v=Bh+(k-L_0+B^2-2)h^2/2+O(h^3)$. Dividing by $u=h+h^2/2+O(h^3)$, then multiplying by $ax^{-m}$ gives
\[
 \ell=\tfrac D2(k-2-L_0+D^{-2})+\sum_i\mu_i-m-\tfrac12 .
\]
If $b_i,d_i$ count the two shears, positivity places $\mu_i$ between $-d_i$ and $b_i$. Its distance from $(b_i-d_i)/4$ is at most $3(b_i+d_i)/4$. The last three terms of the formula for $\ell$ are bounded in absolute value by $3\sum p_i/4+|n|/4+3|w|/4\le3T/2$, using the cancellation of the constant in $m$. Hence
\[
 \left|2\ell/D-(k-2-L_0+D^{-2})\right|\le 3T/D.
\]

For $k\ge4$ the sorted first four dominate $(2,3,5,7)$ by coprimality. Increasing one entry decreases $T/D$, and adjoining $p$ does too since $(p-1)T>p+1$. Thus $3T/D\le2/7$. Also $L_0\le\sum_{j=2}^5j^{-2}+1/5<2/3$. The first two terms of $DL_0$ give at least $2p_3\cdots p_k$. For four entries $T\le3p_3+p_4$ by strict order and $2p_3p_4-9p_3-3p_4\ge4$ by monotonicity from $(5,7)$. Hence $2p_3\cdots p_k>3T+1/D$ also after adjoining entries, by the same inequality $(p-1)T>p+1$. These estimates put $L_0-D^{-2}$ strictly between $3T/D$ and $1-3T/D$. The displayed interval for $2\ell/D$ misses every integer.

For $k=3$ the minimum triple is $(2,3,5)$, so $3T/D\le6/5$. We get $|\ell|/D<2$, forcing $\ell=0$. The necessary $1-L_0+D^{-2}\le3T/D$ already fails without $D^{-2}$ for $(2,5,7),(3,4,5),(2,3,26)$ and every triple dominating one of them. This leaves just the rows below.

I evaluated the Laurent coefficients as integer maps of exponent to coefficient using the two shears, with $r_i=(D/p_i)^{-1}\bmod p_i$ and $n=(1-\sum_i r_iD/p_i)/D$. For reproduction, let $N=F-va=\sum_j N_j x^j$. I checked $N(1)=0$, $N'(1)=1$ and used
\[
 m=-N'(-1)/N(-1)-1/2,\qquad
 [u^l]R=\sum_j N_j\binom{j-m}{l+1}.
\]
The first formula follows from differentiating $x^{-m}N/(x-1)$ at $-1$. Generalized binomial coefficients allow negative exponents.

| $p_3$ | $(r_1,r_2,r_3)$ | $n$ | $m$ | $\ell$ | $[u^2]R$ |
|---:|---|---:|---:|---:|---:|
|5|1,1,1|−1|5|0|−24|
|7|1,2,6|−2|−10|24|168|
|11|1,1,2|−1|−7|24|96|
|13|1,2,11|−2|1|24|−72|
|17|1,1,3|−1|4|24|−192|
|19|1,2,16|−2|−12|48|408|
|23|1,1,4|−1|−9|48|240|
|25|1,2,21|−2|−1|48|−96|

The sole row with $\ell=0$ has $30\nmid-24$. This excludes all $k\ge3$.

For $k=1,2$ retain all actual twists and absorb them into adjacent rational tangles after untying. The cyclic gluing is a pair of rational tangles, allowing the trivial closing tangle, hence an unknot at determinant one. For $k=0$ the total braid exponent has magnitude one. Thus $R=1$, and $a(1)=D$ forces $J=1$. Each $J_3(H)$ is a Laurent unit with value one and derivative zero at one, hence identical to one. A nontrivial original knot requires a nontrivial core.

## Global use of the cover

Every nontrivial prime factor $P$ of any unit is itself a unit by multiplicativity and normalization. Its double cover $M$ is an irreducible integral homology sphere with at least one hyperbolic vertex by Note 17, Theorem 6 and its consequence. The closed hyperbolic case gives a fixed vertex immediately. Otherwise choose the equivariant JSJ tori as in Note 17 §§11–12. They separate and give a tree. An inverted edge puts the full fixed circle on that torus. Its quotient is a Möbius band with the branch curve as boundary. The orientable thickening has a disk transverse to the core with the two marked points interchanged after one turn. Thus the branch is a closed odd two-braid in a solid torus, realized by a long parallel and twists. No restriction on its exterior is required.

Without inversion there is a fixed vertex. Suppose there is exactly one and it is Seifert. All its boundaries occur in exchanged pairs, and the entire fixed circle is inside the vertex. The base of this vertex is planar with pairwise coprime cone orders, since the boundary surjects onto its first homology and the capped orbifold abelianization vanishes. Boundary incompressibility and minimality exclude solid tori and torus products, and coprimality excludes the two order-two cones. As in Note 17 the regular fiber generates the center and an invariant fibration exists. These facts use only this vertex. If fiber orientation is preserved, the fiber meeting the fixed circle is pointwise fixed and equals that circle.

With fiber orientation reversed, the capped base action reflects in a circle. All cone points are fixed by distinct orders. Remove the exceptional tubes and, if needed, one ordinary invariant tube so at least one gap occurs on the reflection circle. The remaining half base is a disk with interior holes and mirror intervals alternating with gaps. The bundle is trivial there and on each mirror interval one can choose a fixed origin, extending these choices by lifting rotations to real angles. In the product quotient the circle folds by conjugation over the mirror intervals. Each removed tube gives a rational tangle by the simultaneous disk and circle reflections of Note 17 §13.

After product filling of the interior holes, the fully folded outer collar has transverse disk $([0,1]\times S^1)/((0,z)\sim(0,\bar z))$ with two marked points. Its longitudinal parameter follows the original rim. The inner solid torus exchanges meridian and longitude with this collar, giving the untwisted cyclic closure in the sphere. Each gap cuts out one transverse slot. The capped disks can be moved to disjoint collar sectors on mirror intervals away from the slots. Each filling core $R$ then bounds a transverse disk meeting the two longitudinal strands once each. These disks have disjoint local balls.

In the actual quotient the object replacing each filling is one exchanged subtree $Y$ with incompressible torus boundary. Alexander's theorem applied to this torus in the actual sphere forces the complementary side to be a solid torus, so $Y$ is a knot exterior $E(H)$. The disk spanning $R$ trimmed at $N(R)$ survives all other replacements and is a meridian disk on that complementary side, irrespective of intersections with the branch knot. Consequently $\lambda_R$ maps to $\pm\mu_H$, and $\mu_R$ to $\pm\lambda_H+j\mu_H$. A thickening of the trimmed disk is a 1-handle carrying two product arcs in the **longitudinal** direction. Together with $N(R)$ it forms a ball. Replace the handle there by a thickened long $H$, adjusting full turns to realize $j$ and choosing the core direction for the meridian sign. The boundary map is specified up to isotopy by these slopes with their signs. This keeps the exterior ball fixed and performs exactly a parallel insertion along the stack. The disjoint balls permit all replacements. Graph hypotheses on $Y$ would only restrict $H$, and the algebra above allows arbitrary $H$.

## Optional refinement of the single preserved vertex

In the preserved case just considered, write $V$ for the unique fixed Seifert vertex and $F$ for the fixed fiber. There is at least one exchanged boundary pair, since another vertex is hyperbolic. Cap the base holes by exchanged disks. The induced orientation-preserving involution of the sphere is nonidentity and has exactly two fixed points. Indeed it has a fixed point under $F$, is locally a half-turn at isolated fixed points, and $2=2\chi(\text{quotient})-\#\mathrm{Fix}$ forces two. The local rotation description also holds at cones by taking the transverse cyclic chart with an invariant metric. Neither fixed point occurs in the capped disks. All exceptional points are fixed by distinct orders. The other invariant fiber $G$ has free action. Write $\alpha,\beta$ for the orders of $F,G$, allowing one for a regular fiber.

The quotient $Q=V/\tau$ has base a sphere with $r\ge1$ holes, one per exchanged pair. Off $F,G$ regular fibers are exchanged and each maps homeomorphically to its image. The invariant tubes descend to solid tori, by normal half-rotation along $F$ and by a disk bundle over the quotient circle along the freely acted-on $G$. On the respective core circles the degrees are one and two. Hence regular fibers on the tube boundaries wind $\alpha$ and $2\beta$ times about the quotient cores, by applying the quotient map to first homology of the solid tori. These nonzero winding numbers extend the boundary fibrations over both tubes, with exactly the indicated orders.

If $r\ge2$ or $\alpha\ge2$, every boundary torus of $Q$ is $\pi_1$-injective. To check this, the ordinary fiber has infinite order by mapping the Seifert presentation to the additive rationals, sending the fiber to one, solving for cone lifts and using a free boundary variable in the product relation. Modulo the fiber the boundary loops have infinite order in the base orbifold group. For $r\ge2$ each can be kept as a free generator by eliminating another boundary. For $r=1$ and $\alpha\ge2$ the boundary is a product of nonidentity generators of two cyclic free factors. Thus both torus generators inject jointly. Each attached subtree also has injective boundary, so van Kampen and normal form would embed a torus group in $\pi_1(S^3)$. This proves $r=1$ and $\alpha=1$.

Now $V$ has annular base with at most the cone of order $\beta$. Minimality excludes $\beta=1$ since that would give $T^2\times I$. The quotient $Q$ is a solid torus with the branch a regular fiber of winding $p=2\beta\ge4$. Therefore $P$ is a cable of this even winding. Its meridional coefficient $a$ is odd by coprimality and has absolute value one. For the last assertion, Note 17 §8 at dimension two gives
\[
 D_2(P)=q^{a(p-1)/2}\big(D_{p+1}(H)-q^aD_{p-1}(H)\big).
\]
At $q=\exp(i\pi+h)$ each odd $D_{2j+1}(H)=(-1)^j+O(h^2)$ by the integral expansion and the quantum integer. The parenthesis is $(-1)^{p/2}(1+q^a)+O(h^2)$ and $[2]=ih+O(h^3)$. Thus $|V_P(-1)|=|a|$. This refinement still leaves arbitrary companions in the higher even windings.

## Count and scope

In either the inverted-edge or the single reflected-vertex case, the stack argument supplies a nontrivial $H$ with $J_3(H)=1$. This is the sole input for Note 15B, Theorem 4. Its fixed ribbon side is $H\#(-H)$, and its variable side uses two distinct two-bridge types of $n$ crossings with equal writhe, taking one reversed mirror in their sum. The common writhe class has order at least a constant times $2^n/n$. The sums have bridge number three and zero-writhe diagrams of $2n$ crossings. The fixed pattern gives prime ribbon units of genus one and trivial Alexander polynomial, with uniformly bounded bridge and unknotting numbers depending on $H$. The bounded multiplicity argument there uses the fixed pattern and at most three companion JSJ pieces together with the bridge bound. It yields at least a constant times $4^n/n^2$ outputs at minimum crossing number at most $8n+C_H$, even up to mirrors and reversals. Taking $n=\lfloor(N-C_H)/8\rfloor$ verifies $\liminf_{N\to\infty}N^{-1}\log p(N)\ge(\log2)/4$ for the filtered count $p(N)$ and hence for oriented prime units.

Without that exponential conclusion, each nontrivial prime factor must have no inverted edge and must have a fixed hyperbolic vertex, at least two fixed vertices, or the single preserved Seifert case above. None of these alternatives has been eliminated. The argument leaves detection and the possibility $0<q<\infty$ open, with no unconditional count improvement, no loss of attainable crossing numbers or reduced mod-two Khovanov ranks, and no demonstrated strict exclusion against the entire frozen comparison.
