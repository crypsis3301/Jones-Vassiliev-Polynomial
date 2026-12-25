# One finite group for a whole family of prime satellites

The [two questions](CONJECTURE.md) concern all classical knots. The starting material is Jones–Vassiliev revision `1cef0bf04425265b9c0c4023190469d831350e9f` and the [Trial 23 supplement](../jones-trial-23/RESULTS.md) (manifest `bad36e8d`). I use the satellite and counting arguments in Trials 16, 19 and 21 below. This is a conditional result, with no assumption of literature priority.

## Claim

Suppose some nontrivial knot $K$ has **$J_3(K)=1$**, with reduced zero-framed colors indexed by dimension. Ordinary unity of $K$ is unnecessary. Write $Y_2(L)$ for the double branched cover and put
$$
 a_G(L)=|\operatorname{Hom}(\pi_1Y_2(L),G)|.
$$
There is **one finite group $G$** and there are positive integers $A,B,Q$, $Q>1$, and prime knots $L_j$ for all $j\ge1$ such that
$$
 V_{L_j}=1,\quad g(L_j)=1,\quad\Delta_{L_j}=1,\quad
 c(L_j)=O_K(1+j),\qquad a_G(L_j)=A+BQ^j.                 \tag{1}
$$
If all colors of $K$ equal one, all colors of every $L_j$ equal one too. For this same group, as $X$ tends to infinity,

* the multiplicative rank of the counts on prime units of genus one through $X$ crossings is $\gg_K\sqrt X$,
* in the interval $X<c\le 2X$ the counts on units, allowing composites, have rank $\gg_K\sqrt X$ and at least $\exp(\Omega_K(X^{1/3}))$ different values.

These conclusions survive deleting any fixed finite set of rational primes from the counts. Rank means dimension of the rational span of the prime valuation vectors. In particular the group does not depend on the desired rank. It may depend on $K$ and need not be $A_5$.

### The pattern

