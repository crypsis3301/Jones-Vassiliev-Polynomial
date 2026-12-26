# Independent check of the mixed cycles

[Round 29](target.md) starts from sibling revision 86ed3865ded031693776f7a9decb3c9e98f73b95 and the prototype through Note 28. The global question is whether $V_K=1$ forces every oriented classical knot $K$ to be the unknot. This review verifies a construction of nonzero approximations. It does not exclude any new exception under the comparison in Note 14.

I used [Paper IX](../jones-moment-27/simultaneous-tests.tex), the proposed three words and the conventions in [blocks.py](blocks.py) and [JVP_check.py](../../01-applications/JVP_check.py). The verification uses an independent two-dimensional tensor contraction and a separate degree-two test. **The proposed condition $2(k-1)>17a+48b+233c$ can be dropped for $k\ge2$.** The same exact content holds for every pair of different binary outputs. I give a finite-type argument for these pairs too.

## Statement

Use $k\ge2$ ordinary blocks $T_{n_i}$ of IX with $n_i\ge1$ and $a,b,c\ge0$ extra blocks of types $2,3,5$ in any order. Use one seam insertion $S$ of through matching and no closed components whose cap closure is the oriented target $K$. Set
$$
 M=2^a3^b5^c,\quad D=k+a+2b+4c,\quad E=\#\{i:2\mid n_i\}.
$$
Then $V_J-V_K$ has content $M$ and orders exactly $D,E$ at $1,-1$ respectively. The knots agree on all finite type invariants of degree less than $D$, with arbitrary abelian group coefficients. This agreement holds after every common preferred satellite. An ordinary integer Jones coefficient in the expansion at one separates them in degree $D$.

Fixing the other slots in $S$ and changing one binary slot of IX among all words of a fixed length gives a second conclusion. For two unequal words let $\ell$ be the number of identical outer letters before the first split. Their difference has content $M$ and orders exactly $D+\ell+2,E+1$ at $1,-1$. The two knots, also after every common preferred satellite, agree on finite type invariants of degree less than $D+\ell+2$. The ordinary knots separate in exactly this degree. There is no assertion of exact separation for every pattern, since a pattern in a ball is constant.

## Words, framing and the travelling cup

Read the letters in drawing order from bottom to top. Write $a_0,b_0,c_0$ for the words named $a,b,c$ in the two scripts above. Use
$$
 F=(1,-3),\qquad g_2=a_0,\quad g_3=b_0,\quad g_5=c_0\overline{c_0},
 \qquad w_p=g_p Fg_p^{-1}F^{-1}.
$$
The bar changes every letter's sign while preserving order. Each $g_p$ and $w_p$ is pure. The new block adds a cup on the left, draws $w_p$ on positions 1 through 4, then caps 4 and 5. The same strand pairings as $T_0$ give the same one-component cycle. Each word has zero exponent sum. On the four strands the directions alternate. The signed crossing counts by labels for $w_2$ are $+8$ on $13$, $-8$ on $24$ and zero otherwise. For $w_3,w_5$ all counts vanish. Hence the oriented writhe too is zero. The extra blocks need no correcting curls.

With an entering cup at 12 we have the two cups $(12)(34)$ below the braid. They form a rational tangle. In the double cover of the sphere branched at the four marked points, the arcs 12 and 34 lift to disjoint parallel essential circles on the torus. Indeed cutting along both arcs gives an annulus whose two copies glue to the torus. The two positive half twists lift to twists of the same sign along those circles, so their slope actions agree. Thus the slope action factors through the fold $\sigma_1,\sigma_3\mapsto\sigma_1$, $\sigma_2\mapsto\sigma_2$ into $B_3$. The fold kills $F$ and each $w_p$. This equality of actions on slopes suffices even though the two half twists permute different punctures. Rational tangle classification, as used in IX, gives isotopy rel ends back to the two cups. Purity keeps their orientations. The cap at 45 straightens the remaining detour, leaving the cup at 12 and a free strand at 3.

