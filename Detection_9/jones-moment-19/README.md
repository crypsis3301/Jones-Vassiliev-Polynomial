# Note 19 — Counting prime knots after finitely many Jones tests

[Research paper](markers19.pdf) · [TeX source](markers19.tex) · [Checkpoint](STATE.json) · [Original target](target.md) · [Strategy at the start of the round](selection.md)

## What changed

The count is over **distinct oriented nontrivial prime knot types**, each counted once by minimum crossing number $c(K)$. The genus $g(K)$ is the actual Seifert genus. The output knot determines the input knot and every insertion site with its multiplicity. This resolves the loss from counting different diagrams or different sites that represent the same type. The argument does not require crossing number additivity or an asymptotic formula for the number of prime knots.

Write $P_N$ for the number of determinant-one primes through $N$ crossings which agree with the unknot at any fixed finite list $S$ of ordinary Jones evaluations. The arguments can be complex roots of unity or units in finite commutative rings. Take the empty list to count all determinant-one primes. Write $U_N$ for the number of prime knots through $N$ with $V_K=1$ and $U_N(G)$ for those also satisfying $g(K)\ge G(N)$.

* [Theorem 1](markers19.pdf#page=1) gives, for **every** $G(N)\to\infty$, however slowly,

$$
 \lim_{X\to\infty}\frac1X\sum_{N=1}^X \frac{U_N(G)}{P_N}=0.
$$

  There is no genus condition in the denominator. The same holds with all prime knots in the denominator. Empty ratios are zero. The mean is over cumulative crossing budgets with equal weight for each budget. This also gives convergence to zero in natural density. Pointwise convergence remains open.

* For all genera together the [upper Cesàro mean](markers19.pdf#page=17) of $U_N/P_N$ is at most $1-e^{-bC}<1$, where $\log P_N\le bN$ when $P_N>0$ and $C$ is the insertion cost below. Both bounds hold even for the larger numerator obtained by replacing $V_K=1$ with membership among the survivors and $V_K(-2)\ne0$ modulo a suitable prime $m>3$. For the empty list take $m=11$.
* [Corollary 5](markers19.pdf#page=18) bounds a positive moment of $4g-2$ relative to $P_N$ outside any prescribed positive upper density of exceptional budgets. Its exponent depends on that allowance and the test list.
* [Theorem 6](markers19.pdf#page=22) allows varying the tests. Write $P_{r,N}$ for the number of determinant-one primes through $N$ with $V_K\equiv1$ modulo $t^r-1$. Even the mean of $\max_{1\le r\le h(N)}U_N(G)/P_{r,N}$ tends to zero if $h(N)=o(\log\log G(N))$ and $h(N)\ge1$. This includes any list at each budget whose arguments all satisfy $t^r=1$ for a common $r\le h(N)$. Joint tests at different orders need a common exponent, for instance their least common multiple.
* [Corollary 7](markers19.pdf#page=23) identifies what could sustain a positive upper mean for the full ratio. A single fixed genus would have to contribute a positive upper mean even after imposing one simultaneous exponential bound on the number of distinguishable systems of arcs at **every** additional crossing cost.

These estimates leave open whether there is any nontrivial Jones unit, whether there are finitely many prime examples, and whether the all-genus fraction has mean zero. The comparison class of Note 14 and the additional restrictions through Note 18 are unchanged. We have no new specimen separating the entire comparison and no new excluded value of crossing number or reduced mod-two Khovanov rank.

## The finite inequality

Let $\mathcal B$ be the survivors with the nonzero extra evaluation, and $B_N$ their cumulative count. With $s_K=\lceil\log_6(4g(K)-2)\rceil$, [Theorem 2](markers19.pdf#page=2) gives

$$
 P_N-B_N\ \ge\
 \sum_{K\in\mathcal B}\sum_{\substack{k\ge1\\ c(K)+Ck\le N}}
 \binom{s_K+k-1}{k}.
$$

1. [Pages 3–9](markers19.pdf#page=3) construct a symmetry-invariant function on the exterior group, with defect at most one and value $4g-2$ on the longitude. Crossing intervals and face diagonals give a matrix of short relations. Its determinant bound supplies at least $s_K$ inequivalent nonperipheral arcs, called tethers, in one minimum diagram.
2. [Pages 10–16](markers19.pdf#page=10) replace any multiset of these sites by tangles that preserve all old tests and the determinant. Each output is prime and vanishes at the fresh evaluation. The toric decomposition of the knot orbifold identifies the inserted balls. The homology of their covers recovers the old filling slopes and hence the input knot with its entire system of tethers. Thus distinct inputs and multisets give distinct output types.
3. [Pages 17–18](markers19.pdf#page=17) convert the injection into estimates at the same crossing cutoff. [Pages 19–21](markers19.pdf#page=19) give cost $18$ for determinant alone, a shorter general correction and cost $22D+9$ for common even crossing period $D$ when free to choose the fresh evaluation.

## Next experiment

Try to rule out the population in Corollary 7. A sufficient result would be that the number of inequivalent nonperipheral sites of a fixed additional cost tends to infinity along prime units of increasing crossing number. The corollary also allows the use of whole configurations when individual sites are equivalent. Compare pairs or triples with one arc held fixed, recording their positions relative to that arc and the relations coming from adjacent regions. Test whether bounding these data bounds the possible knot exteriors, or whether twisting and symmetries in satellite pieces can hide arbitrarily many repetitions. The central gap is proving this growth or using the Jones condition to control the repetitions. A finite set of units or an infinite set of zero mean share would still require a separate detection argument.

## Review and supplemental work

The paper is the integrated version. Intermediate notes and reviews refer to the drafts they checked. Some estimates were subsequently strengthened. Supplemental arguments can reference earlier sibling directories of the prototype.

* The site argument is in [genus.md](genus.md), [genusreview.md](genusreview.md), [arcverify.md](arcverify.md) and the [independent manuscript check](paperaudit.md). The paper uses the base-six estimate.
* The recognition argument is in [zero.md](zero.md), [zeroreview.md](zeroreview.md), [markreview.md](markreview.md) and the [manuscript check](paperend.md). [mark.md](mark.md) is an alternative torsion construction. [density.md](density.md) records an earlier, weaker mean bound.
* The shorter replacements are in [cost.md](cost.md) and [costreview.md](costreview.md). The initial [varying tests calculation](moving.md) was improved in [linear.md](linear.md) and [movingreview.md](movingreview.md). The last review includes the argument with increasing runs used on page 22. The [final checks](finalchecks.md) cover that argument and Corollary 7.
* The [crossing exterior calculations](cross.md) and [review](crossreview.md) study actual crossings under the stated alternative concerning exponential growth with bounded bridge number. A separate [check of the two-factor argument](pairreview.md) verifies the following unconditional obstruction. For a two-string tangle with a Jones-unit cap, a second rational unit filling forces its normalized through coefficient to be irreducible if nonmonomial. Hence a stack of such tangles with at least two nonmonomial factors has just one rational unit slope, the cap.
* The [parallel gluing calculation](cover.md) and [review](coverreview.md) provide restrictions under the earlier branched-cover hypotheses and a congruence for even-winding satellites of companions with equal Jones polynomials. The proof concerning invariant seams is restricted to two fixed Seifert vertices with at most one cone each. The broader exclusion in the initial draft was unjustified.
* [Exploratory work](explore.md) on formal compositions is preliminary and unused. The paper does not depend on the crossing or parallel gluing supplements.

The independent reviews are model reviews. The paper has no external peer review or formal proof certificate. No priority claim is made.

## Reproduction

From this directory, use Python 3.9 or newer with its standard library and a TeX installation with pdfLaTeX, TikZ, mathpazo and the packages listed in the preamble.

```sh
sha256sum --check SHA256SUMS
python3 -I verify19.py | cmp - verify19.txt
python3 -I triple19.py | cmp - triple19.txt
mkdir -p build
for pass in 1 2 3
do
    pdflatex -output-directory=build -interaction=nonstopmode -halt-on-error markers19.tex
done
```

[verify19.py](verify19.py) checks bracket and slope arithmetic on examples and the linear correction for 512 even periods through 1024. [triple19.py](triple19.py) repeats the finite calculation for the earlier three-factor proof. [Output for the insertions](verify19.txt) and [output for three factors](triple19.txt) are included. The scripts check arithmetic only. They do not verify the topology. The PDF build can have different timestamps.
