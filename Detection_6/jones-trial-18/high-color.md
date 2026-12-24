# A fixed group at every constant times logarithmic precision

Assume an arbitrary real $D>0$. Consider **all** nontrivial prime classical knots $K$ with $\Delta_K=1$ and
```math
 V_K-1\in 2^{\lceil D\log_2(c(K)+2)\rceil}\mathbb Z[t^{\pm1}].
```
Their double-cover homomorphism counts into $A_5$ have **infinite multiplicative rank**, even after removing any prescribed finite set of rational primes. We prove the statement on this relaxation without assuming that any nontrivial unit exists. The construction does not certify an exact unit.

We use the [tangle transfer](strategy.md), [geometry](higher.md) and [rank argument](precision.md) in this trial. The frozen source is [ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76c90e6d98f90120aca6980a79e43abd7a).

## 1. The paired colors

Use $d\ge3$ blocks of the [geometric construction](higher.md). With levels read from top to bottom, cap $a_i,b_i$ above and $b_i,c_i$ below and close the remaining $c$ and $a$ endpoints in one cycle. Move each $a_i$ under all earlier pairs by a stable shuffle. Apply a zero-framed two-parallel of a pure Brunnian braid $C$ on the $(b_i,c_i)$ pairs, then undo the shuffle. Finally insert the vertical version of $M=B^n$ on each $(a_i,b_i)$ just before the lower caps. Use positive braid crossings whose Wirtinger action on downward labels is
```math
                 (p,q)\longmapsto (pqp^{-1},p).
```
All labels are involutions $L(u)=(u,u^{-1})s$ in $A_5^2\rtimes\langle s\rangle$, where $s$ swaps coordinates. The label $L(1)$ is the distinguished meridian.

The product of the two labels of a pair is an element of $A_5^2$. When one pair crosses over another, the underpair has each label conjugated by that product and the overpair is unchanged. In particular the pair products follow the same Wirtinger action as single labels. Conjugation by $(p,q)$ carries $L(u)$ to $L(pu q^{-1})$. For the input pairs $(h_i,1)$ of colors, the products are
```math
                  H_i=(h_i,h_i^{-1}).
```
Consider translating both colors of such a pair by the same power $h_i^v$. This keeps the product $H_i$ unchanged. Under any cabled braid these changes simply travel to the outgoing pairs by the same conjugations as before. More precisely, a left multiplication by $H_{i,1}^v$ on both colors, where $H_{i,1}$ is the first coordinate of the pair product, becomes multiplication by the corresponding power of the new first coordinate. This follows from $pu q^{-1}$ and the conjugation rule. The statement also holds for inverse crossings. Consequently shifts add under products of pure braids stabilizing the tuple, and conjugating such a braid by a tuple stabilizer permutes the positions of its shifts.

## 2. A Brunnian braid realizing simultaneous nontrivial shifts

Use permutation composition from right to left, with one-line notation on $0,\ldots,4$, and set
```math
      x=12340,\qquad y=24103,\qquad J=04321.
```
Both $x,y$ have order five and conjugation by $J$ inverts both. Direct multiplication gives $xy=30214$ of order three, $(xy)x(xy)^{-1}=y$, and $\sigma^3$ fixes the ordered pair $(x,y)$ under the displayed action, exchanging the two strands. Take all $h_i=x$ except $h_d=y$. It suffices to track the first coordinates of the pair products, since the second coordinates are their conjugates by $J$.

On $a$ positions, $a\ge2$, let $P_2=\sigma_1^2$. To construct $P_a$ for $a>2$ write $R$ for $P_{a-1}$ on positions $2,\ldots,a$ and use the word
```math
                P_a=\sigma_1^{-2}\ R\ \sigma_1^2\ R^{-1}.
```
This pure braid dies upon deletion of any strand, by induction on the commutator. On $(x,\ldots,x,y)$ it sends the first entry to $y$. Indeed the initial inverse square fixes two equal entries, $R$ sends the second to $y$, the square changes the first to $y$, and $R^{-1}$ misses that entry.

On $d$ strands put $U=\sigma_1^{12}$, $P=P_{d-1}$ on the suffix, and $C_0=UPU^{-1}P^{-1}$. Again deletion of any strand kills this word. For two pair products $H,K$, the cabled full twist conjugates the labels of the first pair by $(HK)H^{-1}$ and those of the second by $(HK)K^{-1}$. This follows by following each undercrossing through the two exchanges. Its $j$th power uses $(HK)^jH^{-j}$ and $(HK)^jK^{-j}$, since $HK$ stays fixed while both products are conjugated by $HK$ at each full twist.

