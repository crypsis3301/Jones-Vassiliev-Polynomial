# A global restriction at marked arcs of any exact unit

Use the notation of [global.md](global.md) at ab17fb76. Let $K$ be **any** knot with $V_K=1$ exactly, with a chosen $A_5$ core coloring. Mark any $k\ge1$ disjoint two-wire boxes with the straight matching $I$. At least one marked pair should have unequal colors. Insert $n$ full twists in every box, using the same handedness in all the boxes, to get $K(n)$, $n\in\mathbb Z$. Thus $K(0)=K$. Let $b$ be the number of boxes with codirected arcs. The other $k-b$ have opposite directions.

If the prime support is finite, the number of integers $n$ with $V_{K(n)}=1$ is at most
```math
  \begin{cases}
       k & b=0,\\
       k+1 & b>0.
  \end{cases}
```
Zero is included. For $b=0$ any nonzero successful index must satisfy $8|n|\le W$, with $W$ the width in [strategy.md](strategy.md) for this exterior. For $b>0$ the bound is $4|n|\le W$, and in this case neither the coloring nor the support assumption is needed.

In particular under finite support a single oppositely oriented pair with different colors on **any** exact unit cannot yield another unit by a nonzero twist. If any nonconstant coloring of an exact unit exists one can always mark such a pair. Take two differently colored segments and bring short fingers into a common empty disk over intervening strands. Select either leg on each finger to get opposite orientations. The result concerns every such marking and gives no unconditional existence of such a coloring.

## Proof

Write $P(X)=\sum_{j=0}^k b_jX^j$ for the polynomial in [strategy.md](strategy.md) at $Y=1$, including the $\delta^k$ denominator clearing and the correction for the original writhe. We have $P(1)=\delta^k$ by exact unity. Also $b_0\ne0$ by the all-cap link evaluation at $A=1$.

Choose the crossing with bracket $A I+A^{-1}E$ and positive sign on codirected arcs. With $t=A^{-4}$ it has eigenvalues $A,-A^{-3}$ on the through and cap projectors. The full twists before writhe correction contribute $A^{-6nk}$ times evaluation at $X=A^{8n}$. The correction for added writhe is $A^{-6n(2b-k)}$. Thus the unit equation is
```math
                   P(A^{8n})=\delta^k A^{12bn}.
```
Simultaneously reversing the twist convention negates $n$. If $b>0$, $P(Z^2)-\delta^k Z^{3b}$ is nonzero by the constant coefficient. If $b=0$ the only way it can vanish identically is the common-variable identity in [diagonal.md](diagonal.md). But the color probe applied to $K_0=K$ with straight insertion excludes this under finite support, since one pair is unequal.

Specialize $A$ to a real number greater than one avoiding the zeros of the nonzero coefficients in this polynomial in $Z$. The $A^{4n}$ are distinct positive numbers. For $b>0$ the specialized polynomial has at most $k+2$ nonzero monomials, hence at most $k+1$ positive roots by Descartes' rule. For $b=0$ there are at most $k+1$ monomials and at most $k$ positive roots. Before specializing, every coefficient has its $A$-exponents in the same interval of width $W$. Distinct powers of $Z$ shift these intervals disjointly when $4|n|>W$, or $8|n|>W$ if $b=0$ since then all powers are even. This proves both assertions.

The hypothesis of finite support may be weakened throughout to $\liminf r(X)/\log X=0$. Conversely an oppositely oriented violation with a differently colored pair gives exact units by inserting the parallel probe to successive powers. Their counts have at least two positive bases, and hence yield the positive lower logarithmic rate and infinite prime support by [the rank calculation](global.md). The test is conditional on the marked data and says nothing about uncolored sites on a knot with only trivial colorings.

## An elementary proof of infinite support from a marked violation

Suppose $b=0$ and there are more than $k$ successful indices, or one with $8|n|>W$. The polynomial argument alone gives the common-variable identity, without any support assumption. Use the [zero-framed parallel probe](diagonal.md) raised to the $j$th power in every box. We obtain actual exact units with counts
```math
                         a_j=\sum_{i+h\le k} c_{ih}(169^i121^h)^j .
```
Here $c_{ih}$ counts based colorings of the original knot with $i$ marked differences of order two or three and $h$ of order five. The trivial coloring gives $c_{00}>0$. The specified unequal pair gives a positive coefficient off the origin after right translating to fix the base. Thus $a_j$ grows without bound.

For any finite set $S$ of rational primes and each $p\in S$, let $u_p$ be the sum of coefficients whose bases are coprime to $p$. This is a positive integer because of $c_{00}$. Take $e_p=1+v_p(u_p)$. On all sufficiently large multiples $j$ of the common multiple of the $\varphi(p^{e_p})$, every base coprime to $p$ has $j$th power one modulo $p^{e_p}$ and the others have $j$th power zero there. Hence $v_p(a_j)=v_p(u_p)$ for all $p\in S$ on this progression. Growth forces a divisor outside $S$. Each such divisor survives in some prime summand whose Jones polynomial is identically one. The elementary argument suffices for infinite support. The quantitative rank conclusion uses the stronger equation theorem.
