# Jones–Vassiliev coefficients and unknot detection

How many coefficients of the Jones–Vassiliev polynomial (JVP) suffice to recognize the unknot? The first two drafts give **sharp cutoffs of four and eight** for specific knot families. The third asks whether counting unknot resolutions on shadow cubes can prove detection in general. The general Jones unknot conjecture remains open.

| Draft | Manuscript | Verification |
| --- | --- | --- |
| [Finite-order tests for Jones triviality and unknot detection](#finite-order-tests-on-shadows) | [PDF](01-limits/JVP_limits.pdf) · [TeX](01-limits/JVP_limits.tex) | [JVP_limit_check.py](01-limits/JVP_limit_check.py) |
| [Connected sums and finite-order Jones detection](#connected-sums-and-cabling) | [PDF](02-connected-sums/JVP_sums.pdf) · [TeX](02-connected-sums/JVP_sums.tex) | [JVP_sums_check.py](02-connected-sums/JVP_sums_check.py) |
| [Unknot faces and the critical Jones series](#unknot-faces-and-the-critical-jones-series) | [PDF](03-critical-series/JVP_critical.pdf) · [TeX](03-critical-series/JVP_critical.tex) | [JVP_critical_check.py](03-critical-series/JVP_critical_check.py) |

Write $U$ for the unknot and $Z_d(K)$ for the condition $u_1(K)=\cdots=u_d(K)=0$ in the [finite expansion](../README.md#the-common-expansion). Equivalently, $V_K(t)$ agrees with 1 modulo $(t-1)^{d+1}$. Vanishing at every order means **Jones triviality**, $V_K=1$. The open question is whether this forces $K=U$.

## Finite-order tests on shadows

**A sharp order-four test (Theorem 7.1).** Suppose the closure of the three-braid $\sigma_1^m\sigma_2^a\sigma_1^n\sigma_2^b$ is a knot $K$. The four exponents can be arbitrary integers. Then

$$
K=U \quad\Longleftrightarrow\quad u_2(K)=u_3(K)=u_4(K)=0.
$$

The exponents $(5,-3,-2,2)$ give $u_2=u_3=0$ and $u_4=12$. Thus order three can miss a nontrivial knot in this family. Without a bound on the number of blocks, no fixed order suffices even for closed three-braids.

**Uniform approximation (Theorem 1.1).** Resolve the crossings of a knot shadow $S$ independently and uniformly. For the resulting knot $K$, the probability of passing the finite test while failing the full Jones test satisfies

$$
\sup_S \Pr_S\bigl(Z_d(K),\,V_K\ne 1\bigr)=O(d^{-1/2}).
$$

The number of crossings is unrestricted. On a shadow of positive diagram genus $g$, the probability that $u_2$ takes any one prescribed value is $O(g^{-1/2})$. Here $g$ is the genus of the surface from Seifert’s algorithm.

**Two geometric consequences.**

- **Seifert graphs (Theorem 4.1).** For $g\ge 1$, Jones triviality requires a nonempty bridgeless set of edges whose absolute signed crossing sum is at most its cycle rank. Testing through order $(4g+1)2^{6g-3}+2g$ decides whether $V_K=1$.
- **Coherent twists (Theorem 6.1).** Choose $r$ crossings whose chords are pairwise noninterlacing. Replace each with a coherently oriented two-strand braid of odd signed exponent. At most $(r+1)!$ exponent vectors give any prescribed JVP list through order $r+1$, independently of the exterior diagram.

## Connected sums and cabling

**A sharp order-eight test (Theorem 4.1).** Put $L_j(K)=[h^j]\log V_K(e^h)$. The additive invariant

$$
\mathcal D(K)=-3L_2(K)-L_4(K)-L_8(K)
$$

is positive on every nontrivial connected sum drawn from the following families and their mirrors, with any number of repetitions. Here $A=\sigma_1$ and $B=\sigma_2$.

- Torus knots.
- Three-strand weaving knots given by closing $(AB^{-1})^n$ for $n\ge 2$ with $3\nmid n$.
- Closures of $A^{1+4k}B^{1-4k}A^{-2k}B^{2k}$ for nonzero integers $k$.

The draft gives a connected sum of **218 knots** with $u_1=\cdots=u_7=0$ and $u_8=-193812$. No test using only the first seven coefficients can distinguish this sum from the unknot.

**The critical probability bound (Theorem 2.1).** Attach the shadow of a closed two-strand braid with $2\ell+1$ crossings to a fixed shadow $S$ by connected sum. Let $Y_\ell$ be the random resolution of the combined shadow and $X$ the random resolution of $S$, using independent fair signs. For every sequence $d_\ell\to\infty$,

$$
\lim_{\ell\to\infty}\sqrt{\ell}\,\Pr\bigl(Y_\ell\ne U,\,Z_{d_\ell}(Y_\ell)\bigr)
=\frac{2}{\sqrt{\pi}}\Pr\bigl(X\ne U,\,V_X=1\bigr).
$$

A single counterexample would give a positive limit on its shadow. Proving that the probability on the left is $o(\ell^{-1/2})$ for every fixed $S$ would settle the conjecture.

**From probability to a deterministic test (Theorem 3.1).** For a finite family containing the unknot, detection through order $d$ on all connected sums is equivalent to finding a linear combination of $L_2,\ldots,L_d$ that is strictly positive on every nontrivial generator. The draft gives an equivalent criterion using the probability of the unknot conditional on passing the finite test.

**Cabling (Theorem 5.1 and Corollary 5.2).** Comparing cabling before and after connected sum gives a sum of squares. With any $\lfloor R/2\rfloor$ distinct windings of at least two, the ordinary JVP lists of two auxiliary knots through order $2R$ agree exactly when every reduced colored Jones polynomial of the original knot agrees with 1 through order $R$. If the Alexander polynomial is nontrivial, a Seifert surface of genus $G$ gives a test using $G$ windings and ordinary order $4G$.

## Unknot faces and the critical Jones series

Let $A_n$ count rooted unknot diagrams with $n$ crossings, $B_n$ count rooted diagrams with $V=1$, and $\alpha$ be the exponential growth constant of $A_n$. The critical question is whether $\sum_{n\ge 0} B_n \alpha^{-n}$ converges. This remains open.

**Counting faces loses an exponential factor (Theorem 2.1).** On a fixed shadow, leave a maximal set of pairwise noninterlacing crossings free and fix the other signs. Count the union of all such faces consisting entirely of unknots. Summed over rooted shadows, this count grows at a strictly smaller exponential rate than $A_n$. The proof exhibits a 12-crossing unknot diagram where every single crossing switch changes the quadratic Jones coefficient.

**An equivalent average (Proposition 3.1).** Sample a rooted unknot diagram uniformly and forget its crossing choices to obtain a shadow $S$. Write $\mathcal U(S)$ for its unknot resolutions and $\mathcal J(S)$ for its resolutions with $V=1$. Jones detection is equivalent to the following condition.

$$
\liminf_{n\to\infty}\frac{1}{n}\mathbb E\left[\log\frac{|\mathcal J(S)|}{|\mathcal U(S)|}\right]=0.
$$

The note refers to two companion manuscripts, *A square-root exponent for counting unknot diagrams* and *Counting Jones units and cancelling finite Jones orders*. Corollary 2.2 in the opening section refers to the latter.

## Reproduce the results

Run these commands from the repository root with Python 3.10 or later and assertions enabled. The first and third scripts use only the standard library. The second needs SymPy.

~~~bash
python3 Detection/01-limits/JVP_limit_check.py
python3 -m pip install sympy
python3 Detection/02-connected-sums/JVP_sums_check.py
python3 Detection/03-critical-series/JVP_critical_check.py
~~~

- The first script checks 115,978 braid and pretzel resolutions. It separately tests all 24,832 exponent vectors in $[-8,8]^4$ whose three-braid closures are knots. Of these, 516 pass order three and 452 pass order four.
- The second script checks the symbolic positivity formulas, the 218-summand cancellation, the cable identity and the interpolation matrices. It compares finite samples with direct Burau matrix products.
- The third script enumerates all 64 and 4,096 resolutions of two three-braid shadows. It reduces all 36 and 1,172 Jones-unit resolutions to unknots by braid moves. The faces in Theorem 2.1 cover 32 and 1,062 of them, respectively.

These drafts are working manuscripts. The computations check specific calculations. The proofs for unbounded parameters are in the papers. See the [repository instructions](../README.md#rebuilding-the-papers) for building the PDFs.
