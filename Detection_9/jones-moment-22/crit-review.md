# Critical series and quantitative suppression

I used the [target](target.md) at revision 9886e084, [stack](stack.md),
[order review](order-review.md), and [III](../jones-moment-21/fixed-fields.tex)
§§1–3 and 6. This is an independent check of the analytic steps,
assuming the ordered product and its linear ambiguity. The quantitative
extensions below are self-checked. I read [adverse](adverse.md) during
the review. Its abstract obstruction is relevant to interpreting these
estimates.

## Growth for the entire alphabet

In any of the three classes in stack.md let \(a_n\) be exact counts,
\(A_N=\sum_{n\le N}a_n\), and \(F(z)=\sum_n a_n z^n\). The inherited
exponential bounds give radius \(0<R<1\), since
\(\sum A_N z^N=F(z)/(1-z)\). For letters optionally recording a
directed turn as in order-review.md, let \(b_n\ge a_n\) count the
resulting alphabet and \(G(z)=\sum b_n z^n\). Use the same letter
choices at every word length. Write \(C\) for the single marker cost.

Let \(w_n\) count all words of length at least three and total cost
\(n\). By ordered recovery \(w_n\le L(n+C)A_{n+C}\) with constant
\(L\), even if the length is unspecified. For \(0<x<R\),
\[
 \sum_{\ell\ge3} G(x)^\ell=\sum_n w_n x^n
 \le L\sum_n (n+C) A_{n+C}x^n<\infty.
\]
The last series converges by comparison at any \(x<y<R\).
Thus \(G(x)<1\), and by monotone convergence
\(F(R)\le G(R)\le1\), with no assertion of strictness at the endpoint.
For \(m\ge1\) let \(B_m^*=\sum_{n\le m} b_n\).
With \(\ell=\lfloor(N-C)/m\rfloor\ge3\) ordered recovery gives
\((B_m^*)^\ell\le LN A_N\). Taking \(N\)-th roots first at fixed
\(m\), then taking the supremum, gives
\[
 \lim_{N\to\infty}A_N^{1/N}
 =\sup_m A_m^{1/m}=\sup_m (B_m^*)^{1/m}
 =\lim_{N\to\infty}(B_N^*)^{1/N}=R^{-1}.
\]
Indeed the limsup of \(A_N^{1/N}\) equals \(R^{-1}\) and
\(B_m^* R^m\le G(R)\). These conclusions concern cumulative growth.
In particular \(\sum_N R^N A_N\le 1/(1-R)\).

## Charging every multiplicity simultaneously

Now fix \(S\), take the alphabet \(\mathcal P(S)\), use its own radius
\(R\), and fix an eligible ideal \(\mathfrak m\) from III with cost
\(C=C_{\mathfrak m}\). Use \(P_N=P_N(S)\). Write
\(\nu(K)=\max\{h:V_K\in\mathfrak m^h\}\), finite since reduction
modulo the residual characteristic is nonzero at 1 and must contain
the corresponding polynomial factor to at least that power. Take
III's displaced family on one minimum diagram per knot, put
\(d_0=1\), and set \(W_K(x)=\sum_{k\ge0}d_k(K)x^k\).

For \(0<p<1\) and \(0<z\le R\) one has
\[
 \sum_{K\in\mathcal P(S)} z^{c(K)} (1-p)^{\nu(K)}W_K(pz^C)
 \le F(z)\le1. \tag{1}
\]
Indeed, III §6.1 gives a prime output \(J\) of cost at most
\(c(K)+Ck\) for each system. Use the identity for \(k=0\).
Given \(J\) and a subset of \(k\) of its \(t\) qualifying terminal
pieces, there is at most one source system. Every unchosen qualifying
piece persists as a ball after restoration, giving \(t-k\le\nu(K)\)
by III's disjoint-ball ideal bound. The \(k=0\) case uses the same
bound directly. The weight charged to this subset is at most
\(z^{c(J)}p^k(1-p)^{t-k}\). Summing over all subsets costs at most
\(z^{c(J)}\) by the binomial theorem. This argument uses the recovery
proof behind III's inequality, since the separate numerical bounds
for fixed \(k\) alone do not give (1).

