# Jones–Vassiliev polynomial and unknot detection

**Research assessment of [revision 3bbde7a](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/3bbde7a8988a853daaf85730e807c51cf8d2f578) · 22 December 2026**

[Assessment and proofs (PDF)](JVP_detection.pdf) · [LaTeX source](JVP_detection.tex) · [Exact arithmetic verifier](JVP_rational_check.py)

## Seifert genus and the constant Jones coefficient

[Proofs (PDF)](JVP_Seifert_genus.pdf) · [TeX](JVP_Seifert_genus.tex) · [Exact checks](JVP_Seifert_check.py)

**Ordinary Seifert genus cannot replace canonical genus in the coefficient test.** Write $s(K)=\max\{\overline{\mathrm{sl}}(K),\overline{\mathrm{sl}}(\overline K)\}$ and let $g$ be Seifert genus. The positive band closure $a_{13}a_{25}a_{14}a_{36}a_{15}a_{26}a_{24}$ on six strands has $g=s=1$, $\Delta=1$ and $[t^0]V=1$, yet $V\ne1$. Proposition 1 gives prime five- and six-strand families of unbounded genus. Theorem 3 shows that **every integer** occurs as $[t^0]V$ at each fixed $g\ge1$ among strongly quasipositive knots with $s=2g-1$.

**What survives for the full Jones polynomial (Theorem 2).** For a five-braid knot with $V=1$, writhe $w$ and Levine–Tristram signature $\sigma$ at $e^{\pi i/3}$,

$$
|w|\le 3|\sigma|+4-2\big((|\sigma|/2)\bmod 2\big).
$$

For braid index at most five, $\sigma=0$ forces $s\le-1$ under Jones unity. This proves the proposed $s\le g-2$ for nontrivial Jones units of genus at most two in that braid range. It also gives Jones detection for strongly quasipositive knots and their mirrors with braid index at most five and genus at most three.

**One polynomial remains through genus three (Corollary 2.1).** A nontrivial Jones unit violating $s\le g-2$ with braid index at most five and $g\le3$ would have braid index five, genus three and, up to mirror, writhe eight. Its Alexander polynomial must be $1-z^2(z+4)$ for $z=t+t^{-1}-2$. Page 6 specifies all five HOMFLY columns. Realizability and the general implication from $V=1$ remain open here.

**Finite data (Theorem 4).** Given any order cutoff and finite set of roots of unity, prime strongly quasipositive genus-one examples have $\Delta=1$, $V\in1+t\mathbb Z[t]$, the unknot's finite-type invariants through that cutoff and value one at every prescribed root. The first nonzero Jones Taylor coefficient is computed explicitly. These examples all have $V\ne1$.

Run `python3 JVP_Seifert_check.py` with Python 3.10 or later, SymPy and assertions enabled. It checks the two braid families' recurrence certificates and initial values, the spectrum table and matrix identities, all five HOMFLY specializations, the interval calculation and sample iterated doubles.

## Detection by a single coefficient and by local braid replacements

[Proofs (PDF)](JVP_detection_bounds.pdf) · [TeX](JVP_detection_bounds.tex) · [Exact checks](JVP_local_check.py)

**One coefficient of the original knot, at arbitrary braid index (§1).** Write $s(K)$ for the larger maximal self-linking number of $K$ and its mirror, and $g_c(K)$ for canonical genus. If $s(K)\ge g_c(K)-1$, the constant Laurent coefficient $[t^0]V_K$ is one for the unknot and zero for every other member. This includes strongly quasipositive knots with $g_c\le2g$ and their mirrors, where $g$ is Seifert genus. The sharper bound uses the two lowest HOMFLY columns. For a nontrivial Jones unit with maximal Thurston–Bennequin number $T\ge0$, §2 gives $c(K)\ge3T+7$.

**Matched diagrams (§§3–4).** In a nonempty reduced matched model with positive row weights and arbitrary signed column weights, determinant one and vanishing second coefficient require binary incidence rank at least five and positive-column rank at least four. If the absolute weights have a common divisor greater than two, two fourth-order Jones jets rule out unity at every rank.

**A measurement for arbitrary diagrams (§§5–8).** For any labelled $n$-crossing diagram $D$, a fixed local replacement produces $T(D)$ with $O(n^4)$ crossings. The coefficients of $V_{T(D)}$ modulo five and $n$ recover the signed interlacement graph, hence the unknot status of $D$. This uses an additional knot. Simply testing $V_{T(D)}=1$ does not decide whether $D$ was unknotted. For the uniform replacement with an interlaced pair in $D$, the fourth and sixth coefficients vanish together at at most four integer parameters.

**A single switch layer (§9).** For $n\ge6$ and $2\le k\le n-2$, the labelled order-two Jones coefficients modulo five on all $k$-switches alone decide the unknot exactly for the following layers. For even $n$ require $5\nmid(n-2k)$. For odd $n$ require $n-2k\equiv\pm2\bmod 5$. In particular $k=\lfloor n/2\rfloor-1$ always works, with a universal list of $O(n\log n)$ masks. No central measurement is required.

Run `python3 JVP_local_check.py` in this directory with Python 3.10 or later and assertions enabled. It verifies the four local identities, six complete encodings and decodings, and finite checks of the matched formulas and excluded layers. The general proofs and homological step are in the note.

## Fourier correlation with unknot profiles

**Research drafts for review · 22 December 2026**  
[Fourier correlation with unknot profiles (PDF)](JVP_Fourier.pdf) · [TeX](JVP_Fourier.tex)  
[Positive state sums and Jones detection (PDF)](JVP_Fourier_central.pdf) · [TeX](JVP_Fourier_central.tex)

For a labelled diagram $D$ on $n$ crossings, switch a uniform set $S$ of $k=\lfloor(n-1)/2\rfloor$ crossings. Put $P_D(S)=[h^2]V_{D^S}(e^h)\bmod 5$, $\omega=e^{2\pi i/5}$ and $N=\binom nk$. For $t=1,2,3,4$ let

$$
\Gamma_t(D)=\max_{E\in\mathcal U_n}\left|\mathbb E_S\,\omega^{t(P_D(S)-P_E(S))}\right|.
$$

Here $E$ is a labelled unknot diagram chosen before $S$, on any shadow with $n$ labels.

**The unrestricted implication remains open.** Theorem 3.1 shows that $V_D=1\Rightarrow\max_t\Gamma_t(D)\ge\exp(-o(n))$ uniformly is equivalent to Jones unknot detection, using the connected-sum rank bound in [Agreement with unknot profiles](JVP_agreement.pdf). Even adding an arbitrary linear function of the mask to the exponent would leave that equivalence intact.

**Direct lower bound on the original layer (Theorems 1.1 and 4.2).** Let $R_D$ be the minimum rank over $\mathbb F_5$ of the interlacement adjacency matrix after freely choosing its diagonal. For every diagram, $n\ge20$, and every fixed nonzero character,

$$
\boxed{\Gamma_t(D)\ \ge\ C^{-1}\max\{N^{-1/2},5^{-R_D/2}\}}
$$

for an absolute constant $C$. Thus $R_D=o(n)$ suffices, including $o(n)$ twist boxes of arbitrary signs. The proof expresses every linear character of the spins $x_i=1-2\mathbf1_{i\in S}$ on this layer as a linear combination of unknot phases with bounded total coefficient modulus. These unknots have signed matrix rank at most four. For this restricted comparison class, sublinear $R_D$ is also necessary. Unknots themselves can have linear $R_D$.