Plumb two annuli along a square to form a punctured torus. Tie $K$ with framing zero into the first band and $H$ with framing one into the second. Let $L(H)$ be the boundary. These are the two-band patterns of [Lewark–Zibrowius, §4.2](https://arxiv.org/pdf/2208.13612#page=21). Either choice of clasp sign works after changing signs of framing conventions. The Seifert matrix, up to conventions, is
$$
 \begin{pmatrix}0&1\\0&1\end{pmatrix},
$$
since the bands have self-linkings zero and one and the single plumbing gives one off-diagonal entry zero and the other a unit. Thus $\Delta=1$. If one band is unknotted and untwisted its core compresses the surface. Indeed it bounds a disk on the side away from the other band in the plumbing, so compression gives a spanning disk.

Here $L(U)=W(K)$ is an untwisted Whitehead double, nontrivial for $K\ne U$ by the wrapping-two bridge inequality. Remove the full twist in its second band to get an unknot. The circle $C$ around the two edges of the band has linking zero with $W(K)$. Tying $H$ into this band replaces $\nu C$ by $E(H)$ with the meridian and preferred longitude exchanged up to signs, keeping the full twist. Equivalently this inserts zero-framed parallels into the band. A diagram costs at most a fixed constant plus $8c(H)$ by correcting the writhe first. The standard Whitehead pattern and [Trial 16, §§1, 3–4](../../Detection_6/jones-trial-16/satellite.md) give the wrapping, cost and skein conventions used here.

For any $H$, replacing $K$ by $U$ gives the unknot by compression. In the solid torus around $K$ the pattern meets a meridian disk twice. Its ordinary annular skein uses only $e_0,e_2$ by smoothing at the cut. Hence $J_3(K)=1$ makes $V_{L(H)}=1$. The same replacement preserves each color if $K$ has all colors one, by expanding the colored pattern in the full solid-torus basis. Framing corrections agree since the companion framing is zero. More generally for **every** pattern $P$ and every color $s$, an all-color unit gives $J_s(P(K))=J_s(P(U))$. Thus arbitrary patterns reproduce their unknot-companion values, which need not be one.

### A loop in the double cover

Put $M=Y_2(W(K))$. The two lifts $C_+,C_-$ of $C$ cobound the annulus covering its twice-punctured spanning disk, where the punctures are the two branch points. They represent the same conjugacy class up to inversion. Either normally generates $\pi_1M$. To see this, use a product ball around the disk containing two straight branch strands. Its branched cover is annulus times interval, a solid torus, with either lift parallel to the core. Removing the full twist changes the filling of this solid torus's exterior to $Y_2(U)=S^3$. Killing the core in the original filling kills the whole peripheral group, hence gives a quotient of the group of the other filling. This proves the assertion.

By [Trial 23, first proposition](../jones-trial-23/maps.md), nontriviality of $W(K)$ gives a nontrivial finite quotient $F$ of $\pi_1M$ by Smith, Poincaré and residual finiteness. Choose $n$ to be the **largest** order of the image of $C_+$ over all homomorphisms $\pi_1M\to F$. Normal generation gives $n\ge2$.

### A knot with controlled longitude and meridian

Choose a prime $p\equiv1\bmod |F|$ and $\zeta\in\mathbb F_p^\times$ of order $n$. Let $D=\mathbb F_p[F]$ with the left regular action and $G=D\rtimes F$. Take the twist knot $R$ given by plumbing two unknotted bands with framings $m,1$. Its Seifert matrix has the displayed form with $m$ in place of zero, giving normalized polynomial
$$
 \Delta_R(t)=1+m(t+t^{-1}-2).
$$
Choose $m$ divisible by $|F|$ with $\Delta_R(\zeta)=0$ modulo $p$. This is possible by the Chinese remainder theorem since $\zeta+\zeta^{-1}-2\ne0$ and $p\nmid |F|$.

Every map $\pi_1E(R)\to F$ factors through the cyclic abelianization. On the exterior before twisting, the extra filling relation $\mu_C\lambda_C^{\pm m}=1$ at the twist axis is the same in $F$ as $\mu_C=1$. The latter gives the unknot exterior, as in [Trial 17](../../Detection_6/jones-trial-17/finite-tests.md). Therefore every homomorphism into $G$ has metabelian image. The preferred longitude is killed because it lies in the second derived subgroup. Indeed the punctured Seifert surface expresses it as a product of commutators of loops of linking number zero.

For a prescribed meridian image $g=(v,f)\in G$ there are exactly
$$
 p^{d(f)},\qquad
 d(f)=\dim_{\mathbb F_p}
 \operatorname{Hom}_{\mathbb F_p[t^{\pm1}]}(\mathcal A_R,D_f)       \tag{2}
$$
extensions, where $\mathcal A_R$ is the Alexander module over $\mathbb F_p$ and $t$ acts on $D_f$ by $f$. In fact the knot group splits over its abelianization via a meridian. Its commutator subgroup maps to $D$, and the only remaining condition is equivariance for conjugation by that meridian. This is exactly (2), since $v$ does not affect conjugation on $D$.

If $f$ has order $h$, its matrix is $|F|/h$ disjoint regular cycles of length $h$. Hence every $h$-th root occurs with multiplicity $|F|/h$ over $\mathbb F_p$. The Alexander module has presentation $tS-S^T$ for the Seifert matrix $S$ above. At any nonzero scalar the nullity is one exactly at a root of $\Delta_R$ and zero elsewhere, since there is a unit off-diagonal entry. The roots are $\zeta,\zeta^{-1}$, counted only once when $n=2$. Consequently, among $h\le n$,
$$
 d(f)=
 \begin{cases}
 d=(|F|/n)\,|\{\zeta,\zeta^{-1}\}|,&h=n,\\
 0,&h<n .
 \end{cases}
$$
This is where maximizing the order matters.

### Gluing and the exact count

Take $H=R^{\#j}$ and $L_j=L(H)$. The two copies of $E(H)$ inserted in the double cover are ordinary, unbranched copies since $C$ has even linking number. More explicitly the mod-two linking homomorphism on the complement of the branch knot and axis is unchanged and is trivial on each inserted exterior because its meridian maps to the old axis longitude. The exterior of the two lifts in $M$ stays connected. Choose base paths to its two boundary tori and apply van Kampen. Every map of the new cover group into $G$ kills both old axis meridians because the inserted longitudes die. Its restriction therefore descends uniquely to $\phi:\pi_1M\to G$. For each such $\phi$ the two meridian values on the inserted pieces are prescribed by $\phi(C_\pm)$ up to the fixed choices of inversion and paths. The $j$ factors on each side are independent with common meridian image by the connected sum presentation. Thus each $\phi$ contributes $p^{2jd(f)}$, where $f$ is the projection of $\phi(C_+)$ to $F$.

Summing gives (1) with $Q=p^{2d}$, $B$ the number of maps attaining order $n$ after projection, and $A$ the number of remaining maps. A maximizing map lifts via $F\subset G$, and the trivial map contributes to $A$. This proves positivity of both coefficients. In particular $a_G(L_j)>1$, excluding the unknot. Genus at most one now gives genus exactly one and primeness by genus additivity.

### Independence and the weighted interval

Write $u_i=A+BQ^i$. For $j>i$ the gcd of $u_i$ and $u_j$ divides $A(Q^{j-i}-1)$. Take a block of $s=\lfloor\sqrt M/2\rfloor$ indices beginning at $M$. Assign each prime occurring in the block to one index maximizing its valuation there. Weight each valuation by the logarithm of its prime. The total weight in row $i$ assigned to other rows is at most
$$
 \sum_{j\ne i}\log\gcd(u_i,u_j)
 \le (s-1)\log A+\tfrac12s(s-1)\log Q
 <\tfrac12\log u_i
$$
for large $M$. Summing the weighted columns by assigned index gives a strictly diagonally dominant square matrix. Its rows are independent, so the original valuation vectors are independent as well. Removing finitely many prime columns costs at most their number in rank. With $M$ a small fixed multiple of $X$, the diagram bound proves the first rank claim.

For the interval, append copies of $W(K)$ to any unit initially of cost at most $X$, stopping at the first crossing number above $X$. This happens by genus additivity and overshoots by at most $c(W(K))$ by subadditivity. Counts multiply by the free product formula for double covers under connected sums, so the rank decreases by at most one upon projection modulo the valuation vector of $a_G(W(K))$. This proves the interval rank claim. For the distinct-value bound start instead with $M$ a sufficiently small constant times $X^{2/3}$ rounded down. The **sum** of diagram costs over the block is then at most $X$. Select $\gg X^{1/3}$ rows independent after both projections. All subset sums give different projected vectors and remain distinct after the same padding procedure. By [Trial 21, §2](../jones-trial-21/RESULTS.md#why-a-polynomial-bound-must-control-the-number-of-types) each resulting type contributes at least $81e^{-4}/(6400X^2)$ to the original $Z_X$. No visibility cutoff stronger than this is asserted.

## What is missing

Trial 16 already obtains exponential prime counts from a third-color seed. The extra information here is the growth for a single fixed group, even on genus-one primes. In particular a bound $o(\sqrt X)$ along a subsequence for each fixed group on this slice would exclude any nontrivial $J_3=1$ knot, including any nontrivial knot meeting the joint quantum test of [Trial 23](../jones-trial-23/joint.md). No such upper bound is proved here. Even the exponential type lower bound $2^{X/4-o(X)}$ of Trial 16 is compatible numerically with the $o(9.855^X)$ upper bound of [Trial 21](../jones-trial-21/RESULTS.md). A general ordinary unit need not be known to have trivial third color or to satisfy the joint test. Neither detection nor prime finiteness follows.
