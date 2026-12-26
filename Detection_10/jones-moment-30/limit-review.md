# A radial proof of the limit, including tied moduli

I reviewed the proposed extension of [the finite-sum argument](synth.md)
at the [round baseline](target.md), sibling 86ed3865ded031693776f7a9decb3c9e98f73b95
and prototype through 29. I saw the suggested phase argument before
reconstructing the implication. The limit and the zero criterion hold.
Varying the radius gives a shorter proof and avoids any regularity
assumption on the distribution of the phases.

## Finite sums

Let $F_n=\sum_j c_j f_j^n$ for a nonempty finite family of nonzero
integral Laurent polynomials in $A$, with $f_j(1)=1$. Combine identical
bases by summing their coefficients and drop zero sums. Assume at least
one base remains. All maxima below use the remaining bases. Then $F_n$
is nonzero for all sufficiently large $n$, and on the unit circle
with normalized angular measure $\mu$,
$$
  n^{-1}\log|F_n|\longrightarrow \log\max_j|f_j|
       \quad\text{in }L^1(\mu).
$$
In particular its mean gives the claimed limit for $n^{-1}\log M(F_n)$.

Write $A=e^{x+i\theta}$. For two distinct remaining bases $f,g$,
the angular Fourier coefficients of $|f|^2-|g|^2$ are Laurent
polynomials in $e^x$. At least one is nonzero. Otherwise $f/g$ would
have constant modulus one on an open disk avoiding its poles and
would be constant, necessarily one by normalization. Hence only
finitely many radii can have any identically tied pair.

Fix any other radius. Outside a finite set of angles the maximum is
positive and unique, and every coefficient is nonzero. Dividing by the
largest base to the power $n$ proves the pointwise limit there, as well
as eventual nonvanishing of the polynomial. Put
$$
 u_n(x)=n^{-1}\int\log|F_n(e^{x+i\theta})|\,d\mu,\qquad
 v(x)=\int\log\max_j|f_j(e^{x+i\theta})|\,d\mu .
$$
Every exponent of $F_n$ lies in $[-Bn,Bn]$ for some fixed $B$.
Factor $F_n=a A^\ell\prod_{i=1}^D(A-\alpha_i)$ with $\alpha_i\ne0$.
By Jensen,
$$
 n u_n(x)=\log|a|+\ell x+\sum_i\max(x,\log|\alpha_i|).
$$
Thus $u_n$ is $B$-Lipschitz since its slopes lie between $\ell/n$
and $(\ell+D)/n$. Its value at zero is bounded below by zero by
integrality and above uniformly by the coefficient mass bound
$n^{-1}\log\sum_j\|c_j\|_1\|f_j\|_1^n$. On every fixed circle the
centered logarithm of a single root factor has $L^2$ norm at most
$\pi/\sqrt{12}$ by the Fourier series of $\log|1-\rho e^{i\theta}|$
with $0\le\rho\le1$ after scaling and rotation. At $\rho=1$ the
series converges in $L^2$ by square summability and agrees with the
logarithm off the zero. Since $D\le2Bn$, the normalized logarithms
are bounded in $L^2$. Uniform integrability gives $u_n(x)\to v(x)$
at every nonexceptional radius.

The same single-polynomial bounds give uniform $L^2$ control of
$\log|f_j(e^{x+i\theta})|$ for $|x|\le1$, hence also of their maximum.
Pointwise continuity away from finitely many zeros at $x=0$ proves
$v(x)\to v(0)$. Taking nonexceptional $x\to0$ and using
$|u_n(0)-u_n(x)|\le B|x|$ proves convergence of the means at zero.
On that circle the positive part of the pointwise difference in the
claim is bounded by $n^{-1}\log\sum_j\|c_j\|_1$. Its integral tends
to zero, so convergence of the means also forces the negative part
to tend to zero in $L^1$.

