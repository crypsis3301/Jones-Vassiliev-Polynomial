# How sparse could infinitely many primes be in the counting argument?

This is an obstruction for the numerical method. The objects here are formal
graded vector spaces. There is no claimed realization by knots. We test
the interval count, the visibility alternative, additive costs, and the
known relative rarity bound. The construction imposes no satellite or
tangle identities.

**Claim.** For each prescribed function $f(N)\to\infty$ there is
such a model, depending on $f$, with infinitely many oriented prime units and
```math
 Z_N/N^a\longrightarrow\infty\quad(a>0\text{ fixed}),\qquad
 Z_N=o(N^{f(N)}).
```
All units at each fixed genus form a finite set. The model can instead
be stopped at any prescribed positive finite number of prime units,
retaining the upper bound and compatibility but losing the superpolynomial lower bound.
Replace $f$ by its nondecreasing tail infimum before the construction.

**Construction.** Use the free commutative monoid and the nonunit primes
from [Trial 15, Section 6](../jones-visibility.tex).
Add distinct unit generators $P_i$ for $i=1,2,\ldots$ with arbitrary
strictly increasing positive genera $h_i\ge i$, so large that
$f(5h_i)\ge4i+4$. Give each cost $a_i=10h_i$, additive under sums.
Fix each under reversal and mirror. Use the same bigraded space on
each $P_i$ as on the one exceptional generator in that section.
In detail, take the row polynomial $H=1+4(t+t^{-1}+t^2+t^{-2})$,
put opposite Euler signs in equal numbers in each nonzero row
and a positive sign at zero, and tensor the space with its graded dual.
This gives rank $289$, row variance $80/17$, row step one, and Euler
polynomial one. All formal products use tensor product. For a unit
with $m\ge1$ factors, the visibility probability is
```math
 p_n=[t^0](H/17)^{4mn},\qquad
 n p_n^2=(17/(320\pi)+o(1))/m .
```
The error tends to zero uniformly as $n\to\infty$ by the one-variable
Fourier estimate, since $mn\ge n$. Thus the weights on these units are
bounded above and below by positive constant multiples of $1/m$
for large $n$.

The other generators have genus $h\ge1$, cost $4h+\sum v_i$ and a
positive integral vector $v$ of length $6h-3$ as label. Use one vector
of cohomological degree $j$ in each row $-2\le j\le2$.
For any product with a nonunit factor the mirror powers have Euler
support containing $[-4n,4n]$ without gaps, by alternation of signs.
The row variance is at most the product's cost. Hence their total
contribution to $Z_N$ is exponentially small by Chebyshev and the
bound $\exp(O(N\log(N+1)))$ on the number of lists through $2N$.
The summability estimates at bases $10.1$ and $10.101$ also hold.
Indeed for $x=1/10$ the sum of the prime weights $x^{c(P)}$ is bounded by
```math
 \sum_{i\ge1}x^{10i}+\sum_{h\ge1}x^{4h}(x/(1-x))^{6h-3}<\infty.
```
The product over primes of $(1-x^{c(P)})^{-1}$ therefore converges.

**Choice of budget.** In the interval $(N,2N]$ the genus choice gives
$A(2N)\le f(N)/4$ for every sufficiently large $N$, and the number
of unit products is at most $(2N+1)^{A(2N)}=o(N^{f(N)})$. This gives
the upper bound. For every fixed $d$, products of the first $d$
generators alone have $\gg_d N^d$ multiplicity vectors in the interval.
For example choose each positive multiplicity between $1.2N/(d a_i)$
and $1.8N/(d a_i)$. Each has $m=O(N)$, giving $Z_N\gg_d N^{d-1}$.
Now let $d$ be arbitrarily large.

At genus at most $g$, at most $g$ generators are available and there
are at most $(g+1)^g$ unit products. Meanwhile at least
$\binom{N-4g}{6g-3}$ nonunit generators meet the two budgets for
$g\ge2$ and $N\ge2^{15g}$. The fraction is at most
$2^{O(g\log(g+1))}N^{-6g+3}$, again compatible with the earlier
rarity estimate. The one-budget dilation law also holds by the
free-monoid argument of [Trial 11](../../Detection_5/jones-dilation.tex).

Thus a bound that allows **any prescribed exponent tending to infinity** in
$N^{f(N)}$ cannot by itself prove prime finiteness from these numerical
properties. This is why a fixed-power estimate has a distinct role.
