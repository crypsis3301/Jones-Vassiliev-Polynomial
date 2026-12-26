# A linear lower bound at every high color

Replace the square-root argument for the quadratic case. Let m=n+1. At all mth roots z we have J_n(z)=1 because X_1=X_n and the Habiro formula. Write t_j=2πj/m, x(t)=2−2cos t, y=1/(2−α−α^{-1}). Then for each root α write
$$S_m(\alpha)=\frac1m\sum_{j=1}^{m-1}\frac{\log|1-x(t_j)y|}{1-\cos t_j}.$$
Σ_α S_m=0 by the symmetric product H. We claim for every on-circle α=e^{iθ}≠1
$$ S_m(\alpha)\le -1 + C y/m .$$
To see this put r=exp(−1/m) and replace the numerator by
$$f_r(t)=\log\frac{|1-r e^{i(\theta+t)}||1-r e^{i(\theta-t)}|}{|1-r e^{i\theta}|²}.$$
Since $|1-r e^{iu}|²/r=x(u)+(1-r)²/r$, the original numerator is ≤f_r(t)+C y/m². The average of (1−cos t_j)^−1 over nonzero j with denominator m is O(m) by the elementary sine bound. The error is therefore O(y/m). By expanding the regularized log and using the finite geometric series,
$$
\frac1m\sum_{j=1}^{m-1}\frac{f_r(t_j)}{1-\cos t_j}
= 2\sum_{k\ge1}a_k\cos(k\theta),\quad a_k=r^k\frac{\ell(m-\ell)}{mk},\quad\ell=k\bmod m .
$$
Indeed the average of (1−cos kt)/(1−cos t) on that grid with zero omitted is $\ell-\ell²/m$, by averaging $|1+e^{it}+\dots+e^{i(\ell-1)t}|²$ first including zero.

Set a_0=1 and extend a_k evenly. Then a_k=A(k/m) where A is the even extension of $e^{-s}\{s\}(1-\{s\})/s$. This is continuous and absolutely continuous on compact intervals, and its derivative has finite total variation. On (0,1) it is e^{-s}(1−s). On each (b,b+1) for b≥1 its first and second derivatives are O(e^−b), so the jumps also sum. Thus Σ_{k∈Z}|a_{k+1}−2a_k+a_{k−1}|≤Var(A')/m by integrating increments of A' over mesh intervals. Multiplying the Fourier series by x(θ) now gives a bound C/m, so the preceding cosine sum is at most −1+C y/m as claimed.

For every off-circle root use |y|≤C_K n² by analytic MMR and log|1−x y|≤log(1+x|y|). Then S_m≤C_K m by comparison to m Σ_{j≥1}j^{-2} log(1+C_K j²). Also Σ_on y ≤ |Σ_all y|+Σ_off |y| ≤ C_K (r_n+1)n². Hence
$$0=\sum_\alpha S_m(\alpha)\le -d_n + C_K n(1+r_n),$$
forcing r_n≥c_K n when span d_n grows quadratically. The finite expansion case of roots.md gives the same conclusion unless all J_n are one. Gevrey is unnecessary for the linear bound. It gives a separate exponential-growth result and localization in the case Δ≠1.

## A radial and angular refinement

For arbitrary α choose β=α or α^−1 inside the closed disk, β=exp(−h+iθ), h=|log|α||. Put u=|1−β| and z=ρe^{iθ}, ρ=min(|β|,exp(−1/m)). The same regularization argument gives S_m≤2 Re Σ_{k≥1} b_k z^k + C/(m u²) with b_k=ℓ(m−ℓ)/(mk). In fact the logarithm is exactly f_|β|; for |β|>e^(−1/m) replacing δ(|β|) by δ(ρ), δ(v)=(1−v)²/v, only the denominator can worsen the estimate. Its log increases by at most C/(m² u²). The replacement is independent of the choice of mirror.

Compare the series with the Poisson kernel. Set b_0=1 and B(s)={s}(1−{s})/s for s>0, B(0)=1, so b_k=B(k/m). On each [j,j+1], B' and B'' are bounded absolutely up to one-sided limits, with B=1−s on [0,1]. The second difference b_k−2b_{k−1}+b_{k−2} is O(m^−2) unless k−1 is a multiple of m when it is O(m^−1). Summing with weights ρ^k costs O(1/m) since ρ≤exp(−1/m). Including b_1−1=−1/m gives |(1−z)^2 Σ_{k≥0}(b_k−1)z^k|≤C/m. Since |1−z|≥c u, we get
$$ S_m(\alpha)\le -1+\frac{1-|z|²}{|1-z|²}+\frac C{m u²}
       \le -1+\frac{C(h+1/m)}{u²} . $$
For on-circle roots u^−2=y. Analytic MMR gives u≥c/n and |Σ y|=O(n²); hence Σ_all u^−2 ≤ C n²+2Σ_off u^−2. Thus for d_n≥c n²,
$$ \sum_{off}\frac{h+1/n}{u²}\ge c n².$$
But Σ h≤2log M(J_n)≤C n by Jensen and integrality of both endpoints. For u>A/√n the weight sum is ≤(C n+d_n/n)n/A²≤C'n²/A². For u≤A/√n and large n, h≤2u, so each term is O(n). Finally remove off roots with h<ε/n: they have Re y≥|y|/2 if ε is small by the uniform disk gap and y=−1/(log β)^2(1+O(|log β|²)). To control their total weight without further cancellations, group them with the on-circle roots from the start. The inequality for Σ_all u^−2 now reads ≤C n²+C Σ_{h≥ε/n} u^−2 using the sum of real parts. Thus the same weight lower bound holds on h≥ε/n. Choosing A large gives Ω(n) roots with h≥ε/n and u≤A/√n; in terms of α the latter gives |1−α|≤2A/√n. In particular log M(J_n)≥c since Σ h≥c and ≤2log M. If r_n=O(n), the tail u>A/n is also removable: for u≤1/2 weight ≤C/u via h≤2u, and for u≥1/2 sum O(n). Thus Ω(n) such roots within O(1/n) in this case too.

For finite nonconstant F, choose small δ>0. When |q−1|≤δ and |log|q||≤1/n, |X_n|≤2e and |F(q,X_n)|≥1/2 by compactness. Thus the Ω(n) roots in a small fixed sector by discrepancy have h≥1/n. All cases give liminf M(J_n)>1 unless every J_n=1.