**Where polynomial one helps (Theorem 6.1).** Retain components of the interlacement graph on which Jones detection is known. If $V_D=1$, only the remaining components need sublinear completion rank. The companion proves further detection criteria for matched diagrams using a positive average and the two lowest Laurent coefficients. For example, after reduction, positive row weights and binary rank at most two among the positive columns exclude every nonempty component. Separately, for matched diagrams with all nonisolated boxes of size at least $400\log n$, an explicit unknot on the same shadow gives correlation $5^{-\operatorname{rank}_{\mathbb F_5}B}(1+o(1))$ for the box incidence matrix $B$ (Corollary 8.1).

**Small rank of the difference (Sections 5 and 7–9).** If the signed matrix difference from some unknot admits a completion of rank $R=o(n)$, we obtain subexponential correlation with a sum of two unknot profiles on the original labels, or with a single unknot after adding at most $4R$ crossings to each diagram. A fixed pair can have rank four and exponentially small correlation. Section 9 gives a test for cancellation on the original pair.

**Two limitations (Theorems 10.1 and 11.1).**

- On one reduced labelled shadow with $n=6r+2$, there are $6^r$ unknots of writhe two. A list chosen from the polynomial, shadow and writhe needs $6^{r-o(r)}$ tests to cover them at subexponential correlation.
- Fix any finite set of roots of unity and any derivative order $J$. There are determinant-one knots matching the unknot through those Jones jets and on all finite-type invariants of degree at most $J$, with diagrams giving exponentially small correlation against **every** unknot profile for all sufficiently large sizes. The construction starts from a nontrivial four-braid closure with $V_K(4)\ne1$. It supplies no counterexample to the full polynomial implication.

**Verification** uses Python 3.10 or later from `Detection_1/` with the existing layer and writhe scripts present.

- [Linear character synthesis](JVP_Fourier_anchors.py) and [exact rank solver](JVP_Fourier_rank.py)
- [Local moves and fixed-pair cancellation](JVP_Fourier_lift.py) and [list lower bound](JVP_Fourier_list.py)
- [Four-braid jets](JVP_Fourier_jets.py) and [matched diagrams](JVP_Fourier_central.py)

```bash
python3 JVP_Fourier_anchors.py
python3 JVP_Fourier_rank.py
python3 JVP_Fourier_lift.py
python3 JVP_Fourier_list.py
python3 JVP_Fourier_jets.py
python3 JVP_Fourier_central.py
```

## Agreement with unknot profiles under connected sum

**Research drafts for review · 22 December 2026**  
[Agreement proofs (PDF)](JVP_agreement.pdf) · [TeX](JVP_agreement.tex) · [Rank and probability checks](JVP_agreement_check.py) · [Geometry checks](JVP_agreement_geometry.py) · [Integer certificate](JVP_agreement_floor.py)  
[Low Jones coefficients beyond total writhe (PDF)](JVP_writhe.pdf) · [TeX](JVP_writhe.tex) · [Bracket checks](JVP_writhe_check.py)

For a labelled $n$-crossing diagram, switch a uniform set $S$ of $k=\lfloor(n-1)/2\rfloor$ labels. Let $P_D(S)=[h^2]V_{D^S}(e^h)\bmod 5$. Write $G(D)$ for the maximum of $\Pr[P_D(S)=P_E(S)]$ over all labelled $n$-crossing unknot diagrams $E$. Choose one $E$ before drawing $S$.

**The strict three-quarter threshold (Theorem 1.1).** Proving $V_D=1\Rightarrow G(D)>3/4$ for all diagrams would settle Jones unknot detection. The two statements are equivalent even without any fixed margin above $3/4$. Section 3 gives a short independent proof using 355 connected summands and padding by curls. The unrestricted implication remains open.

**A stronger reduction (Theorems 1.2 and 11.1).** Fix any diagram of a nontrivial knot of determinant one. Replace each crossing by three parallel crossings of signs $(\varepsilon,-\varepsilon,\varepsilon)$, which cancel back to the original crossing. Let $D_m$ be the connected sum of $m$ copies with a bounded number of extra curls. Then

$$
G(D_m)-\frac15=\exp(-\Theta(m)).
$$

The upper bound holds uniformly over **all** labelled unknot diagrams of that size. The proof gives a linear rank bound on the signed interlacement difference using chord order and double branched covers. Before reduction modulo five, the probability of equality of the quadratic coefficients, hence also of equality of the full switched Jones polynomials, is $O(m^{-1/2})$ (Corollary 10.1). The estimates concern these connected-sum diagrams.

For $n\ge72$ even an arbitrary five-valued function on this layer agrees with some unknot profile on at least $1/5+1/(5\binom nk)$ of the masks. A strict improvement over $1/5$ alone is therefore automatic. A guarantee of $1/5+1/n$ for all Jones units at infinitely many sizes would already prove Jones detection, since a hypothetical counterexample would retain polynomial one under the construction.

**What writhe explains (companion Theorems 1.1 and 1.2).** On complete multipartite interlacement graphs, vanishing of the second and third Jones coefficients at $t=e^h$ detects the unknot. On triangle-free graphs satisfying the sign and weighted degree hypothesis in the companion, vanishing through degree four suffices. Both give $G(D)=1$ for Jones units in those classes. The earlier two-braid example follows from exponent sum. Section 4 of the companion shows that two resolutions of the same shadow can agree in total writhe, determinant and quadratic coefficient while the cubic coefficient proves one nontrivial and cancellation proves the other unknotted.

Run the following in this directory with Python 3.10 or later. The scripts use the standard library and the existing `JVP_layer_check.py` and `JVP_layer_twists.py` modules.

```sh
python3 JVP_agreement_check.py
python3 JVP_agreement_geometry.py
python3 JVP_agreement_floor.py
python3 JVP_writhe_check.py
```

## Single-layer unknot detection and the central Jones polynomial

**Research draft for review · 22 December 2026**  
[Proofs (PDF)](JVP_layer.pdf) · [TeX source](JVP_layer.tex) · [Layer checks](JVP_layer_check.py) · [Unknot examples](JVP_layer_fibers.py) · [Twist checks](JVP_layer_twists.py)

**What the center forces (Theorem 6.1).** Every hypothetical nontrivial knot with Jones polynomial one must satisfy at least two independent short linear relations in **every** presentation by odd twist boxes. The general implication $V_K=1\Rightarrow K=U$ remains open.

Take a template with $r$ crossings and replace them by boxes of signed lengths $2m_i+1$. Set $b_i=1$ for parallel traversal and $b_i=0$ otherwise. Let $A$ record which pairs of crossings interlace in the template, $H=A+\operatorname{diag}(b)$ and $\nu(H)$ be the larger of its positive and negative eigenvalue counts. Define

$$
\mathcal L=\{0\}\cup\prod_i\{b_i,b_i+2\},\qquad
\mathcal R_m=\operatorname{span}_{\mathbb R}\{d\in\mathcal L-\mathcal L: |d\cdot m|\le 6r\}.
$$

If $V_{D(m)}=1$, cancellation of equal powers in the Jones expansion gives

$$
V_{D(m+v)}=1\quad\text{for every } v\in\mathbb Z^r\cap\mathcal R_m^\perp,
\qquad \dim\mathcal R_m\ge\nu(H).
$$

**If either $\dim\mathcal R_m\le1$ or $\nu(H)\le1$, the Jones unit is the unknot.** This uses the twist presentation and no switched evaluations. Proposition 10.1 excludes an infinite family with determinant one and vanishing quadratic coefficient. For a fixed template with $\nu(H)\ge2$ and independent uniform integer twists in $[-L,L]$, the probability of a nontrivial knot with $V=1$ is $O_r(L^{-\nu(H)})$ (Corollary 8.2). Propagation gives no new evaluations when the relations span the full space, as happens with single-crossing boxes.