Every nonempty erasure of braid boxes now recovers $K$ by the same travelling cup proof as in IX. The cup transports the local long knot arising when it passes through $S$. A cup-cap filling instead of $S$ gives the two-component unlink. These are statements about actual tangles.

## Exact tensor calculation

Run
~~~sh
python3 -IB jones-moment-29/transfer-review.py
~~~
from the Detection_10 directory. The [script](transfer-review.py) contains the words explicitly. Put $x=A^{-2}$ so $t=x^2$. Use two symbols $0,1$ and the cup and cap
$$
 C=|01\rangle-x|10\rangle,\qquad H=\langle10|-x^{-1}\langle01|.
$$
The two zigzags are identities and $HC=-x-x^{-1}$. Thus $e=CH$ realizes the Temperley–Lieb operation. After removing the scalar $A^{\pm1}$ a letter acts by $I+x^{\pm1}e$. In the positive case $|01\rangle\mapsto x|10\rangle$, $|10\rangle\mapsto x|01\rangle+(1-x^2)|10\rangle$, with $00,11$ fixed. For the negative case interchange 01 and 10 and invert $x$. The removed scalars multiply to one, and no writhe scalar remains.

The coefficient of $000$ in the image of $000$ is the three-through coefficient $\mu_p$ because a bottom cap kills this input. For the two states of IX take
$$
 v_1=|010\rangle-x|100\rangle,\qquad v_2=|001\rangle-x|010\rangle.
$$
The script checks $v_1$ is fixed. The coefficient of $001$ in the image of $v_2$ is $\lambda_p$, the second diagonal entry. Both are supported in even powers of $x$ and hence integral Laurent polynomials in $t$. The following data are for the **undivided** polynomials. Each has content exactly $p$.

| $p$ | length | supports of $\lambda,\mu$ by extreme degrees | first Taylor terms at one, $h=t-1$ | $\mu(-1)$ |
|---|---:|---|---|---:|
| 2 | 52 | $[-10,8],[-9,8]$ | $-8h,4h$ | $408$ |
| 3 | 92 | $[-25,24],[-24,24]$ | $-24h^2,12h^2$ | $-3249072$ |
| 5 | 1396 | $[-118,116],[-117,116]$ | $960h^4,-480h^4$ | $5471849419075845275546419200000000$ |

In all three cases $\lambda_p(-1)=\mu_p(-1)^2$. The calculation uses only additions and shifts of integer arrays, then integer binomial coefficients.

## Content and both Taylor orders

Write $\Lambda=\lambda_2^a\lambda_3^b\lambda_5^c$ and $\mathcal M=\mu_2^a\mu_3^b\mu_5^c$. The trace identity of IX gives
$$
 V_J-V_K=a_S\prod_i p_{n_i}\bigl((-u)^k\Lambda+u\mathcal M\bigr),\qquad
 p_n=t(t-1)\sum_{j=0}^{n-1} t^{3j},\quad u=t+t^{-1}.
$$
The through coefficient $a_S$ is integral Laurent with $a_S(1)=1$ and $a_S(-1)=V_K(-1)$ odd, by IX applied to $S$ alone and an ordinary cycle. At one the coefficient of $(t-1)^D$ is
$$
  \Big(\prod_i n_i\Big)4^a 12^b(-480)^c
          \bigl((-2)^{k+a+b+c}+2\bigr)\ne0 .
$$
At minus one the parenthesis equals $2\mathcal M(-1)(2^{k-1}\mathcal M(-1)-1)\ne0$. The even twists have simple zeros there, and the odd ones have value 2.

For content divide each $\lambda_p,\mu_p$ by $p$. The least coefficients of the resulting pairs are $L_p,-L_p$ with $L_2=2^5,L_3=-3^3,L_5=2^3 5^{15}$. Hence their least degrees modulo a prime $q$ stay as in the support table except possibly at divisors of $L_p$. Here are all exceptions, verified by the script.

