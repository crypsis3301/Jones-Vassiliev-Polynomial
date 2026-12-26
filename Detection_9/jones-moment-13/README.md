# Note 13. One root of unity for arbitrarily long connected sums

[Research paper](levels.pdf) · [LaTeX](levels.tex) · [Target](target.md) · [Record](STATE.json) · [Exact checks](verification.txt)

For an oriented knot in the three-sphere write $V$ for the ordinary Jones polynomial normalized to one on the unknot. Call $V=1$ a Jones unit. **Whether a nontrivial unit exists and whether the prime ones are finite remain open.** The advance in this round is a uniform test for equality of whole polynomials and a restriction on the geometry of any counterexample.

## One exact evaluation

Take a knot $K$ with at most $D$ crossings and any connected sum $J$ of knots with at most $D$ crossings each. The list of summands is arbitrary. For an integer $D\ge1$ put $L=1+\log D$, $B=10^{18}D^3L^5$ and $X=10^9DL^4$. If $p\ge B$ is prime, then

$$
 V_J(e^{2\pi i/p})=V_K(e^{2\pi i/p})\quad\Longrightarrow\quad V_J=V_K.
$$

* [Theorem 1, page 3](levels.pdf#page=3) requires only that each nonmonomial irreducible factor of $V_J$ have degree at most $D$ after removing powers of the variable. No bound on the total span, height, number of factors or multiplicities is needed. The evaluations are exact algebraic values.
* The same conclusion holds using any $D+1$ distinct primes in $[X,2X]$ instead. If **both** sides are connected sums of arbitrary length with each input having at most $D$ crossings, one prime above $512^D B$ suffices. The constants are large and no optimality of these cutoffs is claimed.
* [Page 2](levels.pdf#page=2) shows why a single value at order five suffices for all products of trefoils, their mirrors and figure-eight knots. [Pages 5–13](levels.pdf#page=5) prove the general result using norms, height estimates, resultants and Franz independence.

## One factor when all the others are unrestricted

Suppose a normalized integer Laurent polynomial equals one at all $n$-th roots. How large an $n$ must we choose to exclude even **one** irreducible factor of degree at most $D$, regardless of what multiplies it? The logarithm of the least sufficient order is asymptotic to $\sqrt D$. Omitting the test at $-1$ changes that asymptotic to $D$. For actual knot polynomials in the second problem the lower and upper bounds on the logarithm are $(3/4-o(1))D$ and $(1+o(1))D$. The examples concern factors of polynomials. A small polynomial factor need not be the Jones polynomial of a small knot summand.

[Theorem 7 and Proposition 8, pages 14–18](levels.pdf#page=14) give the precise problems and, for normalized polynomials, an exact criterion for all sufficiently large $D$. For the upper bounds the proof only needs the tested values to be algebraic units. [Corollary 10, page 22](levels.pdf#page=22) uses this to read off unity from an integral ideal formed by other twist fillings on a disk of arbitrary width. This extends the earlier two-strand calculation. The smaller single order here is available if the determinant is one.

## A geometric question about every possible counterexample

For a Jones unit $K$, allow any finite sequence of full twists on disks, of any width, all twist counts divisible by an integer $m$. A summand $P$ occurs at $m$ if one output is the connected sum of $P$ and $Q$. The complement $Q$ may be arbitrarily complicated.

* [Theorem 9, page 19](levels.pdf#page=19) forces every such $P$ of crossing number at most $D$ to have reciprocal Jones polynomial at prime orders $m>2D$. At a particular order with logarithm asymptotic to $D$ every such $P$ must itself be a unit.
* [Corollary 11, page 23](levels.pdf#page=23) permits the disks, the sequence and the complement to vary with the order. If the same $P$ occurs for each $m$ from 3 through $\lfloor 2X\rfloor$, then $V_P=1$. If $a_2(P)\ge0$ even one occurrence at $m\ge B$ suffices.
* [Theorem 12, page 24](levels.pdf#page=24) uses a disk through three strands of signed count $\pm1$. Either every full twist preserves unity, or the knot obtained after $j$ full twists has at least $3|j|$ crossings for every nonzero $j$. Nontrivial first integral homology of any one double branched cover in this family forces the second alternative. [Page 25](levels.pdf#page=25) gives a strict descent criterion.
* [Pages 26–30](levels.pdf#page=26) exhibit two prime knots violating the geometric test despite passing Trial 26 C2 and the independent rank and width tests of Note 05. The second also passes the extra primitive twentieth-root test. This is a strict exclusion relative to that fixed comparison. The knots fail higher Taylor tests and there is no claim they pass every other test in the archive. No change in the attainable ranks or the population estimates for actual units is proved.

**What to attack next.** Take $K$ of least crossing number among hypothetical nontrivial units. Seek a nontrivial $P$ with fewer crossings that occurs in the sense of Corollary 11. It is enough to recover $P$ as a summand, so there is no requirement that the output have small total crossing number or that its entire polynomial equal one. The theorem rules out successful recovery of such a $P$ at the indicated orders. No proof forces that recovery. Existence of a disk meeting the separate descent criterion is also open.

## Verification

The [arithmetic review](levelaudit.md), [local factor review](localreview.md), [final proof review](finalproof.md), [occurrence check](checkgeom.md), [mixed-disk review](redcheck.md) and [final six-plat review](finalmixed.md) record independent model checks. The final manuscript controls. Earlier working files include corrected errors, tentative directions and stronger side claims outside the paper. The [strategic assessment](strategy13.md) notes antecedents. No external refereeing, formal proof verification or general priority claim is implied.

Run in the source directory with Python 3 and pdfLaTeX.

    python3 -IB check_levels.py
    python3 -IB redcheck.py
    pdflatex -halt-on-error -interaction=nonstopmode levels.tex
    pdflatex -halt-on-error -interaction=nonstopmode levels.tex

[check_levels.py](check_levels.py) reproduces the finite-field example and tests the cyclotomic calculation on 1,680 small cases and the exponents in 374 knot examples. [redcheck.py](redcheck.py) computes the six-plat brackets independently from the braid word. The computations illustrate finite instances. The proofs are in the paper. The frozen archive revision is [9886e08](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/9886e08473f894aaa4a4941c458e15037a510631). This round is local.
