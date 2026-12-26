# Four strands suffice for every finite Jones expansion

Use the ordinary Jones polynomial normalized to one on the unknot. Put $s=q-1$ and $R_N=\mathbb Z[s]/(s^{N+1})$. Its jet through degree $N$ is its Taylor polynomial $V(1+s)$ in this ring. All statements refer to classical knots.

## Exact image

Write $\Phi_3=q^2+q+1$ and $\Phi_4=q^2+1$. For $b\in\mathbb Z$ let $\epsilon\in\{0,1\}$ be its parity and put

$$
 B_b=1+s^2\Phi_3\left(-\epsilon+\frac{b+\epsilon}{2}\Phi_4\right).
$$

**Theorem.** For every $N\ge0$ the set of all Jones jets through degree $N$ equals

$$
 \bigcup_{b\in\mathbb Z}\big(B_b+s^3\Phi_3\Phi_4 R_N\big),\qquad q=1+s.
$$

Every such jet is attained on the closure of a four-braid of exponent sum one and permutation $(1\,2\,3\,4)$. In fact it can be attained by varying four co-oriented parallel arcs in **any** fixed knot, using pure braids with zero pairwise linking. Braid index at most three already misses a possible jet in degree three.

There is a relative statement. Suppose a target jet in this set agrees with a knot below degree $d$, with $2\le d\le N$. It is attainable by the local operation keeping every finite-type invariant below degree $d$ unchanged. In the given exterior the correcting braid belongs to the $d$th lower central subgroup of the pure braid group. For $d\ge3$ the possible first nonzero changes in coefficient $d$ are exactly the nonzero multiples of six. For $d=2$ the step is three.

