# Independent verification of the fixed Taylor depth construction

**Accepted.** I checked [depth.md](depth.md) (SHA-256 prefix c94bd82e6df1bb9d) against the [baseline](BASELINE.md), [exponential theorem](exponential.md) (2b8b8709aba2f64d) and [fixed-factor bound](asymptotics.md) (c14108934691794f). For each fixed nonnegative integer $h$ and finite set of positive orders $\mathcal D$ there exist $a>0,N_0$ such that for every integer $N\ge N_0$ at least $e^{aN}$ unoriented types, retaining distinct mirrors, have
$$
 N<c(K)\le 2N,\qquad K\in C_2\cap T,\qquad r(K)=0,\qquad V_K\ne1.
$$
They have value one at every root of the specified orders and agree with one through Taylor degree $h$ at one. Enlarge $h$ to at least four, and take $j$ a fixed common multiple of $20$ and all listed orders.

## The commutator

Use the [six-plat orientations and notation](../jones-trial-25/03/adversary.md). Purity makes the product of the normalized matrices the normalized product, including inverses. Four of the five cap matchings have a pair at 12 or 23. These span the sum of the turnback images over the fraction field. The only remaining matching is $(16)(25)(34)$. The normalized twist $X$ fixes those images by the two turnback identities and induces $A^{12}=q=t^{-3}$ modulo them. Thus $P=(X-I)/(q-1)$ is idempotent of rank one. The top cap kills $X-I$ and the bottom cap does too after commuting $X$ through $E$. At $A=1$ the generators become involutions, and the writhe of a pure braid is even. Consequently $X(1)=G_i(1)=I$ and $P$ is regular there.

Write $G=G_i$ and $u=\operatorname{tr}(PG), v=\operatorname{tr}(PG^{-1})$. Rank one gives $PGP=uP$ and $PG^{-1}P=vP$. For $G'=GXG^{-1}X^{-1}$ use $X^{-1}P=q^{-1}P$, $PX=qP$ and the cap identities to compute
$$
 TG'P=q^{-1}(q-1)T G P G^{-1}P,\qquad
 P(G')^{-1}B=q(q^{-1}-1) P G P G^{-1} B.
$$
Multiplication gives $b_{i+1}=-q^{-1}(q-1)^2uv\,b_i$. Each factor $(q-1)u,(q-1)v$ is a trace of a Laurent matrix obtained with $X-I$. This removes all possible poles at the other points where $q=1$ once $b_0$ is Laurent.

I reran [the independent seed computation](../jones-trial-25/03/verify.py). Its expansion for exponent ten, divided after subtracting one by $q^{10}-1$, gives $b_0=t^{-7}R(t)$ with the [recorded coefficients](../jones-trial-25/03/adversary-review.md). Their first nonzero moment is $480$ at index five, so the leading term of $b_0$ is $4(t-1)^5$. Both traces have value one at $A=1$. Since $q-1$ starts with $-3(t-1)$ and $q^{10j}-1$ with $-30j(t-1)$, the leading term of $V_{P_i}-1$ is
$$
             -120j(-9)^i(t-1)^{6+2i}.
$$
Here $X^{10j}=I+(q^{10j}-1)P$ over the field and the resulting scalar identity is Laurent everywhere on $\mathbb C^\times$. This proves the tests even at order three. Choose $6+2i>h$. The polynomial has positive span $w'$ since a knot monomial with value one and zero derivative at one is constant.

## Topology and the variable summand

The permutation is that of $E$, so each plat is a knot with at most three bridges. The determinant is one by specialization at $-1$. For slopes $r=2,3$ in the affine coloring calculation the first three disk meridians have product of slope $r^{-1}$, even after the pure conjugator. This product has fourth power the identity by the geometric sum in $\mathbb F_5$. The triple full twist acts by simultaneous conjugation by the product, and $4\mid10j$. Cancel the inverse conjugator, leaving just the unknot. The trivial character contributes zero by abelianization, and the order-two character contributes zero by the determinant. These exhaust the fourth roots in $\mathbb F_5$. Rank adds by lifting the connected sum sphere.

For $B_h(H)$ the Whitehead embedding acts on the framed skein modulo the empty link by a map divisible by $A+1$. Indeed each image component has winding zero, so crossing changes and isotopy reduce it to a trivial circle at $A=-1$, where framing corrections are one. Iteration gives $h$ factors and the difference of the two companion evaluations gives one more. Preferred framings compose and both patterns preserve the unknot. The Alexander polynomial is trivial by winding zero at the Whitehead stage and the satellite formula at the cable stage, so the fourth-cover homology vanishes by the cyclic resultant. The [cable identity](../jones-trial-24/direct.md) applies because $t^{j\pm1}=t^{\pm1}$ at $t^j=1$, with the sign at $-1$ fixed by determinant one and reduction modulo four. This verifies C0 including $a_2$ by the second derivative identity.

## Uniformity over inputs and presentations

Each of the fixed $h+1$ satellite operations has wrap at least two, preserving nontriviality. The [fiber and crossing estimates](../../Detection_6/jones-trial-16/satellite.md) therefore compose to a constant fiber bound and a linear cost. The two-bridge count used in [the exponential theorem](exponential.md) at $\lfloor\alpha N\rfloor$ crossings, with $\alpha>0$ sufficiently small, gives exponentially many distinct oriented $B_h(H)$ of cost at most $\epsilon N$.

Use $L\ge c(P_i)$ and $\epsilon$ as in the candidate. The first index $v$ exceeding $N$ in crossing number exists by the span lower bound, with
$$
 (1-\epsilon)N/L<v\le\lfloor N/w'\rfloor+1.
$$
The lower inequality follows by subadditivity starting at index zero. Applying subadditivity at $v-1$ gives the upper crossing bound $N+L$. The span fraction of the variable factor is at most $\epsilon N/(vw')<1/4$, unchanged on passing to $A$, and total span grows at least linearly.

In particular the [Wronskian estimate](asymptotics.md#padding-by-a-fixed-polynomial) applies uniformly. Outside the exceptional points only the target column can lose order, bounded by the minimum of its zero order and $k-2$ for a minimal dependence of size $k$. This charges at most $d-2$ per fixed root after dividing by the covering degree, and at most the variable span elsewhere. Thus failure of F2 would give $S<3S_F+O_{P_i}(\log(2+S))$, impossible for large $N$. For F1 the [peripheral quotient](../jones-trial-25/01/forward.md) can be nonzero only if the repeated companion has determinant greater than one. Prime extraction then forces one prime factor with both bridge number at least four and nontrivial Alexander polynomial by nonzero winding. Every prime factor from the plat has at most three bridges, and every prime factor of $B_h(H)$ has trivial Alexander polynomial. This checks both universal conditions without assuming closure under sums.

Oriented cancellation is injective for each fixed $v$, so passing to all outputs loses at most a linear factor and forgetting orientation at most another factor two. All constants may depend on $h,\mathcal D$. The positive span persists for every sum. No passage to one knot at all depths or conclusion about the [exact units or prime finiteness](CONJECTURE.md) follows.
