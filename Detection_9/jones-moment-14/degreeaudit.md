# Independent check of the degree argument

I checked [degree.md](degree.md) at the [Note 14 baseline](target.md), including the analytic step and integrality. The dichotomy is valid for every zero-framed classical knot in the specified normalization. It gives no exclusion of actual nontrivial Jones units by itself.

## Inputs and proof check

[Garoufalidis–Lê, Theorem 1](https://arxiv.org/pdf/math/0309214#page=3) use the unreduced sequence. Apply [Garoufalidis, Theorem 1.1(a)](https://arxiv.org/pdf/1005.4580#page=3) in a common root variable for the fractional powers, then in its inverse after clearing monomials in the recurrence. The latter paper's degree is the order at zero. Subtracting the top and bottom degrees of the quantum dimension, respectively, and rescaling exponents gives eventual quadratic quasipolynomials for the reduced degrees. The sequence is nonzero at every positive index.

[Garoufalidis–Lê, Asymptotics](https://arxiv.org/pdf/math/0508100) use exactly the reduced normalization on p. 2. Their Theorem 1.3 gives compact-uniform convergence near zero. Their §3.2, (11)–(12), gives precisely the integral expansion here. Theorem 4.2(b) bounds the mass of coefficient $H_k$ by $A^k$ for positive $k$. Each product of $k$ factors has mass at most $4^k$, giving the stated exponential bound by summation.

If one residue class has zero quadratic span coefficient, both degrees on it equal $\delta n^2+O(n)$. For $H_n$ in degree.md let $u_n(r)=n^{-1}\log\max_{|z|=r}|H_n(z)|$. The exponent range after shifting is $[0,O(n)]$, so $u_n(R)\le C+O(R/n)$. Near zero the limiting reciprocal Alexander function is bounded above and away from zero on a small closed disk. This gives $u_n(r)\to |\delta|r$ there. For $0<r<s$ in that disk and fixed $R>s$, three circles yields
$$
 |\delta|s\le |\delta|r\frac{\log(R/s)}{\log(R/r)}+
 C\frac{\log(s/r)}{\log(R/r)}.
$$
Taking $R\to\infty$ forces $\delta=0$. The order of limits is legitimate.

For increasing positive nodes $n_i$ the truncated Habiro polynomial reduced modulo the monic product of the first $k+1$ node factors is the unique interpolant over the fraction field. Its leading coefficient $D_k$ therefore lies in the Laurent ring. The denominator degree in summand $i$ is $i n_i+\sum_{j=i+1}^k n_j$, with opposite bottom. On a progression the minimum grows quadratically and all numerator degrees have magnitude $O(k)$. Thus $D_k$ eventually vanishes by regularity and vanishing at zero and infinity. The Newton coefficients obtained at earlier stages persist because consecutive remainders agree at earlier nodes. For fixed Taylor order $m$, only $k\le m/2$ in Habiro contribute and the coefficient is polynomial in $n$ even at small $n$ where extra factors vanish. Hence equality on the progression extends to every color by injectivity of Laurent expansion at one. Finally $F(1,t+t^{-1})\Delta(t)=1$ holds in the Laurent ring by analytic continuation, and normalization and symmetry give $\Delta=1$.

## A quantitative sharpening

Let $s_1\le\cdots\le s_b$ be the sorted quadratic span coefficients in $q$ for a common eventual period $b$. Unless the expansion terminates,
$$
 s_i\ge i/b\qquad (1\le i\le b).
$$
In particular the maximum is at least one. More generally if on a color set of lower density $\rho>0$ the limsup of span divided by $n^2$ is strictly smaller than $\rho$, termination follows.

Indeed interpolate $J_n(q)J_n(q^{-1})$ on the increasing enumeration $n_0,n_1,\dots$ of this set. The two factors are integral polynomials in the same nodes after any common finite truncation since $X_n$ is inversion invariant. The numerator degree radius is exactly the original span. For sufficiently large $i$, the denominator degree is at least $i n_i$ and $i/n_i$ is eventually bigger than the bound on normalized spans. For the finitely many other $i$ the denominator degree diverges as $k\to\infty$. Thus all sufficiently late divided differences vanish. The Taylor argument applies equally to the product and yields a finite polynomial in $X_n$ for every color. Its degree radius is $O(n)$, hence the original span is $O(n)$ on every color. Apply the verified dichotomy. Taking the union of the $i$ smallest classes proves the assertion.

## Literature overlap and obstruction

[Lê, §5.10 Proposition 5.10](https://letu.math.gatech.edu/Papers/Lectures_Luminy_2014_new.pdf#page=29) gives eventual linear breadth from a recurrence of shift degree one. This plus the dichotomy makes shift degree one equivalent to finite expansion. Indeed in the finite case the signed unreduced sequence equals $P(t,t^{2n})/(t^2-t^{-2})$ with $P(t,M)=(M-M^{-1})F(t^4,M^2+M^{-2})$. Cross multiplication at consecutive colors gives an order-one recurrence valid also at zero and negative colors. Order zero is impossible by nonvanishing at positive colors and distinctness of the substitutions. I found no earlier statement of the full dichotomy or density estimate in the sources searched. This is no priority claim.

In [Trial 23](../../Detection_7/jones-trial-23/rigidity.md) notation a degree-$d$ expansion has
$$
 F(q,x+x^{-1})=\sum_{k=0}^d c_k(q)\sum_{a=-k}^{k}x^a
$$
by a monic integral basis change. At prime levels $r>2d+2$, evaluation at $x=q^n$ gives the character coefficients $\sigma_n([2k+1])$ of Trial 23 (1) for $1\le n<r$. These characters are independent on this set for the full odd label range by the distinct $(r-1)/2$ nodes modulo inversion. Thus, conditional on that trace formula, cut traces equal $c_k(q)$ and vanish on every label above $2d+1$. Neither trace integrality nor first traces force $c_k=0$ for $k>0$. In fact take $F=1+(q-1)(X-X_1)(X-X_2)$ as in Trial 23 and use one scalar matrix $[c_k(q)]$ per active label and zero matrices elsewhere. These have algebraic integer entries, give all required first color traces and $B_1=1$, and satisfy power-trace Frobenius congruences by scalar arithmetic. They give a nontrivial third color. This is a formal obstruction only. I have no realization by knot operators or argument excluding such finite trace support for genuine nontrivial knots. The full detection and finiteness questions remain open here.
