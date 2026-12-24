# A uniform five-row realization for the separate differential tests

At baseline dcdfcce1 the question remains whether every classical knot with
$V_K=1$ is trivial. The [earlier genuine Floer example](../../Detection_4/05-colors.tex)
uses two opposite directions of the linear coefficient. Here the Floer side
can be **any** genuine two-variable knot complex with normalized
$\Delta(-1)=1$, even if the positive equal-variable Smith exponents are
unbounded across the examples. The Khovanov side is formal. Thus one may
keep the full Floer complex of a given knot, including conjugation and
whatever Alexander moments it has. Taking $\Delta=1$ keeps every Alexander
derivative zero. Merely assuming $\Delta(-1)=1$ does not imply that extra
condition.

## What is realized

Use the degrees of [Three matchings](../../Detection_4/03b-gradings.tex)
and [Trial 13](../jones-trial-13/flow.md). The required comparison here is
graded chain homotopy equivalence over $P=\mathbb F_2[W]$, with degrees
$(d,p)=(M-A,A\bmod 2)$, $|W|=(-1,1)$ and differential of degree $(-1,0)$.
One can realize all of the following simultaneously.

* A finite multiset of $(i,j)$, $0\le j\le4$, with
  $\sum(-1)^i t^j=1$ as a polynomial.
* A square-zero transfer on its free $P$-module with
  $(d,p)=(j-i,j\bmod 2)$ and entries $W^e$ satisfying
  $\Delta i\ge3$ odd and $\Delta j=\Delta i-1+e$. After splitting off
  graded contractible pairs this is isomorphic to the minimized
  equal-variable complex. In particular its reduction and connecting
  maps agree in the indicated gradings.
* A separate reduced Bar–Natan matching with singleton $(0,0)$ and
  $\Delta i=1$, $\Delta j=1$ or $2$. Each matched arrow can be given
  weight $H^{\Delta j}$ in the Bar–Natan variable $H$, yielding a
  square-zero normal form with free summand at the origin.

These are absolute choices of the displayed gradings. They also work for
the weaker comparison allowing common shifts. No identification of the
Bar–Natan singleton with the free minus generator or with the Rasmussen
invariant of the input knot is imposed. No commuting relation between the
two differentials, cube of a diagram or realization of a Khovanov group
by a knot is asserted. The formal Euler polynomial does not compute the
Jones polynomial of the input knot.

## Putting all Smith lengths in five rows

Minimize over $P$ and use homogeneous elementary pairs
$u\to W^e v$ with $e\ge1$ and one free generator. To see this decomposition,
choose a nonzero entry of smallest exponent $e$ and write
$\partial u=W^e v$. The vector $v$ is a homogeneous cycle with a unit
coordinate transverse to $u$ (a diagonal entry is excluded by degrees).
Use it as a basis vector and clear the $v$-components of all other images
by adding homogeneous multiples of $u$. Square zero then precludes any
incoming $u$-component. Iterate, discarding any exponent-zero pairs.
The rank-one free assertion is the localized knot input. For the generator
degrees with multiplicity,
$$
\sum(-1)^{d+p}=\Delta(1)=1,\qquad
\sum(-1)^d=\Delta(-1)=1.
$$
These identities follow by reduction modulo $W$ and the Alexander Euler
formula. In particular the free generator satisfies $d+p$ even, since
every paired contribution cancels in the first sum. Place it at
$(i,j)=(p-d,p)$ with $p\in\{0,1\}$. There is no requirement that $d=0$.

For a pair with source $(d,p)$ the target has degrees
$(d+e-1,p+e\bmod2)$. Make $e$ arrows $a_k\to W b_k$, $0\le k<e$,
with $p_k=(p+k)\bmod2$. Both endpoints have level $d+k$ and their
rows are $p_k,p_k+3$ respectively. Set $i=j-\text{level}$. Include a
constant entry $a_{k+1}\to b_k$ for $k<e-1$. Its jumps are
$(\Delta i,\Delta j)=(3+2p_k,2+2p_k)$. The matrix squares to zero
since the $b$'s are sinks. Each constant pivot eliminates an adjacent
pair and multiplies the weights of the two adjoining arrows. In order
from the left this leaves $a_0\to W^e b_{e-1}$ in precisely the
prescribed degrees. This is why the bound on the rows is independent
of $e$. The homotopy equivalence here need preserve only $(d,p)$,
not the auxiliary cube filtration $i$.

