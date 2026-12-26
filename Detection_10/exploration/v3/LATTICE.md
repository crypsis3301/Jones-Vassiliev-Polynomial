# Universal changes at a chosen Taylor order

Use the pure Burau-kernel braid $Z$, variable $s=q-1$ and the one-defect link representation $W$ in the scaled basis of [the insertion proof](INSERTIONS.md). Denote by $N$ the normal closure of $Z$ in $B_5$.

**Theorem.** For every $d\ge3$, one can choose a braid $U_d\in N$ so that in **every** exterior joining the five intervals to one classical knot, the change in $V$ starts in degree exactly $d$. This works with all choices of orientations on the intervals. If one fixes the pairing in advance, one can instead prescribe the leading difference $+72$ or $-72$ for that pairing. These steps are attainable. They need not be minimal.

For each finite $r$ and every fixed knot exterior the Jones polynomial distinguishes all exponent tuples in
$$
 U_3^{n_3}\cdots U_r^{n_r},\qquad n_j\in\mathbb Z.
$$
In a co-oriented insertion these replacements preserve the full integral Alexander module. This follows by eliminating the five arc variables through the Burau-trivial braids in the Wirtinger chain complex as in [the reversal calculation](REVERSAL.md). No Alexander claim is made for mixed orientations.

## Proof

Say an integer matrix $J$ is available at $d$ if some $h\in N$ has $W(h)=I+s^d J+O(s^{d+1})$. Products and integral powers give sums and integral multiples. For $\pi\in S_5$ write $P_\pi$ for the specialized matrix at $s=0$. The generator matrices become involutions there. With $J_Z$ the coefficient of degree three from [the certificate](insertions.json), consider the integer lattices
$$
 L_3=\sum_{\pi\in S_5}\mathbb Z\, P_\pi J_Z P_\pi^{-1},
 \qquad
 L_{d+1}=\sum_{i<j}[I-P_{(ij)},L_d].
$$
Here brackets of matrices are additive commutators. Every matrix of $L_d$ is available at $d$. The start uses conjugates of $Z$. The step takes group commutators with braids conjugate to $\sigma_1^2$, whose first derivatives are precisely the listed matrices. The leading coefficient rule follows from $AB-BA$ followed by multiplication by $A^{-1}B^{-1}$.

Flatten these matrices in row order. [The integer computation](../../math_explorer/lattice.py) takes row Hermite forms by Euclidean elimination. Replace a row by its remainder against the pivot and swap if the new positive remainder is smaller. After all pivots are positive, reduce the entries above them in increasing column order. This uses only integral row operations preserving the lattice. The result is [recorded here](lattice.json).

| Degree | Rank | Positive pivots |
|---|---:|---|
| 3 | 5 | 24, 12, 24, 96, 72 |
| 4 | 10 | 24, 12, 24, 48, 72, 36, 72, 72, 36, 72 |
| 5 | 14 | 24, 12, 24, 48, 72, 72, 36, 72, 288, 72, 36, 144, 216, 72 |
| 6 | 10 | identical to degree 4 |

The code compares every entry of the two bases at 4 and 6. Thus $L_6=L_4$ as integral lattices. The displayed recurrence now gives period two from degree four onward.

Let $B$ be the constant matrix of any of the 384 reference wirings giving a knot. For each basis at 3, 4 and 5, the gcd of $\operatorname{tr}(JB)$ over its basis rows is **72 for each individual wiring**. The finite calculation enumerates all matchings, tests connectivity and forms the matrices from permutation lifts and disjoint cup-cap pairs. Thus signed 72 is attainable by Bézout for that pairing. All other exterior diagrams with that pairing have the same leading functional up to sign by the skein argument in [INSERTIONS.md](INSERTIONS.md). The vanishing signed crossing numbers used there persist under conjugation and products.

Each of the 384 functionals is nonzero on $L_d$. There is an integral combination on which all are nonzero at once. For a basis $J_1,\ldots,J_k$ take $\sum_j u^{j-1}J_j$ and avoid the finitely many roots of the resulting nonzero polynomials. For example some integer in $[0,384(k-1)]$ works. This proves the simultaneous assertion. For two exponent vectors, all common factors before the first difference have constant matrix $I$, and later ones agree with $I$ to higher order. At the first differing index $j$, the difference is the nonzero leading functional times the difference of exponents. This proves injectivity.

In particular a single varying $Z$-power and a single varying $D$-power in two disjoint balls give another injective family of exponent pairs. Here use their disjoint orders 3–4 and 10–11 from [the two-term theorem](INSERTIONS.md), comparing the two replacements successively.

The proof controls explicitly selected ordered products. Two arbitrary words in the normal closure may cancel their first variations. The result does not assert injectivity on that group.

~~~sh
python3 -B -c 'from math_explorer.lattice import run; print(run())'
~~~
