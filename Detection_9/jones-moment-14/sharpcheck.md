# Radial counts in the formal model of Note 14A

I checked the last two sections of [zeros.tex](zeros.tex) against [target.md](target.md). The stronger estimates below apply to the formal sequence. No knot realizing it is known here, and they do not settle unknot detection or the finiteness question. The elementary argument through the Jensen estimate suffices for both order bounds. The final section gives limiting constants.

**Review of the revised §§25–26.** The sector and constants in the revised draft work as written. For \(|\arg q|\le1/40\) and \(|\log|q||\le1/n\) one has \(|q-1|\le1/40+e^{1/n}-1\le1/30\) eventually, and \((4e/30)^2/(1-4e/30)<1\). Its Fourier formula is the conjugate of the convention used below. The Jensen sign, reciprocal exponents and upper tail estimate agree with (1)–(2). Its choices of \(L,\delta\) leave at least \(cn/4\) in the desired band, hence at least \(cn^2/(8L)\) exterior roots. The last section of this file is an additional derivation, outside the claims reviewed in the draft.

Fix an integer \(b\ge2\), let \(X_j=q^j+q^{-j}\), and for \(n>b\) write
\[
 D_n(q)=1+\sum_{k=b}^{n-1}(q-1)^k\prod_{j=1}^k(X_n-X_j).
\]
Count nonzero roots with multiplicity. There are absolute constants \(0<c<C\) such that for all sufficiently large \(n\) and for **each** sign,
\[
 \log M(D_n)\asymp n,\qquad
 \#\{\alpha:c/n\le\pm\log|\alpha|\le C/n\}\gg n^2.
\]
Only the threshold for \(n\) needs to depend on \(b\).

## Elementary order bounds

Put \(p=n^2-1,\ m=n(n-1),\ d=p+m\). The top and bottom exponents are \(p,-m\), with coefficients \(1,(-1)^{n-1}\). The last summand alone supplies them. The mass bound \(\|D_n\|_1<8^n\) and Jensen's formula give, with \(h_\alpha=|\log|\alpha||\),
\[
 \sum_{|\alpha|>1} h_\alpha=\sum_{|\alpha|<1} h_\alpha
 =\log M(D_n)\le n\log 8.
\]

**Angular count.** Write \(d\mu=dt/(2\pi)\), \(f_n(t)=\log|D_n(e^{it})|\) and \(\theta_\alpha=\arg\alpha\). Since \(f_n\le n\log 8\) and \(\int f_n\,d\mu\ge0\), its \(L^1\) norm is at most \(2n\log 8\). For every fixed integer \(k>0\),
\[
 -2k\int e^{ikt} f_n(t)\,d\mu
 =\sum_\alpha e^{-kh_\alpha} e^{ik\theta_\alpha}.
\]
Indeed factor the polynomial \(q^mD_n(q)\) and expand the logarithm for each root, extracting \(\log^+|\alpha|\) first. The boundary case follows by dominated convergence, since
\(|1-r e^{iu}|\ge |u|/\pi\) for \(0\le r\le1,\ |u|\le\pi\). This inequality follows by minimizing in \(r\) and using the sine bound up to \(\pi/2\). Removing the exponential weights costs at most \(k\sum h_\alpha=O_k(n)\). After division by \(d\sim2n^2\), every nonzero angular Fourier coefficient tends to zero. Hence every fixed arc contains its normalized length times \(d\), up to \(o(d)\).

On the fixed arc \(|1-e^{it}|\le1/(32e)\), for \(q=e^{v+it}\), \(|v|\le1/n\), and all large \(n\), we have
\[
 |q-1|\le1/(16e),\qquad |X_n-X_j|\le4e\quad(1\le j<n).
\]
Thus \(|D_n(q)-1|\le\sum_{k\ge b}4^{-k}\le1/12\). At least a constant times \(n^2\) roots therefore have \(h_\alpha>1/n\). The radial sum above yields \(\log M(D_n)\ge c_0 n\) for an absolute \(c_0>0\).

