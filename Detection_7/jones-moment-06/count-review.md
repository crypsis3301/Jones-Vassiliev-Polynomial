# Counting connected sums from one pair of prime tails

## Conditional statement and inputs

Start with two distinct Jones-unit indices on one nonnugatory antiparallel strip. Use the first proposition of [Detection 4, Prime families](../../Detection_4/02b-primefamilies.tex), at sibling revision `1cef0bf04425265b9c0c4023190469d831350e9f`, as an input. It supplies a fixed factor $J$ and residual units $K_n=J\# Q_n$ with all $Q_n$ for $|n|\ge n_0\ge1$ nontrivial primes, pairwise distinct even unoriented across both tails. The residual strip is nonnugatory by the same proposition's proof. Its wrapping number is two since algebraic intersection zero precludes one and nonnugatoriness precludes zero.

Fix the given orientation of each $Q_n$ and allow arbitrary finite multisets of these primes, including the empty one. Oriented prime decomposition identifies multisets with distinct connected sums. Forgetting orientation still distinguishes these multisets, since reversing the sum preserves the multiset of underlying unoriented primes. We do not add new generators by reversal or mirroring. Jones multiplicativity keeps every sum a unit.

Use the growth and twist theorems of [unrolling.tex](unrolling.tex) (reviewed snapshot SHA-256 `625e4847516767d23ef61e24fca4cf8e59c5d5b02e761baf8bff091593c18890`) as inputs. Here $h$ is the reduced mod-two Khovanov rank, $W$ is half the quantum span and $\nu$ is the growth coefficient for the two-component smoothing of the **residual** strip. Then
$$
2|n|+1-W(Q_0)\le W(Q_n)\le c(Q_n)\le 2|n|+O(1),
\qquad h(Q_n)=2\nu |n|+O(1).
$$
The last crossing bound uses one fixed exterior diagram. The reduced tensor product at the joining point and the field Künneth formula make $W$ additive and $h$ multiplicative. In particular the two extreme degrees of a tensor product are the sums of the corresponding extremes.

Write $A_c(X)$ and $A_h(X)$ for the counts in this monoid with respective bounds $c\le X$ and $h\le X$. With natural logarithms, as $X\to\infty$,
$$
\log A_c(X)=\pi\sqrt{2X/3}+O(\log X).
$$
If $\nu=0$, infinitely many primes already have the same fixed rank $h(Q_0)$ by the growth theorem. For $\nu>0$ put $\lambda=1/\nu$. Then
$$
A_h(X)\sim
\frac{e^{G(1)}\lambda^{1/4}}{2\sqrt{\pi}}\,
X(\log X)^{-3/4}\exp(2\sqrt{\lambda\log X}),
$$
where $G(1)$ is specified below. The constants are for a fixed choice of tails. These conclusions do not supply a strip satisfying the hypotheses, or upper bounds on counts outside the generated monoid.

## Crossing count

Enumerate primes $P_j$ alternately at $n=n_0,-n_0,n_0+1,-(n_0+1),\ldots$ so $2|n|=j+O(1)$. No sorting is needed. For some integer $B\ge1$,
$$
j-B\le W(P_j)\le c(P_j)\le j+B .
$$
Also $W(P_j)\ge1$ for every generator. Indeed a single quantum degree would force rank one by the filtered deformation in the proof of the rigidity corollary in [unrolling.tex](unrolling.tex), and rank one detects the unknot as used in its last section. Equivalently, one can choose $n_0$ sufficiently large to ensure positive width directly.

Let $P(X)$ count ordinary partitions of integers through $\lfloor X\rfloor$, including zero. A partition into parts $j+B$ maps injectively to a sum of crossing number at most $X$ by subadditivity. Removing parts $1,\ldots,B$ from all ordinary partitions loses a factor at most $(1+\lfloor X\rfloor)^B$ in count. Conversely, if a sum has crossing number at most $X$, its total width is at most $X$. The multiplicities with $j\le B$ have at most $(1+\lfloor X\rfloor)^B$ choices, and the rest give a partition into parts $j-B$ through $X$. Hence
$$
(1+\lfloor X\rfloor)^{-B}P(X)
\le A_c(X)\le (1+\lfloor X\rfloor)^B P(X).
$$
The stated error follows from the classical Hardy–Ramanujan formula
$p(m)\sim e^{\pi\sqrt{2m/3}}/(4\sqrt3\,m)$ and
$p(\lfloor X\rfloor)\le P(X)\le(1+\lfloor X\rfloor)p(\lfloor X\rfloor)$.

