# Exact genus for a conditional satellite construction

This is a consequence of the proper-pattern case of [the disk test](topology.md) at the same baseline. Let $Q_0$ be any fixed pattern of wrapping $r>1$ and absolute winding one carrying every nontrivial ordinary Jones unit to a unit. Assume at least one nontrivial unit exists. Both hypotheses follow if a fixed proper pattern has annular bracket a signed framing monomial times the core, by [Trial 16, §3](../../Detection_6/jones-trial-16/satellite.md). Write $d$ for the gcd of positive genera of all units. Then at every sufficiently large $G$ divisible by $d$ there are at least $\exp(cG)$ distinct prime units of genus exactly $G$ and minimum crossing number at most
$$
 C G (r^2)^{\log^* G}
$$
for constants $c,C>0$. Here the iterated logarithm counts natural logs to reach at most one. Other positive genera cannot occur. The conclusion is conditional, with no known proper pattern meeting the hypotheses from one ordinary unit alone.

By Trial 16, §§1–2, removing local factors yields a pattern $Q$ of the same wrapping and winding taking nontrivial units to prime units, with at most $D$ oriented companions per unoriented output. A diagram of the input of cost $b$ and writhe $w$ gives cost $a+r^2(b+|w|)$ as an upper bound. The genus formula for a fixed pattern of absolute winding one from [Moment 08](../jones-moment-08/top-review.md#genus-and-twist-range) gives $g(Q(H))=g(H)+s$ for $H\ne U$. The norm additivity proof there uses only winding one and wrapping greater than one for this formula. Thus $s$ is a nonnegative multiple of $d$. Write $u=s/d$ and measure genus in units of $d$.

Choose finitely many prime units whose scaled genera have gcd one, including two distinct types even up to mirror and reversal. This is possible by prime decomposition, the finite gcd property and Trial 16, §2. Every large scaled genus $j$ has a connected sum of these types with a diagram of cost $O(j)$, by the numerical semigroup property. In fact there are $\gg j$ distinct such companions. If two distinct types have scaled genera $b_1,b_2$, take $\lfloor j/(2b_1b_2)\rfloor$ blocks of genus $b_1 b_2$, each made entirely of one type, and fill the remaining genus in a fixed way. Vary the number of first-type blocks. Applying $Q$ to genus $n-u$ thus gives $\gg n$ prime outputs at every large scaled genus $n$, of cost $O(n)$ even identifying mirrors and reversals. The latter identification costs at most a factor two on the output.

For $t$ sufficiently large, suppose we have $P(t)$ such prime types at scaled genus $t$ with diagram costs at most $B(t)$. Set
$$
 k=\lfloor(n-u)/t\rfloor-1.
$$
When $k\ge1$, combine a multiset of $k$ types with a fixed sum as above of scaled genus $n-u-kt\in[t,2t)$. Choose mirrors of the diagrams successively to keep absolute writhe bounded by the largest individual diagram cost, including the correction diagram. Different multisets remain distinct by prime decomposition even after forgetting mirror and reversal on each factor. Applying $Q$ gives
$$
 P(n)\ge (2D)^{-1}\binom{P(t)+k-1}{k},\qquad
 B(n)\le a+r^2\big((k+1) B(t)+O(t)\big).
$$
The inequalities refer to constructed lists and their cost budgets.

For a preliminary bound at unrestricted cost take instead a fixed large $k$ and $t=\lfloor (n-u)/(k+1)\rfloor$. The correction now lies in $[t,t+k]$, so the same argument applies. With $L=\log P$, the inequality $L(n)\ge k L(t)-\log(2Dk!)$ implies $L(n)\gg n^{3/4}$. Indeed subtract $\log(2Dk!)/(k-1)$ from $L$, start with positive values on a sufficiently large finite interval using the linear count, and iterate with $n\le 2(k+1)t$ and $k>[2(k+1)]^{3/4}$. All lists used at finite indices have finite costs.

Now start with these preliminary lists on a sufficiently large finite base interval and recurse for larger $n$ with $t=\lceil(\log n)^2\rceil$ and the displayed variable $k$. The same lower bound $L(n)\ge c_0 n^{3/4}$ propagates by induction since $k\sim n/t$ and $\log k=o(t^{3/4})$. The binomial coefficient is at least $(P(t)/k)^k$, so
$$
 \frac{L(n)}n\ge\frac{L(t)}t(1-O((\log n)^{-1/2})),\qquad
 \frac{B(n)}n\le r^2\frac{B(t)}t(1+O(t/n)).
$$
Here $B(t)\ge2dt$ by genus. Both products of error factors are bounded away from zero and infinity uniformly by taking the threshold large, since $t\le\sqrt n$ and the errors sum geometrically in reverse order. There are at most $\log^* n+O(1)$ steps as in Trial 16. Explicitly take $M_{i+1}=\exp M_i$ for a large $M_0$. An argument at most $M_{i+1}^3$ goes to one at most $9M_i^2+1\le M_i^3$. The terminal finite interval gives the asserted constants. Since $G=dn$, this proves the claim.
