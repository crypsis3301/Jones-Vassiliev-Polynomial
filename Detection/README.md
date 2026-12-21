# Jones–Vassiliev coefficients and unknot detection

How many coefficients of the Jones–Vassiliev polynomial (JVP) suffice to recognize the unknot? The first two drafts give **sharp cutoffs of four and eight** for specific knot families. The third studies the critical series for Jones unknot detection. Its two companions give a lower bound on the number of unknot resolutions on every shadow and compare the growth rates of diagrams passing finite and full Jones tests. The sixth draft relates the logarithmic average to a comparison of crossing signs at a bigon. The seventh studies how the sampling law affects conditional limits on reduced shadows. The eighth treats two switches from a descending diagram and gives a geometric restriction at arbitrary switch distance. The ninth extends the geometric reduction to cuts spanned by any number of switched intervals. The tenth explains the role of minimality and gives examples where every cut fails despite agreement to arbitrarily high finite order. Drafts 11 and 12 bound the data needed at a cut and give a sublinear order bound at fixed switch count. Draft 13 separates internal turns from terminal twists and tests geometric realizability at width one. Draft 14 brings the asymptotic results together and identifies the topological input for each bound.

Draft 15 reconstructs the reduced Khovanov dimension from quadratic data on the shadow cube and gives a rank criterion for the logarithmic limit. Draft 16 uses complementary planar cut spaces to reduce the computation to a single differential and identifies a test in one bidegree of a mirror double. Draft 17 proves a rank gap for the mirror double and derives constraints on its Bar–Natan torsion. Draft 18 reduces the seven-factor homotopy test to two pairings on a single planar complex. Draft 19 uses complementary cut spaces and the full Jones polynomial to bound the smaller pairing rank. Draft 20 shows that the gap between this bound and the actual rank can grow without limit even after optimizing over multiplicative monomial orders. The general Jones unknot conjecture remains open.

