# A crossing budget uniform in growing Jones precision

Take [the paper](markers19.tex) through the two-term correction. For every sufficiently large **even** common twist period $D$, the cost is at most $2D^3$ if the fresh test may evaluate the polynomial at a unit of some finite field, instead of specifically at $-2$ modulo a prime. This is uniform over all lists for that period.

Set $q=D+1,\ \ell=D-2,\ s=q\ell+1,\ p=qs+1=D^3-2D$. No primality assumption on $q$ is needed for the two-slot correction. The conditions are $q\equiv1,\ \ell\equiv-2,\ p\equiv0\bmod D$, and $\gcd(p,q)=1$. The two slots have total cost with correction and seam at most $p+2q+\ell+q^2+D\le2D^3$ for large $D$. Use $y=-t$. We need a finite field and a nonzero $y\ne1$ there with
$$
 y^p=1,\qquad y^q(y+y^{-1}-1)=1.
$$
Indeed $d^2=2-y-y^{-1}\ne0$, $d^2-1=-y^{-q}\ne0$, and the first slot is proportional to $e$ while the second annihilates it by $d^2+y^{-q}-1=0$. Hence the zero test and recovery work verbatim.

**Existence.** Put $F=x^{q+1}-x^q+x^{q-1}-1=(x-1)R$, so $R=x^q+1+x+\cdots+x^{q-2}$. Its multiplicative Mahler measure is at least $(1+\sqrt{17})/4$. For a direct proof replace every factor $z-\rho$ with $|\rho|<1$ by $1-\bar\rho z$ in $R$, adjusting the phase so the constant term in the result $H$ is positive. Then $H(0)=M(R)$ by Jensen and $|H|=|R|$ on the circle. Divide $R$ and its reciprocal by $H$. Both quotients are analytic bounded by one in the disk (cancel any boundary roots) with constant term $1/M(R)$. Their linear coefficients differ by $1/M(R)$ because the linear coefficient of $R$ is one and its penultimate coefficient zero. Schwarz–Pick gives $1/M(R)\le2(1-M(R)^{-2})$, as needed.

For every nonidentity $p$th root $\zeta$ we have $|R(\zeta)|\ge c/p^2$ with an absolute $c>0$. In fact $|F(\zeta)|\ge||2\cos\theta-1|-1|$ for $\zeta=e^{i\theta}$. The right hand side has only a quadratic zero at 0 and simple zeros at $\pm\pi/2$ modulo $2\pi$. Grid distances to these angles, if nonzero, are at least $\pi/(2p)$. At the exceptional fourth roots $|F|=\sqrt2$ by odd $q$. Also $R(1)=q$. All roots $\rho$ of $R$ are at distance $\ge c' p^{-2}q^{-2}$ from every $p$th root. Indeed at distance below $1/q$ use $|R'|\le O(q^2)$ on radius $1+1/q$ and integrate on the joining segment. For each root $\rho$ this implies
$$
 |\rho^p-1|\ge c'' p^{-1}q^{-2}\max(1,|\rho|^p).
$$
If $|p\log|\rho||\ge1$ this follows radially. Otherwise take the closest grid angle, put $\rho=\zeta e^{w/p}$ with $|\Re w|\le1,|\Im w|\le\pi$. On this compact rectangle $|e^w-1|\gg |w|$, while $|\rho-\zeta|\ll |w|/p$. It follows that
$$
 \log|\mathrm{Res}(R,(x^p-1)/(x-1))|
 \ge p\log M(R)-O(q\log(pq))-\log q>0 .
$$
Thus there is a prime divisor, and over a finite field extension there is a common root. It cannot be one as $p,q$ are coprime. This proves the claim.

**Moving tests.** Condition on determinant one and $V_K\equiv1\bmod t^r-1$ (that is, modulo the polynomial $t^r-1$) with $D=4r$. This is agreement at all $r$th roots, so the period works off the separately handled $-1$. Let $G(N)\to\infty$ and let $h(N)\ge1$ satisfy $h(N)^{4+\delta}=o(\log\log G(N))$. Here $\delta>0$ is fixed. For each $N$ and $1\le r\le h(N)$ take as denominator the prime types through $N$ surviving this test and as numerator all genuine prime Jones units through $N$ of genus at least $G(N)$. The maximum of the fractions over these $r$ tends to zero in natural density and in Cesàro mean, with empty fractions set to zero. Indeed for each $r$ the single-insertion bound applies with $C_r\ll r^3$, adjusting finitely many small cases by Section 19 of the paper. Put $R_{r,N}=\max(1,P_{r,N+C_r})/\max(1,P_{r,N})$. If the fraction exceeds $\epsilon>0$, then $\log R_{r,N}\ge \frac12\log\log G(N)$ eventually. If $P_{r,N}>0$ and $G(N)\le N$ then $r\le N$ eventually. On those indices one can actually take $C_r\le N$ for large $N$ by the bound on $h(N)$. Then the nonnegative sums $\sum_{r:C_r\le N} r^{-4-\delta}\log R_{r,N}$ have bounded Cesàro means by telescoping in each $r$. Any offending index would force this sum to tend to infinity. This proves the moving assertion with $4+\delta$ in complete generality. For $G(N)=N^\alpha$, $\alpha>0$, take the union over $r\le\sup_{N\le X}h(N)$ on $[\sqrt X,X]$, so $4$ suffices.
