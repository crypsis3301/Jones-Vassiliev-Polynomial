# Independent check of the doubled braid and fixed-group rank

I checked the construction for the [ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76c90e6d98f90120aca6980a79e43abd7a) prime Jones-unit problem. I received the proposed braid recursion, reconstructed its action from the crossing rule and then compared with [high-color.md](high-color.md). I use the transfer table in [strategy.md](strategy.md), the based coloring interpretation there and the geometry and divisibility lemma in [higher.md](higher.md). The fixed-group obstruction holds. It concerns congruences and leaves exact finiteness open.

## Checking the action

Read words in diagram order. For a pair of labels $L(u),L(v)$ write $H=(uv^{-1},u^{-1}v)$ for its product. The four positive crossings exchanging two blocks conjugate both underlabels by the overproduct. In particular at a full twist the two conjugators are $HKH^{-1}$ and $H$ for initial products $H,K$. Both products change by conjugation by $Z=HK$. The conjugator for the first pair at step $r+1$ is therefore $Z^{r+1}H^{-1}Z^{-r}$. Multiplying successively gives $Z^j H^{-j}$ for $j$ full twists, including negative $j$ by reversal. The second pair has $Z^jK^{-j}$.

Multiplying both colors on the left by the same power of the first coordinate of $H$ leaves $H$ unchanged. Under any conjugator $(p,q)$ the colors transform as $u\mapsto puq^{-1}$, so this change follows the block with exponent intact. In particular, conjugating the action of a pure tuple stabilizer by a tuple stabilizer simply permutes its list of shifts. A conjugating braid's own shifts cancel on the return.

For $X=(x,x^{-1}),Y=(y,y^{-1})$ I verified $XY=(30214,21430)$ has order three. On the first components the three successive positive crossings on $x,y$ give
```math
 (43021,x),\qquad(y,43021),\qquad(x,y).
```
On the second components the same formulas apply with $x,y$ replaced by their inverses and $43021$ replaced by $14302$. Thus the recursion for the suffix braid $P$ moves $Y$ to the first entry of the suffix. The initial inverse square fixes equal entries and the final suffix inverse misses that first entry.

For $U=\sigma_1^{12}$ on $X,X$, the two conjugators are $X^6$. After $P$ the products at positions one and two are $X,Y$, so $U^{-1}$ uses $X^6,Y^6$ there since $(XY)^6=1$. On any block $(u,v)$ with product $(h,h^{-1})$ the equations $uv^{-1}=h$ and $u^{-1}v=h^{-1}$ imply both colors commute with $h$. Hence the sixth power shifts both colors by $h^{12}$. Transport through the pure suffix inverse now gives $C_0=UPU^{-1}P^{-1}$ with shifts $24,24,0,\ldots,0$ modulo five. The same words are Brunnian because deletion kills one argument of each defining commutator.

Explicitly let $\tau=\sigma_1\cdots\sigma_{d-2}\sigma_{d-1}^3$. The braid $(C_0\tau)^d\tau^{-d}$ is a product of conjugates by successive powers of $\tau$. The permutation is cyclic on positions for $\tau$, so every position receives two shifts of $24$, giving $3$ modulo five. Conjugation preserves pure Brunnian braids since the deleted strand follows its permutation. I separately tested $3\le d\le10$ with the unbalanced recursion by replacing each positive letter $i$ by $(2i,2i-1,2i+1,2i)$ and each inverse by the inverse word. Applying the individual crossing rule $(u,v)\mapsto(uv^{-1}u,u)$ gave the asserted output $(h_i^4,h_i^3)$ throughout.

The shuffle and its inverse restore the singles, including the return strands $e_i$ of [higher.md](higher.md), because their updates depend only on the unchanged products. On the site inputs $(h,h^4)$ a positive full twist acts on the exponents as $(1,4)\mapsto(3,1)\mapsto(0,3)$ modulo five. This gives the rational filling required for primeness independently of the tangle replacements. For the latter the shift $h^{-1}=(h^3)^3$ gives $c_3(n)=c_2(n)$ choices, where $c_j(n)$ is the coefficient of $z^j$ in $Q^n$ reduced modulo $z^5-1$. This remains true when a rotation swaps the two inputs and outputs. The outside meridian has color one and each site has independent internal choices.

## Rank with equal or unequal sites

For equal sites the coefficient of base one in the finite exponential expansion is exactly one. Only order-one rows at every site can supply it, since every base in the other rows exceeds one. Those rows have a unique extension and give straight-site colorings of the unknot, with the constant based coloring admissible. Growth from $c_2(n)^d$ ensures a second base. This suffices without any assertion about partial replacements by $M$. The argument of [precision.md](precision.md) applies on every infinite subsequence.

I also checked the coordinator's stronger variant. Put $m=2^{\lfloor 2\log_2 d\rfloor}$ and use $m$ at the first $d-1$ sites and $mj$ at the last, for $1\le j\le d$. For fixed $d$ the first sites are fixed in the coloring sum. Only the last site varies. Consequently
```math
 a_j=\sum_{i=1}^s b_i t_i^j,\qquad
 t_i\in\{1,37^{2m},55^{2m},2116^m,\alpha^m,\beta^m\},\qquad 2\le s\le6
```
after collecting and deleting zero coefficients. Here $\alpha,\beta$ are the other two Fourier values from [precision.md](precision.md). The base-one coefficient is positive because the constant coloring contributes and all other contributions to this coefficient are counts from order-one rows at the last site. Growth follows by extending the formula to all $j\ge1$ and using $a_j\ge c_2(m)^{d-1}c_2(mj)$. Thus the second base exists even if the coefficients depend on $d$.

Let $r$ be the rank on these $d$ indices after stripping a finite set $S$. The vectors $(t_i^j/a_j)_{i=1}^s$ lie in the group of rank at most $r+|S|+1$ generated by the base vector and the diagonal count group. Ratios recover $j$. Each nonempty subsum of $q$ terms vanishes at most $q-1$ times by Rolle's theorem for distinct real exponents. Summing these bounds gives at most $129$ exceptional indices for six terms. [Evertse, Schlickewei and Schmidt, Theorem 1.1](https://arxiv.org/pdf/math/0409604#page=2) gives the uniform bound
```math
 d\le129+\exp\bigl(36^{18}(r+|S|+2)\bigr).
```
Hence the ranks are unbounded across these batches. The uniformity in coefficients and bases is essential.

To obtain the crossing bound, split the $a-1$ edges of $P_a$ as evenly as possible into two consecutive intervals sharing one endpoint vertex. With the recursively constructed braids $L,R$ on their vertex sets use $L^{-1}RLR^{-1}$, retaining $P_2$. Deletion kills $L$ or $R$. The initial block fixes homogeneous entries, the right block brings $Y$ to the shared vertex and the left block then brings it to position one. The last block misses that position. With $q=a-1$ edges the length is at most $2\cdot4^{\lceil\log_2 q\rceil}$ by induction, hence $O(a^2)$. The displayed cyclic product costs $O(d^3)$, even after cabling. Shuffles cost $O(d^2)$ and the inserts cost $20m(d-1+j)=O(d^3)$. Every site retains coefficientwise precision $\lfloor 2\log_2 d\rfloor+1$ by taking further horizontal powers. The multilinear product in [higher.md](higher.md) therefore gives precision at least $d(\lfloor2\log_2 d\rfloor+1)$, which dominates a fixed positive multiple of $c^{1/3}\log_2(c+2)$ uniformly in the batch. This proves the stronger relaxation with the cited geometric inputs.
