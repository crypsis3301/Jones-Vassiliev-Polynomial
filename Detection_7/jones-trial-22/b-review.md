# Independent review of the colored Jones argument

**Verdict.** The obstruction in [B](b.md) holds. The same two knots separate the indicated colors at every odd prime-power order. They have common Jones polynomial of span ten. Neither gives an example with $V=1$, and neither question in [the target](CONJECTURE.md) is settled. The conditional consequence for actual knots below does not exclude any prime candidate.

I read the target, [baseline](STATE.json), B and its checker before reconstructing the argument. The reference revision is `1cef0bf04425265b9c0c4023190469d831350e9f` and the local supplement matched the recorded SHA-256. The reviewed B starts with SHA-256 `1dffdbb3b89fae72`. This checks the claims themselves, without assessing priority.

## Two computations of the pair

Both `python3 -IB b_check.py` and `python3 -IB b_review.py` passed from this directory. In the original Burau calculation the rank-three adjugate argument is valid. In fact the rank is three already at $t=1$ since the permutation is a four-cycle. The convention for reading the product also causes no ambiguity for principal minors. With $D=\operatorname{diag}(1,t,t^2,t^3)$ every generator satisfies $DM=M^TD$, including inverses. Reversing factor order gives a diagonal conjugate of the transpose. See [Bar-Natan and van der Veen, §4.2](https://katlas.math.toronto.edu/drorbn/AcademicPensieve/Projects/PP1/RevisionPAMSLeanPoly.pdf#page=8).

The [independent checker](b_review.py) reads the two words directly, without importing the proposed code. It traces the component through the four positions numbered from zero. Here $M$ is the Wirtinger minor described below.

| Word | Cycle | Writhe | $M$ |
|---|---|---:|---|
| $L$ | $(0,1,3,2)$ | $1$ | $t^9(1-8u^2-14u^3-7u^4-u^5)$ |
| $R$ | $(0,2,1,3)$ | $-1$ | $t^7$ |

I used one arc per underpass. The abelianized Fox derivative of the crossing relation $o^s i o^{-s} f^{-1}=1$ gives the row $t^s i+(1-t^s)o-f$ in the incoming, over and outgoing columns. Multiplying negative rows by $t$ and deleting the last row and column gives $M$ up to a Laurent unit. For $m$ crossings both the determinant and the asserted shifted polynomial have degree at most $m-1$. Exact agreement at $1,\ldots,m$ proves equality. Both normalized Alexander polynomials take the value one at $-1$.

For Jones I used a tensor trace on four two-dimensional spaces. Put $\delta=-A^2-A^{-2}$, $W=\operatorname{diag}(-A^2,-A^{-2})$, and let $e$ vanish on $00,11$ with block
$$
\begin{pmatrix}-A^2&1\\1&-A^{-2}\end{pmatrix}
$$
on $01,10$. These matrices obey $e_i^2=\delta e_i$ and $e_i e_{i\pm1} e_i=e_i$. The weighted trace is cyclic on their algebra since they commute with the total weight. The last-factor weighted partial traces of $I,e$ are $\delta I,I$ respectively. Thus this is the ordinary bracket closure with each circle weighted by $\delta$. For both words the exact trace of the product of $A^sI+A^{-s}e_i$, weighted by $W^{\otimes4}$, is $\delta(-A^3)^w P(A^{-4})$ with $P$ as in B. The different Alexander polynomials distinguish the knots.

## The diagonal and the colors

[Bar-Natan and Garoufalidis, §1.1](https://people.mpim-bonn.mpg.de/stavros/publications/printed/5papers.pdf#page=3) use the dimension $n$, zero framing, division by the quantum dimension and $t=e^h$. Their MMR theorem is the formal diagonal identity for this normalization. [Habiro, Theorem 6.4 and (7.1)–(7.2)](https://arxiv.org/pdf/math/0605314#page=21) give integral Laurent coefficients $H_{K,k}$ with normalized color $V_{n-1}/[n]$. In the notation of [Garoufalidis and Lê, (10)–(12)](https://arxiv.org/pdf/math/0508100#page=9) this reads
$$
J_n(K;t)=\sum_{k=0}^{n-1}H_{K,k}(t)C_{n,k}(t),\qquad
C_{n,k}=\prod_{j=1}^k(t^n+t^{-n}-t^j-t^{-j}).
$$
One can extend the sum by zero for each positive $n$. At order $h^d$ only $2k\le d$ contribute. The coefficient is even in $n$ and of degree at most $d$. The operation extracting the $n^d$ coefficient in each degree $d$ is multiplicative since achieving degree $d$ requires each factor to attain its own degree bound. It therefore respects formal logarithms of series starting at one. No analytic convergence or change of limits is required.

Write $b_d=[h^d]\log(J_n(L;e^h)/J_n(R;e^h))$. The diagonal of this logarithm is $-\log\Delta_L(e^x)$ by MMR. Every degree $2k\ge4$ has strictly positive coefficient by the contribution of $8(2\cosh x-2)^2$ alone, with all remaining terms nonnegative. Since $b_d$ vanishes at $n=1,2$, it is divisible as a polynomial in $z=n^2$ by $(z-1)(z-4)$. The first $d$ rows indexed by $2k=4,6,\ldots,2d+2$ after dividing by this factor have degrees $0,\ldots,d-1$ and nonzero leading coefficients. Evaluation on any $d$ distinct positive colors above two is invertible by interpolation. Taking logarithms consequently rules out every nonzero integral exponent vector in a multiplicative relation. This argument uses MMR for the two actual knots separately.

## A stronger order statement

For any two knots with equal $V$, the $H_0$ terms are one and the $H_1$ terms agree by evaluating at color two and cancelling the nonzero Laurent polynomial $C_{2,1}$. Thus for $n\ge3$ the difference is $C_{n,2}F_n$ with $F_n\in\mathbb Z[t^{\pm1}]$ and $F_n(1)=H_{L,2}(1)-H_{R,2}(1)$ for this pair. The diagonal applied to the Habiro formula gives
$$
\sum_{k\ge0}H_{K,k}(1)u^k=1/\Delta_K,\qquad u=2\cosh x-2,
$$
as each factor has that same diagonal. Consequently $F_n(1)=8$, also confirming the claimed fourth-order difference since $C_{n,2}(e^h)$ starts with $(n^2-1)(n^2-4)h^4$.

If $\zeta$ has order $m=p^a$ for an odd prime $p$ and $a\ge1$, vanishing of $F_n(\zeta)$ implies $p=\Phi_m(1)$ divides $8$ after clearing Laurent powers, an impossibility. The $j$th factor of $C_{n,2}$ vanishes exactly when $\zeta^n=\zeta^{\pm j}$. Including $n=1,2$ separately yields
$$
J_n(L;\zeta)=J_n(R;\zeta)\quad\Longleftrightarrow\quad
n\equiv \pm1,\pm2\pmod m
$$
for all positive $n$. This includes multiples of $m$ as polynomial evaluations outside the usual modular labels. The equal residues are forced for all equal-$V$ pairs. At prime orders $p\ge7$ the pair therefore disproves any universal propagation from equality at all conjugates in color two to a further label. No assertion about a particular gluing matrix is needed.

**Conditional consequence for actual units.** Apply the factorization with $K,U$ when $V_K=1$. Then $H_{K,1}=0$ and $\Delta_K=1+a_2u^2+O(u^3)$ by the diagonal identity. If $a_2\ne0$, the same equivalence holds with $K,U$ at all prime powers with $p\nmid a_2$, since now $F_n(1)=-a_2$. Nothing here proves $a_2\ne0$ or rules out any such knot.

## Identities and the special fiber

[Baker, Motegi and Takata, p. 692](https://nyjm.albany.edu/j/2021/27-26p.pdf#page=17) give the connected-sum law for normalized colors with their index $n-1$ equal to B's dimension $n$. All values are nonzero as rational functions by evaluation at one. Hence the formal quotient is defined. Distinct monomials on any finite set of its higher coordinates have distinct nonzero values by the independence proved above. The first $|E|$ nonnegative powers give an invertible Vandermonde system for any finite set $E$ of monomials. This proves the stated Zariski density over $\mathbb Q(t)$.

For the assertion on actual knots, the coefficient functions and support must be fixed for all knots. At fixed $N\ge |E|-1$, the connected sums with $j=0,\ldots,|E|-1$ copies of $L$ and $N-j$ copies of $R$ have determinant one and Jones polynomial $P^N$. The same invertible system forces all coefficients at $P^N$ to vanish, since the extra factors from $R$ are nonzero. A homogeneous constant-coefficient recurrence valid from zero with nonzero trailing coefficient then forces vanishing at $P^0$. Polynomial expressions in the specified substitutions and derivatives satisfy this hypothesis by repeated differentiation of nonzero bases raised to $N$. For polynomial coefficients in $V$ alone, infinitely many distinct $P^N$ force each polynomial to vanish identically.

The first unsupported inference toward the target would be applying this conclusion to an implication assumed only on $V=1$. Even a coefficient supported just at $N=0$ evades backward propagation. The actual sums above have span $10N$ and the formal quotient need not be realized by a knot. This completes the assigned review without a bound on the number of oriented prime units.
