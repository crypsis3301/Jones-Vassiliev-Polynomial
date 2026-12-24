# Independent review of the marked twist test

**Verdict.** The bounds in [twists.md](twists.md) and the appended elementary argument hold at the stated input ab17fb76. For the case $b=0$ the unequal pair and the assumption $\liminf r(X)/\log X=0$ suffice. Finite support implies that assumption. For $b>0$ the bounds require neither hypothesis. The test does not exhibit a violating marked knot or decide finite support.

## Writhe and exact equality

In the convention of [strategy.md](strategy.md), $E^2=\delta E$, so $AI+A^{-1}E$ acts by $A$ on $I-E/\delta$ and by $A+A^{-1}\delta=-A^{-3}$ on $E/\delta$. Its $2n$th power acts by $A^{2n},A^{-6n}$ for every integer $n$. The underlying permutation is trivial, so the oriented exterior and its writhe stay fixed. Reversing both strands leaves a crossing sign unchanged and reversing one changes it. Each codirected box adds $2n$ to the writhe, each opposite box adds $-2n$. The extra correction $(-A^3)^{-2n(2b-k)}$ times $A^{-6nk}$ is $A^{-12bn}$. This verifies
```math
V_{K(n)}(A^{-4})=\delta^{-k} A^{-12bn}P(A^{8n}).
```
Here the same handedness means the same **geometric** braid in each box. The correction already accounts for the local orientations.

The all-cap coefficient is the writhe-corrected bracket after replacing the boxes by $E$. Its absolute value at $A=1$ is $2^{c-1}$ for $c$ resulting components, by switching to an unlink. Thus $b_0\ne0$. Exact unity at zero gives $P(1)=\delta^k$. Every further successful index gives a Laurent identity, which is essential for the width argument. Different real specializations of $A$ are unnecessary. A single real value $A>1$ avoiding the finitely many coefficient zeros sends distinct indices to distinct positive roots, so the stated Descartes bounds follow when the test polynomial is nonzero.

## Strengthening the width bound

Use
```math
(Q(U),d)=
\begin{cases}
(P(U)-\delta^k U^{3b/2},8), & b\text{ even},\\
(P(U^2)-\delta^k U^{3b},4), & b\text{ odd}.
\end{cases}
```
When $b>0$ the constant term gives $Q\ne0$. For $b=0$ nonvanishing follows under the stated assumptions from the probe below. Let $S$ be the successful indices when $Q\ne0$. Each $U-A^{dn}$ for $n\in S$ divides $Q$ over $\mathbb Z[A^{\pm1}]$. The product divides it too. After dividing by one monic factor all the other evaluations still vanish since the coefficient ring is a domain and the roots are distinct. The width in $A$ is additive on nonzero products viewed in $\mathbb Z[U][A^{\pm1}]$. The two extreme coefficients multiply without cancellation. By the definition of $W$ the width of $Q$ is at most $W$, so
```math
                     d\sum_{n\in S}|n|\le W .
```
This also treats negative indices and collisions of the two terms at $U^{3b/2}$. If $b$ is even and $3b\le2k$, the degree is at most $k$, so $|S|\le k$.

## The exceptional polynomial and its probe

If $b=0$ and either original bound fails, then $Q=0$ prior to any support hypothesis. Thus $P(X)=\delta^k$. Inserting any common horizontal tangle with cap scalar $h$ a signed monomial gives a signed monomial bracket by substituting $X=f/h$ in this identity. Normalization and the value and derivative at one make the resulting knot an exact unit. The capped parallel probe in [diagonal.md](diagonal.md) bounds a ribbon disk and its powers have multiplicative cap scalars. Only this substitution and the probe count are needed from that note.

I verified the count independently by grouping each doubled crossing into a single map on pairs. For $x=(u,v)$ over $y=(s,t)$ it is
```math
(x,y)\longmapsto ((uv^{-1}s\,v^{-1}u,uv^{-1}t\,v^{-1}u),x).
```
This follows by applying the undercrossing update first at $v$ and then at $u$. A single ordinary crossing on $(u,v)$ left multiplies both entries by $uv^{-1}$ and preserves that difference, so the 30 inverse framing crossings act trivially. For every $h\in A_5$ and every $y\in A_5^2$ I iterated the displayed map 15 times from $((h,1),y)$ and retained precisely those outputs with second pair $y$. All first pairs were unchanged. The numbers of extensions were $1,169,169,121$ for orders $1,2,3,5$, respectively, over all $1,15,20,24$ inputs of those orders. Right translation handles arbitrary pairs. The update is involutory, so these counts work for either strand orientation.

The count on the simultaneous $j$th powers therefore has exactly the form in [twists.md](twists.md). Basing outside the boxes preserves inequalities by right translation. One constant coloring gives a term at base one and a marked unequal pair gives a base greater than one. To create an opposite pair from distinct colored segments one can drag disjoint fingers over intervening arcs into an empty disk, choosing the turns so their adjacent legs are oppositely directed. Overpassing preserves the selected colors.

For finite prime set $S'$ the sum $u_p$ of coefficients on bases prime to $p$ is positive for each $p\in S'$, even for $11$ and $13$. For $e_p=v_p(u_p)+1$, take common multiples $j$ of the finitely many $\varphi(p^{e_p})$ with $j\ge\max e_p$. Nonunit bases modulo $p$ vanish to the required precision and the rest give one by Euler's theorem. Thus $a_j\equiv u_p\bmod p^{e_p}$ fixes all valuations in $S'$ along this progression. The counts are unbounded there. For empty $S'$ growth alone suffices. By connected sum multiplicativity and the Jones span and normalization argument of [transfer.md](transfer.md), a new prime divides the count of a nontrivial prime exact unit.

For the quantitative conclusion [global.md](global.md) applies with the actual number $s$ of distinct positive bases, $2\le s\le (k+1)(k+2)/2$. There are no vanishing subsums and the diagrams cost $O(j+1)$ crossings. This gives $\liminf r(X)/\log X\ge (6s)^{-3s}>0$ using the cited rank and crossing estimates. No six-base bound is needed here. This contradicts the weaker zero lower rate assumption. The elementary proof alone establishes the infinite-support conclusion.
