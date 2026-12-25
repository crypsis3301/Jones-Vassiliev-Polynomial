# Crossing growth on both sides of the twentieth-root test

For all sufficiently large integers $N$, **each** of the following sets contains at least $\exp(c\sqrt{N/\log N})$ distinct unoriented types with $N<c(K)\le 2N$, for an absolute $c>0$.

* Nonunits in $C_2\cap T$ of fourth-cover rank zero.
* Nonunits in $C_2\setminus T$ of positive fourth-cover rank.

The same lower bounds follow for $C_1$ and $C_0$ by inclusion. Thus even after imposing $T$ and rank zero, counting every surviving type cannot give the polynomial estimate needed for prime finiteness. The argument counts actual types in the global crossing filtration, including composites. It gives no lower bound on the count of nontrivial units or prime types. Here $T$ denotes the primitive twentieth-root test alone.

## A uniform consequence of failure of F2

Let $S$ be the Laurent span of $V_K(A^{-4})$ in $A$ and $M$ its number of distinct nonzero complex roots. For any determinant-one knot, failure of the [frozen F2](../jones-trial-25/02/VERDICT.md) implies
$$
                      S=O(M\log(2+M)).
$$
This extends the [bounded root argument](../jones-trial-25/03/powers-review.md) by retaining the target term in the height estimate.

Take a violating presentation. Use the [braid proof](../jones-trial-25/02/forward.md) with width $n\ge2$, length $\ell\ge2$, exterior cost $h$, $d=1+\mathrm{Cat}_n$, $p=6\ell$, $Q=\binom d2$, $C=6h+Qp$, $b_*=\binom{d-1}2$, $m=(d-1)(d-2)$. Thus
$$
 |s|> (d-1)!\,[4C+b_*(8(d-1)C+2+4Qp)].
$$
On the splitting curve of degree $D$ and genus $G$ write
$$
                 W V_{K_u}(A^{-4})=\sum_i a_i\lambda_i^u.
$$
Here $W$ clears the Vandermonde for the distinct eigenvalues alone. The cited proofs give $2G-2\le4DQp$. Each $a_i$ and $W$ is regular off the two end fibers with pole degree at most $2DC$. The $\lambda_i$ are units off those fibers. A ratio of distinct eigenvalues has height at least $D/m$ since it is nonconstant and the two roots generate a field of degree at most $m$. These estimates use the actual $\ell,h$, with no bound assumed on either.

Discard zero coefficients. One surviving term would force its base to be $V_{K_1}/V_{K_0}$, a rational Laurent unit with value one and derivative zero at one, hence constant one. This would give F2 for this presentation. Otherwise at $s$ the surviving terms are independent over the constants by the [pair-field argument](../jones-trial-25/03/powers-review.md), since $m\le(d-1)!$. Adjoin the left side to obtain a minimal dependence of $3\le k\le d$ terms. Divide by a surviving eigenvalue term, giving functions $f_i$ including $1$. Put $H_*=\sum_v-\min_i\operatorname{ord}_v f_i$, an upper bound on each pole degree and hence on each zero degree.

Two different terms give
$$
       \max\{ |s|/m-4C,\ S-2C\}\le H_*/D.
$$
Indeed another eigenvalue term has the first height bound by subadditivity. The normalized target has at least $DS-2DC$ zeros counted with multiplicity away from the ends. The polynomial pulls back with $DS$ such zeros, $W$ adds no poles there and the denominator coefficient can cancel at most $2DC$.

For the upper bound, the ends and the zeros off them of $W$ and the surviving coefficients occupy at most $D(2+2kC)$ points. At each of these the usual Wronskian estimate costs $b=\binom{k-1}2$. At any further zero of the target, every other term is a local unit. Omit one such unit in the Wronskian. Only the target column can lose order, by at most $k-2$ since the rows differentiate through that order. More explicitly, the differential has order at least $\sum_i\operatorname{ord}_v f_i-\min_i\operatorname{ord}_v f_i$ minus the stated cost, with zero cost elsewhere. All omitted-column Wronskians are proportional and nonzero by minimal dependence. Sum over the curve using degree $b(2G-2)$ and at most $DM$ further target points to get
$$
       H_*/D\le b_*(2dC+2+4Qp)+(d-2)M.
$$

Put $L=(d-3)!$. Comparing the first lower bound with the strict threshold gives
$$
       (d-2)M>L b_*(6d-8)C .
$$
In particular $L<M$, hence $d=O(\log(2+M))$. Also $2+4Qp\le5C$, and $2C+b_*(2d+5)C\le 2b_*(6d-8)C$ for $d\ge3$. Comparing the second lower bound now yields $S<3(d-2)M$, as required. Even charging $b_*$ at every target point gives $S=O(M\log^2(2+M))$ by the same comparison, sufficient for a superpolynomial obstruction.

### Padding by a fixed polynomial

More generally, suppose $V_K(A^{-4})=P(A)^v F(A)$ with $P$ a fixed nonzero Laurent polynomial, $v\ge1$ and $F$ a nonzero Laurent polynomial of span $S_F$. Write $M_P$ for the number of distinct nonzero roots of $P$. At a target zero outside the exceptional points the Wronskian cost is at most the smaller of $k-2$ and its vanishing order, since all columns are regular. Charge at most $k-2$ over each root of $P$ and use the pulled-back multiplicities of $F$ elsewhere. Thus the same proof replaces $(d-2)M$ throughout by $R_*=(d-2)M_P+S_F$. Failure of F2 implies $(d-3)!<R_*$ and $S<3R_*$. Since $R_*\le dS$, we have $d=O(\log(2+S))$ and therefore
$$
                  S<3S_F+O(M_P\log(2+S)).
