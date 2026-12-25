# Can the full Jones identity determine other colors?

**Status.** For an individual classical knot in $S^3$, I cannot deduce the unknot or finiteness of prime exceptions from $V=1$. The attempted Galois argument runs into a concrete obstruction. Two actual knots of determinant one have equal ordinary Jones polynomials, and their ratios in **every** color $n\ge3$ are multiplicatively independent as rational functions. Their common polynomial is nonconstant. The distinction between a formal quotient and an actual knot is essential here.

Write $J_n(K;t)$ for the zero-framed, reduced colored Jones polynomial in dimension $n$, with $J_1=1$ and $J_2=V$. Reversing the variable throughout leaves the assertions unchanged.

## Two knots and an exact computation

Let $L,R$ be the closures of the following four-strand braids, with signed generator indices in order from top to bottom.

~~~text
L    3  3  2  3  2 -1 -1  3 -2 -3 -3  2 -3 -2 -1 -2  3  3  2
R   -2  3  3 -2 -1  2 -1 -3 -3 -3  2  1  3
~~~

Both permutations are four-cycles. With $u=t+t^{-1}-2$ their polynomials are
$$
\begin{aligned}
 V_L=V_R=P&=t^{-6}-2t^{-5}+2t^{-4}-2t^{-3}+t^{-2}
                  +2t-2t^2+2t^3-t^4,\\
 \Delta_L&=1-8u^2-14u^3-7u^4-u^5,\qquad \Delta_R=1.
\end{aligned}
$$
At $t=-1$ both Alexander polynomials equal $1$. In particular even the presence of trivial Alexander polynomial cannot be recovered from the ordinary polynomial on determinant-one knots.

