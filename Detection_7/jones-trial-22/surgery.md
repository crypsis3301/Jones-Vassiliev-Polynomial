# Keeping the phase and using every divisor

Let $K$ be any classical knot with $V_K=1$ and $d=p^a$ a positive power of a prime, $a\ge1$. Put $Y=Y_d(K)$. Let $r\ge5$ be **any** divisor of $2d-1$ or $2d+1$. Suppose $Y$ is $r$-congruent, possibly reversing orientation, to $n/(sr)$ surgery on a knot $C$ in $S^3$, in the conventions of [the cover proof](a.md), where $s\ne0$, $\gcd(n,sr)=1$, and $n\equiv\pm d\bmod r$. In particular $n$ is a unit modulo $r$.

Then
$$
 c(C)\ \ge\ \operatorname{span} V_C\ \ge\
 \begin{cases}
 r-3 & \text{if }r\text{ is prime},\\
 (r-3)/2 & \text{for any }r.
 \end{cases}
$$
In particular $r=2d+1$ gives a lower bound $d$ for every degree under consideration, and $2d-2$ if $2d+1$ is prime. In the prime case equality of the **span** with $r-3$ requires
$$
 V_C(t)\equiv \epsilon\,t^k(1+t^2+\cdots+t^{r-3})\pmod p,\qquad
 \epsilon\in\{1,-1\}.
$$
It also requires $1=\epsilon(r-1)/2$ in $\mathbb F_p$, so for $r=2d+1$ prime the bound improves further to $2d-1$.

## Prime modulus

