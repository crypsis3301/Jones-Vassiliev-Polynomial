# Referee check of The third color and the ordinary Jones polynomial

I reviewed [the manuscript](third-color.tex) at SHA-256
`ebcd0da844ec9e19b976ca1c998f2875429b19ad873c143bf7b9a6d259f4ef75`.
The comparison sources are the sibling checkout at
`86ed3865ded031693776f7a9decb3c9e98f73b95` and the manifest version
of [paper X](../jones-moment-29/modular-growth.tex). I read the manuscript
before checking dependencies and did not use the other referee reports.

**Verdict.** Theorems 1, 2 and 7, Corollary 3 and Lemmas 4–6 follow with
their stated quantifiers. Theorem 1 is unconditional. In particular no
nontrivial knot with $V=1$, prior comparison inequality or second filling
is assumed in its proof. Theorem 7 is conditional, and changing the
witness in its first sentence is legitimate. I found no mathematical
gap. The two references for the one-cup and six-through computations
at lines 304 and 324 should point to [Note 08, §4](../../Detection_9/jones-moment-08/companions.tex).
The word itself is in §3 as cited. The computations also stand on their own.

## The last theorem and its quantifier

Assume that a knot with $V=1$ has at least one color different from
one. If every ordinary unit had $J_3=1$, [Note 15, Theorem 5](../../Detection_9/jones-moment-15/satellite15.tex)
would force every color of every unit to equal one. The key is that
the hypothesis applies to both signed cables of winding $p$ for every
even $p$. Whenever dimensions $p-1,p+1$ are one, both cables have
ordinary value one. Their third colors then equal one, and the two
equations on dimensions $2p-1,2p+1$ have determinant $t^2-t^{-2}$.
Induction from $p=2$ and Habiro divisibility give the contradiction.
Thus a possibly different unit $K$ with $J_3(K)\ne1$ exists. On this
$K$ the quadratic Taylor term vanishes and the root argument below gives
$m_3=\mathfrak m(J_3(K))>0$.

At fixed depth there are finitely many paths. Each successive twist
shifts the exponent in $A$ by the difference of the values of
$r(r+2)$ times the twist number. Evenness removes signs. Hence the
successive differences determine the entire path starting at 2.
Choose a positive vector off the finitely many equality hyperplanes
and dilate it. For $l/k$ in a small closed box about that vector,
each path's support divided by $k$ lies in its own fixed interval.
Indeed its endpoints are
$v_\pi\cdot(l/k)+\deg_\pm f_{r_d+1}+k^{-1}\deg_\pm g_\pi$.
The box can be chosen with nonempty interior and strict gaps even
after allowing the common factor $k/s$ in $[1,1+\eta]$ for small
$\eta>0$. This separates the same bands for all the parameters being
counted.

For any converging subsequence $l/k\to w'$ in the box, the limiting
log moduli on radius $e^u$ differ by the stated linear shifts. At
angle zero their derivatives at $u=0$ are the distinct $v_\pi\cdot w'$,
since $f_j(1)=1$ and $f'_j(1)=0$. Thus every sufficiently small nonzero
$u$ gives almost everywhere unique dominance. The degree and log mass
bounds in Lemma 5 are uniform on the box, so the means converge also
at $u=0$. The constant path gives a lower bound $m_3$ on that limit.
Compactness now gives a uniform lower bound $m_3/2$ for all large $k$.

In the common bands, the constant path has span
$\operatorname{span}g_\pi+k\operatorname{span}f_3$ with positive slope.
The path changing only at step $i$ from 2 to 4 has shift $16l_i$,
and known remaining top degree once $k$ is recovered. These paths
exist by Lemma 4 and the nonzero diagonals. Thus equal third colors
force all $d+1$ parameters equal after multiplying by the same $[3]$.
There are $\gg s$ choices of $k$ and $\gg s^d$ choices of $l$ per $k$.
Each of the fixed $d$ layers multiplies previous diagram cost by a
fixed constant and adds $O(s)$ crossings including framing correction.
Taking $s$ a small fixed multiple of $N$ proves both lower bounds with
one positive constant. Every input is nontrivial, so primeness applies.

## Pattern, iteration and the limit

I checked the braid, the through-strand trace and the framing convention
in [the planar recurrence](ladder-review.py). I reran the trace with
five coefficients in memory by multiplying a vector $p$ by $x^e$
via $\sum_{j=0}^i p_j\binom e{i-j}$ in component $i$. The writhe is
$-3$, the exact single three-through coefficient vanishes and all 38
printed coefficients of $W$ agree. The stripped traces, including
the factor $(-1)^m$, give the following values.

| $(m,s)$ | terms below order three | cubic | quartic |
|---|---:|---:|---:|
| $(1,3)$ | 0 | 0 | 0 |
| $(2,4)$ | 0 | $-1152$ | $-51776$ |
| $(2,6)$ | 0 | 0 | $7168$ |
| $(3,5)$ | 0 | $-4032$ | $-320544$ |
| $(3,7)$ | 0 | 0 | $24192$ |
| $(3,9)$ | 0 | 0 | 0 |

Restoring the unit with constant term one preserves the first
nonzero coefficient. For general $m$, switching distinct components
in a cumulant cancels separate-block terms and gives the two merged
cumulants times $A-A^{-1}$. A separated component gives zero by
partition cancellation. Thus size $s$ starts at order $s-1$, and
at that order winding bounds degree by $s$. Blocks of size four
and up cannot give cubic excess. The size-three cumulant subtracts
three copies of the size-two contribution, leaving $-576$.
Consequently the coefficient of excess two is
$-1152\binom m2-576\binom m3=-96m(m-1)(m+4)$. Lower inputs in $e_m$
cannot reach that index. This establishes Lemma 4 including $m=0,1$.