## Rank product

For $\nu>0$, set $h_j=h(P_j)=\nu j+O(1)$. All $h_j\ge2$ by unknot detection. Equal numerical ranks retain their separate prime labels. Thus
$$
N(y)=\#\{j:h_j\le y\}=\lambda y+E(y),\qquad E(y)=O(1)\quad(y\ge1).
$$
For $\sigma=\Re s>1$ the absolutely convergent product
$$
D(s)=\prod_j(1-h_j^{-s})^{-1}
=\sum_{\mathbf m}\left(\prod_j h_j^{m_j}\right)^{-s}
$$
counts finite multiplicity vectors. Summation by parts gives
$$
\log D(s)=\frac{\lambda}{s-1}+G(s),\qquad
G(s)=\lambda+s\int_1^\infty E(y)y^{-s-1}\,dy+
\sum_j\sum_{m\ge2}\frac{h_j^{-ms}}m .
$$
Here the logarithm is the convergent power series logarithm, and $G$ is holomorphic for $\Re s>1/2$. The integral converges locally uniformly there, and on $\sigma\ge\sigma_0>1/2$ the last sum is majorized by a constant times $\sum_j h_j^{-2\sigma_0}$. In particular $G(1)$ is finite and real.

There is an explicit constant for affine tails. Summation by parts gives
$$
\sum_{h_j\le T} h_j^{-1}-\lambda\log T
=\lambda+E(T)/T+\int_1^T E(y)y^{-2}\,dy,
\qquad
e^{G(1)}=\lim_{T\to\infty}T^{-\lambda}
\prod_{h_j\le T}\frac{h_j}{h_j-1},
$$
where the second identity adds the absolutely convergent higher powers. If both tails are affine from $n_0$ on, put $a_\pm=h(Q_{\pm n_0})$ and $b=2\nu$. Then
$$
e^{G(1)}=b^{-2/b}\prod_{\eta\in\{+,-\}}
\frac{\Gamma((a_\eta-1)/b)}{\Gamma(a_\eta/b)} .
$$
Indeed each progression $a+bk$ contributes, for its first $m=T/b+O(1)$ terms,
$$
\prod_{k=0}^{m-1}\frac{a+bk}{a+bk-1}
=\frac{\Gamma((a-1)/b)}{\Gamma(a/b)}
\frac{\Gamma(m+a/b)}{\Gamma(m+(a-1)/b)}
\sim\frac{\Gamma((a-1)/b)}{\Gamma(a/b)}(T/b)^{1/b}.
$$
Here $2/b=\lambda$. Earlier generators, if retained, simply contribute their individual factors $h_j/(h_j-1)$ when the formula is applied starting farther out.

For $1<\sigma\le2$ and $|t|=|\Im s|\ge\epsilon>0$ put $T=2+|t|$. The contribution of $h_j\le T$ to $\sum_j h_j^{-s}$ has modulus $O(\log T)$. The remaining sum equals
$$
\frac{\lambda T^{1-s}}{s-1}-E(T)T^{-s}
+s\int_T^\infty E(y)y^{-s-1}\,dy=O_\epsilon(1).
$$
The error integral costs $O(|s|T^{-\sigma}/\sigma)$. This proves a uniform polynomial bound $|D(s)|\ll_\epsilon T^{C}$ off the central interval, since the terms with $m\ge2$ are bounded.

## Exact rank asymptotic

Write $L=\log X$ and $M(L)=A_h(e^L)$. Fix $\delta>0$ and let $\phi$ be a nonnegative smooth function of integral one supported on $[-\delta,\delta]$. Define
$$
M_\delta(L)=\int\phi(v)M(L-v)\,dv,\qquad
\Phi(s)=\int\phi(v)e^{-sv}\,dv .
$$
For $\sigma>1$ the bilateral Laplace transform of $M$ is $D(s)/s$ by integrating each step from its log rank to infinity. Fourier inversion for $e^{-\sigma L}M_\delta(L)$ therefore gives
$$
M_\delta(L)=\frac1{2\pi}\int_{\mathbb R} e^{sL}D(s)\frac{\Phi(s)}{s}\,dt,\qquad s=\sigma+it.
$$
The weighted convolution is integrable and continuous, and its transform is integrable since $\Phi$ decays faster than any power uniformly for $1\le\sigma\le2$ by integration by parts.

