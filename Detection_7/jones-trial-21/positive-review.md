# Trial 21 independent review of positive.md

**Verdict.** Equations (1)–(5) hold with the stated uniformity. The Fourier estimate admits a smaller error by pairing offsets on each arc, as shown below. The proof stops at a sum over distinct unit types. The original goal, an absolute finite $D$ and an unbounded sequence of integer $N$ on which $Z_N=O(N^D)$ for all classical knots in the specified interval, remains open.

I used Jones-Vassiliev-Polynomial at `1cef0bf04425265b9c0c4023190469d831350e9f` and the supplied `positive.md` (SHA-256 `4d0850e7a73a7a8c7568aa98e48f12196148fbbbaef7e07b0c25658ce931a6e5`). I read the proposed argument before reconstructing it. I consulted the starting README, the relevant portions of `Detection_6/jones-intervals.tex` and `jones-visibility.tex`, and the six-position example in `Detection_5/jones-trial-13/explore.md`. I took the cited topological theorems as inputs.

## Probability model and quantifiers

Use reduced mod-two homology and the half-quantum grading. The graded tensor product adds independent rows and mirror duality negates the row. For $V_K=1$ the only visible exponent in the mirror power is zero. Its probability is precisely the integral of $\phi^n$ against normalized Haar measure on the circle, where $D=X-X'$ and $\phi(u)=\mathbb E\cos(uD)\in[0,1]$.

The all-state circle count in the interval paper gives half-quantum span at most $c(K)$. Rank-one detection and the one survivor with $(h-1)/2$ distinct-row pairs give the cap $A_h=(h+1)/(2h)\le2/3$ for every nontrivial summand. Thus $s\ge1/6$ by the integer spacing and $s\le B^2/4$ by the range for $c(K)\le B$. The calculations below require only integral rows, this atom cap and span at most $B$. In particular, they need no bound on individual prime crossing numbers in terms of $c(K)$.

## Reconstructing (3) with a refinement

Put $L=\log n$. Choose any $d$ with $\Pr(|D|=d)\ge1/(3B)$, possible since $\Pr(D\ne0)\ge1/3$. On the arc at $u_j=2\pi j/d$ the selected distance gives
$$
 T(u_j+v)\ge 2d^2v^2/(3\pi^2 B),\quad |v|\le\pi/d,\qquad T=1-\phi .
$$
The discarded integral for $|v|>100\sqrt{BL/n}/d$ is $O(n^{-40})$ over the entire circle. On the smaller arcs the chord of every nonresonant draw (one with $u_jD\notin2\pi\mathbb Z$) changes by at most $B|v|=o(1/d)$ against an original length at least $4/d$. Consequently $T(u_j+v)\ge(1-o(1))T_j$, where $T_j=T(u_j)$. This discards centers with $T_j>100L/n$ at the stated costs in the integral and $R$.

For each other center the nonresonant mass is at most $d^2T_j/8$, with second moment at most $B^4 T_j/8=o(1)$. Resonant draws retain at least $s$ of the second moment $2s$, and $1-\cos(vD)\ge(vD)^2/4$ there on the smaller arcs. Hence cutting to $|t|=|v|\sqrt{ns}\le20\sqrt L$ costs $O(n^{-100})$. This cut fits since $s\ge d^2/(6B)$.

Taylor expansion on each part now gives
$$
 T(u_j+v)=T_j+\beta_j v+s v^2+
 O(B^4T_jv^2+sB^2v^4),\qquad
 |\beta_j|=|\mathbb E[D\sin(u_jD)]|\le BdT_j/2 .
$$
Indeed the sine-to-defect ratio on nonresonant draws is bounded by $2/|1-e^{iu_jD}|\le d/2$. On those draws the quadratic remainder and the omitted share of $s v^2$ are bounded by the lost second moment times $v^2$. On the remaining draws use $\mathbb E D^4\le2sB^2$.

The linear term costs $O(B^2L^{3/2}/\sqrt n)$ in the exponent as claimed. More precisely $|n\beta_j v|\ll B^2L|t|/\sqrt n=o(1)$ uniformly on the cut. The other errors in the exponent cost $O(B^4 L^2/n)$, including the $O(L^2/n)$ from taking logarithms since $T=O(L/n)$ there. Averaging the two integrands at $\pm v$ therefore gives
$$
 \phi(u_j)^n e^{-t^2}\left(1+O\left(\frac{B^4L^2}{n}(1+t^2)\right)\right)
$$
by $\cosh z=1+O(z^2)$ near zero. Integration absorbs $1+t^2$ and yields
$$
 p_n=\frac{R}{\sqrt{4\pi ns}}\left(1+O\left(\frac{B^4\log^2 n}{n}\right)\right).
$$
The neglected errors are smaller even relative to the single center at zero since $s\le B^2/4$. All limits hold uniformly for $n\ge cB^6$ with any fixed $c>0$, since $\log^a n/n^b$ eventually decreases for fixed $a,b>0$. This also covers the fixed-list corollary of Trial 16 when $m\le B$ only implies span $\le C B$ for a list-dependent constant $C$.

## Common modulus and variance

