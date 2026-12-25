# Jones coefficients and counts of distinct knots

[Proof note](transfer.pdf) · [LaTeX](transfer.tex) · [Recorded checks](verification.txt) · [Research state](STATE.json)

We count oriented classical knot types in the three-sphere. Distinct mirrors and reversals count separately. A unit means $V_K(t)=1$ in the normalization $V_U=1$. The number $q$ of nontrivial oriented prime units can be zero, finite positive or infinite. **This draft does not decide which possibility occurs.**

## Short intervals and the next problem

Let $B_N$ count distinct units through minimum crossing number $N$, including the unknot. Theorem 8 proves, for every sequence of positive integers $s$ tending to infinity with $s/N$ tending to zero,

$$
\liminf_{N\to\infty}\frac{N}{s}\frac{B_N-B_{N-s}}{B_N}=q.
$$

For finite $q$ this is also convergence in natural density. For infinite $q$ the ratio tends to infinity. No additivity of crossing number is assumed. The lower bound uses translations of multiplicity vectors and a bounded lattice correction in the Brunn–Minkowski inequality. A formal example in Section 15 shows why a pointwise limit would need more information.

Theorem 10 on page 12 gives the same result with a positive sum over **all** knot types. In both sums use the same $n_N=256[2(N+1)]^6$ and weight $\exp(-n_N p_{n_N}(K)^2)$ from Section 11. Use only positive costs in the cumulative sum and add one separately for the unknot.

Take $s=\lceil\log N\rceil$. The next problem is to bound the weighted interval sum by $C(s/N)$ times the cumulative mass on an unbounded sequence of budgets. Any fixed finite $C$ proves prime finiteness. A constant strictly below one proves detection. An absolute exponential count leaves the denominator uncontrolled.

## Other results and limitations

* **Theorem 1, pages 1–8.** Give equal weight to the distinct types admitting a single diagram with at most $N$ crossings and Seifert-algorithm genus at most $g$. If $N\ge24g$ and $2\le d\le\lfloor\sqrt{g/\lceil\log_2(4g)\rceil}\rfloor$, the proportion with any prescribed Taylor coefficients of $V_K(e^u)$ in orders 2 through $d$ is at most $e^{Cg}N^{1-d}$. At the largest such order the bound beats every inverse power when $g$ tends to infinity and $g\log g=o((\log N)^2)$. Choosing $g=\lfloor(\log N)^{3/2}\rfloor$ gives one exhaustion of all knots. This is a two-budget distribution.
* **Theorem 13, pages 14–16.** Assuming $0<q<\infty$, an arbitrarily large fraction of the interval units can be grouped into families sharing a reduced prime shadow, for a set of budgets of natural density one. Each member has exponentially many assignments in $s$. The construction uses two spare crossings, so these assignments are not minimum diagrams.
* **Theorem 14, pages 17–24.** For some $b>0$ the series of $(9.4)^{-c(K)}\exp(b\log^2(2+c(K)))$ over all units converges. A refined plane-tree count improves the numerical base from 9.456. Higher Jones coefficients yield a further saving at the radius of the determinant-one description series. That series can overcount knot types. No matching growth rate for knot types is asserted.
* **[Supplement](relative.md).** A separate estimate bounds the number of unit assignments on a shadow in terms of interlacement twin classes. Its letter $q$ denotes the number of classes. The fraction among minimum assignments on an arbitrary shadow remains open.

## Verification and provenance

The two earlier papers are in sibling folders. References in the PDF point to project revision `1cef0bf04425265b9c0c4023190469d831350e9f`. The earlier papers supply inputs to the new proofs. Preliminary working notes in the research directory are superseded by the paper. The results are research drafts with independent internal checks, pending external review.

From the jones-moment-03 directory run

```sh
python3 -IB check_jets.py
python3 -IB check_arm.py
python3 -IB enumerate.py
python3 -IB check_windows.py
pdflatex -halt-on-error -interaction=nonstopmode transfer.tex
pdflatex -halt-on-error -interaction=nonstopmode transfer.tex
```

The check programs use the Python standard library. Keep the sibling jones-moment-01 folder in place for the tree recurrence. The first program tests the bracket differences, polynomial elimination and interpolation. The second tests cyclic closures, traversal, example Fox systems and the switched arms. The third verifies the numerical bound with rational arithmetic. The last tests translation and lattice corrections on a formal nonmonotone cost and reconstructs constant-cost intervals in the one-generator example. Those examples supply no knot data. None of the finite tests extrapolates a limit or establishes the value of $q$.
