# Independent review of weighted dilation

**Verdict.** The argument in [dilation.md](dilation.md) proves the joint limit (2) as stated, including arbitrarily large independent power indices. The formula for $D_N=1+NZ_N$ and the raw interval liminf follow. The same liminf law holds for $W_N$. No gap was found. Whether the Jones polynomial detects the unknot remains open.

I received the proposed proof outline and reconstructed the estimates before comparing with the draft. The baseline was [the unweighted theorem at ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/ab17fb76c90e6d98f90120aca6980a79e43abd7a/Detection_5/jones-dilation.tex), [Trial 15](../jones-visibility.tex) and [the interval argument](interval.md). The new issue is comparing the mass of **all** knots in two budgets. Superpolynomial growth alone cannot exclude a long plateau.

Let $q$ count oriented nontrivial prime units in $S^3$. A unit has $V_K=1$. Write $n_B=256[2(B+1)]^6$, $w_n=np_n^2\exp(-np_n^2)$ with Trial 15's visibility probability, and $W(B;n)$ for the sum through crossing number $B$ over unoriented knots, with distinct mirrors counted separately. Set $W_B=W(B;n_B)$ and $Z_B=W_{2B}-W(B;n_{2B})$.

## Checks on a single weight

The row $X$ of a rank sample in reduced mod-two Khovanov homology has integer half-quantum degree. Its variance $s$ adds under connected sum by the reduced tensor product. For nontrivial $K$ through $B$,
```math
   1/6\le s\le B^2/4.
```
For the lower bound, [Kronheimer–Mrowka](https://arxiv.org/abs/1005.4346) and universal coefficients exclude reduced rank one, and the odd rank $h$ is therefore at least three. At $H=0$ the pairs in [Lewark–Zibrowius, Theorem 3.16](https://arxiv.org/pdf/2208.13612#page=18) occupy different rows, so each atom has mass at most $(h+1)/(2h)\le2/3$. Independent copies then have $\mathbb E(X-X')^2\ge1/3$. For the upper bound, switch a spanning tree in the all-A state first to obtain $s_A+s_B\le c+2$ for the two extreme circle counts of a connected $c$-crossing diagram. At cube height $i$ the circle count is at most both $s_A+i$ and $s_B+c-i$. These bounds give reduced quantum span at most $c+s_A+s_B-2\le2c$, hence row span at most $c$. This also bounds the Jones span.

For a nontrivial unit $\phi(u)=|\mathbb E e^{iuX}|^2$ gives $p_n=\int \phi^n\,du/(2\pi)$. Trial 15's convexity bound $p_n\le2/\sqrt n$ needs only the atom estimate above. Conversely $\phi\ge1-su^2$ by the cosine inequality. On $|u|\le 1/(2\sqrt{ns})$ this gives $\phi^n\ge3/4$ by Bernoulli. Thus $w_n\ge c_0/s$ with $c_0=e^{-4}(3/(8\pi))^2$ already sufficient. The stronger constant in the draft also checks out. Direct rational summation gives
```math
 \sum_{j=0}^{64}\frac{2(-1)^j\binom{64}{j}}{(2j+1)16^j}
 >877/1000>0.274\cdot22/7 .
```

Now fix a nontrivial prime unit $P$ present in $K$. Its row lattice step $G$ is fixed. The maxima of $\phi_P$ occur precisely at the $G$ multiples of $2\pi/G$, since alignment of all row phases is necessary and sufficient. Local quadratic decay there and compactness elsewhere bound $f=\phi^n\le\phi_P^n$ off their radius-$1/B$ arcs by $e^{-c_P n/B^2}$. Even with no upper bound on $n$, this error times $\sqrt{ns}$ is at most
```math
  (B^2/2)\sqrt t\,e^{-c_Pt},\qquad t=n/B^2\ge n_B/B^2\gg B^4.
```
Its supremum tends to zero.

The arc estimate does not require the other factors to have peaks at these centers. For the periodic tent $g=(1-B|u|/2)_+$ the Fourier coefficients are nonnegative by autocorrelation. The coefficients of $f$ are probabilities, with finite symmetric support. Consequently the normalized integral of $f(u)g(u-a)$ is maximal at $a=0$ by the cosine bound. Twice the translated tent majorizes the arc indicator. On the centered support $|u(X-X')|\le2$, whence $1-\phi\ge 4su^2/\pi^2$. The normalized mass of **each** arc is bounded by
```math
  \frac1\pi\int_{\mathbb R} e^{-4nsu^2/\pi^2}\,du
       =\frac{\sqrt\pi}{2\sqrt{ns}}.
```
Including the tail gives $w_n\le np_n^2\le4G^2/s$ eventually. Only the onset depends on $P$. This independence of the main constant is essential.

## Comparing all oriented nontrivial units

Take integer $M,N\to\infty$ with $M/N\to\lambda>1$, and arbitrary $n\ge n_N$, $n'\ge n_M$. Suppose $q=\infty$. Fix $d\ge3$ oriented primes $P_i$ as in the draft, retaining the first as $d$ increases. Oriented prime decomposition separates the selected multiplicities $v$ from the remaining multiset $H$ uniquely, as in [Mastin, Definition 2 and Proposition 3](https://arxiv.org/pdf/1411.2527#page=3). Put $a_i=c(P_i)$, $s_i=s_{P_i}$ and $S=\sum s_i$. Let $R$ denote the full output mass through $M$ at $n'$ with orientations, restricted to nontrivial units.

* For $v_1>0$ and $s\ge S$, fix $1<T<1+(\lambda-1)/152$, independently of $d$. Each $x\in T(v+[0,1)^d)$ gives $w=\lfloor x\rfloor\ge v$. By [Lackenby, Theorem 1.1](https://arxiv.org/pdf/0805.4706#page=1), $\sum a_i v_i\le152N$. Adding only the increments to the input diagram costs at most $(T-1)152N+T\sum a_i\le M-N$ eventually. The output variance satisfies $s'\le Ts+TS\le2Ts$. For input mass $I_1$ in this class,
```math
 R\ge \frac{c_0 T^{d-1}}{8G_1^2}\,I_1.
```
  Indeed the scaled cells are disjoint in each fiber $H$, and the fractions of any one floor cell that they occupy sum to at most one. A claim that distinct input cells have disjoint sets of floors would be unjustified. Integration gives the stated factor $T^d$ without that claim.

* For $v_1=0$, $v\ne0$, $s\ge S$, append $j=1,\ldots,\lfloor(M-N)/a_1\rfloor$ copies of $P_1$. Each output recovers its input by deleting this coordinate. At least one selected factor bounds the input weight by $4\max_i G_i^2/s$. The relative gain is at least
```math
 \frac{c_0}{4\max_i G_i^2}\sum_j\frac{s}{s+js_1}
 \ \ge\ \frac{c_0}{4\max_i G_i^2}\sum_j\frac1{1+j}.
```
  Thus $R\gg_d(\log N) I_2$ for the second input mass.

* The remainder in each $H$ consists of $v=0$ or vectors with $\sum v_i s_i<S$. Their number is bounded by $1+\prod_i(1+\lfloor S/s_i\rfloor)$ and each weight is at most one. Add between one and $\lfloor(M-N)/\sum a_i\rfloor$ copies in each coordinate **to one admissible input** in that fiber. There is no need for $H$ alone to fit through $N$. Each of the resulting $\gg_d N^d$ outputs weighs at least $4c_0/M^2$. Hence $R\gg_d N^{d-2}I_3$.

All constants here may depend on $\lambda$. Summing the three upper bounds on $I_j/R$ gives
```math
 \limsup \frac{I_1+I_2+I_3}{R}\le \frac{8G_1^2}{c_0 T^{d-1}} .
```
This handles arbitrary overlap between the classes and even removes the draft's harmless factor three. First take the limit at fixed $d$, then let $d\to\infty$. Simultaneous orientation reversal costs at most two, even if the selected list is not reversal invariant. A single fixed prime keeps the unit mass bounded away from zero. For nonunits and the unknot, Trial 15, Sections 4–5 give $np_n^2\ge16[2(B+1)]^2$ throughout $n\ge n_B$. Since $y e^{-y}$ decreases for $y\ge1$, the bound survives arbitrary increases of the index. The diagram count $\exp(O(B\log(B+1)))$ leaves a total $O(e^{-cB^2})$.

Thus $W(M;n')/W(N;n)\to\infty$. At budgets $N,2N$ use the same index $n_{2N}$ twice to obtain $Z_N\sim W_{2N}$. Using budgets $2N,2M$ now gives $Z_M/Z_N\to\infty$.

## Finite cases and the exact scope of the limit

For $1\le q<\infty$ the ball and interval asymptotics imply both raw ratios tend to $\lambda^{q-1}$. For $q=1$ the interval tends to $A_P\log 2$ and the ball grows as $A_P\log N$. For $q\ge2$ the lower ball in the difference uses the index $n_{2N}$. Trial 15's finite list Fourier estimate is uniform there too, since the peak expansion after scaling has error $O(1/(nm))$ on compact sets for $m\ge1$ factors and the off-peak error is exponentially small. Thus the difference has leading coefficient $(2^{q-1}-1)C_q>0$.

For $q=0$ each $F_N\in\{W_N,Z_N\}$, taking a fixed choice of statistic, is $O(e^{-cN^2})$ and eventually positive. The unknot suffices for $W$. For $Z$ take the closure of the two-strand braid with $p=2N-1\ge3$ positive crossings. The extreme Kauffman bracket states have $2$ and $p$ circles. Switching one smoothing from either extreme joins distinct circles, and each further switch can add at most one. Therefore the two extreme degrees survive and have difference $2p+2(2+p-2)=4p$. The Jones span is $p$, also agreeing with [the cable formula](prime.md). The row span bound forces crossing number exactly $p$. Row zero has positive sampling probability by collision and nonzero coefficient by the sum of squares of the coefficients of $V_K^n$.

If $F_{\lfloor\lambda N\rfloor}/F_N\ge\delta>0$ eventually, iterate $N_{j+1}=\lfloor\lambda N_j\rfloor$ from a large $N_0$. Then $N_j\ge N_0((1+\lambda)/2)^j$ and $F_{N_j}\ge\delta^j F_{N_0}$, contradicting the upper bound. The conclusion for raw ratios here is liminf zero. This argument does not give an ordinary limit.

Finally $D_N\to1$ for $q=0$. For every $q>0$, $NZ_N\to\infty$ and $D_M/D_N\sim (M/N)Z_M/Z_N$. This proves the full limit $\lambda^q$, including infinity, along every budget sequence with $M/N\to\lambda>1$. A liminf strictly below $\lambda$ for this ratio would decide detection. Obtaining that bound for the actual knot statistics is the unresolved step.
