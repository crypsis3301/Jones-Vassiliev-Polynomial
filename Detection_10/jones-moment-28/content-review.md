# Coefficientwise separation after cyclic insertion

The original question asks whether every oriented classical knot in the
three-sphere with normalized ordinary Jones polynomial identically one is
the unknot. The following verification rules out such an equality for the
unknot-target family in [Note 27](../jones-moment-27/simultaneous-tests.tex),
even coefficientwise modulo every integer greater than one. In fact every
word works, with the full integral span unchanged. Pairwise separation
also holds simultaneously for arbitrary targets.

I used the local Note 27 source with SHA-256 prefix `e5b58f58ab4e` and
the sibling project's `Detection_7/jones-distribution/jones-arithmetic.tex`
with prefix `39ab6a2747f6`. I used Note 27's cycle formula, the two affine
maps, and its crossing budget. The topology and the finite test agreements
are inherited from that note. This review checks the extra algebra.

## Exact endpoints for the unknot target

Put $x=t^{-1}$, $M=(1-x)(1+x^2)$, $g=1-x+x^3$ and
$F_i(a)=1-M+Mg^i a$ for $i=0,1$. Read words from the outside,
so $a_{iw}=F_i(a_w)$ and $a_\varnothing=1$. Let $k\ge2$, let all
$n_i\ge1$, and put $T=\sum_i n_i$. Write
$$
 H=\big((-u)^k+u\big)\prod_i p_{n_i},\qquad
 u=t+t^{-1},\qquad p_j=t(t-1)\sum_{l=0}^{j-1}t^{3l}.
$$
In the $x$ variable, $p_j$ has exponents from $1-3j$ to $-1$,
and $(-u)^k+u$ has exponents from $-k$ to $k$. All endpoint
coefficients are $\pm1$. Thus $H$ has extreme exponents $-3T,0$
with unit coefficients.

Every $a_w$ has constant coefficient one and leading coefficient $\pm1$.
Indeed $F_0(1)=1$, $F_1(1)=1+M(g-1)$ has degree six, and once the
degree is positive it increases by $3+3i$ upon applying $F_i$. The term
$1-M$ has degree three and cannot cancel that leading term.
Write $d_w=\deg_x a_w\le6|w|$.

For $n\ge1$ the padding slot $W_n=1-M+Mx^{2n}$ has exponents
from $1$ to $2n+3$ with coefficients $1,-1$ at the ends. The
three fixed slots contribute $F_1(1)^3$ of degree $18$. For the
unknot target the cycle formula therefore gives
$$
 V_{J_w}-1=H W_n F_1(1)^3 a_w,
 \qquad [\min\deg_x,\max\deg_x]=[1-3T,2n+3+18+d_w].
$$
Both endpoints are units, strictly on opposite sides of zero. Adding
one preserves them. Over $\mathbb Z$, over every field, and over
every nonzero commutative ring with identity, the exact spans of
$V_{J_w}$ and $V_{J_w}-1$ both equal
$$
 2n+2+3T+18+d_w.
$$
With Note 27's budget, $s=2n+2\ge(1-\eta)R$ for sufficiently large
$R$ depending on $\eta$. Thus all $2^m$ prime outputs satisfy the
simultaneous lower bound, including the all-zero word. There is no
loss for reduction or selection in this case.

## Pairwise separation for every target

For any target $K$, let $A_K$ be the product of through coefficients
of the opened target slots, equal to one for the empty product. Each
through coefficient is integral Laurent and has value one at $x=1$.
Put $P=A_K H W_n F_1(1)^3$. Note 27 gives
$$
 V_{J_w}=V_K+P a_w.
$$
Every factor of $P a_w$ is nonzero modulo every prime. In particular,
$V_{J_w}-V_K$ has content one. This content statement also works for
Note 27's unpadded cycle with any through insertion, since its through
coefficient takes value one at one.

For distinct equal-length words strip the common outer letters. Up to
sign the remaining difference is $M(a-gb)$ for two shorter word
polynomials $a,b$. The stripped multipliers are $M$ or $Mg$, both
primitive. Every word polynomial has value one and derivative zero at
one by the recursion. Thus $(a-gb)'(1)=-2$, excluding all odd prime
divisors of its content. In characteristic two,
$M=(x-1)^3$ and $g-1=x(x-1)^2$. The recursion gives
$a,b\equiv1\pmod{(x-1)^3}$, so $a-gb$ vanishes to order exactly
two at one and is nonzero. Hence $a_w-a_v$ is primitive for every pair.

Over a field, spans of nonzero Laurent factors add. Consequently both
$V_{J_w}-V_{J_v}$ for $v\ne w$ and $V_{J_w}-V_K$ have span at least
$s+3T+18$ simultaneously over all prime fields. The same lower bound
holds over any nonzero commutative ring with identity by passage to a
residue field. In particular the entire family and its target are
pairwise distinct modulo every integer greater than one, even though
the prescribed finite evaluations coincide.

