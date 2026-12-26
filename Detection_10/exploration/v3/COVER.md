# Prescribing the linking pairing of the double branched cover

At every finite order there are two knots whose Jones expansions at $1$ agree and whose double branched covers have first homology $\mathbb Z/9$ and $\mathbb Z/3\oplus\mathbb Z/3$, respectively. The Jones polynomials of any such pair differ at $e^{\pi i/3}$. We will realize this example with the same Conway polynomial on both sides and extend it to arbitrarily many Alexander modules.

Write $H_K=H_1(\Sigma_2(K);\mathbb Z)$ for the first homology of the double cover of $S^3$ branched over a classical knot $K$. Its linking pairing $\lambda_K$ is a nonsingular symmetric bilinear form on $H_K$ with values in $\mathbb Q/\mathbb Z$. We use the normalization and notation of the [interpolation theorem](INTERPOLATION.md), so
$$
 D_K=\Delta_K(-1)=\nabla_K(2i)\equiv 1-4a_2(K)\pmod{16},
 \qquad a_2(K)=[z^2]\nabla_K(z).
$$
In particular $D_K$ is the unique choice of sign of $|H_K|$ that is $1$ modulo $4$.

## Which pairings occur at a prescribed order?

**Theorem.** Fix a knot $J$, an integer $N\ge 2$ and a nonsingular symmetric linking pairing $\lambda$ on a finite abelian group $G$ of odd order. Choose $D\in\{|G|,-|G|\}$ with $D\equiv1\pmod4$. There exists a knot $L$ with
$$
 (H_L,\lambda_L)\cong(G,\lambda),\qquad
 V_L\equiv V_J\pmod{(q-1)^{N+1}}
$$
if and only if
$$
 D\equiv D_J\pmod{2^{N+2}}.                                      \tag{1}
$$
When $D=D_J$, one can fix a single integral Alexander module for these realizations as $N$ varies.

Thus at any fixed order the restriction on the pairing concerns only the order of its group. The theorem also answers the question with just the group prescribed, since every finite abelian group admits a nonsingular symmetric pairing by taking an orthogonal sum of cyclic forms.

### Seifert matrices and the cover