Set $r=\sqrt{\lambda/L}$ and $\sigma=1+r$. After extracting $e^{L+2\lambda/r}$, the remaining exponential from $e^{sL+\lambda/(s-1)}$ is
$$
\exp\left(-\frac{\lambda t^2}{r^2(r+it)}\right),
\qquad\text{of modulus}\qquad
\exp\left(-\frac{\lambda t^2}{r(r^2+t^2)}\right).
$$
For $|t|\le r$ use $t=r^{3/2}u/\sqrt\lambda$. The exponential tends pointwise to $e^{-u^2}$ and is dominated by $e^{-u^2/2}$. The remaining factor $e^{G(s)}\Phi(s)/s$ is bounded there and tends to $e^{G(1)}\Phi(1)$. Dominated convergence yields the central contribution
$$
e^{L+2\lambda/r}\frac{r^{3/2}}{2\sqrt{\pi\lambda}}\,
e^{G(1)}\Phi(1)(1+o(1)).
$$
For $r\le|t|\le\epsilon$ with fixed small $\epsilon$, the normalized modulus above is at most $e^{-\lambda/(2r)}$, and the remaining factor stays bounded. For $|t|\ge\epsilon$ the polynomial estimate and rapid decay give an unnormalized contribution $O_{\epsilon,\phi}(e^{L+\lambda/r})$. Both are negligible.

Since $r^{3/2}/\sqrt\lambda=\lambda^{1/4}L^{-3/4}$, the result for $M_\delta(L)$ has the claimed main term times $\Phi(1)$. Monotonicity gives
$$
M_\delta(L-\delta)\le M(L)\le M_\delta(L+\delta).
$$
The main term shifts by a factor tending to $e^{\pm\delta}$ and $e^{-\delta}\le\Phi(1)\le e^\delta$. First send $L\to\infty$ with $\delta$ fixed, then $\delta\downarrow0$. This proves the unsmoothed equivalent at all real budgets.

## Elementary check on the logarithmic rank law

The real-axis bound $M(L)\le e^{(1+r)L}D(1+r)$ gives $\log M(L)\le L+2\sqrt{\lambda L}+O(1)$. For a direct lower bound choose $B'\ge0$ with $h_j\le\nu j+B'$ and $C=\nu+B'$. For $x_i\ge C$ round to $j_i=\lfloor(x_i-B')/\nu\rfloor$. Then $h_{j_i}\le x_i$, and each ordered tuple has preimage volume at most $\nu^k$. At most $k!$ ordered tuples give the same multiset. With $k=\lfloor\sqrt{\lambda L}\rfloor$ and $Y=L-k\log C$,
$$
M(L)\ge\frac{\lambda^k}{k!}
\int_{\substack{x_i\ge C\\ \prod x_i\le e^L}}d^k x
=\frac{\lambda^k C^k}{k!(k-1)!}\int_0^Y e^u u^{k-1}\,du
\ge\frac{\lambda^k e^{L-1}(Y-1)^{k-1}}{k!(k-1)!}.
$$
The equality integrates over the sum of $\log(x_i/C)$, and the final inequality uses its last unit interval for large $L$. Since $(k-1)\log((Y-1)/L)=O(k^2/L)=O(1)$, Stirling's formula gives a log lower bound $L+2\sqrt{\lambda L}-O(\log L)$. This independently checks the first two terms without complex inversion.

## Number of factors under a rank bound

Continue to assume $\nu>0$. Under the uniform distribution on the generated sums of rank at most $X$, let $\Omega=\sum_j m_j$ count prime factors with multiplicity. Put $M=\sqrt{\lambda\log X}$ and $\tau=\sqrt{M/2}$. Then
$$
\frac{\Omega-M}{\tau}\ \Longrightarrow\ \mathcal N(0,1).
$$

To prove uniformity in the generating variable, fix $I=[3/4,5/4]$ and weight each sum by $u^\Omega$ for $u\in I$. Denote the weighted count by $A_h(X,u)$. For $\Re s>1$,
$$
D(s,u)=\prod_j(1-u h_j^{-s})^{-1}
=\exp\left(\frac{u\lambda}{s-1}+G(s,u)\right),
$$
$$
G(s,u)=u\left(\lambda+s\int_1^\infty E(y)y^{-s-1}\,dy\right)
+\sum_j\sum_{m\ge2}\frac{u^m h_j^{-ms}}m .
$$
The higher powers converge locally uniformly for $\Re s>1/2$, uniformly in $u\in I$, since $(5/4)/\sqrt2<1$. This gives joint continuity near $\{1\}\times I$ and a uniform bound on the higher powers for $\Re s\ge1$. The previous partial summation estimate for the first power is multiplied by $u$, so the polynomial bound off the central interval is uniform as well.

