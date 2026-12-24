# Independent review of the two-string transfer argument

**Verdict.** I checked [the proposed theorem](transfer.md) against [ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76) and the Trial 18 [bracket](../jones-trial-18/skein.md), [coloring](../jones-trial-18/strategy.md) and [rank](../jones-trial-18/precision.md) arguments. The theorem and its two sufficient tests for infinite prime support are valid. No correction is needed. The global question **F** remains open. It asks whether one finite set of rational primes contains every prime divisor of $a(K)=|\mathrm{Hom}(\pi_1Y_2(K),A_5)|$ for every nontrivial prime classical knot in $S^3$ with $V_K=1$ identically.

## Exact identity and orientation

Here $H$ is the horizontal matching, $T$ has that connectivity and no closed components, and $C_m$ denotes the stated closure with a vertical twist braid. Tracing endpoints gives a single component at either parity. For $H$ the two external arcs join the two upper ends and the two lower ends of the braid, so all twists are removable curls.

In the bracket convention of the draft the vertical braid has coefficients $(\alpha_m,\beta_m)$ with
```math
\delta\alpha_m+\beta_m=(-A^3)^m,\qquad \beta_m=A^{-m}.
```
Indeed the vertical through coefficient multiplies under stacking, and each added crossing in the numerator closure inserts a curl. The inverse crossing gives the inverse factors. Horizontal gluing to the vertical matching instead gives $\alpha_m+\delta\beta_m$. Dividing by the unknot bracket therefore gives the multiplier
```math
\mu_m=\frac{1+(\delta^2-1)(-A^{-4})^m}{\delta}.
```
The braid writhe agrees with the unknot calculation because $T$ has the same connectivity as $H$. The orientation inside $T$ up to simultaneous reversal depends only on parity. For two distinct indices of the same parity the two equations for the same writhe-corrected pair are $f+\mu_m g=1$ with distinct $\mu_m$ over $\mathbb Q(A)$. Subtraction gives $g=0$, then $f=1$. This also proves the **optional extension to two odd indices**, hence to any three successful indices.

Insertion in any knot now multiplies its normalized polynomial by a signed monomial in $A$. Evaluation and differentiation at $A=1$ give sign $+$ and exponent zero since $V_K(1)=1$ and $V'_K(1)=0$. Reflection preserves the scalar matching property by $A\mapsto A^{-1}$. This step gives exact units for every repetition and closure used below. A determinant test alone does not give the polynomial equations. Connected sum multiplies counts by the free product decomposition of the branched-cover group. A factor of a unit has span zero by additivity and is itself a unit by the same evaluation and derivative test. Thus composite repetitions suffice for testing **F**.

## Counting boundary states

Write $G=A_5$. Killing meridian squares gives the knot orbifold group with even kernel $\pi_1Y_2(K)$ and splitting by a chosen meridian $s$. A based coloring gives a homomorphism into $(G^2)\rtimes C_2$ by sending each meridian to $x_b=(b,b^{-1})s$, where the target $s$ swaps factors. The based meridian maps to $s$. On the kernel the coordinates must be $\rho(h),\rho(shs)$, so restriction to the first gives a bijection with the homomorphisms counted by $a$. Conversely these coordinates and the prescribed swap give the homomorphism and all meridians are conjugate to the swap. The relation $x_bx_ax_b=x_{ba^{-1}b}$ gives the involutory crossing rule. On a unit the kernel has zero abelianization by the determinant, and a nontrivial image must be all of $A_5$ because its proper subgroups are solvable. Each nontrivial orbit under target conjugation has size 60 by trivial center. Hence $a\equiv1\bmod 60$.

The boundary relation can also be checked by sweeping the tangle from left to right. A cup or cap inserts or deletes consecutive equal involutions. At a crossing the pair product stays fixed since $(xyx)x=xy$. Thus $x_1 x_l=x_z x_b$ gives $b=lz=zl$ by comparing coordinates. Right multiplication by $h$ throughout preserves the coloring rule, so the same multiplicities give $(h,lh)\mapsto(zh,lzh)$.

