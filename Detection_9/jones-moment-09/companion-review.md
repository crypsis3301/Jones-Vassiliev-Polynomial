# Recovering a bounded annular bracket from one companion

I checked the supplied trefoil test against the target at baseline
`9886e08473f894aaa4a4941c458e15037a510631` and the stronger odd
case against Sections 18–21 of [closures.tex](closures.tex).
The odd case is correct. The same optimal crossing threshold works
at even crossing numbers, with a different prime companion.

**Theorem.** For every integer $c\ge3$ there is an explicit prime
knot $C_c$ of crossing number $c$ such that for all knot patterns $P,Q$
with annular diagrams of fewer than $c$ crossings,
$$
V_{P(C_c)}=V_{Q(C_c)}
\quad\Longleftrightarrow\quad \mathcal B_P=\mathcal B_Q .
$$
Here the satellite uses preferred longitude and $\mathcal B$ denotes
the annular bracket with all contractible circles valued at
$\delta=-A^2-A^{-2}$, multiplied by $(-A^3)^{-w}$ for ordinary
diagram writhe $w$. The optimal companion crossing number for a
budget $D\ge0$ is therefore $\max(3,D+1)$. Indeed every companion
admitting a diagram with $\le D$ crossings gives identical outputs on
the core and on a copy of itself in a ball, with respective brackets
$z$ and $\delta V_C$. This also excludes the unknot for every budget.

## Common support and conventions

Put $e_0=1$, $e_1=z$, $e_{j+1}=ze_j-e_{j-1}$. Write
$\mathcal B_P=\sum p_j e_j$ and $E_j(C)$ for the unreduced
zero-framed evaluation of $e_j$ at $C$. In particular $E_0=1$ and
$E_1=\delta V_C$ with $t=A^{-4}$. The gluing formula gives
$\delta V_{P(C)}=\sum p_jE_j(C)$ since the zero framing preserves
the linking of the pattern and a diagram push-off. The parity of every
index with $p_j\ne0$ is the winding parity, by mod-two homology of
each smoothing and the Chebyshev recursion.

For $d\le D<c$ crossings let $s_A,s_B$ be the planar extreme
state-circle counts. With $L=-d-2s_B-3w$ and $U=d+2s_A-3w$,
$$
\operatorname{supp} p_j\subseteq [L+2j,U-2j],\qquad
U-L\le4D+4,\qquad [L,U]\subseteq[-6D-2,6D+2].
$$
A state of $l$ B-smoothings has at most
$\min(s_A+l,s_B+d-l)$ circles. At least $j$ of these must be
essential to contribute to $p_j$. The others contribute at most two
in either degree direction per circle in addition to $d-2l-3w$.
Capping the connected saddle cobordism between the extreme states
gives $s_A+s_B-d\le2$. Also $s_A,s_B\le d+1$ and $|w|\le d$.
These bounds apply unchanged after discarding any coefficients from
the sum. In particular $j\le D+1$ for every occurring index.

## Odd crossing numbers