The retained frequencies belong to a subgroup of order $g$ dividing $d$, which proves (4). At every such frequency each independent summand has squared characteristic modulus at least $\phi$. Thus the probability of two draws disagreeing modulo any retained denominator $r$ is at most $r^2(100L/n)/8$. Summing over centers gives at most $13B^3L/n=\epsilon$ for disagreement modulo their lcm. This is a deterministic statement for each summand. It holds simultaneously for all groups of prime factors with no multiplier for their number.

The greatest residue mass $p$ dominates the probability of agreement. Conditional on this residue, division after translation by $g$ gives an integral law $Y$ with variance at most $s_i/(pg^2)$. Its atom cap $A_h/p$ lies in $[1/2,1]$ eventually. At cap $A$ in this range the maximal collision mass is $A^2+(1-A)^2$ by moving mass to the largest atom. Integer spacing gives $\operatorname{Var}Y\ge A(1-A)$. Hence the first term in $F_i$ loses at most $O(\epsilon)$ relatively, since it is at least $2/9$.

For the second term, unit-width smoothing preserves squared density integral equal to collision mass $C_Y$ and adds $1/12$ to variance. With smoothed variance $v$ and radius $a=\sqrt{5v}$, the positive-part quadratic test in the draft gives $16/25\le16a C_Y/15$, hence $v\ge9/(125C_Y^2)$. As $C_Y\le C_i/p^2$, this yields $s_i/g^2\ge9p^5/(125 C_i^2)-p/12$. The relative loss is uniform because $C_i\le5/9$ and $9/125-25/972>0$. Adding these bounds and also applying them to the whole law proves $s\ge(1-O(\epsilon))g^2L_K$. With (4) the refined Fourier calculation gives (1) even with relative error $O(\log^2 B/B^2)$.

## Cyclic graph and rank threshold

For a selected factor, average the chord defect over a reference row $x_i$ and bound each occupied mass in the other draw below by $1/H$. Multiplication of characteristic moduli, $1-z\le e^{-z}$, and then Jensen for the convex exponential give exactly the upper expectation in (5)'s proof. The undirected edges indexed by every starting vertex include both copies of an edge for a step of order two. With these multiplicities the Laplacian symbol is twice the summed defect, including zero for loops.

The differences from each fixed reference generate the same subgroup as the within-factor differences. In each component the alternating paths in successive subgroup cosets join at matching endpoints shifted by the new step. They visit each vertex once. Deleting all other edges decreases every ordered eigenvalue by the variational characterization. For a path on $m$ vertices the cosine modes in the draft satisfy both endpoint equations and have distinct eigenvalues $4\sin^2(\pi k/(2m))\ge4k^2/m^2$. This includes the singleton case. The exponential trace at time $n/(2H)$ and the decreasing Gaussian integral give both bounds in (5).

For the whole law $G_K\mid d$ and exactly $G_K$ centers have modulus one. Therefore $0\le R/G_K-1\le(d/G_K)\sqrt{\pi h_K/(8n)}$. This verifies the relative threshold, including its $G_K^2$ dependence. With all factors from a fixed list, positivity of convolution means every individual support difference occurs in the sum support, and every sum difference is a sum of those differences. Thus $G_I=G_K$ and $H$ stays bounded even with repetitions.

## Examples, checks and the missing estimate

The six positions have opposite parities within each row and the indicated jumps are $(1,1,1)$ and $(7,3,3)$. The scaled-block variance coefficient is $58/3-(10/3)^2=74/9$. The exponential example's coupling error $O(n/H)$ remains negligible after multiplication by $\sqrt n$. In the threshold example the two exceptional residue masses give second moment $116/h$, hence the constant $464\pi^2$. Since $464\pi^2/10^4<1/2$, the indicated centers each contribute at least $1/2$ and the ceiling choice permits at least two positive indices. This establishes sharpness for the stated formal data. Knot realization remains unknown.

I reran `python3 -IB jones-trial-21/positive_check.py`. All 10,920 exact tests and six quadratures passed. As a separate numerical check I used all unordered pairs of the 45 uniform multisets $(0,a)$ and $(0,0,a,b)$ with $1\le a\le9$ and $a<b\le9$ when present. For each $d\in\{1,2,3,4,6,8,9,10,12,15,18,24,30\}$ I compared the sorted graph symbol with references zero to the repeated path spectrum, then the direct residue sum to (5) at $n=1,3,7,59,600$. All 12,870 spectrum and 64,350 residue comparisons passed. These tests are supplementary.

For (2) take $B=2N$ and $w=ye^{-y}\le y$. The cited Trial 15 separation with $J=2(B+1)$ gives $y\ge16J^2$ for nonunits, so the diagram count $\exp(O(B\log(B+1)))$ leaves an exponentially small total. Orientation reversal preserves each row law. The uniform factor can therefore be pulled outside the sum over unoriented types, retaining distinct mirrors.

Finally $2/9\le L_K\le s_K\le N^2$ in this interval. A polynomial estimate for the reciprocal sum on a subsequence would imply one for the number of units in the interval, and conversely with at most a two-power change. Nothing here supplies that estimate. In a free additive formal model choose any fixed $r$ distinct prime costs $a_i$ with identical nondegenerate row law. Multiplicities in $[5N/(4ra_i),7N/(4ra_i)]$ give $\gg_r N^r$ types for the fixed costs, each of variance $\asymp_r N$ and weight $\asymp_r 1/N$ by the fixed-list formula. Arbitrarily large fixed $r$ defeat every proposed power in this model. This identifies precisely where a further restriction on actual knots is needed.