| $p$ | $q$ | least degrees for $\lambda_p/p,\mu_p/p$ modulo $q$ |
|---|---|---|
| 2 | 2 | $-3,-3$ |
| 3 | 3 | $-9,-9$ |
| 5 | 2 | $-116,-112$ |
| 5 | 5 | $-15,-14$ |

For every $p,q$ the first least degree is at most the second. Thus modulo any $q$ the term $(-u)^k\Lambda/M$ starts strictly below $u\mathcal M/M$ since $k\ge2$. Neither $a_S$ nor any $p_n$ vanishes modulo any prime. This proves the exact content with no further inequality.

## The finite-type filtration

Use the lower central series $\gamma_j$ of the pure braid group. Pairwise linking numbers give its abelianization. For a direct proof, a loop in the ordered configuration space bounds a disk in the ambient complex vector space. Make the disk transverse to the collision hyperplanes, avoiding higher collisions. This gives generation of the abelianization by meridians, one per label pair, with linking vectors the coordinate basis. The pair counts of $b_0,c_0$ vanish, so both lie in $\gamma_2 P_4$.

In $\gamma_2/\gamma_3$, brackets are bilinear in these meridians. Disjoint pairs commute here by realizing them with disjoint supporting arcs, since only their abelianized classes matter. For a triple, the sum of its three meridians is the class of a full twist supported on that triple. It commutes with each meridian realized inside the same disk. Thus the three pairwise brackets on the triple agree up to sign, giving at most one generator per triple.

Delete the fourth label outside each triple. The same $R$ operators on $100,010,001$ specialize to permutations at $x=1$. Pure braids act as the identity there, so degree two on $\gamma_2$ is additive and kills $\gamma_3$ by the commutator identity. The $001$ coefficient for input $100$ in the bracket of adjacent squares has second Taylor coefficient 4 in $x-1$ by direct multiplication. Hence this functional detects the chosen generator of its triple. It kills the other generators because deletion removes a meridian of their bracket. The script checks that all four deletions of $c_0$ act as identity through degree two. Therefore $c_0\in\gamma_3 P_4$. Mirroring negates the generators of the abelianization, hence negates every triple bracket. This puts $c_0\overline{c_0}$ in $\gamma_4 P_4$. Conjugation by $F$ preserves these subgroups, so $w_2,w_3,w_5$ belong to levels $1,2,4$ respectively.

If $I$ is the augmentation ideal in the integral pure braid group ring then $g-1\in I^r$ for $g\in\gamma_r$, by expanding commutators. An element of $I$ is a sum of single crossing differences with pure matching, by switching a pure braid to the identity. Indeed imposing $\sigma_i^2=1$ gives the symmetric group. Hence $I^r$ produces sums of $r$-fold crossing differences. The alternating sum over all box erasures is $J-K$ in the free abelian group of oriented knots. Each ordinary twist contributes at least one difference and each new box contributes its indicated depth. All terms stay knots under the indicated switches. Thus $J-K$ has filtration at least $D$.

Preferred satellites preserve this filtration directly. At each distinguished crossing of a singular diagram, draw a correcting curl of opposite sign on an adjacent arc in each resolution, and correct the fixed writhe once elsewhere. Cable these zero-framed diagrams with the cut pattern in a fixed interval away from the boxes. Within each box the two resolutions now have cabled drawings of the same projection related by finitely many crossing switches. Telescope separately in each box. This retains one switch per box regardless of the pattern's winding or width. Width zero is constant. The Jones coefficient of $(t-1)^r$ is type at most $r$ by the skein relation, since each crossing difference supplies a factor of $t-1$ in formal series over the rationals for links. On knots the coefficients are integral. The computed nonzero coefficient supplies sharpness before cabling.

## Pairwise separation in the binary family

Now write $y=t^{-1}$, $m_0=(1-y)(1+y^2)$, $H_0=1-y+y^3$, $m_1=m_0H_0$ as in IX. Under an outer letter $i$ the through coefficient changes by $A\mapsto1-m_0+m_i A$. All binary coefficients have value one at $1,-1$, derivative zero at $1$, and derivative divisible by 8 at $-1$. This follows by induction using $m_i(-1)=4$, $H_0'(-1)=2$.

