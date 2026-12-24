# Independent review of the switch parity argument

**Verdict.** I verified the determinant proposition, its sharp four-crossing example, the first derivative theorem and the stated simultaneous divisibility in [explorer.md](explorer.md). I found no mathematical error requiring a change. The original conjecture remains open. The hypothesis on an entire parity class is the critical limitation.

I checked the local `Detection_4` tree against revision `dcdfcce1e3889396c889ecd871b7abbe9cff4740` and found no tracked differences. I read the candidate and its scripts before reconstructing the calculation. The dependencies are the local state convention in `jones-face-tests.tex` and the two-switch computation in `08-paths.tex`. The higher-dimensional determinant conclusion extends the latter. This review makes no literature priority claim.

## Signed minors and interlacement

The opening obstruction is valid. Adding adjacent opposite-sign parallel edges across the positive path leaves its signed Laplacian unchanged. Their diagonal values are $m,-m$, and each path edge retains value 1. This gives the stated $2m^2$ on an unknot. It only rules out vanishing of this sum on unrestricted unit diagrams.

Write $s_i$ for oriented signs and $\sigma_i$ for checkerboard signs as in *Faces*. At $y=i$, a switch multiplies the black-separating coefficient by $-1$ when that smoothing is oriented, and by $+1$ otherwise, hence by $-\sigma_i s_i$. The tree phase is otherwise common. With $D(\varnothing)=1$, the tree determinant is a unit. The matrix determinant lemma gives

$$
D(S)=\prod_{i\in S}(-\sigma_i s_i)\det(I-2\operatorname{diag}(\sigma_S)H[S])
     =\prod_{i\in S}s_i\det M[S],\qquad M=2H-\operatorname{diag}(\sigma).
$$

Here $H=B^TL^{-1}B$ is restricted to the marked edges. Integrality is essential. Each $a_i=D(\{i\})\equiv1\pmod4$ by the double root of $V-1$ at 1. The equations $M_{ij}^2=s_i s_j(a_i a_j-1)$ exclude a negative $a_i$ whenever another index has the same sign. Otherwise a prime $3\bmod 4$ dividing $-a_i$ would admit a square root of $-1$. If both signs occur at least twice, opposite-sign pairs now force every $a_i=1$.

On a four-element same-sign block let $N=s_iM[\text{block}]$. The pair minors and full determinant are 1. Complementary minors give the same pair condition on $N^{-1}$, whose diagonal is the triple values $D(T)\equiv1\bmod4$. The prime argument makes those values positive. There is a short direct check of the next step. For any triple $i,j,k$, the determinant identity for a symmetric matrix gives

$$
 a_i\det N[ijk]=\det N[ij]\det N[ik]-(a_iN_{jk}-N_{ij}N_{ik})^2\le 1.
$$

Both factors on the left are positive integers, so each equals 1. This also verifies the candidate's Gram matrix argument. Such blocks cover the remaining cases except for a possible singleton of the opposite sign. Its signed four-minor with three majority indices equals $a_j+3(1-a_j)=1$, forcing $a_j=1$. Thus $M=\operatorname{diag}(s)$. This proof uses only sizes 0, 2 and 4. Translating by a switch handles the odd-parity version.

For this paragraph take $H$ on **all** edges over the binary field. Ground one black region and use the invertible reduced Laplacian. The column $H e_i$ equals the black differences of the winding parity function around one component of the oriented smoothing at $i$. Indeed the sum of black and white differences is $e_i$ by checking the four sectors at each crossing. White differences lie in the cycle space, black differences in the cut space, and $H$ projects onto cuts along cycles. For $j\ne i$ a black difference is 1 precisely at a mixed crossing of this smoothing. These are exactly the interlacing chords. Thus vanishing *integral* off-diagonals on the marked block imply the stated noninterlacement. Under full unity alone, the quadratic coefficient in `08b-layers.tex` and parity interpolation already give noninterlacement when $m\ge5$. The determinant-only proof gives more information.

## Derivative reconstructed

All single-edge update denominators $1-2\sigma_i H_{ii}$ are signs. Orthogonality of distinct marked incidence columns for $G=L^{-1}$ kills every cross term on multiplying the proposed affine inverse by the switched Laplacian. For the dual use the same weights as an auxiliary weighted graph. Complementation multiplies the tree sum by $\prod_e w_e$, and

$$
 W B_*^T G_* B_* = I-B^T G_x B W
$$

by checking the complementary spaces $W\operatorname{im} B_*^T$ and $\operatorname{im}B^T$. This identity uses $W^2=I$. The dual marked off-diagonals vanish as well.

The inverse principal-minor formula for rooted forests counts a two-forest once per vertex outside the root component in the trace, and once per edge there in the subtracted sum. In the latter count delete that edge, obtaining three rooted trees. Their two additional roots are the endpoints. The difference is one, including for a singleton away from the root. Loops and edges incident to the ground contribute zero to this subtracted term. The only possible cubic in the multi-affine reduction comes from $w_e$ times two other inverse updates. On the endpoints of $e$ both update vectors are constant by orthogonality to $b_e$, so their mixed determinant vanishes. This proves degree at most two for $F_2/\tau$, and dual complementation proves it for $U/\tau$.

