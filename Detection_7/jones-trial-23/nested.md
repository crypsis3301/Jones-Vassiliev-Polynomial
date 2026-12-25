# One nested tower suffices for the boundedness test

In [the dichotomy](spectrum.md) the supremum over multiples can be eliminated. Choose **any** growing sequence of positive integers $d_i$ in which every integer divides every sufficiently late term. For instance take $d_i=i!$, so that $Y_{d_{i+1}}(K)$ covers $Y_{d_i}(K)$. For every fixed prime level $r\ge5$,
$$
               \lim_{i\to\infty}b_{r,d_i}(K)=H_r(K)
$$
in the extended reals. In particular even an infinite subsequence of bounded values at each of infinitely many levels, with a common bound across these levels, suffices. No uniformity in how far out the subsequences start is required.

At a fixed level write $B_d=\sum_s c_s z_s^d$ as in [Section 1](spectrum.md), with each $c_s$ positive in the chosen embedding and all $z_s$ nonzero algebraic integers. The $B_d$ are algebraic integers in a single number field. Boundedness of the maximum over embeddings along a subsequence permits only finitely many values there, by bounding the integer coefficients of the minimal polynomials. Fix a value $a$ that occurs infinitely often.

Here is the elementary recurrence step in detail. In a number field containing the $z_s,c_s,a$, choose a prime ideal of residue characteristic $\ell>2$ where all $z_s$ are units. In the local completion choose one positive $m$ with $z_s^m$ sufficiently close to one for every $s$, first using the finite residue group and then powers of $\ell$. Explicitly one can make $|z_s^m-1|_\ell<\ell^{-1/(\ell-1)}$ since the binomial expansion of the $\ell$th power strictly increases the positive valuation in the discrete valuation group. Thus
$$
 f(x)=\sum_s c_s\exp(x\log(z_s^m))-a
$$
is a convergent local power series on $|x|_\ell\le1$, and $f(k)=B_{mk}-a$ for every positive integer $k$. The usual power-series identities here follow by composition inside the convergence radii. Along the infinitely many occurrences of $a$, eventually $m\mid d_i$ and $d_i/m$ tends to zero in this local field, by divisibility by $m\ell^v$ for every $v$. A nonzero convergent power series cannot have distinct zeros accumulating at zero, by factoring out its lowest power and using continuity. Thus $B_{mk}=a$ for every $k\ge1$.

Grouping equal $m$th powers and applying Vandermonde independence including the constant sequence, every $z_s^m$ must be one. No other group can have zero sum of coefficients. It follows that eventually $B_{d_i}=\sum_s c_s$ and that every progression of multiples contains a further progression with this same constant. Therefore $H_r$ equals the maximum over embeddings of its modulus. In the absence of a bounded subsequence the left side tends to infinity, and a finite $H_r$ would have given a bound on a progression containing the entire tail. This proves the assertion.

There is no need to assume any topology beyond the cyclic covers in order to apply this lemma. The use of cofinal divisibility is essential to this proof. The sequence $p^i$ for a single prime is outside its scope.