[Nikkuni, Theorems 1.1–1.3](https://arxiv.org/pdf/1602.02584#page=2) gives sharp differences for pairs of $C_d$-equivalent knots. The unrestricted higher-degree steps can also be deduced using [Habiro's connected-sum group modulo $C_{N+1}$](https://arxiv.org/pdf/math/0001185#page=39). Add an inverse of the second member modulo $C_{N+1}$ to the first and use multiplicativity of $V$ to get a correction of leading size six. Reversing the pair gives the opposite step. Here we obtain an explicit algorithm in the same four arcs throughout, with optimal width. The [fixed Alexander module problem](ALEXANDER.md) has a different answer.

### Necessity

The standard evaluations give $V_K(1)=1$, $V'_K(1)=0$, $V_K(e^{2\pi i/3})=1$ and $V_K(i)=\pm1$. See [Nikkuni, Lemma 2.1 and Remark 2.3](https://arxiv.org/pdf/1602.02584#page=4). Consequently

$$
 V_K=1+s^2\Phi_3 Y,\qquad Y\in\mathbb Z[q^{\pm1}].
$$

At $q=i$ we have $s^2\Phi_3=2$, so $Y(i)=0$ or $-1$. Reduction in $\mathbb Z[i]$ modulo $1-i$ forces $Y(i)=-\epsilon$ for $b=Y(1)$. The Laurent polynomial $Y+\epsilon-(b+\epsilon)\Phi_4/2$ vanishes at 1 and at $i$. It is divisible by $s\Phi_4$ over the integers, giving the claimed set. If $N\ge2$, $3b$ is the coefficient of $s^2$. Within one coset the first nonzero difference has coefficient divisible by six, since $\Phi_3(1)\Phi_4(1)=6$. This uses the leading nonzero integer coefficient of the multiplier in $R_N$, without dividing by six in the truncated ring.

## A calculation in the group algebra of four letters

The fixed exterior pairs outgoing with incoming ends. Our permutation lists the input labels at successive output positions. Thus for the exterior we send each input of the inserted braid to the output connected to it outside the ball. Relabel the intervals so the exterior permutation is $p=(1\,2\,3\,4)$. Relabeling can be implemented by conjugating the braid inside the ball. Initially take the reference exterior $\beta=\sigma_1\sigma_2\sigma_3^{-1}$, a sequence of stabilizations of the unknot. We give the proof of independence of the exterior below.

Use the three transpositions $a=(1\,2), b'=(1\,3), c=(1\,4)$, represented in code by $0,1,2$. For each choose the pure braid $A_j$ conjugate to $\sigma_1^2$ by $\sigma_{j+1}\cdots\sigma_2$, with empty conjugator for $j=0$. For an index string $w$ let $C_w$ be the left-nested group commutator of these braids, with $[g,h]=ghg^{-1}h^{-1}$. Let $L_w$ be the corresponding left-nested **additive** commutator of the transpositions in $\mathbb Z[S_4]$, with $[X,Y]=XY-YX$. Permutations multiply by composition, rightmost first. Define a linear functional by

$$
 f(\pi)=2^{\#\mathrm{cycles}(\pi p)-1}.
$$

**Leading-term formula.** For $d=|w|\ge2$, replacing straight strands by $C_w$ changes the Jones polynomial by

$$
 (-1)^d f(L_w)s^d + O(s^{d+1}).                              \tag{1}
$$

Powers multiply the displayed coefficient by their signed exponent. Contributions in the same degree add under products.

Indeed use $x=q^{1/2}=A^{-2}$ and normalized bracket generators $R_i=1+xe_i$, $e_i^2=-(x+x^{-1})e_i$. Then $R_i^2=1-xs e_i$. At $s=0$ the $R_i$ become involutions giving a symmetric-group action. The linear term of the normalized $A_j$ is therefore $1-\tau_j$ evaluated in this action, where $\tau_j$ is the chosen transposition. Taking commutators of $1+s^r X+\cdots$ and $1+s^uY+\cdots$ gives leading term $s^{r+u}[X,Y]$. For $d\ge2$ this gives $(-1)^d L_w$. All pairwise linking and exponent sums vanish for these commutators.

For a permutation term $\pi$ choose any braid lift of exponent $e$. The closure against $\beta$ has $\#\mathrm{cycles}(\pi p)=k$ components. At 1 its Jones value is $(-2)^{k-1}$, and undoing the extra writhe correction from the lift multiplies by $(-1)^e=(-1)^{k-1}$. This gives $f(\pi)$. The same calculation works in every co-oriented exterior with the indicated permutation. The component count comes from the pairing, and the scalar from the exterior writhe is common to both insertions. Alternatively change exterior crossings at $A=1$ where both bracket crossings agree. This proves (1).

## An integral step of size six in every higher degree

Take prefixes of the infinite word $01210(20)^\infty$. In degrees 2 through 9 the signed coefficients in (1) are

| $d$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| step | 3 | −6 | 6 | −6 | −6 | 6 | 6 | −18 |

The group algebra vectors at lengths 7 and 9 are equal modulo four. For a short reproducible check, in zero-based one-line notation their common nonzero entries are

| permutation | 0213 | 1230 | 1302 | 2031 | 2103 | 3012 |
|---|---:|---:|---:|---:|---:|---:|
| coefficient | 2 | 3 | 1 | 1 | 2 | 3 |

These two small tables follow by starting with the first transposition and replacing each term $u\pi$ by $u(\pi\tau-\tau\pi)$ for the next transposition. The [integer verifier](../../math_explorer/jets4.py) implements this recurrence. Periodicity of the remaining letters gives periodicity of the vectors modulo four. Thus from degree three onward every displayed or continued step is $2\bmod 4$. Necessity shows it is a multiple of six.

In odd degrees start a second word with $012$ and in even degrees with $0121$. Extend to the desired degree by repeating its last letter in pairs. For an involution $T$, the operator $D(X)=XT-TX$ satisfies $D^3=4D$. Therefore the second step is $\pm6$ times a power of four. Its gcd with the first step is exactly six. Bézout coefficients, realized by signed powers and products of the two commutators, give a correction with step $+6$ in every degree $d\ge3$. Denote such a correcting braid by $U_d$, and put $U_2=C_{01}$.

## Sufficiency and the finite algorithm

Start with any given knot. Correct degree two using $U_2$ to set $3b$ if necessary. At every subsequent degree $j$ the current and desired truncations agree below $j$ and are in the same coset described above. Their discrepancy in degree $j$ is $6k$ for some integer $k$. Insert $U_j^k$. Equation (1) makes the correction without changing any lower coefficient. If the input agrees below $d$, begin there. An iterated commutator of length $j$ is in the $j$th lower central subgroup of the pure braids. Its difference from 1 lies in the $j$th power of the augmentation ideal. Each pure difference is a sum of translated crossing differences, as explained in [the finite-type argument](../v2/PROOF.md#2-a-subgroup-preserving-the-tests). This proves the relative assertion.

Starting with $\beta$ gives the fixed width and exponent. Fixing the correcting words once and for all, the map
$$
 (k_2,\ldots,k_N)\longmapsto
 V_{\widehat{\beta U_2^{k_2}\cdots U_N^{k_N}}}\bmod s^{N+1}
$$
is a bijection from $\mathbb Z^{N-1}$ to the attainable jets for $N\ge2$. Injectivity follows at the first unequal index. This uniqueness applies to the specified coordinates. Arbitrary braid words need not be unique.

### Why three strands cannot replace four

A knot-closing three-braid has even exponent $2r$. Its Jones polynomial is
$$
 V(q)=q^r(q+q^{-1}+\operatorname{tr}B(q))
$$
with $B$ the two-dimensional reduced Burau block. This follows from the same normalized skein trace, with weights $q+q^{-1}$ and 1. Reflection of the link-state diagrams gives the adjoint under $q\mapsto q^{-1}$ with respect to the generic Gram pairing. Each $R_i$ has adjoint $R_i^{-1}$. Thus $\operatorname{tr}B(q^{-1})=\operatorname{tr} B(q)^{-1}=q^{-2r}\operatorname{tr}B(q)$. Equivalently the last trace means the trace of the inverse matrix, using $\det B=q^{2r}$.

Put $q=e^h$ and $V(e^h)=1+B_2 h^2+B_3 h^3+O(h^4)$. In $e^{-2rh} V(e^h)$ the Burau term is even. Equating cubic terms from $2e^{-rh}\cosh h$ gives
$$
 B_3=r^3-r+2rB_2.
$$
The jet $1+12s^3\bmod s^4$ is attained by four strands. It gives $B_2=0$ and $B_3=12$, impossible since $r^3-r$ jumps from 6 to 24 between 2 and 3. Lower braid widths can be stabilized to three. Hence four is optimal.

## Running the construction

~~~sh
python3 -B -m math_explorer jets '[1,0,0,12]'
python3 -B -m math_explorer jets '[1,0,0,0,0,0,0,0,0,6]'
python3 -B -m math_explorer jets '[1,0,0,1]'
~~~

The first input exhibits the width obstruction. The [second](jet9.json) uses the relation $21(-18)-(-384)=6$. The last input is impossible. The output gives the initial closer followed by powers of left-nested commutators in the three pure bands. The program recomputes every requested coefficient by truncated matrix arithmetic. For clarity, the four-strand formula it uses is

$$
 V=\frac{q}{q+1}\left(D^2-3D+1+(D-1)\operatorname{tr}B_3+\operatorname{tr}B_2\right),\qquad D=q+2+q^{-1}.
$$

Here $B_3,B_2$ are the dimension-three and dimension-two blocks. These weights follow by closing the link-state blocks with four, two and zero defects, with unreduced weights $D^2-3D+1,D-1,1$ respectively. They can also be verified by testing the identity, $e_1$ and $e_1 e_3$ in order of increasing through degree, starting with $e_1 e_3$. The last block is the three-strand Burau block under the fold $\sigma_3=\sigma_1$, as follows by applying the generators to the two noncrossing matchings. Division by $q+1$ is performed coefficient by coefficient with a check for exact divisibility. The formula assumes writhe one, as in every output here.

The coordinates describe each finite level and, by compatibility, the formal completion. An infinite list of factors need not define a finite braid. Even the all-zero list, which gives the unknot in these coordinates, does not exclude some other braid with exactly the same full Jones polynomial.
