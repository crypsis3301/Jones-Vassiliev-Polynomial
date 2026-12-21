# Jones–Vassiliev Polynomial

Twenty-four research drafts explore what the finite Jones–Vassiliev expansion (JVP) tells us about knots. They study which coefficient lists occur, how the coefficients vary across a knot shadow, what 4-moves can preserve, and how hard it is to compute Jones derivatives. The [detection drafts](Detection/README.md) give sharp finite-order tests for specific families, bound the number of unknot resolutions on every shadow, and relate the general conjecture to the growth of diagram counts.

| Draft | Manuscript | Verification programs |
| --- | --- | --- |
| [Branched covers and modular knot polynomials](01-applications/) | [PDF](01-applications/JVP_applications.pdf) · [TeX](01-applications/JVP_applications.tex) | [Braid and coefficient checks](01-applications/JVP_check.py) |
| [Sharp bounds on a shadow cube](02-shadow-bounds/) | [PDF](02-shadow-bounds/JVP_shadow_bounds.pdf) · [TeX](02-shadow-bounds/JVP_shadow_bounds.tex) | [Sieve](02-shadow-bounds/JVP_sieve.py) · [Descent](02-shadow-bounds/JVP_descent.py) · [Graph and braid tests](02-shadow-bounds/JVP_checks.py) |
| [Integral Jones jets in every 4-move class](03-four-moves/) | [PDF](03-four-moves/JVP_four_moves.pdf) · [TeX](03-four-moves/JVP_four_moves.tex) | [Three-braid and determinant checks](03-four-moves/JVP_four_check.py) |
| [Jones derivatives and Kirby Problem 1.90](04-kirby-1-90/) | [PDF](04-kirby-1-90/JVP_Kirby_190.pdf) · [TeX](04-kirby-1-90/JVP_Kirby_190.tex) | [Tensor, Pfaffian and graph checks](04-kirby-1-90/JVP_Kirby_check.py) |
| [Finite-order tests for Jones triviality and unknot detection](Detection/README.md#finite-order-tests-on-shadows) | [PDF](Detection/01-limits/JVP_limits.pdf) · [TeX](Detection/01-limits/JVP_limits.tex) | [Shadow and three-braid checks](Detection/01-limits/JVP_limit_check.py) |
| [Connected sums and finite-order Jones detection](Detection/README.md#connected-sums-and-cabling) | [PDF](Detection/02-connected-sums/JVP_sums.pdf) · [TeX](Detection/02-connected-sums/JVP_sums.tex) | [Positivity, cancellation and cable checks](Detection/02-connected-sums/JVP_sums_check.py) |
| [Unknot faces and the critical Jones series](Detection/README.md#unknot-faces-and-the-critical-jones-series) | [PDF](Detection/03-critical-series/JVP_critical.pdf) · [TeX](Detection/03-critical-series/JVP_critical.tex) | [Face and braid checks](Detection/03-critical-series/JVP_critical_check.py) |
| [A square-root exponent for counting unknot diagrams](Detection/README.md#counting-unknot-diagrams) | [PDF](Detection/04-shadow-count/Shadow_unknot_count.pdf) · [TeX](Detection/04-shadow-count/Shadow_unknot_count.tex) | [Plane tree checks](Detection/04-shadow-count/shadow_count_check.py) |
| [Counting Jones units and cancelling finite Jones orders](Detection/README.md#jones-growth-and-finite-orders) | [PDF](Detection/05-jones-growth/JVP_growth.pdf) · [TeX](Detection/05-jones-growth/JVP_growth.tex) | [Double twists and coefficient checks](Detection/05-jones-growth/JVP_growth_check.py) |
| [Bigon signs and logarithmic averages on knot shadows](Detection/README.md#bigon-signs-and-logarithmic-averages) | [PDF](Detection/06-log-average/JVP_log_average.pdf) · [TeX](Detection/06-log-average/JVP_log_average.tex) · [Reduced shadows](Detection/06-log-average/REDUCED.md) | [Map and bigon checks](Detection/06-log-average/JVP_log_average_check.py) |
| [Conditional limits on reduced knot shadows](Detection/README.md#conditional-limits-on-reduced-knot-shadows) | [PDF](Detection/07-reduced-sums/JVP_reduced_sums.pdf) · [TeX](Detection/07-reduced-sums/JVP_reduced_sums.tex) | [Crossing switches and conditional probabilities](Detection/07-reduced-sums/JVP_reduced_sums_check.py) |
| [Two switches from a descending diagram and the logarithmic limit](Detection/README.md#two-switches-and-the-logarithmic-limit) | [PDF](Detection/08-two-switches/JVP_two_switches.pdf) · [TeX](Detection/08-two-switches/JVP_two_switches.tex) | [Braid and cut identities](Detection/08-two-switches/JVP_two_switches_check.py) |
| [Geometric descent at cuts of arbitrary width in the shadow cube](Detection/README.md#geometric-descent-at-cuts-of-arbitrary-width) | [PDF](Detection/09-multiple-cuts/JVP_multiple_cuts.pdf) · [TeX](Detection/09-multiple-cuts/JVP_multiple_cuts.tex) | [Motion, rank and cut checks](Detection/09-multiple-cuts/JVP_multiple_cuts_check.py) |
| [Minimality and the monomial cut criterion](Detection/README.md#minimality-and-the-monomial-cut-criterion) | [PDF](Detection/10-minimality/JVP_minimality.pdf) · [TeX](Detection/10-minimality/JVP_minimality.tex) | [Laurent and bracket checks](Detection/10-minimality/JVP_minimality_check.py) |
| [Finite Jones data at a traversal cut](Detection/README.md#finite-jones-data-at-a-traversal-cut) | [PDF](Detection/11-terminal-tests/JVP_terminal.pdf) · [TeX](Detection/11-terminal-tests/JVP_terminal.tex) | [Matching and cut checks](Detection/11-terminal-tests/JVP_terminal_check.py) |
| [Switch compression and a sublinear Jones test](Detection/README.md#switch-compression-and-a-sublinear-jones-test) | [PDF](Detection/12-switch-compression/JVP_compression.pdf) · [TeX](Detection/12-switch-compression/JVP_compression.tex) | [Multiplicity and full twist checks](Detection/12-switch-compression/JVP_compression_check.py) |
| [Two kinds of twists and a width-one obstruction in Jones detection](Detection/README.md#internal-turns-and-terminal-twists) | [PDF](Detection/13-twists-and-cuts/JVP_twists_and_cuts.pdf) · [TeX](Detection/13-twists-and-cuts/JVP_twists_and_cuts.tex) | [JVP_width_one_check.py](Detection/13-twists-and-cuts/JVP_width_one_check.py) · [JVP_width_one_braids.cpp](Detection/13-twists-and-cuts/JVP_width_one_braids.cpp) |
| [Conditional unknot detection at growing Jones–Vassiliev orders](Detection/README.md#how-many-orders-suffice-for-random-connected-sums) | [Short PDF](Detection/14-asymptotics/JVP_asymptotics.pdf) · [Full PDF](Detection/14-asymptotics/JVP_asymptotics_full.pdf) · [TeX](Detection/14-asymptotics/JVP_asymptotics.tex) | [Two-switch checks from draft 08](Detection/08-two-switches/JVP_two_switches_check.py) |
| [Quadratic Jones data and the logarithmic unknot test](Detection/README.md#quadratic-data-and-the-logarithmic-rank-test) | [PDF](Detection/15-radius/JVP_radius.pdf) · [TeX](Detection/15-radius/JVP_radius.tex) | [JVP_radius_check.py](Detection/15-radius/JVP_radius_check.py) |
| [Planar cut spaces and the logarithmic rank test for the Jones polynomial](Detection/README.md#planar-cut-spaces-and-the-mirror-double) | [PDF](Detection/16-planar/JVP_planar.pdf) · [TeX](Detection/16-planar/JVP_planar.tex) | [JVP_planar_check.py](Detection/16-planar/JVP_planar_check.py) |
| [What the Jones identity forces on a mirror double](Detection/README.md#what-the-jones-identity-forces-on-a-mirror-double) | [PDF](Detection/17-mirror/JVP_mirror.pdf) · [TeX](Detection/17-mirror/JVP_mirror.tex) | [JVP_mirror_check.py](Detection/17-mirror/JVP_mirror_check.py) |
| [Simultaneous saddle maps and the seven-factor antisymmetrizer](Detection/README.md#simultaneous-saddle-maps-and-the-seven-factor-antisymmetrizer) | [PDF](Detection/18-antisymmetrizer/JVP_A7.pdf) · [TeX](Detection/18-antisymmetrizer/JVP_A7.tex) | [JVP_A7_check.py](Detection/18-antisymmetrizer/JVP_A7_check.py) |
| [Planar cut products and the two pairing ranks for the Jones unknot problem](Detection/README.md#planar-cut-products-and-the-two-pairing-ranks) | [PDF](Detection/19-pairings/JVP_pairings.pdf) · [TeX](Detection/19-pairings/JVP_pairings.tex) | [JVP_pairings_check.py](Detection/19-pairings/JVP_pairings_check.py) |
| [Monomial orders and the planar Jones rank bound](Detection/README.md#monomial-orders-and-the-planar-jones-rank-bound) | [PDF](Detection/20-orders/JVP_orders.pdf) · [TeX](Detection/20-orders/JVP_orders.tex) | [JVP_orders_check.py](Detection/20-orders/JVP_orders_check.py) |

**Status.** These are working manuscripts. The summaries below describe the claims and proofs in the drafts. The programs reproduce specified calculations. Independent review of the arguments and their priority remains welcome.

## The common expansion

Normalize the Jones polynomial of the unknot to one. Set $x^2=t$ and $p=x-x^{-1}$. The relation $x^2=px+1$ gives a free module with basis $1,x$ over $\mathbb Z[p]$. For a knot $K$ of crossing number $c(K)$ this gives

$$
V_K(t)=\sum_{r=0}^{3c(K)}u_r(K)t^{-\lfloor r/2\rfloor}(t-1)^r.
$$

Each $u_r$ is an integral finite-type invariant of order at most $r$. In the two-coordinate notation, $u_{2k}=a_{2k}$ and $u_{2k+1}=b_{2k+1}$. A **jet of order $N$** records the polynomial modulo $(t-1)^{N+1}$. It carries exactly the information in $u_0,\ldots,u_N$, since the change of coordinates is triangular with diagonal entries one.

On a shadow with fixed crossing sites, $u_r$ is a multilinear function of the crossing signs of degree at most $r$. For a set of $r$ crossings, the Fourier coefficient equals the alternating difference over those $r$ crossings divided by $2^r$. The second paper uses this description for $r=2,3$.

The algebra comes from Section 3 of A. Carmi and E. Cohen, [*On trivial Jones–Vassiliev polynomials*](https://arxiv.org/abs/2606.22410). None of these drafts uses Proposition 5.12(G). The Reidemeister III step there changes the marked smoothing pattern, so the required antiparallel nugatory condition needs separate justification. Whether the Jones polynomial detects the unknot remains open in this project.

## 1. Branched covers and modular knot polynomials

**First homology.** Fix a knot $K$ and $n\ge 2$. Among knots $K'$ that agree with $K$ on all rational finite-type invariants through order $n$, a finite abelian group $G$ occurs as $H_1(\Sigma_2(K'),\mathbb Z)$ exactly when

$$
|G|\equiv \pm\det(K)\pmod{2^{n+2}}.
$$

Here $\Sigma_2(K')$ is the double cover of the three-sphere branched over $K'$. The same criterion applies when only the first $n$ JVP coefficients are fixed. The construction also permits a prescribed nonsingular symmetric linking pairing on $G$. For example, at order three relative to the unknot, group order 17 fails the criterion and 33 passes it. This gives a counterexample and a replacement for [Stoimenow’s Question 5.4](https://arxiv.org/abs/math/9909050). One consequence is that a rational-valued finite-type invariant determined solely by this homology group is constant.

**Finite lists.** Write $h=t-1$, $E=(t^2+t+1)(t^2+1)$, $T=t+t^3-t^4$ and $\Lambda=\mathbb Z[t^{\pm1}]$. The attainable jets through order $N\ge2$ are the reductions of

$$
(1+h^2E\Lambda)\ \cup\ (T+h^2E\Lambda)
$$

modulo $h^{N+1}$. The draft gives a version with prescribed finite-type data. It also exhibits a Laurent polynomial whose every finite jet is attainable although no knot realizes the full polynomial.

**Modular examples.** For every $m>1$ with prime factors in $\lbrace 2,3,5\rbrace$, four-braid closures give $V_K\ne1$ over the integers and $V_K\equiv1\pmod m$ coefficientwise. This includes the modulus six singled out by [Pagel](https://doi.org/10.5802/crmath.106). The first nonzero JVP coefficient after the constant term can occur at any prescribed order $q\ge7$, or $q\ge3$ if $5\nmid m$. All finite-type invariants of lower order agree with those of the unknot. A separate construction bounds the minimum crossing number for these modular examples by $O((\log m)^{1.441})$.

## 2. Sharp bounds on a shadow cube

Choose each crossing of an $n$-crossing knot shadow independently and uniformly, with $n\ge3$. A reduced shadow has no nugatory crossings. A monogon-free shadow excludes only arcs that return to their starting crossing without meeting another crossing.

- On a reduced shadow, $(a_2,b_3)$ takes at least $n$ distinct values. This gives at least $n$ Jones polynomials and knot types, or at least $\lfloor n/2\rfloor+1$ classes after identifying mirrors. Odd two-strand braid shadows attain both bounds.
- Put $B_n=\frac12(1+2^{-(n-2)}\binom{n-2}{\lfloor(n-2)/2\rfloor})$. The largest possible unknot probability is $B_n$ on reduced shadows and $\max(B_n,9/16)$ on monogon-free shadows. The two answers first differ at **43 crossings**. Thus the twist bound proposed in [Ducharme and Peters, Conjecture 5.6](https://arxiv.org/abs/1912.06286v2) holds for reduced shadows and fails for their larger class.
- The same maxima hold for the probability of the most frequent Jones polynomial and the most frequent pair $(a_2,b_3)$. For $a_2$ alone, the monogon-free maximum is $\max(B_n,19/32)$. A graph concentration theorem gives the reduced bound and characterizes equality.
- On any shadow, a fixed nontrivial knot, even grouped with its mirror, occurs with probability strictly below $1/2$. This addresses Conjecture 3.24 of the same preprint. The proof uses finite enumeration in binary ranks four and six. The preceding sharp bounds have proofs independent of that enumeration.

## 3. Integral Jones jets in every 4-move class

A 4-move inserts or deletes four consecutive half-twists. Nakanishi’s 1979 conjecture asks whether every knot can be unknotted by 4-moves and isotopy.

For any knots $K,J$ and fixed $N$, the draft constructs $K_N$ by taking the connected sum of $K$ with finitely many closed three-braid knots. The resulting knot satisfies

$$
K_N\sim_4 K,\qquad V_{K_N}(t)\equiv V_J(t)\pmod{(t-1)^{N+1}}.
$$

The proof combines [Przytycki’s result on three-braids](https://arxiv.org/abs/1512.09162) with an integral generation argument using braid commutators and a 2-adic determinant. Every 4-move class therefore realizes every attainable finite JVP list. Any 4-move invariant determined by a fixed initial list is constant. More generally, any 4-move invariant that factors through the JVP into a Hausdorff space and is continuous at the unknot in the coefficientwise topology is constant.

For $N\ge2$, after $u_1=\cdots=u_N=0$, the possible next coefficients in each class are exactly $6\mathbb Z$. Choosing $u_{N+1}=6$ forces $\det(K_N)\ge2^{N+2}-1$ and $c(K_N)\ge N+3$ for the resulting representative $K_N$. The representative can change with $N$. Nakanishi’s full conjecture remains open.

## 4. Jones derivatives and Kirby Problem 1.90

[Kirby’s problem list](https://aimath.org/~farmer/tmp/kirbyproblems.pdf) records questions of Przytycka and Przytycki about Taylor coefficients at points where polynomial evaluation is easy. The draft gives two different answers.

- **At $t=-1$**, a rotated version of the two-term module and a planar matching computation give all coefficients through fixed order $j$ in $O_j(N^3+N^j)$ field operations and polynomial bit time. Here $N=1+n+\ell$ for $n$ crossings and $\ell$ link components. The method handles singular Pfaffian matrices. This addresses part (1).
- **At a primitive cube root of unity**, exact computation of every fixed positive-order Jones derivative is #P-hard under polynomial-time Turing reductions, even on alternating knots. The proof recovers planar two-terminal reliability by interpolating a graph component count. The same hardness applies to both first partial derivatives of the HOMFLY polynomial at $(e^{-\pi i/6},-\sqrt 3)$ and the $a$-derivative of the framed Kauffman polynomial at $(i,\sqrt 3)$ in the conventions of Problem 1.90.

The hardness results imply that the universal algorithms in parts (2), (3a), (4a) and (4b) would yield **FP = #P**. Part (3b) is outside the scope of this draft.

## 5. Finite-order tests for Jones triviality and unknot detection

The [first detection draft](Detection/README.md#finite-order-tests-on-shadows) gives a **sharp order-four unknot test** for knot closures of three-braids with at most four blocks of generator powers. For independent fair resolutions of any shadow, the probability that the first $d$ positive-order coefficients vanish while $V_K\ne 1$ is $O(d^{-1/2})$, uniformly in the number of crossings. The draft also gives a Seifert graph obstruction and bounds how often the same coefficient list can occur in a family of coherent twists.

## 6. Connected sums and finite-order Jones detection

The [second detection draft](Detection/README.md#connected-sums-and-cabling) gives a **sharp order-eight unknot test** for arbitrary connected sums of torus knots, three-strand weaving knots, a specified family of four-block three-braid closures and their mirrors. A sum of 218 knots passes through order seven. The draft also gives an exact probability limit equivalent to the general detection question, a criterion for deterministic detection on connected sums, and a comparison of ordinary Jones polynomials of cables that tests colored Jones coefficients.

## 7. Unknot faces and the critical Jones series

The [third detection draft](Detection/README.md#unknot-faces-and-the-critical-jones-series) shows that counting unknot faces with maximal noninterlacing sets of free crossings captures only an exponentially small fraction of rooted unknot diagrams. It gives an equivalent criterion for detection using the average logarithm of the ratio of Jones-unit to unknot resolutions. Convergence of the critical series remains open.

## 8. A square-root exponent for counting unknot diagrams

The [shadow-counting draft](Detection/README.md#counting-unknot-diagrams) constructs at least $2^{\lceil\sqrt n\rceil}$ distinct unknot resolutions on every knot shadow with $n$ crossings. Starting from one resolution, one can switch any collection of whole crossing blocks independently. The quadratic Jones symbol also characterizes which sets of crossings can vary individually on a face consisting entirely of unknots.

## 9. Counting Jones units and cancelling finite Jones orders

The [growth draft](Detection/README.md#jones-growth-and-finite-orders) shows that Jones unknot detection is equivalent to equality of the exponential growth constants for rooted unknot diagrams and rooted diagrams with $V=1$. Corollary 2.2 gives the equivalent critical series in Section 7 above. Diagrams passing the first $d$ tests retain the growth constant of all rooted diagrams whenever $d^2\log(d+1)=o(\log n)$, even though the full Jones test has a strictly smaller growth constant.

## 10. Bigon signs and logarithmic averages on knot shadows

The [logarithmic-average draft](Detection/README.md#bigon-signs-and-logarithmic-averages) reduces Jones unknot detection to a comparison of sign correlations at parallel bigons. On a coordinate face of asymptotically linear dimension, the error of testing each component separately decreases exponentially in the order. The [reduced-shadow supplement](Detection/06-log-average/REDUCED.md) gives a finite probability threshold that would certify detection and explains why the full limit remains open.

## 11. Conditional limits on reduced knot shadows

The [reduced-sums draft](Detection/README.md#conditional-limits-on-reduced-knot-shadows) gives a finite probability threshold for detecting the unknot on a fixed reduced shadow. For independent fair resolutions, a sufficiently large number of summands separates the two possible outcomes. Certifying detection still requires a lower bound on the conditional probability. The draft proves convergence to one when the probability of switching each crossing from a descending diagram decreases sufficiently fast.

## 12. Two switches from a descending diagram and the logarithmic limit

The [two-switch draft](Detection/README.md#two-switches-and-the-logarithmic-limit) gives a proof of Jones unknot detection through ascending number two, including nested and interlaced visits. It strengthens the preceding conditional limit to $mp_m^3\to0$ and gives a restriction on a smallest counterexample at any switch distance. For $p_m=1/\log(m+2)$, convergence to one on every fixed reduced shadow is still equivalent to full detection.

The [standalone asymptotics note](Detection/README.md#how-many-orders-suffice-for-random-connected-sums) gives a finite-order version under the full-support shadow distribution. With $p_m=m^{-1/2}$, the unconditional unknot probability decays as $\exp(-(\lambda+o(1))\sqrt m)$ for some $\lambda>0$, yet conditioning on the first $\lceil C\sqrt m\rceil$ JVP coefficients vanishing makes it tend to one for sufficiently large fixed $C$.

## 13. Geometric descent at cuts of arbitrary width in the shadow cube

The [multiple-cut draft](Detection/README.md#geometric-descent-at-cuts-of-arbitrary-width) asks when part of a diagram can be replaced using fewer switches from descending. Theorem 1.1 gives a sufficient test at any cut with switched intervals on both sides and at least one spanning the cut. If a single braid and a common choice of twists make every auxiliary closure pass the full Jones test, the diagram cannot realize the fewest switches among all counterexamples. At width two the draft gives a finite search for such a simplification and an example showing why the two endpoint values alone are insufficient.

## 14. Minimality and the monomial cut criterion

The [minimality note](Detection/README.md#minimality-and-the-monomial-cut-criterion) explains why forcing one successful cut for a smallest counterexample would prove Jones unknot detection. Theorem 3.1 gives reduced diagrams realizing any even ascending number $r\ge4$ with cuts of every width from $1$ to $r-2$. At every cut the normalized factors can agree with one to any prescribed finite order at both $1$ and $-1$, yet every braid fails the exact monomial test. The knots have nonconstant Jones polynomials.

## 15. Finite Jones data at a traversal cut

The [terminal tests draft](Detection/README.md#finite-jones-data-at-a-traversal-cut) recovers every completion from a finite list of knots using fewer switches. The input order is bounded independently of the length of the proposed motion. If the original Jones polynomial is one, these smaller polynomials generate the unit ideal. The draft also constructs reduced unknot diagrams on which every choice of root and direction minimizing the switch count fails the monomial test at the only eligible gap.

## 16. Switch compression and a sublinear Jones test

The [compression draft](Detection/README.md#switch-compression-and-a-sublinear-jones-test) proves that $O_r(n^{3/4})$ JVP coefficients decide whether $V=1$ on diagrams with $n$ crossings and at most $r$ switches from descending, for fixed $r$. The same order on finitely many smaller test knots determines the Jones values of any specified motion at a cut. Finding a motion that makes all the required closures trivial remains open.

## 17. Two kinds of twists and a width-one obstruction in Jones detection

The [twists and cuts draft](Detection/README.md#internal-turns-and-terminal-twists) bounds the number of internal turn vectors realizing a prescribed finite JVP list. Twisting at a crossing disk gives a different conclusion. A single crossing change from the unknot to a nontrivial knot with $V=1$ would produce infinitely many distinct prime counterexamples of the same genus. The draft also gives an exact width-one identity and explains why its polynomial data need a common geometric realization.

## 18. Conditional unknot detection at growing Jones–Vassiliev orders

The [standalone note](Detection/14-asymptotics/JVP_asymptotics.pdf) separates the topology of connected sums from the error of testing finitely many coefficients. For any sequence of orders tending to infinity, one can choose switching probabilities so that unknots become rare while the conditional probability of an unknot given vanishing through those orders tends to one. The [full version](Detection/14-asymptotics/JVP_asymptotics_full.pdf) includes the geometric proof for two switches.

For the fixed schedule $p_m=1/\log(m+2)$ and $d_m=\lceil K_0 m p_m\rceil$, Theorem 5.1 makes a positive limit superior of the conditional probability equivalent to Jones unknot detection. Proving that bound remains open. [Proof outline and rates](Detection/README.md#how-many-orders-suffice-for-random-connected-sums).

## 19. Quadratic Jones data and the logarithmic unknot test

The [radius-two draft](Detection/README.md#quadratic-data-and-the-logarithmic-rank-test) uses the second JVP coefficient on diagrams obtained by switching at most two crossings. These values recover a signed interlacement graph and the dimension of reduced Khovanov homology over the field of two elements. They determine whether the original diagram is an unknot. Values through one switch fail even on the same labelled shadow.

[Theorem 4.2](Detection/15-radius/JVP_radius.pdf) reformulates the logarithmic limit as a probability bound for the homology dimension. The bound remains open. An abstract binary example satisfies the quadratic symbol and checkerboard projection identities but violates the rank conclusion. Its graph cannot come from a classical knot shadow.

## 20. Planar cut spaces and the logarithmic rank test for the Jones polynomial

[Draft 16 in Detection](Detection/README.md#planar-cut-spaces-and-the-mirror-double) uses the cut spaces of a plane Tait graph and its dual to compute the total reduced Khovanov dimension with a single differential between homologies of alternating graph minors. A local replacement keeps the knot type and increases the crossing count by a factor of at most 2.5.

The [mirror-double criterion](Detection/16-planar/JVP_planar.pdf) reduces detection to one bidegree. For the sum of a knot and its mirror, a central Jones coefficient of one would have to force reduced Khovanov dimension one in bidegree $(0,0)$. This implication remains open. A wheel calculation shows why perfect matchings at individual vanishing coefficients do not suffice.

## 21. What the Jones identity forces on a mirror double

[Draft 17 in Detection](Detection/README.md#what-the-jones-identity-forces-on-a-mirror-double) studies the central reduced Khovanov dimension of the connected sum of a knot and its mirror. When the knot has Jones polynomial one, this dimension is either one or at least seven. The gap uses Floer homology results from preprints by Nahm and Wang. An upper bound of six would therefore prove Jones unknot detection.

The [draft](Detection/17-mirror/JVP_mirror.pdf) also derives an exact balance between even and odd Bar–Natan torsion generators at every length cutoff. A formal change to the maps of a planar unknot diagram preserves these balances while allowing arbitrarily large central dimension. The genuine saddle maps exclude that change. The upper bound remains open.

## 22. Simultaneous saddle maps and the seven-factor antisymmetrizer

[Draft 18 in Detection](Detection/README.md#simultaneous-saddle-maps-and-the-seven-factor-antisymmetrizer) asks when the sum of all permutations of seven tensor factors is null-homotopic. Theorem 4.4 shows that whenever a homotopy exists, one can choose it to commute with the transferred Bar–Natan differential and respect independent permutations of the inputs and outputs.

[Corollary 4.5](Detection/18-antisymmetrizer/JVP_A7.pdf) reduces the test to two bilinear pairings on one copy of the planar complex. At least one pairing must have rank at most two. Proving this bound for every knot with Jones polynomial one would establish unknot detection. The bound remains open.

## 23. Planar cut products and the two pairing ranks for the Jones unknot problem

[Draft 19 in Detection](Detection/README.md#planar-cut-products-and-the-two-pairing-ranks) encodes all negative saddle maps and the image of the Bar–Natan differential using two polynomials built from the primal and dual cut spaces. [Theorem 5.2](Detection/19-pairings/JVP_pairings.pdf#page=13) bounds the smaller pairing rank by counting intervals compatible with the full Jones polynomial.

The choice of monomial order matters. On a family of reduced unknot diagrams, six fixed orders together admit exponentially many intervals even though both ranks vanish. Changing the order in one local degree certifies rank zero throughout the family. The universal bound of two remains open.

## 24. Monomial orders and the planar Jones rank bound

[Draft 20 in Detection](Detection/README.md#monomial-orders-and-the-planar-jones-rank-bound) shows how far the interval bound $U$ in Draft 19 can exceed the smaller pairing rank. [Theorem 1.1](Detection/20-orders/JVP_orders.pdf#page=2) constructs a reduced twelve-crossing unknot diagram whose connected sum of $N$ copies has $U\ge N$ for every multiplicative row order, while the smaller rank is zero.

Already at 36 crossings, no such order gives $U\le 2$ on this fixed presentation. The obstruction also applies to [scores that add across planar sectors](Detection/20-orders/JVP_orders.pdf#page=12). Whether arbitrary total orders can always give the bound remains open.

## Reproducing the computations

Run the following from the repository root with Python 3.11 or 3.12. The programs in `02-shadow-bounds/` use NumPy. The connected-sum and multiple-cut checks use SymPy. The final braid search needs a C++17 compiler. Keep assertions enabled in all twenty-five Python scripts and the C++ program. No knot tables or external data files are needed.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install numpy sympy

python 01-applications/JVP_check.py --full
python 02-shadow-bounds/JVP_sieve.py
python 02-shadow-bounds/JVP_descent.py
python 02-shadow-bounds/JVP_checks.py
python 03-four-moves/JVP_four_check.py
python 04-kirby-1-90/JVP_Kirby_check.py
python Detection/01-limits/JVP_limit_check.py
python Detection/02-connected-sums/JVP_sums_check.py
python Detection/03-critical-series/JVP_critical_check.py
python Detection/04-shadow-count/shadow_count_check.py
python Detection/05-jones-growth/JVP_growth_check.py
python Detection/06-log-average/JVP_log_average_check.py
python Detection/07-reduced-sums/JVP_reduced_sums_check.py
python Detection/08-two-switches/JVP_two_switches_check.py
python Detection/09-multiple-cuts/JVP_multiple_cuts_check.py
python Detection/10-minimality/JVP_minimality_check.py
python Detection/11-terminal-tests/JVP_terminal_check.py
python Detection/12-switch-compression/JVP_compression_check.py
python Detection/13-twists-and-cuts/JVP_width_one_check.py
python Detection/15-radius/JVP_radius_check.py --shell
python Detection/16-planar/JVP_planar_check.py
python Detection/17-mirror/JVP_mirror_check.py
python Detection/18-antisymmetrizer/JVP_A7_check.py --full
python Detection/19-pairings/JVP_pairings_check.py
python Detection/20-orders/JVP_orders_check.py --full
g++ -O3 -std=c++17 Detection/13-twists-and-cuts/JVP_width_one_braids.cpp -o /tmp/jvp_width_one_braids
/tmp/jvp_width_one_braids
```

The first six programs were tested with Python 3.12 and NumPy 2.3.5. The detection scripts were tested with Python 3.12 and the four-braid search with GCC 14.2. The connected-sum and multiple-cut checks were tested with SymPy 1.14.0.

| Draft | What the programs check |
| --- | --- |
| Applications | The full run compares the trace formula with a direct Temperley–Lieb computation for moduli 6, 5 and 30. The first nonzero pairs $(q,u_q)$ are $(3,144)$, $(4,-960)$ and $(7,23040)$, respectively. |
| Shadows | The sieve and descent programs share an enumeration and use different geometric certificates. Either verifies the finite part of the half-probability argument. The optional third program tests 1,899,616 graphs and 358 braid words. |
| 4-moves | Two independent Jones calculations, initial commutators, and odd determinants of the logarithmic coordinate matrices through order 15. |
| Kirby 1.90 | Tensor expansions, signed Pfaffian minors, spanning-tree parity and interpolation over the fields of orders 97, 193 and 241. The script checks identities on small examples. |
| Finite-order tests | Seifert graph formulas on 115,978 resolutions and order-four detection on 24,832 three-braid exponent vectors. |
| Connected sums | Symbolic positivity on three families, the 218-summand cancellation through order seven, the cable identity and interpolation matrices. |
| Critical series | Jones polynomials and braid reductions on 4,160 resolutions, including a 12-crossing unknot isolated by the quadratic coefficient. |
| Unknot counts | Contour and leaf removal calculations on all 23,713 rooted plane trees with one to ten edges. |
| Jones growth | Double-twist formulas on 225 parameter pairs, leading terms through order 12 and a common shadow for 31,609 targets. |
| Bigon signs | Rooted shadow counts through six crossings, all 256 resolutions of a marked braid and commutator examples through 1,194 crossings. |
| Reduced sums | 154,336 single switches, 83,176 sets of switches on disjoint visit intervals, and the conditional probabilities for all 65,536 ordered pairs on one eight-crossing shadow. |
| Two switches | Exact Laurent polynomial comparisons for 760 braid presentations, 58 cases from the final list and 600 cuts of rooted three-braid diagrams. |
| Multiple cuts | Two reduced braid shadows, recovery of a braid motion from eight Jones polynomials, 2,186 word identities and projection ranks through five live intervals. |
| Minimality | Leading terms at $1$ and $-1$, eight independent bracket closures, 672 normalized factors and 992 eligible gaps in the switch words. |
| Terminal tests | All 624 planar matchings through width six, 573 choices of a block to open, and ten three-braid diagrams. |
| Switch compression | A multiplicity inequality on 19,682 polynomials and full twists on two to six strands. |
| Twists and cuts | Internal turns on 800 diagrams, signed determinant checks, three gluing identities and 220,925,210 tests of marked four-braid data through 15 letters. |
| Quadratic Jones data | Two 13-crossing diagrams, 152 small resolutions, isolated unknot diagrams and the abstract 14-coordinate cube. The full run checks 1,490,944 directed squares. |
| Planar cut spaces | The normalized wheel on 13 edges, integral determinant identities, and filtration pages for closed two-braids through 11 crossings. |
| Mirror double | Torsion identities on 120 examples, three-braid formulas, a 7,413-generator planar complex and weighted permutation traces. |
| Seven-factor antisymmetrizer | Pairing ranks, permutation sums, formal changes of maps and marked filtrations. The full run includes a 16-crossing unknot with 1,465,737 generators. |
| Planar cut products | Pairing ranks, interval bounds, the effect of changing monomial order and a signed determinant test that excludes the abstract binary example from plane graphs. |
| Monomial orders | The twelve-crossing diagram, ten rows, 46 columns and interval reservations for $1\le N\le 100$. The full run also tests the geometric order on one to four networks. |

## Rebuilding the papers

Each TeX source contains its bibliography. To rebuild the default PDFs for all twenty-four manuscripts with [Tectonic](https://tectonic-typesetting.github.io/), run the following from the repository root.

```bash
for paper in 0*/*.tex Detection/*/*.tex
do
    tectonic "$paper"
done
```

The [asymptotics source](Detection/14-asymptotics/JVP_asymptotics.tex) produces the seven-page version by default. To build the fourteen-page version with the geometric appendix, run the following from the repository root.

~~~bash
cd Detection/14-asymptotics
sed 's/^\\geometricprooffalse$/\\geometricprooftrue/' JVP_asymptotics.tex > JVP_asymptotics_full.tex
tectonic JVP_asymptotics_full.tex
~~~
