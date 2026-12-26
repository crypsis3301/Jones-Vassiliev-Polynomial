# Review of the uniform filling estimate

I checked the fixed-$T$ version of [isolation.md](isolation.md) and the proposed extension in which $T$ varies. My inputs were the [target](target.md), the candidate proof, the twist definition in [sparse.md](sparse.md), and the bracket and slope conventions of [Note 17](../jones-moment-17/curvature17.tex), Sections 1–3 and 19. I found no mathematical gap in the estimate. The extension needs a variable factor in each of the two pointwise bounds below. No statement about the independent cover construction is used here.

## Checked quantifiers

Fix a two-string tangle $B$ with unknot $E$-closure, $p=|a_B|$ and $h=\int\log^+p>0$. Use normalized angular measure in $x=-t$. For each $m$ take $T_m,L_m$ with diagrams of $o(m)$ crossings **in the stacking markings**, with $E(T_m)=K_m$ any knot and $E(L_m)$ the unknot. Write $S_m=T_m B^m L_m$. Then $E(S_m)=K_m$. For every filling $W$ with $a_W\not\equiv0$ in the actual gluing and knot output $J$,
$$
 \mathcal J(J)+\tfrac12\int\log^+|H(W)|\ \ge\ mh-o(m).
$$
The error is independent of $W$. For rational $W\ne E$ the cost of $H$ is bounded absolutely. For each fixed $W$ satisfying the through condition, $\mathcal J(J)/m\to h$ along the indices with knot output. Both statements allow the endpoint pairing of $S_m$ to vary.

## Topology and twist computation

With the endpoints numbered clockwise $0,1,2,3$ from top left, the vertical trace of a stack of two boxes joins endpoint $i$ of the first to $3-i$ of the second modulo four. Turning both boxes through the same quarter turn changes that pairing to $1-i$. The difference is a planar half turn of one box. A vertical two-braid is preserved by such a half turn, since the order of the equal crossings reverses and each crossing retains its sign. We can therefore take the two quarter turns in opposite directions. They cancel by rotating the projection sphere with the disks at opposite poles and the four joining arcs along meridians. Thus the $E$-closure of $S((SU^j)(SU^{1-j}))$ is the trace of the two-braid of exponent $j+1-j=1$. It is an unknot.

Separately, if two $E$-closures are knots, each box joins its top to its bottom in one of the two possible pairings. A sphere across the stack meets the joined knot in the two connecting strands, and capping on each side recovers the two $E$-closures. This proves the connected sum assertion by iteration. Of $I$ and a single vertical half twist, one always has pairing different from that of the stack, hence gives a non-$E$ rational knot filling.

Use $d=-A^2-A^{-2}$, $s=d^2=2-x-x^{-1}$ and $v=1-s$. After phase removal the braid generator is $I+A^{-2}E$, with eigenvalue $1+dA^{-2}=x$ on $E$. Consequently $U^j=(1,(x^j-1)/d)$ up to phase for every integer $j$. Turning exchanges the two entries. The through entry after the final turn is
$$
 \frac{x^j-1}{d}+\frac{x^{1-j}-1}{d}+d
 =\frac{x^j+x^{1-j}-x-x^{-1}}d .
$$
For $j=3$ the numerator factors as $x^{-2}(x-1)(x^4+x^3-1)$, with $|x-1|=|d|$ on the circle. This verifies the stated $p$. In particular its mean square is three. Through entries multiply and their Laurent spans add when nonzero. Stacking with any fixed tangle whose $E$-closure is the unknot therefore leaves a nonmonomial integral Laurent polynomial up to phase, of mean square at least two. A mean square above one forces $h>0$.

## Pointwise inequalities and integration

Write $F=a+db$. Expansion of the form with diagonal $d$ and off-diagonal $1$ gives $|F|^2=v|a|^2+dH$. The same matrix used bilinearly gives the trace bracket $(F_mF_W-v a_m a_W)/d$ away from $d=0$. As in Note 17, the quarter turn and half twist preserve the Hermitian form, and the rational slope rule at $x=1$ makes $a_W(1)=0$ possible for a rational box only at the slope $E$. Thus $H(W)=d$ for rational boxes and every other rational slope has nonzero through entry.

Put $A_m=|a_m|$, $b=|a_W|$, $f_m=|V_{K_m}|$, $r=\sqrt{|dH(W)|}$. For $v>0$ use $|u-w|^2\le|u^2-w^2|$ for $u,w\ge0$ on $u=|F_W|$, $w=\sqrt v\,b$. The reverse triangle inequality on the trace then gives
$$
 b|vA_m-\sqrt v\,f_m|\le |d||V_J|+f_m r .