**Check of the proposed phase proof.** That route works as well.
On a compact subarc avoiding zeros and changes of maximal modulus
class, choose one maximal base $f_0$ and denote the ratios of the
other maximal bases to it by $r_i$. For each integer vector $m$,
$r^m$ is either identically one (evaluate any constant at $A=1$)
or has phase derivative nonzero except at finitely many points.
Deleting short neighborhoods of those points and changing variables
to the phase on the remaining pieces proves decay of its $n$th
Fourier integral against any continuous weight. Character approximation
therefore gives the stated product limit for the base angle and the
phases, with Haar probability on the annihilator of the relation
lattice. This lattice is saturated since a rational function with a
constant positive power is constant. By integer basis change the
annihilator is a torus. The distinct bases give distinct characters
there, including the identity. Their weighted sum is a nonzero
trigonometric polynomial for almost every base angle and has Haar-null
zero set by induction and Fubini. The lower classes are uniformly
exponentially small after division by $f_0^n$. For each $\epsilon>0$
bound the probability of a normalized sum smaller than $e^{-n\epsilon}$
by the closed sublevel probability at fixed $\delta>0$, take limsup,
then let $\delta\downarrow0$. Exhausting the arcs proves convergence
in measure. This argument requires no claim of pointwise convergence
on tied arcs.

## Applying the limit to a fixed sequence of patterns

Use the zero-framed $P$ with gap $\sigma_1^3$ in
[the transition proof](mah-pattern.md) and [its independent check](ladder-review.md).
Here $e_r$ denotes the annular label of dimension $r+1$. The identity
at $A=-1$ gives every diagonal transition, and the cubic calculation
gives every $r\to r+2$ for $r\ge2$. I reran [the ordinary parallel
check](mah-ordinary.py), recovering the two nonzero cubic entries
$-1152,-4032$ and the four zero entries. I use the cumulant argument
there for the general transition.

For each $d\ge1$ choose a composition $Q$ of $d$ twisted copies with
all labels $2,4,\ldots,2d+2$ present in $Q(e_2)$. Indeed, when applying
$T^kPT^{-k}$ to a finite vector, the incoming terms for each target,
after removing the common outgoing twist, have pairwise distinct
slopes $-s(s+2)$ of their highest $A$-degrees in $k$. Every target
with an incoming term survives for all sufficiently large $k$.
This works simultaneously for the old labels and the new largest
required one. Here $T(e_s)=(-1)^s A^{s(s+2)}e_s$.

