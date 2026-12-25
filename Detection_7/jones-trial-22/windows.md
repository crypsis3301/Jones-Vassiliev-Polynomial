# Does changing the reference knot buy more information?

Use oriented knots, distinct mirrors, and the normalization in [the question](CONJECTURE.md). Call a knot with Jones polynomial one a unit. Let $\omega(L)$ count **distinct** oriented prime factors, $m(L)$ count unit prime factors **with repetitions**, and $c$ be minimal crossing number. These counts are zero on the unknot. For a nonunit prime $K$ and integer $b\ge0$ set
$$
 F_b(K)=\max_{V_L=V_K,\ c(L)\le c(K)+b}(\omega(L)-1),
 \qquad D(b)=\max_{V_U=1,\ c(U)\le b}\omega(U).
$$
Write $M(b)=\min_K F_b(K)$. All maxima are over finite nonempty sets, and the minimum exists by well-ordering.

## The part that is already forced

For every $b$,
$$
 D(b)\ \le M(b)\ \le F_b(T)\ \le D(152(b+3)-3),
$$
where $T$ is a trefoil. For the first bound, append any admissible $U$ to $K$. Prime decomposition and Jones multiplicativity make every prime factor of $U$ a unit, hence different from $K$. Indeed a factor must have Laurent polynomial $\pm t^j$, and $V(1)=1$, $V'(1)=0$ force one. Diagram juxtaposition gives the crossing bound.

For the upper bound $V_T=t(1+t^2-t^3)$ up to inversion. The primitive cubic has no rational root, hence is irreducible, also in the Laurent ring. Every mate of $T$ is $H\mathbin{\#}U$ with exactly one nonunit prime $H$ and a unit $U$ by unique factorization. Here $c(H)\ge3$. By [Lackenby's crossing bound, Theorem 1.1](https://arxiv.org/pdf/0805.4706#page=1), the sum of the crossing numbers of all prime summands of the mate is at most $152(b+3)$. Use subadditivity to recombine the unit summands.

It follows that $\lim_{b\to\infty} M(b)=q$, allowing infinity, since every finite list of unit primes occurs together at a finite cost and $F_b(T)\le q$. To phrase detection in terms of **primality** of all the mates, observe that if $q=0$ the trefoil works for every $b$. Conversely any nontrivial unit can be appended to any reference prime once the window contains its crossing cost. For an arbitrary reference, the statement $F_b(K)=0$ alone would allow powers of one prime.

More precisely, **a strict difference $F_b(T)>D(b)$ at even one finite radius would disprove crossing-number additivity**. Its witness $H\mathbin{\#}U$ would have $c(U)>b$, hence $c(H\mathbin{\#}U)<c(H)+c(U)$. The argument works for every reference with irreducible polynomial and $c(K)=\operatorname{span}V_K$, since $c(H)\ge\operatorname{span}V_H=c(K)$. Thus additivity for just these particular decompositions would make the moving minimum, the trefoil statistic and the unit statistic identical at every radius. No additivity is assumed above.

## A bound on the prime decomposition of any knot

Use reduced Khovanov homology over $\mathbb F_2$. Write $J$ for the span of its half-quantum degrees $j$ and $w$ for the span of $j-i$ with cohomological degree $i$. Put $S=\operatorname{span}V$. For every knot $L$,
$$
 2m(L)\ \le J(L)+w(L)-S(L)\ \le c(L)-S(L).
$$
Under the additional marked Floer comparison in [Trial 14, Section 1](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/1cef0bf04425265b9c0c4023190469d831350e9f/Detection_5/jones-widths.tex), the first factor $2$ can be replaced by $5$.

Indeed the three spans are additive under connected sum by the reduced tensor product over a field and the Laurent product. The Euler characteristic gives $S\le J$. For a diagram with $c$ crossings, $a,b$ all-state circle counts and Turaev genus $g=(c+2-a-b)/2$, the reduced cube has $J\le(c+a+b-2)/2=c-g$ by the [two boundary degrees](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/1cef0bf04425265b9c0c4023190469d831350e9f/Detection_5/jones-rows.tex). The spanning quasi-tree complex gives $w\le g$, since the available diagonal indices run through a translate or reversal of the genera $0,\ldots,g$, as in [Champanerkar, Kofman and Stoltzfus, Theorem 2.1 and Corollary 3.1](https://www.math.csi.cuny.edu/~ikofman/dkh_agt.pdf#page=7). One may reduce the integral complex and its homotopy equivalences modulo two. Apply this to a minimal diagram.

For a nontrivial unit $S=0$ and the total reduced rank is greater than one by [Kronheimer and Mrowka](https://arxiv.org/abs/1005.4346) and universal coefficients. The reduced Bar–Natan pairing has at least one pair in different quantum rows, as in [Trial 15, Section 4](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/1cef0bf04425265b9c0c4023190469d831350e9f/Detection_6/jones-visibility.tex), giving $J\ge1$. If $w=0$, each row has just one possible cohomological degree, so no row cancels and $V=1$ would force rank one. Thus $w\ge1$. With the stated extra comparison, [the span results](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/1cef0bf04425265b9c0c4023190469d831350e9f/Detection_5/README.md) give either $J\ge4$ or $J=3,w\ge4$, proving the conditional estimate. Sum the nonnegative contributions over all factors.

In particular a knot with irreducible Jones polynomial and $c-S<2$ is prime. The threshold becomes $5$ under the marked comparison. For an arbitrary polynomial, the total number of prime summands is at most the number of Laurent irreducible factors of $V_L$ with multiplicity plus $\lfloor(c(L)-S(L))/2\rfloor$. The Laurent factor count is zero when $V_L=1$.

## Testing the additive replacement

Replace $c$ in both $F_b$ and $D$ by $J+w$. The maxima still exist for each reference because the number of factors is bounded by the preceding argument with $J+w$ in place of $c$. For a reference with $S=c$ and irreducible $V$, the attainable **multisets of unit prime factors** in its window are exactly those of units of $J+w$ at most $b$. Appending gives one inclusion. For the other, the nonunit factor $H$ already costs at least $S(H)=S(K)=J(K)+w(K)$. Additivity leaves at most $b$ for the unit factors. Consequently this replacement gives equality with the unit statistic at every radius without any open additivity hypothesis.

A variable reference can still be useful if a separate theorem controls its mates. Changing reference alone does not control $D(b)$ for unbounded $b$. The factor bound just obtained grows with the permitted slack, so it does not do so either.
