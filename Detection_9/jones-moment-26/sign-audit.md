# Sign changes among the largest Jones coefficients

I checked the implication from repeated factors in the Round 26 draft. The starting files were [target.md](target.md) (SHA256 `aa9c060f81504bdd97ace458bf58b3313f7f9d95537eb09678ffb43fc19b726b`) and [integral-factors.tex](integral-factors.tex) (observed SHA256 `1e2aeac78205eec61ce9fc73ae81a70b04b6c52095447fc919db30052431c682`). The proposed half-integer argument was supplied for verification. I reconstructed it and give two stronger variants below. All deductions here use the draft's factor theorems as inputs. This audit covers their coefficient consequences, leaving the topology and counting proofs to their own reviews.

The original target is whether every oriented classical knot in the oriented three-sphere with normalized ordinary Jones polynomial one is the unknot. Finiteness of prime exceptions and their global distribution are additional questions. The results below strengthen the distribution statement only. They leave open the possibility of a single exceptional prime and all its connected powers.

## Statement

Use any of the draft's cumulative populations through actual minimum crossing number $N$, with $A_N$ types. These include primes or all nontrivial oriented types, with or without determinant one, and the stated fixed tests in the determinant-one populations. The same implication passes to further conditioning of the same exponential growth rate as in the draft.

Strip a Laurent monomial to write $f(t)=\sum_{j=0}^d a_j t^j$ with $a_0a_d\ne0$, $d\le N$, and put $H=\max_j|a_j|$. Sign changes count consecutive opposite signs in the specified subsequence, in increasing index order.

**Result.** There is $c>0$ depending only on the population. For each fixed $\varepsilon>0$ there are $b,\delta,\kappa>0$, with $\kappa<\varepsilon$, such that for every sufficiently large $N$ all but at most $A_Ne^{-bN}$ types satisfy $H\ge e^{cN}$ and the following assertion. For **every** $J$ with $|a_J|\ge e^{-\kappa N}H$, retain only indices with
\[
                       |a_j|\ge e^{-\varepsilon N}H.
\]
On each of $j<J$ and $j>J$ separately, both $a_j$ and $(-1)^ja_j$ have at least $\delta N$ sign changes on the retained indices. The two conventions are unchanged up to a global sign by shifting the Laurent exponents.

In particular every maximizer has linearly many large sign changes on either side. Both end strips $\min(j,d-j)<\delta N$ have $|a_j|<e^{-\kappa N}H$. Taking $\varepsilon=c/2$ gives exponentially large absolute sizes. For each side and sign convention separately one can extract linearly many disjoint opposite-sign pairs with index gaps bounded by $4/\delta$. At most $\delta N/4$ gaps exceed that bound, and a matching uses at least half of the remaining changing edges on the path. Nothing here forces consecutive original exponents or both parities to occur.

## Inputs and the original argument

Fix one allowed $P_n(t)=1+t^2-t^{n+1}$ with multiplicity at least $\tau_0 N$. Its positive real root $\rho_0>1$ and its negative give $M(f)\ge\rho_0^{2\tau_0N}$ by multiplicativity and integrality of the remaining factor. For completeness, the circle average of $\log|e^{i\theta}-z|$ is $\log\max(1,|z|)$ by the power series for $\log(1-w)$ and radial limits, or by the elementary log-sine integral on the circle. Hence $M(f)\le\max_{|t|=1}|f(t)|\le(N+1)H$. Take $c=\tau_0\log\rho_0$. This use of the first factor is independent of $\varepsilon$.

Now choose another allowed odd $n$ so large that its positive root $\rho$ has $\lambda=\log\rho<\varepsilon/2$. Indeed $\rho^{n-1}=1+\rho^{-2}<2$. Both $\pm\rho$ and $\pm\rho^{-1}$ can be forced simultaneously to multiplicity at least $m=\lceil\tau N\rceil$ with a common $0<\tau\le1$. For tests, use a common progression for the list and its inverse, then reflection for the reciprocal roots. Take the union of only finitely many exponential exceptional sets. All factors are fixed before $N$ tends to infinity. The Jones span bound is the only degree estimate needed.

