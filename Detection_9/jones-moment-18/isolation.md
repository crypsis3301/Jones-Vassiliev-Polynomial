# A uniform gap at one filling of any knot

This candidate goes beyond the [norm criterion](sparse.md). Use the normalization in that proof, [Note 17, `1–3](../jones-moment-17/curvature17.tex), and normalized angular measure on $x=-t$ on the unit circle. For a knot write
$$
 \mathcal J(K)=\int\log^+|V_K|.
$$
Take $\log^+ u=\log\max(1,u)$. We will also apply this expression to Laurent polynomials and to moduli of bracket coefficients. It bounds the log of ordinary Mahler measure from above. We do not infer the converse inequality.

Let $B$ be a fixed two-string tangle with unknot $E$-closure and through coefficient of modulus $p(x)$, where
$$
 h=\int\log^+ p>0.
$$
Let $T$ have $E$-closure an arbitrary fixed knot $K$. For any sequence of two-string tangles $L_m$ with unknot $E$-closure and diagrams of $o(m)$ crossings, put
$$
 S_m=T B^m L_m
$$
using vertical stacking. These tangles all have $E$-closure $K$. One can take $B=D_3$ from [the twist construction](sparse.md) because $p=|x^4+x^3-1|$ after removing the phase. More generally $B$ may be $D_3$ stacked with any fixed tangle $H$ with unknot $E$-closure. Its through polynomial is a product of nonzero integral Laurent polynomials after removal of a phase, one of them a nonmonomial. A nonmonomial of this kind has positive $h$ by the mean square of the polynomial.

**Claim.** For every rational filling $W$ other than $E$ giving a knot $J$, uniformly even for arbitrarily complicated rational slopes,
$$
 \mathcal J(J)\ \ge\ m(h-o(1)).
$$
For any fixed such filling the asymptotic slope equals $h$. In particular a single linear size presentation of $K$ isolates its required filling among all rational fillings, with every other knot output of at least linear crossing number and exponential reduced mod-two Khovanov rank. For a fixed output pairing yielding a knot, a fixed non-$E$ rational tangle has the claimed rate whenever it yields knots, and some non-$E$ rational knot filling always exists by endpoint pairings. All fillings giving a knot are counted without regard to its orientation.

More generally, for **any** filling $W$ in the chosen markings with through coefficient $a_W$ not identically zero, the bound is
$$
 \mathcal J(J)+\tfrac12\int\log^+|H(W)|\ \ge\ m(h-o(1)),
$$
with error independent of $W$. In particular the cost on the left for $H$ is independent of changes of marking. For a rational tangle the through coefficient vanishes identically only for $E$, by the determinant slope rule, and $H(W)=d$.

## Inequality before averaging

Use $a_m,F_m$ for the through and cap entries of $S_m$ and $a_W,F_W$ for $W$. Their vertical trace has bracket $(F_m F_W-v a_m a_W)/d$. Write $A=|a_m|$, $f=|F_m|=|V_K|$, $b=|a_W|$, $r=\sqrt{|dH(W)|}$. Then
$$
 |F_W|^2=v b^2+dH(W).
$$
In the region $v>0$, $||F_W|-\sqrt v\,b|\le r$. Hence
$$
 b\left|v A-\sqrt v\, f\right|\le |d|\,|V_J|+fr.
$$
If $v<0$, we have $\sqrt{-v}\, b\le r$, $|F_W|\le r$, and $(-v)A b\le |d|\,|V_J|+fr$. Thus for
$$
 \Gamma_m=
 \begin{cases}
 \left|v A-\sqrt v\, f\right| & v>0,\\
 \max(\sqrt{-v},(-v)A) & v<0,
 \end{cases}
$$
we have $b\Gamma_m\le C_K\max(1,|V_J|)\max(1,\sqrt{|H(W)|})$ with $C_K$ independent of $m,L_m,W$. By the state parity argument $a_W$ is integral Laurent in $x$ up to a phase. Hence $\int\log b\ge0$ by Jensen for nonzero $a_W$. It suffices to show
$$
 m^{-1}\int\log\Gamma_m \longrightarrow h .
$$

## Logarithmic convergence

A nonzero integral Laurent polynomial $P$ of span $n$ satisfies, on any set of normalized measure $\delta$,
$$
 \int_E \log^-|P| \le O\big(n\delta\log(e/\delta)\big).
$$
Indeed after a shift its leading coefficient has modulus at least one. For each root $\rho$, arcs with $|x-\rho|<e^{-s}$ have measure $O(e^{-s})$ uniformly in $\rho$ by the chord bound. Integrate $\min(\delta,O(e^{-s}))$ over $s>0$ and sum over roots. The positive part is bounded by $\delta\log^+\|P\|_1$ on the set. The same estimates apply to bracket coefficients up to phase. By the smoothing expansion the through entry of $L_m$ has span $o(m)$ and logarithmic coefficient mass $o(m)$, and is nonzero since the cap has determinant one. Thus $\log A/m\to\log p$ in $L^1$. Here the fixed through entry of $T$ is also nonzero because $K$ has odd determinant.

In the region $v<0$, the formula for $\Gamma_m$ now gives convergence of $\log\Gamma_m/m$ in measure to $\log^+p$. For $v>0$ the same holds, by dominance of $vA$ for $p>1$ and of $\sqrt v\,f$ for $p<1$. The roots of $f$, the boundary $v=0$ and $p=1$ are finite sets since $p^2$ is a nonconstant Laurent polynomial. To see the last point, constant modulus of a Laurent polynomial implies a monomial, here of absolute coefficient one because its modulus at $x=1$ is one. That would contradict $h>0$.

Positive parts divided by $m$ are uniformly bounded by the coefficient estimate. Negative parts on $v<0$ are bounded by $\log^-\sqrt{|v|}$. On $v>0$ write
$$
 \log\Gamma_m=\tfrac12\log v+\log|v A^2-f^2|-\log(\sqrt v A+f).
$$
The middle term is the logarithm of the modulus of an integral Laurent polynomial of span $O(m)$. It is nonzero for all sufficiently large $m$ by the dominance already proved, since $\{v>0\}$ has positive measure. The last term before its minus sign is bounded above by $O(m)$. The root estimate implies uniform integrability after division by $m$. This proves the asserted convergence of integrals.

For fixed $W$, the trace identity gives $|V_J|\le C_{K,W}(1+A)/|d|$ off the two determinant endpoints, a log-integrable upper estimate whose normalized integral of the positive logarithm is at most $h+o(1)$. This proves sharpness. Finally $\mathcal J(J)\le\log\|V_J\|_1\le\log\operatorname{rk}\widetilde{Kh}(J;\mathbb F_2)$ by the graded Euler characteristic, and $\log\|V_J\|_1\le c(J)\log 4$ by smoothing. The constant $h$ applies to the stated integral. No assertion of equality for either size estimate is intended.

## A uniform positive cost for variable pieces of linear size

For any $\eta>0$ there exist $\epsilon>0$ and $m_0$ such that the lower bound for $\mathcal J(J)$ alone is $(h-\eta)m$ for all $m\ge m_0$ whenever $L_m$ and $W$ admit diagrams of at most $\epsilon m$ crossings apiece, allowing arbitrary changes of marking on $W$, subject to $a_W\ne0$ in the actual marking and $E(L_m)=U$. Rational $W\ne E$ always qualify. Otherwise choose a violating sequence with $\epsilon=1/i$ and $m_i\ge i$. Along it $\int\log^+|H(W)|=o(m_i)$ by the smoothing bound in the cheap marking and invariance of $H$. This contradicts the sequence version. Thus a single exponent can coexist with a linearly growing budget for the independent choices in [the cover construction](cover.md).

The [original target](target.md) concerns the knot $K$ itself. This estimate allows it to be a nontrivial unit. The lower bound concerns **all competing rational slopes** and even low-complexity exteriors of nonzero through entry. It gives no new lower bound on the rank of $K$.