**Jensen estimate for the tails.** Set \(A_n(z)=z^pD_n(1/z)\) and \(B_n(z)=z^mD_n(z)\). For either choice \(P=A_n,B_n\), use respectively \((s,U)=(n+1,1-z),(n,z-1)\). Then
\[
 P(z)=z^{s(n-1)}
 +\sum_{k=b}^{n-1} z^{s(n-1-k)}U^k
 \prod_{j=1}^k(1-z^{n-j})(1-z^{n+j}).
 \tag{1}
\]
In particular \(|P(0)|=1\). For \(L>0,\ r=e^{-L/n}\) and \(|z|=r\), all product exponents in a summand are distinct positive integers. Hence
\[
 \log|P(z)|\le \log n+n/L+(n-1)\log\max(|1-z|,r^s),
\]
since \(\sum_{j\ge1}r^j=1/(e^{L/n}-1)\le n/L\). The mean of \(\log|1-z|\) is zero. With \(\epsilon=r^s\le e^{-L}\), the extra mean is bounded by
\[
 \int \log^+ \frac{\epsilon}{|1-r e^{it}|}\,d\mu
 \le\frac1\pi\int_0^{\pi\epsilon}\log\frac{\pi\epsilon}{t}\,dt
 =\epsilon .
\]
Jensen therefore gives, separately for either sign,
\[
 \sum_{\alpha}(\pm\log|\alpha|-L/n)_+
 \le\log n+n/L+n e^{-L}.
 \tag{2}
\]
The sign is positive for \(A_n\), negative for \(B_n\).

Choose fixed \(L\) so large that twice the right hand side of (2) is at most \(c_0 n/4\) for all large \(n\). For either sign the roots with \(\pm\log|\alpha|>2L/n\) contribute at most that amount to the corresponding radial sum. Roots with \(0<\pm\log|\alpha|<c_0/(8n)\) contribute at most \(dc_0/(8n)\le c_0 n/4\). The remaining sum is at least \(c_0 n/2\), with individual terms at most \(2L/n\). This proves the two counts.

## Verification of the Poisson alternative

For any fixed \(0<\rho<1\), the products in (1) have moduli bounded above and below by positive constants on \(|z|\le\rho\), using \(\prod_{\ell\ge1}(1\pm\rho^\ell)\). Relative to the last summand every earlier term is bounded by a fixed constant times \((\rho^s/(1-\rho))^{n-1-k}\), with \(k=0\) for the initial monomial. Consequently
\[
 \frac1n\log|P(z)|\longrightarrow\log|1-z|
 \quad\text{locally uniformly in }|z|<1.
 \tag{3}
\]
Let \(a(t)=\log|1-e^{it}|\). On the unit circle \(n^{-1}\log|A_n|=f_n/n\) by real coefficients. If \((f_n/n)d\mu\) tends weakly along a subsequence to \(\nu\), subharmonicity with the Poisson kernel and (3) give
\[
 \int P_z\,d\nu\ \ge\ \log|1-z|=\int P_z\,a\,d\mu.
\]
Thus \(\nu\ge a\,d\mu\), by testing against continuous nonnegative functions and sending the radius of the Poisson kernel to one. On the open arc \(|1-e^{it}|<1/16\), the geometric estimate on the circle gives \(f_n=O(1)\), hence \(\nu\) vanishes there. Since \(\int a\,d\mu=0\), the total mass of \(\nu\) is at least the integral of \(-a\) on that arc, a positive number. The total variation bound gives subsequential compactness. This independently proves the proposed lower bound.

## Exact asymptotic and radial counts

The same Poisson argument, combined with a local estimate around the grid \(q^{n+1}=1\), gives for every fixed real \(\lambda\)
\[
 \Phi_n(\lambda)=\frac1n\int\log|D_n(e^{it+\lambda/n})|\,d\mu
 \longrightarrow \Phi(\lambda)=\int(a(t)+|\lambda|)_+\,d\mu .
 \tag{4}
\]
In particular \(\log M(D_n)/n\to\int a_+\,d\mu\). For every fixed \(x>0\) the separate counts satisfy
\[
 \frac1{n^2}\#\{\alpha:\ \pm n\log|\alpha|>x\}
 \ \longrightarrow\ \frac{2}{\pi}\arcsin(e^{-x}/2).
 \tag{5}
\]
Here \(b\) is fixed throughout the limit.