For $\sigma=\pm1$ and $w>0$ with $\sigma w$ a root of multiplicity $m$ or more, the Euler operator $t\,d/dt$ gives
\[
       \sum_j \sigma^j a_j w^{j-J} Q(j-J)=0
          \qquad(\deg Q<m).
\]
For a selected subsequence including a center $J$, put one root $h$ at a half-integer strictly between each pair of changing consecutive indices, with coordinates measured from $J$. Choose the overall sign of $Q(x)=\pm\prod_h\frac{x-h}{L}$ to align with $\sigma^j a_j$ on that subsequence. The roots are distinct. Their $i$th smallest distance from zero is at least $i/4$, since each positive half-integer distance occurs at most twice. For $r$ changes,
\[
                |Q(0)|\ge\frac{r!}{(4L)^r}
                   \ge \left(\frac{r}{4eL}\right)^r,
\]
with empty product one.

For the supplied two-sided argument take $J$ maximizing $|a_j|$, $L=N$, $w=\rho$, and count changes on the entire retained subsequence. Then $|Q(j-J)|\le1$ throughout the index interval, while the total omitted contribution is bounded by $(N+1)H e^{-\varepsilon N/2}$. If $r\le uN$ with $u<\tau$ and $u\log(4e/u)<\varepsilon/2$, the center alone dominates the omitted terms for all sufficiently large $N$. All retained terms have the same sign. This contradiction verifies the original argument, also for its absolute cutoff $e^{cN/4}$ by using $H\ge e^{cN}$ and $\log\rho<c/4$.

## Proof on each side of every near maximum

For the left side take $x=j-J$ and $w=\rho^{-1}$. For the right take $x=J-j$ and $w=\rho$. In either case the desired side has $x\le0$, the weight is $e^{-\lambda x}$, and the moment identity holds for polynomials of $x$. On the desired side omitted coefficients cost at most $H e^{-\varepsilon N/2}$ each after weighting. On the other side every weighted coefficient is bounded by $H$.

Choose $0<\nu<\tau/4$ so that $\nu\log14<\varepsilon/4$, then $0<u<\min(\nu/2,1/4)$ so small that
\[
       D=u\log(4e/u) < \nu\sqrt u/8.
\]
Take $\kappa=\min(\varepsilon/4,\nu\sqrt u/8)$, $s=\lfloor uN\rfloor$ and $k=\lfloor\nu N\rfloor$. If there are $r\le s$ changes among retained indices on $x\le0$ including the center, use their sign polynomial $Q$ with $L=N$ and test the moment identity with
\[
 Q(x)R(x)T(x),\qquad
 R(x)=\prod_{i=1}^s(1-x/i),\qquad
 T(x)=T_k\left(\frac{N+s-2x}{N-s}\right).
\]
Here $T_k$ is the Chebyshev polynomial with $T_k(\cos\theta)=\cos(k\theta)$. The degree is at most $2s+k<m$. Both added factors are positive on $x\le0$. On $1\le x\le s$ at integer arguments $R$ vanishes, and on $s\le x\le N$ we have $|T|\le1$. At the center $R(0)=1$ and
\[
 T(0)=\cosh\left(2k\operatorname{arctanh}\sqrt{s/N}\right)
        \ge\tfrac12\exp(2k\sqrt{s/N})
        \ge\tfrac12\exp(\nu\sqrt u\,N/\sqrt2)
\]
for large $N$. On $|x|\le N$, the argument of $T_k$ has modulus at most $7$, so $|T|\le14^k$. Also $|Q|\le2^r$, $|R|\le(2eN/s)^s$, and therefore $|QR|\le e^{DN}$ and $|Q(0)|\ge e^{-DN}$. These estimates use the monotonicity of $v\log(4e/v)$ on $(0,1]$.

The retained terms on $x\le0$ align and the center contributes at least
\[
        \tfrac12H\exp((\nu\sqrt u/\sqrt2-D-\kappa)N).
\]
The opposite side contributes in absolute value at most $(N+1)H e^{DN}$ and the omitted terms on the desired side at most $(N+1)H e^{(D+\nu\log14-\varepsilon/2)N}$. Each error exponent is strictly below the center exponent. This contradicts the moment identity. Deleting the center costs at most one change. Thus $\delta=u/2$ suffices for both strict sides, for every allowed $J$ and both signs on the same event.

## A version at every spatial scale

For one fixed positive root $\rho$ and its negative, set $b_j=a_j\rho^j$, $B=\max|b_j|$. For each $\eta>0$ there are $L_0$, $\delta_1>0$ depending only on $\eta,\tau$ such that at every integer $L_0\le L\le N$, on each side of any maximizer $J$ of $|b_j|$, at least $\delta_1 L$ changes occur in each sign convention among
\[
             0< |j-J|\le L,\qquad |b_j|\ge e^{-\eta L}B.
\]
Consequently each selected coefficient satisfies $|a_j|\ge e^{-(\eta+\lambda)L}|a_J|$ and $|a_J|\ge e^{-\lambda N}H$. The center here maximizes the weighted size. The preceding global result centers on the unweighted size.