## Completing the Euler and Bar–Natan conditions

Work in $\mathbb Z[x^{\pm1},y]$, with $x^iy^j$ denoting one vertex.
Put $N=1+x^3y^2$, $B_r=1+xy^r$ for $r=1,2$. These record an isolated
constant transfer pair and a Bar–Natan pair respectively. Write $F$
for the vertex polynomial just constructed, counting each vertex once.
The internal constant pivots cancel in both signed sums, so
$F(-1,1)=F(-1,-1)=1$. Consequently
$$
Q(y)=\frac{1-F(-1,y)}{1-y^2}
$$
is an integral polynomial of degree at most two (possibly zero).
The signed profile $F+QN$ has Euler polynomial one.

We can express $G=F+QN-1$ as $P_1 B_1+P_2 B_2$ with signed Laurent
coefficients, never leaving the five rows. Move each term of positive
$y$-degree down to zero by $y=x^{-1}(B_1-1)$. This uses only adjacent
rows. The remainder $f(x)$ vanishes at $-1$ since $G(-1,1)=0$, so use
$$
1+x=(1-xy)B_1+x B_2 .
$$
In particular $B_2$ is needed only on rows zero and two in this step.

Finally increase both sides of
$$
F+QN=1+P_1 B_1+P_2 B_2
$$
by monomial translates of $(1+x)N B_r$. This adds only nonnegative
pairs on either side and contributes zero Euler polynomial. Each negative
pair coefficient can be corrected one unit at a time as follows.

* For an $N$ starting at row $j=0,1$, use $r=1$ and the lower copy of
  $N$. For $j=2$ use the upper copy, translating the starting row down
  by one.
* For a $B_1$ starting at $j=0,1$, place it in the lower copy of
  $B_1$. For $j=2,3$, use the upper copy, translating the starting
  row down by two. For $B_2$ use the lower copy at zero.

Horizontal powers of $x$ are unrestricted. This process terminates
since no new negative coefficient appears. The resulting equality of
nonnegative vertex counts gives a grading-preserving bijection of the
two sides. Keep the original transfer and extend it by disjoint
constant pairs on the left, then transport the right matching by the
bijection. Extra translates may occupy both endpoints zero and four
if desired.

## Cost and sharpness

Let $T$ be the sum of positive exponents, $n=1+2T$ and $d_*$ the
level of the free generator.
The construction without optional translates has
$$
h\le131(n+1)+24|d_*|.
$$
Indeed $\|F\|_1=n$, and the coefficients of $Q$ are
$1-[y^0]F(-1,y), -[y^1]F(-1,y), [y^4]F(-1,y)$,
so $\|Q\|_1\le n+1$ and $\|G\|_1\le3(n+1)$.
Row reduction costs at most $4\|G\|_1$ adjacent pairs. At $y=-x^{-1}$
every pair $a_k,b_k$ cancels, and $N$ evaluates to $1+x$, giving
$$
\frac{f(x)}{1+x}=Q(-x^{-1})+
\frac{(-1)^{d_*}x^{-d_*}-1}{1+x}.
$$
The last quotient has norm $|d_*|$ by geometric summation. Each
quotient term needs three pairs. Thus at most
$4\|Q\|_1+4\|G\|_1+3|d_*|$ corrections are needed, each adding eight
vertices to the initial signed total of at most $n+2\|Q\|_1$.
On genuine knot data [the signed length formula (5)](general.md)
gives $|d_*|\le T$, hence $h\le286T+262$.

Run `python3 -IB jones-trial-14/models_check.py` from the Detection_5 directory.
The [check](models_check.py) tests 1,154 synthetic inputs including
length 1,000 and recovers $h=17$ for the earlier Whitehead-double
profile with $m=1$. Synthetic inputs need only satisfy the signed
sums and are not claimed to satisfy other knot constraints.

Width four is optimal as a uniform bound in this category.
At width at most three, [the constant-block calculation](../jones-trial-13/flow.md)
forces every positive exponent to be one and the connecting map to
run from just one parity to the other. The genuine genus-one groups
and direction ranks in [the Whitehead-double example](../../Detection_4/05-colors.tex)
have both directions nonzero and $\Delta=1$. Thus the conclusion
already needs width four on genuine Floer inputs satisfying all
Alexander moments. The result excludes a proof of detection from
these separate data alone. Compatibility with one diagram remains open.
