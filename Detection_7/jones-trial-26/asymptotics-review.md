# Independent check of the crossing counts

**Accepted, with a stronger lower bound.** I read the [question](CONJECTURE.md) and [baseline](BASELINE.md) first, then [asymptotics.md](asymptotics.md) and [order20.py](order20.py) (SHA-256 prefixes `c14108934691794f` and `3d405ccb7f10d41b`). I used the frozen Jones archive at `1cef0bf04425265b9c0c4023190469d831350e9f` and the cited local supplements. The final construction below gives $\exp(c\sqrt N)$ distinct unoriented nonunits in $C_2$ for **each** rank $2a$ with $0\le a\le\lfloor N/48\rfloor$, for every sufficiently large $N$. Here $T$ holds exactly when $a=0$ within this construction.

## Reconstructing the Wronskian argument

Use the notation of [the proposed proof](asymptotics.md). A violation of [F2](../jones-trial-25/02/VERDICT.md) for a determinant-one knot requires a nontrivial pure braid, so $d\ge3$, $\ell\ge2$, $C\ge36$. I checked the following inputs against the [braid argument](../jones-trial-25/02/forward.md) and the [pair-field estimate](../jones-trial-25/03/powers-review.md).

* The normalized braid and inverse have entry radius $p$. The generic matrix is diagonalizable by unitarity on the arc near $i$ and specialization of the squarefree characteristic polynomial. The eigenvalues and inverses are integral away from the two ends, with pole orders bounded by $p$ times the local ramification index there. The squared difference product has Laurent radius at most $2Qp$, so Riemann–Hurwitz gives $2G-2\le4DQp$.
* Clear the Vandermonde $W$ for the actual distinct eigenvalues. Sampling at consecutive indices starting at zero costs at most $6h+jp$ in the one replacement column at row $j$ and $jp$ in the other columns. This gives pole degree at most $2DC$ for each cleared coefficient and $W$, all poles at the ends. No target is used here.
* Distinct bases have nonconstant ratio since they specialize to one over $A=1$. The pair field has degree at most $(d-1)(d-2)=m$ by adjoining roots successively. A pole on its curve has pullback of degree at least $D/m$. Thus any ratio of surviving terms at $s$ has height at least $D(|s|/m-4C)$, including negative $s$.

For a minimal dependence on $k$ terms, normalize by one of them and write $H_*=-\sum_v\min_i\operatorname{ord}_v f_i$. Since one term is $1$, each individual height is bounded by $H_*$. Omitting any column gives proportional nonzero Wronskians of weight $b=\binom{k-1}2$ by minimality in characteristic zero. In local coordinates omit a column of minimum order. The order is at least the sum of remaining orders minus $b$, with no loss when all are units. Summing orders therefore bounds $H_*$ by $b(2G-2)$ plus the sum of local losses. For eigenvalue terms alone the ends and coefficient zeros cost at most $bD(2+2kC)$, giving
$$
 |s|/m\le4C+b(2+2kC+4Qp).
$$
This contradicts the frozen threshold since $m\le(d-1)!$ and $2k\le8(d-1)$. At least one term survives by the sample at zero. A unique surviving term has base $V_1/V_0$, a rational Laurent unit with value one and derivative zero at one, hence constant one. This gives determinant one at all replacements, also impossible.

Adjoining $WV_s$ now makes a minimal dependence, with $3\le k\le d$. Normalize by an eigenvalue term. The target contributes at least $DS-2DC$ zeros off the ends after division, since only the denominator coefficient can cancel the pulled-back zeros of $V_s$. Include the zeros of $W$ in the exceptional set, still of size at most $D(2+2kC)$. At each remaining target zero of order $u$ all other columns are units. Omit one of them. Each determinant monomial contains one target derivative of order at most $k-2$ and all other entries are regular. The order is at least $\max(0,u-k+2)$, so the loss is at most $\min(u,k-2)$.

Consequently
$$
 \max(|s|/m-4C,S-2C)\le H_*/D
 \le b_*(2dC+2+4Qp)+R.
$$
One can use $R=(d-2)M$. More generally let $V_s=F\prod_{i=1}^l P_i^{v_i}$ for a fixed finite list of Laurent factors, with nonnegative integral powers. Use $R=(d-2)M_0+S_F$ where $M_0$ counts distinct nonzero roots of the **active** factors. Each such root has at most $D$ preimages. Elsewhere the sum of pulled-back multiplicities of $F$ is at most $DS_F$, including ramification. Overlap causes no problem.

Writing $L=(d-3)!$, subtraction of the upper bound from the strict threshold divided by $m$ gives $R>L b_*(6d-8)C$, using $L\ge1$ on the subtracted terms. Also
$$
 S\le R+[2+b_*(2d+5)]C<3R,