Let $S$ be a Seifert matrix of $K$. Its integral Alexander module $M_K$ has presentation $tS-S^T$ up to transpose convention. The symmetric matrix $T=S+S^T$ presents $H_K$ and the linking pairing, represented on its cokernel by $x^TT^{-1}y\bmod\mathbb Z$. See [Jost–Lewark, §3, p. 9](https://arxiv.org/pdf/2601.16588#page=9). Reversing the convention for the orientation of the cover negates every pairing and can be accommodated by negating the prescribed forms in the construction. In particular
$$
 H_K\cong M_K/(t+1)M_K,\qquad |H_K|=|\det T|=|D_K|.
$$
We will use block sums of Seifert matrices. They multiply the Conway polynomials and take orthogonal sums of the linking pairings. An integral matrix with unimodular skew part is realized by a knot. Indeed, an integral symplectic basis puts the skew part in standard form, after which one uses [a disk with paired bands](INTERPOLATION.md#two-concrete-families).

### Realizing a pairing

First split $\lambda$ into cyclic forms. Distinct primary subgroups are orthogonal. In a nonzero $p$-primary part of exponent $p^e$, nonsingularity gives $x,y$ with $\lambda(x,y)$ of order $p^e$. One of $x,y,x+y$ has self-pairing of order $p^e$, since the polarization identity recovers $2\lambda(x,y)$ and $p$ is odd. Call this element $v$. For any $w$ one can subtract a multiple of $v$ to make $w$ orthogonal to $v$, as $\lambda(v,v)$ generates the subgroup of $\mathbb Q/\mathbb Z$ killed by $p^e$. Thus $\langle v\rangle$ splits off orthogonally. Repeat on the complement.

Consider a cyclic summand of order $m>1$ with generator of self-pairing $u/m\bmod\mathbb Z$. Choose an even representative $u$ relatively prime to $m$. We seek a tridiagonal matrix whose upper left inverse entry is $u/m$. This suggests writing
$$
 \frac m u=2a_1-\frac{1}{2a_2-\dfrac{1}{\ddots-\dfrac{1}{2a_{2g}}}}.
$$
For a current fraction $r/s$, take $2a$ to be the nearest even integer and pass to $s/(2as-r)$ unless $2as=r$. The numerator and denominator stay coprime and of opposite parity. There is no odd-integer tie, so $|2as-r|<|s|$. The algorithm terminates. It starts with odd numerator and ends with even numerator, and the parities exchange at each step. Hence the number of entries is even.

Let $S$ be upper bidiagonal with diagonal $a_1,\ldots,a_{2g}$ and superdiagonal $1$. The determinant of $S-S^T$ is $1$ by expansion in the first row and column. The matrix $T=S+S^T$ has diagonal $2a_j$ and both adjacent diagonals $1$. Let $d_j$ be the determinant of the trailing block starting at $j$. With $d_{2g+1}=1$ and $d_{2g+2}=0$,
$$
 d_j=2a_jd_{j+1}-d_{j+2}.
$$
Thus $d_1/d_2=m/u$ with coprime numerator and denominator. We have $|\det T|=m$ and $(T^{-1})_{11}=d_2/d_1=u/m$. The first basis vector therefore has order at least $m$ in the cokernel, so it generates and realizes the desired form. Taking the block sum gives a knot $K_0$ with pairing $\lambda$. Use the unknot if $G$ is trivial.

### Adjusting the coefficient at order two

Necessity of (1) follows from [interpolation](INTERPOLATION.md#the-interpolation-theorem) with $K=L$. For sufficiency, the knot just constructed has $D_{K_0}=D$. Since (1) gives equality modulo $16$,
$$
 b=\frac{a_2(J)-a_2(K_0)}4\in\mathbb Z .
$$
To correct this difference while keeping the pairing, use the [Seifert form](INTERPOLATION.md#two-concrete-families)
$$
 S(A,B)=\begin{pmatrix}A&I\\0&B\end{pmatrix},
 \quad
 A=\begin{pmatrix}-b&0\\0&1\end{pmatrix},
 \quad
 B=\begin{pmatrix}0&1\\1&4b\end{pmatrix}.
$$
Its Conway polynomial is $\det(I+z^2 AB)=1+4bz^2+bz^4$, whose value at $2i$ is $1$. The cover thus has trivial first homology. Appending this block gives a knot $K$ with $a_2(K)=a_2(J)$, $D_K=D$ and the prescribed pairing.

Apply the connected-sum construction in [interpolation](INTERPOLATION.md#the-interpolation-theorem) to $K$ and $J$. The correcting summand has trivial Alexander module, so its cover contributes the zero group. This gives $L$ and preserves the entire pairing. If $D=D_J$, the same $K$ works for every $N$, and each resulting $L_N$ has module $M_K$.

## A sixth root distinguishes full polynomials

Put $\zeta=e^{\pi i/3}$ and $r_3(G)=\dim_{\mathbb F_3}(G/3G)$. The [Lickorish–Millett evaluation, given in Jost–Lewark (1.2)](https://arxiv.org/pdf/2601.16588#page=1) says
$$
 V_K(\zeta)=\epsilon_K(i\sqrt3)^{r_3(H_K)},\qquad \epsilon_K\in\{1,-1\}.
$$
We use the fact that the sign depends only on the oriented linking pairing, as established by [Jost–Lewark, Theorem 1.1](https://arxiv.org/pdf/2601.16588#page=2). There is a direct way to compare the signs that avoids a choice of labels for the two square classes. Realize a cyclic summand of order $3^e$, $e\ge1$, and its orthogonal complement by separate knots, using the construction above. Take their connected sum. Mirror just the cyclic summand. This negates its linking pairing and conjugates its Jones value at $\zeta$. The cyclic summand has $3$-rank one, so its value is $\pm i\sqrt3$ and changes sign. Multiplicativity under connected sum gives the same sign change for the whole knot. Since the value is determined by the pairing, this comparison applies to all knots with those two forms.

**Fixed pairing.** If $3\mid D_J$, split the $3$-primary part of $\lambda_J$ as above and negate one cyclic summand. The new pairing on $H_J$ occurs with every finite Taylor expansion of $V_J$ by the theorem. Every knot with this pairing takes the value $-V_J(\zeta)$ at $\zeta$, ruling out $V_J$ itself. Here the group stays fixed and the pairing is essential to the sign argument.

**Fixed Alexander module.** If $9\mid D_J$, write $m=|D_J|$. The groups
$$
 \mathbb Z/m,\qquad \mathbb Z/3\oplus\mathbb Z/(m/3)
$$
have $3$-ranks $1$ and $2$. Choose one with rank different from $r_3(H_J)$ and put any nonsingular symmetric pairing on it. The theorem gives a fixed module $M$ in which every finite Taylor expansion of $V_J$ is attained. Every knot with this module has cover group $M/(t+1)M$, so even the absolute value at $\zeta$ excludes equality with $V_J$.

In each case $\forall N\,\exists L_N$ holds under the stated constraint and $\exists L\,\forall N$ fails. Indeed, a nonzero Laurent polynomial has finite order of vanishing at $1$.

## Arbitrarily many disjoint sets of Jones polynomials

For each $n\ge 2$ there are $n$ integral Alexander modules with the same Conway polynomial and identical sets of Taylor expansions at every finite order, whose sets of full Jones polynomials are pairwise disjoint.

Let $R_h$ be the reversal permutation matrix and $J_h$ the size-$h$ Jordan block with diagonal and superdiagonal $1$. In $S(A,B)$ take $A=R_h$ and $B=R_hJ_h$. Both are symmetric and $AB=J_h$. This block contributes $(1+z^2)^h$ to the Conway polynomial. To compute the group of the cover, eliminate the identity block in
$$
 S+S^T=\begin{pmatrix}2A&I\\I&2B\end{pmatrix}.
$$
Swapping the block rows and eliminating below the first identity gives the presentation $I-4AB=I-4J_h$. It has determinant $(-3)^h$ and nullity one modulo $3$, hence its cokernel is cyclic of order $3^h$.

For $1\le k\le n$, choose a partition $n=h_1+\cdots+h_k$ into positive integers and take the corresponding block sum. Each resulting module has Conway polynomial $(1+z^2)^n$, so $a_2=n$ and $D=(-3)^n$. The [interpolation theorem](INTERPOLATION.md#the-interpolation-theorem) applied in both directions gives identical sets of jets. The cover groups have $3$-ranks $k$, so the full polynomials have distinct absolute values $3^{k/2}$ at $\zeta$. The two partitions of $2$ give the groups in the opening example.

## The determinant-one boundary

When $|D_J|=1$, we have $D_J=1$, $H_J=0$ and only the zero pairing. The sixth-root evaluation is then $+1$. Indeed it is a sign. Since $\Phi_6(-1)=3$, reduction modulo $\zeta+1$ sends it to $V_J(-1)=1$ in $\mathbb F_3$. Thus these obstructions do not separate a knot of determinant one from the unknot. The [criterion for matching unity to all finite orders](INTERPOLATION.md#consequence-for-detection) leaves open whether one nontrivial knot has Jones polynomial identically $1$.