### Uniform estimates on cells

Partition the circle into \(n+1\) equal cells centered at \(\theta_j=2\pi j/(n+1)\). Put
\[
 G_{n,j}(w)=D_n(\exp(i\theta_j+w/n)),\qquad
 H_n(t)=n^{-1}\log|D_n(e^{it+\lambda/n})|.
\]
At the center \(q^n=q^{-1}\), so \(X_n=X_1\) and \(G_{n,j}(0)=1\). On \(|w|\le4R\), with \(R=1+|\lambda|+\pi\), the mass and extreme degrees give \(\log|G_{n,j}(w)|\le C_R n\). We claim
\[
 \int_{-\pi}^{\pi}\big|\log|G_{n,j}(\lambda+i u)|\big|\,du
 \le C'_R n .
 \tag{6}
\]
Indeed Jensen at radius \(4R\) bounds the number of zeros in \(|w|\le3R\) by \(C_Rn/\log(4/3)\). Choose \(r\in(2R,3R)\) avoiding zeros on its circle, and divide out all zeros \(v\) inside it using the factors
\[
 B_v(w)=\frac{r(w-v)}{r^2-\bar v w}.
\]
The log modulus of the quotient is harmonic, at most \(C_Rn\) on the boundary and nonnegative at zero. Harnack's inequality applied to its difference from the upper bound places it above \(-2C_Rn\) on \(|w|\le R\). Each removed factor contributes at most
\(\int_{-\pi}^{\pi}\log^+(4R/|u-\Im v|)\,du=O_R(1)\)
to the integral of its absolute log modulus there. This proves (6).

Let \(g_n\) be constant on each cell, equal to the average of \(H_n\) on that cell. The corresponding \(w\)-segment is \(\lambda+i[-\pi n/(n+1),\pi n/(n+1)]\). Thus (6) uniformly bounds the cell averages of \(|H_n|\), in particular \(\|g_n\|_\infty\). The measures \(g_n\,d\mu\) and \(H_n\,d\mu\) have the same weak limits, since the oscillation of a continuous test function on the cells tends uniformly to zero.

### Local limit at irrational angles

Fix \(t\) with \(t/(2\pi)\) irrational and let \(\theta_j\) be the centers of its successive cells. We prove
\[
 \limsup_n g_n(t)\le (a(t)+|\lambda|)_+,\qquad
 g_n(t)\to0\quad\text{if }a(t)+|\lambda|<0.
 \tag{7}
\]
For \(q=e^{i\theta_j+w/n}\), write
\[
 X_n-X_\ell=(q^n)^{-1}(q^n-q^\ell)(q^n-q^{-\ell}),
 \qquad q^n=e^{w-i\theta_j}.
\]
For \(\sigma=\Re w,\ y\in[0,1]\), the circular mean in \(u\) of
\[
 -\sigma+\log|e^{w-i\theta_j}-e^{yw+iu}|
         +\log|e^{w-i\theta_j}-e^{-yw-iu}|
\]
is \(-\sigma+\max(\sigma,y\sigma)+\max(\sigma,-y\sigma)=|\sigma|\), by the elementary logarithmic mean formula. The expression gives the log modulus of the factor when \(y=\ell/n,\ u=\ell\theta_j\).

