# A test using just the third color and the original interval

Keep the [interval weights](mixed.md) on **all** knot types, with distinct mirrors counted separately and reversals identified. The zero-framed reduced Jones colors have $J_1=1$, $J_2=V$. Define one finite, uncapped sum
$$
 E_N=\sum_{N<c(K)\le 2N} w_N(K)\,\|J_3(K)\|_2^2,\qquad
 \left\|\sum a_j t^j\right\|_2^2=\sum |a_j|^2 .
$$

**Theorem.** Ordinary Jones detection is equivalent to
$$
                   \liminf_{N\to\infty} E_N^{1/N}\le1.
$$
In fact detection gives limit zero. If a nontrivial unit $P$ exists, then
$$
 \liminf_{N\to\infty} E_N^{1/N}\ \ge\
 \begin{cases}
 \sqrt 2,&J_3(P)=1,\\
 \|J_3(P)\|_2^{\,4/c(P)}\ge 3^{2/c(P)},&J_3(P)\ne1.
 \end{cases}
$$
The first lower bound holds even for a nontrivial knot $P$ with $J_3(P)=1$ but with no ordinary hypothesis. No detection property for higher colors is assumed.

**Proof.** The contribution of all nonunits is $O(e^{-bN^2})$ for some $b>0$. Indeed the [unmultiplied estimate](../jones-trial-21/RESULTS.md) has this form. The reduced third color has coefficient norm at most exponential in crossing number. To see this, use the unreduced annular basis element $e_2=z^2-1$ where $z$ is the core. In a diagram with $c$ crossings, correct the framing by at most $c$ curls, then use two parallels with at most $8c$ crossings. The unreduced bracket is a sum over at most $2^{8c}$ states, each a monomial times a power of the loop value $-A^2-A^{-2}$ of exponent at most $8c+2$ by smoothing the two-component diagram. Thus its coefficient one-norm is $\exp(O(c+1))$, and the exponent range has length $O(c+1)$. Subtract the empty term. To reduce, divide by the color dimension $[3]=A^4+1+A^{-4}$. This is an exact Laurent division by [the reduced Habiro formula](../jones-trial-23/rigidity.md#2-a-bounded-number-of-eigenvalues-forces-termination), with the usual variable $t=A^{\pm 4}$. The reciprocal of $1+A^4+A^8$ expands as $(1-A^4)/(1-A^{12})$, with bounded coefficients. Division therefore retains the exponential bound.

For a nontrivial $P$ with $J_3(P)=1$, the winding-zero construction and padding in [the proof of case 2](mixed.md) give $2^{N/2-o(N)}$ ordinary units in the interval, with no assumptions on the covers. Each has weight $\ge\gamma/N^2$ and squared norm at least one by integrality and $J_3(1)=1$, where the argument one denotes evaluation of the polynomial at $t=1$.

Otherwise take $V_P=1$ with $P\ne U$, $J_3(P)\ne1$, and $a=c(P)$. Write $f=J_3(P)$. By the [Habiro formula](../jones-trial-22/colors.md), $f(1)=1$ and $f'(1)=0$. Thus $f$ is not a monomial. Its integer coefficients sum to one and their squared sum is odd, hence at least three. Take the predecessor $m$ of the first index for which the crossing number of a connected power exceeds $2N$. Such an index exists by genus. Then
$$
 2N-a<c(P^{\# m})\le2N,\qquad m>2N/a-1.
$$
This unit lies in the interval once $N\ge a$. Multiplicativity, Parseval and Jensen on the unit circle with probability Haar measure give
$$
 \|J_3(P^{\#m})\|_2^2
   =\int |f|^{2m}\ \ge\ \left(\int |f|^2\right)^m
   =(\|f\|_2^2)^m .
$$
Its weight is at least $\gamma/N^2$. Taking $N$-th roots proves the claim. This also gives the lower bound $\max_{|t|=1}|f(t)|^{4/a}$ by convergence of the $L^{2m}$ norms to the supremum.

**Where a new estimate is required.** In the absence of a nontrivial $J_3=1$ example, the original count alone could be polynomial even in the presence of a unit. The multiplier records the cost of a single repeated factor in that case. The inequality $E_N\ge Z_N$ makes an argument using just the previous upper bounds insufficient. Even assuming prime finiteness, the mixed sum would grow exponentially if there were a prime exception.

## The rate under prime finiteness

More generally suppose a nontrivial unit exists and $\limsup Z_N^{1/N}\le1$. This includes a finite positive prime count by the [interval theorem](../../Detection_6/jones-trial-16/RESULTS.md). Then
$$
 \lim_{N\to\infty} E_N^{1/N}
 = \sup_{P\ne U,\ V_P=1}
             \left(\max_{|t|=1}|J_3(P;t)|\right)^{4/c(P)}
 =: R,\qquad 1<R<\infty .
$$
The supremum includes composites. The same padding argument from any nontrivial knot with $J_3=1$ would make $\liminf Z_N^{1/N}\ge\sqrt2$, so all the indicated colors are nonconstant. The exponential norm bound gives finiteness of $R$. The preceding proof gives the lower bound for each $P$, hence for their supremum. For an interval unit $K$ its squared coefficient norm is at most its squared circle maximum, bounded by $R^{c(K)/2}\le R^N$. Thus $E_N\le R^N Z_N+O(e^{-bN^2})$. This proves equality. In particular, **failure of convergence of $E_N^{1/N}$ would force infinitely many prime exceptions**. No crossing additivity is used.
