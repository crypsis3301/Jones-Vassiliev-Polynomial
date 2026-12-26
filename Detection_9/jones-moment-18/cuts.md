# Six pairs of twists suffice for a finite field witness

I work from [the target](target.md) and [Note 17, §§1–3, 19–20](../jones-moment-17/curvature17.tex). The questions concern ordinary Jones detection for every oriented classical knot in the three-sphere and whether the number of nontrivial oriented prime units can be finite and positive.

## Statement

Fix **any** marked two-string tangle $T$ with $E$-closure a knot $K$. For example, take a crossing in a diagram, remove its ball and incorporate its crossing into the marking of the complement. This works because a single crossing is a boundary half twist of a matching. Every knot admits such a presentation. Use $I$ for the vertical matching, $E$ for the top and bottom arcs, $S$ for a quarter turn and $U^j$ for a vertical two-braid of signed exponent $j$. Juxtaposition stacks vertically. Set
$$
B_j=S\big((S U^j)(S U^{1-j})\big).
$$
Every $T'=T B_{j_1}\cdots B_{j_6}$ still closes with $E$ to $K$ up to orientation. If $V_K\ne1$, there are integers $j_1,\dots,j_6$ such that **no rational closure of $T'$ has Jones polynomial one**. In fact
$$
Q_{T',E}=\frac{1-dH(T')}{1-d^2}
$$
has an inversion-invariant irreducible quadratic factor of multiplicity one after reduction modulo a prime. Such witnesses exist for every sufficiently large prime $p\equiv2\pmod3$, with at most $7p+1$ crossings added to the diagram of $T$. All pieces of this construction are visible in one diagram with two arcs as the closing tangle. An ambient isotopy carries the resulting cut back to the originally given knot.

