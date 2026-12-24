# What the interval sum forces at a finite crossing budget

Work in $S^3$, with $V_U=1$. A unit means $V_K=1$. The input is
[Trial 15](../jones-visibility.tex) at SHA-256
475f6143f9f11c9ecacc3c7307164a69b9dc07090e100211beac048d1a9bfb1e and
[the Jones repository at ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76c90e6d98f90120aca6980a79e43abd7a).
Let $A(x)$ count oriented nontrivial prime units of minimal crossing
number at most $x$, and let $q=\sup_x A(x)$. The unweighted $B_N$
counts unoriented units including $U$, keeping distinct mirrors separate.

Set $n=256[2(2N+1)]^6$ and $y_K=n p_n(K)^2$, where $p_n$ is the
probability of a nonzero Jones coefficient in a row sampled by reduced
mod-two Khovanov rank in the $n$-fold connected sum of $K$ with its mirror
(the pair is repeated $n$ times). Count each unoriented type once in
```math
Z_N=\sum_{N<c(K)\le 2N} y_K e^{-y_K}.
```
Use integer budgets throughout. In particular we use the index at $2N$
on the entire interval. In general $Z_N$ need not equal $W_{2N}-W_N$.

## 1. A bound that can be inverted at a single scale

For $1\le x\le N$ put $d=A(x)$ and $k=\lfloor N/x\rfloor$. If $d\ge1$, then
```math
\boxed{\displaystyle
 \binom{k+d-1}{d-1}\le 4096\,x^2 Z_N.}
\tag{1}
```
The bound uses the same $Z_N$ for every $x$. There is no threshold depending on the prime types. For example, if $Z_N<(k+1)/(4096\,x^2)$ then at most one oriented prime exception occurs through $x$.