An independent sign check uses the original bracket before extracting the random cluster sum. Put $y=i e^{z/2}$, so $\delta=-iz+O(z^3)$. For a selected edge $y^{w_e}=i w_e(1+w_e z/2+O(z^2))$. Relative to the common tree phase $i^{n-1}$, a two-forest supplies $(-i)/i=-1$ at first order, a unicycle supplies $i(-i)=1$, and all other non-trees have at least two powers of $\delta$. The tree correction divided by the tree sum is $\tfrac12\sum_e b_e^T G_x b_e$ by differentiating the determinant. The remaining separating monomial contributes an affine logarithmic derivative. Since every $D(S)=1$, the full expression equals $-V'_S(-1)$ in this convention. Its degree is at most two.

On the sign cube multiplication by total parity takes degrees at most $q$ to degrees at least $m-q$. Vanishing on even sets forces the two expansions to be negatives of each other. For $2q<m$ both vanish, giving the derivative claim. For the weakened hypothesis, restriction to any five coordinates gives the full even test there, and the resulting values on sizes 0, 1 and 2 determine the global quadratic.

At 1, each skein difference supplies at least one factor of $t-1$. In order $r$ the sum for $r$ switches is
$\sum_k\binom rk 2^{r-k}(-2)^k=0$
because the noninterlacing smoothings always split components. Earlier splits preserve the cyclic order within each remaining segment. This proves degree at most $d-1$ for the coefficient of $(t-1)^d$ when $d\ge1$. Parity interpolation applies through $d=\lceil m/2\rceil$. The two factors at 1 and $-1$ combine by monic division after clearing Laurent powers. No coprimality of their ideals over the integers is needed.

## Independent finite check

Both `python3 -I -B jones-trial-11/explorer_check.py` and `python3 -I -B jones-trial-11/explorer_derivative.py` passed. The former prints the spans but does not assert every row of the table. I compared all printed rows and independently recomputed every normalized polynomial, using the following rotation data instead of the subgraph circle formula. Edge numbers below are one-based in the order of the first script.

| Vertex | Cyclic list |
|---|---|
| 1 | 7 9 1 5 |
| 2 | 10 11 8 2 6 |
| 3 | 12 3 |
| 4 | 8 13 7 4 |
| 5 | 9 13 11 10 12 |
| 6 | 5 1 3 6 2 4 |

For each edge label its four corners $0,1,2,3$ in pairs before and after its occurrence at the smaller and larger vertex respectively. Join after to the next before at every vertex. Local partners are obtained by bitwise XOR with 2 for traversal, 1 for separating and 3 for joining. Traversal from corner 0 at edge 1 gives one circuit

    1 5 7 13 11 10 12 3 6 2 4 7 9 12 3 1 5 4 8 11 10 6 2 8 13 9

and oriented signs $+,+,+,-,+,+,+,+,-,-,-,-,+$, using $s=-\sigma$ when joining is oriented. For each of the 8192 smoothing choices count circuits by the same partner rule, then sum the *Faces* weights $(-1)^{13}y^{\sum s_i+\sum_{i\in T}s_i}\delta^{k-1}$, where $T$ indexes nonoriented smoothings. The output below gives coefficients in ascending powers starting at the indicated exponent.

| Switches | First power | Coefficients | $V(-1)$ | $V'(-1)$ |
|---|---:|---|---:|---:|
| all even, 1, 124, 234 | 0 | 1 | 1 | 0 |
| 2, 134 | −2 | 1 −1 1 −1 1 | 5 | 0 |
| 3 | −3 | −1 4 −7 10 −11 11 −9 7 −4 1 | 65 | −96 |
| 4 | 1 | 1 0 1 −1 | −3 | 8 |
| 123 | −4 | −1 1 0 1 | −3 | −8 |

Thus the five-site threshold is sharp even for full even unity. The derivative script compares the logarithmic derivative with a common monomial removed. The last column above uses the fully normalized polynomial.

## Scope

In any setting with the baseline single-switch exclusion, a family of hits on five free crossings including an interlaced pair has at most **15 of 32** vertices. Indeed an independent set of 16 in the five-cube would exhaust all edges incident to it, forcing its complement independent too. Connectedness makes it a whole parity class, contradicting the proposition. The same fraction bound holds on larger cubes containing an interlaced pair by fixing all other coordinates outside a five-face containing the pair and summing. This consequence requires the single-switch exclusion and makes no assertion of independence for arbitrary units.

The missing step for detection is to produce enough successful switches from a single hypothetical nontrivial unit. The two-braid example at the end of `08b-layers.tex` already shows how a specified interval on an unknot can lack a second success. It leaves the minimal nontrivial case untouched. Even the proven divisibility of the odd defects gives no uniform bound forcing them to vanish on a general diagram.