**Separation with switched evaluations (Theorems 1.1 and 4.1).** On a labelled $n$-crossing diagram, $n\ge5$, switch exactly $k=\lfloor(n-1)/2\rfloor$ crossings and record the coefficient of $h^2$ in $V_{D^S}(e^h)$ modulo five. Any nontrivial Jones unit would disagree with every labelled unknot diagram of that size on at least $1/16$ of this layer, and asymptotically at least $1/4-O(1/n)$. The limiting constant is sharp for recovering the signed interlacement matrix. A universal list of $O(n\log n)$ measurements suffices, or $O(n)$ for a given shadow. Decoding may take exponential time.

**A precise target for central detection (Section 5).** It would suffice to show that every diagram with $V=1$ agrees with *some* labelled unknot profile on more than $3/4+\epsilon$ of the layer, for a fixed $0<\epsilon<1/4$ and all sufficiently large sizes. Padding by curls shows this assertion is equivalent to Jones unknot detection.

**Recovery and decision (Sections 11–15).** Even with fixed shadow, writhe and central polynomial one, unknots can have exponentially many different profiles up to relabelling. On another family no subexponential list of predictors using these inputs can guarantee agreement above $1/5$ by any fixed margin. These examples leave open the possibility of deciding membership in the set of unknot profiles. If a nontrivial Jones unit $K$ exists, distinguishing its diagrams from unknots with success at least $2/3$ requires $\Omega_K(n)$ nonadaptive residue queries, even with unrestricted switch sizes, when only $n$ and the central polynomial are given.

Run all three scripts from this directory with Python 3.10 or later and the standard library.

```sh
python3 JVP_layer_check.py
python3 JVP_layer_fibers.py
python3 JVP_layer_twists.py
```

## Asymptotic detection for Jones-trivial knots

**Research draft for review · 22 December 2026**  
[Proofs (PDF)](JVP_escape.pdf) · [TeX source](JVP_escape.tex) · [Whitehead checks](JVP_escape_check.py) · [Diagram counting checks](JVP_scan_check.py)

For a word $w$ in the two clasp signs, let $K_w$ be the corresponding iterated untwisted Whitehead double. Write $H$ for the largest absolute Laurent coefficient and set

$
A_k(K)=2^{-k}\sum_{|w|=k}H(V_{K_w}-1).
$

**A gap for every knot (Theorems 1.1, 5.1 and 6.1).** If all reduced Jones colors are one, every iterate has polynomial one. Otherwise only finitely many nonempty words in the entire signed tree have polynomial one, and

$
\liminf_{k\to\infty} A_k(K)^{1/k}\ \ge\
\tfrac12\max_{|q|=1}|(1+q^3)(q^4-1)|\ \ge\ 1+\cos(\pi/7)>1.9009.
$

The lower bound still holds using only exponents $|i|\le 7k$. Every finite sign prefix extends to a path with exponential coefficient growth at every sufficiently large depth, at any prescribed rate below the displayed maximum divided by two. For $V_K=1$ and $\Delta_K\ne1$, at most $2\max(2g(K)-7,0)$ nonempty words return one, counting all depths and signs together. Theorem 4.1 recovers the odd colors through $2^k+1$ from one depth with the last sign fixed. Proposition 7.1 gives a finite cutoff from a certified recurrence.

**The population of Jones units (Theorem 11.1 and Corollary 13.2).** Sample uniformly among rooted $n$-crossing knot diagrams with $V=1$, including curls and composites. If even one Jones unit has a nontrivial color, then with probability $1-O(n^{-1/2})$ every nonempty word gives a nonunit polynomial and $A_k(K)\ge e^{\eta(n+k)}$ simultaneously for all $k\ge1$ for some $\eta>0$. The first double alone has exponentially large height except with exponentially small probability. These are diagram probabilities. They need not hold under uniform sampling of knot types.

**The remaining case.** A nontrivial knot with all colors one would pass every polynomial test above. For every nontrivial knot, reduced mod-two Khovanov rank after $k$ steps is at least $3^{2^{k+1}-1}$ (Theorem 9.1). Theorem 10.1 gives a local scan with exponentially small population error using Khovanov data, even if every Jones unit has trivial tower. Neither unknot detection by the original polynomial nor unknot detection by the full colored tower follows.

Run `python3 JVP_escape_check.py` and `python3 JVP_scan_check.py` from this directory with Python 3.10+ and the standard library. The first script imports `JVP_Whitehead_check.py`. The checks include exact elimination of the fifth color, iteration of the two-clasp identity, reconstruction matrices and the marking formula on paired words. Compile the note twice with pdfLaTeX.

## Iterated Whitehead doubles and four HOMFLY columns

**Research note for review**  
[Proofs (PDF)](JVP_Whitehead.pdf) · [TeX source](JVP_Whitehead.tex) · [Verification](JVP_Whitehead_check.py)

**The ordinary Jones polynomials at any infinite set of Whitehead depths determine the entire reduced colored Jones tower.** Use the same sequence of untwisted clasp signs on each input. If the first differing Taylor coefficient of the colored towers has degree $2d$ in the color, at most $d-1$ depths give equal ordinary polynomials, counting the input as depth zero. At any $D$ distinct depths $k_i$, ordinary jets through $2D+\sum k_i$ recover the jets of every color through $2D$. Theorem 1.1 uses Habiro's Whitehead-link expansion. Whitehead doubling has winding zero.

For $V_K=1$ and $\Delta_K\ne1$, at most $g(K)-3$ positive depths have polynomial one. In genus three each positive depth $k$ has first nonzero coefficient in order $4+k$. This needs additional measurements. Neither universal lifting from the original Jones polynomial nor unknot detection by the full tower is proved here.

**Using the original knot alone.** With at most four distinct powers of $A$ in HOMFLY, any nontrivial Jones unit and its mirror satisfy $w-n\le g(K)-2$ on every braid representative. This gives detection for strongly quasipositive knots of braid index at most four and their mirrors. If HOMFLY is nonconstant, Theorem 6.1 also gives a phase with strictly negative Alexander value.

Run `python3 JVP_Whitehead_check.py` with Python 3.10+ and the standard library. The checks cover rational link evaluations, Taylor series of the observation determinants and four-column interpolation. Compile the note twice with pdfLaTeX.

## Parallel ribbon disks and the geometric upper bound

**22 December 2026 · Research draft for review**  
[Proofs (PDF)](JVP_disk.pdf) · [LaTeX source](JVP_disk.tex) · [Verification code](JVP_disk_check.py)

**The implication $V_K=1\Rightarrow b(K)\le1$ remains open.** Write $D(K)=K\#(-K)$ for the double with the reversed mirror, $C_2$ for the preferred winding-two cable with one positive meridional turn, $R=V_{C_2(D(K))}$ and $b=[t^2]R+2[t]R$. Taking parallel copies of the canonical ribbon disk and adding one saddle gives a ribbon disk for this cable. Its Jones polynomial still contains the interaction between the two copies.

**One ordinary coefficient suffices.** Set $Y=D(C_2(D(K)))$. For a second test, tie both untwisted bands of a standard once-punctured torus into $D(K)$ and call its boundary $Z$. This is a ribbon knot of genus at most one with $\Delta_Z=1$. Theorem 3.2 gives the following gaps under $V_K=1$.

