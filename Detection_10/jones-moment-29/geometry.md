# Positive average at bounded distance from minimum

The target in [Round 29](target.md) is whether the ordinary identity
$V_K(t)=1$ forces a classical oriented knot in the three-sphere to be trivial.
The calculation below tests the proposed aggregate inequality in
[Note 28](../jones-moment-28/README.md). It uses the project at
86ed3865ded031693776f7a9decb3c9e98f73b95 and the prototype through Note 28.

**Proposition.** For every $n\ge268$ there is a prime knot $K_n$ and a
diagram $D_n$ such that

$$
\begin{gathered}
\operatorname{cont}(V_{K_n}-1)=2,\qquad
V_{K_n}-1\in(t+1)^3\mathbb Z[t^{\pm1}],\\
2n-51=\operatorname{span}V_{K_n}\le c(K_n)\le c(D_n)=2n+350 .
\end{gathered}
$$

Here content means the positive gcd of the coefficients. In particular these
knots have determinant one, zero curvature and genuine coefficientwise
agreement with the unknot modulo two. A single twist region accounts for
$2n-236$ crossings, each with

$$
 D_e=12\,089\,864\,089\,782 .
$$

The values on the remaining 586 crossings are uniformly bounded. Thus
$\sum_e D_e/c(D_n)$ tends to this strictly positive number. The knots are
pairwise distinct even up to mirror, by the span. In particular a negative
total cannot be proved for all sequences of such diagrams satisfying
$c(D)/c(K)\to1$, even if the gap is bounded by $401$. These growing twist
regions are essential for the span bound.

## Two tangles

Use $t=A^{-4}$, loop value $d=-A^2-A^{-2}$, $I$ for two through strands
and $E$ for the cup and cap. Write

$$
 P=E/d,\qquad R=I-P,\qquad H=1+t+t^2,\qquad d^2-1=H/t.
$$

In the trace divided by $d$, the two orthogonal idempotents $P,R$ have
values $1/d,(d^2-1)/d$.

