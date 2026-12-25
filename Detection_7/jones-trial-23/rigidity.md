# Rigidity from the sequence of quantum invariants of cyclic covers

[Opening before archive access](rigidity-opening.md) • [Target](CONJECTURE.md) • [Trial 22](../jones-trial-22/RESULTS.md) • [Frozen archive](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/1cef0bf04425265b9c0c4023190469d831350e9f/Detection_6)

**Status.** A conditional rigidity theorem for all classical knots. Detection and finiteness remain open. I use the whole degree sequence at each fixed level. No additional successful tangle replacement or second knot polynomial identity is assumed.

For an odd prime level $r\ge5$, write $B_d$ for the normalized quantum invariant of the cyclic branched cover $Y_d(K)$ in [Trial 22, formula (1)](../jones-trial-22/a.md). Use the embedding specified below. The squared modulus $T_d=B_d\overline{B_d}$ forgets the anomaly and orientation. Define
$$
 h_r(K)=\operatorname{rank}_{\mathbb C}(T_{1+i+j})_{i,j\ge0}.
$$
Equivalently this is the least order of a constant coefficient linear recurrence for the sequence starting in degree one. All these numbers use unmarked closed manifolds. Write $J_n(q)$ for the zero framed reduced colored Jones polynomial in dimension $n$, with $J_1=1$ and $J_2=V_K$.

* At a fixed prime level the whole sequence $T_d$ determines $|J_n(q)|^2$ for every $r\nmid n$ at the corresponding root. The same holds from any tail.
* If $h_r(K)$ stays bounded on any infinite set of prime levels, the Habiro expansion of $J_n$ terminates uniformly in $n$. In particular $\Delta_K=1$. Equivalently, if this expansion does not terminate, then $h_r(K)\to\infty$ through the primes.
* If $V_K=1$ and $h_r(K)\le4$ for infinitely many primes, **all** $J_n$ are identically one. Hence if there are only finitely many nontrivial prime units, every fixed nontrivial unit has $h_r(K)\ge5$ at all sufficiently large primes. The threshold may depend on $K$.

These are proposed proofs with the self-checks below. No priority claim is intended.

## 1. Recovering color information