| Statistic | $J_3(K)=1$ | $J_3(K)\ne1$ |
| --- | ---: | ---: |
| Original $b(K)$ | $0$ | $\ge2$ |
| $1-[t^0]V_Z-2[t]V_Z$ | $0$ | $\ge20$ |
| $[t^0]V_Y$ | $1$ | $\ge25$ |

The last two rows are exactly the squared coefficient norms of $R-1$ and $R$. Thus $[t^0]V_Y\le24$ would suffice. The mirror double in $Y$ is essential to this calculation.

**A sufficient condition using mixed crossings.** Return from two split copies of $D(K)$ to its preferred parallel by restoring mixed crossings with alternating target signs, starting positive. Let $\Phi$ be the sum of the ordinary Jones polynomials of the smoothing knots at odd steps minus the sum at even steps. Under Jones unity, $b=[t^2]\Phi+[t^3]\Phi$. If the paired differences together have support of width at most 39, lifting follows. For the analogous test on $K$ itself width 19 suffices. Section 2 gives a further rank test without a width condition.

**The limits of the disk argument.** Every ribbon presentation in the three-sphere of the two preferred parallels of $D(K)$ needs at least $4g(K)$ mixed ribbon arcs. The normalized Jones determinants of all preferred parallels of the double together recover exactly $\Delta_K$. For any fixed Taylor order at $1$ and $-1$ and any finite list of root-of-unity evaluations, Theorem 6.1 constructs actual genus-one ribbon knots with $\Delta=1$ matching the unknot on those tests for **all normalized parallels simultaneously**, yet with $b$ growing exponentially. Their ordinary Jones polynomials are nonconstant. The full polynomial hypothesis remains the missing input.

Run `python3 JVP_disk_check.py` here with Python 3.10+, SymPy and [JVP_ribbon_check.py](JVP_ribbon_check.py) alongside it. The checks include 154 mixed-switch paths, four determinant sequences through 20 parallels, interpolation grids through width 14 and 625 torus trace tests at roots of unity.

## Ribbon doubles and the third Jones color

**22 December 2026 · Research draft for review**  
[Proofs (PDF)](JVP_ribbon.pdf) · [LaTeX source](JVP_ribbon.tex) · [Exact verifier](JVP_ribbon_check.py)

**The lifting conjecture remains open.** Let $D(K)=K\#(-K)$ with the reversed mirror, and take the reduced zero-framed colors $J_2=V$, $J_3$. Since $J_j(D(K))=J_j(K;t)J_j(K;t^{-1})$, lifting on every ribbon double is equivalent to $V_K=1\Rightarrow J_3(K)=1$ for all knots. The [iteration argument below](#jones-unity-under-geometric-constructions) would then give all colors.

**A test using two ordinary cable coefficients.** For $R(t)=V_{C_2(D(K))}(t)$, where $C_2$ is the winding-two cable with one meridional turn in the preferred framing, set $b=[t^2]R+2[t]R$. Theorem 4.1 proves that for every $K$ with $V_K=1$,

$$
J_3(K)=1\ \Longrightarrow\ b=0,\qquad
J_3(K)\ne1\ \Longrightarrow\ b\ge2 .
$$

Thus a universal upper bound $b\le1$ would suffice. The proof identifies $3+2b$ with the sum of squares of the coefficients of $(t^{-1}+1+t)J_3(K)$. On taking $n$ connected copies of the double before cabling, a failed lift forces the $n$th root of this statistic to converge to a number strictly greater than nine. The cable is an additional measurement. Its unity is precisely what needs proof.

**Restrictions on a failed lift.** The span of $J_3(K)$ must be at least 20 and the span of $J_3(D(K))$ at least 40. Companion span 21 is impossible. Section 3 classifies the formal possibilities at 20 and 22, and makes lifting equivalent to one additional quartic factor of a residual Dubrovnik polynomial. A Jones unit realizing the exceptional Conway polynomial $1-4u^4-u^6$ in the [four-braid note](JVP_four_braid.pdf) would fail lifting already at order four. No such knot is exhibited.

**Sharpness across all equal-Jones pairs.** Put $y=t+t^{-1}$, $B=(1-t)(1-t^2)(1-t^4)(1-t^{10})(1+t^3)$ and $W=t^{-10}B$. For all pairs with $V_K=V_L$, the third-color differences generate exactly $(B)$ in the integral Laurent ring. The differences on their doubles generate $W(2,y^3)$ in $\mathbb Z[y]$. Three explicit braid pairs certify both ideals. All three have nonconstant ordinary Jones value. A stronger result for the special value one remains possible.

Run `python3 JVP_ribbon_check.py` here with Python 3.10 or newer, SymPy and assertions enabled. The script computes parallel brackets and confirms both resultant magnitudes independently by integer matrix determinants. It also checks the Dubrovnik specializations, five direct cable closures, the coefficient identity and finite cases of the span restrictions. Build the PDF with two pdfLaTeX passes.

## Jones unity under geometric constructions

**22 December 2026 · Research draft for review**  
[Proofs (PDF)](JVP_unity_extensions.pdf) · [LaTeX source](JVP_unity_extensions.tex) · [Exact checks](JVP_unity_check.py)

**One additional color would suffice as a universal implication.** Write $J_n$ for the reduced zero-framed colored Jones polynomial, $J_1=1$, $J_2=V$, and $D(K)=K\#(-K)$ for the ribbon double with the reversed mirror. Theorem 1.5 and Corollaries 1.6 and 2.2 prove the equivalence of these three statements.

1. Every ribbon double with $V_{D(K)}=1$ satisfies $J_3(D(K))=1$.
2. Every ribbon double with $V_{D(K)}=1$ satisfies $J_4(D(K))=1$.
3. Every knot with $V_K=1$ has $J_n(K)=1$ for all $n$.

**All three statements remain open.** The quantifier over all knots allows iteration. Two trivial colors on an individual knot do not supply the induction. Unknot detection by the full tower is a further question.

More generally, fix a construction $F(X)$ using copies of $X$, constant knots, sums, mirrors, reversals and zero-framed satellites. Assume $V_{F(U)}=1$ for the unknot $U$. If the product of absolute windings on at least one path from $X$ to the output exceeds one, universal preservation of Jones unity by $F$ is equivalent to statement 3. The first nonzero colored coefficient on the iterated doubles gives a sum of exponentials with distinct positive bases. For pure connected sums those bases coincide.

**Cable normalization in Section 2.** For $D_n$ the sum of $n$ copies of $D(K)$, the winding-$m$ cable with one meridional turn has polynomial one exactly when $J_{m+1}(K)=J_{m-1}(K)=1$, for every $n\ge1$ and $m\ge2$. In the revised degree formula the two orders are $-n\ell_{m+1}$ and $2-n\ell_{m-1}$, where $\ell_j$ is the span of $J_j(K)$. Their minimum gives the degree for $n\ge3$. The factor multiplying the second color is $-t^2(1-t^{m-1})/(1-t^2)$.

### Detection using the original knot alone

* **Sums and satellites, Theorems 1.1 and 1.7.** Start with alternating knots, torus knots and closed three-braid knots. Allow arbitrary connected sums and odd-winding satellites $P(K)$ when both $P(U)$ and $K$ already belong to the class. Here determinant one and $u_2=0$ together detect the unknot. For four-block three-braid companions and $P(U)=U$, vanishing through order four suffices at any nonzero winding.
* **Periodicity, Theorem 3.1.** A Jones unit with an axis of period $p^a$ must have axis linking number congruent to $\pm1$ modulo $2p^{a+1}$. In particular a knot closure of $\beta^{p^a}$ on $2\le b\le 2p^{a+1}-2$ strands cannot have polynomial one.
* **Two arbitrary terminal powers, Theorem 4.1.** In the [two-post presentation](../Novel/01-ascending-number-two/), either terminal twist can have any signed integer power. Both the nested and interlaced orders admit arbitrary internal turns and traveler word. Polynomial one forces the unknot. Proposition 4.3 gives an infinite family of ascending number greater than two with Jones span $6m+9$ for $m\ge2$.