For cyclic colors of order $p=2,3,5$, setting the upper input to zero leaves a solution space of dimension at least one over $\mathbb F_p$ by the arc count. A solution with both inputs zero has matching outputs and closes at $m=0$, giving the trivial based coloring since the target is abelian and the cover has zero first homology. Hence projection onto the lower input is an isomorphism. With input one and upper output $z$, a nonzero $z$ would close for some $mz=1$ and contradict the same fact. Indeed in multiplicative notation the braid sends $(z,1)$ to $(z^{m+1},z^m)$ by induction, so closure requires exactly $l=z^m$. This works with the opposite convention by reversing $m$. Consequently $Q_l(1)\ge1$ for every row including the constant row.

## Reflection, repetition and prime support

Reflecting left to right and right multiplying by $z^{-1}$ changes an extension with shift $z$ to one with shift $z^{-1}$ in the same row, bijectively. Shifts act by left multiplication, hence the order $R_l=Q_l^*Q_l$ is correct even in the nonabelian row. The braid has unique extension from its inputs and fixing one arc at the upper left removes any overall color factor. Thus the based count is exactly
```math
a(C_m(B_n))=\sum_{z\in G}[z]R_{z^m}^{\,n}.
```
On $\mathbb R[H_l]$ convolution by $R_l$ is the transpose times the original convolution by $Q_l$. Its row sums are $D_l^2$ and its support generates $H_l$ since $Q_l(1)>0$. The top eigenspace consists of constants by the maximum principle. Every entry of its projection is $1/|H_l|$. All remaining nonzero eigenvalues are positive and strictly smaller, with zero eigenvalues contributing nothing for $n\ge1$.

After grouping equal bases and discarding zeros, any two or more terms force infinite multiplicative rank on every infinite subsequence by [Evertse, Schlickewei and Schmidt, Theorem 1.1](https://arxiv.org/pdf/math/0409604#page=2). Indeed dividing the power vector by the count gives distinct solutions by coordinate ratios. Finite rank for the counts would put them in a finite-rank subgroup over $\mathbb C$, and each nonempty subsum is eventually nonzero by dominance. In the one-term case $a_n=cD^{2n}$ one has $c=a_1^2/a_2$, so $c$ has zero valuation at $2,3,5$.

For $m=30/p$ the power map kills all other orders and permutes the order-$p$ elements. Conjugation by $S_5$ is transitive on each order. A nontrivial $H_l$ contains $l$ and thus the contributing root $z$. This is immediate for cyclic centralizers. In the four group, if either of the other involutions occurs the stabilizer of $l$ exchanges them and together they generate the group. Normality gives $H_1=1$ or $G$.

* If $H_1=G$, use $p=2$. The possible leading coefficients are $3/4,15/2,15/4,33/4,9/2$, including both ties. All have negative 2-adic valuation.
* If $H_1=1$, its contribution is exactly $D_1^{2n}$. For any nontrivial order-$p$ row the other leading coefficient is one of $15/2,15/4,20/3,24/5$. Each has negative $p$-adic valuation, also after adding one. If the other base is smaller, its eventual positive contribution survives after subtracting the first term.

Thus failure of preservation gives a specific closing braid with at least two surviving bases independently of **F**, proving the every-subsequence claim. Finite support would bound rank. Factoring the repetitions into prime units consequently gives infinite support on prime units.

## Multiplicities and limit of the conclusion

Given a nonconstant unit coloring, conjugates of any nonidentity normalized arc color $b$ generate $G$ by simplicity. Positive products suffice since $G$ is finite. Cutting a copy at color one and translating by $h$ lets a connected sum expose $b'h$ for any conjugate $b'$. This realizes each required color while retaining two short segments of color one, one for basing. A narrow finger drawn over intervening strands brings the chosen arc alongside the other in an empty disk. Its color is unchanged at each overpass, and the base segment can be avoided. Thus the required pair occurs in a based coloring of some unit.

Once preservation holds, restriction back to the original knot is defined on all colorings. The $n$ extensions are independent in the same row, giving $\sum_l u_l D_l^n$ with $u_1>0$ from the constant coloring. Any accessible row with $D_l\ne D_1$ supplies the second positive base. If preservation already fails, the preceding closing-braid argument suffices. Finally $D_1=a(C_0(T))$ because $m=0$ forces $l=1$.

There is no inference here from one arbitrary Jones unit to a tangle exhibiting either failure. For instance a unit tied into one strand of $H$ leaves both boundary colors fixed and contributes the same count for every input. The second strand is straight, the boundary product forces the remaining endpoints to agree, and closing the knotted strand recovers precisely its based count. These unrestricted scalar counts are the remaining obstacle to inferring **F** from the theorem.
