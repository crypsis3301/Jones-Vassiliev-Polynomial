# Proper satellites and growth of prime Jones units

The targets are detection of the unknot by the normalized Jones polynomial and, more weakly, finiteness of the set of oriented nontrivial prime knots with $V=1$. Throughout, knots are classical in $S^3$, and mirrors count separately unless otherwise indicated. The Jones repository baseline is [ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76c90e6d98f90120aca6980a79e43abd7a), together with [trial 15](../jones-visibility.tex). I first considered two-string closures and character expansion of satellites, then checked the existing cable and winding arguments in Detection_1 and the coherent-band result of trial 11. The following is a partial result. It applies to every candidate unit, but does not produce a suitable pattern from that unit.

We use [Schubert's oriented prime factorization, Burde–Zieschang, Theorem 7.12](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/burdzies.pdf#page=108). Every connected summand of a unit is a unit. Indeed Jones polynomials multiply, their spans add, and a monomial knot polynomial is one by its value and derivative at one. See [the baseline count note, §2](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/ab17fb76c90e6d98f90120aca6980a79e43abd7a/Detection_4/jones-unit-counts.tex#L183-L192).

## 1. A bounded number of companions for a fixed pattern

Let $P$ be an oriented knot in a solid torus $V$, with geometric wrapping number $r\ge2$ (minimum intersection count with a meridian disk). Write $P(H)$ for the satellite with zero-framed, oriented companion $H$. Write $b$ for ordinary bridge number and $c$ for minimal crossing number.

**Lemma.** There exist a fixed knot $Y$, a pattern $Q$ of the same wrapping number, and constants $a,D$ such that

* $P(H)=Y\#Q(H)$ for every $H$, with $Q(H)$ prime for all $H\ne U$.
* For any one unoriented output, at most $D$ nontrivial oriented companions give that output under $Q$.
* $b(Q(H))\ge r b(H)$ for $H\ne U$, and $c(Q(H))\le 2r^2c(H)+a$.

The fiber bound holds for $P$ itself as well. No assumption on algebraic winding is needed.

**Local summands.** Remove a local knot from $P$ whenever a ball in the interior of $V$ meets it in a single knotted arc. Replace that arc by a trivial one with the same endpoints. This lowers the genus of $P(U)$ by ordinary genus additivity, so the procedure terminates. Each step splits the same oriented summand off the satellite for every companion.

For either choice of the arc, a meridian disk $E$ transverse to the ball boundary can be made disjoint from the ball without increasing the intersection count with the pattern. If intersection circles remain, there are two disjoint innermost disks on the sphere, counting the two sides of a lone circle. Choose one containing at most one strand endpoint. Replace the subdisk it bounds in $E$ by this cap, displaced slightly. If the cap contained one endpoint, the old subdisk had at least one intersection by parity on their union sphere. The operation removes at least one circle. At the end $E$ lies outside the ball because its boundary does. Minimizing on that common outside region proves equality of the two wrapping numbers.

**Primality.** For $H\ne U$ let $T$ denote the companion torus. It is incompressible on the exterior side by nontriviality of $H$, and on the interior side in the knot exterior by wrapping. If $Q(H)$ is composite, take a decomposing sphere meeting $T$ in the fewest circles. Any circle inessential on $T$ yields an innermost disk on $T$ whose interior misses the sphere. The two caps on the sphere have even puncture counts by parity, so one has none. Together with the torus disk it bounds a ball disjoint from the knot. The rest of the decomposing sphere is on the knot side, so pushing the cap across this ball reduces the intersection count. Thus all circles are essential on $T$. If any remain, an innermost disk on the sphere with at most one puncture contradicts either exterior incompressibility or $r\ge2$. The sphere must be inside the solid torus, where it bounds a ball by irreducibility. This would give a local knot. Nontriviality and the bridge inequality follow from [Schubert's theorem as reproved by Schultens, Theorem 3](https://www.math.ucdavis.edu/~jcs/pubs/satelliteknots.pdf#page=9).

**Multiplicity.** This argument works for any fixed pattern of wrap at least two. Use a fixed hyperbolic knot $F$, for instance the figure-eight, as a temporary companion. In the exterior of $Q(F)$ the companion torus is a JSJ torus. Indeed both sides have incompressible boundary and the pattern exterior is irreducible by positive wrapping. It cannot be $T^2\times I$, since filling the inner end in that case exhibits $Q$ as a core of $V$ and gives wrapping one. Append $E(F)$ to a minimal JSJ decomposition of the pattern exterior. The added torus is essential and nonparallel. Omitting it would leave an incompressible nonperipheral torus inside the combined piece and a hyperbolic piece on one side, preventing either an atoroidal or a Seifert piece. Here one uses the usual JSJ gluing criterion, as in [Budney, Proposition 4.17](https://arxiv.org/pdf/math/0506523#page=19). Equivalently, apply [Budney, Proposition 4.31](https://arxiv.org/pdf/math/0506523#page=27) to splicing the axis of the two-component link with $F$. The link is nonsplit and non-Hopf by wrapping, and the hyperbolic input rules out Seifert mergers.

Consequently the rooted companionship tree of $Q(F)$ has a distinguished leaf for $F$. Replace that leaf by an arbitrary nontrivial oriented knot $H$. The fixed sequence of splices on the path back to the root computes $Q(H)$. Indeed one has replaced precisely $E(F)$ by $E(H)$, matching the oriented meridian and preferred longitude. The identifications in the fixed complement are unchanged. In particular the inserted exterior uses the same peripheral markings as in the untwisted splice construction of [Budney, Definitions 4.3 and 4.8, Theorem 4.18](https://arxiv.org/pdf/math/0506523#page=15). An input orientation reversal specified by an edge convention is fixed throughout.

At each vertex on this path the other children are fixed nontrivial knots. Use the following two inverse bounds.

1. For a hyperbolic or cabling vertex, every nontrivial input gives exactly this root with these children and the input child, by [Budney, Proposition 4.17 and Theorem 4.18](https://arxiv.org/pdf/math/0506523#page=19). Its unoriented output determines the multiset of unoriented child knots. In [Definition 4.5 and Proposition 4.6](https://arxiv.org/pdf/math/0506523#page=16) the signs on each internal edge may flip together, so forgetting orientations here is valid. Cancel the fixed multiset. At most two orientations of one remaining child are possible.
2. At a key-chain vertex the operation is connected sum with fixed summands by [Budney, Corollary 4.19](https://arxiv.org/pdf/math/0506523#page=21). Choose either orientation of the output and cancel the fixed oriented prime factors. There are at most two possible oriented inputs. This argument includes composite inputs, where two key-chain vertices may merge.

Neither step produces the unknot, and these exhaust all vertices with children. If $h$ is the length in edges of the original path, $D=2^h$ suffices by backward induction. The argument does not require that the distinguished torus survive every substitution.

**Cost.** Cut the pattern on a minimizing meridian disk and fix a diagram of the resulting tangle. Run the $r$ cut ends along parallel copies of a long diagram of the companion. Each crossing costs $r^2$ crossings. Correct a writhe $w$ by $|w|$ curls before taking the parallel copies. This gives the sharper cost $a+r^2(c_{\rm diag}+|w|)$ with fixed $a$, proving the estimate.

**First global obstruction.** If there are finitely many oriented prime units and their largest bridge number is $B$ (zero for the empty set), every unit of the form $P(H)$ with $H\ne U$ satisfies $r b(H)\le B$. This follows by taking the prime factor $Q(H)$. In particular a prime unit of largest bridge number has no satellite of wrapping at least two that is a unit, even with arbitrary local factors or arbitrary algebraic winding. Thus a construction that assigns even one such satellite unit to every prime unit would make a nonempty finite set impossible.

## 2. Iterating any proper operation preserving units

Let $p(N)$ count nontrivial prime units of crossing number at most $N$, identifying reversals and mirrors in this section. Let $\log^* N$ be the number of natural logarithms needed to reach at most one.

**Theorem.** Suppose a nontrivial unit exists and a single fixed pattern $P$ with $r\ge2$ carries every nontrivial unit to a unit. Then for a constant $c_P>0$ and all sufficiently large $N$,
```math
              \log p(N)\ \ge\ c_P\,N\,(r^2)^{-\log^* N}.
```
The hypothesis can refer to oriented inputs. All choices of mirrors and reversals of units are again units.

**Proof.** Replace $P$ by $Q$ from §1, which also preserves units. The connected powers of one nontrivial unit are pairwise distinct, so applying $Q$ and its fiber and cost bounds gives $p(N)\gg N$. For positive integers $k,x$ with $p(x)>0$,
```math
 p\big(a+r^2(k+1)x\big)
       \ \ge\ (2D)^{-1}\binom{p(x)+k-1}{k}.                    \tag{1}
```
Indeed choose a multiset of $k$ prime types of cost at most $x$ and join their diagrams. At each addition choose the mirror sign minimizing the absolute new writhe. It stays at most $x$ since each individual writhe has absolute value at most $x$. The cost estimate in §1 applies. Different multisets produce different oriented companions by prime factorization, even after these mirror choices. One output type here has at most two unoriented types when mirrors are distinguished, giving the factor $2D$.

Put $L(N)=\log p(N)$ for sufficiently large $N$. First $L(N)\gg N^{3/4}$. To see this choose a fixed integer $k$ so large that $k>[2r^2(k+1)]^{3/4}$. Starting at a sufficiently large $N_0$, iterate $N_{j+1}=a+r^2(k+1)N_j$. By (1), $L(N_{j+1})\ge kL(N_j)-\log(2Dk!)$, so $L(N_j)\gg k^j$ if $L(N_0)>\log(2Dk!)/(k-1)$. Since $N_{j+1}\le 2r^2(k+1)N_j$, monotonicity gives the claim at intermediate integers.

Now take $x=\lceil(\log N)^2\rceil$ and $k=\lfloor(N-a)/(r^2 x)\rfloor-1$. Using $\binom{p+k-1}{k}\ge(p/k)^k$ in (1) gives
```math
 \frac{L(N)}{N}\ \ge\
 \frac{L(x)}{r^2 x}\left(1-O((\log N)^{-1/2})\right).
```
Indeed $kx/N=1/r^2+O(x/N)$, and $\log k/L(x)=O((\log N)^{-1/2})$. Iterate to a large fixed threshold $T$. The factors in parentheses have product bounded below uniformly. Above $T$ each next argument is at most the square root of the preceding one, so the errors sum geometrically when read backward, and each may be made less than $1/2$.

For the step count let $B_0$ be large, $B_{j+1}=\exp B_j$ and take $T=B_0^3$. For $N\le B_{j+1}^3$ the next argument is at most $9B_j^2+1\le B_j^3$. Hence at most $\log^* N+O(1)$ steps are used. The terminal argument lies in a fixed finite interval on which $L$ is positive by increasing $B_0$ if necessary. This proves the theorem. The estimate implies $\log p(N)\gg_\epsilon N^{1-\epsilon}$ for every $\epsilon>0$. It leaves open a positive exponential rate.

## 3. A test at every unknotted axis of wrap at least two

Let $P$ again have geometric wrap $r\ge2$ and let $m$ be its absolute algebraic winding. Let $K_s$ be $P(U)$ after $s\in\mathbb Z$ full twists around the meridian disk. Every knot with a disjoint unknotted axis of geometric wrap at least two has this description. Then:

* If $m\ge2$, at most **two** values of $s$ give units, unconditionally.
* If $m=0,1$ and **more than $\lfloor r/2\rfloor$** values give units, then all do. The annular skein of the zero-framed pattern equals that of a contractible circle for $m=0$, or of the core for $m=1$. In particular the prime-unit lower bound of §2 holds.

Thus finite prime-unit count constrains every unknotted axis of wrap at least two for every unit. For $m\le1$, at most $\lfloor r/2\rfloor-1$ other twist parameters can be units.

**Expansion.** Use $t=e^u$, $A=-e^{-u/4}$ and reduced zero-framed colored Jones polynomials $J_j$, where $J_1=1,\ J_2=V,\ J_j(U)=1$. Use the pattern framing inducing zero framing on $P(U)$, which remains zero when using a zero-framed companion since the change in linking of two curves is their winding product times the change in longitude framing. The solid-torus skein has basis $e_i$, with $e_0=1,\ e_1=z,\ e_{i+1}=ze_i-e_{i-1}$, where $z$ is the core. By smoothing a diagram with a minimizing meridian cut, the basis indices are at most $r$ and congruent to $r$ modulo two. Each state has at most $r$ essential circles, with parity given by its mod-two homology.

Let $I_r=\{r+1,r-1,\ldots\}\cap\mathbb Z_{>0}$, stopping at one or two. Multiplying the coefficient of $e_{j-1}$ by its unknot evaluation and dividing by the unknot bracket gives functions $c_j(u)$ regular at zero. The satellite and twist formulas are
```math
 V_{P(H)}(e^u)=\sum_{j\in I_r}c_j(u)J_j(H;e^u),\qquad
 V_{K_s}(e^u)=\sum_{j\in I_r}c_j(u)e^{s u\lambda_j},
 \qquad \lambda_j=(3m^2+1-j^2)/4.                           \tag{2}
```
For the first identity and the limits below see [Detection_1, the companion difference lemma](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/ab17fb76c90e6d98f90120aca6980a79e43abd7a/Detection_1/JVP_unity_extensions.tex#L110-L139) and the [solid-torus conventions of Detcherry–Kalfagianni–Yang, §2](https://users.math.msu.edu/users/kalfagia/paper2-2.pdf#page=5). For the second, [Gilmer–Masbaum–van Wamelen, §2, equations (1)–(2)](https://ems.press/content/serial-article-files/43004#page=4) give twist eigenvalues $(-1)^i A^{i(i+2)}$. The framing increases by $m^2$ per positive disk twist, the product of the windings of the pattern and its push-off. Dividing the eigenvalue for $i=j-1$ by $(-A^3)^{m^2}$ gives (2). Taking the opposite twist generator replaces $s$ by $-s$ and has no effect on the conclusions.

At $u=0$, crossing changes preserve the annular framed skein and a curl has factor one. A knot of winding $m$ is freely homotopic, hence related by isotopies and crossing changes, to a standard loop winding $m$ times. Its skein for $m\ge2$ is $(-1)^{m-1}(e_m-e_{m-2})$ at $A=-1$. For example, in the annulus a representative winding $m$ times has a self-crossing splitting off one turn. Resolving it gives the negative of the sum of the core times the $(m-1)$-turn loop and the $(m-2)$-turn loop, with the zero-turn loop equal to $-2$. The recursion gives the stated formula. As $e_{j-1}$ evaluates at $z=-2$ to $(-1)^{j-1}j$, the only nonzero limits are
```math
 c_{m+1}(0)=(m+1)/2,\qquad c_{m-1}(0)=-(m-1)/2.
```
For $m=0,1$ only $c_{m+1}(0)=1$ remains.

If $m\ge2$, the coefficient of $u^2$ in $V_{K_s}(e^u)$ is a polynomial of degree at most two in $s$, with quadratic coefficient
```math
 \tfrac12\sum_j c_j(0)\lambda_j^2
       =-m^2(m^2-1)/8.
```
A unit must be a root, giving the first claim.

If $m=0,1$ one of the $\lambda_j$ is zero, exactly at $j=m+1$. Subtract one in this term. At any small positive real $u$ the resulting function of real $s$ is a sum of at most $1+\lfloor r/2\rfloor$ exponentials with distinct real exponents. A nonzero sum of $d$ such terms has at most $d-1$ distinct real zeros. Divide by the lowest exponential and apply Rolle's theorem and induction to the derivative. Hence the stated number of unit values forces every coefficient of the difference to vanish at every small positive $u$, giving identities of rational functions. The unknot evaluations of the basis vectors are nonzero. Thus the annular skein is the contractible circle or the core as claimed.

For $m=0$ this gives $V_{P(H)}=1$ for every $H$, and §1 supplies a nontrivial prime unit by taking $H\ne U$. For $m=1$ it gives $V_{P(H)}=V_H$ for every $H$. We still need a nontrivial unit to start. All the $K_s$ are units, and [Baker–Motegi, Lemma 1.1](https://arxiv.org/pdf/2404.05308#page=2) gives unbounded crossing numbers because $r\ge2$. Now §2 applies in both cases.

For the boundary case $m=r=2$, the pattern of type $(2,1)$ yields the two unknots $T(2,1)$ and $T(2,-1)$ in adjacent twists. This checks the unconditional two-root threshold and why one cannot extend the small-winding rule to every axis.

## 4. Winding zero gives an exponential rate at bounded genus and bridge number

**Theorem.** Under the winding-zero threshold in §3 there exist constants $G,B_0,u_0$ and a fixed Alexander polynomial $\Delta$ such that the number $p_0(N)$ of prime units through $N$ crossings with Seifert genus at most $G$, bridge number at most $B_0$, unknotting number at most $u_0$ and Alexander polynomial $\Delta$ satisfies
```math
              \liminf_{N\to\infty}N^{-1}\log p_0(N)
                    \ \ge\ (\log 2)/r^2.
```
Here one may identify reversals and mirrors. If $P(U)=U$, take $\Delta=1$. In this last case the subclass of ribbon examples has rate at least $(\log 2)/(2r^2)$.

**Proof.** Use $Q$ of §1. Its winding is zero and $Q(H)$ is a prime unit for every nontrivial companion. Since $Q$ is null-homologous in the solid torus it bounds a fixed oriented surface there. Explicitly, take a spanning surface in the sphere for $Q(U)$ transverse to the complementary axis and tube together consecutive opposite intersection points along the axis until none remain. Shrink the axis neighborhood to put the surface in the solid torus. This supplies $G$. Its Seifert form is unchanged after satelliting by a zero-framed companion, since the change in pairwise linking number of curves in the torus is their winding product times the longitude framing change. Thus $\Delta=\Delta_{Q(U)}$. Also $Q$ is null-homotopic because $\pi_1(V)=\mathbb Z$. A generic homotopy to a trivial circle in a ball supplies finitely many crossing changes in the solid torus, giving $u_0$ independently of the companion.

A fixed pattern satisfies $b(Q(H))\le r b(H)+O_Q(1)$. Take a height presentation of $H$ with $b(H)$ maxima and use $r$ close parallel copies outside one monotone interval. Each sufficiently close push-off has the same critical points up to displacement. Correct the framing by arbitrary full turns along a small vertical subinterval with strands monotone in height. Insert the fixed pattern tangle on the rest of the interval, incurring a bounded additional number of maxima.

By [Ernst–Sumners' enumeration as recorded by Suzuki, p. 7](https://arxiv.org/pdf/1606.04677#page=7), there are $\gg 2^n$ two-bridge knots of crossing number $n$ even up to mirroring. They are prime by bridge additivity. Choose an oriented minimal diagram for each and retain a common writhe class of size $\gg 2^n/n$. For each unordered pair $A,B$ from that class, choose one ordering and take $H=A\#(-B)$, where $-B$ denotes the reverse mirror. Distinct unordered pairs yield distinct companions by prime decomposition, their bridge number is three and these diagrams have $2n$ crossings and writhe zero. Thus $Q(H)$ costs at most $a+2r^2 n$. The multiplicity bound loses a factor at most $2D$ including mirrors. Take $n=\lfloor(N-a)/(2r^2)\rfloor$ to get the stated rate.

If $P(U)=U$ it has no local summands, so $Q=P$. On the diagonal $A=B$, the standard ribbon double $A\#(-A)$ is ribbon concordant from the unknot. [Baker, Remark 6](https://arxiv.org/pdf/1409.7646#page=2) recalls preservation of ribbon concordance by satellite operators. Thus the corresponding outputs are ribbon, and counting diagonal pairs gives the second rate.

**Application to an unknotting crossing.** Suppose one crossing change takes $U$ to a nontrivial unit. The four boundary endpoints of the crossing comprise two consecutive incoming ends and two consecutive outgoing ends. Choose the twisting direction so that each side of the two-strand braid has one incoming and one outgoing end. The crossing circle then has winding zero, and changing the crossing is a full twist. Its geometric wrap is at most two and even. Wrap zero would let all twists occur away from the knot, impossible here. Hence $r=2$ and §3 applies at the two unit values, with $P(U)=U$ at the initial parameter. We obtain prime units with Alexander polynomial one at rate at least $(\log 2)/4$ and prime ribbon units at rate at least $(\log 2)/8$, all with uniform bounds on Seifert genus, bridge and unknotting number. The same implications follow from $J_3(H)=1$ for any $H\ne U$, using [trial 11's coherent-band corollary](../../Detection_5/jones-trial-11/band.md).

## 5. Tests on connected sums of companions

For $H\ne U$ and any knot $H_0$ consider $V_{P(H_0\#H^{\#n})}$, $n\ge0$. The reduced colors multiply under connected sum by cutting a colored knot to a scalar endomorphism of the irreducible color over the generic field, whose scalar is the reduced invariant. Consequently (2) gives a sum with bases $J_j(H)$ and coefficients $c_j J_j(H_0)$. The bases are positive for real $t$ close to one, since each is one at $t=1$. Include the constant $-1$ to test for a unit. In even wrap $j=1$ already gives a constant base. For an ordinary unit $H$ in odd wrap $j=2$ does too. Applying the exponential zero bound of §3 gives the following.

* More than $\lfloor r/2\rfloor+1$ distinct unit indices force units for all $n$. Replace this threshold by $\lfloor r/2\rfloor$ if $r$ is even or $V_H=1$.
* In that event §1 applied to the pairwise distinct nontrivial companions gives $\gg N$ distinct prime units through cost $N$. In addition, if $m\ge2$ then $J_{m+1}(H)=J_{m-1}(H)=1$. Group the bases that agree identically and specialize for small nonzero $u$ where distinct bases stay distinct. Every group sum must vanish, including the group of the constant term. At zero the only nonzero coefficient limits are $(m+1)/2,-(m-1)/2,-1$. These have no zero proper nonempty subsum. Thus all three are in the same group.

A uniform version controls chains of mixed powers. Fix any $d$ nontrivial knots $H_i$, and let $S\subseteq\mathbb N_0^d$ consist of the vectors $\mathbf n$ for which $P(H_0\#\#_i H_i^{\# n_i})$ is a unit. Write $l=\lfloor r/2\rfloor+2$. Then $S$ is the intersection of the nonnegative orthant with a union of at most
```math
                   l^l \left\lceil\exp((6l)^{3l}(d+1))\right\rceil^l
```
cosets of subgroups of $\mathbb Z^d$. A coordinatewise chain of more distinct solutions than this forces a whole nonconstant arithmetic ray of solutions and hence $\gg N$ prime units.

Indeed the equation is a zero sum of at most $l$ nonzero terms $a_j\chi_j(\mathbf n)$ over an algebraic closure of the rational function field in $A$, where each $\chi_j$ is a multiplicative character of $\mathbb Z^d$ by the color formula. Include the constant $-1$. Partition the terms into minimal nonempty zero subsums in at most $l^l$ ways. Divide each block by the negative of its last term. The ratios of the characters take values in a group of rank at most $d$, and we require a nondegenerate solution to a linear equation with right side one. [Evertse–Schlickewei–Schmidt, Theorem 1.1](https://arxiv.org/pdf/math/0409604#page=2) bounds the number of possible ratio tuples by the displayed ceiling per block, with the one-variable case immediate. Each tuple pulls back to a coset of a kernel, and intersecting over blocks gives a coset or the empty set. If two comparable distinct solutions share a coset, repeatedly adding their nonnegative difference stays in that coset. This proves the claim by §1 and the linear diagram cost along such a ray.

## What remains

The original implication from a single arbitrary nontrivial unit to infinitely many prime units remains open here. Proper satellites of connected powers see extra colors in (2). The one value $J_2(H)=1$ need not formally annihilate any of the other terms. Similarly the datum $V_{K_0}=1$ only fixes the sum of the annular coefficients and supplies no second twist parameter. An additional step producing a suitable axis or any proper pattern preserving units is required. The power and axis bounds and the growth results are conditional implications, with no asserted counterexample or proof of detection.