When $H=K=(x,x^{-1})$, $U$ fixes the product tuple and shifts both pairs by $12\bmod 5$ since the conjugator is $H^6$. After $P$ the first two entries have first coordinates $x,y$, so their product has order three. There $U^{-1}$ also fixes the product tuple and conjugates by the sixth powers of the individual products. This again gives shift $12\bmod 5$ on each. The inverse suffix undoes the original suffix motion and transports these shifts back without changing their exponents. Thus $C_0$ stabilizes the tuple and shifts exactly the first two pairs by $24\equiv4\bmod5$.

The stabilizer contains $\sigma_i$ for $i<d-1$ and $\sigma_{d-1}^3$, and its permutations therefore give the full symmetric group. Conjugations by these braids preserve the property of becoming trivial on deleting any strand, since deletion follows the permuted strand through the conjugating word. Take a product of conjugates of $C_0$, one for each adjacent pair on the cycle of $d$ positions, assigning its two shifts to that pair. The resulting pure Brunnian $C$ acts by shift $8\equiv3\bmod5$ on **every** pair. The output colors are $(h_i^4,h_i^3)$.

## 3. Closing the colors

Give the top triples colors $(h_i,h_i,1)$. The shuffle leaves the $(b_i,c_i)$ colors unchanged, and the inverse shuffle restores each $a_i$ since the product of each pair is restored. The vertical $M$ now has inputs $(h_i,h_i^4)$. The ratio $l=h_i^3$ has order five. By [the transfer table](strategy.md), the outputs can be $(1,h_i^3)$, requiring the common shift $h_i^{-1}$, a power of $l$. For a quarter-turn of the tangle the two inputs may be reversed. This merely inverts the ratio and the multiplicities are invariant under inversion.

In detail define $c_j(n)=[z^j]Q(z)^n$ modulo $z^5-1$, for
```math
 Q(z)=(41+5z)(41+5z^{-1}).
```
The chosen shift is $l^3$ and gives $c_3(n)=c_2(n)$ choices in each block. This number is positive for $n\ge2$. These outputs respect the bottom caps and give identity colors on every external closing arc. Fix the first such meridian. There are at least $c_2(n)^d$ colorings, including nonconstant ones, hence nontrivial maps on the double cover. In particular this is the nontriviality input needed in the topological proof. Moreover $c_2(n)\sim2116^n/5$ by Fourier inversion.

## 4. Rank and precision

For fixed $d,C$ the **whole** homomorphism count $a_n$ is a fixed finite sum of products of entries of the $M$ transfer. Indeed sum over the finitely many possible colorings of the fixed exterior with boundary colors given. For ratio orders $1,2,3$ the possible nonzero entries are $1,37^{2n},55^{2n}$, respectively. For order five use the $c_j(n)$, which are real linear combinations of $2116^n,\alpha^n,\beta^n$ with the positive algebraic bases of [the precision note](precision.md). Collecting equal bases and discarding zero coefficients, we obtain
```math
                         a_n=\sum_{\nu=1}^s b_\nu t_\nu^n
```
with distinct positive real algebraic $t_\nu$ and nonzero real algebraic $b_\nu$. The coefficient at base one comes only from assignments with the order-one row at every site, since all other bases exceed one. Each such row has a unique extension and is straight on the boundary colors. These assignments therefore give the based count on the straight-site unknot, restricted to equal colors at each input pair. Exactly the constant coloring remains. Hence the coefficient at base one is one. Growth of $c_2(n)^d$ proves there is a second base.

If an infinite subsequence had finite rank after stripping finitely many primes, the original counts on it would be in a finitely generated subgroup of the positive rationals. Indeed finite rank gives finite prime support by taking a rational basis of valuation vectors and restoring the stripped primes. Divide the last display by $a_n$. As in [the precision note](precision.md) these are distinct solutions to a fixed linear equation in a finite-rank multiplicative group. Distinctness follows from the ratio of two coordinates and distinct positive bases. Each nonempty subsum vanishes only finitely often by dominance of its largest base. The [finite-rank equation theorem](https://arxiv.org/pdf/math/0409604#page=2) gives a contradiction.

Finally take $n=2^k$ and any fixed integer $d>\max(2,D)$. In the bracket expansion subtract the straight pair at every site. Every proper replacement subset has normalized value one by cap deletion. Inclusion-exclusion therefore leaves only the term with all $d$ differences in $V-1$. Each difference is divisible by $2^{k+1}$ by [the skein calculation](skein.md), so the whole polynomial difference is divisible by $2^{d(k+1)}$. The diagram has at most $20d\,2^k+O_d(1)$ crossings, so this is at least the required precision for large $k$. All examples in this sequence have trivial Alexander polynomial and are prime by [the geometry proof](higher.md). The rank conclusion applies to the tail.

This is a countertest for a relaxation. The group count witnesses nontrivial knots, which does not by itself decide whether their Jones polynomials equal one.