### When satellites can preserve unity

If $V_K=1$ and $\Delta_K\ne1$, then at most $g(K)-2$ distinct winding magnitudes $m\ge2$ can satisfy $V_{P(K)}=V_{P(U)}$, even allowing a different pattern for each winding. At order four the difference in the Jones expansions at $t=e^h$ has coefficient $-5m^2(m^2-1)a_4(K)$, where $a_4$ is the fourth Conway coefficient.

The nontrivial Alexander case here starts in genus **at least three**. Indeed, set $z=t+t^{-1}-2$. The symmetric Alexander polynomial is $1+a_2z+a_4z^2+\cdots$. Jones unity gives $a_2=0$ and determinant one. At $t=-1$ the value is $1$ modulo four and therefore $+1$. Thus $\Delta_K-1$ is divisible by $z^2(z+4)$ in $\mathbb Z[z]$, so $4$ divides $a_4$ and genus at most two forces $\Delta_K=1$.

### Reproducing the checks

From this directory run `python3 JVP_unity_check.py` with Python 3.10 or later and assertions enabled. It loads the [two-switch verifier](../Detection/08-two-switches/JVP_two_switches_check.py) from the checkout. Compile the TeX file twice with pdfLaTeX.

The script checks 21,844 trimmed words, 6,288 integral targets, 384 powered closures, 6,512 three-braid knot words, 168 examples of the iteration identity and 84 checks of the cabling weights. The unbounded and geometric arguments rely on the proofs and the cited working manuscripts.

## The pseudo-Anosov residual

**22 December 2026 · Research draft for review**  
[Proofs (PDF)](JVP_residual.pdf) · [LaTeX source](JVP_residual.tex)

**The intersection question is equivalent to a two-plane test with no deletion or level hypothesis.** Write $\widetilde N_5$ for the preimage in $P_4$ of the fifth-power subgroup on the capped sphere. Let $G=\ker d_B$ push the middle post, $R=BY^2$, $U=\langle B,R\rangle$, $V=\langle X^2,R\rangle$, and $E_J=\langle e_1,e_2\rangle$. In the motion note’s conventions, $u=e_1$ and $G=U*_{\langle R\rangle}V$. Theorem 1 proves

$$
\mathcal N\cap\widetilde N_5\cap\operatorname{Stab}_{\rho}(u)=1
\quad\Longleftrightarrow\quad
\{g\in G:\rho(g)u\in E_J\}=U .
$$

Equivalently, one must exclude returns to $E_J$ by $v_k h_{k-1}v_{k-1}\cdots h_1v_1$ with each $v_i\in V$ and $h_i\in U$ outside $\langle R\rangle$. A failed test gives a **nonidentity witness trivial under all five deletions** via $[C,[J,g^{-1}]]$, with $J=CR$. The general test for $k\ge3$ remains open.

* **Every possible witness needs at least six alternating factors.** An exact difference of pole orders between the two blocks settles the incidence test for $k=1,2$ with arbitrary factor lengths. In the original intersection, each of the two factor groups must occur at least three times in the reduced form of Section 3. These are two different counts.
* **A cancellation test applies at every length.** Section 3 gives necessary local inequalities for a product and its inverse. It excludes a six-factor family satisfying all five deletions and the fifth-power condition. For a second six-factor family with eight independent signed exponents, Theorem 8 requires each of three specified products of four exponents to be divisible by $616$. The certificate checks 112,184,562 residue tuples across three specializations, with equality only in the 41,834 cases forced by identity factors.
* **A second free basis uses conjugates of the boundary loop $D=CBA$.** Sections 4–5 exclude any cyclic core supported on two such indices and give an explicit infinite set of indices on which no nonempty balanced reduced word fixes $u$. They also prove two free cancellation conditions for sufficiently large common powers.
* **Finite cyclotomic tests have a precise limitation.** For every prescribed finite set of roots and derivative orders, Section 6 constructs nontrivial pseudo-Anosov motions in $\mathcal N\cap\widetilde N_5$ passing even the full matrix tests and all five deletions. Their rational matrices move $u$. Section 7 also exhibits an obstruction in the fourth coordinate that disappears on taking the level-five Gram quotient.

### Exact checks for the residual note

Run from this directory with Python 3, SymPy and assertions enabled. The six-factor certificate also uses NumPy. Keep [JVP_conductor12_check.py](JVP_conductor12_check.py) alongside the scripts. Compile the TeX source twice with pdfLaTeX.

| Check | Command |
| --- | --- |
| Free product, rank-one matrices and finite jets | [JVP_residual_check.py](JVP_residual_check.py) · `python3 JVP_residual_check.py` |
| Block degrees, signs and cancellation inequalities | [JVP_grid_gap_check.py](JVP_grid_gap_check.py) · `python3 JVP_grid_gap_check.py` |
| Six-factor finite-field certificate | [JVP_six_factor_check.py](JVP_six_factor_check.py) · `python3 JVP_six_factor_check.py` |
| Infinite set of boundary meridians | [JVP_infinite_axes_check.py](JVP_infinite_axes_check.py) · `python3 JVP_infinite_axes_check.py` |
| Large powers and parity projections | [JVP_large_powers_check.py](JVP_large_powers_check.py) · `python3 JVP_large_powers_check.py` |
| Fourth coordinate at level five | [JVP_mirror_check.py](JVP_mirror_check.py) · `python3 JVP_mirror_check.py` |

## Motion rigidity and geometric removal

**22 December 2026 · Research draft for review**  
[Proofs (PDF)](JVP_motion.pdf) · [LaTeX source](JVP_motion.tex)

**The last reducible case in the nested problem with seven proper Jones units is removable.** In order $ABCCBA$, remove the upper suffix twists to obtain the pure four-center braid $\alpha$ with zero internal turns. If the seven proper resolutions and the original knot all have Jones polynomial one, then

$$
\alpha=1\quad\text{or}\quad [\alpha]\text{ is pseudo-Anosov and belongs to }N_5.
$$

Here $[\alpha]$ acts on the sphere marked by the posts, traveler and exterior return. The subgroup $N_5$ is generated by fifth powers of Dehn twists about essential simple closed curves. In the first case the original motion slides off the marked cups. With **equal terminal signs**, the single original polynomial already forces removal if $\alpha$ preserves a curve separating the traveler and exterior return from the three posts.

The proof uses Gaussian integer coordinates and their first derivative at $t=i$. At a primitive fifth root, an explicit map to the reduced Burau action identifies the quotient by the Gram radical with the equal-weight Deligne–Mostow representation. This turns a scalar equality into a restriction on the mapping class. For the explicit nested closures, Section 1 derives trivial deletions from the seven proper units by a direct two-dimensional argument.

### Results using the original knot alone

