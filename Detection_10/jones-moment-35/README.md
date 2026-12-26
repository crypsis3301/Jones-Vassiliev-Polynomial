# One moving color determines the colored Jones sequence

[Eight-page paper](moving-colors.pdf) · [Standalone TeX](moving-colors.tex) · [Trefoil checks](check_samples.py) · [Output](samples.txt) · [Checkpoint](STATE.json)

Choose any increasing orders $N$ and any primitive $N$th roots $\zeta_N$. Sample the reduced zero-framed Jones polynomial once at each order, in dimension $\lfloor\sqrt N\rfloor$. **If two knots agree at infinitely many sampled orders, their entire colored Jones sequences agree.** No assumption on the Alexander polynomials, braid indices, or arithmetic of the orders is needed.

This result concerns equality of invariants. To conclude unknot detection we would still need to get from $V_K=1$ to the sampling hypothesis, then from equality of the full sequences to equality with the unknot as a knot.

## Results and proof locations

* [Theorem 1 and Corollary 2, pp. 1–2](moving-colors.pdf#page=1) give a sharp growth bound for cyclotomic orders. If a nonzero color-$n$ difference vanishes at a primitive root of order $N$, then $N\le C(K,L)n$. The proof compares the first surviving term in Habiro's expansion with its tails, then uses Galois conjugation to move any proposed zero into an interval free of zeros. One can take **any** $n\to\infty$ with $n/N\to0$ in the exact sampling test. The rate cannot be extended without qualification to linear growth, since $n=N-1$ always gives one.
* [Theorem 4, pp. 2–3](moving-colors.pdf#page=3) recovers every Habiro coefficient by limits at the **principal** roots using $n=\lfloor N^\theta\rfloor$ for fixed $0<\theta<1$. At $\theta=1/2$, any difference of sequences appears at a finite integer power of $1/N$. The extraction subtracts earlier terms with their exact kernels. Replacing the kernels by their leading approximations could introduce rounding errors. This is an infinite-data uniqueness result.
* [Theorem 5, pp. 3–5](moving-colors.pdf#page=3) classifies coincidences at sufficiently large prime powers throughout the color range by finitely many rational slopes and torsion phases. For large primes only the trivial phase remains. The elementary fixed-prime proof is related to [Monsky's theorem](https://scholarworks.brandeis.edu/esploro/outputs/journalArticle/On-p-adic-power-series/9924117679801921). The rationality argument uses integral expansions at different primes.
* [Proposition 7 and Corollary 8, pp. 5–6](moving-colors.pdf#page=5) give a joint Alexander bound on the denominators. If $V_K=1$ and $p\nmid a_4$, the labels giving one at any order $p^r$ are exactly $\pm1,\pm2\bmod p^r$. Here $a_4$ is the fourth Conway coefficient.
* [Theorem 9 and Corollary 10, pp. 7–8](moving-colors.pdf#page=7) are the direct link to the proposed lift. Put $E_K(N)=J_{\lfloor\sqrt N\rfloor}(K;e^{2\pi i/N})-1$. If $V_K=1$ and $J_3(K)\ne1$, then $E_K(N)\sim B N^{-w}$ with $B\ne0$ and $2\le w\le3c(K)-10$. At $a_4\ne0$ we get $w=2$ and $B=-(2\pi)^4a_4$. Thus the universal lift is equivalent to $E_K(N)=o(N^{-(3c(K)-10)})$ along some subsequence for every ordinary unit. The converse uses the [two-sign cable argument of Note 15B](../../Detection_9/jones-moment-15/satellite15.tex#L486), reproduced in the paper.

The missing estimate must go beyond the two explicit factors forced by $V=1$. Those factors alone allow a nonzero $N^{-2}$ term. The first informative analytic target is $E_K(N)=o(N^{-2})$ on ordinary units, equivalent to $a_4=0$ there. The paper gives no such cancellation from ordinary unity. A single prime unit with all colors trivial would pass every test here.

## Other direction examined

For the [conditional surgery approach of Round 34](../jones-moment-34/core.md#5-a-sufficient-geometric-condition-on-the-exterior), there is a useful published input. Suppose a complex geometric character component of a hyperbolic knot contains infinitely many $SU(2)$ characters. The component is invariant under conjugation, since an irreducible complex curve and its conjugate then have infinitely many common points. Both projective holonomies lie on the same component. [Lê and Zhang, Theorem 2.4](https://arxiv.org/pdf/1509.03277#page=10) exclude other projective components with that boundary image, while [Dunfield, Theorem 3.1](https://arxiv.org/pdf/math/9802022#page=15) gives birationality there. After deleting finitely many exceptional points, the peripheral character therefore has a unique projective lift. At nonzero meridian trace the sign of the meridian fixes the special linear lift, since the meridian generates the abelianization.

On this curve the longitude trace is nonconstant by hyperbolic Dehn filling. The adjoint first cohomology has dimension one at the complete lift by [Menal-Ferrer and Porti, Theorems 0.3–0.4](https://arxiv.org/pdf/1001.2242#page=2). On the irreducible locus the jump condition is closed by the cochain minors. Shrinking to a smooth real subarc with nonzero longitude derivative gives dimension one there as well. Such an arc with smooth representatives follows by semialgebraic selection and cell decomposition, since removing finitely many points leaves infinitely many trace values. This supplies the arc in Round 34. Existence of the required real curve is [Chinburg–Reid–Stover Conjecture 1.9](https://arxiv.org/pdf/1706.00952#page=8), and the analytic input in Round 34 remains conditional. Neither issue enters the moving-color theorems.

## Verification and scope

The paper uses [Garoufalidis–Lê, §3 and Theorem 4.2](https://arxiv.org/pdf/math/0508100#page=9) for Habiro's expansion and the quadratic support and exponential norm bounds. Its order bound uses those estimates directly. The [earlier infinite-color determination result of Martel and Willetts](https://arxiv.org/pdf/2112.15204#page=17) concerns full polynomials in infinitely many colors. No claim of bibliographic priority is made.

Separate fresh model reviews checked the universal order bound, the extraction of coefficients, the two prime regimes, the denominator count, the crossing estimate and the final cable argument. A correction restricts the convergence assertion to principal roots. The exact test still holds at any primitive root. There is no formal verification or external peer review.

The script computes the two-strand torus knot by [van der Veen's cabling sum](https://arxiv.org/pdf/0807.2679#page=1), independently of the coefficient proof. For the trefoil convention $V=q^{-1}+q^{-3}-q^{-4}$ it gives $H_1=-q^{-2}$, and the Alexander expansion $1/(1+z)$ gives $H_2(1)=1$, with $z=X+X^{-1}-2$. Thus the weight-one and weight-two limits are $4\pi^2$ and $(2\pi i)^4+2(2\pi i)^3$. The table reports the uncorrected weight-one sequence and, at weight two, the real and imaginary parts after exact lower-kernel subtraction. The prime-power checks omit the zero label because the unreduced quantum denominator vanishes there. The limit table uses decimal arithmetic. Cyclotomic divisibility tests use exact integers.

Run in this directory. The standalone TeX is the concatenation of `moving.tex` and its input `prime.tex`. The two source files preserve the split used for review.

~~~sh
python3 -IB check_samples.py | cmp - samples.txt
sha256sum --check SHA256SUMS
mkdir -p build
for pass in 1 2
do
    pdflatex -halt-on-error -no-shell-escape -interaction=nonstopmode -output-directory=build moving-colors.tex
done
~~~

Baseline is Jones repository revision `86ed3865ded031693776f7a9decb3c9e98f73b95` and prototype drafts through Round 34. All Round 35 work is local.
