# Arithmetic and complexity of the Jones polynomial

**[Read the combined paper (PDF)](JVP_arithmetic.pdf)** · [AMS LaTeX source](JVP_arithmetic.tex) · [Python verifier](JVP_arithmetic_check.py)

This 42-page paper combines the applications, four-move and Kirby Problem 1.90 drafts. It asks what a finite list of Taylor coefficients at $t=1$ determines about a knot and how hard it is to compute derivatives at other roots of unity. Theorems 9.1 and 17.1 connect the two questions.

## Branched covers and four-moves

Fix a knot $K$ and $n\ge 2$. **Theorem 3.1** characterizes the finite abelian groups $G$ that occur as the first integral homology of the double cover branched over a knot agreeing with $K$ on all rational finite-type invariants through order $n$. The exact condition is

$$
|G|\equiv \pm\det K\pmod{2^{n+2}}.
$$

The condition remains necessary and sufficient when only the Taylor coefficients of $V_K$ at $1$ through order $n$ are fixed. One can prescribe any nonsingular symmetric linking form on $G$. For the unknot at $n=3$, a group of order 17 passes the proposed test modulo 16 in [Stoimenow, Question 5.4](https://arxiv.org/abs/math/9909050) but fails the required test modulo 32. Order 33 is attainable. [Nikkuni](https://arxiv.org/abs/1602.02584) obtained related divisibility results. The converse here realizes the full group and pairing.

A four-move inserts or removes four half-twists of the same handedness on two adjacent strands. **Theorem 5.1** classifies the possible finite Jones lists. **Theorem 9.1** realizes each such list together with any compatible group and linking form in every four-move class. Each choice admits infinitely many distinct Jones polynomials. Consequently, a four-move invariant determined by these finite data is constant (Corollary 9.4).

## Jones polynomials modulo an integer

[Pagel, Problem 2 and §5](https://doi.org/10.5802/crmath.106) singled out modulus six. **Theorem 10.1** constructs four-braid knots for every $m=2^a3^b5^c>1$ with

$$
V_K(t)\ne 1,\qquad V_K(t)\equiv 1\pmod m
$$

coefficient by coefficient. The first nonzero Taylor term of $V_K-1$ at $1$ can have any order $q\ge 7$, or any $q\ge 3$ when $5\nmid m$. All rational finite-type invariants through order $q-1$ agree with the unknot's. For $q\ge 8\max(a,b,c)$, **Theorem 11.1** gives braid length $O(q^{\log_\varphi 2})$, where $\varphi=(1+\sqrt{5})/2$. The general modulus question remains open.

## Derivatives and Kirby Problem 1.90

[Kirby's problem list, pp. 68–70](https://aimath.org/~farmer/tmp/kirbyproblems.pdf) records questions of Przytycka and Przytycki about Taylor coefficients and derivatives. The paper addresses part (1) and the primitive cube roots in part (2). Fix the derivative order $j$ and put $N=1+n+\ell$ for a diagram with $n$ crossings and $\ell$ components.

| Result | Exact computation | Bound or restriction |
| --- | --- | --- |
| Theorem 12.1 | All Taylor coefficients through order $j\ge 0$ at $-1$ | $O_j(N^3+N^j)$ field operations and polynomial bit time for links, including determinant zero |
| Theorem 12.2 and Corollary 16.3 | Derivative of order $j\ge 1$ at either primitive cube root | #P-hard even on alternating knot diagrams in the unknot's four-move class |
| Theorem 17.1 | The same derivative on general knot diagrams | #P-hard even with a fixed four-move class, finite Jones list and branched-cover group with linking form |

Both cube-root problems are complete for $\mathrm{FP}^{\#\mathrm{P}}$ under polynomial-time Turing reductions. The algorithm at $-1$ uses planar matchings and handles singular Pfaffian matrices. At a primitive cube root the reduction recovers planar two-terminal reliability.

**Theorem 17.1** allows all three restrictions simultaneously. For example, for any fixed $d\ge 2$ the input may be promised to reduce to the unknot by four-moves, have determinant one and satisfy

$$
V_K(t)\equiv 1\pmod{(t-1)^{d+1}}.
$$

This result allows nonalternating diagrams. The alternating result imposes no determinant or Taylor constraints. The paper leaves open the classification at all roots of unity and the general Jones unknot detection problem.

## Reproducing the checks

From this directory, run the following with Python 3.10 or later and assertions enabled.

```sh
python3 JVP_arithmetic_check.py
```

The verifier needs only the standard library. It compares the braid and bracket calculations, checks the leading matrices through order 2,055 and tests Pfaffian minors over three finite fields. It also enumerates all 4,096 edge subsets across the two signed networks and checks the reliability reductions. Section 19 explains the scope of these finite checks. The verifier does not implement the full algorithm of Theorem 12.1.

To rebuild the paper, run `pdflatex JVP_arithmetic.tex` three times. The source includes the figure and bibliography.

## Original drafts and checks

The table uses the original drafts' numbering.

| Manuscript | Main statements | Files | Original checks |
| --- | --- | --- | --- |
| Two applications of the Jones–Vassiliev expansion to branched covers and modular knot polynomials | Theorems 2.1, 4.1 and 5.1 | [PDF](JVP_applications.pdf) · [TeX](JVP_applications.tex) | [Braid and coefficient checks](../../01-applications/JVP_check.py) |
| Integral Jones jets in every 4-move class of knots | Theorem 1.1 | [PDF](../../03-four-moves/JVP_four_moves.pdf) · [TeX](../../03-four-moves/JVP_four_moves.tex) | [Braid and lattice checks](../../03-four-moves/JVP_four_check.py) |
| Jones derivatives at minus one and at a cube root of unity, with applications to Kirby Problem 1.90 | Theorems 1.1 and 1.2 | [PDF](JVP_Kirby_190.pdf) · [TeX](JVP_Kirby_190.tex) | [Tensor, Pfaffian and graph checks](../../04-kirby-1-90/JVP_Kirby_check.py) |

[Research review, p. 6](../JVP_review.pdf) · [All four collections](../README.md)
