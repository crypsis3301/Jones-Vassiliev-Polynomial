# Round 24. Verification of the upper bound

I reconstructed the proposed estimate from the supplied proof outline and then checked Section 6 of the local Jones jets manuscript against the derivation. Baseline and target are as in [target.md](target.md). This review concerns the upper bound only. It makes no priority claim.

**Verdict.** The factorial, coefficient and strict linear estimates in Section 6 hold, including the extension using the actual target interval. They bound the order of a nonzero polynomial difference. No implication from polynomial identity to knot type follows here.

## Independent derivation

Use the ordinary normalized Jones polynomial of a knot, with integral Laurent coefficients, \(V(1)=1\) and \(V'(1)=0\). For \(V\ne1\) put \(d=\operatorname{ord}_1(V-1)\), \(r=d-1\), \(n=\operatorname{span} V\), \(N=c(K)\). Choose an endpoint \(j\) of maximum \(|j|>0\). Divide \(tV'\) by \(|j|\) and send that endpoint to zero by inversion if needed and a Laurent shift. The resulting \(F\) has degree at most \(n\), order exactly \(r\ge1\), coefficient vector \(v\) with \(|v_0|\ge1\), and \(\|v\|_2\le\|V\|_1\). Thus \(r\le n\), even if differentiation removed a term at the other endpoint. The usual Jones span bound gives \(n\le N\).

Write \(X_{ia}=i^a\) for \(0\le i\le n\), \(0\le a<r\), taking the constant column to be all ones. Applying the first \(r\) powers of \(t\,d/dt\), starting at power zero, shows \(X^Tv=0\). Let \(\Pi=X(X^TX)^{-1}X^T\). With \(u=X^Te_0\), the determinant lemma yields
\[
 \|(I-\Pi)e_0\|^2=1-u^T(X^TX)^{-1}u
 =\frac{\det(X^TX-uu^T)}{\det(X^TX)}=\frac{D_r(n)}{D_r(n+1)}.
\]
Here \(D_r(m)\) is the monomial Gram determinant on \(0,\ldots,m-1\). Removing row zero leaves samples at \(1,\ldots,n\), and translation changes the monomial basis by a unit triangular matrix.

For each entry the polynomial continuation of the sum of powers has forward difference \(m^{a+b}\) and value zero at zero. For \(m<0\) it equals the negative sum over \(m,\ldots,-1\). Each determinant term has degree at most \(\sum_{a=0}^{r-1}(2a+1)=r^2\). At any integer \(h\) with \(|h|<r\), the matrix is a signed sum of \(|h|\) rank-one matrices. Constant invertible row operations make \(r-|h|\) rows vanish there, giving divisibility by \((m-h)^{r-|h|}\). The multiplicities sum to \(r^2\) and \(D_r(r)>0\) by Vandermonde. Cancelling successive factors therefore gives
\[
 \frac{D_r(n)}{D_r(n+1)}
 =\prod_{i=1}^r\frac{n+1-i}{n+i}
 =\frac{(n!)^2}{(n-r)!(n+r)!}.
\]
This includes \(r=n\). Cauchy–Schwarz applied to \(v_0=\langle v,(I-\Pi)e_0\rangle\) proves the factorial lower bound on \(\|V\|_1\). Its logarithm is the sum of \(\operatorname{arctanh}((i-1/2)/(n+1/2))\) over \(1\le i\le r\), at least \(r^2/(2n+1)\).

## Tree bound and constants

The spanning tree expansion used here counts one signed monomial per tree for a connected checkerboard graph. One can also see this by smoothing an edge that is neither a bridge nor a loop. The two terms give deletion and contraction with monomial coefficients, and both graphs stay connected. When only bridges and loops remain the tree is unique and the bracket is a monomial by successively removing curls. Indeed a tree with loops has a leaf vertex or a monogon face, as is seen by taking an innermost loop region if any loops occur and looking for a leaf in its interior tree. Writhe normalization and a change of variable preserve the coefficient bound.

For any connected plane multigraph with \(m>0\) edges, Euler's identity and complementary dual trees allow the choice of a graph with at least \((m+2)/2>1\) vertices. A vertex of degree at most three has between one and three nonloop incident edges. In the class whose first used edge is number \(i\), delete the previous \(i-1\) edges and contract edge \(i\). For nonempty classes the result is connected, with \(m-i\) edges, and trees in the class correspond bijectively to trees of this minor. Retain loops and parallel edges. Induction from \(m=0\) gives at most \(\sum_{i=1}^3\theta^{m-i}=\theta^m\) trees for \(\theta^3=\theta^2+\theta+1\), \(\theta>1\). Empty or absent classes contribute zero.

Let \(f(x)=((1+x)\log(1+x)+(1-x)\log(1-x))/2\), with its continuous endpoint value. Replacing \(n\) by \(N\) decreases the lower bound. Integrating the increasing \(f'=\operatorname{arctanh}\) up to \((r-1/2)/(N+1/2)\), with right endpoints as in Section 6, gives
\[
 (N+1/2)f((r-1/2)/(N+1/2))\le N\log\theta.
\]
Hence \(r<\alpha(N+1/2)+1/2\) for the unique \(f(\alpha)=\log\theta\) on \((0,1)\). Direct decimal evaluation gives \(\theta\simeq1.8392867552141611\) and \(\alpha\simeq0.9671546736667705\). For a rigorous check, the cubic at \(46/25\) equals \(61/25^3>0\), and the exact integer comparison \(246^{246}4^4>230^{250}\) gives \(f(121/125)>\log(46/25)\). Thus \(\alpha<0.968\). Stirling's formula at \(r/N\to x\in(0,1)\), \(n=N\), gives limiting log factorial lower bound per crossing \(f(x)\). This identifies the limiting constant furnished by these two bounds, without claiming sharpness for knots.

## General target

For \(V_K\ne V_P\) write \(d=\operatorname{ord}_1(V_K-V_P)\), \([a,b]\) for the exponent interval of \(V_P\), \(w=b-a\). If \(V_K\) is supported there, \(d\le w\). Otherwise \(\prod_{j=a}^b(t\,d/dt-j)\) annihilates the target, leaves a nonzero polynomial and reduces order by at most \(w+1\). At either outside exponent \(a-k\) or \(b+k\), \(k\ge1\), the absolute multiplier equals \(k(k+1)\cdots(k+w)\), strictly increasing in \(k\). Its maximum is attained at an endpoint of \(V_K\), so the same normalization works even if the interval misses zero. The remaining order is either zero or bounded by the preceding strict estimate. In both cases
\[
 d<\alpha N+w+2<0.968N+w+2 \quad(N>0).
\]
For \(N=0\) the conclusion \(d<w+2\) follows by the same two cases. Thus the limiting bound \(\limsup d/N\le\alpha\) holds uniformly over \(c(P)\le h(N)=o(N)\), as \(w\le c(P)\). For the unknot target the earlier quadratic estimate gives \(d=o(N)\) for subexponential norm and \(d=O(\sqrt N)\) for bounded norm. The argument leaves open the range between logarithmic full growth and linear forcing of polynomial identity.
