# Adequate companions and the unit test

I checked the proposed adequate-companion argument relative to
[target.md](target.md), project baseline
`9886e08473f894aaa4a4941c458e15037a510631`.
The proof works with a larger range of pattern crossings.

**Claim.** Let $C$ have an adequate diagram of $c>0$ crossings, and
let $s=s_A+s_B$ count the state circles in the two planar extreme
smoothings combined. Let $P$ be any knot pattern admitting an annular
diagram of $D$ crossings. Under
$$
                       3D<4c+2s-2
$$
we have $V_{P(C)}=1$ if and only if $\mathcal B_P=\delta$.
In particular the test holds at $D\le2c$ for reduced alternating
companions, since then $s=c+2$. The numerical threshold here is
sufficient. Its optimality is open in this argument.

## Degree calculation

Use $A$, $e_j$, $p_j$, $E_j(C)$ and the single-pattern interval
$[L,U]$ of [companion-review.md](companion-review.md). In particular
$$
\delta V_{P(C)}=\sum p_j E_j(C),\qquad
\operatorname{supp} p_j\subseteq [L+2j,U-2j],\qquad
U-L\le4D+4,\qquad [L,U]\subseteq[-6D-2,6D+2].
$$
All occurring indices have one parity. Write $h_j=\deg_A E_j$,
$\ell_j=-\min\operatorname{supp} E_j$. Using $n=j+1$, $t=A^{-4}$
in [Kalfagianni, Theorem 3.2, p. 7](https://arxiv.org/pdf/1601.03307#page=7)
gives
$$
h_j=2c_-j^2+2(2c_--c+s_A)j,\qquad
\ell_j=2c_+j^2+2(2c_+-c+s_B)j.
$$
Here $c_\pm$ count positive and negative crossings respectively.
Both functions are convex and vanish at zero. Their sum is
$2cj^2+2sj$. Neither endpoint individually needs to be nonnegative.

Suppose $\sum p_jE_j=\delta$ and take the largest occurring index $j$.
If $j\ge3$, choose the end with larger value $H_j=\max(h_j,\ell_j)$.
Use that same end $H_i$ at all lower indices, i.e. use the same
polynomial $h$ or $\ell$ throughout, inverting $A$ in the second
case. Then $H_j\ge cj^2+sj>0$. Convexity gives, for $0\le i\le j-2$,
$$
H_j-H_i\ge (1-i/j)H_j\ge2cj+2s.
$$
This gap exceeds $4D+4-2j$, since the threshold implies
$4D+4-2j\le4D-2<(16c+8s-14)/3<6c+2s$ by $s\le c+2$.
In the selected direction, all coefficient exponents lie in a common
interval of width at most $4D+4$, with $p_j$ inset by $2j$ at either
end. The extreme product term at $j$ therefore survives. Its exponent
in that direction is at least
$$
cj^2+sj-6D-2+2j\ge9c+3s-6D+4>c-s+8\ge6.
$$
This contradicts the corresponding degree $2$ of $\delta$.

If $j=2$, parity gives $p_2E_2=\delta-p_0$. The left side has
span at least $8c+4s$. The right side, if nonzero, has span at most
$6D+4$. Indeed the support of $p_0$ alone has width at most $4D+4$,
and the distance from either exponent of $\delta$ to any exponent
of $p_0$ is at most $6D+4$. The threshold makes this impossible.
If $j=1$, only $p_1 E_1$ occurs and its span is at least $2c+2s>4$.
Here each extreme state has at least two circles by adequacy and $c>0$.
Hence $j=0$ and $p_0=\delta$. The converse follows by evaluation.
For patterns of odd winding alone the same proof for $j\ge3$ even
allows $6D<9c+3s+2$, since then $4D-2<6c+2s$ and
$9c+3s-6D+4>2$.

## Growth consequence and required geometric hypothesis

The identity $\mathcal B_P=\delta$ yields $V_{P(H)}=1$ for every
zero-framed companion $H$. It also forces algebraic winding zero.
At $A=-1$, put $z=-(x+x^{-1})$. A loop of winding $m$ evaluates to
$-(x^m+x^{-m})$ by the smoothing relation, as in
[Trial 16, Section 3](../../Detection_6/jones-trial-16/satellite.md).
The value $-2$ forces $m=0$.

If $P$ is geometrically essential, its geometric wrapping number
$r$ is therefore even and at least two. The hypotheses used in
[Trial 16, Sections 1 and 4](../../Detection_6/jones-trial-16/satellite.md) now hold.
One may also recover its stated multiple-twist hypothesis directly,
since disk twists fix $e_0$ and the framing change is zero at
winding zero. Consequently, for fixed $P$, there exist fixed genus,
bridge and unknotting-number bounds and a fixed Alexander polynomial
such that the count $p_0(N)$ of prime units satisfying all these
constraints and having minimum crossing number $\le N$ obeys
$$
\liminf_{N\to\infty}N^{-1}\log p_0(N)\ge\frac{\log 2}{r^2}.
$$
This holds even identifying mirror and reversal, hence also in the
oriented count. The zero-wrapping case gives no such implication.
For instance an unknot in a ball passes the unit test for every
companion.

I checked the transfer as follows. Section 1 strips local factors
without changing wrapping or winding. Jones multiplicativity and the
value and derivative at one imply that each remaining satellite
is still a unit. The resulting fixed pattern $Q$ yields a prime
for every nontrivial input and has uniformly bounded multiplicity
by the rooted splice argument there, using
[Budney, Proposition 4.17 and Theorem 4.18](https://arxiv.org/pdf/math/0506523#page=19).
Winding zero supplies a fixed spanning surface in the torus, with
unchanged Seifert form under zero-framed insertion. Null-homotopy
supplies a fixed finite sequence of crossing changes to trivialize
the pattern in the torus. Bridge number is bounded on inputs of
bounded bridge number by inserting the pattern on a monotone
interval, where framing turns can also be made monotone.

The [Ernst–Sumners count recorded by Suzuki, p. 7](https://arxiv.org/pdf/1606.04677#page=7)
gives $\gg 2^n$ two-bridge knots of crossing number $n$ up to mirrors.
A common diagram writhe class retains $\gg 2^n/n$. Pair two such
knots by summing one with the reverse mirror of the other. These
bridge-three companions have diagrams of writhe zero and $2n$
crossings, with distinct unordered pairs distinguished by prime
factorization. Thus $\gg 4^n/n^2$ distinct prime outputs admit
diagrams of at most $a+2r^2n$ crossings, for fixed $a$. This upper
bound on diagram cost suffices for minimum crossing counts. Taking
$n=\lfloor(N-a)/(2r^2)\rfloor$ gives the asserted rate. If also
$P(U)=U$, Section 4's ribbon subclass has rate at least
$(\log 2)/(2r^2)$ by restricting to diagonal pairs and applying
[Baker, Remark 6](https://arxiv.org/pdf/1409.7646#page=2).

## Scope and related work

[Stong, Proposition 4](https://msp.org/pjm/1994/164-2/pjm-v164-n2-p08-s.pdf#page=9)
gives an extreme-degree formula for restricted braid insertions on
semi-adequate companions. [Kalfagianni and Lee](https://users.math.msu.edu/users/kalfagia/diameter.pdf)
treat crossing numbers of certain Whitehead doubles via colored
Jones degrees. I found no exact duplicate in the focused search.
The argument above applies to arbitrary patterns under its diagram
inequality. It leaves open whether a single arbitrary Jones unit
has such an essential satellite presentation or produces such a
pattern. It therefore gives a conditional exponential lower bound
and leaves both global unit questions unresolved.
