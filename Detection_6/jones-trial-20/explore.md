# A limitation on polynomial identities of every finite degree

The target at ab17fb76 and [Trial 19](../jones-trial-19/RESULTS.md) is a finite set of primes containing all prime divisors of
```math
 a(K)=|\mathrm{Hom}(\pi_1\Sigma_2(K),A_5)|
```
for all classical knots with $V_K=1$ identically. Multiplicativity reduces the target to prime knots. I did not prove it. The following obstruction works on all knots and leaves open a restriction imposed only on prime knots.

**Theorem.** There are infinitely many primes $p$ such that for every $d\ge 1$ there exist a finite signed rational combination of actual knots $K_i$ and coefficients $b_i$ with
```math
 \Delta_{K_i}=1,\qquad p\mid a(K_i),\qquad
 1=\sum_i b_i\prod_{j=1}^d V_{K_i}(t_j)
```
as an exact Laurent identity in independent variables. Every individual polynomial is nonconstant. The same knot occurs in all $d$ slots of a summand. The prime may be chosen before the degree.

Consequently no characteristic-zero polynomial identity of any fixed finite degree on the Laurent coefficients can hold whenever $p\mid a(K)$ and fail at $V=1$, even for a separate choice of identity and degree for each such $p$. Allow arbitrary linear functionals of the indicated tensors, including infinite arrays evaluated on finite supports. Lower degrees follow by setting some $t_j=1$. The same conclusion applies to a system of such identities. This addresses exact polynomial *equalities*. The strictly positive quantity $\sum_k([t^k](V-1))^2$ on nonunits shows why the signed conclusion cannot cover general inequalities. It does not cover divisibility-dependent tests in characteristic $p$.

## Inputs

My independent starting idea before reading Trial 19 was to eliminate the mirror pair $z^2+z^3-z^5$ and its reciprocal for $T(3,5)$, with $z=t^2$. These are coprime since a common root would satisfy both $z^3=z+1$ and $z^3+z^2=1$, forcing $z=-1$, which fails. This only addresses a linear obstruction at one prime. Trial 19 already has a stronger [linear obstruction](../jones-trial-19/exact.md). The proof below uses its first pattern with no change to the pattern. The two new steps are to select coprime members keeping a prime divisor and to eliminate products in independent variables.