$$
since $2+4Qp\le5C$ and $2+b_*(2d+5)\le2b_*(6d-8)$ already at $d=3$ and thereafter. For the first choice of $R$ this implies $L<M$ and $S=O(M\log(2+M))$. For the second, $L<R\le dS$ by span additivity, so factorial growth implies $d=O(\log(2+S))$ and
$$
 S<3S_F+O(M_0\log(2+S)).
$$
This proves the stated padding lemma and its finite-list extension uniformly in all presentations.

## The seed, norm and ranks

I reran [the spin and color check](../jones-trial-25/03/verify.py) and [the norm code](order20.py). The [triple twist relation](../jones-trial-25/03/adversary.md) gives $X^{10}(X^{10}-I)=t^{-30}(X^{10}-I)$, proving the claimed geometric progression from the seed. The factor $R(t)$ has order five at one and $t^{-30j}-1$ vanishes at every tenth root. Thus $C_0$ holds and the extreme terms of $V_j$ have degrees $-7-30j,11$ and coefficients $1,-1$. Clearing the lower degree, if all roots were on the unit circle then conjugation would force anti-reciprocity, contradicting value one at one. A common root at distinct indices forces $t^{30(i-j)}=1$ by subtraction since $R$ cannot vanish there. Hence every multiplicity is recoverable from a root off the unit circle.

In [order20.py](order20.py) the shifts implement $\Phi_{20}=t^8-t^6+t^4-t^2+1$ and the permutation sign counts inversions. As an independent check I took the Sylvester determinant by fraction-free elimination with row pivoting for
$$
 \operatorname{Res}_t(\Phi_{20}, t^{30j+7}+(1-t^{30j})R(t)).
$$
For $j=1,2$ I got $39055818038761,1$ respectively. Clearing powers preserves norm since the norm of $t$ is one. At primitive twentieth roots $t^{30}=-1$, so the parity reduction holds for every $j$ and even indices give value one exactly.

On the triple the full twist is simultaneous conjugation by the preserved product of affine meridians. Its multiplier $r^{-1}$ for $r=2,3$ has order four and $1+r^{-1}+r^{-2}+r^{-3}=0$. Thus the even case reduces to the unknot and the odd case has the seed action. The seed color counts $5,25,25,5$ include one free translation parameter, giving total rank two. Abelianization and determinant one handle $r=1,4$. The connected sum sphere lifts to a separating sphere, giving additive rank. All prime factors have bridge number at most three. By [prime extraction](../../Detection_6/jones-trial-16/satellite.md#1-a-bounded-number-of-companions-for-a-fixed-pattern) a nontrivial F1 companion would force a prime factor with at least four bridges. A trivial companion has vanishing peripheral quotient. This verifies F1 throughout.

## Uniform counts at prescribed ranks

Fix $N$ and $0\le a\le\lfloor N/48\rfloor$. Use $a$ copies of $L_1$ and any subset of the even indices $4\le j\le J=\lfloor\sqrt N/20\rfloor$. The subset has total $t$-span $w_F\le15J^2+33J\le N/20$ eventually. Add the least $v\ge0$ copies of $L_2$ giving $w=48a+78v+w_F>N$. Then $w\le N+\max(78,N/20)$ and $a+v>19N/(20\cdot78)$. Since each displayed diagram costs $2w_j-10$, for all large $N$ we have
$$
 N<w\le c(K)\le 2w-10(a+v)<2N.
$$
The lower bound is the [Jones span inequality](../../Detection_6/jones-intervals.tex). The fixed list consists of $V_1,V_2$ in the $A$ variable, and $S_F=4w_F\le S/20$, so F2 holds uniformly. There are $2^{\lfloor J/2\rfloor-1}$ distinct products distinguished by their Jones polynomials even after forgetting orientation. Every product has positive span, rank $2a$, and twentieth-root norm $39055818038761^a$. Both sides of the original estimate follow, including in $C_1,C_0$ by inclusion.

## Scope

I used the [Trial 21 summability result](../jones-trial-21/growth-review.md) and the [interval classification](../../Detection_6/jones-intervals.tex) as inputs. With $x=1/9.855$, $x^NB_N\to0$ by domination by the oriented summable weights $x^{c(K)}$. Summability gives $x^{2N}Z_N\to0$, hence $x^{2N}D_N/N\to0$. The interval uses the single index $n=256[2(2N+1)]^6$ throughout. Its nonunits have $np_n^2\ge16[2(2N+1)]^2$, so all constructed knots together contribute $O(e^{-bN^2})$. Counting all survivors at a unit's weight allowance cannot give the polynomial bound on $Z_N$. This leaves the upper estimates, density question, detection and prime finiteness unchanged. The examples make no claim about positive ranks inside $T$ beyond this particular family.
