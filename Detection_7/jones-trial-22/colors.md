# What changes when the level singles out the third color?

Write $J_n$ for the zero-framed reduced Jones polynomial in dimension $n$. Thus $J_1=1$ and $J_2=V$. For each odd prime $p\ge5$ put
$$
      m=m(p)=\text{the odd member of }\{(3p-1)/2,(3p+1)/2\}.
$$
In particular $3p\equiv\pm1\bmod m$ and $3\nmid m$. We use $m$-congruence of closed manifolds as defined in [the cover proof](a.md), allowing orientation reversal.

**A consequence for finiteness.** Suppose there are finitely many but at least one oriented nontrivial prime unit. Then there are constants $M\ge1,p_0$ such that for every prime $p>p_0$ and every nontrivial unit $K$,
$$
 Y_p(K)\text{ is }m(p)\text{-congruent to }S^3
 \quad\Longrightarrow\quad
 \#\{\text{prime factors of }K\text{ with repetition}\}
 \ \ge\ \frac{m(p)-1}{2M}.
$$
Thus if the stated congruences occur along unbounded primes for nontrivial units $K_p$ with $o(p)$ summands, there must be infinitely many prime units. For a single fixed nontrivial knot $H$, even without assuming $V_H=1$, congruences for infinitely many such primes would give $J_3(H)=1$ and infinitely many prime Jones units.

## Transfer

At each divisor $r>1$ of $m$, necessarily $r\ge5$, use the same structure and notation as in [equations (1)–(3)](a.md). Instead of a single strand insert the color $e_2=e_1^2-1$ around the surgery meridian. With $z=w^j$ its eigenvalue is
$$
 (z+z^{-1})^2-1=z^2+1+z^{-2}.
$$
Multiplication by $[j]$ gives $[3j]$. Division by the unknot value $[3]$ therefore gives
$$
 J_3(H;t)=\sum_j\frac{[3j]}{[3]}\operatorname{tr}(M_j).
$$
The denominator is invertible after inverting $r$ because $3$ is coprime to $r$. Frobenius and $3p\equiv\pm1\bmod r$ now give
$$
             B_p(H)\equiv J_3(H;t^p)\pmod p .
$$
Every $m$-move is an $r$-move. Take squared moduli in characteristic zero as in [the torus calculation](surgery.md). If $Y_p(H)$ and $Y_p(H')$ are $m$-congruent in either orientation, their normalized quantum invariants have equal squared moduli. Hence, putting $N_H(X)=J_3(H;X)J_3(H;X^{-1})$, we obtain
$$
   N_H(X)-N_{H'}(X)\equiv0
   \pmod{p,\ 1+X+\cdots+X^{m-1}}.                           \tag{1}
$$
Indeed $t\mapsto t^p$ permutes primitive $r$th roots and the cyclotomic factors for $r>1$ dividing $m$ are pairwise coprime modulo $p$.

## The two alternatives

Taking $H'=U$ in (1), if $H$ is fixed and the congruences recur for unbounded primes, the fixed difference $N_H-1$ must vanish identically by the span and coefficient argument. Thus $J_3(H)$ is a Laurent unit. Its value one and vanishing first derivative at one, immediate from the [Habiro expansion](b-review.md), force $J_3(H)=1$.

In that case all connected powers of $H$ have $J_3=1$ by multiplicativity. Their $(2,1)$ cables, using winding two and the preferred longitude, have ordinary Jones polynomial one. Indeed the solid-torus bracket of that pattern is a combination of $e_0$ and $e_2$, by resolving its one crossing and using $e_1^2=e_0+e_2$. Evaluating on any such companion gives the same framed value as on the unknot. Zero framing of the companion makes the pattern framing correction independent of it, and the pattern on the unknot is the unknot. If $H$ is nontrivial these are prime knots of unbounded bridge number by [Trial 16, Section 1](../../Detection_6/jones-trial-16/satellite.md), using bridge additivity minus one for the companions. The pattern has wrapping two and no local summand, since its unknot closure is trivial. This proves the fixed-knot claim.

Now assume the nonempty set of prime units is finite. The preceding cable argument rules out $J_3(P)=1$ for every such prime $P$, and hence $J_3(P)$ has positive span. Let $M$ be the maximum of those spans. Take $p_0$ larger than three and than all absolute extreme coefficients in this finite list. Every unit is a connected sum of prime units. For $K$ with $k>0$ factors the span $s$ of $J_3(K)$ is positive and at most $kM$, and its two extreme coefficients remain nonzero modulo $p>p_0$. Thus $N_K-1$ has span exactly $2s$ modulo $p$. Equation (1) implies $2kM\ge2s\ge m-1$ as asserted.

## Testing the inference between levels

The two actual knots $L,R$ of [the braid calculation](b.md) have the same ordinary Jones polynomial. At every odd level $r\ge5$ dividing $2p\pm1$ their normalized invariants in the structures of [the transfer](a.md) agree modulo $p$. In contrast, their $p$-fold covers are **not** $m(p)$-congruent for any sufficiently large prime $p$, even up to reversal. Indeed $J_3(L;t)-J_3(R;t)$ starts with $320(t-1)^4$ by that calculation. Since both take value one, $N_L(t)-N_R(t)$ starts with $640(t-1)^4$. This nonzero fixed difference cannot satisfy (1) for unbounded primes.

The distinction is between equality of the specified quantum residues and a surgery equivalence. The test above disproves propagation of those ordinary-color residues to the third-color residues for general pairs of knots. The two knots have common polynomial different from one. It remains unknown here whether the special fiber of one forces any of the required third-color relations.
