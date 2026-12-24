# Exact units and the boundary counts of a two-string tangle

Input [ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76c90e6d98f90120aca6980a79e43abd7a) and [Trial 18](../jones-trial-18/RESULTS.md). Put $G=A_5$, $a(K)=|\mathrm{Hom}(\pi_1Y_2(K),G)|$. Call a classical knot a unit when its normalized ordinary Laurent polynomial $V_K=1$. Write **F** for finite rational prime support of $a$ on the nontrivial prime units. It is equivalent to finite support on all units. In fact the double cover respects connected sum, so the counts multiply. Every prime factor of a unit is a unit, by additivity of Jones span and the value and derivative at one.

## Theorem

Take any two-string tangle $T$ with no closed components and horizontal connectivity $H$. Close its ends by placing a vertical braid of $m$ half twists on its right and taking the numerator closure, denoted $C_m(T)$. Suppose **two distinct even indices give units**. Equivalently the bracket of $T$ is a signed Laurent monomial times $H$. Then every $C_m(T)$ is a unit, including odd indices.

Color by elements of $G$ with undercrossing update $a\mapsto b a^{-1} b$ at overcolor $b$. Under **F**, each coloring of $T$ preserves both colors from left to right, individually. Every pair admits an extension. Moreover if even one unit anywhere has $a(K)>1$, the number of extensions is independent of the pair, necessarily $a(C_0(T))$.

In particular if the first assertion on preservation fails, there are infinitely many prime divisors among counts of prime **exact** units. A second sufficient witness is a discrepancy in the number of extensions together with a unit admitting a nonconstant coloring. In each case the exhibited sequence of exact units may be composite. On every infinite subsequence its counts have infinite multiplicative rank. Passing to prime factors gives infinite support there. No witness is assumed to exist.

## From the exact identity to all repetitions

Use the bracket convention of the [Trial 18 skein calculation](../jones-trial-18/skein.md). Write the pair as $(f,g)$ in the horizontal and vertical basis, including the fixed writhe correction on $T$. At even indices $2k$ the inside orientation is fixed up to total reversal, and the normalized closure is
```math
 f+\frac{1+(\delta^2-1)A^{-8k}}{\delta}\,g,\qquad \delta=-A^2-A^{-2}.
```
This follows by resolving the vertical twist braid into its two matchings as in that calculation. Distinct indices give different coefficients in the rational function field, hence $g=0$ and $f=1$. Conversely substitution of any tangle with unnormalized bracket a signed monomial times $H$ into a knot in place of two straight arcs preserves connectivity and changes the Jones polynomial by at most a signed monomial. Value and derivative at one force this multiplier to be one. This applies to the unknot $C_m(H)$ at every index, to reflections of the tangle and to arbitrary sequences of such substitutions. This propagation uses exact Laurent equality.

## Colors, boundary and cyclic solutions

As in [Trial 18](../jones-trial-18/strategy.md), the number of knot colorings with one specified arc colored $1$ is $a(K)$. One can see this by writing the orbifold knot group as $\pi_1Y_2(K)\rtimes\langle s\rangle$, $s$ the chosen meridian of order two. A map $\rho$ on the kernel extends into $(G\times G)\rtimes C_2$ with the swap as image of $s$ and images $(\rho(h),\rho(shs))$ on the kernel. Conversely projection to the first coordinate recovers it. Wirtinger generators are conjugate to $s$, with labels $x_b=(b,b^{-1})s$ and conjugation by $x_b$ giving the indicated update. For any unit the double cover has trivial first homology by the determinant. Thus any nontrivial homomorphism to $G$ is surjective since every proper subgroup is solvable. Conjugation then acts freely on these maps and
```math
                         a(K)\equiv 1\pmod{60}.
```

Right multiplication of all colors by the same element preserves the update. Normalize the left pair to $(1,l)$ and let $z$ be the right upper color. The product of the meridian labels on the left from top to bottom equals the corresponding product on the right. Indeed the four boundary loops in circular order multiply to one and the labels are involutions. Hence $x_1 x_l=x_z x_b$ forces $b=lz=zl$. Let $Q_l(z)$ count the extensions with this boundary. It is supported in $C_G(l)$. Simultaneous automorphisms preserve the counts.

For every $l$ we have $Q_l(1)\ge1$. For $l=1$ take the constant coloring. For order $p=2,3,5$, first color in the cyclic subgroup written as $\mathbb F_p$. With $r$ crossings the diagram has $r+2$ arcs separated by undercrossings and $r$ linear equations. Fix the first upper input at zero. The dimension is at least one. If the lower input vanishes then the right colors agree and the coloring closes across $C_0(T)$, so it is trivial by the determinant. Thus each lower input occurs uniquely. For lower input one, the upper output must vanish, since otherwise choose $m$ so that $mz=1$ in additive notation. Indeed for the closing braid, with crossing choice $(u,v)\mapsto(uv^{-1}u,u)$, the starting pair $(z,1)$ in multiplicative notation becomes $(z^{m+1},z^m)$, giving the closure condition $z^m=l$. This would contradict the determinant of $C_m(T)$. Reversing the twist convention just negates $m$.

## Repetition