Each common outer letter factors out its primitive slope $m_i$ from the difference. At the first split the difference up to sign is $m_0(A-H_0 B)$ for two inner coefficients. The last factor has derivative $-2$ at one and derivative congruent to $-2$ modulo 8 at minus one, so both zeros are simple. Modulo two both $A,B$ are 1 modulo $(y-1)^3$ by the recurrence, whereas $H_0-1$ has order two. Thus $A-H_0B$ is primitive. Each slope has a simple zero at one and is nonzero at minus one. The other fixed slots contribute primitive through coefficients nonzero at both points. Subtracting the two cycle identities proves all the stated pairwise content and Taylor assertions.

For finite type use the crossing-difference filtration of unframed two-string tangles with through matching. Each binary tangle has linking number zero. In the formula for $F_i$ of IX the left strand is label 1 through both pure twists, and every crossing involving it is a twist crossing. In each twist the two legs meeting it belong to the other strand and have opposite directions. Their linking contributions cancel. The inner tangle lies on the other strand alone.

The difference of any two such tangles has filtration at least two. Indeed one can pass between them by crossing switches and isotopy. Modulo two-fold differences a one-crossing difference depends only on which strands meet there. To see this, fix a small ball at the double point in standard oriented position. Outside the ball, arcs with the same ends can be homotoped rel ends into each other by crossing switches, since the complement of the open ball in the tangle ball is simply connected. Each additional switch changes the difference by a two-fold difference. A self crossing gives zero by choosing a kink. The signed sum for mixed crossings is the change in linking number, zero here.

A common outer letter $F_i$ raises the depth of such a difference by at least one. Switch the two pure boxes $Y$ and $D^i$ of IX to identities outside the inner tangle. Each telescoping term adds one disjoint switch to the inner difference. With both boxes erased, the remaining single $\sigma_3$ and the joins at 23 give the straight pair with the inner cap knot tied locally on the second strand and one removable kink. Both inner cap knots are unknots, so the remaining difference vanishes. Iteration gives filtration at least $\ell+2$. Subtract the two alternating erasure sums of the full cycle. The two seam choices have the same cap knot, so this is the difference of the desired outputs. The disjoint boxes give additive depths $D+\ell+2$, and the preceding satellite and Jones arguments complete the pairwise statement.

## Preservation of Theorem 2 of Paper IX

All original conclusions survive uniformly for arbitrary $K$. For example choose the integer binary length $m$ of IX and allow any $a+b+c\le m$ by increasing its budget constant $B(\eta)$ to reserve $1396m$ additional crossings. Keep the original lists of ordinary blocks, the optional adaptive list if wanted, and the same large fixed slot $W_n$. The budget still gives $m$ proportional to $R$ uniformly in $K$. The exact cost of the new blocks is $52a+92b+1396c$.

* The outside ball has an unlink filling. Its identity filling has nonconstant polynomial by the difference formula at $S=I$. Thus the prime gluing proof of IX applies without change, including when the target itself is composite or the unknot.
* For each group or root test only the chosen ordinary twist box needs erasure. Its correcting curls and the fixed part of the framing work exactly as in IX. The additional blocks have zero writhe and can be kept until the topological erasure. The even twists ensure the determinant comparison, hence the satellite test at minus one. The integral divisibilities used for finite rings are unchanged.
* The outputs have the form $V_K+P A_w$ with common nonzero $P$ including $W_n$. The distinct binary differences and the same degree bound $\deg A_w\le6m$ give the identical span discard argument. At most $6m+2$ outputs are discarded. All retained pairwise conclusions persist.

This verification relies on the prime gluing, test and budget results of IX for their original hypotheses. No satellite coefficientwise congruence modulo $M$ follows from the ordinary trace argument alone. This review establishes no finiteness or detection result for actual Jones-trivial knots.