Take $C_c=T(2,-c)$. The negative two-braid closure is reduced
alternating and two-bridge. To check the signs, fuse two copies of
color $j$ in the generic bracket category. The channel of color
$2i$ occurs once, has trace $[2i+1]$, and the negative crossing
acts there by $(-1)^{j-i}A^{j(j+2)-2i(i+1)}$. This is the
untwisting rule of [Kalfagianni and Lee, Section 3.2, Figure 5](https://users.math.msu.edu/users/kalfagia/diameter.pdf#page=7)
with the crossing inverted as needed to give eigenvalues $-A^3,A^{-1}$
for $j=1$. The $-c$ framing correction is
$((-1)^jA^{j(j+2)})^c$. Hence with $[k]=\sum_{h=0}^{k-1}A^{2k-2-4h}$
one obtains
$$
E_j=\sum_{i=0}^j(-1)^i[2i+1] A^{2c(j(j+2)-i(i+1))},
\qquad \deg E_j=2cj(j+2).
$$
The term $i=0$ dominates since $2ci(i+1)>4i$ for $i>0$.
Independently, [Kalfagianni, Theorem 3.2](https://arxiv.org/pdf/1601.03307#page=7)
applied with $n=j+1$, $c_-=s_A=c$, $s_B=2$ gives the same upper
degree and the lower degree $2(c-2)j$. Theorem 3.2 belongs to the
single-author paper. The analogous degrees in the two-author paper
are its equations (16)–(17).

Take the largest index where two pattern coefficients differ. For
$j\ge3$, the gap from $j-1$ is at least $14c>12D+4$, so the top of
the difference survives. This uses the full simultaneous range over
both patterns. With only even indices $j\le2$, the gap is $16c$.
A single surviving index cannot evaluate to zero. In opposite parity
there are no common nonzero coefficients, so it remains to exclude
$p_0+p_2 E_2=q_1 E_1$, $q_1\ne0$. From
$$
E_1=A^{6c}-[3]A^{2c},\qquad
E_2=A^{16c}-[3]A^{12c}+[5]A^{4c}
$$
the right side has span between $4c+4$ and $4D+4c+4\le8c$.
With $p_2=0$ the left span is at most $4D+4$. Otherwise set
$m=\deg p_2$. The single even pattern bounds imply
$\deg p_0\le m+4D$ if present, and
$\min\operatorname{supp}p_2\ge m-4D+4$. Thus the top of
$p_2[5]A^{4c}$ at $m+4c+8$ is above $p_0$ and below the entire
middle product, which starts at or above $m-4D+12c$. It is also
below $p_2 A^{16c}$. The surviving degrees $m+4c+8$ and $m+16c$
give span at least $12c-8>8c$, even at $c=3$.

## Even crossing numbers

For even $c\ge4$ let $m=(c-2)/2$. Take the rational knot given by
the numerator closure with positive continued fraction
$$
[m,1,1,m]=\frac{2m^2+2m+1}{2m+1}=\frac pq.
$$
The numerator is odd and $q^2+1=2p$. Thus this is a one-component
amphichiral two-bridge knot. The positive twist form with $p>q>0$
gives a reduced alternating diagram of $2m+2=c$ crossings. These
facts follow from [Kauffman and Lambropoulou, Sections 3–5, particularly Theorems 5 and 6](https://arxiv.org/pdf/math/0212011).
The diagram has minimum crossing number by the ordinary alternating
span formula. Both choices of $C_c$ are prime by
[Schubert's bridge sum formula, as proved by Schultens](https://arxiv.org/pdf/math/0111032),
since each is a nontrivial two-bridge knot.

In the even case the extreme exponents of $E_j$ are $\pm d_j$ with
$$
d_j=cj(j+1)+2j.
$$
Indeed [Kalfagianni, Theorem 3.2](https://arxiv.org/pdf/1601.03307#page=7)
for an alternating diagram, $n=j+1$, $s_A+s_B=c+2$ gives
$$
\operatorname{span}_A E_j=2cn^2+2(2-c)n-4=2cj(j+1)+4j .
$$
Amphichirality exchanges the two ends by $A\mapsto A^{-1}$,
and $E_0=1$ agrees directly. At $j=1$ the span is $4c+4$.

For a nonempty remaining sum with largest index $j$ and nonzero
coefficient $p_j$, both extreme exponents come from $p_j E_j$.
For $j=0,1$ there is only one index by parity. Otherwise
$d_j-d_{j-2}=2c(2j-1)+4>4D+4$, larger than the entire common
coefficient width for that pattern. In particular a nonempty
remaining sum is nonzero, and its span lies in
$$
[2cj(j+1)+4j,\ 2cj(j+1)+4D+4].
$$
These intervals are disjoint in increasing order. The gap to the
next interval is $4c(j+1)+4j-4D>0$ for all $j\ge0$.

For two equal evaluations these intervals force identical largest
indices. The common bottom then forces the same minimum exponent
$u$ of the two leading coefficients. If their difference were nonzero
its top after multiplication by $E_j$ would be at least $u+d_j$.
Every lower term from either side has top at most
$u+4D+4+d_{j-2}<u+d_j$ when $j\ge2$. At $j=0,1$ there are no
lower terms. Thus the leading coefficients coincide. Subtract their
common product from both sides and repeat. All the bounds used in
this argument survive deletion of coefficients. This proves the
simultaneous induction without assuming identical writhes.

## Original trefoil test and scope

For $N$ left trefoils in connected sum the alternating diagram has
$c_-=3N$, $s_A=2N+1$, $s_B=N+1$. The upper degree of $E_j$ is
$N(6j^2+10j)+2j$ by the same degree theorem. Removing the unknot
factor subtracts $2j$. For the test against the core, any highest
$j\ge2$ dominates the other pattern terms by a gap at least $28N+2$
against width $4D+4$ when $3N>D$. Its top is at least
$44N+4-6D-2+4>16N+2=\deg E_1$. A constant pattern coefficient
alone has width at most $4D+4<12N+4=\operatorname{span}_A E_1$.
Only $p_1=1$ remains by parity. The ball example again makes
$N=\lfloor D/3\rfloor+1$ sharp. A direct comparison of $28N$
against $12D+4$ at the originally proposed $N$ would be insufficient.

I found no duplicate in the earlier local satellite and companion
arguments or in a focused search of external satellite literature.
[Morton and Strickland](https://www.liverpool.ac.uk/~su14/papers/mortonstrickland.pdf#page=17)
give the general forward satellite formula. This search does not
establish priority. The test recovers the bracket, without determining
pattern isotopy. It gives no proof that a proper pattern with core
bracket exists and leaves the original unit and prime-unit questions
open.