| Draft | Manuscript | Verification |
| --- | --- | --- |
| [Finite-order tests for Jones triviality and unknot detection](#finite-order-tests-on-shadows) | [PDF](01-limits/JVP_limits.pdf) · [TeX](01-limits/JVP_limits.tex) | [JVP_limit_check.py](01-limits/JVP_limit_check.py) |
| [Connected sums and finite-order Jones detection](#connected-sums-and-cabling) | [PDF](02-connected-sums/JVP_sums.pdf) · [TeX](02-connected-sums/JVP_sums.tex) | [JVP_sums_check.py](02-connected-sums/JVP_sums_check.py) |
| [Unknot faces and the critical Jones series](#unknot-faces-and-the-critical-jones-series) | [PDF](03-critical-series/JVP_critical.pdf) · [TeX](03-critical-series/JVP_critical.tex) | [JVP_critical_check.py](03-critical-series/JVP_critical_check.py) |
| [A square-root exponent for counting unknot diagrams](#counting-unknot-diagrams) | [PDF](04-shadow-count/Shadow_unknot_count.pdf) · [TeX](04-shadow-count/Shadow_unknot_count.tex) | [shadow_count_check.py](04-shadow-count/shadow_count_check.py) |
| [Counting Jones units and cancelling finite Jones orders](#jones-growth-and-finite-orders) | [PDF](05-jones-growth/JVP_growth.pdf) · [TeX](05-jones-growth/JVP_growth.tex) | [JVP_growth_check.py](05-jones-growth/JVP_growth_check.py) |
| [Bigon signs and logarithmic averages on knot shadows](#bigon-signs-and-logarithmic-averages) | [PDF](06-log-average/JVP_log_average.pdf) · [TeX](06-log-average/JVP_log_average.tex) · [Reduced shadows](06-log-average/REDUCED.md) | [JVP_log_average_check.py](06-log-average/JVP_log_average_check.py) |
| [Conditional limits on reduced knot shadows](#conditional-limits-on-reduced-knot-shadows) | [PDF](07-reduced-sums/JVP_reduced_sums.pdf) · [TeX](07-reduced-sums/JVP_reduced_sums.tex) | [JVP_reduced_sums_check.py](07-reduced-sums/JVP_reduced_sums_check.py) |
| [Two switches from a descending diagram and the logarithmic limit](#two-switches-and-the-logarithmic-limit) | [PDF](08-two-switches/JVP_two_switches.pdf) · [TeX](08-two-switches/JVP_two_switches.tex) | [JVP_two_switches_check.py](08-two-switches/JVP_two_switches_check.py) |
| [Geometric descent at cuts of arbitrary width in the shadow cube](#geometric-descent-at-cuts-of-arbitrary-width) | [PDF](09-multiple-cuts/JVP_multiple_cuts.pdf) · [TeX](09-multiple-cuts/JVP_multiple_cuts.tex) | [JVP_multiple_cuts_check.py](09-multiple-cuts/JVP_multiple_cuts_check.py) |
| [Minimality and the monomial cut criterion](#minimality-and-the-monomial-cut-criterion) | [PDF](10-minimality/JVP_minimality.pdf) · [TeX](10-minimality/JVP_minimality.tex) | [JVP_minimality_check.py](10-minimality/JVP_minimality_check.py) |
| [Finite Jones data at a traversal cut](#finite-jones-data-at-a-traversal-cut) | [PDF](11-terminal-tests/JVP_terminal.pdf) · [TeX](11-terminal-tests/JVP_terminal.tex) | [JVP_terminal_check.py](11-terminal-tests/JVP_terminal_check.py) |
| [Switch compression and a sublinear Jones test](#switch-compression-and-a-sublinear-jones-test) | [PDF](12-switch-compression/JVP_compression.pdf) · [TeX](12-switch-compression/JVP_compression.tex) | [JVP_compression_check.py](12-switch-compression/JVP_compression_check.py) |
| [Two kinds of twists and a width-one obstruction in Jones detection](#internal-turns-and-terminal-twists) | [PDF](13-twists-and-cuts/JVP_twists_and_cuts.pdf) · [TeX](13-twists-and-cuts/JVP_twists_and_cuts.tex) | [JVP_width_one_check.py](13-twists-and-cuts/JVP_width_one_check.py) · [JVP_width_one_braids.cpp](13-twists-and-cuts/JVP_width_one_braids.cpp) |
| [Conditional unknot detection at growing Jones–Vassiliev orders](#how-many-orders-suffice-for-random-connected-sums) | [Short PDF](14-asymptotics/JVP_asymptotics.pdf) · [Full PDF](14-asymptotics/JVP_asymptotics_full.pdf) · [TeX](14-asymptotics/JVP_asymptotics.tex) | [Two-switch checks from draft 08](08-two-switches/JVP_two_switches_check.py) |
| [Quadratic Jones data and the logarithmic unknot test](#quadratic-data-and-the-logarithmic-rank-test) | [PDF](15-radius/JVP_radius.pdf) · [TeX](15-radius/JVP_radius.tex) | [JVP_radius_check.py](15-radius/JVP_radius_check.py) |
| [Planar cut spaces and the logarithmic rank test for the Jones polynomial](#planar-cut-spaces-and-the-mirror-double) | [PDF](16-planar/JVP_planar.pdf) · [TeX](16-planar/JVP_planar.tex) | [JVP_planar_check.py](16-planar/JVP_planar_check.py) |
| [What the Jones identity forces on a mirror double](#what-the-jones-identity-forces-on-a-mirror-double) | [PDF](17-mirror/JVP_mirror.pdf) · [TeX](17-mirror/JVP_mirror.tex) | [JVP_mirror_check.py](17-mirror/JVP_mirror_check.py) |
| [Simultaneous saddle maps and the seven-factor antisymmetrizer](#simultaneous-saddle-maps-and-the-seven-factor-antisymmetrizer) | [PDF](18-antisymmetrizer/JVP_A7.pdf) · [TeX](18-antisymmetrizer/JVP_A7.tex) | [JVP_A7_check.py](18-antisymmetrizer/JVP_A7_check.py) |
| [Planar cut products and the two pairing ranks for the Jones unknot problem](#planar-cut-products-and-the-two-pairing-ranks) | [PDF](19-pairings/JVP_pairings.pdf) · [TeX](19-pairings/JVP_pairings.tex) | [JVP_pairings_check.py](19-pairings/JVP_pairings_check.py) |
| [Monomial orders and the planar Jones rank bound](#monomial-orders-and-the-planar-jones-rank-bound) | [PDF](20-orders/JVP_orders.pdf) · [TeX](20-orders/JVP_orders.tex) | [JVP_orders_check.py](20-orders/JVP_orders_check.py) |

Write $U$ for the unknot and $Z_d(K)$ for the condition $u_1(K)=\cdots=u_d(K)=0$ in the [finite expansion](../README.md#the-common-expansion). Equivalently, $V_K(t)$ agrees with 1 modulo $(t-1)^{d+1}$. Vanishing at every order means **Jones triviality**, $V_K=1$. The open question is whether this forces $K=U$.

For the main asymptotic results, see the [uniform approximation on all shadows](#finite-order-tests-on-shadows), the [growth criterion for detection](#jones-growth-and-finite-orders) and the [finite-order conditional limit for random sums](#how-many-orders-suffice-for-random-connected-sums).

## Finite-order tests on shadows

**A sharp order-four test (Theorem 7.1).** Suppose the closure of the three-braid $\sigma_1^m\sigma_2^a\sigma_1^n\sigma_2^b$ is a knot $K$. The four exponents can be arbitrary integers. Then

$$
K=U \quad\Longleftrightarrow\quad u_2(K)=u_3(K)=u_4(K)=0.
$$

The exponents $(5,-3,-2,2)$ give $u_2=u_3=0$ and $u_4=12$. Thus order three can miss a nontrivial knot in this family. Without a bound on the number of blocks, no fixed order suffices even for closed three-braids.

**Uniform approximation (Theorem 1.1).** Resolve the crossings of a knot shadow $S$ independently and uniformly. For the resulting knot $K$, the probability of passing the finite test while failing the full Jones test satisfies

$$
\sup_S \Pr_S\bigl(Z_d(K),\,V_K\ne 1\bigr)=O(d^{-1/2}).
$$

The number of crossings is unrestricted. On a shadow of positive diagram genus $g$, the probability that $u_2$ takes any one prescribed value is $O(g^{-1/2})$. Here $g$ is the genus of the surface from Seifert’s algorithm.

**Two geometric consequences.**

- **Seifert graphs (Theorem 4.1).** For $g\ge 1$, Jones triviality requires a nonempty bridgeless set of edges whose absolute signed crossing sum is at most its cycle rank. Testing through order $(4g+1)2^{6g-3}+2g$ decides whether $V_K=1$.
- **Coherent twists (Theorem 6.1).** Choose $r$ crossings whose chords are pairwise noninterlacing. Replace each with a coherently oriented two-strand braid of odd signed exponent. At most $(r+1)!$ exponent vectors give any prescribed JVP list through order $r+1$, independently of the exterior diagram.

## Connected sums and cabling

**A sharp order-eight test (Theorem 4.1).** Put $L_j(K)=[h^j]\log V_K(e^h)$. The additive invariant

$$
\mathcal D(K)=-3L_2(K)-L_4(K)-L_8(K)
$$

is positive on every nontrivial connected sum drawn from the following families and their mirrors, with any number of repetitions. Here $A=\sigma_1$ and $B=\sigma_2$.

- Torus knots.
- Three-strand weaving knots given by closing $(AB^{-1})^n$ for $n\ge 2$ with $3\nmid n$.
- Closures of $A^{1+4k}B^{1-4k}A^{-2k}B^{2k}$ for nonzero integers $k$.

The draft gives a connected sum of **218 knots** with $u_1=\cdots=u_7=0$ and $u_8=-193812$. No test using only the first seven coefficients can distinguish this sum from the unknot.

**The critical probability bound (Theorem 2.1).** Attach the shadow of a closed two-strand braid with $2\ell+1$ crossings to a fixed shadow $S$ by connected sum. Let $Y_\ell$ be the random resolution of the combined shadow and $X$ the random resolution of $S$, using independent fair signs. For every sequence $d_\ell\to\infty$,

$$
\lim_{\ell\to\infty}\sqrt{\ell}\,\Pr\bigl(Y_\ell\ne U,\,Z_{d_\ell}(Y_\ell)\bigr)
=\frac{2}{\sqrt{\pi}}\Pr\bigl(X\ne U,\,V_X=1\bigr).
$$

A single counterexample would give a positive limit on its shadow. Proving that the probability on the left is $o(\ell^{-1/2})$ for every fixed $S$ would settle the conjecture.

**From probability to a deterministic test (Theorem 3.1).** For a finite family containing the unknot, detection through order $d$ on all connected sums is equivalent to finding a linear combination of $L_2,\ldots,L_d$ that is strictly positive on every nontrivial generator. The draft gives an equivalent criterion using the probability of the unknot conditional on passing the finite test.

**Cabling (Theorem 5.1 and Corollary 5.2).** Comparing cabling before and after connected sum gives a sum of squares. With any $\lfloor R/2\rfloor$ distinct windings of at least two, the ordinary JVP lists of two auxiliary knots through order $2R$ agree exactly when every reduced colored Jones polynomial of the original knot agrees with 1 through order $R$. If the Alexander polynomial is nontrivial, a Seifert surface of genus $G$ gives a test using $G$ windings and ordinary order $4G$.

## Unknot faces and the critical Jones series

Let $A_n$ count rooted unknot diagrams with $n$ crossings, $B_n$ count rooted diagrams with $V=1$, and $\alpha$ be the exponential growth constant of $A_n$. The critical question is whether $\sum_{n\ge 0} B_n \alpha^{-n}$ converges. This remains open.

**Counting faces loses an exponential factor (Theorem 2.1).** On a fixed shadow, leave a maximal set of pairwise noninterlacing crossings free and fix the other signs. Count the union of all such faces consisting entirely of unknots. Summed over rooted shadows, this count grows at a strictly smaller exponential rate than $A_n$. The proof exhibits a 12-crossing unknot diagram where every single crossing switch changes the quadratic Jones coefficient.

**An equivalent average (Proposition 3.1).** Sample a rooted unknot diagram uniformly and forget its crossing choices to obtain a shadow $S$. Write $\mathcal U(S)$ for its unknot resolutions and $\mathcal J(S)$ for its resolutions with $V=1$. Jones detection is equivalent to the following condition.

$$
\liminf_{n\to\infty}\frac{1}{n}\mathbb E\left[\log\frac{|\mathcal J(S)|}{|\mathcal U(S)|}\right]=0.
$$

The [shadow-counting companion](04-shadow-count/Shadow_unknot_count.pdf) characterizes the free crossings used in the face count. [Corollary 2.2 of the growth companion](05-jones-growth/JVP_growth.pdf) gives the critical series criterion cited in the opening section.

## Counting unknot diagrams

**A bound on every shadow (Theorem 1.1).** On any knot shadow with $n>0$ crossings, choose a maximal set of pairwise noninterlacing chords. The draft constructs an unknot resolution and partitions the crossings into at least $\lceil\sqrt n\rceil$ nonempty blocks. Switching any collection of whole blocks preserves the unknot. The chosen chords each form a singleton block. Counting sign choices before quotienting by symmetries gives

$$
|\mathcal U(S)|\ge 2^{\lceil\sqrt n\rceil}.
$$

**Which crossings can vary independently?** Corollary 5.1 says that some coordinate face with free set $F$ consists entirely of unknots exactly when the chords of $F$ are pairwise noninterlacing. The quadratic Jones symbol detects this condition. The result concerns the existence of such a face. A constant $u_2$ on a particular face does not certify that face.

## Jones growth and finite orders

**The critical series (Theorem 2.1 and Corollary 2.2).** Let $\beta$ be the exponential growth constant of $B_n$ and $\tau$ that of all rooted knot diagrams. Then $\alpha\le\beta<\tau$, and

$$
\text{Jones detects the unknot}
\quad\Longleftrightarrow\quad \alpha=\beta
\quad\Longleftrightarrow\quad \sum_{n\ge 0}B_n\alpha^{-n}<\infty.
$$

Equivalently, the conditional probability $A_n/B_n$ must be at least $\exp(-o(n))$ along some unbounded sequence of sizes. Establishing this bound remains open.

**Cancelling finite orders (Corollary 4.1 and Theorem 5.1).** Fix an order $d\ge 2$ and a finite list of diagrams. One auxiliary shadow with $O(\sqrt m)$ crossings suffices for all connected sums of $m$ diagrams from the list. For each sum one can choose a resolution of that shadow whose addition makes the sum pass $Z_d$. More generally, if $d=d(n)\ge 2$ satisfies $d^2\log(d+1)=o(\log n)$, the number of rooted diagrams passing $Z_d$ still has growth constant $\tau$. Thus even these growing orders miss the exponential gap between $\beta$ and $\tau$.

## Bigon signs and logarithmic averages

**The sign comparison (Theorem 1.1).** On a parallel braid bigon, let $\varepsilon_i,\varepsilon_j$ be the writhe signs. Jones unknot detection is equivalent to the inequality

$$
\mathbb E_{\mathcal J(S)}[\varepsilon_i\varepsilon_j]
\le \mathbb E_{\mathcal U(S)}[\varepsilon_i\varepsilon_j]
$$

on every such marked braid shadow. The mixed difference of $u_2$ at that pair is $-3$. The inequality remains open.

**Growing orders (Theorem 3.1 and Corollaries 3.2–3.3).** Freeze all components except those occupying uninterrupted intervals of the rooted Gauss word. The log ratio per crossing on this face has a limiting rate that vanishes exactly when detection holds. Testing each free component separately approximates the rate with exponentially decreasing error. On the original shadow a bounded statistic of pair correlations also admits a uniform approximation.

The [reduced-shadow supplement](06-log-average/REDUCED.md) excludes nugatory crossings and gives the corresponding estimates. For independent fair resolutions of a fixed shadow the conditional probability of an unknot given a Jones unit is $(u/j)^m$. The supplement gives a finite threshold for certifying detection and a single growing-order test over all reduced diagrams up to a growing crossing bound.

## Conditional limits on reduced knot shadows

**Fair resolutions (Proposition 1.1).** Fix a reduced shadow with $n>0$ crossings. For one fair resolution $X$, set $u=\Pr(X=U)$ and $j=\Pr(V_X=1)$. Let $Y_m$ be the connected sum of $m$ independent resolutions. Then

$$
Q_m=\Pr(Y_m=U\mid V_{Y_m}=1)=(u/j)^m.
$$

Every crossing interlaces another, so each row of the quadratic symbol has a nonzero entry. An interlacing pair rules out at least one of its four sign choices for each fixed exterior. Hence at most $3\cdot 2^{n-2}$ resolutions have $V=1$. If detection fails, a counterexample and its mirror give two distinct sign vectors. It follows that

$$
Q_m=1\qquad\text{or}\qquad Q_m\le\exp\left(-\frac{8m}{3\cdot 2^n}\right).
$$

For $m\ge\lceil 3\cdot 2^n\log(2)/8\rceil$, the second alternative gives $Q_m\le 1/2$. **A separate proof that $Q_m>1/2$** would therefore certify detection on this shadow. Increasing $m$ alone leaves both alternatives possible. The draft sharpens the threshold using the interlacement components.

**Switches from a descending resolution (Theorems 3.1 and 4.1).** Switch each crossing independently with probability $p_m$. If $mp_m^2\to0$, then $Q_m\to1$. This also holds when each summand uses a fresh rooted reduced shadow sampled with weight proportional to $48^{-n}$. For this distribution and $p_m=m^{-3/4}$, the probability of the unknot conditional on passing $Z_d$ tends to zero when $d\ge2$ and $d^2\log(d+1)=o(\log m)$. The proof uses [the growth draft](05-jones-growth/JVP_growth.pdf). The fair choice $p_m=1/2$ lies outside the convergence regime.

**Linear order (Proposition 5.1).** Under the same shadow distribution, for $0<p_m\le1/2$ and $d\ge18m$, the ratio of the conditional probability using $Z_d$ to that using the full Jones test lies between $1/(1+(27/32)^m)$ and one.

## Two switches and the logarithmic limit

**Detection through two switches (Theorem 1.1).** Start from the descending resolution of a rooted shadow. Join two switched crossings when their first-to-second visit intervals overlap, including nested intervals. If every connected component has at most two crossings, $V=1$ forces the unknot. The proof uses the quadratic JVP symbol, a two-dimensional bracket calculation and a knot-group calculation for the surviving braid words.

**The improved limit (Corollary 1.2).** Let $h_3(S)$ count connected triples in the interval overlap graph on all crossings. For independent switches with probability $p_m<1$ on a fixed shadow of size $n$,

$$
1-Q_m\le \frac{m\,h_3(S)p_m^3}{(1-p_m)^n}.
$$

Thus $mp_m^3\to0$ suffices for convergence to one. At $p_m=1/\log(m+2)$ a single nontrivial Jones unit at any finite switch distance forces the limit to zero. Proving convergence to one for every fixed reduced shadow in that regime remains open.

**A cut at arbitrary switch distance (Proposition 6.1 and Theorem 6.2).** Consider a counterexample with the fewest switches across all based diagrams. If just one switched interval spans a cut and there are switched intervals entirely on each side, restoring the spanning crossing must change the Jones polynomial. The proof can change the shadow, so the minimum over all diagrams matters.

## How many orders suffice for random connected sums

**Draft 14.** [Seven-page note](14-asymptotics/JVP_asymptotics.pdf) · [Fourteen-page version with the two-switch proof](14-asymptotics/JVP_asymptotics_full.pdf) · [Standalone TeX](14-asymptotics/JVP_asymptotics.tex).

**Where topology enters (Proposition 1.1 and Lemma 2.1).** Both the knot type and the Jones polynomial are defined on the sample space of diagrams. An unknot always has polynomial one. A spanning disk cut along a summing sphere shows why the numerator of the conditional probability factors. Jones multiplicativity and normalization give the denominator. The geometric analysis through two switches bounds the probability of a nontrivial Jones unit in one summand by $\mathbb E[\binom{N}{3}]p_m^3$.

**The finite-order comparison (Theorem 3.1).** Independently sample a nonempty rooted reduced shadow for each summand, assigning each shadow of size $N$ weight proportional to $48^{-N}$. Starting from descending, switch each crossing independently with probability $p_m$. For $0<p_m<1$ every knot has positive probability. Write $Y_m$ for the sum, $M=mp_m$ and $Q_{m,d}=\Pr(Y_m=U\mid Z_d(Y_m))$. Here $Z_d$ tests the polynomial of the **whole sum**.

For $p_m\to0$, there is a constant $C$ depending only on the shadow distribution such that, for all sufficiently large $m$,

$$
\frac{1}{1+e^{CM}2^{-d}}\le\frac{Q_{m,d}}{Q_m}\le1.
$$

To see this, write $j=\Pr(V_X=1)$ for one summand and set $R=N$ when $V_X\ne1$, $R=0$ otherwise. The other factors can be dropped from the Jones product. By the breadth argument in [Proposition 5.1 of draft 07](07-reduced-sums/JVP_reduced_sums.pdf), passing $Z_d$ with a nonconstant polynomial requires $\sum_i R_i\ge d$. A nonconstant factor needs at least one switch, so

$$
\mathbb E[2^R]\le j+p_m\mathbb E[N2^N].
$$

The expectation on the right is finite by the exponential tail in draft 07. Also $j\ge\mathbb E[(1-p_m)^N]\to1$. Markov's inequality and independence bound the probability of passing $Z_d$ with $V\ne1$, divided by $j^m$, by $2^{-d}e^{CM}$ with $C=2\mathbb E[N2^N]$. The two conditional probabilities have the same numerator, which proves the comparison.

**An example with a rare unknot event (Corollary 4.1).** Take $p_m=m^{-1/2}$ and $d=\lceil (C+1)\sqrt m/\log 2\rceil$. By [Corollary 1.2 of draft 08](08-two-switches/JVP_two_switches.pdf), $1-Q_m=O(m^{-1/2})$. The comparison adds at most $e^{-\sqrt m}$ to this error. At the same time $\Pr(X=U)=1-\lambda p_m+O(p_m^2)$, where $\lambda>0$ is the expected number of single switches producing a nontrivial knot, as in draft 07. Thus

$$
\Pr(Y_m=U)=\exp\bigl(-(\lambda+o(1))\sqrt m\bigr),
\qquad 1-Q_{m,d}=O(m^{-1/2}).
$$

**Arbitrarily slow growth of the order (Corollary 4.1).** For any integer sequence $d_m\to\infty$, take $M_m=\min(\sqrt{d_m},m^{1/4})$ and $p_m=M_m/m$. Then $mp_m^2\le m^{-1/2}$ and $CM_m-d_m\log 2\to-\infty$. The one-switch argument alone gives $Q_{m,d_m}\to1$ while $\Pr(Y_m=U)\to0$. The two-switch proof allows $M_m=\min(\sqrt{d_m},\sqrt m)$. The sampling law changes with the chosen order.

**The logarithmic regime (Theorem 5.1).** For $p_m=1/\log(m+2)$ and $d_m=\lceil (C+1)mp_m/\log 2\rceil$, the ratio $Q_{m,d_m}/Q_m$ tends to one. If counterexamples exist, let $r$ be their minimum ascending number. [Theorem 3.1 of draft 07](07-reduced-sums/JVP_reduced_sums.pdf) and the two-switch theorem give $r\ge3$ and a constant $c_r>0$ such that

$$
\log Q_{m,d_m}\sim\log Q_m\sim-c_r\,\frac{m}{(\log(m+2))^r}.
$$

Thus a subexponential lower bound in **the number of summands** holds even if detection fails. Under this distribution, $\limsup_{m\to\infty} Q_{m,d_m}>0$ is equivalent to detection, and hence to $Q_{m,d_m}\to1$. Establishing a positive limit superior remains open. The [growth criterion](#jones-growth-and-finite-orders) in Theorem 6.1 uses the crossing number of a uniformly chosen rooted diagram. A subexponential lower bound along a subsequence in that parameter would suffice.

## Geometric descent at cuts of arbitrary width

**What Theorem 1.1 rules out.** Suppose there is a nontrivial knot with $V=1$. Choose a based diagram with the fewest switches from descending among all such knots and all their diagrams. Follow the traversal to a gap. Write $I$ for the switches already visited twice, $K$ for those visited once, and $J$ for those still unvisited. All three sets must be nonempty. The width is $q=|K|$.

Keep the part up to the gap, omit $J$ and complete the open intervals in reverse order of first visit. Choose a common pure braid $G$ before these completions. Using a plain or switched ending for each open interval gives $2^q$ auxiliary knots. Each uses at most $|I|+q$ switches. The draft forms normalized factors $P_D$ from mixed differences of their Jones polynomials. If the product of all factors is a nonzero monomial, one common set of full turns makes every auxiliary polynomial equal to one.

**Why this gives a descent.** A nontrivial adjusted closure would already be a smaller counterexample. If all are unknots, the spanning-disk argument in Lemma 4.1 identifies the upper tangle relative to its marked boundary. Reattaching the original lower part then gives the original knot with at most $q+|J|$ switches. Either outcome contradicts the choice of a minimum diagram.

**Two open intervals.** For $K=\{A,B\}$ the condition is equivalent to

$$
(P_{\varnothing},P_A,P_B,P_{AB})=(1,t^{2a},t^{2b},t^{2(a+b)})
$$

for some integers $a,b$. For example, $(1,t^4,t^{-2},t^2)$ passes. Choose $a=2$ and $b=-1$. Their turns contribute $t^{-4}$ and $t^2$ separately and $t^{-2}$ together, cancelling all three powers. Proposition 6.1 uses eight Jones polynomials to search for a simplifying braid at width two.

**What remains open.** A reduced 14-crossing example in Section 7 has $V_F=V_{F\setminus K}=1$ for $F=I\cup K\cup J$, yet a singleton factor is $1-t+t^{-3}$ on each side. Pure motions only multiply such a factor by a monomial. The example rules out inferring the test from those two values alone. A general proof would still need to force a successful reduction or handle diagrams with no eligible cut.

## Minimality and the monomial cut criterion

**What a global minimum gives (Proposition 2.1).** Assume the Jones polynomial detects the unknot for all knots of ascending number below $r$. On any diagram with $r$ switches, a monomial product at a cut is then equivalent to the upper tangle being obtainable from the plain cups by a pure framed braid, with the boundary markings fixed. This removes all switches in $I$. Consequently every diagram realizing its own knot’s ascending number $r$ fails the test under that hypothesis, regardless of its Jones polynomial.

**What would prove detection (Corollary 2.2).** A minimum counterexample automatically supplies detection below $r$. Proving that even one choice of minimum counterexample admits a successful cut would therefore settle the conjecture. This implication remains open.

**How far finite orders can go (Theorem 3.1).** Fix any order $d$ and any even $r\ge4$. There is a reduced diagram realizing ascending number $r$ where the entire face of the $r$ switches agrees with the unknot through order $d$ at both $t=1$ and $t=-1$. Every width from $1$ to $r-2$ occurs. Each eligible gap has a completion with this same agreement for every normalized factor and their product. No motion at any of these gaps gives an exact monomial. The examples have $V\ne1$. They rule out replacing the exact identity by a truncation depending only on ascending number in this test. The crossing-number bound on the JVP expansion still applies.

## Finite Jones data at a traversal cut

**One list covers all motions (Theorem 3.1).** At a cut with $q$ live switches, let $c$ count crossings of the upper tangle drawn in a marked disk. A finite list of reference motions depends only on $q$. On their terminal knots, JVP coefficients through order

$$
c+2q+\lfloor q/2\rfloor
$$

determine the Jones values for every specified motion, however long. The proof opens cycles in planar matchings and keeps track of every division by $1-t$.

**A necessary condition for an exact Jones unit.** If $V_F=1$, integer Laurent polynomial multiples of the reference values add up to one. In particular their determinants have greatest common divisor one. The positive three-braid for $T(3,5)$ realizes its ascending number and satisfies the ideal condition at its only eligible cut, yet its empty factor prevents success. Its Jones polynomial is nonconstant.

**Why all diagrams matter (Proposition 6.1).** Reduced diagrams of the unknot with $14+12k$ crossings have minimum switch count $r=4+2k$ over the roots and directions of that diagram. At the only eligible gap of a minimizing basing, the width is $r-2$ and both side knots have determinant three. No motion succeeds. Minimizing over every diagram of the unknot gives zero switches.

## Switch compression and a sublinear Jones test

**The first nonzero coefficient (Theorem 1.1).** For a fixed $r$, a diagram with $n$ crossings and at most $r$ switches satisfies

$$
V=1\quad\text{or}\quad \operatorname{ord}_{t=1}(V-1)\le C_r n^{3/4}.
$$

Both bounds refer to the same diagram. Cutting the projection along a tree describes its descending arcs by $O_r(\sqrt n)$ powers of simple loops. Full twist interpolation controls the coefficients after clearing denominators. A multiplicity estimate then bounds how long the Jones polynomial can agree with one. The constants depend on $r$.

**All motions at one cut (Theorem 6.2).** For fixed $r$, the same sublinear order on a bounded number of reference knots suffices to evaluate any specified motion. The input order bound gives no bound on how long a successful motion would have to be. The missing implication is still to force one eligible cut and one common successful motion from global minimality and the original Jones identity.

## Internal turns and terminal twists

**Internal turns (Theorem 3.1).** Freeze the diagram except for full turns between the two legs of each of $r\ge1$ posts. Put $d_r=\binom{2^r}{2}+r$. At most $(d_r-1)^r$ turn vectors realize a prescribed JVP list through order $d_r$, independently of the number of exterior crossings. On an integral line varying $s$ of the turns, the signed determinant alone allows at most $s$ parameters with $V=1$.

**Terminal twists (Theorem 4.1).** Suppose one crossing change takes the unknot to a nontrivial knot with $V=1$. Twisting the same crossing disk any nonzero number of times then gives a prime knot of the same positive genus with $V=1$. The positive twist counts give pairwise distinct knots. The existence of such an initial crossing change is open.

**The width-one obstruction (Sections 5–7).** The exact gluing equation can give one even when both side polynomials differ from one and both sets of test values generate the unit ideal. Each entry in the example is a knot polynomial. Realizing the specified pair by a single crossing change would give a counterexample. Linking forms exclude the two displayed knot representatives. At any eligible cut of width $q$, a Jones unit forces the sum of the two side matrix nullities to be at most $q$ over every field. At width one the two side determinants must be coprime.

## Quadratic data and the logarithmic rank test

**Radius two (Theorem 1.1).** Let $f(F)$ be the quadratic JVP coefficient after switching the crossings in $F$. The mixed differences for pairs recover the interlacement graph with the product of the writhe signs on each edge. From this information the draft builds the reduced Khovanov differential over the field of two elements. Its homology has dimension one exactly for the unknot. This uses values on neighboring diagrams. Two resolutions on the same reduced 13-crossing shadow agree at the center and every labelled single switch, but their homology dimensions are 1 and 49.

**The rank criterion (Theorem 4.2).** Use the [logarithmic sampling law and order](#how-many-orders-suffice-for-random-connected-sums) of draft 14. Let $H_m$ be the reduced Khovanov dimension of the connected sum. Jones unknot detection is equivalent to the following inequality holding for infinitely many $m$.

$$
\Pr\!\left(H_m\le e^{\sqrt m}\mid Z_{d_m}(Y_m)\right)\ge e^{-\sqrt m}.
$$

**Why planarity matters (Proposition 5.1).** An abstract binary cube satisfies the finite-type order bounds, the quadratic symbol identities and the checkerboard projection identity. It has a signing with state sum one and homology dimension 17. A seven-element minor rules out a classical shadow. The rank inequality for classical diagrams remains open.

**An obstruction on classical shadows (Theorem 6.1).** Even after changing roots and directions and moving by single switches that preserve Jones polynomial one, the largest unavoidable clique of interlaced switches among the summands has size asymptotic to $\log m/\log\log(m+2)$ in probability. This holds even conditional on the sum being an unknot. The moves in this result keep each shadow fixed.

## Planar cut spaces and the mirror double

**Theorem 3.3** computes the total reduced Khovanov dimension over the field of two elements. After a local diagram change, the negative Tait edges form a forest and the positive edges connect all vertices. The induced differential $\Delta$ on the homologies of the alternating minors gives

$$
h(K)=\tau(G)-2\operatorname{rank}\Delta,
$$

where $\tau(G)$ counts spanning trees of the modified graph. For a Jones unit, Proposition 4.1 expresses the tree count as the absolute determinant of an integer matrix built from cuts. The desired rank is then $(\tau(G)-1)/2$.

**The mirror double in Section 5** is the connected sum $D(K)$ of $K$ and its mirror. Write $\beta_{p,j}$ for the reduced Khovanov dimensions in cohomological degree $p$ and Jones degree $j$. Then

$$
[t^0]V_{D(K)}=\sum_j ([t^j]V_K)^2,\qquad
\beta_{0,0}(D(K))=\sum_{p,j}\beta_{p,j}(K)^2.
$$

The first quantity is one exactly when $V_K=1$. Proving that the second must then equal one would establish detection.

**Limits of the method.** Proposition 5.1 shows that both matching tests allow full cancellation at degrees 7 and 9 of the five-spoke wheel. Two classes survive at each degree. This knot has determinant one and a nonconstant Jones polynomial. Theorem 6.1 shows that on the original diagrams, any fixed number of pages in this filtration fails to give the required probabilistic bound, even if detection holds.

## What the Jones identity forces on a mirror double

Write $B(K)$ for the dimension of reduced Khovanov homology over the field of two elements in bidegree $(0,0)$ of the [mirror double](#planar-cut-spaces-and-the-mirror-double). Draft 17 asks whether $V_K=1$ forces $B(K)=1$.

**Central balance (Theorem 3.1).** Let $V_c(K)$ be the Euler polynomial obtained by retaining the free generator and the Bar–Natan bars of length greater than $c$. Let $N_b^+$ and $N_b^-$ count the double’s length-$b$ torsion generators in Jones degree zero and even and odd cohomological degrees, respectively. For $V_K=1$ the following holds at every cutoff.

$$
\sum_{b\le c}(N_b^- - N_b^+) = \frac{\lVert V_c(K)\rVert_2^2-1}{2} \ge 0.
$$

The squared norm sums the squares of the Laurent coefficients. The cutoff measures torsion length, independently of JVP order.

**Rank gap (Theorem 4.1).** Using preprints by [Nahm](https://arxiv.org/abs/2505.01914) and [Wang](https://arxiv.org/abs/2612.31249), the draft shows that a nontrivial knot with Jones polynomial one would have $B(K)\ge 7$. Thus an upper bound of six would suffice for detection. Proposition 5.1 gives an equivalent test using the sum of the permutation maps on seven tensor factors.

**Why the upper bound remains open (Theorem 7.2).** On a planar unknot diagram, a formal change to the differential preserves every proper coordinate face up to a separate isomorphism and allows every filtered Euler polynomial to remain one. Its formal mirror double has unbounded central dimension as the diagram grows. The modified maps violate a compatibility satisfied by the actual saddle maps, so this construction gives no knot counterexample.

## Simultaneous saddle maps and the seven-factor antisymmetrizer

Draft 18 studies the sum $\mathcal A_7$ of all permutation maps on seven tensor factors over the field of two elements. On the [planar complex](#planar-cut-spaces-and-the-mirror-double) the negative saddles give a differential $\Delta$. The Bar–Natan deformation gives a second differential $\delta$ that commutes with $\Delta$. Taking $\delta$-homology first and then $\Delta$-homology leaves one class for every knot. The challenge is to lift the resulting homotopy back to the original complex.

**Theorems 4.1 and 4.4.** The least exponent $a$ making $H^a\mathcal A_7$ null-homotopic over the Bar–Natan polynomial ring is the third-longest torsion length, padded by zero. A homotopy, when it exists, can respect both $\delta$ and independent permutations of the inputs and outputs.

**Corollary 4.5.** Restrict the pairing $y(\delta x)$ to two domains, where a star denotes the transpose.

$$
\begin{aligned}
P &\colon \ker(\Delta\delta)\times\ker(\Delta^*)\longrightarrow\mathbb F_2,\\
Q &\colon \ker(\Delta)\times\ker((\Delta\delta)^*)\longrightarrow\mathbb F_2.
\end{aligned}
$$

If $h(K)$ is the total reduced Khovanov dimension, then

$$
\min\{\operatorname{rank}P,\operatorname{rank}Q\}=\frac{h(K)-1}{2}.
$$

The open question is whether $V_K=1$ forces this minimum to be at most two. Theorem 5.2 gives a formal change of maps preserving the Euler polynomial and all proper faces up to separate isomorphisms while violating the bound. The modified maps do not come from the original planar saddles. Theorem 6.2 also gives genuine reduced unknot diagrams on which a homotopy must change a number of coordinates growing linearly with diagram size.

## Planar cut products and the two pairing ranks

[Draft 19](19-pairings/JVP_pairings.pdf) follows up on [Corollary 4.5 of Draft 18](#simultaneous-saddle-maps-and-the-seven-factor-antisymmetrizer). For each positive edge $e$ of the normalized Tait graph, let $v_e$ and $z_e$ be the primal and dual incidence forms over $\mathbb F_2$. Write $B$ for the set of positive edges. Theorem 2.1 and Corollary 2.3 use two polynomials

$$
F=\prod_{e\in B}(z_e+v_e),\qquad
J=\sum_{e\in B}z_ev_e\prod_{g\in B\setminus\{e\}}(z_g+v_g).
$$

Specializing paired coordinates in $F$ gives the spaces on which all negative saddles act by coordinate projection. The same specializations in $J$ give the image of the vertical differential $\delta$.

**[Theorem 5.2](19-pairings/JVP_pairings.pdf#page=13)** bounds the smaller pairing rank by the maximum number of Bar–Natan torsion intervals that fit the endpoint and step counts from these polynomials and satisfy the full Jones identity. For $V_K=1$ and free generator in Jones degree zero, the directed intervals form cycles. Opposite contributions can therefore cancel even when intervals remain. Proving an upper bound of two for every Jones unit would suffice for unknot detection.

**[Theorem 6.1](19-pairings/JVP_pairings.pdf#page=15)** exhibits a family of reduced unknot diagrams with both ranks zero. Even with the free degree fixed to zero, the combined bounds from six monomial orders admit exponentially many intervals. Swapping indices 0 and 1 in the comparison at degree five of each summand gives an upper bound of zero for the entire family.

**[Section 7](19-pairings/JVP_pairings.pdf#page=18)** computes ranks $(8,9)$ for an abstract binary example with Euler polynomial one. Its signed two-edge difference is $-8$, whereas a plane graph gives an integer square. This rules out the example as a knot counterexample. The general rank bound remains open.

## Monomial orders and the planar Jones rank bound

[Draft 20](20-orders/JVP_orders.pdf) examines the interval bound $U$ from [Theorem 5.2 of Draft 19](19-pairings/JVP_pairings.pdf#page=13). Let $D_N$ be the connected sum of $N$ copies of a particular reduced twelve-crossing unknot diagram, with the [signed checkerboard graph](20-orders/JVP_orders.pdf#page=5) fixed. **[Theorem 1.1](20-orders/JVP_orders.pdf#page=2)** gives

$$
U(D_N)\ge N,\qquad \min\{\operatorname{rank}P,\operatorname{rank}Q\}=0.
$$

The estimate survives minimizing over all multiplicative row orders separately in each bidegree, even with arbitrary orders on the transposed side and exact step counts. [Corollary 4.3](20-orders/JVP_orders.pdf#page=12) extends it to scores that add across the planar sectors with the stated tie breakers. Three copies already rule out a bound of two by these orders on this presentation.

**Why the intervals fit.** The optimization allows the candidate free degree $f=-N$. The resulting $N$ intervals of length one satisfy the full Jones identity

$$
t^{-N}+\sum_{k=1}^{N}(t^{1-k}-t^{-k})=1.
$$

With the unknot's actual free degree $f=0$ and exact step counts, the free class uses all available steps and no interval fits.

**Scope.** For arbitrary total orders on both sides, [Corollary 5.2](20-orders/JVP_orders.pdf#page=13) gives $U(D_N)\ge 2$ for $N\ge 2$. Whether such orders can always achieve $U\le 2$ remains open. On the separate family of planar networks from Draft 19, [Proposition 6.1](20-orders/JVP_orders.pdf#page=16) gives a geometric order with $U=0$ for every network count.

## Reproduce the results

Run these commands from the repository root with Python 3.10 or later and assertions enabled. The connected-sum and multiple-cut scripts need SymPy. The other seventeen Python scripts use the standard library. The final search needs a C++17 compiler with assertions enabled.

~~~bash
python3 Detection/01-limits/JVP_limit_check.py
python3 -m pip install sympy
python3 Detection/02-connected-sums/JVP_sums_check.py
python3 Detection/03-critical-series/JVP_critical_check.py
python3 Detection/04-shadow-count/shadow_count_check.py
python3 Detection/05-jones-growth/JVP_growth_check.py
python3 Detection/06-log-average/JVP_log_average_check.py
python3 Detection/07-reduced-sums/JVP_reduced_sums_check.py
python3 Detection/08-two-switches/JVP_two_switches_check.py
python3 Detection/09-multiple-cuts/JVP_multiple_cuts_check.py
python3 Detection/10-minimality/JVP_minimality_check.py
python3 Detection/11-terminal-tests/JVP_terminal_check.py
python3 Detection/12-switch-compression/JVP_compression_check.py
python3 Detection/13-twists-and-cuts/JVP_width_one_check.py
python3 Detection/15-radius/JVP_radius_check.py --shell
python3 Detection/16-planar/JVP_planar_check.py
python3 Detection/17-mirror/JVP_mirror_check.py
python3 Detection/18-antisymmetrizer/JVP_A7_check.py --full
python3 Detection/19-pairings/JVP_pairings_check.py
python3 Detection/20-orders/JVP_orders_check.py --full
g++ -O3 -std=c++17 Detection/13-twists-and-cuts/JVP_width_one_braids.cpp -o /tmp/jvp_width_one_braids
/tmp/jvp_width_one_braids
~~~

- The first script checks 115,978 braid and pretzel resolutions. It separately tests all 24,832 exponent vectors in $[-8,8]^4$ whose three-braid closures are knots. Of these, 516 pass order three and 452 pass order four.
- The second script checks the symbolic positivity formulas, the 218-summand cancellation, the cable identity and the interpolation matrices. It compares finite samples with direct Burau matrix products.
- The third script enumerates all 64 and 4,096 resolutions of two three-braid shadows. It reduces all 36 and 1,172 Jones-unit resolutions to unknots by braid moves. The faces in Theorem 2.1 cover 32 and 1,062 of them, respectively.
- The fourth script checks the combinatorial construction on all 23,713 rooted plane trees with one to ten edges, including 2,419,282 directed arcs and 4,106,063 single-leaf removals. The topological argument is in the draft.
- The fifth script checks 225 double-twist parameter pairs and leading terms through order 12. It verifies that one shadow realizes all 31,609 targets for $R=6$, tests 816 additional targets at larger radii and checks the direction estimates for orders 2 through 10.
- The sixth script checks the interval counts on rooted shadows through six crossings. On an eight-crossing braid it certifies 116 unknots and finds 118 quadratic zeros. It also checks the balanced commutator construction for up to 16 controls.
- The seventh script checks the crossing-switch formulas on 16,080 rooted three-braid words, counting roots and words with multiplicity. It also compares the full and order-two conditional probabilities for two summands on the shadow $11121122$ with switch probability $1/5$.
- The eighth script checks the transfer formula on 760 braid presentations, tests 58 cases from the final list and verifies the cut identity on 600 rooted examples with three to ten switches. It compares complete Laurent polynomials.
- The ninth script checks the six- and fourteen-crossing examples, recovers a braid from eight polynomials, verifies 2,186 word identities and computes ranks through five live intervals. It also checks the leading coefficients of the commutators in Section 8.
- The tenth script computes the first nonzero terms at $1$ and $-1$ for $j=3,5,7,9$. It independently checks all eight bracket closures for $j=3,5$, 672 normalized factors for $j=3$ and $2\le m\le 5$, and all 992 eligible gaps in the switch words for $2\le m\le32$.
- The eleventh script verifies 573 cycle openings on the 624 planar matchings of widths one through six. It checks $T(3,5)$ and the nine unknot diagrams with $0\le k\le8$ by the Kauffman bracket.
- The twelfth script checks the multiplicity inequality for 19,682 integer polynomials. On two to six strands it verifies the full twist relation, six signed powers and the braid taking one strand around the others.
- The thirteenth script checks 800 two-post diagrams, 16 single-crossing switches, both linking-form obstructions and three formal tuples of knot polynomials. The C++ search compares 220,925,210 marked four-braid tests through 15 letters with the three target pairs. No pair matched. This exclusion applies only to crossings marked in those braid words.
- Draft 15 checks 152 small resolutions, two 13-crossing diagrams and every basing of 101 examples in the isolated family. The full run with `--shell` verifies 1,490,944 directed squares, 121 unit signings up to mirror near the chosen path and the 33 units at distance three from mask 1589.
- Draft 16 compares the 495 generators of the normalized wheel calculation with the full 53,871-generator complex, checks determinant identities and tests the last nonzero differentials on two-braid diagrams.
- Draft 17 checks 120 formal bar decompositions, the three-braid formulas for $1\le k\le 24$, five small planar fans and the seven-factor permutation orbit. The full 7,413-generator calculation leaves one class in bidegree $(0,0)$.
- Draft 18 checks 875 choices of multiplicities and tensor exponents, solves the simultaneous homotopy equation on five models and verifies the two pairing ranks on normalized unknots and wheels. Omit `--full` to skip the 1,465,737-generator calculation.
- Draft 19 checks both ranks and the interval bounds on six planar examples and one abstract binary example. It verifies the degree-five change of order and the signed determinant calculations. Use `--details` to print the bounds in each bidegree or `--quick` to skip the binary tensor calculation.
- Draft 20 checks the plane graph, the two spanning trees, ten row tests, 46 column tests and the horizontal homology of both polynomial constructions. It verifies the interval reservations for $1\le N\le 100$ and tests the geometric order on one to four networks. Omit `--full` to skip the fourth network.

These drafts are working manuscripts. The computations check specific calculations. The proofs for unbounded parameters are in the papers. See the [repository instructions](../README.md#rebuilding-the-papers) for building the PDFs.
