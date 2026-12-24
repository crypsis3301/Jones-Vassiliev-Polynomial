# Dilation of the visibility weights

Use the notation of [the interval bounds](interval.md) and
[Trial 15](../jones-visibility.tex), SHA-256
475f6143f9f11c9ecacc3c7307164a69b9dc07090e100211beac048d1a9bfb1e.
The starting point for unweighted counts is the
[dilation theorem at ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/ab17fb76c90e6d98f90120aca6980a79e43abd7a/Detection_5/jones-dilation.tex).
Here $q$ counts oriented nontrivial prime knots in $S^3$ with $V=1$.
For positive integers $n$ write
```math
 y_n(K)=n p_n(K)^2,\qquad w_n(K)=y_n(K)e^{-y_n(K)},\qquad
 W(B;n)=\sum_{c(K)\le B}w_n(K).
```
The sum counts unoriented knot types, distinguishing different mirrors.
The index $n$ counts repetitions of the mirror pair. As in Trial 15 put
```math
 n_B=256[2(B+1)]^6,\qquad W_B=W(B;n_B),\qquad
 Z_B=W(2B;n_{2B})-W(B;n_{2B}).
```

**Theorem.** Put $D_N=1+N Z_N$. For every fixed real $\lambda>1$,
as integer crossing budgets $N\to\infty$ and $M/N\to\lambda$,
```math
 \boxed{\displaystyle\frac{D_M}{D_N}\longrightarrow \lambda^q}
 \qquad(\lambda^\infty=+\infty).                               \tag{1}
```
The unshifted interval sum satisfies
```math
 \liminf_{N\to\infty}\frac{Z_{\lfloor\lambda N\rfloor}}{Z_N}
 =\begin{cases}
 0 & q=0,\\
 \lambda^{q-1} & 1\le q<\infty,\\
 +\infty & q=\infty.
 \end{cases}
```
For $q>0$ both $Z_M/Z_N$ and $W_M/W_N$ have the indicated ordinary
limit. For $q=\infty$ we also have $Z_N\sim W_{2N}$.
Thus a bounded ratio $D_{\lfloor\lambda N\rfloor}/D_N$ along any
unbounded sequence implies prime finiteness. An upper bound strictly
below $\lambda^2$ for its lower limit is equivalent to $q\le1$, and
one strictly below $\lambda$ is equivalent to detection.

For $q=1$ we have $Z_N\to A_P\log 2>0$ and $W_N\sim A_P\log N$.
For $2\le q<\infty$ each of $Z_N,W_N$ is asymptotic to a positive
constant times $N^{q-1}$ by Trial 15 and the interval asymptotics.
These prove the finite positive cases.

For $q=0$ we have $Z_N=O(e^{-cN^2})$, giving $D_N\to1$.
Also $Z_N>0$ for $N\ge2$. Indeed $T(2,p)$ with $p=2N-1$ has a
$p$-crossing diagram and Jones span $p$, hence crossing number $p$
by the row span bound in [the interval argument](interval.md).
The span follows directly from [the cable formula (4)](prime.md)
on the unknot, since the numerator after dropping the monomial is
$1-t^3-t^{p+1}+t^{p+2}$ and the denominator is $1-t^2$.
The middle coefficient of the Jones polynomial of every mirror power
is a sum of squares of the coefficients of $V^n$, hence positive,
and the sampled row has positive probability of being zero.
If the unshifted lower limit were positive, some $\delta>0$ would
give $Z_{\lfloor\lambda N\rfloor}\ge\delta Z_N$ for all large $N$.
Starting at such an $N_0$ and iterating $N_{j+1}=\lfloor\lambda N_j\rfloor$
gives $Z_{N_j}\ge\delta^j Z_{N_0}$, contradicting the Gaussian upper
bound since $N_j$ grows at least geometrically for large $N_0$.