Taking \(p\uparrow1\) on the terms with \(\nu=0\) gives in particular
\[
 \sum_{K:V_K=1} R^{c(K)}\sum_{k\ge0}d_k(K)R^{Ck}\le F(R).
\]
Indeed for any \(\nu=0\) source exactly \(k\) pieces qualify, making
the inserted subset unique across all \(k\) at once. Independently,
I's genus estimate at \(R\) gives the finite power moment
\(\sum_{K:V_K=1}R^{c(K)}(4g(K)-2)^{-\log(1-R^{C_I})/\log6}\le1\)
using I's marker cost \(C_I\).

There is also a cumulative version for every lower endpoint \(N\).
Writing \(T_N(z)=\sum_{n\ge N}z^n P_n\), one has
\[
 \sum_{n\ge N} z^n\sum_{\substack{K\in\mathcal P(S)\\ c(K)\le n}}
 (1-p)^{\nu(K)}W_K(pz^C)\le T_N(z). \tag{2}
\]
Send each occurrence at budget \(n\) to the output at budget
\(n+Ck\). The output budget and subset determine \(n\), so the same
binomial estimate applies.

## Amplifying two-site data

Put \(M=D_2(K)=d_1(K)+d_2(K)\). For \(1\le j\le M\) choose any
\(j\) distinct singleton or pair classes and take the union of one
fixed representative per class. The union occupies at most \(2j\)
sites. Its class determines all singleton and pair classes visible
there, at most \(j(2j+1)\) of them. Thus
\[
 \sum_{k=1}^{2j}d_k(K)\ \ge\
 \frac{\binom Mj}{\binom{j(2j+1)}j}.
 \tag{3}
\]
The representatives may overlap. Only the restriction of a single
system equivalence to its subsystems is used. For \(0<x\le1\) and
\(j=\lfloor x\sqrt M/4\rfloor\ge1\), the right side times \(x^{2j}\)
is at least
\((x^2M/(3j^2))^j\ge(16/3)^j\), by the product formula for the
binomial ratio. Therefore for an absolute \(a>0\)
\[
 W_K(x)\ge \exp(a x\sqrt M-O(1)).
 \tag{4}
\]
This holds for \(j=0\) as well by enlarging the constant. In
particular, (1) controls an exponential moment of \(\sqrt{D_2}\)
on all inputs with small enough valuation relative to \(\sqrt{D_2}\).

One consequence at fixed allowances, independent of the ordered
product, is that for every fixed positive integer \(j\)
\[
 \frac{B_N(\mathfrak m,h)}{P_{N+2Cj}}
 \ll_{S,j} \frac{h^{2j}}{(\log\log N)^{j/2}},\qquad h\ge1 .
 \tag{5}
\]
As in III, discard types with \(D_2\le c_0\sqrt{\log\log N}\), where
\(c_0\) is sufficiently small. Their total number is
\(\exp(N^{o(1)})\). On the rest apply (3) at fixed \(j\) and sum
III's multiplicity bound over \(1\le k\le2j\). The implicit constant
in (5) is independent of the eligible ideal. In particular the
empty-list unit comparison costs \(28j\) crossings.

## Every tail at the true exponential rate

Set \(w(n)=(\log\log n)^{1/4}\) for all sufficiently large \(n\),
extending it monotonically by zero at small \(n\). There exist
\(b,\delta>0\), depending on \(S,\mathfrak m\), such that
\[
 \sum_{n\ge N} R^n e^{b w(n)}
 B_n(\mathfrak m,1+\lfloor\delta w(n)\rfloor)
 \ \ll_{S,\mathfrak m}\ T_N(R) . \tag{6}
\]
Indeed use (2) at \(p=1/2\). Outside the exceptional set in the
proof of (5) at budget \(n\), (4) gives
\(\log W_K(R^C/2)\ge a R^C\sqrt{c_0}\,w(n)/2-O(1)\).
For \(\nu\le\delta w(n)\) the loss is at most
\(\delta w(n)\log2\), so take \(\delta\) and then \(b\) small
enough. The exceptional count multiplied by \(e^{b w(n)}\) is
\(O(e^{-\gamma n}P_n)\) for some \(\gamma>0\), by III's exponential
lower bound. Sum over \(n\). The same proof works uniformly for
\(z\in[z_0,R]\) with any fixed \(z_0>0\) on decreasing the constants.

