# Verification of two-factor uniqueness

I checked [crossreview.md](crossreview.md) through “Applying the claim” (lines 1–107, ending in one newline) at SHA-256
`732de80e75df752a531aa8fc932ddc0a955569d60d52d9fa458565c438905b26`
and the relevant calculations in [cross.md](cross.md) at
`6f60d58aae1bba6c6394304bdbf267bd2756155570950e8890f3208ddcdcced5`.
The [Note 19 target](target.md) uses Jones-Vassiliev-Polynomial
`9886e08473f894aaa4a4941c458e15037a510631` and Notes 08–18.

**Verdict.** The two-factor argument is valid. For any two-string tangle in a ball whose $E$-closure is a knot with normalized ordinary Jones polynomial one, put $P=a/(a+db)$ as below. If $P$ is nonmonomial and a distinct rational slope gives another such knot, then $P$ is irreducible in $\mathbb Z[x^{\pm1}]$. Consequently any finite vertical stack with each $E$-closure a unit knot and at least two nonmonomial $P_i$ has exactly one rational unit slope, $E$. This counts factors with multiplicity, permits arbitrary order, and requires no conditions on primeness, minimality or growth. Here is my reconstruction, including a direct check of the root evaluations.

## From two unit slopes to an integral quotient

Use [Note 18's conventions](../jones-moment-18/fillings18.tex). Write $x=-t=-A^{-4}$, $d=A^2(x-1)$, $s=d^2=2-x-x^{-1}$ and $\Phi=x^2-x+1$. The reduced bracket is $aI+bE$ with $E^2=dE$, $F=a+db$, and trace values $d,1$ on $I,E$. The $E$-closure reads $F$, a signed power of $A$ by hypothesis. The entries $a,A^2b$ share a degree class modulo four. Indeed flipping a smoothing changes the crossing exponent by two and the circle count after $I$-closure by one in parity. The $I,E$ matchings contribute two and one circles respectively, and each internal circle has factor $A^2(x-1)$. Thus $P$ and $A^2b/F$ are integral Laurent, with
$$
1-P=(x-1)A^2 b/F.
$$
Both $a$ and $F$ multiply under stacking. A vertical braid of exponent $j$ has entries $(1,(x^j-1)/d)$ up to a signed power of $A$, by powering $(1,A^{-2})$. It fixes the cap slope, sending $P$ to $x^{-j}P$. Since $P(1)=1$, take $j=P'(1)$ to arrange $P'(1)=0$, preserving factorization up to units.

At $x=1$ the $I$-closure $da+b$ now vanishes. This closure consists of two components. Indeed the bracket at $x=1$ has the parity of the bracket at $A=1$ after reduction by $2,A-1$ in $\mathbb Z[A^{\pm1}]/(A^4+1)$. At $A=1$ a diagram with $c$ crossings and $r$ components has bracket $(-1)^c(-2)^{r-1}$ by crossing changes to an unlink and the writhe correction. Thus a knot cannot have determinant zero. Conversely a bracket of modulus one at $x=1$ is a unit there, with inverse its conjugate, so reduces to one and forces one component. The two planar closures have equal crossing counts, so $(da+b)/F=-2$ at $A=1$. Since
$$
d(da+b)/F=1+(s-1)P,
$$
we have $P(-1)=1$.

For a filling $W$ the trace of the stack is $(da+b)a_W+F b_W$. Hence its determinant is $|b_W|$ at $x=1$. By rational tangle classification, the primitive slope pair there is $(a_W,A^2 b_W)$ up to common phase. The braid and quarter turn act on this pair by $(u,v)\mapsto(u,u+v)$ and $(u,v)\mapsto(-v,u)$ respectively at $x=1$, starting from $(1,0)$. Thus the determinant-one slopes, represented by $(-j,1)$ for $j\in\mathbb Z$, are precisely quarter-turned braids with entries $((x^j-1)/d,1)$ up to phase. The parity argument above makes each closure a knot. The cap has $j=0$.

Dividing the trace by $F$, the braid phase and $x^j$ yields
$$
R_h=1+(x^h-1)Y,\qquad h=-j,\qquad
Y=\frac{(s-1)(1-P)}s\in\mathbb Z[x^{\pm1}].
$$
Here $1-P$ has a double zero at one and $s=-(x-1)^2/x$. All discarded phases are signed powers of $A$. At a second unit slope $R_h$ must therefore be a monomial, with coefficient one by evaluation at one. Invert the variable and reverse all indices if necessary so $h=m>0$. For some integer $U$ we get
$$
Y=\frac{1-x^U}{1-x^m},\qquad
P=1-\frac{(x-1)^2}{\Phi}Y. \tag{1}
$$
Nonmonomiality gives $U\ne0$, and integrality gives $m\mid U$. At each $m$th root the removable value of $Y$ is $X=U/m$. Since $Y$ vanishes at the primitive sixth roots and at $-1$, we get $6\mid U$, $6\nmid m$ and $m$ odd. In particular $X$ is even and nonzero.

## Checking the two evaluations

For completeness the needed modulus statements of [Note 16](../jones-moment-16/three-strands.md) follow directly from the bracket. Take a knot diagram of determinant one and its plane black checkerboard graph on $v$ vertices. Let $\epsilon_e=\pm1$ so the ratio of the black-joining smoothing weight to the other weight is $A^{2\epsilon_e}$. For the set $S$ of black-joining edges, the number of state circles is $2k(S)-v+|S|$, by the boundary count of the plane thickening, with $k(S)$ counting components including isolated vertices. At $d=0$ the one-circle states are exactly spanning trees. Taking $A^2=-i$ there, the tree weights differ from $\prod_{e\in S}\epsilon_e$ by a common phase. Thus the signed reduced graph Laplacian $M$ has determinant $\pm1$ by the matrix-tree identity. Equivalently, expand $M=D\,\mathrm{diag}(\epsilon_e)D^\top$ by Cauchy–Binet for a reduced incidence matrix $D$. The nonzero maximal minors are precisely those of trees and equal $\pm1$ by leaf elimination.

At $x=i$ or $x=\omega$ a primitive cube root, put $p=s=2$ or $3$ respectively. Up to a unit modulus factor the bracket equals
$$
d^{-v-1}\sum_{\sigma\in\mathbb F_p^v}
\prod_{e=ab}\left(1+dA^{2\epsilon_e}{\bf1}_{\sigma_a=\sigma_b}\right).
$$
Expanding the product gives $p^{k(S)}$ colorings for each $S$, exactly the required circle weight. Each equal-color factor is $-A^{4\epsilon_e}=x^{-\epsilon_e}$. For $p=2$ use lifts $0,1$ and square differences modulo four. For $p=3$ square differences modulo three. In both cases $1-(\sigma_a-\sigma_b)^2$ represents the equality indicator in the respective modulus. Fix one color to zero by translation. The sum therefore equals, up to phase,
$$
p\sum_{y\in\mathbb F_p^{v-1}}x^{y^\top M y}.
$$
For $p=2$ the quadratic exponent modulo four is independent of lifts. On squaring the modulus of the inner sum and grouping pairs by difference $z$, the dependence on $y$ is $(x^2)^{y^\top Mz}$. Orthogonality leaves only $z=0$ since $x^2$ is a primitive $p$th root and $M$ is invertible modulo $p$. The squared modulus of the bracket is $p^{-v-1}p^2 p^{v-1}=1$.

Apply this to the determinant-one filling $h=2$. If $U\equiv2\pmod4$, odd $m$ gives $Y(i)=1\pm i$, so $|R_2(i)|^2=5$. If $3\mid m$, then $Y(\omega)=X$ and $|R_2(\omega)|^2=1+3X(X-1)>1$. Both contradictions persist under inversion by complex conjugation. Hence $12\mid U$, $\gcd(m,6)=1$ and $12\mid X$.

## Recovering the polynomial from the product with its reversal

Use $\bar f(x)=f(x^{-1})$. First $P,\bar P$ have no common nonzero root. Indeed (1) gives $1-\bar P=x^{m-U}(1-P)$, so such a root $z$ satisfies $z^{U-m}=1$. The exponent is odd and nonzero, hence $\Phi(z)\ne0$. If $z^m\ne1$ we get $Y(z)=1$ and $P(z)=z/\Phi(z)\ne0$. Otherwise $Y(z)=X$ and $P(z)=0$ requires $s(z)=-1/(X-1)$, negative for positive $X$ and a rational noninteger for negative $X$. But $s(z)$ is a nonnegative algebraic integer.

Set $n=|X-1|\ge11$, $L=mn$, $B=(x^L-1)/(x^m-1)$ and $T=(x-1)^2/x$. Then $(\Phi/x)P=1+T(1-Y)$. For $X>0$ we have $1-Y=-x^m B$, and for $X<0$ we have $1-Y=\bar B$. Invert $(\Phi/x)P$ by variable substitution in the negative case, obtaining in either case
$$
G=1+B A_0,\qquad A_0=-x^mT\text{ or }T.
$$
Take any integral Laurent $J$ with $J(1)=1$ and $J\bar J=G\bar G$. Its span agrees with that of $G$, at most $L+1$ since $G$ has support in $[0,L+1]$ or $[-1,L-m+1]$. Multiply $J$ by a monomial to place its support in $[0,L+1]$.

Let $c_{rj}$ be the coefficient at $r+mj$ after reduction modulo $x^L-1$, for $0\le r<m$ and $0\le j<n$. On the $L$th roots other than $m$th roots, $|J|=1$. Orthogonality on the two sets of roots, subtracting their sums of $|J|^2$ and dividing by $m$, gives
$$
n-1=n\sum_{r,j}c_{rj}^2-\sum_r\left(\sum_j c_{rj}\right)^2
=\sum_r\sum_{i<j}(c_{ri}-c_{rj})^2 .
$$
A nonconstant row with $a$ minima contributes at least $a(n-a)\ge n-1$. Equality requires one exceptional entry differing by one from all others. Thus all rows are constant apart from one such alteration. Constant rows are multiples of $B$ and $B\mid x^L-1$. Therefore
$$
J=\epsilon x^k+B R,\qquad \epsilon=\pm1,\qquad 0\le k<L,\qquad \deg R\le m+1,
$$
with $R$ an integral polynomial since $\deg B=L-m$. From $1=\epsilon+nR(1)$ we get $\epsilon=1$.

Put $A=x^{-k}R$ so $J=x^k(1+B A)$. Write $D=A-A_0$, $H=A\bar A-A_0\bar A_0$, $C=(x^m-1)\bar A$, $C_0=(x^m-1)\bar A_0$ and $W=C-C_0-H$. Expanding the product identity and dividing by $\bar B$ gives
$$
x^{L-m}D+\bar D+BH=0,\qquad W=x^L\bar W,
$$
where the second equality follows by multiplication by $x^m-1$. Both $H,C_0$ are supported in $[-m-1,m+1]$, and $C$ in $[k-m-1,k+m]$.

* If $2m+2<k<L-2m-1$, both $C$ and $x^L\bar C$ miss $[-m-1,m+1]$, as do the reflections of $H,C_0$ about $L/2$. This forces $C_0=-H$, impossible because $H$ is symmetric and $C_0=(x^{\pm m}-1)T$ is not.
* If $k\le2m+2$, $W$ has upper exponent at most $3m+2$. Since $L\ge11m>6m+4$ even at $m=1$, symmetry about $L/2$ forces $W=0$.
* If $k\ge L-2m-1$, use $k'=k-L$ and $A'=x^{-k'}R+x^m-1$. This gives the same $J$ because $1+B(x^m-1)=x^L$. Now $A'$ is supported in $[0,3m+2]$, and the recomputed $H,W$ have upper exponent at most $3m+2$. Again $W=0$.

In the resulting representation $H=(x^m-1)\bar D$ is symmetric, hence $D=-x^m\bar D$. Expanding $H$ gives
$$
\bar D\big(x^m-1-A_0+x^m\bar A_0-D\big)=0 .
$$
Thus $A=A_0$ or $A=x^m-1+x^m\bar A_0$, giving $1+B A=G$ or $x^L\bar G$. This proves $J$ is a monomial times $G$ or $\bar G$.

## Consequence and scope

For a factorization $P=fg$ take $J=(\Phi/x)\bar f g$, making the same variable inversion as for $G$ when $X<0$. Then $J(1)=1$ and $J\bar J=G\bar G$. Cancelling the symmetric prefactor and the common factor in the two possibilities shows $f$ or $g$ is associated to its reversal. Any such factor of positive span would give a common nonzero root of $P,\bar P$. A span-zero factor is a unit since $f(1)g(1)=1$. This proves irreducibility.

The stack has unit cap by connected sum, and its $P$ is the product of the $P_i$ up to the final monomial adjustment. Two positive-span factors contradict irreducibility, proving the claimed uniqueness. No existence of an individual tangle realizing (1) is needed. The calculation uses no Mahler measure bounds, finite search, or topology of the stripped stacks. Applying it to actual crossing exteriors still requires a reason that at least two of their polynomials have positive span. The result by itself supplies no second filling, no strict exclusion against the [fixed comparison](../jones-moment-14/target.md), and no bound on crossing number, reduced mod-two Khovanov rank or the number of prime exceptions. Both detection and the possibility of finitely many positive prime exceptions remain open here.