For infinite $q$, growth faster than every fixed power alone would
allow long stretches of slow growth. We prove the stronger joint limit
```math
 \frac{W(M;n')}{W(N;n)}\longrightarrow\infty
 \quad\text{if}\quad N\to\infty,\quad M/N\to\lambda>1,
 \quad n\ge n_N,\quad n'\ge n_M.                               \tag{2}
```
The indices can be chosen independently. Nonunits and the unknot
contribute $O(e^{-cB^2})$ uniformly for $n\ge n_B$ by Trial 15,
Sections 4–5. Indeed $y_n\ge16[2(B+1)]^2$ for them and the number
of types is $\exp(O(B\log(B+1)))$. The nontrivial units have total
weight bounded below by a positive constant from a single fixed prime,
as shown below. We prove (2) counting just these units with orientations.
Forgetting orientation loses at most a factor of two.

## 1. A fixed prime factor controls the weight

Write $s_K$ for the variance of the half-quantum row $X$ sampled by
reduced mod-two Khovanov rank. For nontrivial units of cost at most $B$
and $n\ge n_B$,
```math
 \frac{c_0}{s_K}\le w_n(K)\le 1,\qquad
 \frac16\le s_K\le B^2/4                                      \tag{3}
```
with an absolute $c_0>0$. Indeed the Fourier lower bound in
[the interval argument, Section 1](interval.md) gives
$p_n(K)\sqrt{ns_K}\ge0.274$ and Trial 15 gives $y_n\le4$.
The variance bounds there use row span at most $B$ and largest atom
at most $2/3$. Both the row sampling law under connected sum and
variance additivity follow from the tensor product.

Suppose that a **fixed** nontrivial prime unit $P$ divides $K$.
Let $G_P$ be the gcd of row differences of $P$. There is an absolute
constant $C$ such that, once $B$ is sufficiently large depending on $P$,
```math
                       w_n(K)\le C G_P^2/s_K.                  \tag{4}
```
All other factors of $K$ may vary with $B$.

To see this, write $\phi_K(u)=|\mathbb E e^{iuX}|^2$ and
$f(u)=\phi_K(u)^n$. Since $K$ is a unit, $p_n(K)$ is the integral
of $f$ against normalized circle measure. We have $0\le f\le\phi_P^n$.
The latter base has $G_P$ maxima of value one, each with local expansion
$1-s_P u^2+O_P(u^4)$ in centered coordinates. Outside their arcs of
radius $1/B$ we thus have $f\le\exp(-c_P n/B^2)$ by compactness.
This is $o(1/\sqrt{ns_K})$ uniformly since $s_K\le B^2/4$ and
$n\ge n_B$.

On the circle use the periodic tent $g(u)=(1-B|u|/2)_+$ for
$-\pi\le u\le\pi$. It is a constant multiple of the autocorrelation
of the indicator of $[-1/B,1/B]$. Both $g$ and $f$ have nonnegative
Fourier coefficients, the latter being the characteristic function of
an integer-valued walk. Hence
```math
 \int f(u)g(u-a)\,du\le\int f(u)g(u)\,du
```
for every center $a$, by termwise comparison with the finite Fourier
series of $f$. Twice the translated tent majorizes the indicator of
the arc of radius $1/B$ about $a$. On the centered tent, an independent
copy $X'$ satisfies $|u(X-X')|\le2$, so
```math
 1-\phi_K(u)=\mathbb E[1-\cos(u(X-X'))]\ge 4s_K u^2/\pi^2.
```
The Gaussian integral now bounds the contribution of each arc by
$C_1/\sqrt{ns_K}$ with $C_1$ absolute. Summing, squaring and
multiplying by $n$ proves (4).

## 2. Enlarging the crossing budget