The double's degree six proves wrapping three. The extra braid
changes no extrema in the cut-open arcs. Thus the disk surgery and
local-knot exclusion in Note 08 §§7–8 still apply. The companion
torus is incompressible for a nontrivial companion, and the ordinary
span increases by 37, so the output is nontrivial. Preferred framing
uses the square of winding one. Conjugation by the disk twist leaves
the one-core multiplier unchanged, and separates the finitely many
nonzero inputs by distinct degree slopes at each step. A final twist
separates both endpoints, so even sums of coefficients on identical
bases survive. Further twists give a Vandermonde matrix with distinct
nodes over $\mathbb Q(A)$.

For Lemma 5 a tie on infinitely many radii would make every angular
Fourier coefficient of the squared modulus difference identically
zero. The quotient would be a constant of modulus one and evaluation
at one would identify the bases. On the other radii pointwise
dominance holds off a finite set. After clearing $A^{-D}$, at most
$2D$ roots each contribute centered norm at most $\pi/\sqrt{12}$.
The subtraction of $Du$ places the mean's slopes in $[-D,D]$.
Integrality and log mass bound the initial mean. These estimates give
uniform integrability after division by $k$ and permit passage back to
the unit circle, including reciprocal ties.

Zero integral forces all participating moduli equal and their
individual measures one. Dimensions three and five give
$H_1(1)=0$ by comparing quadratic terms. Each nonzero root must
be on the unit circle by integrality and Jensen. Its contribution
$1/|1-\alpha|^2$ to the second logarithmic derivative precludes
any such root. The value and first derivative fix the monomial.
Vanishing at unbounded depths therefore gives all odd dimensions,
and divisibility by $X_j-X_s$ of unbounded span gives each fixed
remaining dimension. All limits are nonnegative, proving eventual
positivity in the other case. Corollary 3 now uses Note 15 Theorem 4
when $J_3=1$, and the depth-one limit otherwise. Eventual distinctness
also follows since the extreme affine degrees have separate intercepts
and the limiting span slope is at least the span of $f_3$.

## Unconditional comparison and counting

The torus-knot cable summands give $[6l+1]$ with the sign of that
index. Division by $[r]$ gives the printed numerator up to a monomial.
At dimension two the quotient reduces up to a monomial to
$[4]/[2]-t^n$, yielding the claimed three terms. The $2j$ signed
indices are distinct. Equality of exponent pair sums forces equal
index sums since $|(u+v-w-y)/2|\le6j-4<n$, then equal sums of
squares. Counting both orders with the diagonal counted once gives
$8j^2-2j$. The tail estimate integrated from $36$ to $2j$ gives
the printed $b_j$ after dropping a positive remainder. Its divergence
permits any fixed $a$ and the required residue class of $j$.

For Lemma 6 the second log derivative at $t=e^v$ for $H$ is
$2(1-n^2)$. Hence distinct dimensions cannot tie identically on
the unit circle. For $c(L)=o(k)$ each added log modulus divided by
$k$ tends to zero in $L^2$ by the fixed parallel bound. On an almost
everywhere convergent further subsequence no such perturbation can
overcome a strict exponential gap. Applying the same bounded norm
estimate to the output gives convergence of the means. If no positive
$\epsilon$ worked, violations with $k\to\infty$ and $c(L)/k\le1/i$
at step $i$ would contradict the strict margin. This handles
simultaneously all choices of the auxiliary knot.

The moments of $W$ recompute to $1,134112,1085664$, with curvature
$17984942880\equiv96\pmod{288}$. For $j=9\bmod12$ we have $3\mid d$
and $12\mid j(3j+1)$. I evaluated the two sides of
[Note 17](../../Detection_9/jones-moment-17/curvature17.tex) using its
[diagram recurrence](../../Detection_9/jones-moment-17/curvcheck.py), including
resolving the 13 crossings of the complement. Both rows agree,
with last entries $-x^{-12},-x^{11}$. Stacking adds the limiting
ratios $12,-12$ since both off-diagonal entries vanish at $i$.
Quarter-turn gluing gives determinant one and quadratic coefficient
$-144s^2$ after removing the monomial. Direct checks for $1\le s\le6$
also give curvature $-288s^2$. The square and remainder construction
therefore costs $O_j(\sqrt k)$ crossings.

Paper X Theorem 3 at $U$ supplies exponentially many distinct ordinary
polynomials through $R$ crossings, all agreeing at $-1$ through degree
two for large $R$. Its binary-slot difference calculation gives the
required distinction, even taking modulus one. A common nonzero
multiplier preserves distinction, its value one at one preserves
Taylor order, and primitivity preserves content. Composing preferred
patterns carries over the stated satellite tests. Choosing $R$ and $k$
as in the paper leaves positive linear fractions of $N$ for both the
count and the log margin. This disproves the proposed universal bounds
of [Note 15C](../../Detection_9/jones-moment-15/products15.tex).

Every output constructed in Theorem 1 has ordinary span at least
$37d+k(n+1)$. The fixed-polynomial test instead uses Theorem 7 at
$d=1$ by contraposition. Neither that test's upper bound nor the
additional ribbon-count bound has been proved. Ordinary unknot
detection and the number of exceptional prime units remain open.
