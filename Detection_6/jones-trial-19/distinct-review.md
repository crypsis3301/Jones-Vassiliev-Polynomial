# Review of different tangles in the marked slots

**Verified as stated**, with horizontal connectivity meaning top to top and bottom to bottom. I reconstructed [distinct.md](distinct.md) from [diagonal.md](diagonal.md), [strategy.md](strategy.md) and [global.md](global.md), using the [boundary convention](transfer.md) at the supplied baseline ab17fb76. The cap-unit hypothesis continues to apply in the one-index version. Positive weights are required for the asserted count formula in both versions.

The question is whether one finite set of rational primes contains all prime divisors of $a(P)=|\mathrm{Hom}(\pi_1Y_2(P),A_5)|$ over nontrivial prime knots with normalized ordinary Jones polynomial identically one. Write $r(X)$ for the multiplicative rank of these counts through crossing number $X$. Finite support implies **L**, the hypothesis $\liminf r(X)/\log X=0$ used below.

## Recovering the exact identity

Write $U=I-E/\delta$ and $H=E/\delta$. They are orthogonal idempotents summing to $I$. The cap functional takes $I,E$ to $1,\delta$, so $h_i$ is the unnormalized cap bracket. It is a signed monomial by exact unity, and $f_i(1)=\pm1$ by crossing switches at $A=1$. Thus $\lambda_i=f_i/h_i$ is a nonzero integral Laurent polynomial and
```math
 [T_i^n]=h_i^n(\lambda_i^n U+H)
```
also holds at zero. The cap writhe can differ from the inserted writhe. Since each wire returns to its own position, the actual writhe is $\mathrm{wr}(K_0)+n\sum_i s_i$. Consequently the bases for $V_{J_n}(A^{-4})-1$ are precisely drawn from $\{1\}\cup\{u\lambda_B\}$, with $u=\prod_i(h_i(-A^3)^{-s_i})$. The subtraction contributes coefficient $-1$ at base one.

For $d$ distinct bases after grouping, the equations at $0,\ldots,d-1$ have determinant $\prod_{p<q}(\beta_q-\beta_p)\ne0$ over $\mathbb Q(A)$. Hence the $2^k+1$ indices $0,\ldots,2^k$ suffice even when the subtracted base is new. All grouped coefficients vanish, giving exact unity at every $n\ge0$ without weights or **L**.

The proposed single-index substitute also works. Clearing $\delta^k$ gives grouped Laurent coefficients $c_\beta$ whose exponents lie in one interval $[a,b]$ of width $W$. For $c_\beta\ne0$ the highest exponent of $c_\beta\beta^m$ lies in $[a,b]+m\deg_A\beta$ by multiplicativity of leading terms, including for negative degrees. The separation condition makes these intervals disjoint, forcing a unique highest term whenever any coefficient survives. This contradicts exact unity at $m$. Only the possible *highest* exponents need separation. Equal degrees for different bases would invalidate this argument. In fact one may test pairwise distinctness of the actual numbers $\deg_A c_\beta+m\deg_A\beta$ for nonzero grouped coefficients directly.

## Weights and growth

The empty coefficient evaluated at $A=1$ has magnitude $2^{h-1-k}$ for the $h$-component all-cap closure, by switching to an unlink. Thus it is nonzero. Positive weights satisfying (1) isolate the empty subset among products equal to one. The base $u$ must then meet the subtraction, so $u=1$ and $b_\varnothing=1$. All other groups have common weight and sum zero. Multiplication of each group by $X^{\sum_{i\in B}w_i}\lambda_B^n$ preserves this cancellation. Taking spans works when all are positive since both extreme degrees add under multiplication. No independence of the slot variables is used.

With probe ratio $\rho=f_{\rm probe}/h_{\rm probe}$, take $X=\rho^j$. The slot ratios are then $\rho^{jw_i}\lambda_i^n$. The leftover factors from cap scalars and writhe are signed monomials. A normalized knot Jones monomial is one by its value and derivative at one. I reran `torus_probe()` and `invertibility()` in [check.py](check.py) with assertions enabled. Both passed. The probe fixes both outputs with multiplicities $1,169,169,121$ at difference orders $1,2,3,5$.

For fixed $n$ the diagrams cost $O_n(j+1)$ and the counts are sums of $(\prod_i D_{o_i}^{w_i})^j$ over based colorings. The constant coloring yields base one and each unequal pair would give a larger positive base. The growth argument in [global.md](global.md) works for every fixed number $s\ge2$ of surviving positive bases. For the first $N$ counts of rank $R_N$, division by each count gives distinct tuples in rank at most $R_N+1$. Each subsum is eventually nonzero by domination. Thus [Evertse, Schlickewei and Schmidt, Theorem 1.1](https://arxiv.org/pdf/math/0409604#page=2) gives $R_N\ge(6s)^{-3s}\log(N-O(1))-2$. By [Lackenby, Theorem 1.1](https://arxiv.org/pdf/0805.4706#page=1) the unit prime factors cost at most $152CN$ for some fixed $C$. Multiplicativity gives $r(152CN)\ge R_N$. Taking $N=\lfloor X/(152C)\rfloor$ contradicts **L**. Uniformity in $n$ is unnecessary. Hence inputs agree at every slot for every $n$, including zero.

## Recovering the initial count

The boundary product preserves equality through every copy. The restricted transfer is $M=\bigotimes_i Q_{1,i}$ with row sum $D=\prod_i a(C_0(T_i))$. Each normalized factor is symmetric by conjugacy to inverses under $S_5$ and invertible by the modulo-two argument in [strategy.md](strategy.md). The identity occurs in its support, which either consists of the identity or generates $A_5$ by normality. The projection at eigenvalue one of $M/D$ is therefore a tensor product of identity and uniform projections, possibly of rank greater than one. Its diagonal is positive, so its contraction $c$ with the nonnegative based exterior table is positive by the constant coloring.

All other eigenvalues of $M$ have absolute value strictly between zero and $D$. On $n=2j+e$ with $e=0,1$ the dominant contribution is $cD^e(D^2)^j$. The growth argument eliminates every other grouped base separately on each parity. Invertibility excludes any contribution confined to $n=0$, where the restricted table already counts every coloring. Therefore $c=a(K_0)$ and $a(J_n)=a(K_0)D^n$ for all $n\ge0$.

This justifies descent at $J_1$ when every factor diagram is strictly cheaper. No general existence of these slots and exact identities on arbitrary unit diagrams follows, so finite prime support remains open.
