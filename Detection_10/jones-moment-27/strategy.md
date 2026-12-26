# When sparse prime counts force growth at every budget

Round 27, exploratory proof for review. Starting material [Detection 9](../../Detection_9/README.md) at supplied revision `86ed386` and local work through [26](../../Detection_9/jones-moment-26/STATE.json). The question is whether a classical oriented knot in the oriented three-sphere with normalized ordinary Jones polynomial one must be the unknot.

My initial approach was to cut a hypothetical unit into a two-string tangle, use the eigenvalue one seen by the caps, and cancel the other common eigenvalue across identical copies. Comparing with [23](../../Detection_9/jones-moment-23/amp.md) revealed the same obstruction. Such a universal operation would already work on arbitrary twists with trivial cap. The archive also treats [doubling](../../Detection_5/jones-dilation.tex), [short intervals](../../Detection_7/jones-moment-03/transfer.tex), [polynomial prime growth](../../Detection_6/jones-intervals.tex), and [upper exponential and intermediate rates](../../Detection_7/jones-distribution/jones-arithmetic.tex). Here I address lower rates, irregular prime counts at a single budget and exact inversion at slow growth. The results use unique factorization and crossing bounds. They do not yet exclude any Jones unit.

Let \(P(x)\) count nontrivial oriented prime Jones units through minimum crossing number \(x\), and let \(B(x)=1+U_{\lfloor x\rfloor}\) include all oriented units, even the unknot. Write \(H(x)\) for the number of prime multisets of *sum* of minimum crossing numbers at most \(x\), including the empty multiset. The prime costs are \(p_i\), one per prime type. Multiplicativity, additivity of span and \(V(1)=1,V'(1)=0\) identify all units with these multisets. Diagram sums and [Lackenby, Theorem 1.1](https://arxiv.org/pdf/0805.4706#page=1) give

\[
                 H(x)\le B(x)\le H(152x).                         \tag{1}
\]

## 1. Exact inverse asymptotics at sparse growth for actual crossing number

For each \(r\ge1\) and positive slowly varying function \(L\), so that \(L(au)/L(u)\to1\) for each fixed \(a>0\),

\[
\boxed{\quad
\log B(e^u)\sim u^r L(u)
\quad\Longleftrightarrow\quad
P(e^u)\sim r u^{r-1}L(u).
\quad}                                                       \tag{2}
\]

Here \(u\) ranges over positive reals. In particular, a prime count asymptotic to \(C(\log N)^d\), \(d\ge0\), is equivalent to a logarithmic total count asymptotic to \(C(\log N)^{d+1}/(d+1)\). The leading constant is exact for the minimum crossing budget. There is no crossing additivity assumption.

Put \(p(u)=P(e^u)\) and \(J(u)=\int_0^u p(t)\,dt=\sum_i(u-\log p_i)_+\) for \(u\ge0\), with \(J=0\) on negative inputs. Independently allow each prime up to \(e^u/((1+p(u))p_i)\) copies for the lower bound. For the upper bound allow up to \(152e^u/p_i\) copies when \(p_i\le152e^u\) and none otherwise. The elementary inequalities \(1+\lfloor z\rfloor\ge z\) and \(1+\lfloor z\rfloor\le 2z\) for \(z\ge1\) give

\[
 J(u-\log(1+p(u)))\le \log B(e^u)\le J(u+\log304).          \tag{3}
\]

If the right side of (2) holds, the monotone functions \(p(ut)/p(u)\) tend to \(t^{r-1}\) on \(0<t\le1\) and are bounded by one. Integration gives \(J(u)\sim u p(u)/r\). The ratios \(p(2u)/p(u)\) are bounded eventually, so dyadic comparison and monotonicity give \(p(u)=O(u^C)\) for some \(C\). Both shifts in (3) are \(o(u)\), and the conclusion follows by squeezing between fixed dilations tending to one.

Conversely put \(F(u)=\log B(e^u)\) and assume the left side of (2). Again \(F(u)=O(u^C)\). By choosing subsets of the primes through \(e^u\),

\[
 F(2u)\ge (\log2)\min(p(u),\lfloor e^u\rfloor).
\]

Hence \(p(u)=O(u^C)\), so (3) implies \(J(u)\sim F(u)\) by applying it at \((1\pm\epsilon)u\) and letting \(\epsilon\downarrow0\). The slopes on \([(1-\epsilon)u,u]\) and \([u,(1+\epsilon)u]\) bound \(p(u)\) from below and above. After division by \(F(u)/u\) their limits tend to \(r\), proving (2).

## 2. The exact lower rate and the intervals that must be covered

Fix \(\beta\ge0\), set \(\alpha=1/(1+\beta)\), and assume

\[
                \log(1+P(x))=O(x^\alpha).                     \tag{4}
\]

For \(\beta=0\) this is automatic by the plane diagram count in [the arithmetic paper](../../Detection_7/jones-distribution/jones-arithmetic.tex). Define

\[
 M_\beta(N)=(\log N)^\beta
       \max_{1\le x\le N}\frac{[\log(1+P(x))-\log N]_+}{x},
 \qquad D=\liminf_{N\to\infty} M_\beta(N).
\]

Integer budgets and integer \(x\) suffice. Then

\[
\begin{aligned}
 \liminf_N\frac{(\log N)^\beta}{N}\log H(N)&=D,\\
 D\le\liminf_N\frac{(\log N)^\beta}{N}\log B(N)&\le152D.
\end{aligned}                                                  \tag{5}
\]

In particular, **positive lower exponential growth of the actual unit count holds if and only if for some \(c>0\) the intervals**

\[
          [\,x,\ (1+P(x))e^{-cx}\,],\qquad x=1,2,\ldots       \tag{6}
\]

**cover every sufficiently large integer**. Empty intervals are discarded. This is a condition on the whole prime history through the budget. A large prime count on an unbounded subsequence by itself is insufficient. For general \(\beta\) under (4), replace the right endpoint condition by \(\log(1+P(x))\ge\log N+cx/(\log N)^\beta\) for some \(x\le N\) at every large \(N\).

### Proof

Write \(L_N=(\log N)^\beta\). In the maximum, a positive term requires \(x\gg (\log N)^{1+\beta}\), and (4) bounds \(M_\beta(N)\) uniformly. Fix \(\epsilon>0\) and \(s=(M_\beta(N)+\epsilon)/L_N\). With \(a_j=P(j)-P(j-1)\),

\[
 \log H(N)\le sN+\sum_{j\le N}a_j\log(1-e^{-sj})^{-1}.     \tag{7}
\]

Choose \(c_0>0\) sufficiently small that \(P(y)\le\sqrt N\) for \(y=c_0(\log N)^{1+\beta}\) and all large \(N\). Terms with \(j\le y\) sum to \(O_\epsilon(\sqrt N\log(2+L_N))\). For \(j>y\), use \(a_j\le N\exp(j M_\beta(N)/L_N)\) and \(\log(1-e^{-sj})^{-1}\le 2e^{-sj}\) eventually. The sum is at most

\[
            O_\epsilon(N L_N e^{-\epsilon y/L_N})=o(N/L_N).
\]

This proves the upper bound in (5) for \(H\).

If \(D>0\), fix \(0<d<D\) and an integer \(k>1\). At \(n=\lfloor N/k\rfloor\) there is \(x\le n\) with \(\log(1+P(x))\ge \log n+d x/L_n\). Use \(m=\lfloor N/x\rfloor\) primes with repetition. Since \(x\to\infty\), eventually \(m\le n/2\), so \(P(x)/m\ge \exp(d x/L_n)\). Thus

\[
 \log H(N)\ge\log\binom{P(x)+m-1}m
 \ge m\log(P(x)/m)\ge(1-1/k)N d/L_n .
\]

Let \(k\to\infty\) and \(d\uparrow D\). Nonnegativity covers \(D=0\). Equation (1) finishes the proof since rounding a budget down to a multiple of 152 preserves the normalized lower limit of a nondecreasing count by comparison with the adjacent multiples. Formula (6) follows from the definition of a positive lower limit.

### Sharp distinction from the upper rate

In an abstract free commutative monoid put \(\lceil e^{a x_j}\rceil\) generators at each cost \(x_j\), where \(x_{j+1}=\lceil e^{b x_j}\rceil\) for fixed \(a,b>0\) and a sufficiently large initial cost. Take the cost additive. The upper exponential rates of the prime and total counts equal \(a\) by the elementary Euler product bound. The lower prime rate is zero. The lower total rate equals \((a-b)_+\). Indeed on \([x_j,x_{j+1})\) the maximum defining \(M_0\) decreases until the next jump. At \(N=x_{j+1}-1\) every earlier jump contributes zero eventually, and the last contributes \((a-b)_++o(1)\). Either outcome of (6) is therefore possible at the same positive upper rate. This is only a model of the count identities. It is no construction of knots.

## 3. An estimate at every single budget without regularity

The following elementary approximation for the Euler count is useful when (4) fails for a desired \(\beta\) or the prime counts have abrupt jumps. For \(P(N)>0\) put

\[
 m=\max_{1\le x\le N}\frac{\log(1+x P(x)/N)}x,
 \qquad J_N=\sum_{p_i\le N}\log_+\frac1{m p_i}.
\]

Then, with absolute constants,

\[
 \log H(N)=J_N+O(Nm),\qquad \log H(N)\asymp J_N+Nm.           \tag{8}
\]

Set both terms to zero for an empty list. Apply (8) at \(N\) and \(152N\) for lower and upper bounds on \(\log B(N)\).

Indeed for \(x\) attaining the maximum and \(k=\lfloor N/x\rfloor\), multisets of at most \(k\) primes through \(x\) give \(H(N)\ge\binom{P(x)+k}k\ge(1+P(x)/k)^k\). Thus \(\log H(N)\ge Nm/2\). For every \(u>0\) we also have

\[
 \#\{i:p_i\le N,\ m p_i\le u\}\le Nm(e^u-1)/u.
\]

This is trivial for \(u<m\). Otherwise it follows by applying the definition of \(m\) at \(\min(N,u/m)\) and monotonicity of \((e^u-1)/u\), since allowing real \(x\ge1\) does not change the maximum. There are at most \((e-1)Nm\) primes with \(mp_i\le1\). Allow up to \(1/(2mp_i)\) copies of each. Their total cost is less than \(N\) and the log count is at least \(J_N-(e-1)Nm\log2\). For the upper bound take \(s=2m\) in (7). The terms at \(mp_i\le1\) are each at most \(\log(1/(mp_i))+O(1)\). In \(r<mp_i\le r+1\), \(r\ge1\), there are at most \(Nm e^{r+1}/(r+1)\) terms each \(O(e^{-2r})\). This proves (8). For an explicit upper constant, on \(0<z\le1\) convexity gives \(1-e^{-2z}\ge(1-e^{-2})z\). Each tail term is at most \(e^{-2r}/(1-e^{-2})\). Hence

\[
 \max\{Nm/2,\ J_N-(e-1)(\log2)Nm\}\le \log H(N)\le J_N+6Nm.
\]

Indeed the upper coefficient can be taken to be \(2-(e-1)\log(1-e^{-2})+e/((e-1)(1-e^{-2}))<6\). The [small table check](strategy.py) exhausts 2,187 price tables with each cost 1 through 7 occurring zero, one or two times and uses budgets 1 through 40. These are abstract checks of the inequalities.

Consequently for any positive increasing scale \(f(N)\) satisfying \(f(152N)=O(f(N))\), a positive lower limit of \(\log B(N)/f(N)\) is equivalent to a positive lower limit of \((J_N+Nm)/f(N)\). For the implication back to the latter, compare \(B(\lfloor N/152\rfloor)\) with \(H(N)\), using monotonicity and the dilation bound on \(f\) twice. This criterion also applies to \(f(N)=N/(\log N)^\beta\) without (4), at the cost of the additional sum \(J_N\).

## What is still missing

These implications are unconditional relations among unknown counts, and (4) for positive \(\beta\) is an explicit extra assumption only for that extension of (5). The exact Jones identity enters through the prime factorization of the unit set. None of the arguments supplies an improved absolute *upper bound* on the unknown prime list. Any one prime and all its powers remain compatible with the existing exponential density gap. The substantive new questions are whether the intervals (6) must leave arbitrarily large gaps for actual knots, and whether the prime list can be shown finite or empty. Each would need another input on actual Jones units.