* **Unbounded braids of the post centers in all six visit orders.** Suppose the traveler stays outside the post braid after removing allowable boundary twists. Then $V_K=1$ implies $K$ is the unknot when the terminal signs agree, with arbitrary internal turns, or when the internal turns vanish, with arbitrary signs. Section 10 bounds the binary part of a braid normal form by the span of a prescribed Laurent polynomial. The finite calculation certifies 63 positive-sign and 35 small mixed-sign presentations by knot groups. The remaining mixed-sign family reduces by sliding a cup through two posts moving together.
* **Unbounded motion of both the traveler and the post centers.** Section 11 computes an exact pole under a test on consecutive letters. It handles arbitrarily long occurrences of the triples left over by the earlier leading-term test. The section gives examples in all six orders, including motions with zero signed crossing count on every pair.

### Further restrictions on nested motions

* For a fixed traveler word, at most one braid of the post centers gives polynomial one with trivial post deletions. Section 9 recovers it from three projective coordinates or excludes it in finitely many steps.
* For any pure framed motion with equal terminal signs, polynomial one at **two distinct nonzero powers** implies that every resolution at every power has polynomial one. This gives removal when the normalized motion is reducible or periodic.
* Any two pure conjugates of the last traveler meridian have identical matrices or freely generate a projective group. For a reduced word involving the second meridian, returning the cup vector to the first meridian's plane is equivalent to a single incidence test on the conjugator. Section 8 uses this to exclude arbitrary alternations when the conjugator passes the fifth-root obstruction.
* Section 7 proves geometric removal criteria for products of commutators. The derivative at level five gives up to 14 independent rational constraints. For every prime $p\ge5$ there is also an explicit family with $p$ independent, unbounded, signed exponents, all of which must vanish for a Jones unit.

**What remains open.** In the nested problem with trivial deletions the missing step is to exclude a nonidentity pseudo-Anosov motion in $N_5$ fixing the cup vector over $\mathbb Q(t)$. For instance $[[A^5,B],C]$ meets the topological and fifth-root conditions but fails the full vector test. The general one-knot problem also lacks a deduction of trivial deletions. The results above do not settle unrestricted ascending number three or general Jones detection.

### Exact checks for the motion note

Run with Python 3.10 or newer, SymPy and assertions enabled. The scripts use the existing [three-post checker](JVP_three_post_check.py) and [conductor-12 matrices](JVP_conductor12_check.py). Compile the TeX source twice with pdfLaTeX.

| Check | Command |
| --- | --- |
| Affine maps and their derivatives | [JVP_affine_check.py](JVP_affine_check.py) · `python3 JVP_affine_check.py` |
| Invariant planes and curve partitions | [JVP_twoplane_check.py](JVP_twoplane_check.py) · `python3 JVP_twoplane_check.py` |
| Fifth-root intertwiner, rank 14 and all-prime family | [JVP_fifth_check.py](JVP_fifth_check.py) · `python3 JVP_fifth_check.py` |
| Recovery on 4,094 inputs | [JVP_decoder_check.py](JVP_decoder_check.py) · `python3 JVP_decoder_check.py` |
| Laurent enumeration, knot groups and projection identities | [JVP_motion_check.py](JVP_motion_check.py) · `python3 JVP_motion_check.py` |
| Run recurrences and leading terms | [JVP_runs_check.py](JVP_runs_check.py) · `python3 JVP_runs_check.py` |

## Arithmetic rigidity of Jones evaluations

**22 December 2026 · Research draft for review**  
[Proofs (PDF)](JVP_rigidity.pdf) · [TeX](JVP_rigidity.tex) · [Exact lifting and examples](JVP_rigidity_check.py) · [Conductor-12 calculation](JVP_conductor12_check.py)

**The internal turns may change at every prime.** Fix the rest of a posted diagram and its terminal signs, and let $V_m$ use $q$ additional inverse full turns $m\in\mathbb Z^q$. Write $\zeta_p=\exp(2\pi i/p)$. Above the explicit threshold $P$ in Section 2, reduction modulo $p$ gives a bijection

$$
\{u\in\mathbb Z^q : V_u(t)=1\}
\quad\longrightarrow\quad
\{\bar m\in\mathbb F_p^q : V_m(\zeta_p)=1\}.
$$

Thus a single exact hit above the threshold forces a unique polynomial solution in that residue class. All such solutions satisfy $2\lVert u\rVert_1\le P$. The proof uses Galois conjugation to group terms by their exponents modulo $p$. The odd knot determinant at $-1$ then rules out fractional lifts.

**Testing the original turns.** Adding $p$ turns is invisible at level $p$. Either of the following extra tests removes that ambiguity, even for unbounded turns.

- For $p>P_9$, the two values $V_m(\zeta_p)=V_m(9)=1$ are equivalent to $V_m(t)=1$.
- For $p>P+B+1$, the value one and vanishing derivatives through order $q$ at $\zeta_p$ suffice. **Two derivatives suffice through eight simultaneous posts**, and for any number of posts if one sign occurs at most three times. A first derivative alone can fail already at two posts.

The bounds on the prime depend on the reference diagram. They grow at most linearly in its crossing count for fixed $q$. No neighboring Jones values are required to apply the two tests using the crossing-count bounds.

**A Galois gap for every knot.** For a prime $p>3$, either $V_K(\zeta_p)=1$ or

$$
\sum_{a=1}^{p-1}|V_K(\zeta_p^a)-1|^2\ge 4p.
$$

Section 7 gives a separate orbit bound for the integral active coefficients. It explains why approximating one chosen embedding at each of several prime levels can miss a large discrepancy at a conjugate.

**Restrictions with no word-length bound.** For three simultaneous posts at any prime $p\ge5$, any prescribed Jones value leaves at most six turn residues for equal signs and four for mixed signs, for each fixed motion. Sections 6–7 give bounds for arbitrary $q$ even if a different motion is chosen at every prime. Section 8 identifies the extra balanced sign changes at large orders congruent to two modulo four. Section 9 uses both embeddings up to conjugation at conductor twelve. In the nested incidence test of the [stabilizer note](JVP_stabilizer.pdf), a witness must preserve both eigenspaces of the last meridian there.

These criteria decide **polynomial one** in the indicated presentations. General unknot detection still requires a geometric argument for the remaining exact solutions.

### Relation to the density result

[Independent Jones evaluations on a switch cube (PDF)](JVP_global.pdf) · [TeX](JVP_global.tex) · [Checker](JVP_global_check.py)

The preceding draft proves joint density of the special unitary actions on the active sectors at finitely many sufficiently large prime levels. It gives exponential rarity of Jones units under a specified random traveler walk, uniformly over turns. The arithmetic note addresses exact equality when the internal turns vary and makes explicit where control of the remaining motion is still needed.

Run the three checks from this directory with Python 3.10 or newer, SymPy and assertions enabled.

    python3 JVP_rigidity_check.py
    python3 JVP_conductor12_check.py
    python3 JVP_global_check.py

## Three simultaneous switches

**22 December 2026.** The six remaining orders are $ABCCBA$, $ABCCAB$, $ABCBCA$, $ABCACB$, $ABCBAC$ and $ABCABC$. The notes below give detection results in **each** order. The unrestricted ascending-number-three problem remains open. These are research drafts for review, using the simultaneous transport rules in [the working manuscript](../Novel/01-ascending-number-two/).

### Two detection theorems using only the original knot

* **Arbitrary meridian powers.** After reflection to make at least two signs positive, use the specified negative permutation lift in [the syllable note](JVP_syllables.pdf). Suppose the separate lifted two-post motion is empty and the traveler word has at most three syllables after the endpoint slides. Then $V_K=1$ implies that $K$ is the unknot. A syllable is a nonzero power of one meridian. All three exponents and all three internal turns are unrestricted. Labels may repeat.
* **Short middle motions.** The same conclusion holds for any middle word through length nine in $X^{\pm1},Y^{\pm1},Z^{\pm1}$, again with arbitrary internal turns. Here $X,Y$ exchange adjacent posts and $Z$ loops the traveler around the rightmost post. This test allows independent motion of the post centers. Its length counts whole generators.

