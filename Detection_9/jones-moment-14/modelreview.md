# Review of the formal sequence in Note 14A

I used [the Experiment 14 target](target.md), the working [draft](zeros.tex) including its two final sections beginning “A test of what the color identities can force”, and the loop argument in [analytic.inc](analytic.inc). The underlying project snapshot is 9886e08473f894aaa4a4941c458e15037a510631 plus Notes 08–13. The global question is whether every oriented classical knot in the three-sphere with normalized Jones polynomial one is the unknot. The model below settles no case of the knot-realization problem.

## Checks of the displayed argument

Fix an integer \(b\ge2\) before allowing \(n\) to vary. The \(k\)th term of \(D_n-1\) has top exponent \((n+1)k\) and bottom \(-nk\), with respective coefficients \(1\) and \((-1)^k\). Thus for \(n>b\) the span is \((2n+1)(n-1)\) and both ends have modulus one. The one-norm bound follows by submultiplicativity. Both signs in
\[
 X_n-X_j=q^{-n}(1-q^{n+j})(1-q^{n-j})
          =\{n+j\}\{n-j\},\qquad \{a\}=q^{a/2}-q^{-a/2},
\]
are positive. Taking the product gives the earlier factorial ratio in the draft as well as the revised falling-factorial formula. In the latter the second factor \(\{n-1\}_k\) has a factor \(\{0\}\) when \(k\ge n\). The examples and Fact 0 of [Garoufalidis–Lê, §§2.2–2.3](https://arxiv.org/pdf/math/0309214#page=8) therefore apply directly, allowing their common root variable. The shift by \(b\), multiplication by a geometric sequence and pointwise finite summation are legitimate. An alternative using only integer powers of \(q\) takes \((q;q)_m\) and its reciprocal each extended by zero for \(m<0\). The first-order recurrences hold across \(m=-1\) for the reciprocal, and for the factorial after multiplying its recurrence by \(1-q^{m+1}\). This also avoids any need to divide by a negative factorial.

The grid follows from \(X_n=X_1\) there. Every term with \(k\ge b\) in \(D_n(e^w)-1\) vanishes through order \(3b-1\), since each difference is \((n^2-j^2)w^2+O(w^4)\). In particular the first derivative and the second moment vanish. With independent \(t=q^n\) only \(k\le m\) occurs at order \(m\) in \(w\), giving a symmetric Laurent polynomial of radius at most \(m\). The zeroth coefficient is one. Substitution \(t=e^{nw}\) is exact at each order. This is consistent with the loop identity for \(\Delta=1\). The pole argument in [analytic.inc](analytic.inc) requires \(\Delta\ne1\).

The complex disk bound is valid by a geometric series of ratio at most \(C\log n/\sqrt n\). For folded roots near one, \(|\log\beta|\le 2u\) and taking either sign recovers the original root. Hence \(u\ge(\log n)/(4n)\) eventually. Compact-uniform convergence on the scaled plane allows every *fixed* disk. It gives no uniform convergence on the whole plane.

I checked the sign in the weighted estimate directly. Multiplying the two normalized linear factors of a root gives \(1+y(q+q^{-1}-2)\) with \(y=-\alpha/(1-\alpha)^2\). At a grid point this is \(1-x(t_j)y\), and expanding the logarithm gives the positive coefficient \(2(1-\cos kt_j)/k\) of \(\Re\beta^k\). Removing the zero grid point subtracts \(\ell^2/m\) from \(\ell\). The second-difference bound follows by summing the order \(m^{-1}\) jumps at multiples plus the order \(m^{-2}\) smooth terms against \(\rho^k\), with \(\rho^m\le e^{-1}\). Replacing \(r\) by \(\rho\) increases the scaled denominator by \(O(m^{-2})\), and \(e^{1/m}(1-r^2)\le1-r^2+O(1/m)\) gives the stated coefficient one. For \(h<\eta/n\) the identity for \(1-\Re y/|y|\) gives the positive real part required for absorption. All hypotheses for the weight proposition are thus present. For the upper bounds use \(1-r^2\le 2u\) and \(1-r^2\le 2h\) separately. This proves both displayed lower rates \(\Omega(n\log n)\) and \(\Omega(\log^2 n)\) as written.

## Recheck of the added sector and radial-tail arguments

The revision adds “The full order of growth in the formal model” and “A bound on the radial tail”. The shorter sector proof there is sound. The ratio \(4e/30\) gives a geometric tail below one starting at \(b=2\), and the angular argument uses \(e^{-ik\theta_\alpha}\) for both exterior and interior roots under the Fourier convention \(\int F(t)e^{-ikt}dm\). Removing the radial multiplier costs at most \(k\sum h\). Thus a fixed positive fraction of all roots has \(h>1/n\). The Jensen calculation below verifies the exterior conclusion and also gives the matching interior count. I retain the independent Poisson proof of the lower bound as an alternative.

## Stronger rates available in this model

For every fixed \(b\) one in fact has \(\log M(D_n)\asymp n\). Moreover there are fixed \(0<a<A\) and \(c>0\) such that at least \(cn^2\) roots satisfy \(a/n\le\log|\alpha|\le A/n\), and at least \(cn^2\) satisfy \(-A/n\le\log|\alpha|\le-a/n\), for every sufficiently large \(n\). These are the full possible orders under the displayed degree and mass bounds. Multiplicities are counted.

Put \(N=n-1\) and \(A_n(z)=z^{(n+1)N}D_n(1/z)\). This polynomial has value one at zero. Its term with index \(k\) is
\[
 z^{(n+1)(N-k)}(1-z)^k
 \prod_{j=1}^k (1-z^{n-j})(1-z^{n+j})
\]
for \(k=0,b,\ldots,N\). On each disk \(|z|\le r<1\) the products are bounded above and away from zero, since the exponents in each product are distinct positive integers. The sum of earlier terms divided by the last is \(O_r(r^{n+1})\) by a geometric series. Consequently
\[
 n^{-1}\log|A_n(z)|\longrightarrow\log|1-z|\qquad (|z|<1).
\]
Write \(dm=dt/(2\pi)\) and \(F_n(t)=n^{-1}\log|A_n(e^{it})|\). The signed measures \(F_n\,dm\) have bounded total variation, since the positive parts are uniformly bounded by the one-norm estimate and the means are nonnegative by Jensen. Let \(\mu\) be any weak limit along a subsequence. The Poisson majorant of the logarithm of a polynomial gives
\[
  P[\mu](z)\ge\log|1-z|=P[g\,dm](z),
  \qquad g(t)=\log|1-e^{it}|.
\]
The equality also follows by taking radial limits in the logarithmic series. Testing the positive harmonic difference against nonnegative continuous functions and letting the radius increase to one gives \(\mu\ge g\,dm\). On the open arc \(I=\{|1-e^{it}|<1/16\}\), each summand of \(D_n-1\) has modulus at most \(4^{-k}\), so \(F_n\to0\) uniformly there and \(\mu|_I=0\). Since \(\int g\,dm=0\),
\[
 \liminf_n n^{-1}\log M(D_n)\ge -\int_I g\,dm>0.
\]
Indeed every subsequence realizing the lower limit has a further weak limit as above. The opposite order bound is immediate from the mass.

For the two root counts apply Jensen also to \(B_n(z)=(-1)^N z^{nN}D_n(z)\), again one at zero. Its terms up to sign have the same displayed form with \(n+1\) in the outside exponent replaced by \(n\). At radius \(r=e^{-L/n}\), for fixed \(L\ge2\) and sufficiently large \(n\), the product is bounded by
\[
 \exp\!\left(\sum_{m\ge1}r^m\right)\le e^{n/L}.
\]
Both polynomials thus have modulus at most \(n e^{n/L}\max(|1-z|,e^{-L})^N\). The circular mean of \(\log|1-re^{it}|\) is zero. Truncating below at \(-L\) raises the mean by \(O(e^{-L})\) uniformly for \(r\ge1/2\), since \(|1-re^{it}|\ge c|t|\) on \([-\pi,\pi]\). Jensen gives separately for each sign
\[
 \sum_{\pm\log|\alpha|>0} (h-L/n)_+
 \le \log n+n/L+O(ne^{-L}).
\]
The untruncated sums both equal \(\log M(D_n)\), since both extreme coefficients have modulus one. The contribution to either untruncated sum from \(h>2L/n\) is at most twice the last bound. Choose fixed \(L\) large enough that this is below half the linear lower bound eventually. The roots with \(h<a/n\) contribute at most \(2an\) by the degree. Choosing fixed \(a\) small leaves a positive multiple of \(n\) from roots contributing at most \(2L/n\) each. This proves the two counts with \(A=2L\).

These rates exclude even a sublinear log measure or a subquadratic number of displaced roots deduced solely from the verified formal data and any fixed initial stretch of trivial colors. They leave open stronger hypotheses linking the polynomials of actual knots to their diagrams. No varying-prefix statement, knot counterexample, exclusion against the frozen object tests, or growth rate for prime exceptions follows from this example.

## A falsifiable experiment on actual cables

Test this inequality for every classical knot \(K\) and each \(n\ge3\), starting with \(n=3\),
\[
 M(J_n(K))^2\ \le\ E(K)^{n-1},\qquad
 E(K)=[q^0]V_K(q)V_K(q^{-1})=\sum_i \big([q^i]V_K(q)\big)^2 .
 \tag{*}
\]
Here the sum means the squares of the individual coefficients. The right side is the squared coefficient norm of \(n-1\) copies of the ordinary polynomial in independent variables. The experiment asks whether projecting the \(n-1\) actual zero-framed parallel strands to their highest color admits this bound on the logarithmic mean. The exponent is fixed in advance. This is a proposal, with no known argument in this review that projection is contractive.

* **First test.** Use the framed unreduced bracket, with empty diagram one. For the zero-framed two-parallel \(C_2\), the Chebyshev relation gives \(\langle C_2\rangle-1=[3]J_3\), where \([3]=1+q+q^{-1}\) has Mahler measure one. Thus the left side at color three can be measured directly from this actual cable. Prioritize nonalternating knots with very small \(E\) and families sharing the same ordinary polynomial. Compute integer coefficients and first check \(\|(1-q^n)J_n\|_2^2\le E^{n-1}\), a sufficient certificate by Jensen. A failed certificate is inconclusive. For these cases use algebraic root isolation to compare the exact product of exterior moduli, squared and including the leading coefficient squared, against \(E^{n-1}\). One strict reverse inequality on a genuine knot refutes (*), even when its ordinary polynomial is nonconstant.
* **Pilot checks.** For nontrivial torus knots \(T_{s,t}\), take coprime \(s,t\ge2\) after mirroring. [Morton's formula as given by Hikami, (5)](https://arxiv.org/pdf/math/0403224#page=2) makes \((1-q^n)J_n\) up to a monomial and sign a difference of two sums of \(n\) monomials. In each sum exponents differ as values of \(st r^2-(s\pm t)r\) on a grid of step one. A collision at distinct \(r,r'\) would require \(r+r'=(s\pm t)/(st)\), a noninteger. Opposite signs can only cancel. Thus the squared coefficient norm is at most \(2n\). At \(n=2\) the four exponents in (5) are distinct since the two cross differences between the two sums, after removing the common \(st/4\), are \(1\pm s\) and the two same-index differences are \(1\pm t\). Hence \(V\) cannot be a monomial, so \(E\ge3\) by integrality and \(V(1)=1\). Now \(2n\le3^{n-1}\) for \(n\ge3\), proving (*) on this family.
* **An exact small check with cancellations.** For the [figure-eight formula](https://arxiv.org/pdf/1102.3530#page=4), start with \(P=J=1\) and replace \(P\gets P(X_n-X_j)\), then \(J\gets J+P\), for \(j=1,\ldots,n-1\). Integer convolution gives \(E=5\). For \(3\le n\le10\), respectively, the values of \(\|(1-q^n)J_n\|_2^2\) are \(10,16,34,44,90,132,238,372\), all below \(5^{n-1}\). Dropping the cyclotomic multiplier would already lose this sufficient certificate at \(n=3\), where \(\|J_3\|_2^2=27\).

**Success criterion and gap.** A proof at color three for every knot would force \(M(J_3)=1\) for every unit, hence all roots on the circle. Their strictly positive \(y\)'s contradict the vanishing moment unless there are none. Normalization then gives \(J_3=1\). By the production implication in [Note 14A](zeros.tex) this would exclude a finite nonempty prime exception set and force the lower rate \((\log 2)/4\) if there is any nontrivial unit. A proof for unbounded colors per knot would force all colors one for every unit by Theorem A. Neither conclusion alone proves unknot detection. The model with \(b=2\) fails (*) already at \(n=3\), since \(D_3\) has positive span and zero moment while \(E=1\). The missing input is a bound that uses the joint geometry of the ordinary knot and its actual parallel cable. The pilot checks provide no such estimate for arbitrary diagrams.
