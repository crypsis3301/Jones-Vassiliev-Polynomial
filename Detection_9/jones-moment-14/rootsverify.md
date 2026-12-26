# Independent verification and extensions for Note 14

I reviewed the supplied target, degree and root arguments, then the proposed Fourier and transfer arguments. The baseline is the revision named in [target.md](target.md) and the preceding local notes. The goal remains detection of the unknot by the ordinary polynomial and, secondarily, finiteness of nontrivial prime Jones units. None of the following proves either. All root counts include multiplicity, discard powers of the variable, and apply to the zero-framed reduced normalization with dimension $n$, $J_1=1$ and $J_2=V$.

The proofs in [roots.md](roots.md) check out. Its square-root estimate is superseded by [fourier.md](fourier.md). Below I verify a stronger localization for the quadratic case, and obtain a bound depending only on $K$ for the number of summands with infinite Habiro expansion occurring together at arbitrarily large orders from $K$. No sign assumption on their second Conway coefficients is needed.

## Dependencies checked

* In [Garoufalidis–Lê, *Asymptotics of the colored Jones function of a knot*](https://people.mpim-bonn.mpg.de/stavros/publications/printed/asymptotics_of_the_colored_jones_function_of_a_knot.pdf), Theorem 1.3 gives locally uniform convergence $J_n(e^{z/n})\to1/\Delta(e^z)$ near zero. Theorem 1.5 and §3.1, especially (10), give Rozansky's rational expansion as a formal identity. Merely having an asymptotic expansion to each fixed order would need justification before matching a growing number of Taylor coefficients. Section 3.2, (11)–(12), gives the integral Habiro expansion in exactly the nodes $X_i=q^i+q^{-i}$. Proposition 6.1 and Theorem 6.3 give absolute degree $O(n^2)$ and coefficient mass $\le e^{Cn}$.
* Use [Garoufalidis–Lê, Theorem 1](https://arxiv.org/pdf/math/0309214) for holonomicity and [Garoufalidis, Theorem 1.1](https://arxiv.org/pdf/1005.4580) for the eventual quadratic quasipolynomial. Dividing the unreduced polynomial by the dimension retains a recurrence by multiplying each term by its shifted dimension and clearing denominators. Fixed fractional powers of $q$ are absorbed by a common change of variable. Apply the degree theorem also after inversion. The ordinary differential hierarchy derived from a recurrence has precedent in [Garoufalidis, Theorem 3 and §3](https://arxiv.org/pdf/math/0306229).
* The [Erdős–Turán bound](https://people.tamu.edu/~terdelyi/papers-online/SP.pdf#page=43) has error $O(\sqrt{d\log(\|P\|_1/\sqrt{|a_0a_d|})})$ for angular counts in a degree $d$ polynomial with nonzero endpoints. The normalized polynomials after shifts have integral endpoints. For the finite case one could equally use qualitative angular equidistribution.
* I found [work on computed zeros at low colors](https://arxiv.org/abs/2502.18575), and the above earlier expansions and recurrences. This search does not establish priority for the degree gap, Gevrey estimate, or large-color root statements.

## Density strengthening of the degree gap

Write $d_n=\operatorname{span}J_n$. Suppose the colors $1\le n_0<n_1<\dots$ have lower natural density $\rho>0$ and $\limsup_i d_{n_i}/n_i^2<\rho$. I verify the team's proposed strengthening. The same proof works under the weaker condition
$$
                        d_{n_i}<i n_i \quad\text{for all sufficiently large }i.
$$
Indeed the density hypothesis implies $\liminf i/n_i\ge\rho$. Put $B_n=J_n(q)J_n(q^{-1})$. At any finite set of colors a common integral Laurent-coefficient polynomial in $X$ interpolates the $B_n$, by multiplying two Habiro truncations, since the nodes are invariant under inversion. Monic division by $\prod_{i=0}^k(X-X_{n_i})$ implies integrality of the leading coefficient of the interpolant of degree $\le k$. Its Lagrange formula is
$$
        D_k=\sum_{i=0}^k \frac{B_{n_i}}{\prod_{j\ne i}(X_{n_i}-X_{n_j})}.
$$
Each denominator has degree $i n_i+\sum_{j>i}n_j$ at both ends, counting pole orders at zero and infinity, whereas the numerator has degree $d_{n_i}$ at both ends. All terms vanish at zero and infinity for large $k$, since the tail handles each of the finitely many small indices. The integral Laurent polynomial $D_k$ is zero. Newton interpolation therefore stabilizes.

This gives an integral polynomial $G(q,X)$ for $B_n$ on the subset. Equality extends to all $n$ because each Taylor coefficient after $q=e^h$ is polynomial in $n$. In the Habiro formula the term indexed by $k$ starts in degree at least $2k$, also when extended by zero to smaller colors. Equality at infinitely many positive integers is sufficient for each such polynomial identity. The Taylor series map is injective for Laurent polynomials.

Consequently $d_n=O(n)$ and $[q^0]B_n=\sum_j |[q^j]J_n|^2=O(1)$, since specializing a fixed polynomial in $X_n$ has bounded coefficient mass. Integrality gives bounded mass of $J_n$. If $a_n$ is its bottom exponent then $J_n(1)=1,\ J'_n(1)=0$ give
$$
             |a_n|=\left|\sum_j(j-a_n)[q^j]J_n\right|
                    \le d_n\|J_n\|_1=O(n).
$$
Run the same interpolation on $J_n$ at all positive colors. This gives a single $F(q,X)\in\mathbb Z[q^{\pm1}][X]$ for the full sequence, equivalent to eventual vanishing of Habiro coefficients by triangularity. The three-circles step of [degree.md](degree.md) is valid, but can be omitted this way. Taking $q=e^{z/n}$ shows $F(1,t+t^{-1})\Delta(t)=1$ on a neighborhood and hence identically. Symmetry and normalization give $\Delta=1,\ F(1,X)=1$.

For infinite expansion let $\lambda_{(1)}\le\dots\le\lambda_{(p)}$ be the ordered leading coefficients of $d_n$ on a common period $p$, including repetitions. The union of the smallest $j$ classes gives
$$
                         \lambda_{(j)}\ge j/p .
$$
In particular the minimum is positive, and the mean is at least $(p+1)/(2p)$. These use $d_n/n^2$ in the variable $q$ with no additional factor of four.

## Basic root bounds and finite expansions

For $y_\alpha=(2-\alpha-\alpha^{-1})^{-1}=-\alpha/(1-\alpha)^2$, normalizing each root factor by its value at one gives
$$
 H_n(z)=J_n(e^{z/n})J_n(e^{-z/n})=\prod_\alpha(1+y_\alpha(2\cosh(z/n)-2)).
$$
The first Habiro term beyond one is a fixed Laurent polynomial times $X_n-X_1$. The coefficient of $h^2$ in $J_n(e^h)$ is thus a fixed multiple of $n^2-1$, zero for ordinary units. Comparing the quadratic terms gives $|\sum y_\alpha|=O(n^2)$, zero for ordinary units. Analytic MMR gives a fixed root-free disk around zero in $z$. On taking principal logs near one, $|1-\alpha|\ge c/n$, so $|y_\alpha|\le Cn^2$ globally. On-circle roots have $y_\alpha>0$.

For finite expansion, $\deg_X F=0$ forces $J_n=J_1=1$. Otherwise write $m=\deg_X F>0$. The outer $q^{\pm mn}$ terms separate from lower powers for large $n$, giving $d_n=2mn+O(1)$ and bounded mass. Since $F(1,T)=1$, there are $\delta,\eta>0$ such that $|F(q,T)|\ge1/2$ if $|q-1|\le\delta$ and $|T|\le 2e^\eta$. In a sufficiently small fixed sector about the positive real axis no root has $|\log|\alpha||<\eta/n$ for large $n$. Indeed that radial bound makes $|X_n(\alpha)|\le 2e^\eta$ and keeps $|\alpha-1|\le\delta$. Erdős–Turán gives $\Omega(n)$ roots in the sector, strengthening the off-circle claim by the radial bound.

For quadratic growth, the angular error is $O(n^{3/2})$. Use a sector of half-width $A/\sqrt n$ with $A$ a large fixed constant. There are $\gg n^{3/2}$ roots there. If at least half are on the circle they contribute $\gg n^{5/2}$ in positive $y$, requiring $\gg\sqrt n$ off-circle roots by cancellation. Otherwise the off-circle count is already larger. This checks the original weaker argument.

For later use, let $Y_n=\sum_\alpha|y_\alpha|$. The size bounds give $\log\max_{|z|\le S}|J_n(e^{z/n})|\le Cn(1+S)$. For $0<u\le 1/2$, principal logs send roots in $|1-\alpha|\le u$ to $|z|\le 2nu$, with multiplicity. Jensen at radius $4nu$ then bounds their count by $C n(1+nu)$. Dyadic shells and the globally bounded $|y|$ outside the half-disk give
$$
 \sum_{|1-\alpha|>A/n}|y_\alpha|\le C(n^3/A+n^2)\quad(A\ge1),\qquad Y_n\le C n^3.
$$
The second bound uses the zero-free disk and the count for $u=1/n$. If $Y_n\ge \epsilon n^3$ for fixed $\epsilon>0$, then the roots with $\operatorname{Re} y<|y|/2$ carry $\gg_\epsilon n^3$ mass, since $Y_n\le 2|\sum y|+3\sum_{\rm bad}|y|$. Taking $A$ large in the tail bound gives $\gg_\epsilon n$ such roots with $|1-\alpha|\le A/n$. There $y=-(\log\alpha)^{-2}(1+O(|\log\alpha|^2))$. If $w=\log\alpha$ then $\operatorname{Re}(-w^{-2})/|w^{-2}|=1-2(\operatorname{Re}w/|w|)^2$. Hence $|\log|\alpha||\gg_\epsilon 1/n$. Jensen gives a matching $O(n)$ upper count there.

## Gevrey estimate and exponential growth

I checked the proof independent of the Fourier method. Write $D=t\partial_t$ and $R_k(t)=P_k(t)/\Delta(t)^{2k+1}$ with $P_0=1$. At $t=e^{nh}$ one has $J_n(e^h)=\sum R_k(t)h^k$ formally. Substitute this into a nonzero recurrence $\sum_{j=0}^s a_j(q,q^n)J_{n+j}(q)=0$ with Laurent coefficients. The operator
$$
                      L(h)=\sum_j a_j(e^h,t)e^{jhD}
$$
annihilates $\sum_k R_k(t)h^k$. In fact, finite total degree in $h,\log t$ is tested by the polynomial in $n$ obtained by substituting $\log t=nh$. Each homogeneous component is zero by infinitely many tests. Coefficients are rational functions regular at $t=1$, so this identity holds in the rational field. Fixed fractional exponents can be treated in a common Laurent extension.

Each $L_\ell=[h^\ell]L$ is a finite sum of $t^u p_{\ell,u}(D)$ in a fixed set of shifts. Some $L_b$ is nonzero, since testing $t^m$ for $0\le m\le s$ gives the Vandermonde matrix of $e^{jh}$ over a field of formal Laurent series in $h$. Take $b$ minimal. Then
$$
             L_b R_k=-\sum_{i=1}^k L_{b+i}R_{k-i}.
$$
For nonzero $R_k$ of leading exponent $v$ at infinity and largest shift $u$ in $L_b$, the coefficient at $t^{v+u}$ on the left is its leading coefficient times $p_{b,u}(v)$. The exceptions lie in a fixed finite set of roots, so either $v$ is bounded or $v\le\max_{j<k}\deg_\infty R_j+O(1)$, ignoring zero terms. With $R_0$ fixed this gives a linear bound. The smallest shift at zero gives the opposite bound. Clearing the Alexander power gives both extreme exponents of $P_k$ in $[-C(k+1),C(k+1)]$.

For order $m$, let $b_m(1/n)=[z^m]J_n(e^{z/n})$. It is a polynomial in $1/n$ of degree at most $m$ and is bounded in modulus by $C^{m+1}$ uniformly in $n$ by Cauchy on the analytic MMR disk. For interpolation on $1/i,\ 1\le i\le m+1$, the $i$th cardinal polynomial has constant coefficient of modulus
$$
 \frac{i^m}{(i-1)!(m+1-i)!}\le \frac{(m+1)^m 2^m}{m!}\le C^{m+1}.
$$
After dividing by this coefficient it equals $\prod_{j\ne i}(1-ju)$. Bounding the elementary symmetric functions by $\binom{m}{k}(m+1)^k$ gives
$$
  |[z^{m-k}]R_k(e^z)|=|[u^k]b_m(u)|\le C_1^{m+1}(m+1)^k
                          \le C_1^{m+1} e^{m+1}k!\quad(k\le m).
$$
Summing on a sufficiently small disk gives $|R_k(e^z)|\le C_2^{k+1} k!$. The same holds for $P_k(e^z)$. On a fixed small $t$-disk at one, multiply by $t^{O(k+1)}$ to clear negative exponents, with only an exponential loss. Taylor coefficients at one by Cauchy and degree $O(k+1)$ give a bound $C_E^{k+1} k!$ for $P_k$ on each compact $E\subset\mathbb C^\times$. Dividing by the Alexander power gives the asserted bound for $R_k$ away from its poles.

For $\Delta\ne1$ there is a pole $z_0$ of $\Delta(e^z)^{-2}$. Fix $R>|z_0|$. If the maximum of $|H_n|$ on that disk were subexponential along a subsequence, take a relatively compact connected domain in $|z|<R$ containing a closed disk about zero and a small circle $\Gamma$ enclosing only $z_0$, with the closure avoiding every pole. Such a domain exists by joining the disk to the circle away from the discrete set. Include also the reflected compact set when choosing the Gevrey constant. For fixed sufficiently small $\epsilon>0$,
$$
               U_n(z)=\sum_{k\le\epsilon n} R_k(e^z)(z/n)^k
$$
converges uniformly there to $1/\Delta(e^z)$, since the $k$th summand is bounded by $C(CR\epsilon)^k$ and tends to zero for each fixed $k>0$. The difference $H_n-U_n(z)U_n(-z)$ vanishes through order $\lfloor\epsilon n\rfloor$ at zero, and its maximum on that closure is at most $e^{o(n)}$. The Schwarz estimate gives $e^{-cn}$ on a smaller disk. A finite chain of overlapping disks propagates this by three circles to all of $\Gamma$. For example choose the centers along a compact connecting path and the circle, with centers spaced by a common radius $r$, all disks of radius $4r$ in the domain, and apply three circles at $r,2r,4r$ at each step. Thus $H_n\to \Delta(e^z)^{-2}$ on $\Gamma$. Integrating after multiplication by $(z-z_0)^{p-1}$ for pole order $p$ contradicts entireness.

Since $H_n(0)=1$, this proves $\log\max_{|z|\le R}|H_n|\ge c_R n$ for all sufficiently large $n$. The product formula bounds that logarithm above by $C_R Y_n/n^2$. This proves $Y_n\gg n^3$ and hence the stronger $1/n$ localization for $\Delta\ne1$. The same localization follows whenever this maximum grows exponentially on a fixed disk. It is not necessary to presuppose a pointwise volume conjecture.

## Fourier estimate and localization for every quadratic case

I checked the stronger Poisson estimate suggested during review. Write $m=n+1,\ t_j=2\pi j/m,\ x(t)=2-2\cos t$. Every $m$th root of unity has $J_n=1$ by $X_n=X_1$. Consequently
$$
 S_m(\alpha)=\frac1m\sum_{j=1}^{m-1}
       \frac{\log|1-x(t_j)y_\alpha|}{1-\cos t_j},\qquad
                         \sum_\alpha S_m(\alpha)=0 .
$$
Choose $\beta=\alpha$ or $\alpha^{-1}$ in the closed unit disk and put $\beta=r e^{i\theta}$, $h=-\log r=|\log|\alpha||$, $\rho=\min(r,e^{-1/m})$, $z=\rho e^{i\theta}$. With absolute constants,
$$
              S_m(\alpha)\le -1+
                  C\,\frac{1-r^2+1/m}{|1-\beta|^2}.                         \tag{1}
$$

Indeed $1-x(t)y=(1-\beta e^{it})(1-\beta e^{-it})/(1-\beta)^2$. Replace $\beta$ by $z$ in the logarithm. If $r>\rho$, divide each squared modulus by its radius and use $|1-r e^{iu}|^2/r=x(u)+(1-r)^2/r$. Numerator factors then increase on replacing $r$ by $\rho$, and the logarithmic loss from the denominator is $O(1/(m^2|1-\beta|^2))$. The grid average of $(1-\cos t_j)^{-1}$ is $O(m)$. There is no error if $r=\rho$.

The regularized average equals $2\operatorname{Re}\sum_{k\ge1} b_k z^k$ with $b_k=\ell(m-\ell)/(mk)$ and $\ell=k\bmod m$. This follows by expanding the log at radius $\rho<1$ and averaging $|1+e^{it_j}+\cdots+e^{i(\ell-1)t_j}|^2$, removing the zero term. Put $b_0=1,\ c_k=b_k-1$. Then $c_0=0,\ c_1=-1/m$. Multiplication of the series for $c$ by $(1-z)^2$ gives that first coefficient and the backward second differences thereafter. Their exponentially weighted absolute sum is $O(1/m)$. Indeed $b_k=B(k/m)$ with $B(s)=\{s\}(1-\{s\})/s$, extended by one at zero. It equals $1-s$ on $[0,1]$, is continuous on $[0,\infty)$ and has bounded first and second derivatives on the open unit pieces beyond one. Differences across a breakpoint are $O(1/m)$ at $O(1)$ mesh sites per unit piece, and otherwise are $O(1/m^2)$, with weight $\le e^{-k/m}$. Thus
$$
 2\operatorname{Re}\sum_{k\ge1}b_k z^k
       =-1+\frac{1-\rho^2}{|1-z|^2}+O\left(\frac1{m|1-z|^2}\right).
$$
Now $1-\rho^2\le 1-r^2+2/m$ and $|1-z|^2\ge e^{-1/m}|1-\beta|^2$. This proves (1), including the on-circle case of [fourier.md](fourier.md).

For quadratic span, sum (1). The roots with $h>1$ contribute only $O(n)$ to the positive term, since $\sum_\alpha h\le2\log\|J_n\|_1=O(n)$ by Jensen at zero for the shifted and reciprocal polynomials, and integral endpoints. For $h\le1$, $|1-\beta|^{-2}\asymp |y|$. Therefore
$$
                    c n^2\le C Y_n/n+C\sum_{h\le1}h |y| .
$$
If $Y_n\ge\epsilon n^3$, apply the earlier localization, with a fixed sufficiently small $\epsilon$. Otherwise $\sum_{h\le1}h|y|\gg n^2$. Removing $h<\delta/n$ costs at most $\delta Y_n/n=O(\delta n^2)$. Removing $|1-\alpha|>A/\sqrt n$ costs at most $e n\sum h/A^2=O(n^2/A^2)$. Choose $\delta$ small and $A$ large. Each remaining term is $O(n)$ since $h\ll|1-\alpha|$ on this annulus and there is a zero-free disk of radius $c/n$. Thus in all quadratic cases
$$
       \#\{\alpha:\ |1-\alpha|\le A/\sqrt n,\quad
                  |\log|\alpha||\ge\delta/n\}\ \ge\ c' n .
$$
Together with the finite case this implies a uniform positive lower bound for $\log M(J_n)$ for all sufficiently large colors unless every $J_n=1$, since $2\log M(J_n)=\sum h+\log|a_0a_d|$ for the shifted polynomial.

## Checking transfer

I use [transfer.md](transfer.md) and the meaning of occurrence in [Note 13](../jones-moment-13/levels.tex). The knot $P$ occurs from $K$ at unbounded orders if for arbitrarily large $m$ a sequence of disk twists with all twist counts divisible by $m$ takes $K$ to $P\#Q_m$. The complements and sequences can vary. Work one fixed color $n$ at a time.

A convenient variant of the stated projector proof uses the annular skein in the solid torus complementary to a twisting axis. Decorate $K$ of winding $w$ with the zero-framed monic Chebyshev basis element $e_{n-1}$. Smoothing gives an integral Laurent expansion in $e_j$, supported on $j\equiv w(n-1)\pmod 2$ by mod-two homology. The meridional twist eigenvalue on $e_j$ is $\theta_j=(-1)^j A^{j(j+2)}$, by [Gilmer–Masbaum–van Wamelen, §2, (1)–(2)](https://ems.press/content/serial-article-files/43004#page=4), as in the [Trial 16 twist conventions](../../Detection_6/jones-trial-16/satellite.md). The eigenidentity over the generic field holds identically over the Laurent ring, since the monic Chebyshev basis uses no denominators. Correct for the change of framing $w^2$ of the underlying knot. The resulting action is by
$$
                \theta_j\theta_{n-1}^{-w^2}=
                  (-1)^{j-w^2(n-1)}
                    A^{j(j+2)-w^2(n^2-1)} .
$$
The sign is positive. For even $j$ the first exponent contribution is divisible by four, and either $n$ is odd or $w$ even. For odd $j$ both contributions are $3\bmod 4$. Thus the $m$th power acts trivially at $A^{-4}=\zeta_m$. For primitive $\zeta_m$ and $m>n$ the dimension is nonzero, so the same invariance holds in the reduced normalization. Multiplicativity gives $J_n(K;\zeta_m)=J_n(P;\zeta_m)J_n(Q_m;\zeta_m)$.

For each noncyclotomic irreducible $g$ missing with some multiplicity in $J_n(K)$, cancel the common power of $g$ at these evaluations. This gives $g(\zeta_m)\mid b(\zeta_m)$ for a fixed $b$ coprime to $g$, both shifted to ordinary primitive polynomials. The order of $\mathbb Z[\zeta_m]/(g(\zeta_m))$ is the absolute norm and divides $|\operatorname{Res}(g,b)|$ by the single-order Sylvester argument of Note 13, Lemma 6. More explicitly, the quotient is generated additively by polynomials of degree below $\deg g+\deg b$, since this is true after reduction modulo every prime by primitivity of $g$. The Sylvester columns give relations with that determinant. Note 13's norm lemma, using the [multiplicative estimate of Matveev in Bugeaud et al., §8.2, Theorem 3](https://www.numdam.org/item/10.5802/jtnb.642.pdf#page=17) for each fixed reciprocal-adjusted root, and Möbius inversion give
$$
 \log |N(g(\zeta_m))|
           =\varphi(m)\log M(g)+O_g(2^{\omega(m)}(1+\log m)).
$$
Here $\log M(g)>0$, $\varphi(m)\ge\sqrt{m/2}$ and $2^{\omega(m)}=m^{o(1)}$. This contradicts the fixed nonzero resultant. In particular the off-circle multiset for $P$ is included in that of $K$ in every color.

If $K$ has finite expansion, then $J_n(K;e^{z/n})$ has log maximum $O_K(1+S)$ on $|z|\le S$. Jensen gives $O_K(\sqrt n)$ roots in $|1-\alpha|\le A/\sqrt n$ for any fixed $A$. This contradicts quadratic localization for $P$ by inclusion, proving finite expansion for $P$. The repaired argument using the sector count in [transfer.md](transfer.md) works as well. To see bivariate divisibility, cancel the common factors of $F_P,F_K$. Every factor can be normalized to one at $X_1$, since the factorizations at $X_1$ multiply to one. Their evaluations at $q=1$ are units of $\mathbb Z[X]$, hence one by that normalization. The residual polynomials $A,B$ have nonzero $X$-resultant if either has positive $X$-degree, by coprimality and Gauss's lemma. If $A$ has positive $X$-degree, $A(q,X_n)$ has $\gg n$ off-circle roots by the finite case and all divide $B(q,X_n)$ with multiplicity. This contradicts the specialized resultant Bézout identity, whose fixed nonzero right side has finitely many nonzero roots with multiplicity. Thus $A=1$. Only finitely many normalized divisors arise. When $K=U$ this gives $J_n(P)=1$ for every $n$.

## Bound for simultaneous summands, depending only on the starting knot

The following argument strengthens the last assertion in [transfer.md](transfer.md). It uses no sign hypothesis and works for arbitrary $K$. There is a constant $C_K$ such that whenever a fixed product $P=P_1\#\dots\#P_s$ occurs from $K$ at unbounded orders, **at most $C_K$ of the $P_i$ have infinite Habiro expansion**. The product, including multiplicities, must be fixed while varying the order. There is no assertion here about the number of different knots that occur separately.

First, the radial sum for the roots of $J_n(K)$ satisfies
$$
             \sum_{\alpha\ {\rm off}}
                    \frac{1-|\beta|^2}{|1-\beta|^2}=O_K(n^2),                 \tag{2}
$$
where $\beta$ folds the exterior of the circle into the interior by inversion. To prove this, shift $J_n(K)$ to an ordinary polynomial $Q$ with nonzero constant term. For small fixed $\epsilon>0$ set $s=e^{-\epsilon/n}$. Analytic MMR and the degree and mass bounds imply
$$
            \log\|Q\|_{\infty,|q|=1}-\log|Q(s)|=O_K(n).
$$
Divide $Q$ by the product of the Blaschke factors for its roots inside the disk and apply the maximum principle. It follows that
$$
   \sum_{|\alpha|<1}\log\left|\frac{1-s\bar\alpha}{s-\alpha}\right|
                        \le \log\|Q\|_\infty-\log|Q(s)|.
$$
Each term is at least $(1-s^2)(1-|\alpha|^2)/(2|1-s\bar\alpha|^2)$ by $-\log(1-u)\ge u$. Since $|1-\alpha|\ge c_K/n$, we have $|1-s\bar\alpha|\le C_K|1-\alpha|$. This proves (2) for interior roots. Applying the same estimate to the reciprocal, using MMR at $+\epsilon$, handles the exterior roots. This step avoids the logarithmic loss from summing dyadic upper bounds for the first power of inverse distance.

Apply (1) to the roots of $J_n(P)$. The positive radial part is supported on off-circle roots, hence is $O_K(n^2)$ by inclusion and (2). The $1/m$ error on off-circle roots is also $O_K(n^2)$, since $|1-\beta|^{-2}\ll 1+|y|$ and $Y_n(K)=O_K(n^3)$. On the circle, $|1-\beta|^{-2}=y>0$. Thus
$$
   \sum_{\alpha\ {\rm on},P} y_\alpha
        \le\left|\sum_{\alpha,P}y_\alpha\right|
                   +\sum_{\alpha\ {\rm off},K}|y_\alpha|
        \le O_P(n^2)+O_K(n^3).
$$
Summing (1) using $\sum S_m=0$ gives
$$
                     d_n(P)\le C_K n^2+O_P(n).                            \tag{3}
$$
The leading constant is independent of $P$, even though the second term need not be uniform. Since $P$ is fixed, it disappears upon normalizing by $n^2$ and taking limits. Spans add exactly under products. Average the limiting coefficients over a common period of the finitely many $P_i$. Each infinite expansion contributes at least $1/2$ by the density argument. This proves the bound, with at most $2C_K$ such factors in the notation of (3).

For the finite factors $\Delta=1$, so the order-two Taylor coefficient in $h$ vanishes by MMR and its proportionality to $n^2-1$. In particular $\sum y_\alpha=0$ for $J_3$. If $J_3\ne1$, some root must be off-circle, since on-circle contributions are positive and a monomial with value one and zero derivative at one is one. The number of these factors is bounded by the multiplicity count of noncyclotomic irreducibles of $J_3(K)$ by transfer. Hence all but a bounded number depending only on $K$ have finite expansion and $J_3=1$. If any such factor is a nontrivial knot, [Trial 16, §4](../../Detection_6/jones-trial-16/satellite.md) and [Trial 24](../../Detection_7/jones-trial-24/mixed.md) imply at least $2^{N/4-o(N)}$ prime Jones units through crossing cost $N$, with bounded genus, bridge number and unknotting number and Alexander polynomial one. Here the two-strand Whitehead pattern sees only dimensions one and three. Its nontrivial double and its unclasped unknot provide the two unit values required in Trial 16. This uses the earlier conditional construction.

Accordingly, unless that exponential production holds, the number of nontrivial connected summands in any such fixed product is bounded solely in terms of $K$. Neither a nontrivial seed nor an upper bound excluding exponential production is established. The main detection and finiteness questions remain open.
