# Does ordinary unity supply the missing bound by trace identities alone?

Here is an algebraic stress test for [the dichotomy](spectrum.md) and [the rank bound](rigidity.md). It is a system of matrices and Laurent polynomials. There is no asserted knot or three-manifold realizing it.

Write $Q_i=t^i+t^{-i}$, and put $P_1(X)=1$, $P_3(X)=X+1$, $P_5(X)=X^2+X-1$. Thus $P_j(Q_n)=[j]_{w^n}$ when $t=w^{-2}$. Define
$$
 a=(t^6-1)(t^5-1)(t-1)^2,\quad
 c_5=a,\quad c_3=-a(Q_1+Q_2+1),\quad c_1=a(Q_1Q_2+Q_1+Q_2+2).
$$
Use eigenvalues $1,c_1$ in block one, $c_3$ in block three, and $c_5$ in block five, all diagonal. Use zero elsewhere. At odd prime level $r=5$ the last block is omitted, which changes nothing since then $a=0$.

At cover degree $d$ take the $d$th powers, so lifting by any further $e$ gives exactly the data at $ed$. Use the trace functionals
$$
 F_{d,n}(t)=1+\sum_{j=1,3,5}P_j(Q_n)c_j^d,\qquad B_d=F_{d,1}.
$$
The unmarked values $B_d$ are integral Laurent polynomials for every $d$, with $B_d(1)=1$, and thus lie in the Habiro ring with integral Taylor coefficients. For each $d$, expansion in the first three monic Newton polynomials in $X$ with nodes $Q_i$ gives integral Laurent coefficients independent of the color. The diagonal obtained by setting $t=1$ in the coefficients and keeping $X$ independent is one.

At degree one,
$$
             F_{1,n}=1+a(Q_n-Q_1)(Q_n-Q_2).
$$
Hence $B_1=F_{1,2}=1$ identically, while $F_{1,3}\ne1$. For $e=p^s$ the coefficient Frobenius gives
$$
 F_{d,n}(t)^e\equiv F_{de,en}(t)\pmod p,
$$
because $P_j(Q_n)^e=P_j(Q_{en})$ in characteristic $p$. In particular for a level dividing $2e\pm1$, taking $d=1,n=2$ recovers $B_e\equiv1$ in the full cyclotomic quotient. These tests hold simultaneously at every depth and admissible prime level.

Yet the four eigenvalues give squared-modulus Hankel rank at most sixteen, while the absolute values at every prime $r\ge7$ diverge along factorial degrees, taking the maximum over embeddings. Indeed $a$ at a primitive $r$th root is nonzero and has absolute field norm $r^4$, since $1,5,6$ are prime to $r$. It cannot be a root of unity. The positive coefficients and integrality meet the hypotheses of the [nested sequence lemma](nested.md). In contrast the vacuum alone gives identical ordinary polynomial one with all tower values one.

So even integral Laurent dependence across levels, bounded recurrence rank, and the stated exact power and Frobenius compatibilities do not force bounded size in this model. The test does not implement the full cobordism axioms, relations with other fillings, or the geometry of a knot exterior.
