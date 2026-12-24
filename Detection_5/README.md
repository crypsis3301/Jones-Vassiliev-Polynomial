# Jones unknot detection across all classical knots

**The question remains open.** For a classical knot $K\subset S^3$, write $V_K(t)$ for the ordinary Jones polynomial normalized by $V_U=1$. Call $K$ a *unit* when $V_K=1$. The most direct global criterion in these drafts concerns the number of distinct unit knot types as the crossing budget doubles.

## How many exceptions would there have to be?

Let $B_N$ count unoriented unit types with minimal crossing number at most $N$, including the unknot. Keep distinct mirrors separate. Let $q$ count **oriented nontrivial prime** unit types. For each fixed real $\lambda>1$ the [dilation theorem](jones-dilation.pdf#page=1) gives

$$
\lim_{N\to\infty}\frac{B_{\lfloor\lambda N\rfloor}}{B_N}
=\lambda^q.
$$

The limit is one when $q=0$. If there are infinitely many oriented prime units, the ratio tends to $+\infty$.

The same law holds when a crossing bound $N$ and a Seifert algorithm genus bound $g$ are scaled together, with both tending to infinity at arbitrary relative rates. One diagram must meet both bounds. The proof uses no additivity assumption for minimal crossing number.

**Detection is equivalent to $\liminf_{N\to\infty}B_{2N}/B_N<2$.** The short proof on [page 2](jones-dilation.pdf#page=2) gives $B_{2N}\ge 2B_N-1$. If one nontrivial unit of crossing number $a$ exists, its connected powers are distinct by genus additivity and $B_N\ge1+\lfloor N/a\rfloor$. Thus even one exception forces a limiting doubling ratio of at least two. One oriented prime exception gives exactly two.

There is a second sharp threshold. Choose uniformly among these $B_N$ types. The limiting mean of $c(K)/N$ is $q/(q+1)$ for finite $q$ and one for infinite $q$. A mean with lower limit strictly below $1/2$ would prove detection. [Proof, page 5](jones-dilation.pdf#page=5).

**The missing estimate is an upper bound.** No strict margin below two on an unbounded sequence is known here.

## What can already be bounded?

* **Rarity among knot types.** Under both diagram bounds, for $g\ge2$ and $N\ge2^{15g}$ the unit fraction is at most $2^{(33/16)g^2+O(g\log(g+1))}N^{-2g-1}$. As $g\to\infty$ with $g=o(\log N)$ every fixed knot eventually enters and the fraction decays faster than any fixed inverse power of $N$. Its denominator counts *all* admissible types. Even a linearly growing number of units is consistent with such rarity. [Counting knots with Jones polynomial one, Theorem 1.1](../Detection_4/jones-unit-counts.pdf#page=1).
* **One budget.** With no genus bound the [matching paper, Theorem 1](jones-matchings.pdf#page=2) gives $\sum_{N\ge1}N B_N r^N<\infty$ for the specified $0<r<1$ obtained from rooted diagram series. This implies $B_N=o(r^{-N}/N)$. The bound still allows all powers of a nontrivial unit.
* **Fixed diagram genus.** A counterexample admitting a diagram of Seifert algorithm genus at most $g$ exists if and only if one exists within the same genus bound and an explicit crossing bound $W(g)$, with $\log W(g)=\frac{5}{2}g\log g+O(g)$. The shorter witness can be a different knot. This gives no upper bound on the first failing genus. [Collected notes, Theorem 6.3](../Detection_4/jones-collected.pdf#page=28).
* **Single-knot obstruction.** A nontrivial unit must satisfy $\max(\overline{\mathrm{sl}}(K),\overline{\mathrm{sl}}(\overline K))\le g_c(K)-2$, where $\overline{\mathrm{sl}}$ is maximal self-linking number and $g_c$ is canonical genus. [Degree bound for the original knot](../Detection_1/JVP_detection_bounds.pdf#page=2).

## What should be visible in connected powers?

Over $\mathbb F_2$ let $h$ denote the total reduced Khovanov rank and $R$ the total hat knot Floer rank. A half-quantum row $j$ is visible when $[t^j]V_K\ne0$.

For any knot $K$, write $K_n$ for the connected sum of $n$ copies of $K$. Let $L$ be the connected sum of $K$ and its mirror. Choose a basis element uniformly from a homogeneous basis of the reduced Khovanov homology of $L_n$. Let $p_n(K)$ be the probability that its row is visible.

| Fixed knot | Asymptotic visibility |
|---|---|
| Unknot | $p_n=1$ |
| $V_K\ne1$ | $p_n\to G/g_V>0$ |
| Hypothetical nontrivial unit | $p_n\sim G/\sqrt{4\pi n\sigma^2}$ |

Here $\sigma^2$ is the variance of the half-quantum row sampled in the same way from $K$ itself. Let $G$ be the gcd of differences between its occupied rows. In the nonconstant case, $g_V$ is the gcd of the exponents of $V_K(t)V_K(t^{-1})$. [Proof, Sections 1–5](jones-rows.pdf#page=2). This is a fixed-knot alternative. The positive limit for nonunits does not exclude the third line.

In the third case the rank of the central **bidegree** grows as $h^{2n}/(4\pi n\sqrt{\det\Sigma})$ with covariance measured in the difference lattice. [Proof and normalization](jones-trial-11/powers.md). Similarly $R(K_n)=R(K)^n$ and a nontrivial knot has $R>1$. Consequently any uniform finite bound on $R$ over all units would prove detection. [Connected powers and the rank criterion](../Detection_4/jones-collected.pdf#page=19).

## A finite matching criterion

Let $A_K$ be the sum of the absolute values of the coefficients of $V_K$. Let $c$ be the crossing count after adding the two specified curls. For $n\ge256c^2$, a maximum matching in the $n$th Cartesian power of the reduced differential graph leaves exactly $A_K^n$ vertices uncovered. Every edge belongs to a maximum matching.

For a unit exactly one vertex can be left uncovered. Group those matchings by their complete directed source and target sets. **Some group has odd cardinality if and only if the knot is the unknot.** The outstanding implication is that every actual unit has such a group. [Theorem 3 and the parity argument](jones-matchings.pdf#page=5).

## What must a nontrivial unit look like?

The next conclusions use additional Floer inputs. Keep the Khovanov rank $h$ separate from the Floer rank $R$. Write $J$ for the span of occupied half-quantum degrees and $w$ for the span of $j-i$, where $i$ is cohomological degree. Span means maximum minus minimum.

1. At **arbitrary span**, the [earlier rank theorem](../Detection_1/JVP_rank_nine.pdf#page=1) gives $h\ge9$ with the Nahm and Wang preprint inputs and the comparison used there. On the Floer side the [interval theorem](jones-widths.pdf#page=3) compares the ranks at $(0,1)$ and $(1,1)$ on every interval of $M-a$, separately for each Maslov source sign. That algebraic comparison does not require a marked Khovanov transfer.
2. Under the [graded marked comparison specified in Section 1](jones-widths.pdf#page=2), either **$J\ge4$** or **$J=3$ and all the following hold**. The diagonal span is $w\ge4$. The linear Floer map has positive rank on at least three distinct levels. The two leading compositions differ by rank at least three under every graded identification. The reduced Khovanov rank satisfies **$h\ge R+8\ge23$**.

| At $J=3$, Alexander parity of the extra dimension | Floer rank | Khovanov rank |
|---|---|---|
| Even | $R\equiv1\pmod{8}$, $R\ge17$ | $h\ge25$ |
| Odd | $R\equiv7\pmod{8}$, $R\ge15$ | $h\ge23$ |

See [the diagonal bound](jones-rows.pdf#page=10), [three positive levels](jones-widths.pdf#page=6), [the rank of the difference](jones-widths.pdf#page=9) and [the new rank consequence, Theorem 7](jones-widths.pdf#page=16). The numerical bounds in the table apply only at $J=3$.

## Why these tests still allow cancellation

[Theorem 6](jones-widths.pdf#page=10) shows that **five quantum rows suffice** to fit *every* genuine knot Floer input with $\Delta(-1)=1$ into formal bigraded multiplicities with Jones Euler polynomial one, a separate Bar–Natan matching and the graded equal-variable complex up to homotopy. The bound is sharp even for inputs with $\Delta(t)=1$. The [tensor calculation](jones-widths.pdf#page=14) preserves all the separate tests through every connected power, with spans growing linearly. The formal data have no asserted knot realization.

The [signed example](jones-widths.pdf#page=15) also shows why a proposed compatibility with the integral Bockstein would still allow a nonzero difference of the leading compositions. A possible next test is whether the five-row example can arise from a single crossing and its two resolutions with the prescribed saddle maps.

## Papers and verification

| Trial | Main paper | Source | Supplementary arguments, checks and reviews |
|---|---|---|---|
| 11 | [Counting Jones units by crossing number](jones-dilation.pdf) | [TeX](jones-dilation.tex) | [Counting, switches and disk tests](jones-trial-11/RESULTS.md) |
| 12 | [Jones units, knot counts and matchings in the Khovanov cube](jones-matchings.pdf) | [TeX](jones-matchings.tex) | [Matching, parity and long coefficient gaps](jones-trial-12/RESULTS.md) |
| 13 | [Which Khovanov degrees survive in the Jones polynomial?](jones-rows.pdf) | [TeX](jones-rows.tex) | [Visibility, boundaries and widths](jones-trial-13/RESULTS.md) |
| 14 | [Jones units, quantum span and the Alexander grading](jones-widths.pdf) | [TeX](jones-widths.tex) | [Intervals, completions and mixed maps](jones-trial-14/RESULTS.md) |

These are research drafts based on [the Trials 1–10 collection](../Detection_4/README.md) at [dcdfcce1](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/dcdfcce1e3889396c889ecd871b7abbe9cff4740). Separate model instances reviewed the proofs. The programs check finite calculations. The work has not undergone external peer review or formal proof verification.

From this directory run the following commands with Python 3.10 or later. The last command also needs pdfLaTeX with the packages in the paper preambles and Poppler's pdftotext.

~~~sh
sha256sum -c SHA256SUMS
python3 -IB check.py
python3 -IB check.py --build
~~~

[The verification runner](check.py) compares each round with its saved transcript. With the build option it recompiles the papers in a temporary directory and checks their extracted text. For the computer-assisted boundary result in Trial 13 see [the enumeration](jones-trial-13/extreme_check.py) and [the independent state calculation](jones-trial-13/double_check.py). The planner records count logically sufficient sets of proposed premises. The counts carry no estimate of a conjecture's probability or difficulty.
