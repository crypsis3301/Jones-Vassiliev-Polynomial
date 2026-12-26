# Review of the simultaneous crossing construction

I checked [the proposed argument](joint.md), [its test script](joint12check.py), [Note 10](../jones-moment-10/composition.tex) and the relevant [Detection 4 argument](../../Detection_4/05-colors.tex) at the [specified baseline](target.md), checkout `9886e08473f894aaa4a4941c458e15037a510631`. The simultaneous obstruction and the two possible minimum insertion costs hold with a prefix correction below. Sections 3–6 of this review give additional consequences, including a uniform choice between those costs and a lower bound for replacements with bounded output crossing number. These additions are arguments from this review.

Throughout, a unit means a classical knot with ordinary normalized Jones polynomial one. Compare knot types without orientation. Write $c(J)$ for minimum crossing number. The diagrams $D_n$ are the **specific** sequence of prime reduced projections with crossing data constructed in joint.md for each fixed $K$. The index $n$ denotes displayed crossing count along this sequence. It need not run through all integers. The sequence has $n\to\infty$ with $c(K)$ fixed.

## 1. Braid calculation and size

With the notation of joint.md the Fox transport block on the adjacent columns fixes their sum, subtracts it from the preceding adjacent sum and adds it to the following one. Hence on the alternating-sum kernel it gives exactly $R_i$. Constants are a complementary line over every prime field for odd strand count. At a knot the permutation is one cycle and deleting any letter splits the cycle. At a crossing switch the rank-one determinant relation therefore changes $D$ to $-D\bmod4$, as required. The reference product has characteristic polynomial $z^d-z^{d-1}+\cdots-z+1$ in even dimension $d>0$, with value one at one. This checks the sign argument for descending knot diagrams. Multiple-component unlinks vanish at the root. The deletion induction then gives (1) on all words. In particular the signed deletion term is $D(1-\epsilon q)$ and the other smoothing has modulus $|Dq|$. The switch uses $2\epsilon$ in the same rank-one update.

For (2), use $M-I=(R(\delta)-I)+R(\delta)(R(\beta)-I)$. Right multiplication by $S^{-1}$ turns these summands into a supported upper triangular block $L$ and a shifted old block $C$ with top-right correction $\mathbf 1 e_1^t C$. Inversion gives the cross term $-x_6y_1$. Old coordinates are absent for the one-strand input. Conjugation by $M$ preserves $q$ since $M^tSM=S$.

