# Prime knots passing simultaneous Jones tests

[Paper IX](simultaneous-tests.pdf) · [TeX](simultaneous-tests.tex) · [Checks](binary_check.py) · [Diagram calculations](cycle_check.py) · [Scope](target.md)

**The same prime knots can look like the unknot across a growing collection of tests, even after every common satellite operation.** Fix any $0<\eta<1$. For some $b>0$ and every sufficiently large $N$, there are at least $e^{bN}$ prime knot types $J$ with

$$
(1-\eta)N\le \mathrm{span}_t V_J\le c(J)\le N .
$$

Their Jones polynomials are pairwise distinct and different from one. The following tests all give the unknot answers, simultaneously.

* All finite type invariants through degree $bN$.
* Jones evaluations in any field at all nonzero parameters of multiplicative order at most $b\sqrt N$.
* Jones evaluations at all units of every finite commutative ring with identity of cardinality at most $b\sqrt{N\log N}$.
* Counts of knot group homomorphisms to every finite group whose quotient by its center has exponent at most $b\sqrt N$.

One can first apply **any** common preferred-framing knot pattern $Q$. In that case the comparison is with $Q(U)$. In addition the original Jones polynomials agree with one through Taylor degree $bN$ at both $1$ and $-1$.

## More generally

[Theorem 2](simultaneous-tests.pdf#page=1) starts with **every oriented target knot** $K$. Put $C(K)$ equal to the sum of minimum crossing numbers of its prime factors with multiplicity, with $C(U)=0$. Given $R$ extra crossings, replace $N$ in the test ranges, exponential count and lower span bound by $R$. The upper crossing bound becomes $C(K)+R$. The constants are uniform in $K$. This uses no crossing-number additivity. When the target is prime, $R$ is the additional allowance over its actual crossing number.

The [cyclic construction](simultaneous-tests.pdf#page=2) exposes a cup when one twist block is erased. It travels around the entire cycle and leaves precisely the target. The [product formula](simultaneous-tests.pdf#page=3) makes the first Taylor disagreement explicit. The [binary tangle choices](simultaneous-tests.pdf#page=5) provide exponentially many distinct polynomials. A [final two-string tangle](simultaneous-tests.pdf#page=8) forces large span after discarding at most linearly many choices.

## What changes for detection

[Theorem 13 of An arithmetic of Jones counterexamples](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/86ed3865ded031693776f7a9decb3c9e98f73b95/Detection_7/jones-distribution/jones-arithmetic.pdf) already obtained the two optimal orders for ordinary tests against the unknot. [Note 11](../../Detection_9/jones-moment-11/approximation.pdf) obtained simultaneous satellite comparisons through root orders of size $N^{1/3}$ and finite type degrees of size $N^{0.694\ldots}$, with stronger crossing interval control. IX combines square-root orders and linear degrees with all the other tests, targets that can grow, and pairwise distinct Jones polynomials. [Page 9](simultaneous-tests.pdf#page=9) also permits an adaptive choice of additional orders with bounded total sum.

For the [Note 26 crossing question](../../Detection_9/jones-moment-26/census.md), the examples with target $U$ are determinant-one, zero-curvature primes. **In every diagram, every crossing fails to exhibit a common zero over fields in the size range above.** If a successful crossing must exist, the witness sometimes needs a larger field. See [Corollary 5](simultaneous-tests.pdf#page=10). This leaves the unrestricted crossing question, exact Jones unknot detection and finiteness of the prime exceptions open.

## Evidence

* The [initial argument](cycle.md) was reviewed for [topology](top-review.md), [bracket algebra](alg-review.md) and [multiplicity](free-review.md). The latter gives the shorter affine recursion used in the paper.
* The [manuscript review](referee.md), [test review](tests-review.md), [uniformity proof](uniform-review.md) and [final audit](final-audit.md) address successive versions of the statement. The paper takes precedence over working notes. All are model reviews. There is no external peer review, formal verification or claim of literature priority.
* Separate exploratory notes cover [HOMFLY coefficient sums](explore.md), [growth with irregular prime counts](strategy.md) and [a four-braid construction](synth.md). These are outside the integrated theorem. The scripts in those notes test particular finite calculations.

Run from this directory with Python 3.10 or later, Bash, GNU coreutils and a TeX installation including TikZ and mathpazo.

~~~sh
set -eo pipefail
sha256sum --check --quiet SHA256SUMS
python3 -IB cycle_check.py | cmp - cycle_check.txt
python3 -IB binary_check.py | cmp - binary_check.txt
mkdir -p build
for i in 1 2 3
do
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory=build simultaneous-tests.tex
done
~~~
