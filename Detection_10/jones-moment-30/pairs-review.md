# Review of joint crossing tests on minimum diagrams

Both diagram obstructions in [pairs.md](pairs.md) hold with the stated dependencies. I read the proposal and [script](pairs.py) before deriving the algebra and independently enumerating the states. I checked the [Note 29 manifest](../jones-moment-29/SHA256SUMS), the sibling revision `86ed3865ded031693776f7a9decb3c9e98f73b95` and the [round target](target.md). The prototype has no separate Git revision here. The replay

~~~sh
set -eo pipefail
python3 -IB jones-moment-30/pairs.py | cmp - jones-moment-30/pairs.txt
~~~

matched [the transcript](pairs.txt). The independent computation below used complete states and no imported bracket routines.

## Joint and anchored matching

With the common PD order the two closure values are $da+b,a+db$. Their linear combination with weights $1,z$ is $-z^{-1}(a+z^3b)$. Thus $W=a+z^3b$ is literally common across marks. In the normalization $W=s z^h V_K(z^{\pm2})$, $V_K(1)=1$ and $V_K'(1)=0$ force $s=W(1)$ and $h=W'(1)/s$. A unit therefore requires $X_h=Y_h+s\mathbf1$ and pointwise equality elsewhere. Forgetting the other positions gives the anchored test. Forgetting all positions gives the unanchored one.

For nonempty $S$, subtracting one distinguished coordinate of each vector gives the same $C_i$ from $X_i$ and $Y_i$. A match must preserve $C_i$ and is then equivalent to matching the distinguished scalar. This proves the class criterion with $h$ removed. In every class the sum of the remaining $w_i$ must vanish. If each such class contains at most one nonzero $w_i$, the required step at $h$ gives a monomial, hence the Jones unit. Padding is finite on the union of supports with the tested indices adjoined. Projecting any joint replacement onto a coordinate gives $L=1$ and $D=0$ in [Note 28](../jones-moment-28/README.md).

## Three-strand family

Over $\mathbb Q(z)$, left multiplication by $M$ on the ordered pair $E_1,E_2E_1$ has matrix
$$
\begin{pmatrix}0&-z^{-1}\\ z&-1\end{pmatrix}.
$$
Its characteristic polynomial is $u^2+u+1$. Right multiplication by $E_2$ gives the other two nonidentity basis words, so $M^3$ fixes the whole ideal. The numerator of $I-P$ in the proposed formula multiplies each $E_i$ on either side to $(d^2-1)E_i$. Using the reduced trace values $d^2,d,1$ on $I,E_i,E_iE_{3-i}$ gives $\operatorname{tr}P=d^2-2$. Hence $M^3-I=(z^6-1)P$. No specialization at a pole of $P$ is needed.

A marked old $E_i$ kills this perturbation, while a marked identity gives the change $C=z^{2m-1}(z^6-1)(d^2-2)$ in the second closure. Solving the two equations gives
$$
 \Delta a=-C/(d^2-1)=z^{2m-1}(1-t)(1+t^2),
 \qquad \Delta b=-d\Delta a=z^{2m-2}(1-t^4).
$$
For the standard word, tracing at the initial letter for $m=1,2$ gives respectively $(0,-z^2)$ and $(z-z^3,-z^4)$. The displayed sums of [pairs.md](pairs.md) telescope under these increments, including the cancellation at $m=1$. Rotation and generator interchange identify the marks. For $k\ge1$ the exponent progressions are disjoint in each list. The extra negative coefficient of $a$ compared with $-z^3 b$ gives the single simultaneous replacement $\mathbf0\to-\mathbf1$. Direct addition gives
$$
 W=z-z^{2m-1}-z^{2m+3},\qquad s=-1,\qquad h=4m+1.
$$
For odd $m\ge5$ the alternating moments of $-W/z$ in $t$ are $1,2m,2m^2+2$. The determinant is one, the curvature is $2(m^2-1)>0$, and $h>2m+3$ rules out anchored passage.