$$
In particular for any fixed $\eta>0$, all determinant-one knots with $S_F\le(1/3-\eta)S$ and sufficiently large $S$ depending only on $P,\eta$ pass F2 in every presentation. No root-disjointness hypothesis is needed.

## Independent polynomials and the crossing interval

Use the [Trial 25 six-plat](../jones-trial-25/03/adversary.md) $L_j=\operatorname{plat}_6(gD^{10j}g^{-1}E)$ for $j\ge1$, where $D$ now denotes the triple full twist. Its diagram costs $60j+26$. The normalized twist $X$ satisfies $(X-I)(X-t^{-3}I)=0$, so $X^{10j}-I=(X^{10}-I)\sum_{a=0}^{j-1}t^{-30a}$. By the [checked seed](../jones-trial-25/03/adversary-review.md),
$$
             V_j=1+t^{-7}(t^{-30j}-1)R(t)
$$
with $R$ as in that review. Hence each $L_j$ passes $C_0$ and the span in $t$ is $w_j=30j+18$. The extreme coefficients are $1,-1$. If all nonzero roots had modulus one, clearing the negative powers would give a real polynomial proportional to its reciprocal by conjugation, with proportionality $-1$. This contradicts $V_j(1)=1$. A root off the unit circle belongs to no other $V_i$, since a common root would have $R\ne0$ and $t^{30(i-j)}=1$. Thus all multiplicity vectors of products are distinguished even after forgetting orientation.

At a primitive twentieth root every even $j$ gives one and every odd $j$ gives the same value of field norm $39055818038761$ by [integer reduction](order20.py). Products with any odd index fail $T$. For fourth-cover colors the triple full twist conjugates by the product of the three affine meridians, with multiplier $r^{-1}$ on the $+--$ triple for $r=2,3$. Its fourth power acts trivially since an affine map with this multiplier has order four. Thus for even $j$ the action of $D^{10j}$ is trivial, leaving the unknot plat of $E$, and for odd $j$ it is the [rank-two seed action](../jones-trial-25/03/verify.py). The other eigenspaces vanish by determinant one and abelianization. Ranks add under connected sum.

All products here mean connected sums of the knots. They retain $C_0$ by multiplicativity and pass F1 since every prime factor has bridge number at most three, by the [prime extraction argument](../jones-trial-25/03/powers.md). To enforce F2, choose one parity and use index $a=1$ for odd or $a=2$ for even. Set $J=\lfloor\epsilon\sqrt{N/\log N}\rfloor$ with $\epsilon>0$ a sufficiently small absolute constant. Take any subset of the other indices of that parity through $J$. Their total $t$-span is $O(J^2)=o(N)$. Add the least number $v$ of copies of $L_a$ bringing the total $t$-span $w$ strictly above $N$. Then $v\asymp N$ and $N<w\le N+w_a$. The ordinary [Jones span bound](../../Detection_6/jones-intervals.tex) gives $c(K)\ge w$. The available diagram costs at most $2w-10v\le 2N$ for all large $N$ since $60j+26=2w_j-10$. This uses no crossing additivity.

Now $S=4w>4N$ and $M\le4\sum_{j\le J}w_j=O(J^2)$ regardless of $v$. Failure of F2 would imply $S=O(\epsilon^2 N)$ with an absolute constant independent of $\epsilon\le1$, impossible for small enough $\epsilon$. There are $2^{J/2+O(1)}$ different subsets and positive span certifies nonunity throughout. This proves both assertions.

## Exact counts and the remaining gap

Keep the [Detection 6 conventions](../../Detection_6/README.md). The cumulative $B_N$ includes the unknot and counts unoriented units, retaining distinct mirrors. The interval sum $Z_N$ is over all unoriented types with $N<c(K)\le2N$, with $n=256[2(2N+1)]^6$, $y_K=np_n(K)^2$ and weight $y_K e^{-y_K}$. Here $p_n$ uses the visible quantum rows in reduced mod-two Khovanov homology of $n$ mirror pairs. Set $D_N=1+NZ_N$. The strongest crossing-only upper bounds found in these notes are [Trial 21](../jones-trial-21/growth.md)
$$
   \sum_{K\ {\rm oriented},\ V_K=1}9.855^{-c(K)}<\infty,\qquad
   \sum_{N\ge1}9.855^{-2N}Z_N<\infty .
$$
Thus $B_N=o(9.855^N)$ by dominated convergence, $Z_N=o(9.855^{2N})$ and $D_N=o(N\,9.855^{2N})$. Trial 17 used $9.95$ for all types. The two-budget density bound has a separate diagram genus restriction.

The [interval theorem](../../Detection_6/jones-intervals.tex) gives doubling limits $2^q$ for $B_N,D_N$ with $q$ counting oriented nontrivial prime units, allowing infinity. Along one unbounded sequence $Z_N\to0$ suffices for detection, and $Z_N=O(N^d)$ for some fixed $d$ suffices for finiteness. Neither upper estimate improves here. In fact all the examples above together contribute only $O(e^{-bN^2})$ for some $b>0$ by [uniform nonunit suppression](../../Detection_6/jones-visibility.tex). The first missing step is an upper estimate on the number of actual units among survivors. Counting survivors with the full weight allowance of a unit loses precisely this distinction. No inference on a density or on the relative growth rates of the two comparison sets follows.