[The certificate](b_check.py) runs with `python3 -IB b_check.py` and uses integer arithmetic. At generator $i$ of sign $s$ it acts by $A^s I+A^{-s}e_i$ on planar pairings. Every internal circle contributes $-A^2-A^{-2}$ and the closure contributes the same factor to the number of circles minus one. Multiplication by $(-A^3)^{-w}$ for writhe $w$ and substitution $t=A^{-4}$ give $V$. For Alexander it uses the [unreduced Burau minor](https://katlas.math.toronto.edu/drorbn/AcademicPensieve/Projects/PP1/RevisionPAMSLeanPoly.pdf#page=8). The positive block on adjacent rows is $((1-t,t),(1,0))$ and a negative crossing uses its inverse. The minor of $I-B$ deleting the last row and column is normalized by symmetry and value one at $1$. This choice of deleted index differs from deleting the first by a Laurent unit, since each generator fixes the all-ones column and the row $(1,t,t^2,t^3)$. The adjugate of $I-B$ is proportional over the rational function field to their outer product when the rank is three, and is zero at lower rank.

## An obstruction simultaneously in all higher colors

Set $r_n=J_n(L;t)/J_n(R;t)$. Then $r_1=r_2=1$ and the family $(r_n)_{n\ge3}$ is multiplicatively independent in $\mathbb Q(t)^\times$.

Indeed let $b_j(n)=[h^j]\log r_n(e^h)$. By the [cyclotomic and loop expansions, §3](https://arxiv.org/pdf/math/0508100#page=9), the coefficient of order $j$ of each $J_n(e^h)$ is a polynomial in $n^2$ of degree at most $\lfloor j/2\rfloor$. The cyclotomic product of length $k$ starts at degree $2k$ and each factor depends on $n$ through $2\cosh(nh)$. The same bounds hold after taking logarithms since the constant term is one. Taking diagonal coefficients $[n^j h^j]$ and assembling them as coefficients of $x^j$ is multiplicative under this degree bound. It therefore commutes with formal logarithms. The Melvin–Morton–Rozansky diagonal gives
$$
 [n^{2k}] b_{2k}(n)=[x^{2k}]\big(-\log \Delta_L(e^x)\big)>0
 \qquad(k\ge2).
$$
For the inequality, $u(e^x)=2\cosh(x)-2$ has strictly positive coefficients in every positive even degree. Writing $\Delta_L=1-B$, the $8u^2$ in $B$ already contributes positively in all indicated degrees, and every other contribution in $\sum_{m\ge1}B^m/m$ is nonnegative.

Since $b_j(1)=b_j(2)=0$ and each $b_j$ is even, for $k\ge2$ we have
$$
 b_{2k}(n)=(n^2-1)(n^2-4)\,Q_{k-2}(n^2),
 \qquad \deg Q_{k-2}=k-2.
$$
A multiplicative relation on $d$ distinct colors $n_i\ge3$ would give a linear relation on the columns $(b_{2k}(n_i))_{k=2}^{d+1}$ by taking logarithms. Dividing out the nonzero column factors leaves a Vandermonde matrix in the distinct $n_i^2$ after an invertible triangular change of basis. This proves independence.

The first coefficient also settles the proposed Galois test. Since $b_j=0$ for $j<4$ and $Q_0=8$,
$$
 J_n(L;t)-J_n(R;t)
   =(t-1)^4 \big(8(n^2-1)(n^2-4)+(t-1)D_n(t)\big),
 \qquad D_n\in\mathbb Z[t^{\pm1}].
$$
For **every** prime $p\ge7$ and every $n\not\equiv\pm1,\pm2\pmod p$, the difference is nonzero at a primitive $p$th root. Otherwise the expression in parentheses would be divisible by $\Phi_p(t)$, forcing its value at one to be divisible by $p$. For the four excluded residue classes equality follows from the same cyclotomic expansion, whose terms depend on $n$ only through $t^n+t^{-n}$ and terminate automatically. Consequently the two colors and their reflections are exactly the entries forced to agree universally by equality of $V$ at each prime level. At $p=5$ they exhaust the labels $1,\ldots,p-1$. The Galois permutation of the modular gluing matrix does not give such a permutation of the knot state. Already the pair above agrees at all conjugates in color two and differs in every remaining label at every prime level $p\ge7$.

## What this rules out even at the value one

For any finite set $S$ of higher colors the powers of the formal connected-sum quotient $L/R$ have $V=1$ and are Zariski dense in their $S$ coordinates over $\mathbb Q(t)$. Indeed distinct monomials on $(r_n)_{n\in S}$ take distinct nonzero values by independence. A polynomial vanishing on all nonnegative powers of this vector has zero coefficients by the Vandermonde determinant in these values. The quotient is taken in the group completion of the connected-sum monoid using [multiplicativity of reduced colors, §4](https://nyjm.albany.edu/j/2021/27-26p.pdf).

A version for universal identities avoids assuming any theorem extends to formal quotients. Suppose for every actual determinant-one knot $K$ there is an identity
$$
 \sum_{\alpha\in E} C_\alpha(V_K)\prod_{n\in S} J_n(K;t)^{\alpha_n}=0
$$
with fixed distinct multi-indices in a finite set $E$. Coefficients take values in a field extending $\mathbb Q(t)$. Assume each sequence $C_\alpha(P^N)$ for $N\ge0$ satisfies a constant-coefficient linear recurrence valid from zero with nonzero trailing and leading coefficients. Then **every** $C_\alpha(1)=0$. This covers polynomial expressions in the entire Laurent polynomial $V_K(t)$, its nonzero integer power substitutions $V_K(t^a)$ and their derivatives, since substituting $P^N$ gives sums of polynomials in $N$ times nonzero bases to power $N$. In particular there is no nonzero polynomial over $\mathbb Q(t)$ in the variables $V,J_n$ for $n\in S$ vanishing on all determinant-one knots.

To see this, take $K=L^{\#j}\#R^{\#(N-j)}$ for $0\le j\le N$. For $N\ge |E|-1$, the equations for $0\le j<|E|$ have Vandermonde bases $\prod r_n^{\alpha_n}$ and unknowns $C_\alpha(P^N)\prod J_n(R;t)^{N\alpha_n}$. Thus $C_\alpha(P^N)=0$ for all large $N$. The recurrence propagates backward to zero. For ordinary polynomial coefficients in $V$ alone this even implies they are zero polynomials because $P^N$ are distinct.

**Limit of the argument.** The identity on an actual unit is conditional. It does not require a universal identity of the displayed kind. For example the indicator of $V=1$ on $P^N$ is supported at $N=0$ and fails the recurrence assumption. Nor can the formal division be implemented by adding a knot with polynomial $1/P$, since $P$ has positive Laurent span. All genuine connected sums used here with $N>0$ have nonconstant Jones polynomial. No nontrivial unit has been constructed and no prime candidate has been eliminated. A further argument would need to exploit the special value one on an actual knot, for example through restrictions on realizability invisible to these polynomial identities.

## Comparison

The [opening](b-opening.md) predates the archive comparison at [1cef0bf](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/1cef0bf04425265b9c0c4023190469d831350e9f). The archive's [ribbon calculation](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/1cef0bf04425265b9c0c4023190469d831350e9f/Detection_1/JVP_ribbon.tex) already tests color three on equal-Jones pairs and warns about specialization to one. [Trial 19](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/1cef0bf04425265b9c0c4023190469d831350e9f/Detection_6/jones-trial-19/quantum.md) gives a linear obstruction on signed sums for a cover invariant. [Trial 21](../jones-trial-21/RESULTS.md) includes an obstruction to replacing exact unity with finite precision. The present pair has exact equality of the full polynomials, and gives a simultaneous obstruction in all higher colors. The proofs here make no claim of literature priority.
