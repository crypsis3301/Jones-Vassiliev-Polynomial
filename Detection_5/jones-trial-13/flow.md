# Two filtrations on a short quantum interval

The target for every classical knot in $S^3$ with $V_K=1$ is reduced mod-two Khovanov support only at quantum degree zero. This remains open. The following obstruction uses the marked minus-cube input of [Detection 4, Three matchings](../../Detection_4/03b-gradings.tex) at revision dcdfcce1, with its [prior check](../marked-grading.md). In particular it depends on [Nahm's preprint, §§11.4–11.5](https://arxiv.org/pdf/2505.01914#page=51) in the conventions specified there.

Write $(i,j)$ for cohomological and **half**-quantum degrees of the reduced homology of the mirror, $\delta=j-i$, $h$ for its dimension and $R$ for the mod-two hat knot Floer dimension of $K$. Spans are maximum minus minimum and are unchanged by mirroring.

**Claim.** Every nontrivial unit has $j$-span at least three. At span three it must have $\delta$-span at least three. Moreover its reduced Bar–Natan normal form has at least $(R-3)/2$ torsion bars of length three and its equal-variable knot Floer minus torsion has only length one. There is no upper bound on $h$ in these statements.

## A bound on any two quantum rows

At arbitrary span put $w=\operatorname{span}\delta$. If two distinct $j$ rows contain $s$ generators together, then

$$
s\le 2(\lfloor w/2\rfloor+1)(h-s+1).
$$

Take the general minus matching of the cited project proof and the Bar–Natan matching. Keep only edges wholly within the two rows, directing the former upward in $j$ and the latter downward. Every vertex has at most one predecessor and one successor. Each pair of consecutive arrows increases $i$ by at least two, so there are no cycles. Each path visits each row at most $\lfloor w/2\rfloor+1$ times, since each return decreases $\delta$ by at least two. Of the original $h-1$ edges at most $2(h-s)$ are lost, giving at most $h-s+1$ paths including isolated vertices. This proves the bound. In fact a nontrivial unit needs at least three occupied rows. If two rows contain everything there is only one path. Its vertices on each row all have the same $i$ parity, impossible for a nonempty noncentral row by the Jones Euler identity.

## Two matchings

Use the transferred $\mathbb F_2[W]$ differential from the cited project proof. It has rank $(h-1)/2$ after localization and $(h-R)/2$ at $W=0$. Each entry $W^e$ satisfies

$$
\Delta i\ge3\text{ odd},\qquad \Delta j=\Delta i-1+e.
$$

At span below three every entry is constant, hence $R=1$ and genus detection gives the unknot. At span three label the consecutive $j$ rows $A,B,C,D$ in increasing order. All jumps have $\Delta i=3$. The constant blocks are $A\to C,B\to D$ and the only possible positive-power block is $W$ times a matrix $A\to D$. Cancel constant pivots in homogeneous bases. There is no correction of order two since no positive-power entry leaves $B$ or enters $C$. Equivalently project the linear map from the kernel of $A\to C$ into the cokernel of $B\to D$. This map preserves $\delta$ and has rank $r=(R-1)/2$. Thus there is a matching $N$ consisting of constant pairs dropping $\delta$ by one, $r$ linear pairs preserving $\delta$, and one singleton. Each unit pair uses one outer and one inner generator, each linear pair uses two outer generators. The positive Smith factors are all $W$.

The other matching $B\!N$ has one singleton and arrows increasing $i$ by one and $j$ by the positive torsion length by [Lewark–Zibrowius, Theorem 3.16](https://arxiv.org/pdf/2208.13612#page=18). Consequently if $p$ of these arrows go from $A$ to $D$ and $q$ from $B$ to $C$, counting outer minus inner generators gives

$$
2r\pm1=2p-2q\pm1,\qquad p\ge r+q-1 .
$$

## The diagonal constraint

Suppose the levels of $\delta$ lie in three consecutive integers, indexed $0,1,2$. The only possible outer-to-outer $B\!N$ arrow is $A_0\to D_2$. Hence every generator of

$$
S=A_1\cup A_2\cup D_0\cup D_1
$$

needs a distinct inner partner under $B\!N$, with at most one exception. Write $I$ for the two inner rows. Then $|S|-|I|\le1$.

Every constant $N$ pair contributes zero to this difference, since its outer endpoint is in $S$ and its other endpoint in $I$. A linear pair at level $0$ or $2$ contributes one, and one at level $1$ contributes two. If $x_k$ counts the linear pairs at level $k$, the $N$ singleton contributes at least $-1$. Thus

$$
r+x_1\le2 .
$$

If $r=2$, both linear pairs are on even-indexed levels. The alternating sum by level index is then $4\pm1$ because the constant pairs cancel. Its absolute value must be one by the reduced Jones Euler identity evaluated at $t=-1$. Thus $R\le3$.

For clarity, rank three is impossible even without a small-rank classification. Conjugation gives equal ranks at opposite Alexander gradings, genus detection gives a nonzero top rank and the central rank is odd. At rank three the only possible Alexander support is $0,\pm g$, one copy each. The normalized Alexander polynomial has extreme coefficients $\pm1$ of equal sign and central coefficient $\pm1$. Normalization at one forces $\Delta=t^g-1+t^{-g}$. For $g>1$ the linear coefficient of the reduced equal-variable knot complex vanishes, since it only connects adjacent Alexander degrees. This contradicts $r=1$ above. Indeed a reduced two-variable complex has no constant entries, and $U^uV^v$ changes Alexander grading by $u-v$ as in [the project rank-seven argument, §§2–3](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/dcdfcce1e3889396c889ecd871b7abbe9cff4740/Detection_1/JVP_rank_nine.tex). Its specialization has the same torsion as the marked cube. For $g=1$ the determinant is three, contradicting $|V_K(-1)|=1$. This finishes the exclusion.

## A control at the next width

On $j=0,1,2,3$ take the following level sets, with $i=j-\delta$.

| Row | $\delta$ |
|---|---|
| $A$ | $0,1,2,3$ |
| $B$ | $2,3$ |
| $C$ | $0,1$ |
| $D$ | $0,1,2,3$ |

Repeat the table $k$ times and add one singleton $(0,0)$. The signed Euler polynomial is one. Take the following pairs per table.

* $N$ constant pairs are $A_1C_0,A_2C_1,B_2D_1,B_3D_2$ and linear pairs are $A_0D_0,A_3D_3$.
* $B\!N$ pairs are $A_0D_2,A_1D_3,A_2B_2,A_3B_3,C_0D_0,C_1D_1$.

Direct substitution gives the required degrees, and disjoint arrows give square-zero maps. This realizes $h=12k+1$, $R=4k+1$ as formal ranks with both matchings, the Smith lengths and every Jones coefficient. Taking even $k$ also makes the odd-$j$ multiplicity after constant cancellation even at every level. No knot or two-variable knot complex is asserted. A proof beyond this obstruction must constrain such profiles further or use other input. The rank-independent step above comes from comparing the same set $S$ across the two differentials, which fails for this table when $A_1$ can pair with $D_3$.