Use $w=A^2=-e^{\pi i/r}$ and $q=A^{-4}=w^{-2}$ with $A$ primitive of order $2r$. The weights $[j]=(w^j-w^{-j})/(w-w^{-1})$ are strictly positive for odd $j=1,3,\ldots,r-2$. Denote by $\sigma_b$ the automorphism $w\mapsto w^b$ of $\mathbb Q(w)$ when $r\nmid b$. The cut operators $M_j$ of [Gilmer, §§7–8](https://arxiv.org/pdf/q-alg/9501004#page=27) give
$$
 B_d=\sum_j[j]\operatorname{tr}(M_j^d),\qquad
 J_b(q)=\sum_j\sigma_b([j])\operatorname{tr}(M_j).
 \tag{1}
$$
For the second identity initially take $1\le b<r$. The meridian insertion in [Trial 22](../jones-trial-22/a.md) acts by $-(w^j+w^{-j})$ for the ordinary strand. Color $b-1$ is the Chebyshev polynomial $S_{b-1}$ of the strand with $S_0=1$, $S_1=z$, $S_{k+1}=zS_k-S_{k-1}$. Hence its scalar is $(-1)^{b-1}[bj]/[j]$. The zero framed unknot value $(-1)^{b-1}[b]$ divides this expression in the normalization, giving the indicated coefficient after multiplication by $[j]$. The general $b$ follows by periodicity up to sign of the color index at the root, immediate from the Habiro formula in §2. The $p_1$ structure here is the one in Trial 22 with $B_1=1$.

Let $S$ be the set of distinct nonzero eigenvalues over all $M_j$, with algebraic multiplicities $m_{j,z}$, and put $W_z=\sum_jm_{j,z}[j]$. These weights are strictly positive real numbers in $\mathbb Q(w)$. Jordan blocks do not affect power traces. Thus
$$
 B_d=\sum_{z\in S}W_z z^d,\quad J_b(q)=\sum_{z\in S}\sigma_b(W_z)z,\quad
 T_d=\sum_{u\in S\overline S} C_u u^d,
 \qquad C_u=\sum_{z\bar y=u}W_zW_y>0.
$$
The product set notation means all pairwise products. Vandermonde factorization of the leading square Hankel matrix of size $|S\overline S|$ has nonzero determinant, since its middle diagonal entries are $uC_u$. Consequently
$$
 h_r(K)=|S\overline S|\ \ge\ |S|.
$$
The same factorization works for every shift. A finite exponential sum in distinct nonzero bases with nonzero weights is unique by Vandermonde independence on any tail. The pairs $(u,C_u)$ therefore determine
$$
 |J_b(q)|^2=\sum_{u}u\,\sigma_b(C_u).
$$
The automorphism only acts on the coefficients in this equation. It need not fix any of the bases.

An additional consequence of (1) uses the unsquared invariant in the proof. For any positive integers $a_i,c_j$ with each $a_i$ dividing every $c_j$ and $r$ greater than all these numbers,
$$
 \operatorname{rank}\big(J_{c_j/a_i}(q^{a_i})\big)_{i,j}\le |S|.
 \tag{2}
$$
Indeed the entry is $\sum_z\widetilde\sigma_{a_i}(z)\,\sigma_{c_j}(W_z)$ after extending $\sigma_{a_i}$ to the algebraic closure. No coherent choices between rows are required.

## 2. A bounded number of eigenvalues forces termination

Suppose $|S|\le R$ at infinitely many primes. For fixed $a_i,c_j$ as in (2), with $R+1$ rows and columns, the determinant vanishes **as a Laurent polynomial in $q$** since it vanishes at roots of unbounded order.

We use [Habiro's expansion](https://arxiv.org/pdf/math/0605314#page=21) in the [normalization checked in Trial 22](../jones-trial-22/b-review.md),
$$
 J_n(q)=\sum_{k\ge0}H_k(q)\prod_{j=1}^k(q^n+q^{-n}-q^j-q^{-j}),
 \qquad H_k\in\mathbb Z[q^{\pm1}].
 \tag{3}
$$
The sum stops before $k=n$ for each $n$. At the prime root it depends only on $\pm n\bmod r$ because the infinite sum is termwise equal and eventually zero. The coefficient of $h^m$ in $J_n(e^h)$ is an even polynomial of degree at most $m$ in $n$, as each factor starts at order two. The formal loop expansion of [Rozansky, stated as Theorem 3 of Garoufalidis–Lê](https://arxiv.org/pdf/math/0503641#page=3) is
$$
 J_n(e^h)=F(h,e^{nh}),\qquad F(h,x)=\sum_{k\ge0}R_k(x)h^k,\qquad
 R_k(x)=P_k(x)/\Delta_K(x)^{2k+1},\quad P_0=1
$$
with Laurent polynomials $P_k$ over $\mathbb Q$. Indeed substituting $h/n$ in place of $h$ gives a polynomial in $1/n$ in each coefficient, so the stated formal asymptotics determine every coefficient exactly. Each $R_k$ is regular at one and invariant under $x\mapsto x^{-1}$ by evenness in $n$.

The determinant just obtained gives $\det(F(a_i h,e^{c_jh}))=0$. Fix the $a_i$. Each coefficient is polynomial in the independent integers $c_j$ and vanishes for all positive multiples of their common required divisor $\operatorname{lcm}_i a_i$. It vanishes identically. Thus
$$
 \det(F(a_i h,e^{y_j}))=0
$$
as a joint formal power series in $h,y_1,\ldots,y_{R+1}$. Indeed a monomial $h^m y^\nu$ maps to $h^{m+|\nu|}c^\nu$, with no collision.

The $\mathbb Q$-span of all $R_k$ has dimension at most $R$. Otherwise choose the first $R+1$ independent indices $k_1<\cdots<k_{R+1}$ greedily in increasing order. Multilinear expansion of the determinant groups the terms for any increasing list $\ell$ as
$$
 h^{\sum\ell_i}\det(a_i^{\ell_j})\,\det(R_{\ell_i}(e^{y_j})).
$$
A nonzero term requires $\ell_i\ge k_i$ for every $i$. At the first possible power only the greedy list contributes. Taking $a_i=2^{i-1}$ makes its first determinant Vandermonde. The second is also nonzero, since independent formal series have a nonsingular finite coefficient minor, a coefficient of the determinant in the independent $y_j$. This contradicts vanishing.

Choose a nonzero polynomial $D(x)$ with $D(1)\ne0$ clearing the denominators of a basis of the span. Then $D(x)F(h,x)=\sum_{i=L}^U f_i(e^h)x^i$ with $f_i(e^h)\in\mathbb Q[[h]]$, since every coefficient belongs to a fixed finite span of Laurent polynomials. Substituting $x=q^n$, $q=e^h$, gives
$$
 D(q^n)J_n(q)=P(q,q^n),\qquad P(q,x)=\sum_{i=L}^U f_i(q)x^i.
$$
Take $n=1,\ldots,U-L+1$. The Vandermonde system in the distinct $q^i$ is invertible over $\mathbb Q(q)$ and shows $f_i\in\mathbb Q(q)$. The displayed equality now holds in $\mathbb Q(q)$ for every $n$ by injectivity of expansion at one.

Every nonzero root $\alpha$ of $D$ cancels. Indeed $P(q,\alpha)$ vanishes at all $q$ with $q^n=\alpha$ outside the finite coefficient pole set, as $n$ ranges over the positive integers. There are infinitely many such $q$, so $P(q,\alpha)=0$ identically. After division by $x-\alpha$ on both sides the same rational identity holds for all $n$, giving the full multiplicity by induction. A possible power of $x$ is a Laurent unit. Consequently $F(h,x)=G(e^h,x)$ with $G\in\mathbb Q(q)[x^{\pm1}]$ and
$$
 J_n(q)=G(q,q^n),\qquad G(q,x)=G(q,x^{-1}).
$$
The coefficients of $G$ are regular at $q=1$ because the leading polar term would remain nonzero after multiplication by $D(x)$. Hence $1/\Delta_K(x)=G(1,x)$ is Laurent polynomial, which forces the symmetric normalized $\Delta_K=1$. The polynomial $G$ in $x+x^{-1}$ expands in the monic Newton basis $\prod_{j=1}^k(x+x^{-1}-q^j-q^{-j})$. Uniqueness upon evaluation at $x=q^n$ for successive $n=1,2,\ldots$ identifies this finite expansion with (3), since the diagonal factor at $k=n-1$ is nonzero over $\mathbb Q(q)$. This proves termination.

The proof also gives finite certificates of rank lower bounds. For any choice of $a_i,c_j$ as above, if the determinant of size $m$ in (2) is a nonzero Laurent polynomial of span $s$, then $h_r\ge m$ for every prime $r>\max(s+1,a_i,c_j)$. Indeed a multiple of $\Phi_r$ would have span at least $r-1$. Whenever the Habiro expansion does not terminate, the determinant argument guarantees a nonzero choice for every $m$. In that case direct enumeration of the integer arrays and computation of the associated colored polynomials will eventually certify every desired fixed lower bound.

## 3. The ordinary identity excludes small ranks unless all colors are trivial

Assume now $V_K=1$ and $h_r\le4$ for infinitely many primes. Section 2 supplies $G$. If $|S|\le2$ infinitely often, the loop coefficients span at most two dimensions, containing $R_0=1$. Thus $F(h,x)=a(h)+b(h)g(x)$ for a single rational $g$ regular at one, or is independent of $x$. Since $J_1=J_2=1$,
$$
 b(h)\big(g(e^h)-g(e^{2h})\big)=0.
$$
A nonconstant series $g(e^h)$ has a first nonconstant term with different coefficient after doubling. Thus $F=1$.

Otherwise pass to primes with $|S|\ge3$. Three distinct absolute values give at least five different product magnitudes, since $a<b<c$ gives $a^2<ab<b^2<bc<c^2$. With just two magnitudes, one is repeated, giving at least two distinct products at that squared magnitude and at least two mixed products, as well as the other square. Thus all eigenvalues have the same modulus.

Write $S=zE$ with $1\in E$ on the unit circle. The quotient set $EE^{-1}$ contains $E$ and is closed under inversion. With at most four elements it is contained in $\{1,-1,v,v^{-1}\}$ for some nonreal $v$. As $E$ has at least three elements, either it contains $v,v^{-1}$, in which case $v^2$ belongs to this set, or it contains $-1$ and one of $v,v^{-1}$, in which case $-v$ belongs to it. The first option forces order three or four, the second forces order four. In particular every element of $E$ is a twelfth root of unity.

Extend $\sigma_2$ on $\mathbb Q(w)$ to fix all twelfth roots by the Chinese remainder theorem for $r>3$. Put $u=\sum_{e\in E} eW_{ze}$. Then
$$
 1=B_1=zu,\qquad 1=J_2(q)=z\sigma_2(u).
$$
Thus $\sigma_2(u)=u$, and $J_{2^m}(q)=z\sigma_2^m(u)=1$ for every $m\ge0$. Infinitely many levels give the polynomial identity $J_{2^m}=1$ for each fixed $m$. Since $G(q,x)-1$ has infinitely many roots $x=q^{2^m}$ in $\mathbb Q(q)$, it is zero. This completes the small rank argument.

If a nontrivial knot has $J_3=1$, the $(2,1)$ cables of all its connected powers give infinitely many prime ordinary units by the [cable argument of Trial 22](../jones-trial-22/colors.md). This proves the stated consequence under finite prime exceptions.

## 4. Checks and obstruction

The inverse reconstruction uses distinct nonzero bases throughout. A zero eigenvalue contributes nothing in positive degree. The unknot has $T_d=1$ and rank one. Positive weights in the chosen embedding ensure no bases disappear in squaring, even for complex eigenvalues. The loop proof uses the unsquared color matrix internally. A bound just on the rank of the squared color matrix would require a separate proof.

The small rank implication cannot be extended to an arbitrary finite rank by the last interpolation step alone. For example put $X=x+x^{-1}$, $Q_i=q^i+q^{-i}$ and take
$$
 G(q,x)=1+(q-1)(X-Q_1)(X-Q_2).
$$
It has an integral finite expansion (3), three-dimensional loop span (its coefficient polynomials in $X$ include $1$, $(X-2)^2$ and a nonzero multiple of $X-2$), $G(1,x)=1$, and the prescribed two evaluations. The third evaluation differs from one. This is a formal test, with no claim of knot realization or of realizing the full tower.

Conversely, equations (1) alone impose no upper bound on tower rank from $V=1$. Start with a single eigenvalue $1$ at $j=1$ and add any number of pairs $a,-a$ there for distinct positive integers $a>1$. The entire first trace stays unchanged, giving every color one. The positive even moments have arbitrarily many distinct bases. Even the prime-power Frobenius congruences of Trial 22 hold for these integral diagonal matrices. They need not be cut operators of a knot. Thus an upper bound would require genuine structure of those operators.

The [opening test](rigidity-opening.md) obstructs propagation from finite data about first homology. Its realization step uses the [realization of admissible Alexander polynomials](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/stoim1.pdf#page=3). Trial 22 supplies a stronger input than that test uses, allowing the tower proof above. I found no inference from the ordinary polynomial alone to a small value of $h_r$ on infinitely many levels. Even universal triviality of the colors would require a further unknot argument. In particular, the rank conclusions do not exclude any actual nontrivial unit as yet.