The first calculation reduces a Laurent polynomial identity to finitely many affine equations. Across 1,874 systems it leaves 181 individual assignments and 60 lines. On a line one meridian exponent and the corresponding internal turn vary together. Their variable part is a full twist on three strands. A single abelian group surjects onto every knot group on that line, so every integer filling is an unknot. The second calculation tests 317,829 reduced strings and uses 8,144 separate group calculations after identifying equivalent assignments. These counts refer to presentations.

| Result | Note and source | Verification |
| --- | --- | --- |
| Simultaneous transfer formula, bounds of six and four turn triples, length-nine theorem | [PDF](JVP_three_post.pdf) · [TeX](JVP_three_post.tex) | [Matrix derivation](JVP_three_post_algebra.py) · [Search and group reductions](JVP_three_post_check.py) |
| Three syllables of arbitrary powers and a general algorithm for a fixed sequence | [PDF](JVP_syllables.pdf) · [TeX](JVP_syllables.tex) | [Affine equations and group certificates](JVP_syllables_check.py) · [Direct bracket comparison](JVP_direct_check.py) |
| Fox coloring form, signature, windings and fourth-order constraints | [PDF](JVP_windings.pdf) · [TeX](JVP_windings.tex) | [Check](JVP_windings_check.py) |
| Residues of the rank-two projections and bounds on the smallest meridian power | [PDF](JVP_meridian.pdf) · [TeX](JVP_meridian.tex) | [Check](JVP_meridian_check.py) |
| Geometric stabilizer, nested reductions and an all-orders pole test in Section 9 | [PDF](JVP_stabilizer.pdf) · [TeX](JVP_stabilizer.tex) | [Check](JVP_stabilizer_check.py) · [Free-word search](JVP_stabilizer_search.cpp) |

### What holds without a length restriction

For fixed motion and terminal signs, **the Jones coefficients of orders two, three and four leave at most six labeled turn triples for equal signs and four for mixed signs**, even for a prescribed nonunit target. Eliminating the linear constraint leaves a conic and a cubic for equal signs. For mixed signs the cubic reduces to a second conic whose pure square coefficients cannot vanish.

The signed Fox form is unimodular for a Jones unit. Its characteristic vector and van der Blij's lemma force signature $s_1+s_2+s_3$. For three positive signs every winding is in $[-2,0]$. In the fully nested positive case the windings and all three pair parameters vanish, every resolution has determinant one, and the motion after removing suffix twists belongs to $[P_4,P_4]$. Determinant one leaves open the Jones values of the pair resolutions.

There are two unconditional infinite-family exclusions. The meridian note treats the expansion at a primitive cube root and allows an arbitrary lifted word. In particular if the trimmed traveler word uses all three labels, put $L=2n+2n_B+9+6\ell$ for $n$ syllables, $n_B$ of them on $B$, and expanded lifted length $\ell$. A unit requires $3\min |j_r|\le L+6$ for equal signs or $3\min |j_r|\le 2(L+12)$ for mixed signs. Section 9 of the stabilizer note gives a different test at zero. It includes $(ABC)^nAB$ for every $n\ge2$, with zero turns and the specified lifts, in every terminal sign pattern.

### A remaining obstruction

Even the nested order with **all seven proper resolutions assumed Jones units** requires a separate argument. Under the two-switch and nested-completion results of the working manuscript, the existence of a counterexample in this subclass is equivalent to finding a nonidentity word $w$ in the free traveler group such that

* erasing $A$ or erasing $B$ gives the identity in each case, and
* coordinates two and four of $\rho(w)e_1$ both vanish identically in the four-dimensional action.

The [motion note](JVP_motion.pdf) further requires this word to belong to the subgroup generated by fifth powers of simple loops, including peripheral loops, in the four-punctured sphere. The stabilizer note excludes the subgroup generated by the three squares and gives two necessary consecutive-letter tests. Its exact modular calculation excludes all **7,914,014,088** nonempty candidate words through free length 22. Thus a witness would have length at least 24. This bound concerns the word in the incidence test. The reduction to that test requires the extra proper resolutions. No such assumption is used in either detection theorem above.

### Reproducing the three-post results

Run from this directory with Python 3.10 or newer, assertions enabled, SymPy and a C++17 compiler. The C++ search uses about 1 GB of memory. Compile each TeX file twice with pdfLaTeX.

    python3 JVP_three_post_algebra.py
    python3 JVP_windings_check.py
    python3 JVP_three_post_check.py
    python3 JVP_syllables_check.py
    python3 JVP_direct_check.py
    python3 JVP_meridian_check.py
    python3 JVP_stabilizer_check.py
    g++ -O3 -std=c++17 JVP_stabilizer_search.cpp -o /tmp/jvp_stabilizer_search
    /tmp/jvp_stabilizer_search

The direct comparison applies crossings and caps to all fourteen unprojected matchings modulo 1,000,003. It checks conventions and sample fillings. The affine elimination and group arguments supply the proof for unbounded powers. The programs take the geometric transport and marked-boundary lemmas as inputs.

## Stronger results from the original knot

The following are research drafts for independent review. The general Jones unknot problem remains open. The drafts separate arguments with different inputs.

| Note | Main conclusion | Files |
| --- | --- | --- |
| Four-braids | Every four-strand presentation of a Jones unit has absolute writhe at most five. At writhe five the folded braid has absolute trace at least 184 at $t=-1$. | [PDF](JVP_four_braid.pdf) · [TeX](JVP_four_braid.tex) · [Check](JVP_four_braid_check.py) |
| Three switches with no common point | Three switches suffice when some two switch intervals are disjoint. This covers containment as well as interlacement. | [PDF](JVP_containment.pdf) · [TeX](JVP_containment.tex) · [Check](JVP_containment_check.py) |
| Interlaced path and larger stars | The switch word $ABACBC$ gives unknot detection without any assumption on a neighboring knot. A star of arbitrary size also works if at most one leaf has nonzero winding. | [PDF](JVP_path.pdf) · [TeX](JVP_path.tex) · [Check](JVP_path_check.py) |
| Small Khovanov rank | A nontrivial Jones unit must have reduced mod-two Khovanov rank at least nine, at least eleven if nonfibered, and at least thirteen in genus one. | [PDF](JVP_rank_nine.pdf) · [TeX](JVP_rank_nine.tex) · [Check](JVP_rank_nine_check.py) |

### The four-strand restriction

If $K$ is the knot closure of a four-braid of writhe $w$ with $|w|\ge7$, the single value $V_K(\exp(4\pi i/(3|w|)))$ differs from one. The proof combines the [four-strand trace formula](../Novel/04-arithmetic-and-complexity/) with the discriminant of a unitary cubic. At that phase the whole interval of possible two-dimensional traces forces an impossible three-dimensional trace.