**Entering the interval.** Choose one of the $d$ primes $P$.
For each multiset of at most $k$ factors from the other $d-1$ primes take its oriented sum $H$, allowing $U$. There are $\binom{k+d-1}{d-1}$ choices. We have $c(H)\le kx\le N$. Let $m_0$ be the **last** nonnegative $m$ with $c(H\#P^{\#m})\le N$. It exists by genus additivity, since crossing number bounds twice ordinary genus. For $1\le j\le k$ the type $H\#P^{\#(m_0+j)}$ lies in the required interval. The upper bound follows by adding $j$ diagrams to the last admissible one. This argument needs no monotonicity of crossing number along a ray. All the resulting vectors give distinct oriented types by prime decomposition. Forgetting orientation loses a factor of at most two.

**The cost in visibility.** For a factor $R$ let $s_R$ be the variance of the sampled half-quantum row of $R$. It satisfies $s_R\le c(R)^2/4$. Indeed in a connected $c$-crossing diagram the all-A and all-B circle counts satisfy $s_A+s_B\le c+2$ by switching a spanning tree first. At cube height $i$ there are at most $\min(s_A+i,s_B+c-i)$ circles. After a common shift the usual reduced quantum grading has extremes bounded by $1-s_A,c+s_B-1$, so its half-grading has span at most $c$. A variable in an interval of length $c$ has variance at most $c^2/4$.

For any type $K$ just constructed with prime factors $R_1,\ldots,R_m$,
independence under connected sum and
[Lackenby's Theorem 1.1](https://arxiv.org/pdf/0805.4706#page=1) give, counting repetitions,
```math
 s_K=\sum_{i=1}^m s_{R_i}
 \le \frac{x}{4}\sum_{i=1}^m c(R_i)
 \le 38x\,c(K)\le 76Nx.
```
For each nontrivial factor $s_R\ge1/6$. Indeed the largest atom of its row law is at most $2/3$ by Trial 15, Section 4. Two independent samples differ with probability at least $1/3$, hence their expected squared difference is at least $1/3$.

Since $K$ is a unit, $p_n(K)$ is the probability that two independent
sums of $n$ row samples of $K$ agree. For its row variable $X$, put
$\psi(u)=\mathbb E e^{iu(X-\mathbb E X)}$. The estimate
$\cos t\ge1-t^2/2$ gives $|\psi(u)|\ge 1-s_K u^2/2$. Integrate over
$|u|\le2/\sqrt{ns_K}$ inside $[-\pi,\pi]$ and put $v=u\sqrt{ns_K}$.
Fourier inversion gives
```math
 p_n(K)\sqrt{ns_K}
 \ge \frac1\pi\int_0^2 (1-v^2/(2n))^{2n}\,dv
 \ge \frac1\pi\int_0^2(1-v^2/64)^{64}\,dv > 0.274 .
```
The second inequality uses $n\ge32$ and monotonicity of $(1-a/t)^t$
for $t>a\ge0$ by logarithmic differentiation. The last integral before
division by $\pi$ is the rational number
$\sum_{j=0}^{64}(-1)^j\binom{64}{j}2^{2j+1}/((2j+1)64^j)>877/1000$.
The numerical inequalities have an [exact arithmetic check](check.py).

By Trial 15, $p_n(K)\le2/\sqrt n$. Hence
$z=0.274^2/(76Nx)\le y_K\le4$. The minimum of $y e^{-y}$ on this
interval occurs at $z$, since the function increases up to one and
$4e^{-4}>z$. Each contribution is at least $z(1-z)$.
Multiply by $k\binom{k+d-1}{d-1}/2$, and use $k\ge N/(2x)$ and
$4\cdot76/(0.274^2(1-0.274^2/76))<4096$. This proves (1).

## 2. The finite and infinite alternatives

For all finite $q$ the leading constants below are those of Trial 15.
The full interval law is
```math
\begin{array}{c|l}
q & Z_N\\ \hline
0 & O(e^{-cN^2})\\
1 & \longrightarrow A_P\log2>0\\
2\le q<\infty & \sim (2^{q-1}-1)C_q N^{q-1}\\
\infty & Z_N/N^b\longrightarrow\infty\quad\text{for every fixed } b>0 .
\end{array}
```
Here $A_P=G_P^2/(4\pi s_P)$, with $G_P$ the gcd of row differences.
For zero or one prime this is Trial 15, Sections 1 and 5. Nonunits contribute $O(e^{-cN^2})$ in all cases by its Section 5. For $2\le q<\infty$ apply the Riemann sum in its Section 2 to both budgets with the **same** index at $2N$. The Fourier estimate there is uniform over all multiplicities of total size at most $2N$ and the main weight is independent of $n$. Hence the two unit sums are asymptotic to $C_q(2N)^{q-1}$ and $C_q N^{q-1}$. Their leading terms differ. For infinitely many primes, fix $x$ with $A(x)>b+1$ in (1) before sending $N$ to infinity.

In particular, for every integer $D\ge1$,
```math
 q\le D\quad\Longleftrightarrow\quad
 \liminf_{N\to\infty} Z_N/N^{D-1}<\infty
 \quad\Longleftrightarrow\quad
 \liminf_{N\to\infty} Z_N/N^D=0 .
```
For example even $Z_N=o(N)$ on one unbounded sequence implies $q\le1$.
Finiteness is equivalent to a bound by some fixed power on an unbounded sequence.

## 3. Polynomial prime counts and stretched exponential interval counts

For **every** $d>0$, with $\gamma=d/(1+d)$,
```math
 A(x)=O(x^d)\quad\Longleftrightarrow\quad
 \log(1+Z_N)=O(N^\gamma).
\tag{2}
```
The equivalence holds also with both big O bounds replaced by little o.
Here the bounds apply at every sufficiently large budget.

For the forward implication let $F(t)=\sum_P e^{-t c(P)}$ over the oriented prime units. Integration gives
$F(t)=\int_0^\infty e^{-u}A(u/t)\,du$.
The proposed bound on $A$ gives $F(t)\le C_d t^{-d}$ for all $t>0$ and, in the little o case, $t^d F(t)\to0$ as $t\downarrow0$ by dominated convergence. The logarithm of the product
```math
 \prod_P (1-e^{-t c(P)})^{-1}
```
is $\sum_{j\ge1} F(jt)/j$. Since $\sum j^{-1-d}<\infty$, this is $O(t^{-d})$ or $o(t^{-d})$ respectively. Lackenby's theorem bounds the total crossing cost of the prime multiset for a unit through $2N$ by $304N$. Consequently $B_{2N}$ is bounded by this product times $e^{304Nt}$. Each weight is at most one and all nonunits together are negligible. Take $t=\epsilon N^{-1/(d+1)}$ with fixed $\epsilon>0$, then let $\epsilon$ decrease to zero for the little o conclusion.

Conversely set $r=A(x)\ge1$ and $N=rx$. Inequality (1) gives
```math
 2^{r-1}\le\binom{2r-1}{r-1}\le 4096\,x^2 Z_{rx}.
```
The first inequality follows by selecting either member of $r-1$ disjoint pairs. Dividing by $(rx)^\gamma$ gives
```math
 \left(\frac{r}{x^d}\right)^{1-\gamma}
 \le C\frac{\log(2x)}{x^\gamma}
     +C\frac{\log(1+Z_{rx})}{(rx)^\gamma} .
```
This gives the claimed converse in both cases.

In particular the upper growth exponents satisfy
```math
 \limsup_N\frac{\log(1+\log(1+Z_N))}{\log N}
 =\frac{\delta}{1+\delta},\qquad
 \delta=\limsup_x\frac{\log(1+A(x))}{\log x},
```
with right side one for infinite $\delta$. The upper bound one follows already by encoding diagrams with $O(N\log N)$ bits.

## 4. A consequence of the fixed-genus results

If infinitely many prime units have bounded diagram genus, the [affine-grid theorem in Detection 4](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/ab17fb76c90e6d98f90120aca6980a79e43abd7a/Detection_4/04-effective.tex) gives $A(x)\ge b x$ eventually for some $b>0$. More generally, a grid of prime units of dimension $d>0$ at any fixed diagram genus gives $A(x)\ge b x^d$ eventually. Then
$\log(1+Z_N)\ge c N^{d/(1+d)}$ for every sufficiently large $N$. Indeed take $x=\lfloor N^{1/(d+1)}\rfloor$ in (1), and take the first $\min(k,A(x)-1)$ disjoint binary choices in the binomial coefficient. Thus even a subsequence on which $\log(1+Z_N)=o(\sqrt N)$ would imply finiteness at **each** bounded diagram genus. Prime units whose minimum diagram genera tend to infinity could still exist.

Nothing in (1)–(2) gives the requisite upper bound on $Z_N$.