Assume $q=\infty$. Choose an integer $d\ge3$ and distinct oriented prime
units $P_1,\ldots,P_d$ from one fixed infinite list, always retaining
the same $P_1$. Put $a_i=c(P_i)$ and $s_i=s_{P_i}$. By oriented prime
decomposition write a unit uniquely as
```math
 K(H,v)=H\mathbin{\#}\mathop{\#}_{i=1}^d P_i^{\#v_i},
 \qquad v\in\mathbb N_0^d,
```
where $H$ has no selected factor and may be the unknot. In what follows
an input is a nontrivial unit $K(H,v)$ through $N$, and an output is a
nontrivial unit through $M$. We keep $H$ fixed under each construction.
All weights on inputs use $n$ and all weights on outputs use $n'$.

Choose $T>1$ with $152(T-1)<\lambda-1$. For every input,
$\sum_i a_i v_i\le152N$ by
[Lackenby's Theorem 1.1](https://arxiv.org/pdf/0805.4706#page=1).
Thus for every $x\in T(v+[0,1)^d)$ the vector $w=\lfloor x\rfloor$
satisfies $w\ge v$ coordinatewise and
```math
 c(K(H,w))\le N+(T-1)152N+T\sum_i a_i\le M
```
for all sufficiently large $N$ at fixed $d$. This uses only
subadditivity when adjoining the extra factors. Also
```math
 s_{K(H,w)}\le T s_{K(H,v)}+T\sum_i s_i.                      \tag{5}
```

**Inputs with $v_1>0$ and $s_{K(H,v)}\ge\sum_i s_i$.**
By (3)–(5) the output weight at each such $x$ is at least
```math
 \frac{c_0}{2T s_{K(H,v)}}
 \ge \frac{c_0}{2TCG_{P_1}^2}\,w_n(K(H,v)).
```
Integrate the output weight, constant on each unit cell with given
floor, over the dilated cells for these inputs. Their interiors are
disjoint for fixed $H$, and each has volume $T^d$. The integral is
bounded above by the sum of all output weights at that $H$, since each
unit cell has volume one. Summing over $H$ gives a gain of at least
$c_0 T^{d-1}/(2CG_{P_1}^2)$ relative to this class of inputs.

**Inputs with $v_1=0$, $v\ne0$ and $s_{K(H,v)}\ge\sum_i s_i$.**
For each such input append $j$ copies of $P_1$ for
$1\le j\le\lfloor(M-N)/a_1\rfloor$. The output rays are disjoint by
prime decomposition. Write $s=s_{K(H,v)}$. Some selected prime occurs
in the input, so (4) gives an upper bound $C_d/s$ with $C_d$ depending
only on the fixed list. By (3), the gain relative to this input is at least
```math
 \frac{c_0}{C_d}\sum_{j=1}^{\lfloor(M-N)/a_1\rfloor}
 \frac{s}{s+j s_1}\gg_d\log N
```
since $s\ge s_1$. Here and below constants may depend on $\lambda$.

**Remaining inputs.** For each $H$ these have $v=0$ or
$\sum_i v_i s_i\le s_{K(H,v)}<\sum_i s_i$. There are $O_d(1)$ such
vectors and each weighs at most one. If any occur, choose one and
append independently between one and
$\lfloor(M-N)/\sum_i a_i\rfloor$ copies of each selected prime.
This gives $\gg_d N^d$ distinct outputs at this $H$, each weighing
at least $4c_0/M^2$ by (3). The gain is $\gg_d N^{d-2}$.

Each class separately compares its input mass with the full output
mass, so overlap between classes costs at most a factor of three.
For fixed $d$ the last two gains diverge. Consequently the lower limit
of the ratio of oriented masses is at least $c_0 T^{d-1}/(6CG_{P_1}^2)$.
The constants here are independent of $d$. Letting $d\to\infty$ proves
(2) after passing to unoriented types and restoring the negligible terms.

Finally take $M=2N$ and $n=n'=n_{2N}$ in (2). This gives
$W(N;n_{2N})=o(W_{2N})$ and hence $Z_N\sim W_{2N}$. Applying (2)
at budgets $2N,2M$ gives the interval ratio in (1). No upper bound
on this ratio for actual knots is proved here.
