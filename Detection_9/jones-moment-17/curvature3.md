# Curvature at the determinant for three rational tangles

This addresses the three-leaf case in the [global detection project](target.md), using the conventions of [free](free.md). For a knot with nonzero determinant put
\[
 \mathcal C(K)=\left.\frac{d^2}{d\theta^2}\log |V_K(-e^{i\theta})|\right|_{\theta=0}.
\]
For determinant one, this is the coefficient of \(\theta^2\) in \(|V_K(-e^{i\theta})|^2\), since the latter function is even and has constant term one.

**Claim.** Let \(K\) be the vertical trace of a stack of three marked rational tangles \(R_i\), with arbitrary vertical twists allowed. Let \(p_i\) be the absolute value of the through coefficient of \(R_i\) at the determinant point. If all \(p_i\ge2\) and \(\det K=1\), then
\[
 \mathcal C(K)>\frac{67321}{3240000}(p_1p_2p_3)^2>0.
\]
In particular such a knot cannot have ordinary Jones polynomial one. The sign and size of this derivative are needed to use the [four-point gluing identity](../jones-moment-11/approximation.tex#L1350) recursively. Ordinary nontriviality alone for nontrivial Montesinos knots already follows from [Stoimenow, §4.2](https://stoimenov.net/stoimeno/homepage/progs/ntrivodd.pdf#page=16).

## Phase of one rational tangle

Take \(x=e^{i\theta}=-A^{-4}\), \(d=2\sin(\theta/2)=-A^2-A^{-2}\), \(s=d^2\), \(v=1-s\). Write the tangle as \(aI+bE\), \(Y=|a|^2\). At \(\theta=0\) the pair \((a,A^2 b)\) is a primitive integer pair \((p,r)\) up to common phase. Choose the sign so \(p>0\) whenever the first entry is nonzero. We only use such inputs. Put
\[
 \lambda=\frac{a+db}{a}=1+(x-1)\frac{A^2 b}{a},
 \qquad h=\frac{\log\lambda}{i\theta},
 \qquad z=\frac rp .
\]
Use the logarithm vanishing at zero. The ratio \(A^2b/a\) is a real-coefficient rational function of \(x\), as follows by applying the generators \(U,L\) in [free](free.md#L33) and their inverses, starting with a matching. In particular \(h(-\theta)=\overline{h(\theta)}\). Since a rational tangle has reflected norm \(P=1\),
\[
 |\lambda|^2=v+s/Y,\qquad
 h=z+i\theta A_1+\theta^2 c+O(\theta^3),
 \qquad A_1=\frac{1-p^{-2}}2,\qquad c\in\mathbb R .
\]
A vertical half twist multiplies \(\lambda\) by \(x\), so adds one to \(h\) and preserves \(c\) and \(Y\). Under quarter-turn \(S\), interchange \(a,b\). The new multiplier is exactly \(1+s/(\lambda-1)\). For \(z\ne0\), expanding first with \(h\) as an indeterminate near \(z\) gives
\[
 h_S=-\frac1h+\frac{i\theta}2(1-h^{-2})
      +\frac{\theta^2}{12}\left(h-\frac5h+\frac4{h^3}\right)
      +O(\theta^3).
\]
Indeed \((e^{i\theta h}-1)^{-1}=1/(i\theta h)-1/2+i\theta h/12+O(\theta^3)\) and \(s=\theta^2-\theta^4/12+O(\theta^6)\). Taking the quadratic coefficient gives
\[
 c_S=\frac{c}{z^2}+\frac{A_1^2-A_1}{z^3}
    +\frac{z-5/z+4/z^3}{12},
 \qquad
 c=z^2 c_S-\frac{(1+3/p^4)/z+z^3-5z}{12}.
\]

We obtain the uniform bound \(|c|\le p/12\). For \(p=1\) the tangle is a vertical braid by rational tangle classification, so \(h\) is constant. For \(p\ge2\) use vertical twists to arrange \(1\le|r|\le p/2\). The quarter-turn has first coordinate of magnitude \(|r|\), so the induction applies to it. If \(|r|=1\), then \(c_S=0\) and the absolute value of the remaining numerator is \(|p-5/p+4/p^3|\le p\). If \(|r|\ge2\), write \(w=|z|\le1/2\). Then \(0\le5w^2-w^4\le5/4\), so \(|1+3/p^4+w^4-5w^2|\le 1+3/p^4\). Hence
\[
 12|c|\le p w^3+(1+3/p^4)p/|r|
 \le p(1/8+19/32)<p .
\]

We also need \(Y=p^2(1-\sigma^2\theta^2+O(\theta^4))\) with \(0\le\sigma^2\le p^2/4\). To check this, twist to \(0<r<p\) for \(p\ge2\). The subtractive Euclidean algorithm reversed gives the pair from \((1,0)\) in at most \(p\) additions using the two shears at \(x=1\). The corresponding marked rational tangle agrees up to framing by [Sikora, §2.1 and Corollary 19](https://arxiv.org/pdf/2005.08162#page=15). For general \(x\) these shears act as
\[
 (a,\beta)\mapsto(a,a+x\beta),\qquad
 (a,\beta)\mapsto(x^{-1}a+\beta,\beta)
\]
up to phases. Thus \(a\), after a phase, has nonnegative Laurent coefficients of sum \(p\) and exponent range at most \(p\). Dividing the coefficients by \(p\) gives a probability distribution. Its variance is \(\sigma^2\) by multiplying its characteristic function by the conjugate, and the mean squared distance to the midpoint of the range is at most \(p^2/4\). For \(p=1\) use \(\sigma=0\).

## The three-leaf trace

Let
\[
 D=\prod_i p_i,\quad L=\sum_i p_i^{-2},\quad
 B=\sum_i z_i,\quad F=\sum_i c_i .
\]
Absorb any additional vertical twists into one tangle. The reduced bracket is \((\prod_i a_i)(\prod_i\lambda_i-v)/d\), by the trace of \(I,E\) and multiplicativity of \(a,a+db\). Writhe corrections have modulus one. Write \(\prod_i\lambda_i=\rho e^{i\phi}\). Then
\[
 \rho=1-\tfrac12(3-L)\theta^2+O(\theta^4),
 \qquad \phi=B\theta+F\theta^3+O(\theta^5),
 \qquad
 |V_K|^2=\frac{\prod_iY_i}{s}
       \left((\rho-v)^2+4\rho v\sin^2(\phi/2)\right).
\]
At \(\theta=0\) the determinant is \(D|B|\). The equality \(DB=\pm1\) forces the \(p_i\) to be pairwise coprime since \(DB=\sum_i r_i\prod_{j\ne i}p_j\). Since \(1/s=\theta^{-2}+1/12+O(\theta^2)\), expansion now gives the exact formula
\[
 \mathcal C(K)=
 \frac{D^2}{4}(1-L)^2+2D^2 B F
   -\sum_i\sigma_i^2-\frac{5-L}{2}+\frac{1-B^2}{12}.
\]
Substituting the two single-tangle bounds yields
\[
 \frac{\mathcal C(K)}{D^2}>
 \frac{(1-L)^2}{4}-\frac{\sum_i p_i}{6D}
       -\frac{\sum_i p_i^2}{4D^2}-\frac5{2D^2}.
\]
After sorting the pairwise coprime \(p_i\ge2\), they dominate \((2,3,5)\) coordinatewise. Thus \(L<1\), and the right side is increasing in each \(p_i\) since \(p_i/D\) is the reciprocal of the product of the other two. At \((2,3,5)\) it equals \(67321/3240000\), proving the claim.

As checks, I ran the recurrence with exact rational arithmetic for every coprime \(1\le r<p<150\). All satisfied \(|c|\le p/12\). For \(p_i=2,3,5\), \(r_i=1\) and one negative vertical twist, \(B=1/30\), the cubic coefficients are \(0,-10/81,-42/125\), and \(\sigma_i^2=(p_i^2-1)/12\) by the geometric sums. The formula gives \(\mathcal C=48\).

The argument is local to three leaves. A full detection argument still needs control of all gluing steps and an extension beyond trees to general knots. I claim no strict exclusion against the [frozen comparison](target.md), no change of attainable crossing numbers or reduced mod-two Khovanov ranks, and no bound on the number of prime units through \(N\) from this calculation alone.