In particular
\[
 \sum_{n\ge1} R^n e^{bw(n)} U_n<\infty,\qquad
 U_N=o\big(R^{-N}e^{-bw(N)}\big),\qquad
 \frac{\sum_{n\ge N}R^n U_n}{\sum_{n\ge N}R^nP_n}
 \ll e^{-bw(N)}.
\]
These count all oriented prime Jones units. At an individual budget
one would still need control of the deficit of \(R^N P_N\) or of
future jumps. Neither the growth limit nor summability bounds that
deficit from above on the required scale. The numerical obstruction
in adverse.md illustrates why sparse spikes remain possible in
abstract insertion models. The equal-budget limit, finiteness and
detection remain unresolved by this route.

## Equal-budget suppression on intervals

For each \(0<\varepsilon<1\) there are \(c,\delta>0\) and a set of
starts of lower natural density at least \(1-\varepsilon\) such that
at **every** integer \(n\in[N,N+c w(N)]\) from any sufficiently large
such start,
\[
 \frac{B_n(\mathfrak m,1+\lfloor\delta w(n)\rfloor)}{P_n}
 \le e^{-c w(n)}. \tag{7}
\]
This applies to \(U_n/P_n\) as well. Moreover every sufficiently large
integer \(M\) has such a start in
\([M,M+D_M/\log(R/z)]\), where \(D_M=-\log(R^M P_M)=o(M)\)
and \(z\in(0,R)\) is fixed below. A fixed finite collection of ideals
works by taking minima of the constants, adding the inequalities,
and reducing \(c\).

Take \(z\) with \(\log(1/R)/\log(1/z)<\varepsilon\). Use the starts
\(N\) with \(P_N>0\) satisfying \(z^j P_{N+j}\le P_N\) for all
\(j\ge1\). The first maximizer of \(z^n P_n\) over \(n\ge M\) exists
by geometric decay and is such a start. Since \(R^n P_n\le1\),
comparison to the value at \(M\) bounds its distance by the asserted
deficit estimate. For the density bound, as in I's maximal interval
argument, choose for each failing positive-budget start \(N\le X\) a
witnessing interval \([N,N+j)\). Its length is at most
\(D_N/\log(R/z)\) by the same comparison. Thus all endpoints are
at most \(X+o(X)\), using \(D_N=o(N)\) and ignoring the finite
initial zero counts. Select the leftmost interval, then the next
leftmost interval whose start is uncovered, and continue. The
intervals are disjoint, covering all failures, and the sum of
increments in \(\log P\) across them is at most
\((X+o(X))\log(1/R)\) by monotonicity. Each increment exceeds
the interval length times \(\log(1/z)\), proving the claimed density.

Finally (6) at \(z/2\) bounds the individual term at \(n=N+j\)
by \(O((z/2)^N P_N)\), since \(T_N(z/2)\le2(z/2)^N P_N\) at a
chosen start. Dividing by \((z/2)^n P_n\), using \(P_n\ge P_N\),
gives an upper bound \(O(\exp(j\log(2/z)-b w(n)))\) for the ratio
in (7). Choose \(c<b/(2+2\log(2/z))\), proving (7). Unlike the
critical series assertion, the density part of (7) can also use
I's coarse exponential upper bound, taking \(z\) still smaller
and using I's density bound without the growth limit.

In particular for **any** nonnegative \(g(N)=o(w(N))\), the starts
for which every \(N\le n\le N+g(N)\) satisfies
\[
 \frac{B_n(\mathfrak m,1+\lfloor g(n)\rfloor)}{P_n}
 \le e^{-g(n)}
\]
have natural density one. For each \(\varepsilon\) they contain all
sufficiently large starts from (7). This assertion allows \(g\) to
grow arbitrarily close to the scale \(w\) from below and uses no
crossing shift within the displayed ratio. It leaves the sparse
exceptional budgets uncontrolled.

The inspected SHA-256 of III was
8212c424b5f1c1e1369b53e83d76b8343ba97b74207824101b7c73368ab7e544.
