# Trial 13 · Can every outer Jones coefficient cancel?

**The full implication remains open.** All statements concern classical knots. I use half-quantum degrees $j$ so $V_K(t)$ is the signed Euler polynomial in $t$. In the boundary working notes and the two diagram programs, quantum degree is $2j$. The [paper](../jones-rows.pdf) uses $j$ throughout. Its [source](../jones-rows.tex) is standalone. The experiments used the same [source revision](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/dcdfcce1e3889396c889ecd871b7abbe9cff4740) as [Trial 12](../jones-trial-12/RESULTS.md). The source revision was held fixed throughout the trial.

If homology is concentrated in one row, the reduced Bar–Natan deformation has no room for any higher differential and gives rank one. By universal coefficients and [Kronheimer and Mrowka](https://arxiv.org/abs/1005.4346) the knot is trivial. Thus forcing a noncentral Jones coefficient whenever there is noncentral homology would prove detection.

## A result on the whole polynomial

For a fixed polynomial with nonzero constant term, compress its exponents by their gcd. If it then has $d\ge2$ distinct roots, every interval of $B$ indices inside the degree range of its $n$th power contains at most
$$
 O_P(B^{1-\epsilon}),\qquad \epsilon=(1+d2^{d-2})^{-1},
$$
zero coefficients. With one root all positions are present. We prove this uniformly over intervals and powers for a fixed polynomial. An order-$d$ recurrence controls translated patterns of positions. The additional step is to show that every progression spans the recurrence space over a rational function field, including when distinct roots have equal powers. This leads to the [subspace count](powers.md) and its [review](powers-review.md). We make no claim of literature priority.

Apply this to $K$ and repeated connected sums. For $K\ne U$, let $W,G$ be the span and gcd of differences of its occupied homology rows. Their number in the $n$th power is $(W/G)n+O_K(1)$. If $V_K\ne1$, write $b,g_V$ for the analogous Jones data. The fraction of occupied rows with visible Jones coefficient tends to $(b/g_V)/(W/G)$. For a unit there is just one visible row.

An independent way to sample rows is by the ranks of their homology groups. For $L_n=(K\#\overline K)^{\#n}$ let $p_n$ be the probability of sampling a row with nonzero Jones coefficient. Let $X$ be the similarly sampled row for $K$ and $g$ the gcd of exponents of $V_K(t)V_K(t^{-1})$ in the nonconstant case.

| Knot | Asymptotic behavior |
| --- | --- |
| Unknot | $p_n=1$ |
| $V_K\ne1$ | $p_n=G/g+O_K(n^{-\eta})$ for some $\eta>0$ |
| Hypothetical nontrivial unit | $p_n\sim G/\sqrt{4\pi n\operatorname{Var}X}$ |

Except for a set of probability tending to zero, the visible coefficients in the second case have magnitude between $A^n\exp(-C_K n^{7/12})$ and $A^n$, where $A=\max_{|t|=1}|V_K(t)|^2\ge3$. See [the calculation](weighted.md) and [sharper estimate](powers-review.md). The review fixed the lower bound on the central coefficient directly using nonnegativity on the circle. The constants are knot dependent. An unconditional proof of $\limsup_n\sqrt n\,p_n=\infty$ for every fixed knot would give detection. This is equivalent to the target. The nonconstant-polynomial proof cannot establish that premise.

## Two boundaries and an obstruction

The [boundary note](extreme.md) and [review](extreme-review.md) give a computer-assisted obstruction at either cube bound of every diagram. If the row is occupied and invisible, the rectangular binary interlacement matrix has rank at least four. This rank is at most the Turaev genus of the diagram. At rank four a single pattern survives folding and the row has two classes. This does not control an occupied row lying strictly inside both diagram bounds.

The threshold is attained. A knot $Z$ and all its powers have $[t^0]V_{Z^{\# n}}=1$. All rows from $-n$ through $-1$ and from $33n+1$ through $34n$ are occupied and invisible. Both endpoint ranks are $2^n$. Section 7 proves $H_0\ge13^n/(2n+1)$. The [independent cube computation](double_check.py) also finds two classes at half-degree four of the 13-crossing factor, increasing the bound on $H_1(Z)$ from 8 to 10. Substituting $x/\sqrt5$ into $2/x+5+10x$ improves the central estimate to $(5+4\sqrt5)^n/(2n+1)$ by the same symmetric unimodality argument. The outermost Jones term $(-1)^nt^{33n}$ survives. This example disproves several stronger local tests, including any fixed-distance search from the two ends.

## Conditional exclusions for all units

Under the marked minus transfer used in [Three matchings](../../Detection_4/03b-gradings.tex), which uses [Nahm's preprint](https://arxiv.org/abs/2505.01914), every nontrivial unit has $W\ge3$, occupies at least three rows, and at $W=3$ has diagonal span $\operatorname{span}(j-i)\ge3$. At this last width the ordinary reduced Bar–Natan normal form has at least $(R-3)/2$ bars of length three and every positive equal-variable minus torsion length equals one, with $R$ the mod-two hat knot Floer rank. These exclusions have no rank ceiling. See [the proof and formal control](flow.md) and [the conditional check](flow-review.md). They depend on the specific transferred grading and torsion inputs. Section 8 of the paper keeps them separate.

**The stronger exclusion in Sections 9 and 10 came after the initial plan.** Assume in addition that the connecting map modulo $W^2$ in the marked comparison respects the relative Floer level and Alexander parity. Here $W$ inside the coefficient ring is the formal variable, distinct from the span above. At half-quantum span three a nontrivial unit would have at least three distinct hat knot Floer levels $M-A$ and reduced Khovanov diagonal span at least four. In particular simultaneous spans $(3,3)$ are excluded at arbitrary total rank.

The [first obstruction](lift.md) and [review](lift-review.md) show that a formal example from the two matchings contradicts the Alexander second moment, even though its basic two-variable algebra admits a lift. The [two-level proof](levels-review.md) introduces an offset that preserves Alexander degree plus that offset on every vertical arrow. With four available levels the [weight argument](lift-width.md) leaves at most one interior linear pair. The [final review](width-review.md) treats the exceptional arrows and the case of an isolated interior singleton. The conclusion uses the second derivative identity for the full Jones unit condition. There is no restriction on unknotting number. No conclusion is drawn from low-order symbols alone.

The [parallel analysis](explore.md) and [review](explore-review.md) bound the concentration of individual bidegrees in powers of a hypothetical unit. The finite $O(1/n)$ estimates use the Euler and Bar–Natan pairings. The numerical covariance lower bounds using a third matching are conditional on the Floer input. The total rank can still be exponential.

## Planning and verification

The [planner](planner.md), recorded before the graded strengthening, tested two pairs of sufficient assumptions. The proposed span inequalities and the universal geometric coverage and budget statements are conjectural. The [report](plan.json) counts nine insufficient subsets out of sixteen. Its vocabulary differs from Trial 12, so these scores cannot measure comparative progress.

Run from the directory containing the trial folders using Python 3.10 or newer.

~~~sh
python3 -IB jones-trial-13/check.py
~~~

The [recorded output](replay.txt) includes tests of 192 patterns, 4,096 matrix triples, 17,810 column partitions, all 8,192 states for the 13-crossing example, and the full folded-matrix enumeration through rank four. Independent model reviews and finite computations are distinct from formal verification and external peer review. The [checkpoint](STATE.json) identifies the remaining implications.