Conversely, if $V_K=1$, Proposition 9 of Note 17 makes $Q_{T',E}$ a Laurent norm for every choice of the six integers. Thus even this restricted version of the simultaneous norm condition is equivalent to $V_K=1$. No assumption on the determinant or the geometry of $K$ enters the converse construction.

## The stacked tangles

The $E$-closure of $B_j$ is the $I$-closure of the inner stack. After rotating both boxes back, join their upper ends in pairs and their lower ends in pairs. Turning the second box by a half turn to run in series preserves its signed two-braid. This is the braid closure of $U^j U^{1-j}=U$, the unknot. This diagram also appears with exponents $2,-3$ in [Note 17's preliminary test](../jones-moment-17/free.md). Between vertically stacked factors, a horizontal disk separating them meets the two joining strands once each. Complete the disk outside the diagram to a sphere disjoint from the two closing arcs, one above and one below. It gives the connected sum of the two $E$-closures. This proves the topological assertion and excludes extraneous circles.

Use $z=A^{-2}$, $t=z^2$, $x=-t$, $d=-z-z^{-1}$, $y=x+x^{-1}$, $s=d^2=2-y$, $v=1-s$, and bar for inversion. For a tangle with reduced bracket $aI+bE$ write
$$
Y=a\bar a,\qquad Z=(a+db)\overline{(a+db)}.
$$
Both lie in $\mathbb Z[x^{\pm1}]$ by Note 17 §1, and both multiply under stacking by $E^2=dE$. The reflected pairing gives $dH=Z-vY$. Put $N=Z_T=V_K(t)V_K(t^{-1})$. Each $B_j$ has $Z=1$, so
$$
Q_{T',E}=\frac{1-N}{v}+Y_T\prod_{i=1}^6 Y_{B_{j_i}}. \tag{1}
$$
In particular $Y_T(1)=N(1)=V_K(-1)^2\ne0$ in the $x$ variable, by parity at $-1$ and $V_K(1)=1$. Also $N-1\ne0$ if $V_K\ne1$. Indeed a Laurent unit is a signed monomial, and the normalization $V_K(1)=1$, $V'_K(1)=0$ for knots forces it to be one. The derivative follows by differentiating the Jones skein relation at one at a knot crossing, where the smoothing has two components and value $-2$.

Ignoring common monomials of norm one, $U^j$ has coefficients $(1,(x^j-1)/d)$ because $1+dz=x$. Swapping the coefficients of the two factors, stacking and swapping once more gives
$$
a_{B_j}=\frac{x^j+x^{1-j}-y}{d}.
$$
In particular $Y_{B_j}(1)=1$ by the closure calculation at $d=0$. Put
$$
h_j=\frac{x^j+x^{1-j}}{1+x},\qquad
P(h)=\frac{(2+y)h^2-y(2+y)h+y^2}{2-y}.
$$
Then $h_j$ is fixed by inversion and $Y_{B_j}=P(h_j)$.

## Values at a primitive root

Choose a prime $p\equiv2\pmod3$, $p>5$, and an element $\xi$ of order $p+1$ in $\mathbb F_{p^2}^*$ such that $N(\xi)$, $(N-1)(\xi)$ and $Y_T(\xi)$ are nonzero. Such a choice works for every sufficiently large prime in this class. The three nonzero Laurent polynomials remain nonzero modulo all but finitely many primes. The number $\varphi(p+1)$ of primitive choices tends to infinity, for example by $\varphi(n)\ge\sqrt{n/2}$ from the prime power formula. Each polynomial excludes at most its exponent span. There are infinitely many primes in this class by considering $3M-1$ for $M$ divisible by any prescribed finite list of primes.

In the next calculation evaluate $x=\xi$. Frobenius is inversion on $\langle\xi\rangle$. In particular $y,h_j\in\mathbb F_p$, with $y\ne 0,\pm2,1$ since these values require order at most six. The set $D$ of all $h_j$ has size $(p+1)/2$. Indeed $w=\xi^j$ ranges over the cyclic group of order $p+1$, and $w+\xi/w$ identifies exactly the pairs $w,\xi/w$. The two entries differ since a generator of an even order group has no square root in that group. Moreover $D=-D$ by $w\mapsto-w$.

The discriminant of $P(h)$ is a nonzero square multiple of
$$
\frac{y-2}{y+2}=\left(\frac{\xi-1}{\xi+1}\right)^2
$$
over $\mathbb F_p$. This is a nonsquare since the two square roots are interchanged by Frobenius. Consequently
$$
\mathcal A=P(D)\subseteq G=\mathbb F_p^*,\qquad
1=P(1)\in\mathcal A,\qquad |\mathcal A|\ge(p+1)/4>|G|/4.
$$
The set $\mathcal A$ generates $G$. Its size excludes subgroup indices at least four, and $3\nmid p-1$. If $\mathcal A$ consisted of squares, $D$ would be exactly the set of inputs in $\mathbb F_p$ for which $P$ is a square. That set has at most $(p+1)/2$ elements. To see this, for $a\ne0$ the equation $u^2=r^2-a$ has $p-1$ pairs by factoring $(r-u)(r+u)=a$. Thus the sum of the quadratic characters of $r^2-a$ is $-1$, and after completing the square the sum for $P$ is $\pm1$. There are no zeros of $P$. Equality of the two sets would make $D$ invariant under $h\mapsto y-h$ as well as $h\mapsto-h$. Translation by $y\ne0$ is transitive on $\mathbb F_p$, a contradiction.

## A short product argument

Here is an elementary bound for products, written additively in this paragraph. Let $A$ contain zero and generate a finite abelian group $G$, with $|A|>|G|/4$. Then $|3A|>|G|/2$. If $A\ne G$, minimize $|X+A|-|X|=\kappa$ over nonempty sets $X$ with $X+A\ne G$, choosing a smallest minimizer $H$ and translating it to contain zero. The nonempty set $C=-(G\setminus(H+A))$ satisfies $(C+A)\cap(-H)=\varnothing$. Hence $|C+A|-|C|\le\kappa$, and minimality gives $|C|\ge|H|$, or $2|H|+\kappa\le |G|$. For $h\in H$, let $J=H\cap(H+h)$ and $L=H\cup(H+h)$. Then $J$ is nonempty and $|J+A|\ge|J|+\kappa$. Since
$$
|L+A|+|J+A|\le 2(|H|+\kappa),
$$
we have $|L+A|<|G|$. Both $J,L$ are admissible and $|J|+|L|=2|H|$, so both minimize the difference. Minimal size forces $J=H$. It follows that $H$ is a subgroup. Since $A$ generates, $H+A$ contains at least two cosets and $\kappa\ge |H+A|/2\ge |A|/2$. Unless $3A=G$, two applications of the minimum give $|3A|\ge |A|+2\kappa\ge2|A|>|G|/2$.

Return to multiplicative notation. Each $g\in G$ admits at least two ordered decompositions $g=uv$ with $u,v\in\mathcal A^3$, since $|\mathcal A^3\cap g(\mathcal A^3)^{-1}|\ge 2|\mathcal A^3|-|G|>0$ and the lower bound is even. There is at most one ordered pair arising solely from the critical input $h=y/2$ of $P$, namely $u=v=P(y/2)^3$. Thus $g$ is a product of six values $P(h_j)$ with at least one noncritical input.

## The simple root

Take $g=(N-1)/(vY_T)$ evaluated at $\xi$. By (1) the selected product gives $Q_{T',E}(\xi)=0$. Since $h_j=h_{1-j}$ and the value at $\xi$ depends only on $j\bmod p+1$, we may take $1\le j\le(p+1)/2$ in each factor. For one noncritical factor replace $j$ by $j-(p+1)$. This leaves the value unchanged, while the change of its $h$ derivative under $x\,d/dx$ at $\xi$ is
$$
-(p+1)\frac{\xi^j-\xi^{1-j}}{1+\xi}\ne0.
$$
The coefficient $p+1$ is nonzero modulo $p$. The dependence of $P$ on $y$ contributes the same derivative before and after the change. Since $P'(h_j)\ne0$, $Y_T(\xi)\ne0$ and every other factor is nonzero, the two derivatives of (1) differ. One choice gives a simple root. Its minimal polynomial in $x$ is $x^2-yx+1$, irreducible and reciprocal, and the substitution $x=-t$ preserves these properties. A Laurent norm has even multiplicity there. Every rational tangle has $H=d$, so Note 17 Proposition 9 excludes all rational unit fillings at once. Each ordinary pair has at most $p$ crossings, and the changed pair at most $2p+1$.

For an explicit choice rule, if $T$ is drawn with $c$ crossings, the condition $\varphi(p+1)>9c$ and nonvanishing of $Y_T(N-1)$ as a polynomial modulo $p$ suffice for $p\equiv2\pmod3$, $p>5$. Indeed $N(-1)=1$ in $x$. After removing the common phase, each smoothing term for $a$ or the $E$-closure is $z^j(-z-z^{-1})^\ell$ with $0\le j,\ell\le c$. Successive smoothings can create at most one new circle each, starting with a knot in the closure and no circles in the tangle. The exponent interval in $z$ is $[-c,2c]$, so taking a norm and passing to $x=-z^2$ gives span at most $3c$ for each of $Y_T,N,N-1$. These are symmetric and subtraction of one does not enlarge the interval. The coefficient absolute sums for the two norms are at most $16^c$ by the same expansion.

## All sufficiently large primes and a linear diagram bound

The same proof works for **every prime $p>9$** subject to the primitive root and nonvanishing tests. Only index three needs checking if $p\equiv1\pmod3$. Take a cubic character $\chi$ and the quadratic character $\eta$, both zero at zero. Completing the square gives $P(h)=b(r^2-a)$ for $a,b\ne0$ and a translate $r$ of $h$. Counting square roots shows
$$
\left|\sum_h\chi(P(h))\right|
=\left|\sum_u\chi(u)\eta(1-u)\right|=\sqrt p.
$$
Indeed $u=1-r^2/a$ has $1+\eta(a)\eta(1-u)$ preimages. In the squared modulus of the last sum, write the two inputs as $u,w\ne0,1$. The diagonal contributes $p-2$. Off the diagonal the ratios $u/w,(1-u)/(1-w)$ run bijectively through distinct pairs in $\mathbb F_p\setminus\{0,1\}$. Thus the off-diagonal contribution is $(-1)(-1)-(-1)=2$ by nontriviality of $\chi,\eta,\chi\eta$. The number of inputs with $P(h)$ a cube is at most $(p+2\sqrt p)/3<(p+1)/2$. This excludes index three.

In particular **$p=O(c)$ suffices** for a nonunit, with an absolute constant. Here are elementary details to avoid relying on a distribution theorem for primes. For large dyadic $X$, the primes $X/4<p\le X$ have total log weight $\gg X$. Indeed $\vartheta(X)=\sum_{p\le X}\log p\le2X\log2$ by summing dyadic bounds from the central binomial coefficient. Also $\vartheta(X)\ge X\log2-O(\sqrt X\log X)$, since $\binom{X}{X/2}\ge 2^X/(X+1)$ and each prime contributes at most $\log X$ to the logarithm by the factorial valuation formula, with multiplicity at most one above $\sqrt X$.

For a prime $r\le\sqrt X$, there are $O(X/(r\log X))$ such $p$ with $r\mid p+1$. To prove this set $L=(X+1)/r$, $D=\lfloor L^{1/5}\rfloor$ and index $d$ by squarefree numbers at most $D$ prime to $r$. Choose real weights $\lambda_d$ by
$$
\sum_{d:q\mid d}\frac{\lambda_d}{d}
=\frac{\mu(q)}{\varphi(q)B},
\qquad B=\sum_d\frac1{\varphi(d)}.
$$
Divisor inversion gives $\lambda_1=1$ and $|\lambda_d|\le d$. Also $B\ge\sum_{n\le D,r\nmid n}1/n\gg\log X$, since $1/\varphi(d)$ sums reciprocals over integers with radical $d$. Each $p=rm-1$ counted contributes one to
$$
\sum_{1\le m\le L}\left(\sum_{d\mid rm-1}\lambda_d\right)^2
\le L\sum_{d,e}\frac{\lambda_d\lambda_e}{[d,e]}+O(D^4)
=L/B+O(D^4).
$$
The inequality counts a single residue class modulo the least common multiple, and the equality uses $\gcd(d,e)=\sum_{q\mid d,e}\varphi(q)$. This proves the bound uniformly.

Now $\log((p+1)/\varphi(p+1))\le\sum_{r\mid p+1}1/(r-1)$ over primes $r$. Summing over the indicated $p$ gives $O(X/\log X)$ by the bound above and convergence of $\sum_{r\ge2}1/(r(r-1))$. Each $p$ has at most two larger prime divisors of $p+1$, contributing $O(X^{-1/2})$ together. Hence $\gg X/\log X$ primes have $\varphi(p+1)\gg X$ by discarding terms exceeding a sufficiently large constant. Their product exceeds $\exp(bX)$ for some absolute $b>0$. Pick a nonzero coefficient in each of $Y_T,N-1$. The product of these coefficients has absolute value at most $16^c(16^c+1)$. Taking $X$ dyadic between $Cc$ and $2Cc$ for sufficiently large absolute $C$ gives a prime avoiding that product with $\varphi(p+1)>9c$, as required.

## Checks

Take $T=S U^3$, the trefoil presentation, and use $B_4 B_5$ with four further $B_1$ factors of $Y=1$. Here $N=1+y^2+y^3-2y$ and $Y_T=(1+y)^2$. At $p=11$, $y=6$, the values of $(N,Y_T,P(h_4),P(h_5))$ are $(10,5,7,2)$. Their derivatives in $y$ are $(8,3,6,7)$, using $h_0=h_1=1$ and $h_{j+1}=y h_j-h_{j-1}$. Thus (1) vanishes with derivative $3$. As a separate check I multiplied the bracket pairs directly in $\mathbb F_{11}[z]/((z^4+6z^2+1)^2)$, using $(1,z)$ and $(1,z^{-1})$ for the two crossings and negating the exponents for the mirrored copy. For the stack through $B_5$ the result was $1-dH=2+5z^2+4z^4+4z^6=4(y-6)$ in that quotient. This also checks the sign change between $x$ and $t$.

I tested the finite group calculation for all 514 primitive traces $y$ for $11\le p\le257$, $p\equiv2\pmod3$. To repeat, iterate $(a,b)\mapsto(ya+b,-a)$ from $(0,1)$ modulo $p$ and keep traces with $y^2-4$ nonsquare and first return at $p+1$. Form $D$ by the recurrence above for $0\le j\le p$, and form $\mathcal A=P(D)$ and $\mathcal B=P(D\setminus\{y/2\})$. In every case $|D|=(p+1)/2$, $0\notin\mathcal A$, $|\mathcal A^3|>(p-1)/2$, and $\mathcal B\mathcal A^5=\mathbb F_p^*$.

## Scope

Note 17 used a single test on fixed unmarked pieces and one fifth-root obstruction modulo two. Here even six inserted pairs at any chosen $E$-closure detect every nonunit by varying the prime. These cuts have rational closing side. This proof gives no reason for a nontrivial knot to fail a test without already using $N\ne1$. In particular it supplies no strict object exclusion against the full frozen comparison, no new bound on minimum crossing number or reduced mod-two Khovanov rank, and no change to the count through a crossing bound. The diagram cost concerns describing a cut of the same knot. Detection and the possibility of finitely many positive prime exceptions remain unresolved.
