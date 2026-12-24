# Different tangles in the marked slots

Work with [the notation and probe](diagonal.md) at ab17fb76. The following extension needs no assumption of identical inserted tangles or of an exterior identity in an independent variable. Write **L** for the vanishing lower logarithmic rank rate on prime exact units.

Take a knot diagram $K_0$ with $k\ge1$ straight two-wire slots. At slot $i$ take a horizontal two-string tangle $T_i$ with cap closure $C_0(T_i)$ an exact unit. Write $[T_i]=f_i I+g_i E$, $h_i=f_i+\delta g_i$, $\lambda_i=f_i/h_i$ in the notation of [the projector calculation](strategy.md). These $\lambda_i$ are nonzero integral Laurent polynomials, since $h_i$ is a signed monomial and $f_i(1)=\pm1$. Let $J_n$ fill all slots with $T_i^n$ respectively, $n\ge0$.

Suppose the knots $J_n$ have $V=1$ at the $2^k+1$ indices $0\le n\le2^k$. Then all $J_n$ have $V=1$. Assume in addition there are positive integers $w_i$ such that for all subsets $B,C\subseteq\{1,\ldots,k\}$,
```math
   \prod_{i\in B}\lambda_i=\prod_{i\in C}\lambda_i
   \quad\Longrightarrow\quad
   \sum_{i\in B}w_i=\sum_{i\in C}w_i.                     \tag{1}
```
This holds automatically when every $\lambda_i$ has positive span, by taking $w_i$ to be its span. Then under **L**
```math
                 a(J_n)=a(K_0)\left(\prod_{i=1}^k a(C_0(T_i))\right)^n
                 \qquad(n\ge0).                          \tag{2}
```
Thus one may also descend at $J_1$ if the straight diagram and the individual cap diagrams are strictly cheaper. All hypotheses are on exact knot polynomials and finite tangle data. The separation test below gives a version starting from one unit index.

## Detecting the polynomial identities

Orient the exterior as for $K_0$ and give each $T_i$ the induced orientations. Its cap closure need not respect these orientations. Let $s_i$ be its writhe *with the inserted orientations*. Put $u=\prod_i h_i(-A^3)^{-s_i}$, a signed monomial. Write $P(x_1,\ldots,x_k)=\sum_B b_B\prod_{i\in B}x_i$ for the closed bracket with $x_i(I-E/\delta)+E/\delta$ in slot $i$, corrected by the writhe of $K_0$, with no denominator clearing. The coefficients are in $\mathbb Q(A)$. Put $\lambda_B=\prod_{i\in B}\lambda_i$. Then
```math
               V_{J_n}(A^{-4})=\sum_B b_B(u\lambda_B)^n .
```
The writhe is additive because each through strand retains its orientation at successive slots of the product. The use of $u$ accounts for the possible difference of the inserted and cap orientations. Subtract one and group equal bases. There are at most $2^k+1$ distinct bases, so the first $2^k+1$ equalities force every grouped coefficient to vanish by Vandermonde invertibility over $\mathbb Q(A)$. This proves exact unity for all $n$ even without (1).

Under (1) no nonempty product equals the empty one. The all-cap coefficient $b_\varnothing$ is nonzero by evaluation at $A=1$. Hence its base $u$ has to be one, to cancel the subtracted one. Thus $b_\varnothing=1$. In every other group the coefficients sum to zero with a common weight by (1). Consequently
```math
                  P(X^{w_1}\lambda_1^n,\ldots,X^{w_k}\lambda_k^n)=1
```
identically for all $n$. The case of arbitrary distinct tangles requires this weighting. A single common exponent would not respect collisions between different subset sizes in general.

## Coloring proof

For fixed $n$ put $w_i j$ copies of the parallel probe from [the simultaneous proof](diagonal.md) before $T_i^n$. The preceding identity at $X$ equal to the normalized through coefficient of the probe raised to power $j$ gives an exact Jones monomial, hence one after normalization. These knots have cost $O(j+1)$ for fixed $n$. A based coloring of $J_n$ extends in precisely $(\prod_i D_{o_i}^{w_i})^j$ ways, where $o_i$ is the order of the difference of the two colors entering the slot and $D_1=1,D_2=D_3=169,D_5=121$. Since the constant coloring contributes base one and all weights are positive, **L** forces every pair of input colors to agree in every coloring of $J_n$, also for $n=0$.

The remaining transfer is the tensor product of the individual equal-input convolutions $Q_{1,i}$ in [the simultaneous proof](diagonal.md). Every factor is real symmetric and invertible, has row sum $a(C_0(T_i))$, and after division by this sum is the identity or a connected stochastic matrix with positive diagonal. The tensor product divided by the product of row sums therefore has eigenvalues of absolute value strictly below one except for the eigenvalue one. The latter projection is the tensor product of identity or uniform projections. Its contraction against the exterior table is strictly positive since the all-identity coloring contributes and every diagonal entry of the projection is positive. Applying the positive-base rank argument separately on even and odd powers as in [diagonal.md](diagonal.md) proves (2), including the initial count.

## A single-index sufficient test

Group $V_{J_n}-1$ by bases as above and multiply by $\delta^k$ to clear denominators. Let $W$ be the width of the union of the exponent supports of $\delta^k$ and the $\delta^k b_B$. Every grouped coefficient has support in this interval. If distinct bases among $1,u\lambda_B$ have distinct highest $A$-degrees and $m>W$, the exact identity $V_{J_m}=1$ alone suffices. Indeed the possible top exponents of distinct nonzero terms are in disjoint translates of this interval, so the largest cannot cancel. All grouped coefficients vanish. The remaining proof is unchanged. The more general separation condition is that every nonzero difference in the list of degrees, multiplied in absolute value by $m$, exceed $W$, still requiring equal degrees to come from identical bases.

This additional descent applies without restricting the ambient knot family. It does not supply the marked slots or the necessary polynomial identities for an arbitrary exact unit. The positive weight condition in particular need not hold if some through coefficients are mutually inverse.