Indeed, repeat the one-sided proof with $N$ replaced by $L$ in $Q,R,T,s,k$ and use the moment identity for $b_j$ with either choice $x=\pm(j-J)$. Choose $\nu>0$ with $2\nu<\tau/16$ and $\nu\log14<\min(\eta,\tau\log2/8)/2$, then $u,D$ as before. Multiply the test by
\[
 F(x)=\left(\frac{\sin((2p+1)\arcsin(x/N))}{(2p+1)x/N}\right)^{2q},
 \qquad p=\lceil N/L\rceil,\qquad q=\lfloor\tau L/16\rfloor.
\]
The sine addition formula shows the quotient is a polynomial of degree $2p$, with value one at zero. The bound $|\sin(mv)|\le m|\sin v|$ for integer $m\ge1$ gives $0\le F\le1$ on $[-N,N]$. Its degree $4pq\le\tau N/2$ leaves ample room for $QRT$. On $|x|\le L$ all previous estimates hold with $H$ replaced by $B$, $\kappa=0$, and omitted cost $e^{-\eta L}$.

For $z=|x|/L>1$ one has $F(x)\le(2z)^{-2q}$. The bounds for $Q,R,T$ gain factors $z^r,z^s,z^k$, respectively, since $|h|\le L$, $s\le L/4$ and the Chebyshev argument has modulus at most $7z$. For large $L$, $2q-r-s-k\ge2$. The exterior terms therefore contribute at most
\[
    B e^{(D+\nu\log14)L}2^{-2q}\,2\sum_{i>L}(L/i)^2
       \le 8 LB e^{(D+\nu\log14-\tau\log2/8)L}.
\]
The center dominates this bound and both interior errors uniformly for $L\ge L_0$. Deleting the center gives $\delta_1=u/2$. No count over scales or centers is needed.

## Additional checks

I also checked the sign and endpoint results in the later TeX draft observed at SHA256 `cf86e8cdef19697f172d98329b80b3c9e3497cc0f753c1a2d39b63d696a25c5b`. The displayed Euler identity there uses the polynomial after its monomial shift. Its two error exponents leave the required positive margin. For the independent endpoint proof, the quotient after removing the Blaschke factor is holomorphic past the closed disk and its boundary modulus equals that of the polynomial. On $|z|=1/2$ the squared modulus of the factor is
\[
        \frac{1/4+u^2-2u\Re z}{1+u^2/4-2u\Re z}.
\]
This is largest at $z=-1/2$ because the denominator exceeds the numerator by $3(1-u^2)/4$. The Cauchy estimate and both choices of constants in the draft follow.

The one-sided global conclusion also holds simultaneously for normalized derivatives $f^{(h)}/h!$ of the shifted polynomial through $0\le h\le\alpha N$, for some fixed $\alpha>0$ depending on the requested $\varepsilon$. Choose $\alpha<\min(\tau_0,\tau)/2$. The derivatives have integral coefficients, and Leibniz's rule leaves at least half of each required exponent because differentiating a product $h$ times touches at most $h$ copies of any factor. Each derivative is nonzero since the original repeated factor already forces degree greater than $\alpha N$. The height argument and the one-sided proof now apply to each derivative with the halved rates and its own maximum. The single simultaneous factor event suffices.

## Parity and limits

Each $P_n$ is even. In $f(t)=f_0(t^2)+t f_1(t^2)$, the factor $P_n(t)^m$ therefore gives $(1+y-y^{(n+1)/2})^m$ in each nonzero $f_i(y)$. The reciprocal case follows by the same even-odd decomposition in the Laurent ring. The global proof, now for ordinary signs in the variable $y$, yields linear oscillation in each nonzero parity subsequence relative to its own maximum, which is exponential by the same Mahler argument. Choose $n$ with $2\log\rho<\varepsilon/2$ for this application. There is no deduction that both channels are nonzero. Even the normalized polynomial $t^4(1+t^2-t^6)$ from the torus example is supported in a single parity. The growth and sign statements do not exclude any particular candidate for a nontrivial Jones unit in the frozen comparison.
