# Review of the interval estimate and cable separation

**Verdict.** The finite estimate in [interval.md](interval.md), all four
interval asymptotics, the big O and little o equivalences for every
fixed $d>0$, and the fixed diagram genus consequence follow from the
stated inputs. The constant in (1) can be reduced to $4096$ by the
Fourier estimate below. The proposed all-slope result for $q=1$ also
holds. Neither conclusion bounds $q$ unconditionally.

I checked the repository revision
[ab17fb76c90e6d98f90120aca6980a79e43abd7a](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76c90e6d98f90120aca6980a79e43abd7a)
and [Trial 15](../jones-visibility.tex), SHA-256
475f6143f9f11c9ecacc3c7307164a69b9dc07090e100211beac048d1a9bfb1e.
This is a verification of supplied arguments. I received the cable
corollary and the proposed Fourier sharpening from the coordinator.

## A uniform estimate at one budget

Take integer $1\le x\le N$, $r=A(x)\ge1$ oriented prime units and
$k=\lfloor N/x\rfloor$. Fix one of the primes $P$. The remaining
$r-1$ coordinates, with total at most $k$, give
$\binom{k+r-1}{r-1}$ choices, by adding a slack coordinate. Every
such sum $H$ has $c(H)\le N$. The set of $a\ge0$ with
$c(H\#P^{\#a})\le N$ contains zero and is finite since
$2ag(P)\le c(H\#P^{\#a})$. From its maximum, the next $k$ powers
are above $N$ and at most $N+kx\le2N$ by subadditivity. They are
distinct as oriented knots, even across different $H$, by unique
factorization. Forgetting orientation costs at most two globally. This
includes $r=1$, $k=1$ and a prime paired with its reverse.

For a connected $c$-crossing diagram the all-A state graph is
connected. Switching its $s_A-1$ tree edges merges circles, and the
remaining switches create at most one each. Hence $s_A+s_B\le c+2$.
At height $i$ the number of unmarked circles is at most
$\min(s_A+i,s_B+c-i)-1$. Incorporating the shift $i$ puts the
reduced quantum degrees, up to translation, in
$[1-s_A,c+s_B-1]$. The half-degree span is at most $c$, so the
variance $s_R$ of a rank-weighted row of a factor $R$ is at most
$c(R)^2/4$. Each nontrivial factor has $s_R\ge 1/6$, since two
independent integer rows differ with probability at least $1/3$.
The atom bound used here follows from [Kronheimer–Mrowka](https://arxiv.org/pdf/1005.4346#page=1)
and [Lewark–Zibrowius, Theorem 3.16](https://arxiv.org/pdf/2208.13612#page=18)
as in Trial 15 §4. Over $\mathbb F_2$ the reduced rank is odd and at
least three, with one survivor and pairs in different rows.

For every constructed $K$, the reduced tensor product and
[Lackenby, Theorem 1.1](https://arxiv.org/pdf/0805.4706#page=1)
give
```math
  1/6\le s_K=\sum_R s_R
   \le (x/4)\sum_R c(R)\le38x\,c(K)\le76Nx .
```
The sums include repetitions. For the original estimate, the interval
of radius $2\sqrt{ns_K}$ about the mean of the $n$-sample sum
contains at least $3/4$ of the mass and at most $5\sqrt{ns_K}$
integers. Thus the collision probability satisfies
$p_n\sqrt{ns_K}\ge9/80>1/9$. Together with $y=np_n^2\le4$ and
$k\ge N/(2x)$ this proves (1) with $4\cdot81\cdot76 e^4<2\,000\,000$.

**Sharper constant.** For a unit $K\ne U$ with row $X$, put $s=s_K$.
Fourier inversion of the collision probability integrates
$\lvert\mathbb E\exp(iu(X-\mathbb E X))\rvert^{2n}$ over
$[-\pi,\pi]$ against $du/(2\pi)$. The real part before taking the
power is at least $1-su^2/2$ by the cosine inequality. For $n\ge32$
and $s\ge1/6$, the region $|v|=|u|\sqrt{ns}\le2$ is contained in
the integration range, with positive lower bound. Since
$(1-a/b)^b$ increases for $b>a\ge0$,
```math
 p_n\sqrt{ns}\ge
 \frac1\pi\int_0^2(1-v^2/(2n))^{2n}\,dv
 \ge \frac1\pi\int_0^2(1-v^2/64)^{64}\,dv > 0.274.
```
For the last step the second integral before division by $\pi$ is
at least
```math
 2\sum_{j=0}^9\frac{(-1)^j\binom{64}{j}}{16^j(2j+1)}
   =\frac{5660965036273}{6525665935360}>0.867 .
```
The remaining terms from $j=10$ alternate with decreasing magnitudes,
starting positive, and $\pi<22/7$.

With $a=0.274^2$, set $z=a/(76Nx)$. The constructed units have
$z\le y\le4$. On this interval $y e^{-y}$ has minimum at $z$,
since $4e^{-4}>a/76$. Thus every weight is at least
$z(1-a/76)$. Multiplying by $\frac{k}{2}\binom{k+r-1}{r-1}$
and using $4\cdot76/[a(1-a/76)]<4054<4096$ proves
```math
 \binom{k+r-1}{r-1}\le4096\,x^2Z_N .
```
This holds in particular at the prescribed index $n=256[2(2N+1)]^6$.

## Interval asymptotics

Trial 15 §§3–5 apply on the whole budget $2N$. In the nonunit bound,
the progression length $k'=2bd/\ell^2$ in its notation is integral
since $\ell\mid b,d$. In the range $[0,nD]$ the filtered polynomial
has consecutive zero blocks of length at most $r'^2D-1$, where
$r'=d/\ell$ and $D=2b/\ell$. Indeed a missing block of
$r'D$ progression terms would split the polynomial into two parts
with disjoint operator images, after reversal if needed. The nonzero
upper part would then exceed the Wronskian order bound
$r'(r'-1)D$. The binomial conditioning in §4 fixes divisibility by
$\ell$ because the two chosen atoms differ by $d$. The peak loss
is bounded by its unconditional mean, so no independence of the
divisibility event and the number of fair choices is needed. This yields
$y\ge16[2(2N+1)]^2$ for nonunits. The diagram count
$\exp(O(N\log(N+1)))$ leaves $O(e^{-cN^2})$ in the interval.

For $q=0$ this accounts for the entire interval. For $q=1$ set
$\alpha=\inf_m c(P^{\#m})/m\ge2g(P)>0$. Subadditivity gives convergence
to $\alpha$. For any small fixed $\epsilon>0$, the powers in the
interval contain all integers in $(N/\alpha,2N/(\alpha+\epsilon)]$
and are contained in $(N/(\alpha+\epsilon),2N/\alpha]$ for all large
$N$. The fixed-prime Fourier limit and $p_n(P^{\#m})=p_{nm}(P)$
give $(A_P+o(1))/m$ uniformly there, including the exponential factor.
Letting $\epsilon\downarrow0$ gives $A_P\log2$.

For fixed $2\le q<\infty$ the index at $2N$ works for both
cumulative sums. There are finitely many active supports. The
off-maximum integral is $O(\rho^n)$, $0<\rho<1$, negligible
uniformly compared with $(nm)^{-1/2}$ for $m\le2N$. Near each
maximum the rescaled logarithm has error $O(v^4/(nm))$ on bounded
sets and a Gaussian upper bound on the original neighborhoods. This
recovers the uniform weight in Trial 15 §2. Its finite inner hull
approximation rounds down diagram multiplicities and leaves a bounded
nonnegative integer remainder. The $m<\delta N$ error is
$O((\delta N)^{q-1})$. Away from this region the faces and fixed sets
of nontrivial reversal have weight $O(N^{q-2})$ in total. Thus the
same $C_q>0$ applies at either budget, yielding
$(2^{q-1}-1)C_qN^{q-1}(1+o(1))$ by subtraction. For $q=\infty$
choose fixed $x$ with $A(x)-1>b$ in (1) for any requested $b>0$.
These four alternatives give both stated liminf criteria including
$D=1$.

## Stretched exponentials

Fix $d>0$ and $\gamma=d/(1+d)$. If $A(x)=O(x^d)$, extend the
bound to all positive reals using the step function. For
$F(t)=\int_0^\infty e^{-u}A(u/t)\,du$ we have $t^d F(t)=O(1)$
uniformly for $t>0$, tending to zero as $t\downarrow0$ in the
little o case. The integrable majorant is $C e^{-u}u^d$.
The scaled logarithm of the Euler product has majorant
$C'\sum_{j\ge1}j^{-1-d}$, proving both asserted product estimates.
Every unit is a sum of prime units by additivity of Jones span and
the value and derivative at one. Lackenby bounds the total cost through
$2N$ by $304N$, so counting oriented multisets overcounts the
unoriented types. At $t=\epsilon N^{-1/(1+d)}$ the limsup of
$N^{-\gamma}\log(1+Z_N)$ in the little o case is at most
$304\epsilon$ for every fixed $\epsilon>0$.

For the reverse implication take $r=A(x)\ge1$, $N=rx$. There are at
least $2^{r-1}$ choices in $\binom{2r-1}{r-1}$ by the binary
choices of multiplicities of the $r-1$ other primes. Taking logs
in (1) and dividing by $(rx)^\gamma$ gives directly
```math
 \left(\frac{r}{x^d}\right)^{1-\gamma}
 \le C\,\frac{\log(2x)}{x^\gamma}
       + C\,\frac{\log(1+Z_{rx})}{(rx)^\gamma}.
```
This covers both versions uniformly, and the conclusion is automatic
when $r=0$. The limsup formula follows by varying $d>0$ on either
side of the upper exponent of $A$, using nonnegativity at exponent
zero and the diagram count for the upper bound one at infinity.

For the last consequence I use the stated affine-grid theorem in
[Detection 4, §4](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/ab17fb76c90e6d98f90120aca6980a79e43abd7a/Detection_4/04-effective.tex)
as an input. Its $c_g$ counts are lower bounds for counts by minimal
crossing number because $c\le c_g$. A positive-dimensional grid of
distinct prime types gives $A(x)\ge b x^d$ eventually. At
$x=\lfloor N^{1/(1+d)}\rfloor$ the number
$\min(k,A(x)-1)$ is $\gg N^\gamma$. Allowing zero or one copy of
each of that many primes in the multiset gives the desired lower bound
after subtracting $O(\log N)$ from the logarithm. This excludes
infinitely many prime units at any one bounded diagram genus under
the stated subsequence condition. It gives no uniform genus cutoff.

## All cable slopes for a single prime unit

Use preferred framing and $C_{m,p}=m\lambda+p\mu$, with $m\ge2$
and $\gcd(m,p)=1$. In [Kalfagianni–Tran, equation (3)](https://arxiv.org/pdf/1501.01574#page=11)
use $q_{\rm cable}=m$ and color two. The terms at $k=\pm1/2$
give unreduced colors $m+1,m-1$ with multipliers
$t^{p(m-1)/2},-t^{p(m+1)/2}$, respectively. Dividing by the
unknot color two and using
$[j]=t^{(1-j)/2}(1-t^j)/(1-t)$ yields [prime.md](prime.md) (4).

For any two companions with reciprocal adjacent reduced colors put
$D_\pm=J_{m\pm1}(K)-J_{m\pm1}(L)$. Equality of the cable Jones
polynomials at this same slope gives
```math
 D_+=R(t)D_-,\qquad
 R(t)=t^{p+1}\frac{1-t^{m-1}}{1-t^{m+1}},\qquad
 R(t^{-1})=t^{-2p}R(t).
```
The identity and its inversion force $D_-=D_+=0$ in
$\mathbb Q(t)$, since $p\ne0$. The converse follows from (4).

When $q=1$, the mirror of the sole oriented prime unit $P$ must
be $P$, so each zero-framed reduced color is reciprocal by mirror
duality. Every unit is $P^{\#u}$ for $u\ge0$, including $U$.
If $u\ne v$, equality of their adjacent colors forces
$J_{m\pm1}(P)^{|u-v|}=1$ by multiplicativity and cancellation.
Both are identically one since they take value one at $t=1$.
This includes $m=2$ where $J_1=1$ automatically.

For completeness, these two trivial colors make every
$C_{m,1}(P^{\#a})$, $a\ge1$, a unit by (4).
[Schubert's genus inequality](https://arxiv.org/pdf/1504.06496#page=2)
gives genus at least $ma\,g(P)$. The companion torus is incompressible
outside by nontriviality and inside by nonzero winding. A decomposing
annulus in the cable exterior is incompressible since its core has
linking number one in absolute value. After minimizing intersections
with the torus only essential circles could remain. They would each
link the cable once, impossible on the torus where every linking
number is a multiple of $m$. The resulting decomposing sphere lies
inside the solid torus and bounds a ball there. Its local arc becomes
an arc cut from the unknot $T(m,1)$ after unknotted reembedding, hence
is trivial in that ball. This contradicts decomposition. The cables
would therefore supply infinitely many distinct prime units, against
$q=1$. Thus **every fixed coprime slope of winding at least two gives
an injective ordinary Jones polynomial on the cables of units** under
that hypothesis, with either sign of $p$.