For clarity, on any fixed compact set of \(w\)'s replace each logarithm by its maximum with \(-T\). The resulting continuous functions decrease in circular mean to the continuous function \(|\sigma|\), uniformly over the compact parameters \((w,y,\theta_j)\) by Dini's theorem. For each \(\delta>0\), choose \(T\) making the mean excess at most \(\delta/3\). A sufficiently long fixed block of consecutive rotations by \(t\) averages these truncated functions to within \(\delta/3\) of their means, uniformly in parameters and starting phase. This follows by uniform approximation in \(u\) by trigonometric polynomials with continuous parameter coefficients and the geometric sum bound for every nonzero frequency. For large \(n\), replacing \(t\) by \(\theta_j\) within a block and allowing \(y\) to vary by at most the block length divided by \(n\) costs at most \(\delta/3\) by uniform continuity. Splitting every prefix into these blocks and one bounded remainder gives
\[
 \sum_{\ell=1}^k \log|X_n-X_\ell|\le k(|\sigma|+\delta)+C_{\delta,t}
 \qquad(1\le k<n)
 \tag{8}
\]
uniformly on the chosen compact set. The constant can depend on that set.

Since \(\log|q-1|\to a(t)\) uniformly there, summing the upper bounds for the terms and taking \(\delta\downarrow0\) proves the first assertion of (7). When \(a(t)<0\), on compact subsets of the open strip \(|\Re w|<-a(t)\) the terms are bounded by a summable geometric sequence by (8). Every fixed term converges there, using \(q^n\to e^{w-it}\) and \(q^\ell\to e^{i\ell t}\). Thus \(G_{n,j}\) converges locally uniformly in the strip to a holomorphic function with value one at zero.

When \(a(t)+|\lambda|<0\), the whole closed segment \(\lambda+i[-\pi,\pi]\) lies in this strip. The integrals of the absolute logarithms on it are now bounded independently of \(n\). To see this, enclose the finitely many limit zeros on the segment in small disjoint disks compactly inside the strip with boundaries free of zeros. Rouché's theorem gives bounded counts there. On each disk divide out the enclosed zeros by linear factors. The log modulus of the quotient stays bounded by its boundary bounds, since the zeros stay away from the disk boundary. Each linear factor has uniformly integrable logarithm along the segment, and convergence away from the disks gives the remaining bound. Dividing by \(n\) proves the second assertion of (7).

### Identification and differentiation

Take a weak subsequential limit \(g\,d\mu\) of \(g_n\,d\mu\). By the uniform bound and (7), \(g\le(a+|\lambda|)_+\) a.e. and \(g=0\) a.e. on \(\{a+|\lambda|<0\}\). For the other inequality let \(r_n=e^{-|\lambda|/n}\). If \(\lambda\ge0\) use \(P=A_n,\ D=p\), and otherwise use \(P=B_n,\ D=m\). The real coefficients give
\[
 n^{-1}\log|P(r_n e^{it})|=H_n(t)-D|\lambda|/n^2 .
\]
For fixed \(|z|<1\), apply the Poisson upper bound to \(\log|P|\) on the disk of radius \(r_n>|z|\) and pass to the limit by (3), (6) and uniform convergence of \(P_{z/r_n}\) to \(P_z\), where the subscript denotes the Poisson kernel. This gives
\[
 \log|1-z|\le\int P_z(t)(g(t)-|\lambda|)\,d\mu .
\]
Consequently \(g\ge a+|\lambda|\) a.e. by the approximate identity argument. These inequalities determine \(g=(a+|\lambda|)_+\) a.e. for every subsequential limit, proving (4).

Finally put \(x_\alpha=n\log|\alpha|\). The leading coefficient is one, so
\[
 \Phi_n(\lambda)=-m\lambda/n^2+n^{-2}\sum_\alpha\max(\lambda,x_\alpha).
\]
The functions are convex. At every \(\lambda\ne0\) both one-sided derivatives converge to \(\Phi'(\lambda)\), by squeezing between the two difference quotients at distance \(\epsilon\) and then sending \(\epsilon\downarrow0\). For \(x>0\), the right derivative at \(x\) is \(p/n^2-n^{-2}\#\{x_\alpha>x\}\), and the left derivative at \(-x\) is \(-m/n^2+n^{-2}\#\{x_\alpha<-x\}\). The limiting derivatives are respectively \(\pm\mu\{a>-x\}\). Therefore both tails converge to \(\mu\{a<-x\}=2\arcsin(e^{-x}/2)/\pi\), proving (5). This leaves the split between the two sides at distances \(o(1/n)\) undetermined.