For $m$ coprime to six these are knots. I use the [classical torus primeness result cited in Note 26](../../Detection_9/jones-moment-26/integral-factors.tex#L358). The Alexander formula $(t^{3m}-1)(t-1)/((t^3-1)(t^m-1))$ has span $2m-2$, so the genus is at least $m-1$. A braid index at most two is impossible since the knot is nontrivial and a two-strand knot closure has determinant equal to the absolute exponent. By [Yamada's theorem](../../Detection_4/06-isolation.tex#L76), every diagram has at least three Seifert circles. Thus $c=2g_{\rm Seifert}+\#\text{circles}-1\ge2m$. Each proposed word attains the bound. A common mirror preserves minimality and the scores. The $m=4$ and other even computations serve only to check the algebra.

The three moves for residue two apply the relation to letters starting at positions $1,4,2$ in sequence, counting from one. Residue one uses just the first. Changes in unmarked blocks undo by the braid relation. The remaining full twists commute with all letters, and cyclicity places the marked block first. The six cuts in each base block from the independent enumeration give

| $m$ | Unique mark from one | $(s,q,r)$ there, in Note 28 notation | $(L,D)$ there | Other marks |
|---|---:|---|---|---|
| 4 | 2 | $(-1,3,5)$ | $(3,-2)$ | $(1,0)$ |
| 5 | 3 | $(-1,-3,5)$ | $(3,-2)$ | $(1,0)$ |

Each base $a$ ends at $-z^{2m-1}$ and each $b$ ends at $-z^{2m}$ with all other degrees below $2m-2$. The increment cancels the last term in $a$ and appends signs $-,+,-$ above it. The increment of $b$ inserts signs $+,-$ at $2m-2,2m+6$. These endpoint hypotheses persist. Adding one coefficient of each sign to both lists preserves $q,r,s$ and $L$ since common entries cancel in the cumulative counts for sorted distance. This proves the claim for every $0\le j\le k$, beyond the script's sample $j\in\{0,1,k\}$.

## Independent finite computation

For a PD with $n$ vertices let $p$ pair half-edges on the same edge. For all $2^n$ masks $u$, pair local positions by XOR with $1$ at a zero bit and $3$ at a one bit. Count connected components $\ell(u)$ of the union of this matching and $p$ by alternating edges. For each mark $j$ and mask with bit $j$ clear let $P_0=\ell(u)$ and $P_1=\ell(u+2^j)$. I checked $|P_0-P_1|=1$ throughout. A cap matching the exterior produces two extra loops, and its alternative produces one. Thus the contribution goes to $a$ if $P_0>P_1$, and to $b$ otherwise. For $l=\min(P_0,P_1)-1$ and $w$ the number of set bits of $u$, I added
$$
 (-1)^l\binom{l}{r}\quad\text{at degree }w-l+2r,\qquad 0\le r\le l.
$$
This procedure reproduced all twelve base pairs verbatim. I used the same procedure on the two 18-crossing rows from [census.tsv](../../Detection_9/jones-moment-26/census.tsv), reconstructing the PD with mask 88681 by the [DT rule](../../Detection_9/jones-moment-26/census.md). All 18 marks on each row give identical $W$ within that row. In both cases $s=-1$, $h=10$, the alternating moments of $W$ as a polynomial in $t$ are $(1,5,25)$, and $-z^{-10}W$ equals the printed nonconstant polynomial with $x=z$.

| Row | $L$ at marks 0 through 17 | Ordered marks for vectors | Unmatched $Y\to X$ |
|---|---|---|---|
| 525 | 5 7 5 1 7 5 1 1 5 5 1 5 5 7 5 5 5 3 | 3, 6, 10, 7 | $(5,5,5,5)\to(4,4,4,4)$ |
| 491 | 5 9 5 3 5 5 1 1 9 7 1 7 7 5 9 5 7 5 | 6, 10, 7 | $(-7,-6,-6)\to(-8,-7,-7)$ |

On 525, $X_{10}=Y_{10}=(5,4,5,5)$, so anchoring fails. On 491 the unmatched vectors occur at 10. I checked $X_i=Y_{20-i}$ elsewhere on $[-22,42]$, a reflection-stable interval containing both supports.

The edge involution followed by the cyclic successor gives 20 faces in each one-component diagram. The square traverses edges $7,13,21,15$ and the bigon traverses $21,14$. The strand through labels $12$ to $16$ uses edge $14$. The triangles on 525 are $(15,71,33),(39,51,59)$, and on 491 the only triangle is $(4,32,68)$. No monogons occur. All bigon and triangle edges have opposite endpoint parities. This excludes an immediate reducing I or II and any III move. The PD check alone does not prove primeness or minimality of these two rows. I rely on [Note 26's census attribution](../../Detection_9/jones-moment-26/census.md) and did not rerun the classification.

## Scope

The family disproves compulsory unanchored success somewhere on **every** minimum diagram with determinant one alone. The same knots admit minimum diagrams with linearly many successful cuts. The two screened rows refute an inference from the indicated local agreements to an immediately available Reidemeister reduction or III move. They leave open more general redrawings and have successful cuts elsewhere. Neither obstruction settles the all-crossing question under both screens. No strict exclusion under the frozen comparison, bound on attainable crossings or rank of hypothetical exceptions, asymptotic estimate for all or prime exceptions, prime finiteness or Jones detection follows.
