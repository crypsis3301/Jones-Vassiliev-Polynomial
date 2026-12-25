# Review of the global visibility ratio

**Verdict.** The proposed ratio law and the cubic sampling refinement hold under the supplied bound on reduced torsion. The logarithmic refinement at one prime holds as well. A sufficient explicit threshold is \(n\ge 10^7 N^3\). This is a sufficient exponent, with no optimality claim. The argument gives no upper bound on the number of prime Jones units.

I reviewed [quantum.md](quantum.md), the last section of [cut-target.md](cut-target.md), [transfer.tex, §§8–12](../jones-moment-03/transfer.tex) and [jones-intervals.tex, §§1–2, 4 and 6 at 1cef0bf](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/1cef0bf04425265b9c0c4023190469d831350e9f/Detection_6/jones-intervals.tex). I assume the half-quantum jumps in the reduced mod-two splitting are bounded by \(68\sqrt{c(K)}\). This review concerns the consequences of that estimate. It leaves the proof of the separator theorem to the separate review.

## Statement and inputs

Count all oriented knot types by minimum crossing number \(c(K)\). Write \(q\) for the number of oriented nontrivial prime types with \(V_K=1\). Let \(X\) be the half-quantum row of a uniform reduced mod-two homology generator, \(S=\operatorname{Var}X\), and \(D_n=\sum_{i=1}^n(X_i-X'_i)\) with independent draws. Use
\[
 Q(t)=V_K(t)V_K(t^{-1}),\qquad
 p_n=\Pr([t^{D_n}]Q^n\ne0),\qquad y=np_n^2,\qquad w=y^\beta e^{-y}.
\]
Take any integral \(s=s(N)\to\infty\), \(s/N\to0\), and any common integer \(n=n(N)\ge10^7N^3\) in the two sums. For each \(0\le\beta\le1\), set
\[
 R_N(\beta)=\frac Ns\frac{\sum_{N-s<c(K)\le N} w(K)}
                              {1+\sum_{0<c(K)\le N}w(K)} .
\]
Its lower limit is \(\max(q-\beta,0)\) for finite \(q\), with convergence in natural density, and it diverges to infinity for infinite \(q\). At \(q=1\), \((\log N)R_N(1)\) has lower limit and density limit one. The logarithm is natural.

The topological inputs from the cited sections are the reduced splitting and rank-one unknot detection, the tensor and mirror identities for the rows, oriented prime decomposition, genus additivity and Lackenby's crossing inequality. In detail, the all-\(A\) and all-\(B\) counts satisfy \(s_A+s_B\le c+2\) by switching a spanning tree first. The cube bound at height \(i\) is \(\min(s_A+i,s_B+c-i)\) circles. The reduced quantum range thus has length at most \(c+s_A+s_B-2\le2c\). Both the row span and the Jones span are at most \(c\). The nontrivial rank \(h\) is odd and at least three. One survivor and \((h-1)/2\) disjoint pairs in distinct rows give maximum row mass at most \(2/3\). Hence \(1/6\le S\le N^2/4\) through cost \(N\), using \(2S=\mathbb E(X-X')^2\). Connected sum adds variances. A signed Jones monomial must be one by evaluation and differentiation at one, so a unit factors exactly into prime units.

## Coefficients along progressions