$$
For $v<0$, $|F_W|^2+(-v)b^2=dH(W)$, so $b\sqrt{-v},|F_W|\le r$ and $(-v)b A_m\le |d||V_J|+f_m r$. With $\Gamma_m$ as in isolation.md and $|d|\le2$, both bounds give
$$
 b\Gamma_m\le4\max(1,f_m)\max(1,|V_J|)\max(1,\sqrt{|H(W)|}).
$$
The common phase in the smoothing expansion leaves $a_W$ integral Laurent in $x$. By Jensen, $\int\log b\ge0$. Thus the only additional loss for variable $K_m$ is $\int\log^+ f_m$. In the other direction, a fixed $W$ has bounded bracket entries, so
$$
 |V_J|\le C_W\max(1,f_m)(1+A_m)/|d|.
$$
The term $\log^-|d|$ is integrable and $\log(1+A_m)$ differs from $\log^+ A_m$ by at most $\log 2$.

## Cancellation and the variable closure

Smoothing a two-string diagram with $n$ crossings introduces at most $n$ internal circles, since resolving each crossing can increase the component count by at most one. The knot bound is at most $n+1$ circles before reduction. In either case the $2^n$ states have coefficient mass at most $2^n$ apiece and $A$-exponents between $-3n$ and $3n$ before writhe normalization. The common phase argument gives span $O(n)$ in $x$ and coefficient mass at most $4^n$. The $E$-closure can be drawn without new crossings. At $x=1$, $F=a$ and the knot determinant is odd, so each through entry in the stack is nonzero.

For any nonzero integral Laurent polynomial of span $n$, shift to an ordinary polynomial. Its leading coefficient has modulus at least one. The contribution of each root to the negative logarithm on a set of measure $\delta$ is bounded by $\int_0^\infty\min(\delta,C e^{-u})\,du$, using the chord length bound for the intersection with a disk of radius $e^{-u}$. The sum is $O(n\delta\log(e/\delta))$. This also proves logarithmic integrability in the presence of multiple or moving roots. Applying the bound and the coefficient estimate yields
$$
 m^{-1}\log A_m\to\log p,\qquad m^{-1}\log f_m\to0
 \quad\text{in }L^1 .
$$
The first limit uses the exact product of through entries. The second uses the $o(m)$ diagram for $K_m$ and $V_{K_m}(1)=1$.

For $v<0$ taking the log of the maximum gives the asserted limit $\log^+ p$ in measure. For $v>0$ every subsequence admits a further subsequence with both displayed limits pointwise almost everywhere. Where $\log p\ne0$ one of $v A_m,\sqrt v f_m$ dominates the other exponentially along that subsequence, proving convergence in measure of $m^{-1}\log\Gamma_m$ to $\log^+p$. The exceptional level $p=1$ is finite since $p^2-1$ is Laurent and nonzero by $h>0$.

On $v>0$ set $P_m=v A_m^2-f_m^2$. This integral Laurent polynomial of span $O(m)$ is nonzero for **every** $m$, as evaluation at $x=-1$ gives $-3 A_m(-1)^2-1$. Thus the identity
$$
 \log\Gamma_m=\tfrac12\log v+\log|P_m|-\log(\sqrt v A_m+f_m)
$$
holds almost everywhere there. The positive part of the last logarithm is $O(m)$ uniformly. Applying the root bound to $P_m$ controls the negative part of $m^{-1}\log\Gamma_m$ on small sets, together with the integrable $\log^-|v|$. On $v<0$ the lower bound $\Gamma_m\ge\sqrt{-v}$ suffices. Positive parts after division by $m$ are uniformly bounded by smoothing. This gives uniform integrability, hence convergence of the integrals to $h$. The two trace estimates now prove both asserted rates.

## Consequences and scope

For each $\eta>0$ the lower bound $\mathcal J(J)\ge(h-\eta)m$ holds with at most $\epsilon m$ crossings separately for $T_m,L_m$ in the actual markings and $W$ in some marking, with $\epsilon>0$ sufficiently small and $m$ sufficiently large depending only on $B,\eta$. Otherwise a sequence with $\epsilon=1/i$ and $m_i\ge i$ violates the estimate just proved, since a diagram of $W$ with $n$ crossings in any marking gives $|H(W)|\le6\cdot 16^n$ by smoothing and marking invariance. Rational fillings have bounded cost regardless of slope. The through condition always refers to the actual gluing.

Finally $\mathcal J(J)\le\log\|V_J\|_1$ by the triangle inequality and $V_J(1)=1$. The reduced mod-two graded Euler characteristic bounds this coefficient mass above by total reduced rank, and smoothing gives the separate bound $4^{c(J)}$. Thus for the competing rational knot fillings the rank is at least $\exp(mh-o(m))$ and crossing number is at least $(mh-o(m))/\log4$. The chosen filling $E$ has zero through entry. No conclusion on Jones detection for $K_m$, or on the count of oriented nontrivial prime units, follows from this estimate.