## A growing-target extension for the individual spans

For arbitrary $K$, the preceding difference argument alone does not
bound the span of $V_{J_w}$ over all fields simultaneously. The
following counting argument gives that bound for targets whose
cost $C(K)$ grows at most exponentially at a sufficiently small rate.
Use Note 27's budget and $m=\lfloor R/B\rfloor$ with $B=B(\eta)$.
At most
$$
 O\big(m^2(C(K)+R)\big)
$$
words have $\operatorname{span} V_{J_w}<s$ modulo at least one prime.
In particular, if $C(K)\le e^{\delta R}$ with
$\delta<(\log 2)/B$, at least $2^{m-1}$ words work simultaneously
for large $R$.

To prove this put $d=6m$, $a=\min\deg_x P$, $b=\max\deg_x P$ over
the integers. Since $T\ge2m$, we have $b-a\ge s+d+18$. The two
intervals $[a,a+d]$ and $[b,b+d]$ are at distance at least $s$.
If the reduced span is too small, at least one interval vanishes
coefficientwise. For either interval, this imposes
$$
 L\mathbf a_w\equiv y\pmod p,
$$
where $\mathbf a_w$ is the coefficient vector of $a_w$ padded to
length $d+1$, $L$ is multiplication by $P$ restricted to the chosen
rows, and $y$ consists of the coefficients of $-V_K$ there. The matrix
is triangular with diagonal the relevant nonzero endpoint of $P$.
Set $D=\det L\ne0$ and $z=\operatorname{adj}(L)y$, viewed as a
polynomial of degree at most $d$. For primes dividing
$2D$ the matrix may be singular, so we count using the actual
small-span condition. For fixed $p$, distinct small-span outputs have
distinct least exponents, since pairwise difference span is at least
$s$. In fact their number is at most $d+2$ by the following argument.
Subtract a small-span output of largest least exponent from each of
the others. The lower exponent survives, and must lie between
$\min\deg_x(P\bmod p)$ and $\min\deg_x(P\bmod p)+d$.
Thus we charge at most $d+2$ words per exceptional prime.

For $p\nmid2D$, $D a_w\equiv z\pmod p$ determines at most one
word by pairwise separation. To count the union over such primes,
start at the empty prefix and descend the binary tree from the outside.
If a node has $r$ prescribed letters, the coefficient of
$(x-1)^{r+2}$ in $a_w$ takes one fixed integer value $L_i$ on
each next branch $i$. Indeed $F_i(a)=1-4i(x-1)^2+O((x-1)^3)$
for all word inputs and each outer slope begins with $-2(x-1)$.
Thus $|L_0-L_1|=2^{r+2}$. At least one branch has
$$
 [ (x-1)^{r+2} ] z -D L_i\ne0
$$
over the integers. Charge all prime divisors of this integer and
continue only on the other branch. After at most $m$ steps there
is at most one additional word.

For the size estimates the coefficients of $P$ and $V_K$ have
$O(C(K)+R)$ bits by the bracket state sum. In particular, $P$ itself
is the all-zero word difference, and a diagram with $c$ crossings
has at most $2^c$ states, each contributing a monomial times a loop
power at most $c$. Determinants of order $d+1$ therefore have
$O(m(C(K)+R))$ bits by expansion. Taylor coefficient extraction
adds $O(d+\log(d+1))$ bits and $a_w$ has coefficient norm at most
exponential in $m$ by the recursion. Each charged nonzero integer
has $O(m(C(K)+R))$ distinct prime divisors. This proves the bound
including the exceptional primes and the two choices of interval.

## Relation to coefficientwise triviality and checks

For $M'\ge2$ genuine coefficientwise $M'$-triviality means
$V_J-1\in M'\mathbb Z[t^{\pm1}]$. The unknot-target outputs above
fail this for every $M'$, despite agreement at every unit of each
ring in Note 27's size range, even after the satellite tests.
By contrast Theorem 13 in the cited arithmetic note reports exact
content $2^{\lfloor X/304\rfloor}$ for its examples, hence genuine
triviality for precisely the nontrivial divisors of that power.
Its multiplicative tangle operation uses a different coefficient,
the cup-cap coefficient of an insertion with unknot caps. It can be
even while the through coefficient takes value one at one.

I ran `python3 -IB jones-moment-27/binary_check.py` successfully.
Additional finite checks used its integer Laurent routines on all
256 length-eight words and all 32,640 pairs, verifying unit endpoints,
content one of every pair difference and the splitting coefficient
$2^{r+2}$ in absolute value. Direct diagram smoothing also reproduced
both unit endpoints on all 24 products of $n=1,2,3$, block lists
$(1,1),(2,4,2)$ and words $000,001,010,111$, including all three
fixed slots. The proofs above handle arbitrary lengths.

The first unresolved inference for detection is structural. These
computations do not show that every nontrivial prime knot admits a
cycle presentation with the unknot target, or even that its Jones
difference from one is nonzero. The older examples also preclude a
universal content-one claim.