The interpolation of [Korzun, Lanina and Sleptsov](https://arxiv.org/abs/2402.02553) now leaves only two possibilities for a Jones unit on at most four strands. With positive writhe after mirroring if needed, they are

$$
P_K(A,q)=1\qquad\text{or}\qquad
P_K(A,q)=1-\prod_{j\in\{-4,-2,2,4\}}(A^2-q^j).
$$

The second case requires $w=5$. Identify $\sigma_3$ with $\sigma_1$ to obtain a three-braid. It must be pseudo-Anosov, with central exponent two or three in the normal form of Sections 7–8. After removing the central power, its cyclic word in $\sigma_1,\sigma_2^{-1}$ must have length at least 15. The trace and length bounds use an exhaustive computation on **696 cyclic words**, each representing a whole family of four-strand lifts. The calculation combines a congruence at $-1$ with exact rational points on the unit circle.

**All six folded braids in [Korzun–Lanina–Sleptsov, §4.3](https://arxiv.org/html/2402.02553v2#S4.SS3) fail the integral test.** Section 9 gives the prime and nonsquare for each. It also rules out every fold conjugate to $\sigma_1^a\sigma_2^b\sigma_1^c\sigma_2^d$ at writhe five, with no bound on the four exponents.

Section 5 gives a fixed folded word whose forced spectrum is unitary at every phase in the common unitarity interval. Section 6 excludes every lift of that same word using the integral congruence. The remaining problem is to control actual lifts throughout the unbounded family. The separate case $P_K=1$ at absolute writhe one or three also remains open.

### From a polynomial identity to removing a switch

The path note uses the [ascending-number manuscript](../Novel/01-ascending-number-two/), including its simultaneous two-post presentation, the two-switch theorem and the relative-boundary tangle replacement. It treats these as hypotheses from the working manuscript. The quadratic and cubic coefficients constrain the windings. A unitary estimate and two exceptional phases eliminate the case of two nonzero end windings. Divisors of sparse Laurent polynomials then force a monomial on one side of the cut. This is what lets the geometric replacement remove a switch.

The containment supplement extends the conclusion to any three switches with no common point. Here a switch is a crossing first encountered as an underpass, and its interval runs between its two visits in the based traversal. A nontrivial Jones unit of ascending number three must therefore have **all three first visits before all three second visits** in every minimizing diagram. Up to relabeling only $ABC\,\pi(A)\pi(B)\pi(C)$ remains, with $\pi$ a permutation. The order says nothing about how many ordinary descending crossings appear between the recorded visits.

### What rank nine would require

Write $h=\dim_{\mathbb F_2}\widetilde{\mathrm{Kh}}(K;\mathbb F_2)$. The rank note builds on [Detection 17](../Detection/17-mirror/), [Nahm](https://arxiv.org/abs/2505.01914), [Wang](https://arxiv.org/abs/2612.31249) and [Baldwin–Sivek](https://arxiv.org/abs/2208.03307). In the remaining rank-seven configuration, the minus Floer cube requires a gap between two half-quantum degrees that is incompatible with the reduced Bar–Natan pairs and the genus bound. The chain-level transfer in Section 3 deserves particular scrutiny.

Combining the rank and braid arguments, a nontrivial Jones unit with $h\le10$ would have $h=9$, be prime and fibered, have braid index at least five, and have $2g-1$ composite. Its genus would be five or at least eight. The rank is an extra restriction on the class under study. There is no general upper bound here for ranks of Jones units.

### Running the new checks

Run the four new scripts with Python 3.10 or newer. The four-braid, path and containment checks use SymPy (tested with 1.14.0). The rank check uses the standard library. Compile each TeX source twice with pdfLaTeX.

    python3 JVP_four_braid_check.py
    python3 JVP_path_check.py
    python3 JVP_containment_check.py
    python3 JVP_rank_nine_check.py

The four-braid enumeration is part of the computer-assisted bound. The containment calculation verifies the finite steps of a recurrence whose stabilization for unbounded windings is proved in the note. The other programs test algebraic identities and finite cases of the arguments. None verifies a geometric isotopy, the Floer comparison, or general detection.

## Original assessment

The main detection result in the [ascending-number paper](../Novel/01-ascending-number-two/) covers every knot of ascending number at most two. Its key input is a simultaneous presentation of all four resolutions of the two switches. This gives access to winding numbers, a two-dimensional calculation, and ultimately a short list of presentations with cyclic knot group. The geometric transport in Lemma 2.1 warrants independent scrutiny. A finite test of the matrix identities cannot verify that transport.

**The general implication remains open.** The ascending number bounds both the unknotting number and the bridge number minus one from above. An upper bound on either of the latter quantities does not give the upper bound on ascending number needed for this theorem.

### Further deductions in the original note

The following claims use lemmas of the working manuscripts. They are supplied for review, without a claim of priority.

| Pages | Result | Input |
| --- | --- | --- |
| 2–3 | A quadratic coefficient and one exact rational evaluation detect the unknot at ascending number at most two. One may instead use that integral coefficient and the polynomial reduced modulo any odd prime. | The original knot, subject to the ascending-number hypothesis |
| 4 | A width-one cut can be applied successively when deleting one switch leaves pairwise disjoint intervals and the deletion is Jones trivial. | The diagram and the additional deletion condition |
| 5 | Arbitrarily many prescribed finite jets at roots of unity can fail simultaneously, even for hyperbolic ascending-number-two knots with determinant one in the unknot's 4-move class. | A construction of false positives for fixed finite tests |
| 6 | Labelled second coefficients modulo four on the radius-two switch neighborhood suffice to recover unknot status. | Additional diagrams on the shadow |

### What the quadratic symbol does and does not give

For a labelled diagram let $f(S)=u_2(D^S)$. The mixed difference on a pair is $-3\varepsilon_i\varepsilon_j A_{ij}$, where $A$ is the interlacement matrix. The component count after smoothing both crossings gives this formula. A zero entry says the pair does not interlace. An entire zero row means an isolated chord, hence a nugatory crossing on a classical knot shadow. One zero entry does not imply a zero row.

Proposition D uses the **values** of the mixed differences, including the nonzero entries, to reconstruct the signed graph. An unknot diagram can have many nonzero entries. For example, the closure of the two-strand braid with exponents $(1,1,-1)$ is the unknot and has the same three pairwise interlacing chords as the standard trefoil shadow. The identity $V_K=1$ gives $f(\varnothing)=0$ but supplies no such neighborhood. Thus Proposition D is a reconstruction result, and offers no direct passage from a single Jones polynomial to unknot detection.

## Other contributions worth separating

- The [shadow paper](../Novel/02-extremal-knot-shadows/) proves that the first two informative coefficients already yield at least as many different values as crossings on a reduced shadow. It answers [Medina and Salazar, §6](https://arxiv.org/abs/1903.01971), gives sharp concentration bounds, and improves the exponent in the lower bound for unknot assignments from a cube root to a square root.
- The [quantitative paper](../Novel/03-quantitative-realization/) gives sharp orders four and eight on specified families, a uniform crossing cost for realizing finite data, and a growth-rate criterion equivalent to full detection. The equality of the two relevant growth constants remains open.
- The [arithmetic paper](../Novel/04-arithmetic-and-complexity/) treats compatible finite Jones data, double-cover homology and linking form in every 4-move class, builds modular examples, and distinguishes the complexity of fixed-order derivatives at minus one and primitive cube roots.
- [Detection 17–20](../Detection/README.md) develop a rank formulation. A uniform upper bound on reduced mod-two Khovanov rank for all Jones units would suffice by multiplicativity under connected sums. The proposed interval estimate can grow on presentations of the unknot itself.

## Reproducing the original check

Run `python3 JVP_rational_check.py` from this directory with Python 3.10 or later. Only the standard library is needed. The default range covers 1,398,102 trimmed words with topology and 229,288,728 parameter tuples. All 52 matches fall on the unit list. The code uses exact arithmetic and includes both empty-word topologies. It checks Proposition A on a finite parameter range. To build the note run `pdflatex JVP_detection.tex` twice.