Use the transfer and [Gilmer's surgery formula, Theorem 3.8](https://arxiv.org/pdf/math/0612282#page=15) as in [the cover proof](a.md). Mirror the surgery description if necessary. In the full cyclotomic reduction modulo $p$ we have $[2]V_C(t)$ equal to a phase, since the inverse of $n$ modulo $r$ is $\pm2$. The phase has order dividing $12r$ by the anomaly formula there and the surgery formula (the latter uses the cube of the former anomaly, and allows a sign). Here $[2]=w+w^{-1}=w(1+t)$ for $t=w^{-2}$. Thus
$$
             (1+t)V_C(t)=t^b\beta,\qquad \beta^{12}=1
$$
in the reduction, with $\beta$ the image of a twelfth root of unity in characteristic zero. Indeed $r$ is prime to 12. The left side and $t^b$ belong to $R=\mathbb F_p[t]/(\Phi_r)$, which injects into the larger reduction by the integral-ring argument of [the cover proof](a.md).

Every substitution $t\mapsto t^u$, $u$ a unit modulo $r$, extends in characteristic zero fixing the twelfth roots by the Chinese remainder theorem. Consequently $\beta$ in $R$ is fixed by all substitutions. It is a scalar because after scalar extension to an algebraic closure the group permutes the primitive roots transitively and $p\nmid r$. Complex conjugation takes it to its inverse, so that scalar is $\pm1$, including in characteristics two and three.

Write $k$ for the minimum exponent and $l$ for the span of $V_C$. If $l\le r-3$, reducing the exponents of $(1+t)V_C(t)$ modulo $r$ puts its entire support in the consecutive residues $k,\ldots,k+l+1$. The vector of $r$ coefficients is constant except for a single difference $\pm1$ at $b\bmod r$, since $\Phi_r=1+\cdots+t^{r-1}$. Its constant part cannot vanish. Otherwise the original polynomial modulo $p$ would be a monomial, impossible at $-1$. There can be at most one missing residue. Thus $l=r-3$ and every coefficient in the displayed interval is the same sign. Division by $1+t$ proves the claimed shape. Evaluation at one proves the extra restriction.

## All odd moduli

We give the torus calculation for composite levels as the cited version of Gilmer's Theorem 3.8 assumes the level prime. Only absolute squares are needed here.

At an odd level $m\ge5$, take $q$ primitive of order $m$, $A=-q^{(m-1)/2}$ and $t=A^{-4}$. Use coordinates (longitude, meridian), and generators
$$
 S=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
 T=\begin{pmatrix}1&0\\1&1\end{pmatrix}.
$$
In the signed solid-torus basis $b_i=(-1)^{i-1}e_{i-1}$, $1\le i\le(m-1)/2$, the matrices up to scalars of absolute value one are
$$
 m^{-1/2}(q^{ij}-q^{-ij})_{i,j},\qquad
 \operatorname{diag}(q^{-i^2/2})_i ,
$$
where $1/2$ in an exponent is the inverse of two modulo $m$. The odd-level inputs are [BHMV, Corollary 4.10](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/bhmv.pdf#page=27) for orthonormality and [BHMV §§5.8–5.9](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/bhmv.pdf#page=31) for the Hopf, twist and complementary-color identities. These are the genus-one formulas in [Gilmer §5.2](https://arxiv.org/pdf/math/0612282#page=21). To see why the formulas apply here, start with the odd-level even-color basis, indexed by the odd $i=1,3,\ldots,m-2$ in [Gilmer §8](https://arxiv.org/pdf/q-alg/9501004#page=28). The Hopf bracket of signed colors $i-1,j-1$ is $[ij]$ by the encircling recursion $e_{k+1}=e_1e_k-e_{k-1}$ and the eigenvalue in the cover proof. The twist scalar is $(-A)^{i^2-1}$. The complementary label $m-i$ changes the signed Hopf column by a minus sign, with the same twist. The Hopf matrix on representatives is invertible by finite Fourier orthogonality, so the signed vectors agree up to that sign. Equivalently one can keep the odd representatives throughout and use the complementary color for $2$. The normalization of the Hopf matrix has modulus $|q-q^{-1}|/\sqrt m$ by summing $[i]^2$ over representatives. These calculations use oddness and primitivity only. In particular both matrices are unitary in this basis.

Identify $b_i$ with $(\delta_i-\delta_{-i})/\sqrt2$ on $\mathbb Z/m$. The two matrices are the restrictions of the full Fourier transform with kernel $q^{xy}/\sqrt m$ and multiplication by $q^{-x^2/2}$. Both preserve parity. On the full space define
$$
 (W(a,b)f)(x)=q^{b(x-a/2)}f(x-a).
$$
Conjugation by the Fourier transform sends $(a,b)$ to $(-b,a)$, and conjugation by the multiplier sends it to $(a,b-a)$, by substitution. Hence any word for the matrix $g$ acts on these indices by $DgD$ with $D=\operatorname{diag}(1,-1)$. This calculation takes place before restricting to odd functions and needs no field structure on $\mathbb Z/m$.

If the new meridian is $(sm',n)$ in these coordinates with $m\mid m'$, the second column of $g$ modulo $m$ is $(0,n)$. In particular $W(0,1)$ conjugates to $W(0,n)$. These diagonal operators have simple spectra, so $\delta_i$ goes to a scalar multiple of $\delta_{n^{-1}i}$. Parity gives the same scalar on the negative label, and unitarity gives absolute value one. Thus when $n\equiv\pm1\bmod m$ the vacuum is fixed up to unit modulus. When $2n\equiv\pm1\bmod m$ it goes to $b_2$ up to unit modulus. Gluing proves invariance of the squared modulus under $m$-congruence and the surgery identity in squared modulus for every odd $m\ge5$. All scalars from changes in the framing convention also have absolute value one.

Take every divisor $m>1$ of $r$. Each $r$-move is an $m$-move and $2d\equiv\pm1\bmod m$. For $m\ge5$ compare the squared moduli as exact equalities of cyclotomic numbers **before** reducing modulo $p$. Transfer from [the cover proof](a.md) gives
$$
 Q(t)=(2+t+t^{-1})V_C(t)V_C(t^{-1})-1
       \equiv0\pmod{p,\Phi_m(t)}.
$$
For $m=3$ this follows directly from $V_C(t)=1$ at primitive cube roots. Indeed one may choose $A$ a primitive cube root, so the loop value is one and the bracket of a diagram with $c$ crossings is $(-1)^c$ before the writhe normalization. The factors $\Phi_m$ are pairwise coprime modulo $p$ since $p\nmid r$. Their product for $m>1$ dividing $r$ has degree $r-1$. As $Q(-1)=-1$, the reduced polynomial is nonzero. Its span is at most $2l+2$, proving the estimate.

## A bound for every degree

For $r=2d+1$ the span is in fact at least $d$ also for composite $r$. If $l=d-1$, the support of $Q$ lies in $[-d,d]$, so reduction modulo $p$ forces
$$
 Q(t)=\gamma\sum_{i=-d}^d t^i
$$
in characteristic $p$. Substituting $-1$ gives $\gamma=-(-1)^d$. At one, $3=\gamma(2d+1)$ is impossible for odd $p$ since $d$ is then odd. For $p=2$ we may assume $d\ge4$ as $d=2$ is covered by the prime bound. Put $t=1+x$. The coefficient of $x^2$ on the left is one because $2+t+t^{-1}=x^2+O(x^3)$ in characteristic two and $V_C(1)=1$. On the right it is $\sum_{i=1}^d i^2=0$ modulo two, since $4\mid d$. This rules out equality.

This is a necessary restriction on surgery descriptions. It does not assert the existence of such a description for an arbitrary cover.
