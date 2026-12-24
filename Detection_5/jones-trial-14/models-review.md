# Independent verification of the five-row construction

I checked [models.md](models.md) and [models_check.py](models_check.py) against the supplied dcdfcce1 baseline. **The formal realization, cost bound and sharp span four hold in the stated category.** The question whether every classical knot in the three-sphere with Jones polynomial one is trivial remains open. The realization keeps a genuine Floer input with normalized $\Delta(-1)=1$ and supplies formal Khovanov data. It gives no knot with those two sets of data together.

## Grading and minimization

Work with a finite free homogeneous model over $P=\mathbb F_2[W]$, $|W|=(-1,1)$, $|\partial|=(-1,0)$ in $\mathbb Z\times\mathbb Z/2$. Each nonzero entry is monomial. A self-entry would require exponent one by the first grading and even by the second. At smallest exponent $e$, replacing a corresponding target basis vector by $v=W^{-e}\partial u$ is invertible because the replaced coordinate is one. This replacement preserves divisibility of every entry by $W^e$. The vector $v$ is a cycle by torsion freeness. Clearing the $v$ row outside column $u$ changes each other source by a homogeneous multiple of $u$. Now the $v$ coefficient in $\partial^2$ precludes incoming terms at $u$. This proves graded splitting, including for $e=0$. A graded homotopy equivalence of minimal models reduces modulo $W$ to an isomorphism. Ordering by level, its matrix is triangular in blocks with invertible constant diagonal, hence invertible over $P$. This argument needs neither completion nor preservation of the auxiliary $i$ filtration.

For a genuine knot the standard rank-one localization and hat Alexander Euler formula are the inputs. Constant pairs cancel in both signed sums. All pairs cancel in $\sum(-1)^{d+p}$, so the lone free generator has $p=d_*\bmod 2$. For the ladder I get a direct elimination identity
$$
 \partial\left(\sum_{k=0}^{e-1} W^k a_k\right)=W^e b_{e-1}.
$$
Every summand has the initial source degrees. Replace $a_0$ by that sum and replace $b_0,\ldots,b_{e-2}$ by $\partial a_1,\ldots,\partial a_{e-1}$. Both changes are triangular with unit diagonal. The surviving target has degrees $(d+e-1,p+e\bmod 2)$. All initial jumps are $(3,3)$ for weight $W$ and $(3,2)$ or $(5,4)$ for constants, including when the source starts at odd parity.

## Completion and cost

The two evaluations give the integral quotient $Q$ because $1-F(-1,y)$ vanishes at both signs. Its three coefficients in [models.md](models.md) follow by multiplication. Reduction using $y=x^{-1}B_1-x^{-1}$ leaves $G(x,-x^{-1})$. The identity for $1+x$ uses two signed $B_1$ terms and one $B_2$ starting at zero. Negative pair coefficients can all be raised independently. A translate of $(1+x)NB_r$ starting at row $s$ fits exactly when $0\le s\le2-r$. For $r=1$, the $N$ starts at $s,s+1$ cover $0,1,2$ and the $B_1$ starts at $s,s+2$ cover $0,1,2,3$. For $r=2$, $s=0$ suffices. Translation in $x$ reaches each requested coefficient even for negative $i$. Every adjustment is nonnegative on both pair lists and vanishes at $x=-1$.

Put $q=\|Q\|_1$. At $y=-x^{-1}$ each initial weight-one pair cancels since the endpoints have equal level and opposite row parity. The free contribution is $(-x)^{-d_*}$. The geometric quotient after subtracting one has norm $|d_*|$ for either sign of $d_*$. Thus the vertex bound is
$$
 n+2q+8(4q+4\|G\|_1+3|d_*|)
 \le 131(n+1)+24|d_*|.
$$
I also checked the input to [general.md, (5)](general.md). In each Maslov sign, a nonzero minor at $(0,1)$ survives at $(1,1)$ because all permutation products have the same bidegree. Rank-one homology forces equal total ranks, hence equality for each sign. Conjugation gives $\sum\epsilon d=\sum\epsilon M$. The vertical splitting evaluates the latter as the sum of source signs, since the survivor has $M=0$. The equal-variable splitting evaluates the former as $d_*+\sum\epsilon_{\rm source}(1-e)$. Therefore $|d_*|\le T$, yielding $286T+262$.

## Sharpness and tests

At span three all positive entries go from the lowest row to the highest with exponent one. The two constant blocks go from row zero to two and one to three in relative row indices. After cancellation the only induced map is the restriction from the first kernel followed by projection to the second cokernel. Thus just one source parity occurs, even allowing a common grading shift.

For a direct genuine witness use [Hedden, Proposition 7.1](https://msp.org/gt/2007/11-4/gt-v11-n4-p08-p.pdf#page=57) at iteration one of the figure-eight knot. At $d=0,-1$ the counts in Alexander degrees $1,0,-1$ are $(2,5,2)$ and $(2,4,2)$, giving $\Delta=1$. In each level the first vertical differential injects at the top and surjects at the bottom. In the equal-variable linear coefficient the horizontal term vanishes on the top and has zero projection to the bottom. Both parity directions therefore have rank at least two per level. Square zero bounds their sum by four per level, forcing equality. This accounts for eight length-one pairs and the even free survivor at level zero. It rules out smaller uniform span for genuine Floer inputs.

Running `python3 -IB jones-trial-14/models_check.py` gave 1,154 synthetic cases, largest $h=37001$, and $h=17$ for the witness. I also ran 4,000 mixed profiles with Python random seed 84539, free levels in $[-30,30]$ and up to eleven initial bars of lengths 1 through 23. I balanced the signed sum at $-1$ by appending odd bars of the required source sign. All passed the script's checks and the independent checks of oddness and $1+2T\le h\le262(T+1)+24|d_*|$. These tests exercise formal inputs only. The missing implication is compatibility of the two maps and the Euler polynomial with one knot diagram.