Repeat the inversion with $\lambda$ in the saddle calculation replaced by $u\lambda$ and $r=\sqrt{u\lambda/L}$. The central Gaussian majorant is unchanged and the rescaled integrand converges uniformly in $u$ on every bounded integration interval. Both complementary intervals are exponentially small relative to the main term uniformly, since $u\lambda/r\ge\sqrt{3\lambda L/4}$. Nonnegative weights preserve monotonicity, and for fixed $\delta$ the two shifted main-term ratios tend uniformly to $e^{\pm\delta}$. Hence, uniformly for $u\in I$,
$$
A_h(X,u)\sim\frac{e^{G(1,u)}(u\lambda)^{1/4}}{2\sqrt\pi}\,
X(\log X)^{-3/4}\exp\left(2\sqrt{u\lambda\log X}\right).
$$

Fix real $t$ and take $u=e^{t/\tau}$, eventually in $I$. Taking the log of the weighted-to-unweighted ratio and centering gives
$$
\log\mathbb E\exp\left(t\frac{\Omega-M}{\tau}\right)
=G(1,u)-G(1,1)+\tfrac14\log u+
2M(e^{t/(2\tau)}-1)-\frac{tM}{\tau}+o(1)
=\frac{t^2}{2}+o(1).
$$
Indeed the quadratic term is $Mt^2/(4\tau^2)$ and the Taylor remainder is $O_t(M/\tau^3)$. Convergence of moment generating functions gives the stated limit. Bounded exponential moments at both signs also give moment convergence, so the mean is $M+o(\tau)$ and the variance is asymptotic to $M/2$.

## Determinant congruence for the growth coefficient

For **every two-component link** $L$, the matching and Euler-column formulas of [unrolling.tex](unrolling.tex) imply
$$
\nu(L)\equiv\det(L)\pmod4 .
$$
Cut out one short arc on each component together with a thin connecting tube disjoint from the rest. Choose coordinates making the removed trivial pair the horizontal filling. The exterior $T$ has horizontal matching since the two arcs belong to different components. With $v_\gamma=(q_\gamma,p_\gamma)$, every rational component has $p_\gamma$ even by matching, and every special component has $\ell_\gamma$ even by classification. Thus each integer $\ell_\gamma p_\gamma$ is even and
$$
\nu(L)=\sum_\gamma\ell_\gamma|p_\gamma| .
$$
Use the horizontal Bar-Natan filling arc as source, with column $(1,0)^t$ up to a signed monomial. At $z=\mathrm i$, $H$ exchanges the two coordinates and $z^{-1}/(1-z^{-2})=-\mathrm i/2$. Applying the Euler formula to
$E_\gamma(\mathrm i)=2\ell_\gamma\epsilon_\gamma(q_\gamma,\mathrm i p_\gamma)^t$
gives
$$
\alpha\det(L)=\sum_\gamma\epsilon_\gamma\ell_\gamma p_\gamma,\qquad
\alpha^4=\epsilon_\gamma^4=1 .
$$
Here the filling arc contributes no extra two-dimensional factor. The reduced Euler evaluation at $\mathrm i$ has modulus $|V_L(-1)|=\det(L)$, and its phase for nonzero evaluation is a fourth root of unity since the quantum degrees have a common parity. Overall shifts can be absorbed in $\alpha$. When the determinant vanishes, take $\alpha=1$.

The identity makes $\det(L)$ even. Divide in $\mathbb Z[\mathrm i]$ by two and then reduce modulo $(1+\mathrm i)$. The quotient is $\mathbb F_2$ and all four unit phases reduce to one. It follows that $\det(L)/2\equiv\nu(L)/2\pmod2$, as required.

For the residual unit family, adjacent knots $Q_n,Q_{n+1}$ are both units. Switching a crossing in the extra full turn cancels the pair, while its oriented smoothing on antiparallel strands gives the horizontal filling $L$ up to curls. The Jones skein relation at $t=-1$ has left side $-V_{Q_n}(-1)+V_{Q_{n+1}}(-1)=0$ up to sign and right side $\pm2\mathrm i V_L(-1)$. Consequently $\det(L)=0$ and $4\mid\nu(L)$. In the positive-growth case the common rank step $2\nu$ on either outward tail is therefore a positive multiple of eight.
