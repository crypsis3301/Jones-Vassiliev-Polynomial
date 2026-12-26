# Jones detection IX · What almost every Jones polynomial contains

[Two-page overview through Paper VII](jones-detection-note.pdf) · [Overview source](jones-detection-note.tex) · [Paper VIII](jones-moment-26/integral-factors.pdf) · [Previous collection](../Detection_8/README.md)

**Almost every knot has two specific real Jones zeros, each with multiplicity growing at least linearly in the crossing bound.** This gives an exponential upper bound on the fraction of knots with trivial Jones polynomial, even among knots of determinant one. **Whether the Jones polynomial detects the unknot remains open.**

We use the ordinary Jones polynomial normalized by $V_U(t)=1$ for the unknot $U$. Count each oriented nontrivial knot type once in the oriented three-sphere, through **minimum crossing number** $c(K)\le N$. All fractions below use this same cumulative bound in the numerator and denominator.

## A repeated integral factor

[Paper VIII, Theorems 1–2](jones-moment-26/integral-factors.pdf#page=1) establishes the following estimate. There are constants $\tau,b>0$ such that for all sufficiently large $N$, all but a fraction at most $e^{-bN}$ satisfy

$$
(1+t^2-t^6)^{\lceil\tau N\rceil}\mid V_K(t)
\qquad\text{in }\mathbb Z[t^{\pm1}].
$$

This holds separately for **all knots, prime knots, determinant-one knots and determinant-one primes**. The constants can depend on the population. The two real roots are $\pm\rho$ with $\rho=1.15096\ldots$, so the Mahler measure of $V_K$ is at least $\rho^{2\tau N}$ outside the same exceptional set. [Pages 2–3](jones-moment-26/integral-factors.pdf#page=2) also give linearly many sign changes among exponentially large coefficients.

The [construction on pages 3–6](jones-moment-26/integral-factors.pdf#page=3) explains why the factor survives every knot closure. A two-string tangle drawn with 35 crossings forces the factor in both bracket coordinates. Disjoint copies supply further powers. The counting argument finds linearly many copies in almost every knot type. A minimum diagram need not display them.

The theorem allows any fixed finite selection of $P_n(t)=1+t^2-t^{n+1}$ and their reciprocals for $n\ge5$ coprime to six. In particular, **every fixed open disk meeting the unit circle** contains two fixed points, one on each side of the circle, that are high-multiplicity zeros for almost every knot in the chosen population.

One can first restrict the determinant-one populations by any **fixed finite** list of tests $V_K(s)=1$ at complex roots of unity or units of finite commutative rings. The factor theorem then uses indices $n$ in a progression determined by the list. The particular index $n=5$ need no longer be available.

## How rare can counterexamples be?

Let $U_N$ count nontrivial knots with $V_K=1$ and $A_N$ count nontrivial knots with $\det K=|V_K(-1)|=1$. Both counts **include composites**. Every knot counted by $U_N$ is counted by $A_N$. [Paper VII, Theorems 1–2](jones-moment-25/all-knots.pdf#page=1) gives

$$
1<\Lambda=\lim_{N\to\infty}A_N^{1/N}<\infty,
\qquad
\frac{U_N}{A_N}\le e^{-bN}
$$

for some $b>0$ and every sufficiently large $N$. The bound even holds if the numerator counts determinant-one knots whose sum of absolute Jones coefficients is less than $e^{aN}$ for a suitable $a>0$. [Paper V](jones-moment-23/exponential-gap.pdf#page=1) proves the prime version. The extension to composites avoids assuming additivity of crossing number.

**What would settle detection?** By multiplicativity, the Jones polynomial of each prime factor of a counterexample would be a Laurent unit $\pm t^j$. For every knot $J$, the identities $V_J(1)=1$ and $V'_J(1)=0$ force such a unit to equal one. One such prime $P$ would give distinct connected powers, with the first $\lfloor N/c(P)\rfloor$ powers all counted by $U_N$. Consequently

$$
\text{Jones detects the unknot}
\quad\Longleftrightarrow\quad
\liminf_{N\to\infty}\frac{U_N}{N}=0.
$$

Even a polynomial upper bound on $U_N$ would prove **finiteness of the prime exceptions**. Exactly $s>0$ prime exceptions give $U_N=\Theta(N^s)$, while infinitely many force growth faster than every fixed power of $N$. See [Paper VII, page 22](jones-moment-25/all-knots.pdf#page=22). The exponential bound on the fraction still allows all the connected powers of a single exception.

## What can a finite test certify?

* **An individual polynomial.** [Paper VI, Theorem 6](jones-moment-24/jones-jets.pdf#page=11) shows that if $V_K\ne1$, its first Taylor disagreement with $1$ at $t=1$ occurs in degree strictly below $0.968\,c(K)+2$. For $c(K)\le1000$, agreement through degree 968 certifies $V_K=1$. With coefficient norm at most ten, degree 68 suffices [by Table 1](jones-moment-24/jones-jets.pdf#page=13). Identifying the knot still requires detection.
* **Where agreement first fails.** In the determinant-one population, for every integer $2\le d\le\gamma\log N$ and a suitable $\gamma>0$, the number with first disagreement in degree $d$ has the full exponential growth rate $\Lambda$. Even one common polynomial for each $N,d$ suffices. See [Paper VII, Section 8](jones-moment-25/all-knots.pdf#page=20) and the [prime version in VI](jones-moment-24/jones-jets.pdf#page=1).
* **Many evaluations can agree.** For every even $m\ge2$ and every sufficiently large $N-m$, at least $1.71^{N-m}$ distinct determinant-one prime types through $N$ share one polynomial $W\ne1$ with $W\equiv1\pmod{t^m-1}$. All pass the test at every $m$th root of unity. The polynomial may depend on $N,m$. See [Paper IV, Theorem 3](jones-moment-22/ordered-products.pdf#page=2).
* **An obstruction for every candidate.** [Note 17](jones-moment-17/curvature17.pdf#page=16) forces a hyperbolic piece in the double branched cover of each nontrivial prime factor of any counterexample. The [crossing experiment](jones-moment-26/census.md) checked one minimum diagram per listed prime of determinant one and zero curvature. It found a crossing with a finite-field obstruction in all 11 qualifying diagrams through 18 crossings and in 41 more from a partial scan at 19. The count depends on the census and screening procedure. A proof that every such prime has even one diagram with such a crossing would settle detection.

## The distribution papers

The title links to each paper's directory with its source, calculations and review notes.

| Paper | Main step | PDF |
| --- | --- | --- |
| I | [Seifert genus and insertion of distinguishable tangles](prime-jones-distribution/) | [PDF](prime-jones-distribution/prime-jones-distribution.pdf) |
| II | [Divisibility of Jones values on primes in all genera](jones-moment-20/) | [PDF](jones-moment-20/jones-all-genera.pdf) |
| III | [Pointwise estimates with a fixed crossing allowance](jones-moment-21/) | [PDF](jones-moment-21/fixed-fields.pdf) |
| IV | [Ordered sums and large sets sharing a Jones polynomial](jones-moment-22/) | [PDF](jones-moment-22/ordered-products.pdf) |
| V | [Exponential rarity for primes at the same crossing bound](jones-moment-23/) | [PDF](jones-moment-23/exponential-gap.pdf) |
| VI | [Prescribing the first nonzero Taylor coefficient and certifying equality](jones-moment-24/) | [PDF](jones-moment-24/jones-jets.pdf) |
| VII | [Growth rates and exponential rarity including composites](jones-moment-25/) | [PDF](jones-moment-25/all-knots.pdf) |
| VIII | [Repeated integral factors, zeros and coefficient growth](jones-moment-26/) | [PDF](jones-moment-26/integral-factors.pdf) |

## Earlier results and supporting arguments

| Note | Papers and proofs |
| --- | --- |
| [08](jones-moment-08/) | [Jones units as companions of prime knots](jones-moment-08/companions.pdf) |
| [09](jones-moment-09/) | [Testing a tangle with one knot](jones-moment-09/closures.pdf) |
| [10](jones-moment-10/) | [Knot composition under a change of cut](jones-moment-10/composition.pdf) |
| [11](jones-moment-11/) | [Prime approximations to a given knot](jones-moment-11/approximation.pdf) |
| [12](jones-moment-12/) | [What one crossing can change](jones-moment-12/descent.pdf) |
| [13](jones-moment-13/) | [One root of unity for long connected sums](jones-moment-13/levels.pdf) |
| [14](jones-moment-14/) | [Zeros in large colors](jones-moment-14/zeros.pdf) and [summands](jones-moment-14/summands.pdf) |
| [15](jones-moment-15/) | [Fixed braid index](jones-moment-15/matrices15.pdf), [satellites](jones-moment-15/satellite15.pdf) and [products](jones-moment-15/products15.pdf) |
| [16](jones-moment-16/) | [Signed checkerboard constraint](jones-moment-16/constraint.md) and [three-strand twists](jones-moment-16/three-strands.md) |
| [17](jones-moment-17/) | [Geometry of hypothetical counterexamples](jones-moment-17/curvature17.pdf) |
| [18](jones-moment-18/) | [Exponentially many prime neighbors one crossing change away with the same determinant](jones-moment-18/fillings18.pdf) |
| [19](jones-moment-19/) | [Counting primes after finitely many Jones tests](jones-moment-19/markers19.pdf), precursor to Paper I |

## Status and reproducibility

These are research drafts with internal model reviews and computational checks. They have no claim of external peer review or formal verification. The [review of VIII](jones-moment-26/referee.md) describes its dependencies. The [additional coefficient estimates](jones-moment-26/sign-audit.md), [arithmetic](jones-moment-26/arith.md) and [geometric investigations](jones-moment-26/geo.md) are separate from the integrated paper.

From `Detection_9` in a checkout of the repository, verify the collection and replay the checks for the distribution papers using Bash, Python 3.10 or later, `sha256sum` and `cmp`.

~~~sh
set -eo pipefail
sha256sum --check --quiet SHA256SUMS
for d in prime-jones-distribution jones-moment-20 jones-moment-21 jones-moment-22 jones-moment-23 jones-moment-24 jones-moment-25
do
    (cd "$d" && python3 -IB check.py | cmp - check.txt)
done
cd jones-moment-26
python3 -IB verify_factors.py | cmp - factors-check.txt
python3 -IB check_cuts.py
python3 -IB census.py
~~~

The last command replays the retained diagrams. [Census instructions](jones-moment-26/census.md) describe the external data for a full scan. Compile each paper from its own directory with three passes of `pdflatex`. The overview's local PDF links work in a compatible reader with the directory structure preserved.

The [supporting notes](support/) supply earlier arguments cited from Trial 03 and Note 07. Cross-references and script paths have been adjusted to this repository. Checkpoints omit private session metadata. Historical review hashes refer to the snapshots examined at the time. The [collection manifest](SHA256SUMS) records the files in this edition.