**Prefix correction.** In the first two growth bullets in §3 of joint.md the prefix at the start of an expanded letter can be halfway through a two-letter word. In the first block the prefix after $H$ is $X^kY^{k-h}D$ with $D$ empty or the first letter of $Y^{-1}$. In the second it is $X^k(Y')^hD$ with $D$ empty or the first letter of $Y'$. In blocks three and four the corresponding forms are $(Y')^k X^{k-h}D$ and $(Y')^k(X')^hD$, using the optional first letters of $X^{-1}$ and $X'$. These terminal words leave $p_1$ in the first pair of blocks and $p_5$ in the last pair unchanged. The argument is therefore uniform in the position of the letter.

The middle five labels have companion coordinates $1,-\epsilon s,2,\epsilon s,1$ before the chain. Prefixes in the forward chain propagate a unit entry to $r$. For a reverse-chain label use the product of the entire expansion times the inverse remaining suffix, which gives the corresponding forward label acted on by $R_i^\epsilon$. This fixes coordinate $r$. Thus the integral pair seen by the growing block belongs to a fixed finite set excluding zero. At the untouched stabilization block one has
$R(\delta)(e_i+\cdots+e_6)=e_1+\cdots+e_i$.
For the old braid the prefix identity is $M^{-1}R(HP)=R(H\beta^{-1}P_0)$ at an old letter expansion. The first five coordinates of $R(\beta^{-1}P_0)u$ vanish and coordinate six survives. All terms involving the old coordinates in (2) stay bounded. The expanding matrix has no rational contracting line. Hence positivity on the first six coordinates gives a uniform lower bound $q\gg_K\lambda^{2k}$.

Successive chains in each power differ by one letter. The shorter chain has length zero or one. After canceling common parts, one of the two directed transitions cancels at least $k-1$ disjoint pairs using only the end of a middle five and the intervening letter. This leaves at most $10k+(2k-1)+3-2(k-1)=10k+4$ letters. Keeping the central triples and the appended old inverse pairs as prescribed ensures the stated cyclic alternations. The position cycles partition the edges. A mixed cycle in a two-edge cut would be unique, would have monochromatic neighbors of opposite colors, and would therefore have at least four transitions, impossible. The end cycles cannot be mixed alone. No loop is present since every position sees multiple letters. This proves primeness and reduction of the projection in the stated sense. Reidemeister II simplification remains possible. In particular $n\le 40k+O_K(1)$ and all three determinants are $\gg_K\lambda^{n/20}$.

## 2. Quantitative rigidity and orientations

Let $C$ be the original signed crossing, $T$ a replacement with $m\le n/30$ crossings giving a unit knot. Use $a=\exp(\pi i/4)$, $F=V_K(A^{-4})$ and the notation of (5)–(6) in joint.md. There are no closed components in $T$. At $a$ the circle factor vanishes, so $\alpha,\beta_0,\gamma$ take values in $a^m\mathbb Z[i]$ and $|\alpha(a)|\le 2^m$. Nonzero $\gamma(a)$ would imply $|O(a)|\le 1+2^m|F(a)|$, impossible. It follows that $|\alpha(a)|=|F(a)|=1$. Reducing at $a\mapsto1$ in characteristic two gives $I+E$. Crossing changes have no effect here. Trivializing the strings in order identifies the three pairings with $I,E,I+E$, so the actual pairing is diagonal. With the outside orientations fixed the writhe change is at most $m+1$ in absolute value.

One way to verify the exponent classes is to close the two planar matchings in turn. In either closed state sum a smoothing flip changes the circle count by one. The same matching contributes one extra closed circle under one cap compared with the other matching. Thus each tangle coefficient has one exponent class modulo four, the classes differing by two. Since $h(a)=\alpha(a)F(a)\ne 0$ and $F$ has exponents divisible by four, the phases of $h$ and $\alpha$ agree modulo a real sign, so their exponent classes coincide.

Suppose $\gamma\ne0$. The first nonzero coefficient of the shifted left side of (6) in powers of $X+1$, $X=A^4$, has modulus at least $|O(a)|$. Indeed, shift $\gamma$ separately to an integral polynomial in $X$, whose initial nonzero coefficient there is a nonzero integer. The remaining factors on the right take nonzero values at $a$, of combined modulus $|O(a)|$. A branch of $A$ near $X=-1$ suffices. For the upper bound shift by the lowest exponent $p$ before cancellation as in the candidate. Putting $B=\max|\operatorname{supp}F|$ in the sense of largest absolute exponent, one has $p\ge -3m-4-B$. The shifted $h$ contributes at most $2^{(6m+8+B)/4}$. Each state term times a monomial of $F$ has the form $\pm X^r(X+1)^\ell$ times its coefficient, with $0\le r\le m+1+B/2$, since there are at most $m$ circles. Summing the Taylor bounds gives
\[
  2^{(6m+8+B)/4}+\|F\|_1\,2^{2m+1+B/2}\ll_K 2^{2m}.
\]
This is smaller than $|O(a)|$ eventually since $\lambda^3>16$. Thus $\gamma=0$ and $\alpha F=h$. The knot normalization $V(1)=1,\ V'(1)=0$ forces a monomial knot polynomial to be one. Consequently $K$ is a unit and $[T]=(-A^3)^{w'-w}[C]$.

In fact **both relative orientations** work on arbitrary exteriors. Closing $C$ by either planar cap gives an unknot. The corresponding $T$ closure is a knot with signed monomial bracket and hence a unit. Therefore each of the two relative strand orientations gives the same local writhe correction exponent as in the raw scalar identity. Reversing both strands does not change it. This proves equality of normalized Jones polynomials even on link exteriors with matched orientations. It also shows the mixed writhe of $T$ equals that of $C$, by subtracting the two local writhe identities.

## 3. Geometric alternatives and the cover map

Let $K$ be a unit. Write $Y$ for the actual outside at a site. Let $T$ be any tangle with diagonal pairing and $[T]=\pm A^d[C]$. The scalar condition alone gives the normalized identities by the two cap argument. In this discussion $T$ need not satisfy a cost bound. The conclusion applies to every successful short replacement by §2.

Strip local knot summands from $Y$ and $T$, leaving $Y_0,T_0$. This terminates by prime decomposition of a knot closure. The stripped factors from $Y$ are units by multiplicativity on $K$. Those from $T$ are units by either planar cap closure. In particular all these factors contribute just framing units to raw brackets, by the one-string skein relation or closure of the one-string skein. A stripped tangle with a separating disk is rational, since its two separated arcs are trivial. Otherwise it is prime in the sense of [Bleiler, Lemma 1.2](https://msp.org/pjm/1982/100-2/pjm-v100-n2-p02-s.pdf#page=3), so its double branched cover is irreducible with incompressible torus boundary.

Use the common marked covering torus. A rational tangle is specified by its meridian slope up to sign, and a pair of rational sides with slopes of distance $d$ has determinant $d$. Indeed gluing two solid tori gives the distance by first homology. Here and below we use [rational tangle classification](https://arxiv.org/pdf/math/0311499), [the slope conventions for two-bridge links](https://arxiv.org/pdf/0904.1856#page=5) and [the determinant formula for double covers](https://arxiv.org/pdf/math/0309170#page=8), with order zero for infinite homology. The bracket modulus at $a$ gives the same determinant, as the Jones and Alexander skein relations at $t=-1$ agree after choosing the compatible square root, with unlink values $1,0,0,\ldots$.

Write $\ell$ for the meridian of the old crossing and $u$ for one planar cap slope. They form an integral basis. The double cover $M$ of $T$ satisfies
\[
 H_1(M;\mathbb Z)=\mathbb Z,\qquad
 \ker\big(H_1(\partial M;\mathbb Z)\to H_1(M;\mathbb Z)\big)=\mathbb Z\ell.
 \tag{7}
\]
In fact the $u$ filling has determinant one, so $H_1(M)$ is generated by $u$. The first Betti number is at least one by the boundary torus and Euler characteristic. The $\ell$ filling has determinant zero since replacing $T$ by $C$ there doubles the same marked rational tangle and the bracket changes by a unit. Hence $\ell$ maps to zero. Equation (7) holds for $M_0$, the cover of $T_0$, as well. In particular if $T_0$ is rational it is exactly $C$ up to boundary-fixed isotopy. Then $T$ consists of $C$ with local units, and the output is $K$ with the corresponding connected summands.

**Every $Y_0$ is prime for all sufficiently large diagrams.** Suppose instead it is rational. The old closure has determinant one after removing the local units. Its exterior meridian is therefore $u+j\ell$ up to sign. The smoothing with $u$ is the two-bridge link obtained from slopes $u,u+j\ell$, hence $T(2,j)$ up to mirror, with local units restored. To see the slope convention directly, send the ordered unimodular pair $u,\ell$ to the braid closure and twist slopes on the pillowcase. A half twist lifts to one Dehn twist about the second slope. Thus $|j|$ is the smoothing determinant and grows at least as $c_K\lambda^{n/20}$. For $|j|\ge 2$ the bracket span in $A$ of this smoothing is $4|j|$. In fact, with $\delta=-A^2-A^{-2}$, the two-strand trace gives
\[
 \delta\langle\widehat{\sigma^j}\rangle
   =(\delta^2-1)A^j+(-A^{-3})^j.
\]
The extremes give the stated span and the local units do not affect it. But a diagram with $n-1$ crossings and at most two components has at most $n+1$ circles in any state, giving bracket span at most $6(n-1)+4$. This contradiction proves the assertion uniformly over the sites.

**A strict epimorphism for every effective change.** The map on groups $\pi_1(M)\to H_1(M)\cong\mathbb Z$ restricts on the boundary to the inclusion into the old solid torus, by (7) with generator $u$. Using the identity on the cover of $Y$ and van Kampen yields a surjection
\[
 \pi_1\big(\Sigma_2(T\cup Y)\big)\ \twoheadrightarrow\
 \pi_1\big(\Sigma_2(C\cup Y)\big).
 \tag{8}
\]
This can also be realized by a degree-one map, since a solid torus is a $K(\mathbb Z,1)$, the boundary maps are homotopic, and one can adjust on a collar before gluing. If $T_0$ is prime the seam torus is incompressible on both sides, even after restoring local connected summands. The class $\ell$ survives in the domain by the normal form for amalgamated products and dies in the target. The two groups cannot be isomorphic. Indeed compact 3-manifold groups are [residually finite](https://arxiv.org/pdf/1004.3619#page=7) and finitely generated, hence Hopfian. For the last implication, precomposition by a surjective endomorphism permutes the finite set of maps to each finite group, so every element of its kernel dies in all finite quotients.

In this prime case, the core $T_0\cup Y_0$ is a nontrivial prime unit by [Bleiler, Proposition 1.3](https://msp.org/pjm/1982/100-2/pjm-v100-n2-p02-s.pdf#page=4), with an incompressible torus in its double cover. For the rational case a genuine change adds at least one nontrivial local unit, giving a strict free-product projection in (8). A nontrivial knot has nontrivial double-cover group by the Poincaré theorem and the [branched covering theorem](https://arxiv.org/pdf/2002.00564#page=29). In either case **a nontrivial unit cannot be turned into the unknot** by any of these substitutions. The direction of (8) gives no general comparison of minimum crossing numbers.

## 4. The cost choice is uniform

Suppose a nontrivial unit exists and write $c_*$ for the least crossing number of any such knot. Define the following condition on tangles, independent of the chosen knot or site.

* There exists a two-string tangle displayed with $c_*$ crossings whose marked, unframed type differs from the one-crossing tangle $C$, and whose bracket is a signed monomial times $[C]$.

Either sign of $C$ suffices, by mirroring. The pairing condition follows automatically from reduction modulo two as in §2. For **every** fixed unit $K$, on **every** site in its sufficiently large diagrams, the least replacement cost $\mu$ producing a different unit satisfies
\[
 \mu=\begin{cases}
 c_* &\text{if the tangle condition holds},\\
 c_*+1 &\text{otherwise}.
 \end{cases}
\]

Indeed tying a least nontrivial unit locally into $C$ gives the upper bound by prime decomposition. Take $n$ large enough for §§1–3 and $n/30\ge c_*+1$. Any successful $T$ of smaller cost is scalar by §2. For $m<c_*$ both planar closures are unit knots of cost at most $m$ and are unknots. Their distinct meridians yield two $S^3$ fillings, forcing the tangle to be rational, as in [Sikora, proof of Lemma 14](https://arxiv.org/pdf/2005.08162#page=9). Alternatively, by stripping local knots as above, if the tangle were prime, its cover would be boundary incompressible, and the two fillings would contradict Gordon–Luecke. Then (7) identifies the exact crossing. At $m=c_*$ if the remainder $T_0$ is rational, each string separately closes by an outside arc to a connected sum of local units. The diagram for this closure loses at least one crossing since diagonal pairing requires an interstring crossing. Thus both single-string closures are unknots and $T$ is the original crossing. Consequently a genuinely different tangle at cost $c_*$ must have prime remainder. Conversely one such tangle, mirrored as necessary, always changes the output type by (8). This gives the uniform dichotomy.

In particular if $m=c_*$ is achieved by a different tangle, at least one of its two planar knot closures is a nontrivial unit of minimum crossing number exactly $c_*$. This follows from the two-filling argument and the cost bound. One must not assume that closure is prime.

### Checking the Note 10 implication

With one input ball and two marked caps given by $C$, any admissible input whose cap closure is an unknot produces a unit by the scalar identity. There exist such inputs, for instance either planar cap, and the pairing can be fixed throughout. The splitting defined in [Note 10, Corollary 2](../jones-moment-10/composition.tex) for one input ball leaves only local knots on the cap arcs. In the explicit splitting proof this follows by the exterior separating disk for the two patches. If $T_0$ is prime there is no such disk. Thus the lower-cost case implies some fixed bridge bound $b$ and
$\liminf_{N\to\infty}\log p_b(N)/N>0$,
where $p_b$ counts nontrivial prime units through minimum crossing number $N$ at this bridge bound. The same applies to any scalar tangle with prime remainder.

One can bypass the simultaneous splitting argument here. Use just the family in [Note 10, §§8–10](../jones-moment-10/composition.tex) with hyperbolic knot exteriors as covers and fixed unknot cap. Transport this cap to $C$ by a fixed boundary map realized in a collar, at bounded extra cost and height extrema. Glue to $T_0$ instead of $C$. The output is a unit by the scalar identity. Its cover is irreducible and contains the new hyperbolic exterior as a JSJ piece, since the other side is fixed, irreducible and boundary incompressible. The seam is retained by the [JSJ gluing criterion](https://arxiv.org/pdf/1205.0202#page=11). Thus the knot is a nontrivial prime. The multiset of JSJ pieces of the output cover is that of the fixed side plus the variable hyperbolic exterior. Distinct unoriented hyperbolic exteriors give distinct knots. This recovers the positive exponential conclusion for this case using just the cited family. In that construction the choices $a_j=1,2$ and $b_j=2$ already suffice. The continued fractions recover the choices, the two-bridge equivalence has multiplicity at most four, and the quotient braid costs at most ten crossings per pair with a bounded number of extrema. The count does not require the sharper rate of Note 10.

The implication goes from the tangle condition to exponential growth. It does not provide a tangle from a single nontrivial unit or even from exponential prime growth.

## 5. A linear lower bound when the output is bounded

**Additional proposition.** For each fixed unit $K$ and fixed crossing bound $B$ there are $\eta>0$ and $n_0$ such that for every $D_n$ with $n\ge n_0$, every site and every replacing tangle displayed with $m\le\eta n$ crossings, a unit output $J$ with $c(J)\le B$ is obtained by inserting local units into the original crossing. In particular, for any sequence of successful replacements with $m=o(n)$ and prime remainder, $c(J)\to\infty$. No bound uniform in $B$ is claimed.

We give a proof because bounded output concerns actual knot types, whereas the two costs in §4 concern tangle diagrams only. Use $\eta\le 1/30$ throughout. Suppose that $T_0$ has prime remainder, i.e. $T_0$ is prime in the tangle sense. Denote the cover of $Y_0$ by $P$ and keep $M,M_0,u,\ell$ as in §3.

### A finite set of splittings

There are only finitely many possible $J$ through crossing number $B$. The prime knot $T_0\cup Y_0$ is a summand of one of these knots, so its cover
\[
 Z=M_0\cup_{\partial} P
\]
belongs to a finite list of closed irreducible integral homology spheres. In each $Z$ the seam is an incompressible torus. There are finitely many orbits of such tori under homeomorphisms of $Z$, as follows.

Start by cutting along the torus and decomposing each side into atoroidal and Seifert pieces. Minimize among subcollections of this collection of tori. By [Hatcher, Theorem 1.9 and Proposition 1.11](https://pi.math.cornell.edu/~hatcher/3M/3M.pdf#page=15), the resulting collection is isotopic to the fixed JSJ system. Thus the original torus is a JSJ torus, parallel to one, or lies within a Seifert piece where it is vertical or horizontal. In the latter analysis the base of each Seifert piece is orientable of genus zero. Otherwise the base has a nonzero mod-two cohomology class vanishing on all boundary curves, from a handle or a crosscap after capping boundary circles. It pulls back nontrivially by surjectivity onto the fundamental group of the underlying base, and extends by zero over the other pieces by Mayer–Vietoris, contradicting $H^1(Z;\mathbb F_2)=0$. A closed horizontal torus cannot project as a covering onto a base with boundary. For closed orientable base it has nonzero algebraic intersection with a regular fiber, also impossible. Vertical tori project to simple curves missing exceptional points. Up to homeomorphisms fixing neighborhoods of the boundary circles and exceptional points there are only finitely many such curves, classified by the partition of these marks. Such orientation-preserving base maps lift by the product structure over the punctured base, with identity on the boundary collars, hence extend across the remaining manifold. In the closed-base case remove an extra regular disk first, choosing the curves off that disk by isotopy. This proves the orbit assertion.

We can therefore work with a fixed pair of sides and a fixed gluing, taking finitely many possibilities and allowing interchange. The closed cover summands removed from the $T$ side also belong to a finite list with bounded multiplicities by prime decomposition of the finitely many $J$. Reattaching these by interior connected sums gives only finitely many possibilities for the full $M$ with its boundary identified to the fixed seam, before recording the diagram slopes. By (7), $\ell$ is intrinsic up to sign. Choose a fixed primitive $v$ with intersection one with $\ell$. Orient the moving slope $u$ so that
\[
 u=v+j\ell,\qquad j\in\mathbb Z .
\]
The $\ell$ filling of $P$ has determinant one by the old knot and the removed units. Thus $H_1(P)=\mathbb Z$ generated by $\ell$, and $v$ maps to some fixed integer $a_0$. Restoring the exterior's local units changes no determinant. The smoothing with $u$ consequently has determinant $|a_0+j|$. In particular
\[
 |j|\ge c_K\lambda^{n/20}-|a_0|. \tag{9}
\]

### A finite cover detects the marking

On the fixed $M$ choose a connected regular finite cover $\widehat M$ where some lift of a positive multiple of $\ell$ survives in rational first homology. Here are the required facts. The prime side $M_0$ is irreducible with incompressible torus boundary. Its group is virtually RFRS by [Friedl–Kitayama, Theorem 1.2 and the paragraph immediately following](https://arxiv.org/pdf/1210.4799#page=2), including the graph manifold case. In an RFRS chain the next term contains the kernel of the present term's map to rational abelianization, and the intersection is trivial. A nontrivial power of the peripheral element belongs to the initial finite-index subgroup by incompressibility and finite index. At the first step where it leaves the chain it survives in the preceding group's rational homology. Pull back this subgroup by the free-product projection $\pi_1(M)\to\pi_1(M_0)$ and then take the normal core. A further positive power belongs to the core and still has nonzero image in that same rational homology. This proves the asserted cover property, even when $M$ has local summands.

Suppose there are $s$ boundary tori of $\widehat M$, each covering the original torus with the same degree $e$. Identify the rational homology of each with that of the original boundary by pushforward. The intersection form on the direct sum is then $1/e$ times the usual symplectic form in the ordered coordinates $(v,\ell)$ on each torus. Use the convention that $(x,z)\in\mathbb R^s\oplus\mathbb R^s$ denotes the coefficients of $v,\ell$ respectively. The kernel
\[
 L=\ker\big(H_1(\partial\widehat M;\mathbb R)\to H_1(\widehat M;\mathbb R)\big)
\]
is Lagrangian by Poincaré–Lefschetz duality. Indeed the long exact sequence expresses the kernel as the boundary image of relative second homology, which under duality corresponds to restrictions of first cohomology, the annihilator of the same kernel. Its dimension is $s$. Since a lift of $\ell$ survives, $L$ is not the whole vertical subspace and admits a vector with $x\ne0$. For the fixed $L$ there is a constant $C_L$ such that
\[
 |x\cdot z|\le C_L\|x\|^2 \qquad ((x,z)\in L).
\]
To see this, choose a linear section $x\mapsto(x,Ax)$ on the projection of $L$. The difference $(0,z-Ax)$ belongs to $L$, so $x\cdot(z-Ax)=0$ by isotropy. Take the operator norm of $A$.

### Size from the actual diagram

In the moving coordinates $(u,\ell)$ the same kernel consists of all $(x,y)$ with $(x,y+jx)\in L$. It has a spanning set over $\mathbb R$ of integral vectors of size at most $\exp(C(m+1))$, where $C$ depends only on this fixed cover and the conventions for triangulating diagrams. We give the details to account for arbitrary local knots in $T$ and the moving marking.

The entire tangle ball with $m$ crossings admits a triangulation of size $O(m+1)$ carrying the strings in its one-skeleton and the fixed cap and crossing slopes on the boundary cover as paths of length $O(m+1)$. Indeed thicken the plane diagram in a disk. Use a small box for each crossing with a fixed triangulated overpass model, and product strips along its edges with straight arcs. For the complementary faces, cut any holes by additional edges and triangulate by fans or subdivision with cost linear in total boundary size. The thickened cells have bounded local models after this subdivision. Equivalently triangulate the planar subdivision first, take a product with a bounded number of height levels, and subdivide the crossing boxes locally. Mark the four endpoints on the rim and the finitely many fixed separating curves for the two planar caps and both crossings on the boundary sphere, refining its grid in linear size. These curves can be routed in the two boundary disks and a collar of the rim, using fixed disjoint tracks for parallel segments, allowing the finitely many required intersections between curves. The branched double cover and then the fixed-degree ordinary cover still have $O(m+1)$ simplices, lifting the cells and subdividing if needed. The diagram is used before stripping any summands.

On each boundary torus take lifts of $e$ times the two marked paths for $u,\ell$. They close since every subgroup of index $e$ in $\mathbb Z^2$ contains $e\mathbb Z^2$. Their pushed classes are $eu,e\ell$, so the common factor does not affect the kernel. Write $W$ for their $2s$ columns as integer one-chains. Project the nullspace of
\[
  [\,W\;\;-\partial_2\,]
\]
to its first $2s$ entries. The result is exactly the desired kernel in the moving coordinates. Each column of $\partial_2$ has norm at most three. The fixed number $2s$ of other columns have norm $O(m+1)$. All minors are bounded by $\exp(C(m+1))$ by Hadamard's inequality. Select a full-rank minor, use its columns as pivots, and set each free variable in turn to its determinant with the others zero. Cramer's rule supplies integral spanning vectors with the same bound on entries. Projection preserves it.

Choose such a projected vector with $x\ne0$. Integrality gives $\|x\|\ge1$, and therefore
\[
 |j|\le C_L+\frac{\|y\|}{\|x\|}\le \exp(C'(m+1)).
 \tag{10}
\]
All choices of fixed manifolds, gluings and covers here range over a finite list. Combining (9) and (10) forces $m\ge c n-O_{K,B}(1)$ for some $c>0$. Choosing $\eta< c$ with $\eta\le1/30$ and then increasing $n_0$ proves the proposition.

In particular a short replacement with a **different prime unit** as output cannot stay within any fixed crossing bound when $K$ is nontrivial and $m=o(n)$. The local alternative remains meaningful for composite targets. Discarding it on crossing-number grounds would require an extra argument about crossing numbers of connected sums.

## 6. Scope

These obstructions hold for deliberately chosen, increasingly long diagrams of each fixed knot. The original question asks for an actual nontrivial unit of smaller **minimum** crossing number given a least one. The results give no such unit and no contradiction for an arbitrary least counterexample. They give no general exclusion of knot types from the unit class. A method choosing its own diagrams, imposing crossing minimality, using multiple sites or relying on other geometric data is outside the asserted obstruction. The existence of a nontrivial unit, and finiteness of prime units, remain unresolved. No claim of a new strict global object exclusion relative to Trial 26 C2 or the additional Note 05 tests is made.

## Reproduction

Run `python3 -IB joint12check.py` and `python3 -IB cj12exact.py` in this directory. The supplied script reproduced its reported values. The [second check](cj12exact.py) uses the candidate words, a separate Fox action on color differences, a subset expansion of the determinant, and a reverse Temperley–Lieb calculation with exact integer pairs. All 5,209 comparisons agreed, with peak intermediate entry 12,432 in that integer calculation. Independent deletion and switch checks gave the following minima.

| Strands | Crossings | Through | Cup-cap | Switch |
|---|---:|---:|---:|---:|
| 7 | 488 | 627337152 | 627337153 | 1254674305 |
| 7 | 130 | 16 | 17 | 33 |
| 9 | 178 | 80 | 85 | 165 |
| 11 | 226 | 16 | 17 | 33 |

These are finite checks of the conventions and examples. The growth estimates, marked slope bound and covering arguments above are mathematical arguments independent of the finite tests.