Write $K_n$ for that pattern applied to the sum of $n$ square knots. By [the pattern calculation](../jones-trial-19/exact.md) and [its independent checks](../jones-trial-19/exact-review.md), these have Alexander polynomial one and
```math
 a_n=1+24[z^2](26+5z+5z^{-1})^{2n}\quad (z^5=1),
 \qquad F_n(t)=V_{K_n}(t)=1+c(t)(f(t)^n-1),
```
where $f=J_3(T)J_3(\bar T)$ for the trefoil $T$ and $D=t+2+t^{-1}$. The first numerator in the pattern calculation is
```math
 Dc=-t^{-6}+t^{-5}-t^{-4}+t^{-2}-2t^{-1}+2-2t+t^2-t^4+2t^5-t^6+t^7 .
```
The fixed trefoil evaluation in one of the two mirror conventions gives
```math
 f(t)=\frac{B(t)B(t^{-1})}{[3]^2},\quad
 B=1-t^2-t^3-t^4+t^7+t^8+t^9+t^{10}+t^{11},
 \qquad [r]=\frac{t^{r/2}-t^{-r/2}}{t^{1/2}-t^{-1/2}} .
```
See the [direct four-strand evaluation](explore-review.md#independent-bracket-evaluation-of-the-fixed-companion) of the doubled trefoil and its mirror, whose framing corrections cancel. In particular $f$ is Laurent and tends to infinity at infinity. Since $c$ also has a pole there, each $F_n$ is nonconstant.

Two useful exclusions hold. At $t=-1$, $F_n$ is nonzero by determinant one. If $t\ne0,-1$ satisfies $f(t)=0$, then $c(t)\ne1$. Indeed $A=t^6(Dc-D)$ is coprime with both $B$ and $t^{11}B(t^{-1})$ already modulo two. Each leading coefficient is a unit, so these checks suffice over the rationals. Here is reproducible binary polynomial division.

~~~python
def bits(degrees):
    return sum(1 << i for i in degrees)
def gcd(x,y):
    while y:
        while x and x.bit_length() >= y.bit_length():
            x ^= y << (x.bit_length()-y.bit_length())
        x,y = y,x
    return x
A = bits([0,1,2,4,5,7,8,10,12,13])
B = [0,2,3,4,7,8,9,10,11]
assert gcd(A,bits(B)) == gcd(A,bits([11-i for i in B])) == 1
~~~

## Keeping a prime while avoiding collisions

Put $g=1-1/c$. Only finitely many $x\in\mathbb C^*$ give simultaneous roots of unity $f(x),g(x)$. Here is an elementary proof. No monomial $f^a g^b$ with $(a,b)\ne(0,0)$ can be constant, since $f$ has a pole at infinity, $g$ tends to one there and $g$ is nonconstant. By algebraic dependence take a nonzero rational polynomial $W(X,Y)=\sum_i w_iX^{u_i}Y^{v_i}$ with distinct exponent pairs and $W(f,g)=0$. For a torsion pair $(X,Y)$ let $N$ be its order. Average $|W(X^k,Y^k)|^2=0$ over all units $k$ modulo $N$, using rationality and cyclotomic conjugation. The diagonal contributes $\sum_i w_i^2>0$. Each off-diagonal term contributes $w_iw_j\mu(m)/\varphi(m)$ for the order $m$ of $X^{u_i-u_j}Y^{v_i-v_j}$. Indeed the conjugates are equally distributed over primitive $m$th roots, whose sum is $\mu(m)$ by divisor inversion. As $\varphi(m)$ tends to infinity, at least one pair has bounded $m$ depending only on $W$. Each resulting monomial equation has finitely many solutions in $x$ by nonconstancy. This proves the assertion.

Let $L$ be a common multiple of all those orders of $f(x)$. For $L\mid n$ every nonzero root $x$ of $F_n$ satisfies
```math
 f(x)\ne0,\qquad c(x)\ne0,\qquad f(x)^n=g(x),
 \qquad f(x)\text{ is not a root of unity}.
```
Otherwise the exclusions above apply or $f(x)^n=1$ gives $F_n(x)=1$. Consequently a given $x\ne0$ is a root of at most one of the $F_n$ for $L\mid n$.

For any finite prime set $S$ choose $n_0$ a positive multiple of $L$ and of $q^4-1$ for every $q>5$ in $S$. Then $a_{n_0}>1$ and is coprime to the primes in $S$. To recall the [arithmetic check](../jones-trial-19/exact.md), for $q>5$ evaluate $Q=26+5(z+z^{-1})$ on fifth roots in $\mathbb F_{q^4}$. Its $2n_0$th power is one except at zeros. The root one survives. A missing inverse pair requires $X=z+z^{-1}=-26/5$ and $X^2+X-1=0$, forcing $q=521$. If there is no missing pair, $a_{n_0}=1$ in this field. Otherwise coefficient inversion gives $25a_{n_0}=-479\ne0$. For $2,3,5$ see the integer formula directly. Pick any $p\mid a_{n_0}$. Along
```math
 n=n_0+kL(p^4-1)\qquad(k\ge0)
```
the powers on all fifth roots agree modulo $p$ with those for $n_0$, zeros included. So $p\mid a_n$ throughout. Removing successively all indices whose $F_n$ vanishes at an earlier selected root or its reciprocal removes only finitely many choices each time. This supplies arbitrarily many pairwise coprime Laurent polynomials
```math
 G_i(t)=F_{n_i}(t)F_{n_i}(t^{-1}) .
```
Each is the Jones polynomial of a knot $K_{n_i}\#\bar K_{n_i}$ with count divisible by $p$. Each is nonconstant since a monomial Jones polynomial of a knot is one by value and derivative at one.

## Elimination on the symmetric power

Take $d+1$ such $G_i$. By reciprocity $G_i(t)=P_i(t+t^{-1})$ with $P_i$ nonconstant. The $P_i$ are pairwise coprime since every complex argument has a nonzero preimage. For the $d+1$ indeterminates $y=(y_0,\ldots,y_d)$ let $R_y(X)=\sum_{k=0}^d y_kX^{d-k}$. If $P_i$ has leading coefficient $b$ and degree $r_i$, form
```math
 H_i(y)=(-1)^{d r_i} b^d\prod_{P_i(\alpha)=0} R_y(\alpha)
```
with roots counted with multiplicities. This is rational homogeneous of degree $r_i$. Its specialization to $R_y(X)=\prod_{j=1}^d(X-t_j-t_j^{-1})$ is exactly $\prod_j G_i(t_j)$. The only common zero of the $H_i$ over $\mathbb C$ is the origin, since otherwise $R_y$ of degree at most $d$ would vanish at $d+1$ distinct roots.

By the Nullstellensatz all monomials of some common sufficiently large degree $M\ge\max r_i$ are in the ideal of the $H_i$. Indeed some power of every coordinate belongs to it. In expressing these monomials one may use homogeneous multipliers of degrees $M-r_i$ and rational coefficients, by retaining only degree $M$ and solving the rational linear system. Let $v$ list all monomials of degree $M$ in $y$, and set $y_0=1$. Multipliers can then be padded back to degree $M$ by powers of $y_0$. Thus
```math
 v=\left(\sum_i H_i C_i\right)v
```
for rational constant matrices $C_i$. As one entry is one, $\det(I-\sum_i H_i C_i)=0$. Its expansion gives one as a rational linear combination of nonempty products of the $H_i$. Applying the indicated specialization and multiplicativity under connected sum proves the theorem. Counts multiply because branched double covers of sums are connected sums and their fundamental groups are free products. The Alexander polynomial remains one.

This proof uses the full Laurent coefficients. The final signed identity lives in a linear span, so it supplies no individual unit, no upper bound for actual counts, and no statement about a polynomial identity conditioned on one *exact* count. Its use of connected sums is also essential to the conclusion as proved.
