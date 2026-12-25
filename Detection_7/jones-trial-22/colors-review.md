# Review of the third color and odd degree surgery bound

**Verdict.** I checked [colors.md](colors.md) and the final section of [surgery-review.md](surgery-review.md) (SHA-256 prefixes `82dc1d45` and `6b3c121d`) against [the trial baseline](STATE.json), revision `1cef0bf`. The local supplement matches the specified digest. The stated implications hold. Two additional estimates derived here are marked separately. Neither gives unknot detection or bounds the number $q$ of oriented nontrivial prime units in [the target](CONJECTURE.md).

## Transfer and equivalence of manifolds

For a prime $p\ge5$ exactly one of the consecutive integers $(3p\pm1)/2$ is odd. This $m$ is coprime to $3p$, so every divisor $r>1$ is odd and at least five. Write $w=A^2$, $t=w^{-2}$ as in [A](a.md). For odd $j=1,3,\ldots,r-2$, [Gilmer, Proposition 8.1 and Theorem 8.2](https://arxiv.org/pdf/q-alg/9501004#page=27) give the normalized invariant in the specified structure as $\sum_j[j]\operatorname{tr}(M_j^p)$, using full cut maps as in A. Nilpotent blocks have zero contribution. In degree one the surgery on the dual core exchanges meridian and longitude back, with the new core parallel to the original knot in its preferred framing. A meridian of the surgery curve with its parallel represents this framed core. The even surgery sum in Gilmer's proof is an equality of boundary states and thus permits the extra exterior meridian.

By [BHMV, §5.8](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/bhmv.pdf#page=31), inserting $e_2$ on that meridian acts by $(w^j+w^{-j})^2-1$. Multiplication by $[j]$ gives $[3j]$, and the zero-framed unknot has value $[3]$. Both $1-w^6$ and $1-w^2$ are units after inverting $r$, by the product over all nonidentity $r$th roots. Thus the coefficient of $\operatorname{tr}M_j$ for $J_3$ is
$$
\frac{w^{3j}-w^{-3j}}{w^3-w^{-3}}.
$$
Its $p$th power reduces to $[j]$ for either sign of $3p\bmod r$. Cyclic permutation of the length-$p$ words in the trace leaves only the constant words modulo $p$. This proves $B_p(H)\equiv J_3(H;t^p)$, with no assumption on $V_H$.

I checked the composite-level input in [surgery.md](surgery.md) as follows. The signed Hopf entries $[ij]$ from the above recursion and the twist eigenvalues from §5.8, with the [orthonormal basis of Corollary 4.10](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/bhmv.pdf#page=27), give the odd parts of the unitary Fourier and quadratic matrices up to phase. Indeed $\sum_i[i]^2=-r/(q_0-q_0^{-1})^2$ over representatives modulo sign, where $q_0=w^{-1}$. One may keep odd representatives throughout. On the full space conjugating the translation and multiplication operator $W(a,b)$ there by the two matrices sends $(a,b)$ to $(-b,a)$ and $(a,b-a)$ respectively by shifting the summation variable and differencing the squares. The action is therefore $DgD$ in those coordinates. For a move of type $r$, the second column reduces to $(0,\pm1)$, so the simple eigenspaces of $W(0,1)$ with opposite labels are fixed or exchanged. The operators commute with reflection, hence preserve the odd vacuum line up to a scalar of modulus one. Gluing proves invariance of the squared modulus. Orientation reversal also preserves it.

Every move of type $m$ works at every such $r$. Multiply by the conjugate before reducing, so no descent of a phase is required. Divisibility by $p$ descends to $\mathbb Z[t,1/r]$ because the quotient by $p$ of the element in question lies in $\mathbb Q(t)$ and is integral away from $r$. Since $p$ is prime to $r$, substitution by $t^p$ acts invertibly on the full cyclotomic quotient. Multiplying the pairwise coprime factors of $(X^m-1)/(X-1)$ in characteristic $p$ proves (1).

## Consequences and limits

For fixed $H$ a nonzero $N_H-1$ keeps its span modulo all sufficiently large primes, contradicting divisibility by a polynomial of growing degree. Thus $N_H=1$ in the recurrent case. The integral Laurent polynomial $J_3$ must then be a monomial. [Garoufalidis and Lê, (11)–(12)](https://arxiv.org/pdf/math/0508100#page=9) give $J_n(1)=1$ and $J_n'(1)=0$ since every nonconstant summand contains a factor vanishing twice. Hence $J_3=1$.

A connected sum composes the scalar maps on a cut simple color, giving multiplicativity of reduced colors. The winding-two cable of each power $H^{\#h}$ has annular skein in the span of $1,e_2$ by smoothing its single crossing. Its framing correction is fixed since the longitude has linking zero with the companion. The evaluations therefore coincide with those for the unknot companion when $J_3(H)=1$. The cable closes to an unknot on that companion, so cannot have a local knotted summand. For $H\ne U$ the [Trial 16 sphere argument](../../Detection_6/jones-trial-16/satellite.md) applies. Remove inessential intersections with the companion torus by innermost disk surgery and the empty cap on a decomposing sphere. Any essential intersections give a disk with at most one puncture, impossible by exterior incompressibility and wrapping two. A sphere left entirely inside gives a local summand. Thus the cables are prime. By [Schubert's two bridge formulas](https://www.math.ucdavis.edu/~jcs/pubs/satelliteknots.pdf#page=9) their bridge numbers are at least $2(1+h(b(H)-1))$, unbounded even after forgetting orientations.

If $0<q<\infty$, every prime unit thus has positive third-color span. Every factor of a unit is a unit by span additivity for $V$ and the same monomial argument. For sufficiently large $p$ all extremes of the finite prime list survive reduction, so the extremes survive in products of arbitrary length. If $s$ is the third-color span of a nontrivial unit with $k$ prime factors, $N_K-1$ then has extremes at $\pm s$ with $0<s\le kM$. This proves $2kM\ge m-1$ under the indicated congruence to $S^3$. A sequence with $k=o(p)$ precludes finite positive $q$ and its existence precludes $q=0$.

**Further estimate.** Color two forces the coefficient $H_{K,1}$ in (12) to vanish for a unit. Consequently $J_3(K;X)-1$, and hence $N_K-1$, is divisible by
$$
 C_{3,2}=X^{-6}(X^4-1)(X^2-1)(X^5-1)(X-1).
$$
For $p>5$ the common roots with $(X^m-1)/(X-1)$ are precisely the four primitive fifth roots if $5\mid m$, and none otherwise. The latter polynomial is squarefree. Taking the least common multiple gives
$$
 2kM\ge m-1+12-4\,\mathbf 1_{5\mid m}.
$$

For the comparison pair I reran `python3 -IB b_review.py`. Both traces and Alexander minors matched [the calculations](b-review.md). By the diagonal identity in [Garoufalidis and Lê, §3](https://arxiv.org/pdf/math/0508100#page=9), the coefficient difference $H_{L,2}(1)-H_{R,2}(1)$ is the coefficient of $u^2$ in $1/\Delta_L-1/\Delta_R$, namely $8$. Color two gives equal first coefficients, while $C_{3,2}$ starts with $40(X-1)^4$. This gives $320$ and, after multiplication by the reciprocal, $640$ at order four. Even the single factor $\Phi_m$ eventually has degree exceeding the span of this fixed nonzero norm difference since $\varphi(m)\ge\sqrt m$ for odd $m$ by prime factorization. Thus the third-color squared residues disagree at level $m$ for every sufficiently large prime, although all indicated ordinary residues agree by A. The common $V$ has span ten. The example supplies no implication for the special fiber of one, and no step forces the topological congruences for any hypothetical unit.

## Odd prime powers

Use the hypotheses of [the surgery bound](surgery.md) with $d=p^a$, $a\ge1$, $p$ odd and $r=2d+1$. Work modulo $p$. The verified divisibility $S\mid Q$, where $S=\sum_{j=-d}^d t^j$ and $Q=(2+t+t^{-1})V_C(t)V_C(t^{-1})-1$, gives a symmetric quotient. If $\ell=\operatorname{span}V_C\le d+1$, its extreme exponents lie in $[-2,2]$, so it is $R(y)$ of degree at most two in $y=t+t^{-1}$. If $\ell\le d$ the degree is at most one.

At $t=1,-1,i$ with $i^2=-1$, $S$ has values $1,-1,\sigma$ where $\sigma=\pm1$ by summing the geometric series. By [Jones, Theorems 14–16 and 19 and Definition 17](https://metaphor.ethz.ch/x/2019/fs/401-3574-61L/files/Jones_original_1985.pdf#page=5), $V_C(i)=\pm1$ and $V_C-1$ is divisible by $(t-1)^2\Phi_3$. Hence $R(2)=3$, $R(-2)=1$, $R(0)=\sigma$. Interpolation gives
$$
 R(y)=\sigma+y/2+(2-\sigma)y^2/4.
$$
For $p=3$, $V_C(1+x)=1+O(x^4)$, so $Q(1+x)$ has quadratic coefficient one. Since $y=2+x^2+O(x^3)$, $S(1)=1$ and $R(2)=0$, this requires $R'(2)=1$. But $R'(2)=5/2-\sigma$ cannot equal one modulo three. For $p\ne3$, $2-\sigma$ is nonzero, ruling out a linear quotient. This verifies $\ell\ge d+1$.

**Further estimate.** If $3\nmid r$ then $\ell\ge d+2$. The characteristic-three computation already excludes a quadratic quotient. Otherwise evaluate at a primitive cube root. There $V_C=1$, $Q=0$ and $S\ne0$ since $3\nmid r$. This requires $R(-1)=0$, contrary to $R(-1)=3\sigma/4$. When $3\mid r$ the same evaluation has $S=0$ and gives no such conclusion. All these bounds concern the specified surgery descriptions.

## Ordinary two-color comparison

The additional comparison requested during review also holds. Suppose $V_K=1$, $V_J$ has positive span $s$, $p$ avoids both extreme coefficients, and $d=p^a>s$. An ordinary $(2d+1)$-congruence of the two degree-$d$ covers, even allowing reversal, would force $V_J(t)V_J(t^{-1})-1$ to vanish modulo $(p,\Phi_r)$ at each divisor $r\ge5$ of $2d+1$. Indeed use the same torus and conjugation argument above with $e_1$ and the coefficient $[2j]/[2]$ of A, since $2d\equiv-1\bmod r$. The missing divisor $3$, when present, follows from Jones's Theorem 14. Since $p\nmid 2d+1$, the product $1+\cdots+t^{2d}$ divides the difference modulo $p$. Its extremes at $\pm s$ are both the product of the two surviving extreme coefficients, giving span $2s<2d$, a contradiction.
