# Independent review of the short quantum interval argument

**Verdict.** [flow.md](flow.md) passes conditional on the marked minus transfer in [Detection 4, Three matchings](../../Detection_4/03b-gradings.tex), with the conventions of the [earlier check](../marked-grading.md). I reviewed the local candidate against the supplied dcdfcce1 baseline. The two torsion conclusions in the opening claim apply **when the half-quantum span is three**. There is no hypothesis bounding the reduced rank $h$. This does not prove that every classical knot $K\subset S^3$ with $V_K=1$ is the unknot, or even that its reduced mod-two Khovanov support lies at $j=0$.

I take as input the square-zero marked differential over $\mathbb F_2[W]$ on the $h$ reduced mirror generators, the stated degrees, ranks at localization and reduction, and the identification with equal-variable Floer homology. I did not rederive the marked cube comparison. [Lewark–Zibrowius, Theorem 3.16](https://arxiv.org/pdf/2208.13612#page=18) gives one reduced survivor in $i=0$ and summands with shifts $(1,2c)$ in cohomological and full quantum degree for $c>0$. Setting $H=0$ gives the required $(1,c)$ pairs. Their lengths are unchanged by mirroring, which dualizes the reduced complex. We may label the two sets of copies independently within each bidegree and then identify them by any bijection there.

## Arbitrary span

Over the fraction field choose independent columns indexed by $J$ of size $(h-1)/2$. The coordinate space on $J$ intersects the kernel trivially. Since the image is in the kernel, projecting the image away from $J$ is injective. A full-rank minor using these columns and complementary rows supplies a disjoint minus matching by any nonzero determinant term.

For two selected rows the upward minus arrows and reversed Bar–Natan arrows alternate. On the lower row only a minus arrow can leave and only a reversed Bar–Natan arrow can arrive. The upper row has the opposite pattern. Each return increases $i$ by an even number at least two, so cycles are impossible and at most $\lfloor w/2\rfloor+1$ vertices of a path lie on each row. Deleting $h-s$ vertices discards at most $2(h-s)$ edges from the original $h-1$. Hence the number of paths, isolated vertices included, is at most $s-(h-1)+2(h-s)=h-s+1$. This proves the claimed bound. If two occupied rows exhaust the support, one path covers them and each row has constant $i$ parity. The noncentral row violates the zero Euler coefficient. A single occupied row forces $h=1$ by the matching and hence $R=1$, excluding a nontrivial knot by genus detection and conjugation.

## Span three

All jumps have $\Delta i=3$. With source rows $A,B$ and target rows $C,D$, the only block is
$$
\begin{pmatrix}M&0\\WL&N\end{pmatrix}.
$$
Split $A=\ker M\oplus A'$ and $D=\operatorname{im}N\oplus D'$ in each homogeneous degree. Subtract multiples of the $C$ pivot rows from $D$ rows to kill $WL|_{A'}$. Those pivot rows vanish on $B$ and $\ker M$. Next use $B$ pivot columns to clear the component in $\operatorname{im}N$. No other entries change. Thus after the unit factors the only remaining block is $W\bar L$ with $\bar L:\ker M\to\operatorname{coker}N$. It preserves $\delta$, and its rank equals the rank difference $r=(R-1)/2$. Field reduction level by level produces $r$ factors $W$. These are also the torsion factors of homology since the quotient of the cokernel by homology is free image. Below span three the differential is constant and $R=1$.

The outer minus inner count gives $2r+\epsilon_N=2p-2q+\epsilon_{BN}$ with both signs in $\{-1,1\}$. Thus $p\ge r+q-1\ge(R-3)/2$. The $p$ arrows have exactly length three.

For at most three consecutive levels give weight $+1$ to $A_1,A_2,D_0,D_1$, $-1$ to all inner vertices and zero elsewhere. Empty levels cause no issue. Each Bar–Natan pair has weight at most zero since the sole possible outer pair is $A_0D_2$. Every constant minus pair has weight zero. Each linear minus pair contributes one plus the indicator of level one. Comparing totals with one singleton in each matching gives $r+x_1\le2$. If $r=2$, all linear pairs have even level index and the alternating sum over indices has magnitude at least three. But $(-1)^{j-i}=(-1)^{j+i}$, so this magnitude is $|V_K(-1)|=1$ even after shifting the index origin.

The remaining $R=3$ case for a nontrivial knot would have one generator at each of $0,\pm g$ by conjugation and genus detection. The Alexander Euler characteristic and normalization force $\Delta=t^g-1+t^{-g}$. At $g=1$ this violates the determinant. At $g>1$ the [reduced two-variable grading formula, §§2–3](../../Detection_1/JVP_rank_nine.tex) implies that all entries after specialization are divisible by $W^2$, since there are no adjacent Alexander degrees. Every nonzero Smith factor is then divisible by $W^2$, contradicting the single torsion summand of length one. This comparison requires the torsion identification, beyond agreement of the two ranks.

## Control and reproducibility

In one displayed block the rowwise signed sums are all zero. Both matchings use all twelve copies once. The minus arrows give four unit factors and two factors $W$. The Bar–Natan arrows give four lengths one and two lengths three. The constant survivors are $A_0,A_3,D_0,D_3$, with one odd-$j$ survivor at each of levels zero and three. Direct sums and a free origin therefore give all the stated formulas for positive $k$, with the extra parity test holding for even $k$. The extra edge $A_1D_3$ explains the loss of the weight bound. This verifies only the stated formal data. Whether a knot could supply such data is unresolved by this calculation.

Run **python3 -I jones-trial-13/flow_check.py** from the Detection_5 directory. The [check](flow_check.py) passed for the twelve-copy block, all 21 allowable edges in the three-level argument, and all 4096 triples of binary two-by-two blocks $M,N,L$. It compares the projected rank with specialization at one and with binary rank modulo $W^2$. The proof above is independent of this finite test.