For fixed $l$, read $Q_l$ in the group algebra of its centralizer. Starting with $(h,lh)$ gives output $(zh,lzh)$. Reflection in a vertical line keeping overpasses exchanges input and output and has distribution $Q_l^*(z)=Q_l(z^{-1})$. Repeat the pair of $T$ and its reflection horizontally $n$ times, writing $B_n$ for the resulting tangle. Its distribution is the $n$th power of $R_l=Q_l^*Q_l$. Thus
```math
                 a(C_m(B_n))=\sum_{z\in G} [z] R_{z^m}^{\,n}.                 \tag{1}
```
Every knot here is a unit by the exact substitution step.

Put $D_l=\sum_z Q_l(z)$ and $H_l=\langle\mathrm{supp}Q_l\rangle$. For $z\in H_l$, the coefficient $[z]R_l^n$ is a finite linear combination of positive real exponentials for integers $n\ge1$, with largest term $D_l^{2n}/|H_l|$. Indeed left multiplication by $R_l$ on the regular space of $H_l$ is positive semidefinite. Dividing by $D_l^2$ gives a symmetric stochastic matrix. Its step set generates $H_l$ because $1$ is present in $Q_l$, so the eigenvalue one is simple by the maximum principle. The constant projection has every entry $1/|H_l|$ and zero modes drop out. For $z$ outside $H_l$ the coefficient vanishes.

We use an arithmetic observation from [Trial 18](../jones-trial-18/precision.md). For a sum of at least two exponentials with distinct strictly positive bases and nonzero real coefficients giving positive integers, the values on every infinite subsequence have infinite multiplicative rank. Otherwise divide the sum at index $n$ by its value to obtain a linear equation with right side one in a finite-rank multiplicative group generated by the tuple of bases and the diagonal value group. Distinct indices yield distinct tuples by taking the ratio of two entries. Each nonempty subsum vanishes at only finitely many indices by domination of its largest term. This contradicts [Evertse, Schlickewei and Schmidt, Theorem 1.1](https://arxiv.org/pdf/math/0409604#page=2). Group equal bases and discard zero coefficients before applying the observation. In particular under **F**, (1) consists of just one exponential. Its largest base is a positive integer square. If its coefficient is rational, integrality and coprimality to $60$ for every $n\ge1$ force the coefficient to have valuation zero at $2,3,5$, by subtracting consecutive valuations.

## Three closing braids

Write $N_p$ for the number of elements of order $p$, so $(N_2,N_3,N_5)=(15,20,24)$. Choose $m=30/p$. All $z$ except those of order $p$ have $z^m=1$. The latter map bijectively to the elements $l$ of order $p$ by powering. They give equal summands in (1) by automorphisms (conjugation in $S_5$ suffices). For order three and five the centralizer is cyclic of order $p$. For order two the centralizer is a four group, and conjugation by permutations fixing $l$ exchanges its other two nonidentity elements. Thus if $H_l$ is nontrivial it contains $l$ in every case. Its size $h$ is $p$ or, for $p=2$, possibly four. Also $H_1$ is trivial or all of $G$ by normality.

First let $p=2$. If $H_1=G$, the $l=1$ part has leading coefficient $45/60=3/4$. A nontrivial order-two row would contribute leading coefficient $15/2$ or $15/4$. The leading coefficient of the sum is one of these individual numbers or the sum of $3/4$ with one of them, depending on presence and relative bases. Every possibility has negative valuation at two. Thus under **F** necessarily $H_1=1$.

Now the $l=1$ contribution is simply $D_1^{2n}$. For each $p$ a nontrivial $H_l$ would contribute leading coefficient $N_p/h$. If this term dominates or ties, $N_p/h$ or $1+N_p/h$ has negative valuation at $p$. If smaller, the expression cannot be a single exponential since the first contribution is exactly one exponential and the second is eventually positive with strictly smaller base. All cases contradict **F**. This proves preservation of each color. It also proves the subsequence claim if preservation fails, by choosing the indicated $p$ directly.

## Testing multiplicities on actual units

If any unit has a nonconstant coloring, every $l\in G$ occurs as a difference of two arc colors on some unit. Indeed normalize two distinct colors to $1,b$. Conjugates of $b$ generate $G$ by simplicity, and positive products suffice by finiteness. Start at color one, keeping a spare segment of that color. Tie a copy of the colored unit into a segment colored $h$ by cutting the copy at its arc of color one and right multiplying its conjugated colors by $h$. This exposes a segment with color $b'h$ for a prescribed conjugate $b'$ of $b$. Iterate along the desired product. Connected sums preserve unity. Two selected short segments can be placed side by side in an empty disk, by pulling fingers over intervening strands with the selected segments overpassing, which preserves their colors. Keep a base segment of color one outside the disk.

After color preservation is known, replace the two parallel segments by $n$ copies of $T$. The resulting units have counts
```math
                         \sum_{l\in G} u_l D_l^n
```
where $u_l$ counts based colorings of the original knot with lower color times inverse upper color $l$. Indeed each coloring extends independently, and restriction is possible because the pairs are unchanged. There is always a constant coloring. Any accessible $D_l\ne D_1$ gives two distinct positive bases with positive coefficients, hence infinite rank on every infinite subsequence. This proves the last assertion.

The proof does not show that an arbitrary unit presents two successful twist indices or that a boundary discrepancy exists. Tying any unit locally into a straight arc of $H$ already passes the test, at any value of its count. The argument constrains the interaction between strands and leaves this scalar undetermined.
