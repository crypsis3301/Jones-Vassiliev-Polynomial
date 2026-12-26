# Two boxes suffice with linear crossing cost

Candidate extension of [sparse.md](sparse.md). We use the sign and exponent adjustment of [cuts.md](cuts.md), and the irreducibility argument of [sparse.md](sparse.md) in positive characteristic. The population is tangles in balls, classified by the ordinary Jones polynomial of their chosen closure.

**Theorem.** There are absolute constants such that for $C\ge1$, on every two-string tangle diagram $T$ with at most $C$ crossings and $E$-closure a knot $K$, the following hold.

* If $V_K\ne1$, there are $\gg C$ different pairs $0\le m,n\le O(C)$ for which $Q_{m,n}$ fails the norm condition by a simple irreducible reciprocal quadratic factor in a prime field of characteristic $O(C)$. Each gives a presentation of $K$ with $O(C)$ crossings whose open tangle admits no rational unit filling. We count parameters, without requiring distinct unmarked open tangles.
* For each $C$ there is one list of $O(C\log(2C))$ such parameter pairs that works simultaneously for every such diagram, in the sense that a nonunit closure admits a witness from the list, and a unit passes all the tests. The list can be built without knowing the diagrams or their Jones polynomials.

## Choice of a prime and an angle

We give the proof for $C$ large. Increasing it to an absolute threshold handles smaller $C$. For a prime $p$ in $[20C,40C]$ let $U$ denote the cyclic norm-one group of order $p+1$ in $\mathbb F_{p^2}^\times$. We will use $\xi\in U$ of order $M$ with $h=(p+1)/M\le p^{1/8}$. All but $o(p)$ elements have this property. Indeed at most $(p+1)p^{-1/8}\tau(p+1)$ are missed, and $\tau(n)\ll n^{1/16}$ follows directly from the prime power formula, bounding $a+1\le \ell^{a/16}$ for primes $\ell\ge 2^{16}$, then using a fixed constant at each smaller prime.

For any $T$ under consideration with $V_K\ne1$, choose $p$ in this interval where $(N-1)R$ has nonzero reduction as a polynomial. This is possible by the prime number theorem since the product of the primes in the interval is $\exp((20+o(1))C)$, while its nonzero coefficients have absolute value at most $2\cdot256^C$ by the smoothing estimates at the end of [cuts.md](cuts.md). Each of $R,N-1$ has span at most $3C$. Thus we can choose a $\xi$ avoiding their zeros and also the bounded number of exceptional values below. The resulting $M$ is larger than six. In particular the denominators $s,v$ are nonzero at $x=\xi$.

## All nonzero targets are attained

In the formulas in [sparse.md](sparse.md) put $x=\xi$ and work over an algebraic closure of $\mathbb F_p$. Exclude from $U$ those boundedly many values where $g$ fails to have two different roots, a root is one of $\pm 2\sqrt x$, $g$ is critical there, or the two values there coincide. These are algebraic equalities of bounded degree, nonidentities as seen by substitution of $x=4$ over characteristic zero, so the exclusion bound is absolute for all sufficiently large primes. Since $p\nmid 2h$, the tower of quadratic extensions followed by a degree-$h$ extension in [sparse.md](sparse.md) works over this field without change. In particular for **every** $c\in\mathbb F_p^\times$,
$$
 G(Z^h)G(W^h)=c
$$
is absolutely irreducible in the two-dimensional torus. Its bidegree in the product of projective lines is $(4h,4h)$.

To count solutions on $U^2$, take $b\in\mathbb F_{p^2}^\times$ with $b^p=-b$ and use $Z=(u+b)/(u-b)$, $W=(w+b)/(w-b)$. This parametrizes $U$ bijectively over $\mathbb P^1(\mathbb F_p)$ in each coordinate. The new equation is over $\mathbb F_p$ since Frobenius on the coefficients sends $x,Z,W$ to their inverses and $G$ is unchanged under simultaneous inversion. The rational functions thus belong to $\mathbb F_p(u,w)$. Clear denominators in reduced form. A fractional linear change is an isomorphism of the product of projective lines, and this equation has no vertical or horizontal component. Consequently the affine polynomial is absolutely irreducible of total degree $d\le8h$. There are no finite rational points at poles of the two transformed functions because poles occur only over zero or infinity in $Z,W$.

The [Aubry–Perret bound, as given by Hou and Iezzi, (1.2)](https://aiezzi.it/documents/art4.pdf#page=1) gives at least
$$
 p+1-(d-1)(d-2)\sqrt p-d
$$
affine rational points after subtracting at most $d$ points at infinity. Require also $G'(Z^h)\ne0$. The derivative has at most four roots in the torus by the expression for $G$, and deleting these fibers costs at most $16h^2$ points. Thus there remain at least $p/2$ solutions for large $p$. Each value pair $(Z^h,W^h)$ has at most $h^2$ preimages and lies in $\langle\xi\rangle^2$. We obtain $\ge p/(2h^2)$ distinct residue pairs $(m,n)$ modulo $M$ giving $G(\xi^m)G(\xi^n)=c$ with first derivative in the first argument nonzero. Lifting through the $h^2$ shifts by multiples of $M$ gives at least $p/2$ pairs with $0\le m,n\le p$.

Take $c=-Bs^2/R$ at $\xi$. Here $c$ lies in $\mathbb F_p^\times$ by reciprocal symmetry. At each pair, $Q_{m,n}(\xi)=0$. Shifting $m$ by $p+1$ preserves this value but changes the value of its derivative under $x\,d/dx$ by
$$
 (p+1) R\,\xi^m G'(\xi^m)G(\xi^n)/s^2\ne0 .
$$
At least one choice gives a simple root, and these choices for different pairs cannot collide. Its minimal polynomial has degree two and is reciprocal up to the substitution $x=-t$. This proves the first assertion with ranges $0\le m\le2p+1$, $0\le n\le p$. The geometric constructions and the criterion in [sparse.md](sparse.md) apply.

## Uniform list

Use **quadruples** $(p,\xi,c,e)$ where $p,\xi$ satisfy the prime interval, order and nondegeneracy requirements independent of the tangle, $c\in\mathbb F_p^\times$ and $e\in\mathbb F_{p^2}$. Require $G(\xi^m)G(\xi^n)=c$, and require that $x\,d/dx$ applied to $G(x^m)G(x^n)$ at $\xi$ differs from $e$. The appropriate $e$ for our diagram is the logarithmic differential operator $x\,d/dx$ applied to $-Bs^2/R$ at $\xi$. Use the common square through $80C+1$ with the two ranges above for a given prime. Each quadruple has $\ge p/2$ good pairs by the shifting argument. The number of quadruples is polynomial in $C$. Greedily choosing a pair covering at least the average fraction of the remaining quadruples reduces their number to zero in $O(C\log(2C))$ steps. This proves the second assertion. For a threshold-free finite implementation use the increasing search at the end of the [audit](normreview.md).
