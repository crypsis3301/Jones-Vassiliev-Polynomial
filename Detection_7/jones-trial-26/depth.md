# Rank zero with any fixed Taylor depth

**Strengthening.** In the rank-zero part of the [exponential theorem](exponential.md), one can additionally impose agreement with the unknot through any fixed Taylor degree $h$ at one. Both the rate and the threshold may depend on $h$ and on the finite set of root orders. No single example here agrees at every depth.

Take $h\ge4$ and fix $j$ as in that theorem. Replace the variable summand there by $B_h(H)=C_j(W^h(H))$. Its bracket difference now vanishes modulo $(A+1)^{h+1}$ by the same winding-zero argument. Its cost is still at most linear in $c(H)$, the fibers are still bounded and $\Delta_{B_h(H)}=1$.

## A fixed nonunit to add

Use the [six-plat notation](../jones-trial-25/03/adversary.md). Starting with its pure conjugator $g_0=g$, recursively set $g_{i+1}=g_i D g_i^{-1}D^{-1}$ for the triple full twist $D$. Let
$$
       P_i=\operatorname{plat}_6(g_iD^{10j}g_i^{-1}E).
$$
The middle twist acts trivially at the desired roots by the formula below and trivially on fourth-cover colorings with multipliers 2 and 3 since $4\mid10j$. As in the [seed computation](asymptotics.md), all these knots have determinant one, rank zero and bridge number at most three.

For the exact polynomial work on the five cap matchings, in reading order. Let $X$ be the writhe-normalized matrix of $D$, $q=t^{-3}$, and $P=(X-I)/(q-1)$ over the rational function field. This is a rank-one projector. Indeed $X$ fixes the four matchings with a turnback in the first triple and acts by $q$ on the remaining quotient. The projector is regular at $A=1$ since $X(1)=I$ and $q-1$ has a simple zero there. For the initial cap row $T$ and final functional $B$ including $E$, we have $TP=0=PB$ by the cap identities in the seed proof. Write $G_i$ for the normalized matrix of $g_i$, so $G_i(1)=I$ by purity. Define
$$
       b_i=T G_i P G_i^{-1}B,\qquad V_{P_i}(t)-1=(q^{10j}-1)b_i .
$$
Thus the displayed equality at roots is valid when $q\ne1$. At $q=1$ we use the following Laurent identity to avoid any singular specialization.

The [original polynomial](../jones-trial-25/03/adversary-review.md) gives $b_0=t^{-7}R(t)$, nonzero of order five at one. Put $PG_iP=u_iP$ and $PG_i^{-1}P=v_iP$. The scalars are regular at one with value one, by taking traces. Using $X=I+(q-1)P$ in $G_{i+1}=G_i XG_i^{-1}X^{-1}$ gives
$$
 T G_{i+1}P=(q-1)q^{-1}v_i\,T G_iP,\qquad
 P G_{i+1}^{-1}B=(1-q)u_i\,P G_i^{-1}B.
$$
Hence $b_{i+1}=-(q-1)^2q^{-1}u_iv_i b_i$. Both $(q-1)u_i$ and $(q-1)v_i$ are Laurent polynomials in $A$ by taking the trace with $X-I$ in place of $P$. By induction every $b_i$ is Laurent in $A$, so the formula holds at all the required specializations, including $q=1$. At one, $V_{P_i}-1$ has exact order $6+2i$. This follows also in the $t$ variable since $dt/dA$ is nonzero there. Fix $i$ with $6+2i>h$. The resulting knot $P_i$ passes the required tests and has positive Jones span $w'$ since the only monomial knot polynomial is one.

## Reaching the interval without any diagram efficiency assumption

Fix an integer $L\ge c(P_i)$, $L>0$, and choose $0<\epsilon<1$ with $\epsilon L/((1-\epsilon)w')<1/4$. As in [the counting argument](exponential.md), choose exponentially many distinct oriented $B_h(H)$ with crossings at most $\epsilon N$. For each take the **first** $v\ge1$ at which $K=B_h(H)\#P_i^{\#v}$ has $c(K)>N$. This index exists by span additivity and is at most $\lfloor N/w'\rfloor+1$. Crossing subadditivity at the preceding index gives $c(K)\le N+L\le 2N$ for large $N$. Also $v>(1-\epsilon)N/L$. No monotonicity assumption is used.

The remaining Jones span is at most $\epsilon N$ in $t$, less than a quarter of total span by the choice of $\epsilon$. Thus the [fixed-factor estimate](asymptotics.md#padding-by-a-fixed-polynomial) gives F2 uniformly for large $N$. F1 follows from trivial Alexander polynomial on the variable summand and the three-bridge presentation on the fixed one, exactly as in the exponential theorem. The tests persist by multiplication and rank adds. The positive span witnesses nonunity. There are $O(N)$ possible values of $v$, and oriented cancellation works for each fixed $v$. This loses at most a linear factor, followed by a factor of two for orientation. The count remains exponential as claimed.
