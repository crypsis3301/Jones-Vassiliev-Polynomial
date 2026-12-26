# Prime knots with prescribed Jones coefficients

[Paper VI](jones-jets.pdf) · [LaTeX](jones-jets.tex) · [Paper V](../jones-moment-23/exponential-gap.pdf) · [Paper IV](../jones-moment-22/ordered-products.pdf)

## How close is a long agreement to detection?

Write $V_K(1+s)=1+a_2s^2+a_3s^3+\cdots$. Suppose we compare oriented nontrivial prime types through minimum crossing number $N$. Take all primes, or take determinant-one primes and optionally impose any fixed finite list of the evaluations in [Section 1](jones-jets.pdf#page=1). Let $\lambda$ be the exponential growth rate for the chosen population.

* [Theorem 1](jones-jets.pdf#page=1) gives a constant $\gamma>0$ such that for **every** integer $2\le d\le\gamma\log N$ there are $\lambda^{N-o(N)}$ types with first nonzero $a_j$ at exactly $j=d$. One common Jones polynomial, mutation class after forgetting orientation, and minimum crossing number selected through $N$ suffice. The polynomial may change with $N,d$. The result also holds for the first disagreement with each target of sublinear crossing number passing the same tests.
* [Corollary 2](jones-jets.pdf#page=2) restricts the denominator from Paper V to primes also agreeing with the unknot through $\lfloor\gamma\log N\rfloor-1$. Within those primes, the proportion with $V_K=1$ remains exponentially small. More generally the same is true of coefficient norm below $e^{aN}$ for some $a>0$. Full exponential rate does not imply positive density.
* [Theorem 6](jones-jets.pdf#page=11) works on all knots, including composites. If $V_K\ne V_P$, its first Taylor difference from $V_P$ occurs in degree strictly below $0.968\,c(K)+\mathrm{span}(V_P)+2$. [The table](jones-jets.pdf#page=13) gives sharper finite cutoffs for the unknot comparison. Through 1,000 crossings, agreement through degree 968 forces the polynomial to be one. Under a coefficient norm bound of ten, degree 68 suffices.

**Jones unknot detection and finiteness of prime exceptions remain open.** Forcing polynomial identity leaves the knot type undetermined. One hypothetical prime exception would supply infinitely many composite powers and is compatible with all the upper bounds here.

## Why the proof works

1. [Section 2](jones-jets.pdf#page=2) inserts a tangle that keeps the order of the prime summands. Each four-crossing layer gains one Taylor order. Either final twist gives the same scalar factor through the chosen degree. Include this factor in the correction.
2. [Section 3](jones-jets.pdf#page=5) uses pure five-strand braids to change a chosen degree with either sign. The change in degree $j$ grows like $n^j$ at crossing cost linear in $n$ for fixed $j$. A commutator identity controls the size and divisibility of later coefficients simultaneously.
3. [Sections 4–5](jones-jets.pdf#page=8) clear the integral coefficients with repeated copies of a multiset. Independent permutations retain the growth rate. There is no assumption of crossing number additivity. The argument uses [Lackenby’s Theorem 1.1](https://arxiv.org/pdf/0805.4706).
4. [Section 6](jones-jets.pdf#page=11) uses orthogonal projection and an exact Gram determinant, then the spanning tree expansion of the Jones polynomial. It is independent of the construction in Sections 2–5.

[Note 11](../jones-moment-11/approximation.pdf) has deeper simultaneous agreement for fixed targets, including all finite type invariants through a power of $N$. VI determines the full population rate and lets us prescribe the first difference at every degree in the stated logarithmic range. No optimality of that range or numerical value for $\gamma$ is asserted.

## Verification and scope

The [closure review](closure-audit.md), [braid review](braid-audit.md), [quantitative review](high-audit.md), [integrated review of Theorem 1](referee.md) and [independent upper bound review](upper-audit.md) take the cited earlier results as inputs. The first theorem's target qualification was repeated in the abstract and statement after the integrated review. The [fixed-order calculation](balance.md) uses the exponential variable $t=e^h$ where the manuscript uses $u=A-1$. The leading terms differ by the corresponding change of variable. The integrated manuscript governs.

The [finite-ring notes](pressure.md) and their [separate audit](rates-audit.md) record a related route via multiplicative groups. The paper does not rely on those notes or on extensions outside the audit's scope. All reviews are independent model checks. There has been no external peer review, formal verification or priority study.

Run the deterministic [finite examples](check.py) with Python 3.9 or later. They check the relative bracket, actual five-strand words, successive cancellations on trefoil data, small Gram determinants and Table 1. They do not verify topology or asymptotics. To build with pdfLaTeX, TikZ and mathpazo, run from the paper folder.

~~~sh
sha256sum --check SHA256SUMS
python3 -I check.py | cmp - check.txt
mkdir -p build
for pass in 1 2 3
do
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory=build jones-jets.tex
done
~~~

[Target](target.md) · [Research choices](selection.md) · [Checkpoint](STATE.json)