I checked the determinant argument used to suppress the nonunits. For a polynomial \(P\) of degree \(D>0\) with \(P(0)\ne0\), let \(R\) be its monic squarefree part of degree \(k\), \(T=tRP'/P\), \(c_m=[t^m]P^n\) extended by zero. Assume the support indices together with \(r\ge1\) have gcd one and \(n\ge r^2\).

First every residue mod \(r\) occurs in \(P^n\). For a primitive \(r\)-th root \(\omega\), the rotations \(P(\omega^i t)\) are pairwise nonproportional. In a minimal dependence of \(u+1\) of their \(n\)-th powers, divide their bases by the common gcd. The new bases \(A_i\) all have the same degree \(b'>0\). The determinants of the first \(u\) Euler derivatives, starting at order zero, on the subsets of \(u\) powers are proportional and nonzero. Indeed one can triangularize independent polynomials to distinct lowest exponents, giving a nonzero leading Vandermonde. At each root omit a base nonvanishing there. The common determinant is divisible by \(\prod_i A_i^{n-u+1}\) since each derivative of order at most \(u-1\) removes at most \(u-1\) factors. Its degree is at most \(unb'\), whereas \((u+1)(n-u+1)>un\) as \(u<r\). Thus rotation powers are independent, and a missing residue would contradict this by the roots-of-unity filter.

The recurrence is
\[
 \sum_{l=0}^k((j-l)R_l-nT_l)c_{j-l}=0 .
\]
Its forward coefficient \(jR_0\) precludes \(k\) consecutive zeros inside \([0,nD]\). Over \(\mathbb C(x)\) form vectors indexed by the roots \(a\) of \(P\),
\[
 v_h(a)=\sum_m c_m a^{m-h}/(m-h-x).
\]
They solve the recurrence at \(j=x+h\). Substitution leaves a term proportional to \(R(a)\) and the old recurrence grouped by \(m+l\). The invertible semilinear shift is \(v_h(x)\mapsto\operatorname{diag}(a^{-1})v_h(x+1)=v_{h+1}(x)\).

If the progression vectors failed to span, specialize a nonzero annihilator at a generic nonintegral \(x=z\), giving coefficients \(\alpha_a\). The resulting sequence indexed by \(j\ge0\) is a zero sum of \((a^{-r})^j\) times rational functions of \(j\). For each distinct base its grouped multiplier vanishes identically. Indeed, clear denominators and apply high powers of shift minus each other base, killing those polynomial multipliers and preserving the degree of any nonzero remaining multiplier. At the poles \(j=(m-z)/r\) we obtain \(\sum_{a^{-r}=\lambda}\alpha_a a^m=0\) for each occupied \(m\). Within a group, division by a fixed root to the power \(m\) leaves distinct \(r\)-th roots of unity. All residues occur, forcing all coefficients to vanish. This proves spanning. Dependence among the first \(k\) vectors would propagate by shift by \(r\), contradicting spanning.

With \(H=(k-1)r\), impose the recurrence for offsets \(k,\ldots,H\) and the \(k\) zero observations at offsets \(0,r,\ldots,H\) on \(H+1\) variables. Forward substitution gives recurrence dimension \(k\). The preceding independence makes the square determinant nonzero. Only \(H-k+1\) rows depend on \(x\), each affinely. Every all-zero observed block in range gives a root at its starting integer, since the full coefficient segment is nonzero. Thus at most \((k-1)(r-1)\) starts are bad. Each nonzero observation covers at most \(k\) possible blocks, so any in-range progression of length \(L\) has at least \((L-(k-1)r)/k\) nonzero coefficients. This includes the cases \(k=1\), \(r=1\) and the trivial short progressions.

## Cubic sampling and the number of diagrams

Each positive draw first chooses a generator pair with probability \(2/h\) per pair or the survivor with probability \(1/h\). Retain an independent fair bit in every pair. The positive jump masses total at least \(2/3\), with jumps at most \(69\sqrt N\). If one jump has mass at least \(1/3\), use its bits and call its length \(d\). Otherwise some \(j\ge2\) has \(j\)-th largest mass at least \(1/(6(j-1)^2)\), since the sum of these thresholds is less than \(1/3\). Two of the first \(j\) jumps have distance \(1\le d\le69\sqrt N/(j-1)\). Each selected mass is at least
\[
 p_0=d^2/(6\cdot69^2 N).
\]

In the two-jump case let \(A,B\) count the two classes among the \(n\) positive draws. Match \(J=\min(A,B)\) disjoint pairs using only the labels. In each match reveal whether bits are opposite. When they are opposite, the remaining choice has step \(d\). Reveal all other bits, including the negative draws. The number of retained bits \(M\) given the labels is \(\operatorname{Bin}(J,1/2)\). Given all the revealed data, the sum has law \(z+d\operatorname{Bin}(M,1/2)\) for a fixed integer \(z\).

The following direct bound avoids a large-deviation estimate. For \(U\sim\operatorname{Bin}(l,p)\), integrating its generating function on \([0,1]\) gives \(\mathbb E(1+U)^{-1}\le ((l+1)p)^{-1}\). Therefore
\[
 \mathbb E\frac1{M+1}
 \le 2\mathbb E\frac1{J+1}
 \le 2\mathbb E\left(\frac1{A+1}+\frac1{B+1}\right)
 \le \frac4{(n+1)p_0}.
\]
Only the binomial marginals of \(A,B\) are needed. This bound also holds for the single popular jump. The central binomial peak is at most \(1/\sqrt{M+1}\) by the even and odd central coefficient recurrences. Thus its expectation is at most \(2\cdot69\sqrt{6N/n}/d\).

For a nonunit let \(b=\operatorname{span} V_K>0\), \(g\) the gcd of the exponents in \(Q\), \(\ell=\gcd(d,g)\) and \(r=d/\ell\). The extremes \(\pm b\) occur. In \(Q=t^{-b}P(t^\ell)\) the support gcd of \(P\) equals \(g/\ell\), coprime to \(r\), and \(k\le2b/\ell\). Also \(n\ge r^2\). The event \(\ell\mid D_n\) is fixed by the revealed data. Its probability is at least \(1/\ell\) by the collision inequality for two identically distributed sums modulo \(\ell\).

On this event clip the conditional law to \([-nb,nb]\). Each nonempty positive superlevel set in the transformed coordinate \((D_n+nb)/\ell\) is a progression of step \(r\), by unimodality. Integrate the coefficient bound over levels, then average. The unconditional clipping loss is at most \(N^2/n\) by Chebyshev. The resulting inequality is
\[
 \ell k p_n\ge 1-\frac{N^3}{n}
       -4\cdot69\sqrt6\,\frac{N^{3/2}}{\sqrt n}>\frac34
       \qquad(n\ge10^7N^3).
\]
Here the peak penalty before bounding is \(\ell(k-1)r\) times the mean peak, at most \(2bd/\ell\) times that peak. Consequently \(p_n>3/(8b)\).

The labelled-diagram estimate alone would leave a logarithm at this index. For \(v\ge2\) crossings take an embedded spanning tree rooted at a corner. The plane tree costs at most \(4^{v-1}\) choices by its contour word. Insert \(2v+2\) ordered stubs in its \(2v-2\) corners, at most \(2^{4v}\) choices by weak compositions. Outside a regular neighborhood of the tree the edges are a noncrossing matching in a disk, at most \(4^{v+1}\) choices. This also handles loops and multiple edges. Opposite half-edges continue through a crossing. Overpasses and an orientation of the single circuit cost at most \(2^{v+1}\) choices. Thus the through-\(N\) count is \(O(2^{9N})\). Since \(y\ge9n/(64N^2)\) and \(w\le C e^{-y/2}\) uniformly for \(0\le\beta\le1\), all nonunits together contribute \(O(e^{-n/(16N^2)})\).

## Unit weights

For a nontrivial unit, Fourier inversion gives \(p_n=\int\phi(u)^n\,du/(2\pi)\) on the circle with \(\phi=|\mathbb E e^{iuX}|^2\). Since \(1-\phi\le S u^2\), the integrand is at least \(1/2\) on \(|u|\le1/\sqrt{2nS}\). Hence \(y\ge1/(8\pi^2 S)\).

For an upper bound valid at all indices, expose the pair labels in all \(2n\) signed draws. Relabel bits on negative draws so every step is positive. Among subsets of the \(M\) retained bits, those yielding a specified total form an antichain. A random permutation chain meets it at most once, giving conditional probability at most the central binomial peak. Now \(M\sim\operatorname{Bin}(2n,(h-1)/h)\). The reciprocal estimate above and Cauchy–Schwarz imply \(y\le3/4\).

A jump \(d\le69\sqrt N\) has mass \(\theta\ge 2/(207\sqrt N)\) among all endpoints. The mixture gives
\[
 |\mathbb E e^{iuX}|\le 1-\theta(1-|\cos(du/2)|).
\]
Off arcs of radius \(1/N\) around \(2\pi\mathbb Z/d\), the distance of \(du\) from \(2\pi\mathbb Z\) is at least \(d/N\). Consequently \(\phi^n\le e^{-c n/N^{5/2}}\), uniformly \(o((nS)^{-1/2})\) since \(n/N^{5/2}\ge10^7\sqrt N\). For a fixed nontrivial unit factor \(P\), one can instead use any one of its positive jumps, since \(\phi\le\phi_P\). This needs only a fixed number of arcs and gives tail \(e^{-c_Pn/N^2}\).

Each translated arc contributes at most \(\sqrt\pi/(2\sqrt{nS})\). Indeed twice the translated periodic tent \((1-N|u|/2)_+\) majorizes its indicator. Both the tent and \(\phi^n\) have nonnegative Fourier coefficients by autocorrelation and the difference law. Their integral product is maximized at translation zero. On the central support \(|u(X-X')|\le2\), so \(1-\phi(u)\ge4Su^2/\pi^2\), giving the bound by Gaussian integration. Altogether, with absolute constants uniform for \(0\le\beta\le1\),
\[
 c S^{-\beta}\le w\le C\min(1,(N/S)^\beta),\qquad
 w\le C_P S^{-\beta}\quad(P\mid K)
 \tag{1}
\]
for all sufficiently large \(N\), with threshold allowed to depend on \(P\) in the last estimate.

## Finite prime sets

The case \(q=0\) follows directly from the nonunit estimate. For a positive finite list write \(v\) for the multiplicities, \(m=\sum v_i\), \(a_i=c(P_i)\), \(t_i=S(P_i)>0\), \(S(v)=\sum t_i v_i\), and \(G(v)\) for the gcd of the occupied row differences of all active prime factors. The finite-list Fourier integral for \(v\ne0\) has \(G(v)\) common maxima. Only finitely many active sets occur. Away from fixed small arcs around those maxima a factor present to power at least \(n\) has modulus bounded strictly below one uniformly. In each arc the log integrand is \(-n S(v)u^2+O(nm u^4)\) in local coordinates, bounded above by \(-nS(v)u^2/2\). Rescaling by \(\sqrt{nS(v)}\) makes the fourth-order error \(O(z^4/(nm))\) on bounded \(z\). The tail \(O(\rho^n)\) for \(\rho<1\) stays \(o((nN)^{-1/2})\). Thus uniformly through budget \(N\),
\[
 y=(1+o(1))G(v)^2/(4\pi S(v)).
 \tag{2}
\]

Here is my check of the short-window argument, where subadditivity alone would not permit differencing two asymptotic equivalents. Let \(F_N=\{v:c(v)\le N\}\) and \(\mathcal H=\overline{\operatorname{conv}}(\{0\}\cup\{v/c(v):v\ne0\})\). We have \(2m\le c(v)\le\sum a_i v_i\). Thus the body is bounded with nonempty interior. All vectors in \(F_N\) lie in \(N\mathcal H\), and each compact subset of its unscaled interior eventually has every lattice point in its \(N\)-dilate admitted. To see this, cover the compact set by a finite hull shrunk slightly toward zero, using small surrounding simplices with vertices approximated from the convex hull. Floor each coefficient of its generators in the dilated representation. The residual vector is integral, nonnegative and bounded, so fits in the spare budget.

For a full-dimensional closed polyhedral cone \(D\) in the orthant set \(f(N)=|F_N\cap D|^{1/q}\), \(a=\operatorname{vol}(\mathcal H\cap D)^{1/q}\). Interior inclusion and lattice sums give \(f(N)/N\to a\). Thicken by \([0,1)^q\) and translate the sum of two thickened sets by an integer \(t\) with \(t+[0,1]^q\subset D\). Every carry has cost at most \(C_D=\max_{e\in\{0,1\}^q}c(t+e)\) after translation. Brunn–Minkowski now gives
\[
 f(N)-f(N-h)\ge f(h-C_D)=(a+o(1))h
\]
uniformly for \(N\ge h\to\infty\).

For the upper estimate in density fix \(0<\delta<a\). All increments of length \(h\) exceed or equal \((a-\delta)h-aH\) for a fixed \(H\). Among endpoints through \(X\) with backward slope greater than \(a+\eta\) over some length at least \(M\ge H\), take the rightmost, keep its witnessing interval and discard the covered endpoints. Repeat. These disjoint half-open intervals have total length \(T\) at least the number of exceptional endpoints. At most \(X/M+1\) intervening gaps remain, so
\[
 f(X)-f(0)\ge(a+\eta)T+(a-\delta)(X-T)-aH(X/M+1).
\]
Take \(X\to\infty\), then \(M\to\infty\), then \(\delta\downarrow0\). Since \(s(N)\to\infty\), exceptional slopes for the given windows have density zero. Factoring the difference of \(q\)-th powers gives lower limit and density limit \(q\,\operatorname{vol}(\mathcal H\cap D)\) for interval counts in \(D\) divided by \(sN^{q-1}\).

For \(q\ge2\), interval points \(v/N\) stay away from zero since \(m>(N-s)/\max_i a_i\). In directions bounded away from coordinate faces they approach the radial endpoints uniformly. Indeed the gauge of the body is convex and finite on the positive orthant, hence continuous there. A subsequential limit short of the endpoint would be interior, contradicting compact inclusion at budget \(N-s\). Partition directions into finitely many small polyhedral cones. The boundaries carry \(O(N^{q-1})\) lattice points. Near the coordinate faces the limiting cone volume can be made arbitrarily small, permitting omission for the density estimate, and nonnegativity permits omission for the lower bound. Refining the other cells therefore gives the same lower-limit and density statements for nonnegative continuous weights with measure \(\mu\), the pushforward of \(q\,dx\) on \(\mathcal H\) to radial endpoints.

Let \(G_*=\gcd_i G(e_i)\) and \(F(x)=(G_*^2/(4\pi S(x)))^\beta\). In the interval, (2) gives \(w=(1+o(1))N^{-\beta}F(v/N)\) off the faces. On the faces (1) bounds the omitted total by \(O(N^{q-1-\beta})\). Thus the numerator sum divided by \(sN^{q-1-\beta}\) has lower limit and density limit \(\int F\,d\mu\), using a continuous cutoff near zero. The denominator divided by \(N^{q-\beta}\) tends to \(\int_{\mathcal H}F\,dx\) by the interior lattice estimate and (2). The omitted region \(m<\epsilon N\) costs \(O(1+\sum_{1\le m<\epsilon N}m^{q-1-\beta})\) before division, by (1). Integration along rays gives \(\int F\,d\mu=(q-\beta)\int_{\mathcal H}F\,dx\). This proves the ratio claim for \(q\ge2\).

### One prime, including the logarithmic endpoint

Write \(\alpha=\inf_{m\ge1}c(P^{\#m})/m>0\), \(A=G(e_1)^2/(4\pi S(P))\), \(x=N/\alpha\) and \(\theta=1-\beta\). By subadditivity \(c(P^{\#m})/m\to\alpha\). Thus for each fixed \(\epsilon>0\) all \(1\le m\le N/(\alpha+\epsilon)\) fit eventually and none above \(x\) fit. In the interval \(m/x\to1\) uniformly. Let \(L_N\) be the number of powers in the interval. The preceding cone count in dimension one gives lower limit and density limit one for \(\alpha L_N/s\), since \(\mathcal H=[0,1/\alpha]\).

By (2), the denominator is asymptotic to \(A^\beta\int_1^x t^{-\beta}dt\), even uniformly over \(\beta\in[0,1]\). Indeed the decreasing sum differs from its integral by \(O(1)\), while the integral is at least \(\log x\). Truncation to \(N/(\alpha+\epsilon)\) loses at most a fraction \(O(\epsilon/\alpha)\) for large \(N\) by monotonicity. The factor \(e^{-y}\) gives a relative error \(O(1/m)\) on each summand, negligible by dropping any fixed initial segment first. Each interval power has weight \((1+o(1))(A/x)^\beta\). Consequently
\[
 R_N(\beta)=(1+o(1))\frac{\alpha L_N}{s}
 \begin{cases}
 \theta/(1-x^{-\theta})&\theta>0,\\
 1/\log x&\theta=0.
 \end{cases}
\]
This proves the stated endpoint, since \(\log x/\log N\to1\). For \(q=0\) the extra factor \(\log N\) still gives zero, and for \(q>1\) it gives full divergence at \(\beta=1\).

## Infinitely many prime units

Choose \(d\ge8\) distinct prime units keeping \(P_1\) fixed as \(d\) varies. Write each unit uniquely as a residual \(H\) containing none of them and a vector \(v\) counting the selected factors. Use \(a_i,t_i\) as above, \(S=S(H)+\sum t_i v_i\), \(T=s\max_i(t_i/a_i)\). Let \(I\) be the positive-cost unit weight through \(N-s\), \(Z\) the interval unit weight and \(Z_H\) its part at this residual. Constants indexed by \(d\) may depend on the entire list.

First consider \(S\ge T,\ v_1>0\), of total input mass \(I_1\). On **all** units through \(N-s\), including the identity, put \(F_i(v)=v_i(S+T)^{-\beta}\) at fixed residual. Translate by \(k_i=\lfloor s/a_i\rfloor\) copies of \(P_i\), giving images through \(N\). Since \(a_i k_i\in[s/2,s]\) eventually and \(t_i k_i\le T\), the derivative bound gives
\[
 \sum_i a_i\big(F_i(v+k_ie_i)-F_i(v)\big)
 \ge \frac{ds}2(S+2T)^{-\beta}
       -\beta s(S+T)^{-1-\beta}\sum_i t_i v_i
 \ge \frac{ds}8(S+T)^{-\beta}.
\]
Only the sum must be nonnegative. For each coordinate the translation is injective. Interior images cancel old terms and unmatched old terms are subtractions. Thus the total increment is at most \(\sum_{\rm interval} S^{-\beta}\sum_i a_i v_i\le C N Z\) by Lackenby's bound \(152N\) and (1). On the restricted inputs \(S+T\le2S\), so (1) with \(P_1\) gives
\[
 I_1\le (C_{P_1}/d)(N/s) Z .
\]
The coefficient \(C_{P_1}\) is independent of \(d\).

For any one input at residual \(H\), take \(b_s=\lfloor s/\sum_i a_i\rfloor\) and sample \(u\) uniformly in \([0,b_s]^d\). At integer step \(j\ge1\) add \(\lceil ju\rceil\) to the original vector, stopping at the first cost above \(N-s\). Genus growth ensures termination almost surely. Each step increases cost by at most \(s\), so the stopped knot is in the interval even when costs can decrease. The probability of any specified output \(Y\) at step \(j\) is at most \((j b_s)^{-d}\) by the inverse rounding box. Its variance is at most \(C_d j(S+s)\). By (1) the probability is at most \(C_d s^{-d}j^{\beta-d}(S+s)^\beta w(Y)\). Summing over steps and outputs gives
\[
 Z_H\ge c_d s^d (S+s)^{-\beta}.
 \tag{3}
\]
Only one input was used for this estimate.

* When \(S<T\) and a selected factor occurs, there are \(O_d(m^{d-1})\) vectors at each selected size \(1\le m\le C_ds\). By (1) each costs \(O_d(m^{-\beta})\). The total at that residual is \(O_d(s^{d-\beta})=O_d(Z_H)\) by (3) applied once.
* When \(S\ge T,\ v_1=0\) and another selected factor occurs, add each of \(1,\ldots,k_1\) copies of \(P_1\). The images are all distinct by uniqueness of the original vector with first coordinate zero. They lie in the interval or the first class. Their variances are at most \(2S\), so (1) makes each weight at least \(c_d\) times the input weight. This costs \(O_d((I_1+Z)/s)\).
* With no selected factor there is one input per residual. From (1), \(w(S+s)^\beta\le C N^\beta\) by separating \(S\le s\) and \(S>s\). Equation (3) charges this input at most \(C_d N^\beta s^{-d} Z_H\).

Divide by \((N/s)Z\), positive eventually by (3) for \(P_1\). The last class costs \(O_d(N^{\beta-1}s^{1-d})=o_d(1)\). The other errors vanish for fixed \(d\) since \(s\to\infty\) and \(s/N\to0\). The upper limit is at most \(C_{P_1}/d\) for every such \(d\), hence zero. Since \(I\) is bounded below by the fixed prime's contribution, \((N/s)Z\to\infty\). Dividing the full denominator by \((N/s)Z\) now gives zero, including the added one, \(Z\) and the nonunit error. This proves full divergence. No step requires removing a factor to preserve a crossing budget.

The remaining global question in [target.md](target.md) is whether the unweighted ratio has a bounded subsequence for \(s=\lceil\log N\rceil\), or lower limit below one. The checked estimates identify what such bounds would imply. They provide neither bound for actual knots.
