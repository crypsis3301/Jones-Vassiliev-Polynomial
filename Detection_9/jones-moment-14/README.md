# Note 14. Zeros, divisibility and Jones detection

Two global results address different parts of the same question. What information survives if we start with a hypothetical Jones unit and try to produce more of them? Throughout, a unit means $V_K=1$ for a classical knot in the three-sphere. Neither paper proves detection, constructs a counterexample or proves finiteness of the prime exceptions.

## 14A. A lower bound in every large color

[Paper](zeros.pdf) · [TeX](zeros.tex) · [included TeX section](analytic.inc)

Let $J_n$ be reduced and zero framed, indexed by dimension, so $J_2=V$. Discard powers of the variable when counting roots, and keep multiplicities.

**[Theorem A](zeros.pdf#page=1).** Either every color is one or, for some $c>0$ depending on the knot, every sufficiently large $n$ has at least $cn$ roots $\alpha$ satisfying $|\log|\alpha||\ge c/n$. In particular the multiplicative Mahler measure has lower limit strictly greater than one in the second case. A subsequence with only $o(n)$ off-circle roots forces the entire colored sequence to be trivial.

* [Pages 2–5](zeros.pdf#page=2) prove a dichotomy by interpolation in $q^n+q^{-n}$. A single finite integral polynomial gives all colors, or the spans grow quadratically in every residue class. In the latter case the sorted quadratic coefficients on a common period $b$ satisfy $s_i\ge i/b$.
* [Pages 6–11](zeros.pdf#page=6) average logarithms on the grid where $J_n$ is exactly one. The order-two moment controls the errors at $1$. In the quadratic case a weight on off-circle roots has order exactly $n^2$. At least linearly many displaced roots lie within $O_K(1/\sqrt n)$ of one.
* [Pages 12–17](zeros.pdf#page=12) consider a **fixed product** $P$ obtained as a connected summand after disk twists from $K$ at unbounded orders. The complement, disks and widths may vary. The noncyclotomic part of every color of $P$ divides that color of $K$. Only boundedly many factors of $P$, in terms of $K$ alone, can have infinite Habiro expansion or nontrivial third color. This bound counts factors present together. It does not count all types attainable separately.
* [Pages 17–18](zeros.pdf#page=17) explain the consequences for units. A nontrivial knot with trivial third color would give at least $2^{N/4-o(N)}$ prime Jones units through $N$ crossings by [Trial 24](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/9886e08473f894aaa4a4941c458e15037a510631/Detection_7/jones-trial-24/mixed.md) and [Trial 16](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/9886e08473f894aaa4a4941c458e15037a510631/Detection_6/jones-trial-16/satellite.md). Unless that lower rate holds, the preceding bound covers **all nontrivial factors**. A finite nonempty list of prime units makes the root lower bound uniform over all nontrivial units, multiplied by the number of prime factors.
* [Pages 19–24](zeros.pdf#page=19) improve the localization to $O_K(1/n)$ when the Alexander polynomial is nontrivial. On any scaled disk reaching beyond a pole of the reciprocal Alexander function the maximum of the colored Jones polynomial grows at least exponentially.
* [Pages 25–28](zeros.pdf#page=25) give an obstruction to a proposed upper estimate. A formal sequence can be one through any fixed initial stretch of colors and satisfy the integral expansion, recurrence property, loop rationality, moment and grid conditions used here, yet have quadratically many displaced zeros and logarithmic Mahler measure of order $n$. No realization by a knot is claimed.

## 14B. Recovering connected summands from finite counts

[Paper](summands.pdf) · [TeX](summands.tex)

**[Theorems 1 and 2](summands.pdf#page=2).** For each finite group prescribe the image of a positive meridian and count homomorphisms to that group. Divisibility of the counts of $K$ by the counts of $P$ in every test recovers prime multiset inclusion, allowing any individual factor to be replaced by its reversed mirror. Keeping the longitude image in the integral group ring gives exact oriented summand inclusion. Quotients need not be compatible across tests.

The complete argument first proves these tests for the corresponding marked profinite types. The passage to ordinary oriented knot types in [Section 8](summands.pdf#page=14) uses the recognition results of [Biswas and Singh](https://arxiv.org/abs/2610.13260) and [Xu](https://arxiv.org/abs/2608.07350). These preprints are external inputs. The marked result also uses the profinite JSJ results specified in the paper.

**[Corollary 9](summands.pdf#page=15).** If a fixed summand can be extracted by twists at orders cofinal under divisibility, it is already present, subject to those recognition inputs. Cofinality means that every integer divides some successful order. This covers every unbounded subsequence of factorials. Unbounded prime orders are a different question, addressed by the weaker restrictions in 14A. A single order suffices for any given finite list of proposed summands. In particular this obstructs descent from a prime to any knot of smaller crossing number other than the unknot.

The [trefoil calculation](summands.pdf#page=3) uses an explicit finite test, independently of geometric recognition. It excludes a right-handed trefoil summand after any sequence of twists with counts divisible by 30 from every connected power of its reversed mirror.

## Next experiment on ordinary units

[Pages 29–30](zeros.pdf#page=29) ask whether all knots satisfy

$$
 M(J_3(K)) \le \sum_i a_i^2,\qquad V_K(q)=\sum_i a_iq^i .
$$

This is an open test. It would force $J_3=1$ for every unit by the order-two cancellation. Hence a nonempty set of prime exceptions would have to grow at least at the exponential rate in 14A. The question is motivated by the actual two-parallel minus its trivial summand. The model on page 25 with $b=2$ fails the inequality.

Run `python3 -I braids.py` for the exact pilot [output](braid-results.txt). It verifies the upper bound on 5,150 braid presentations of knots. Repetition of knot types is allowed. Of these, 5,032 pass by the coefficient two-norm and the other 118 after one root squaring. Neither numerical root location nor floating point is used.

## Verification

The proofs received independent model reviews of the steps and the applications of external sources. This is neither formal proof checking nor external peer review. The computations are supplementary finite checks. The papers and their statements take precedence over the exploratory and referee notes. The original Jones repository was held fixed at `9886e08473f894aaa4a4941c458e15037a510631`. No priority claim is made.

Run `python3 -I verify.py` for the exact polynomial identities in the sample, twist parities and the trefoil example. [Expected output](verification.txt). To build the two papers, keep `analytic.inc` with `zeros.tex`, then run the following in a working copy with TeX Live.

```sh
pdflatex -halt-on-error zeros.tex
pdflatex -halt-on-error zeros.tex
pdflatex -halt-on-error summands.tex
pdflatex -halt-on-error summands.tex
```
