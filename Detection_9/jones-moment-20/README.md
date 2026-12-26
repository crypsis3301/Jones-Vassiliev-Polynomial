# Divisibility of Jones values on prime knots

[All-genus paper](jones-all-genera.pdf) · [LaTeX source](jones-all-genera.tex) · [Standalone paper I](../prime-jones-distribution/prime-jones-distribution.pdf) · [Source of I](../prime-jones-distribution/prime-jones-distribution.tex) · [Research checkpoint](STATE.json)

## Main result

For each crossing bound $N$, count each oriented nontrivial prime type once in the oriented three-sphere, using its minimum crossing number. Let $P_N(S)$ count those with determinant one and Jones value one at every argument of a fixed finite list $S$ of complex roots of unity or units of finite commutative rings with identity. The empty list imposes only determinant one. Let $U_N$ count the prime knots whose ordinary normalized Jones polynomial is identically one.

[Theorem 1](jones-all-genera.pdf#page=1) gives two conclusions in **all genera**. For every positive integer sequence $g(N)$ tending to infinity, however slowly,

$$
\lim_{N\to\infty}\frac{U_N}{P_{N+g(N)}(S)}=0.
$$

This is a pointwise limit. Only the denominator gets extra crossings. For example $g(N)=\lceil\log\log N\rceil$ works for all sufficiently large $N$. There is no monotonicity assumption. When both counts stop at $N$, the estimate is

$$
\frac{1}{X}\sum_{N=1}^X \frac{U_N}{P_N(S)}
=O_S\left(\frac{1}{\log\log\log X}\right).
$$

Each budget receives equal weight in this mean. Use zero for empty ratios. Paper I required a diverging genus cutoff for its zero-mean result. The present paper treats all genera together in both counts.

For determinant one alone, both conclusions hold if we count every determinant-one prime whose $V_K(-2)$ has numerator indivisible by $11$. We may even allow up to any fixed number of factors of $11$. This larger set has at least exponentially many members through $N$ for all large $N$. Thus an argument that only uses this finite evaluation condition cannot force finiteness of Jones units.

## Proof map

* [Theorem 3](jones-all-genera.pdf#page=3) gives a geometric finiteness theorem. If for each $k$ there is a bound on the number of inequivalent systems of $k$ admissible arcs in one diagram, only finitely many prime types can occur. One equivalence must match the whole system. The result requires neither determinant one nor any Jones conditions.
* [Proposition 6](jones-all-genera.pdf#page=9) bounds the number of JSJ pieces using ordered lists of at most four arcs. A compactly supported relative class locates a chosen piece on a triangle of the diagram. Comparing the two ends of its turn separately controls branching even when symmetries permute companion pieces.
* [Proposition 9](jones-all-genera.pdf#page=13) uses additional marked arcs to bound the generator labels and the number of presentations after setting the cube of a meridian equal to the identity. The threefold cyclic branched cover bounds how many oriented prime types each group can represent.
* [Proposition 11](jones-all-genera.pdf#page=16) extends the insertion argument of paper I. If the valuation is below $h$, at most $h-1$ old terminal balls can be mistaken for the $k$ new ones. The multiplicity is at most $\binom{k+h-1}{k}$. [Lemma 12](jones-all-genera.pdf#page=16) gives exponential growth using two distinguishable choices of the inserted tangle.
* [Theorem 13](jones-all-genera.pdf#page=17) gives a pointwise upper bound of order $h^4/\min\{\log s,\log\log N\}$ for the count of survivors through $N$ with valuation below $h$, divided by $P_{N+s}(S)$. The constants are uniform in integers $h\ge1$ and sufficiently large $s,N$ for fixed tests and markers. Equation (16) on [page 18](jones-all-genera.pdf#page=18) counts only arc systems up to size $L$. Choosing $CL\le s$ fits all insertions within the available crossings. At equal bounds the mean estimate above still holds with valuation threshold $\lfloor(\log\log X)^\delta\rfloor$ for every fixed $0<\delta<1/4$.
* [Section 7.2](jones-all-genera.pdf#page=19) gives a consequence for individual budgets. For any fixed $\varepsilon>0$ there is an integer $s$ such that $U_{N-s}/P_N(S)\le\varepsilon$ for every sufficiently large $N$. If the share at such an $N$ is at least $2\varepsilon$, then at least half of the prime units through $N$ occur in the last $s$ crossing levels.
* [Theorem 14](jones-all-genera.pdf#page=20) gives infinitely many suitable primes for each fixed rational argument other than $0,1,-1$. The primes can depend on the argument and the original tests. Any fixed finite collection of the resulting divisibilities holds together with probability tending to one under the averaging in Corollary 2.

Pointwise convergence with a fixed crossing allowance, including zero, remains open. The proof also leaves finiteness of prime Jones units and unknot detection open. The comparison class inherited from previous rounds is unchanged. No additional crossing number or reduced mod-two Khovanov rank has been excluded for an actual Jones unit.

## Reproducing the checks

Both papers compile from their own single TeX file with pdfLaTeX and the indicated packages. From this directory, run

```sh
sha256sum --check SHA256SUMS
python3 -I check.py | cmp - check.txt
mkdir -p build
for pass in 1 2 3
do
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory=build jones-all-genera.tex
done
```

[The arithmetic check](check.py) uses Python 3.9 or newer and the standard library. The [recorded output](check.txt) includes 27 examples covering positive, negative and reciprocal arguments, and exact checks on the counting weights for $1\le h,k\le64$. The calculations do not certify the topological proof. The two PDFs, sources, and scripts are paired with the reviews in the local archive.

## Review and scope

The integrated source is the current version. The intermediate research notes record earlier arguments with different constants, in particular nine or five arc entries and a fourth-power group relation. The final paper uses four entries for the JSJ bound and a third-power relation. It uses additional anchors in the presentation argument. No universal bound of four on the size of every system used in that argument is asserted.

[Piece localization](treecheck.md), [rigidity and the covering group](rigid-review.md), [valuation and counting](dist-review.md), [four-entry estimate](quant-review.md) and [rational evaluations](rational-review.md) received separate model checks. Two fresh manuscript reviews covered [the geometric proof](manuscript-review.md) and [the counting and arithmetic](last-review.md). The [review of the pointwise revision](pointwise-review.md) checks the truncated sum, the allowance, the sharper mean and the conclusion about the last crossing levels. The earlier reviews refer to the preceding version of the mean estimate. This work has no external peer review or formal proof certificate. No claim of priority is made.

The original [research target](target.md) and [round selection](selection.md) accompany the [checkpoint](STATE.json). The separate fixed-cost argument in [triples.md](triples.md) and possible smaller list bounds are outside the paper and remain exploratory.