Use [Detection 7, the multiplication lemma and its two leaves](../../Detection_7/jones-distribution/jones-arithmetic.tex#L569)
to make a through tangle $T$ with oppositely directed strands. Multiply
the 20-crossing Eliahou–Fromentin pair and the leaf of 19 full positive
twists, with the 56-crossing connector from that lemma. The capped closure
is the unknot. Its writhe-corrected vector is

$$
 (1-dg)I+gE,\qquad
 g=QG\,(1-t^{-38})/d .
$$

Here the coefficient lists for $Q,G$ start at $A^{-38},A^{-26}$ respectively
in steps of four, in the convention of that lemma.

~~~
Q    1 -4 5 -1 -7 13 -10 0 10 -12 6 1 -4 3 -1
G    2 -8 18 -30 36 -30 12 12 -30 36 -30 18 -8 2
~~~

Let $M=T(2,45)\#T(2,73)$ with positive braid words. Write $J=J_3(M)$
for its zero-framed reduced third color. For the second tangle take its
zero-framed two-parallel, then $n$ positive full twists on these
oppositely oriented strands. Its vector is $P+t^{-2n}JR$. Indeed the
parallel acts by $1,J$ on the two summands as in
[Note 15B, Theorem 1](../../Detection_9/jones-moment-15/satellite15.tex#L230). A single
positive crossing on opposite strands has corrected vector
$-A^4I-A^2E=P-t^{-1}R$.

Rotate $T$ a quarter turn, so its vector becomes
$gI+(1-dg)E$. Stack with the second tangle and take the trace closure.
Equivalently one closes $T$ along the two sides of the twisted band of
$M$. The two endpoint matchings form a single component. This drawing
costs $114$ crossings for $T$, $4(45+73)=472$ for the blackboard
parallel and $2(n-118)$ in a single twist region. The last count includes
the correction of the framing of the $118$-writhe companion diagram.

Put

$$
 C=\frac{g}{dt},\qquad B=1-HC,\qquad L=HCJ .
$$

The normalized trace is

$$
 V_{K_n}=B+t^{-2n}L=1+HC(t^{-2n}J-1).
$$

The $P$ term is $(g+d(1-dg))/d=B$. The $R$ term is
$(d^2-1)gt^{-2n}J/d=t^{-2n}L$.

## The two screens, span and primeness

For $m=45,73$ use the formula

$$
 J_3(T(2,m))=
 \frac{t^m[5]-t^{3m}[3]+t^{4m}}{[3]},\qquad
 [j]=\sum_{h=-(j-1)/2}^{(j-1)/2}t^h
 \quad(j\text{ odd}).
$$

This is the $n=3,p=2$ cabling formula used in
[Note 26](../../Detection_9/jones-moment-26/geo.md). The script also checks the product
by tracing two actual four-strand cables. In particular $J(-1)=1$.
The formula for $C$ gives an integral Laurent polynomial divisible by
$(1+t)^2$, since $Q,G,1-t^{-38}$ vanish to orders $2,1,1$ at $-1$
and $d^2$ vanishes twice. Thus $V-1$ vanishes at least cubically there.
The content of $C$ is two, directly from its list calculation or by
Gauss's lemma. The outer coefficients of $J$ are units. The exact
support endpoints are

| Polynomial | Least | Greatest |
|---|---:|---:|
| $C$ | $-49$ | $14$ |
| $B$ | $-49$ | $16$ |
| $J$ | $116$ | $470$ |
| $L$ | $67$ | $486$ |

For $n\ge268$ the two blocks of $V$ are disjoint and $t^{-2n}J-1$
is primitive. This proves the span and content assertions. The standard
bracket span bound gives the lower bound on crossing number.

The satellite pattern at zero twists gives the unknot on the unknot
companion, by the capped closure of $T$. Thus it has no knotted local
arc. Its wrapping is two. A meridional disk meets it twice with opposite
signs, and wrapping zero would make its value independent of the companion,
contradicting $HC(J-1)\ne0$. Twisting the solid torus by $n$ meridional
disk twists preserves wrapping and the absence of knotted local arcs by
homeomorphism. As in [Detection 7, counting prime outputs](../../Detection_7/jones-distribution/jones-arithmetic.tex#L626),
this proves primeness on our nontrivial companion. In detail a decomposing
sphere minimized against the companion torus can have only essential
intersection circles on that torus. An inessential innermost disk there
cannot enclose one puncture of the sphere by parity, and the unpunctured
side permits a reduction. An innermost disk on the sphere with at most
one puncture then contradicts incompressibility on the outside or wrapping
two on the inside. A disjoint decomposing sphere would give a knotted
local arc.

## The crossing calculation

Remove any one crossing of the $2n-236$ positive crossings in the twist
region. The $I$ coefficient $a$ of the exterior equals its eigenvalue on
$R$ and is $gJ(-t^{-1})^{2n-1}$. The missing crossing closes $aI+bE$
to $A^6a+b$ in the corrected normalization, by the displayed crossing
vector. The lists of Note 28, up to common signed monomial, therefore
come from

$$
\begin{aligned}
 x &= A^6 a=t^{-2n}(1+t)CJ,\\
 y &= x-V=-t^{-2n}t^2 CJ-B .
\end{aligned}
$$

Here $s=1$. The terms of $y$ are disjoint by the support table.
Consequently summing individual coefficient powers gives independent
of $n$

$$
 q=-2\,063\,169,\qquad r=75\,731\,684\,280\,613,\qquad
 (4r-3q^2-1)/24=12\,089\,864\,089\,782 .
$$

For any of the fixed 586 crossings, the exterior at that cut is a linear
function of the twist region vector

$$
 t^{-2(n-118)}I+\frac{1-t^{-2(n-118)}}{d}E .
$$

The displayed quotient has uniformly bounded individual coefficients by
the alternating geometric sum. Each entry therefore has uniformly
bounded individual coefficients after multiplication by and addition of
fixed Laurent polynomials. The aligned lists satisfy $\|x-y\|_1=\|V\|_1$,
bounded by the fixed two blocks. Hence $q=\sum(x_i-y_i)(x_i+y_i)$ and
$r=\sum(x_i-y_i)(x_i^2+x_iy_i+y_i^2)$ stay bounded as claimed.

## Scope and check

Run [geometry.py](geometry.py) with Python 3 from the Detection_10 directory.

~~~sh
python3 -IB jones-moment-29/geometry.py
~~~

The script accepts the path to the sibling checkout as an optional
argument. It recomputes $Q,G$ with the earlier verifier, checks the two
expressions for $J$, calculates the disjoint block moments and reconstructs
the marked crossing by direct stacking for $n=268,281$.

The minimum-diagram inequality is open. A bounded crossing excess can
change all the marked tangles, and no transfer to minimum drawings has
been proved. The construction does not contradict individual nonvanishing
somewhere. Indeed every displayed twist crossing detects these nonunits.
There is no new object exclusion under the forward comparison, no count
bound and no resolution of detection or prime finiteness. The proposition
is a self-reviewed obstruction to a proposed proof by aggregate sign.