Finally set $S_d=T^k Q T^{-k}$. This just adds $k$ to every twist
parameter, preserving the number of factors and the preferred framing.
Write $Q(e_2)=\sum_r b_r e_r$ with only nonzero terms. All $r$ are
even. Set $I_d=\{r+1:b_r\ne0\}$, possibly including dimension one.
Then
$$
 [3]J_3(S_d(K^{\# n}))=
 \sum_{j\in I_d} c_j(A) f_j(A)^n,\qquad
 c_j=[j]b_{j-1}A^{k(j^2-9)},\qquad f_j=J_j(K;A^{-4}).
$$
Choose $k$ large enough to separate both the highest and the lowest
degrees of the $c_j$, including the quantum dimensions. This is possible
by their distinct slopes, independently of $K$. No nonempty subset of
coefficients sums to zero. The quantum integer $[3]$ has measure one,
and the power substitution preserves circle measure. Thus for every $K$
$$
 L_d(K):=\lim_{n\to\infty}\frac{\log M(J_3(S_d(K^{\#n})))}n
       =\int\log\max_{j\in I_d}|J_j(K;t)|\,d\mu(t).
$$
The maximum includes all surviving dimensions, which can go beyond
$2d+3$. For each fixed $d$, the ordinary polynomial is $W^d V_K^n$
where $W=V_{P(U)}$. Twisting preserves the ordinary multiplier since
$P(z)$ is a multiple of the core.

## The zero criterion

For every $j\in I_d$ one has $L_d(K)\ge\log M(J_j(K))\ge0$.
If $L_d(K)=0$, each individual mean vanishes and each difference
from the pointwise maximum of logarithms is nonnegative with zero
integral. Hence all active moduli agree everywhere by continuity.
Dimensions three and five are both present. By the Habiro expansion
in [Note 15B, Sections 4 and 6](../../Detection_9/jones-moment-15/satellite15.tex),
$$
 |J_j(K;e^{i\theta})|^2
     =1-2(j^2-1)H_1(1)\theta^2+O(\theta^3).
$$
Comparing these two dimensions gives $H_1(1)=0$. For any active
polynomial, removing a monomial leaves a polynomial with nonzero
integer constant term. Jensen and measure one force every root onto
the unit circle, with none at one. Each such root $\alpha$ contributes
$|1-\alpha|^{-2}>0$ to the second derivative at zero of
$\log J_j(K;e^h)$, whereas the monomial contributes zero and the
expansion gives total zero. Thus there are no roots. Value one and
first derivative zero at one force $J_j=1$. The converse is immediate.

Consequently $L_d(K)=0$ for every $d$ if and only if **all** colors
equal one. Indeed this first gives every odd dimension. For $n>r$,
the common Habiro truncation gives $X_n-X_r\mid J_n-J_r$ with
$X_i=t^i+t^{-i}$. For unbounded odd $n$ this divisor has unbounded
span and the dividend is the fixed $1-J_r$. It must vanish. No
assumption on the ordinary polynomial enters this equivalence.

## A single determinant-one polynomial

For $d=1$ one explicit choice is $S_1=T^{200}PT^{-200}$. In the
diagram framing the double has 252 crossings, so every state has
at most $254$ circles by changing the pairings at the crossings
one at a time from the original two components. Thus the coefficients
of $P(e_2)=P(z^2)-1$ before framing correction have $A$-exponents
in $[-760,760]$. The basis change is integral and constant and the
dimensions through seven add at most 12 at either end. The preferred
framing contributes a common shift. The twist separates offsets by
at least $8\cdot200>1544$, proving separation at both ends.

For the fixed $W$, I checked the stripped trace independently of the
jet calculation using [Note 08's script](../../Detection_9/jones-moment-08/fresh.py)
with the three extra generators. The following reproduces the check
from the Detection_10 directory in Python.

~~~python
from runpy import run_path
s = run_path("../Detection_9/jones-moment-08/fresh.py")
w = [1]*3 + s["B"]
a = s["exact_trace"](w)
assert all((k+20) % 4 == 0 for k in a)
W = {-(k+20)//4: -v for k, v in a.items()}
assert (min(W), max(W)) == (-19, 18)
assert sum(W.values()) == 1 and sum(k*v for k,v in W.items()) == 0
assert sum((-1 if k % 2 else 1)*v for k,v in W.items()) == 1
~~~

The sign and shift are fixed by the value and derivative at one.
Thus $W$ has span 37 and determinant one. For $V_K=1$, $J_3(K)\ne1$,
the outputs are prime by [Note 08, Sections 7–8](../../Detection_9/jones-moment-08/companions.tex)
as checked for this gap in [the transition review](ladder-review.md).
They have $V=W$ and crossing cost at most $1263+15n c(K)$ by the
three-strand construction. Their measures grow as $\exp(nL_1(K)+o(n))$
with $L_1(K)>0$. In fact even with zero twists the identical-base
class of $J_3(K)$ survives since its coefficient evaluates to 3 at
$A=-1$ and all others to zero. Then the limit is at least
$\log M(J_3(K))>0$ by the same root argument using $V_K=1$.

With the separated degrees the outputs also have eventually strictly
increasing third-color spans. The highest exponent of each summand
is affine in $n$, and the intercepts are distinct. Hence there is
a unique eventual maximum, and likewise a unique eventual minimum.
The difference has slope at least the positive span of $f_3$, and
division by $[3]$ only subtracts a constant span. Thus for all large
$N$ one obtains $\gg_K N$ distinct third colors of measure at least
$\exp(\eta_K N)$ through $N$ crossings for some $\eta_K>0$, by taking
$n$ in the upper half of the available interval. This is exponential
growth of measure, with a linear lower bound on the count for one
fixed twist.

## A larger count by varying all twists

Assume $V_K=1$ and $J_3(K)\ne1$. For **each fixed** $d\ge1$ there
are $\gg_{K,d}N^{d+1}$ distinct third colors on primes through $N$
crossings at ordinary polynomial $W^d$, each of measure at least
$\exp(\eta_{K,d}N)$ for some $\eta_{K,d}>0$. In particular the count
at $W$ is at least quadratic.

To prove this, apply $P_{k_i}=T^{k_i}PT^{-k_i}$ in order $i=1,\ldots,d$
on the skein side starting at $e_2$. This specifies the nesting order
of the actual satellite by substitution. Write $q_r=r(r+2)$.
For a path $p=(2=r_0,r_1,\ldots,r_d)$ of nonzero transitions define
$$
 a_{p,i}=q_{r_i}-q_{r_{i-1}},\qquad
 b_p=[r_d+1]\prod_{i=1}^d [e_{r_i}]P(e_{r_{i-1}}),\qquad
 g_p=J_{r_d+1}(K;A^{-4}).
$$
All labels are even, so the unreduced third color on companion
$K^{\# n}$ is
$$
 F_{n,k}=\sum_p A^{a_p\cdot k} b_p(A)g_p(A)^n.
$$
The set of paths is finite by the seam bound. Their vectors $a_p$
are pairwise distinct since partial sums recover the labels. For
some fixed $B>0$, all supports of $b_p g_p^n$ lie in $[-Bn,Bn]$
for every $n\ge1$.

Take a real vector $v$ with positive coordinates such that all numbers
$a_p\cdot v$ are distinct, avoiding finitely many hyperplanes. Scale
it so the gaps exceed $6B$, then choose a closed box $D$ of positive
volume about $v$ in the positive orthant with
$|a_p\cdot(y-v)|<B$ for all $y\in D$ and all $p$. For a large integer
$R$, take integers $R\le n\le2R$ and $k\in RD\cap\mathbb Z^d$.
Each path occupies its own fixed degree interval of radius $3BR$
centered at $R a_p\cdot v$. The constant path retrieves $b_p g_p^n$
with $g_p=J_3(K;A^{-4})$ of positive span, so it determines $n$.
For each $i$ there is a path jumping from 2 to 4 only at step $i$
and otherwise diagonal. Its degree shift is $16k_i$. Since $n$ is
known, its highest exponent retrieves $k_i$. Thus all the outputs
have distinct third colors, also after dividing by $[3]$.

The logarithmic measures divided by $n$ converge uniformly in this
family to $\int\log\max_p|g_p|\,d\mu$. To check this, pass along any
sequence to a subsequence with $k/n\to\lambda$, where $a_p\cdot\lambda$
are all distinct by construction. On the circle of radius $e^x$
the limiting amplitudes are $e^{x a_p\cdot\lambda}|g_p|$.
At angle zero their logarithmic derivatives in $x$ at zero are
$a_p\cdot\lambda$, since $g_p(1)=1$ and $g_p'(1)=0$. Hence at every
sufficiently small fixed $x>0$ these amplitudes are pairwise unequal
at angle zero. Their squared differences are nonzero trigonometric
polynomials, so the maximum is unique almost everywhere. A strict
limiting gap gives exponential dominance there even along the
varying sequence. The same degree, coefficient mass, $L^2$ and
Lipschitz bounds apply since $k=O(n)$. The radial proof now gives
the asserted limit by letting $x\downarrow0$. It is independent of
the subsequence and positive by the constant path and the root
argument. This proves uniformity.

All these outputs are prime, with ordinary polynomial $W^d$ and
cost $O_{K,d}(R)$ by iterating $c(P_k(C))\le63+6|k|+15c(C)$.
Taking $R$ a sufficiently small fixed fraction of $N$, rounded down,
gives the count and measure bounds. The ordinary polynomial changes
with $d$.

## Logical consequence

If any ordinary unit has a nontrivial color, one can obtain an
ordinary unit with nontrivial third color. For a first discrepant
odd index $a\ge5$, choose even $p$ with $a=2p\pm1$. Both $p\pm1<a$.
The two sign cables of [Note 15B](../../Detection_9/jones-moment-15/satellite15.tex)
therefore have ordinary polynomial one, and the invertible two-sign
system forces at least one to have third color different from one.
The case $a=3$ needs no cable. Hence sublinear maximum logarithmic
measure on primes at this single $W$ would imply that every ordinary
unit has all colors one. This upper bound is unproved. The outputs
have nonunit ordinary polynomial, so the argument leaves detection,
prime-unit finiteness, absolute counts, and the strict comparison in
the round target unresolved.
