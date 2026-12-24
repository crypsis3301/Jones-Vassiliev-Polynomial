# Span three and the linear Floer differential

**Conditional result.** At the dcdfcce1 baseline, let $K\subset S^3$ be a nontrivial classical knot with $V_K=1$ and half-quantum span three in reduced mod-two Khovanov homology. Assume the same graded marked comparison as in [Trial 13](../jones-trial-13/levels-review.md), including the connecting map modulo $W^2$. On $\widehat{HFK}(K;\mathbb F_2)$, the coefficient of $W$ in the reduced equal-variable knot differential must have positive rank in **at least three distinct levels** $d=M-a$, with $a$ the Alexander grading. Write $R$ for total hat rank. Then

* $R\equiv 1\bmod 8$ and $R\ge17$ when the unpaired dimension has even Alexander parity.
* $R\equiv -1\bmod 8$ and $R\ge15$ when it has odd Alexander parity.

These conclusions apply with no bound on rank or diagonal span. The distinction from the [previous two-level result](../jones-trial-13/levels-review.md) concerns an isolated extra generator, which could make the number of occupied levels strictly larger than the number supporting the connecting map.

**Limitation.** The explicit two-variable complexes below pass the tests considered here at every remaining diagonal span $w\ge4$, even with $\Delta=1$ and with arbitrarily large genus parameter at each fixed width. They provide formal data only. They neither realize knots nor settle ordinary Jones detection.

## At least three levels of positive rank

Use [the span-three reduction](../jones-trial-13/flow.md), [the comparison review](../jones-trial-13/width-review.md) and the [two-variable conventions and moment identity](../../Detection_1/JVP_rank_nine.tex). The $W$ coefficient runs from one Alexander parity to the other throughout, called source and target. Its rank $x_d$ at each level accounts for $x_d$ dimensions in each parity there. There is precisely one additional dimension, at some level $s$ and parity $p\in\{0,1\}$. This counts dimensions only. A distinguished Alexander-homogeneous survivor of the linear map need not be chosen. A linear vertical arrow has the same direction since $U$ and $V$ terms from any fixed Alexander degree land in distinct grades.

The paired Maslov signs cancel at each level. Hence $\Delta(1)=1$ gives $s\equiv p\bmod 2$. The normalized symmetric Alexander polynomial satisfies $\Delta(-1)\equiv\Delta(1)\bmod 4$, since the nonzero odd powers come in opposite pairs with equal coefficients. Thus determinant one gives $\Delta(-1)=1$. Taking the signed sum by level and using conjugation in odd Alexander degrees yields
$$
\sum_d (-1)^d x_d=p,\qquad x_d\equiv p\,{\bf1}_{d=s}\pmod 2.
$$
In particular, when $p=0$ the two parity totals of the $x_d$ agree and are even. When $p=1$ the even-level total exceeds the odd-level total by one and is even. Since $R=1+2\sum_d x_d$, this proves both congruences.

Suppose at most two levels have $x_d>0$. By [the two-occupied-level proof](../jones-trial-13/levels-review.md), there must be exactly two such levels $u<v$ and the extra dimension must be isolated at a third level $s$. By conjugation it has $a=0$, so $p=0$. The displayed identities imply $x_u=x_v=X>0$ and opposite parities for $u,v$.

Set $D=v-u+1$, an even integer. Give source and target offsets $(0,1)$ at $u$ and $(D,D+1)$ at $v$. In the vertical complex at $(U,V)=(0,1)$, an entry $V^k$ changes $(a,d)$ by $(-k,k-1)$. Thus all entries between or within the paired levels preserve $a+L$, where $L$ denotes offset. For the isolated copy use a disjoint vertical matching along actual nonzero entries, leaving one unmatched generator. Such a matching follows by projecting the image to coordinates complementary to a maximal independent set of columns and taking a nonzero maximal minor there. The projection is injective because the span of the selected input coordinates meets the kernel trivially and $\partial^2=0$. Assign the isolated copy offset $L_*$ preserving $a+L$ on its unique matched edge, or any offset if unmatched. Its position relative to $u,v$ is unrestricted.

Each matched pair cancels in $P(t)=\sum(-1)^M t^{a+L}$, so $P(t)=t^b$ by $\Delta(1)=1$. In each level and parity the sum of $a$ vanishes by conjugation. Write $\sigma$ for the source sign at $u$, so the source sign at $v$ is $-\sigma$. The first derivative gives $b=L_*$. The second gives
$$
b(b-1)=\Delta''(1)+L_*(L_*-1)+2\sigma DX.
$$
The Jones unit condition gives $\Delta''(1)=0$. This contradicts $DX\ne0$. This extends the final case of [the width review](../jones-trial-13/width-review.md) to arbitrary separations.

Now if $p=0$, at least one parity total is at least four, since three positive counts are all even. Both totals are then at least four. If $p=1$, the smallest possible parity totals $(2,1)$ occupy at most two levels since each positive even-level count is at least two. Thus the totals are at least $(4,3)$. These give the claimed lower bounds.

## Formal controls with arbitrary diagonal span and genus parameter

Here and below $W$ is the coefficient variable. Write $w$ for the prescribed diagonal span, and choose $g\ge3$. We first give a block with bottom level $b$, then specify which blocks to use. Levels in both theories have the same labels. The half-quantum rows $A,B,C,D$ have $j=0,1,2,3$ respectively and $i=j-d$.

Take **two copies** of the following table per block, adding $b$ to every level shown.

| Row | Levels before translation |
|---|---|
| $A,D$ | $0,1,2,3$ each |
| $B$ | $2,3$ |
| $C$ | $0,1$ |

Each row in each copy has signed count zero. Use [Trial 13's table](../jones-trial-13/flow.md) with the following edges on each copy, also translating the levels by $b$.

* Constant minus edges are $A_1 C_0,A_2 C_1,B_2 D_1,B_3 D_2$. Linear edges are $A_0 D_0,A_3 D_3$.
* Bar–Natan edges are $A_0 D_2,A_1 D_3,A_2 B_2,A_3 B_3,C_0 D_0,C_1 D_1$.

These give disjoint arrows in each complex with the prescribed degrees. Every minus arrow raises $i$ by three. The Bar–Natan arrows raise $i$ by one with positive half-quantum increase, used as the power of the deformation variable. After constant cancellation the block needs two linear arrows at each of $b,b+3$, all from even to odd parity.

Set $c=4-g$ for $g$ even and $c=g-1$ for $g$ odd, so $c$ is even. Over $\mathbb F_2[U,V]$ use the following translated version of [the rectangle](../jones-trial-13/lift.md) and its conjugate, together constituting the Floer part of one block.

| Generator | $a$ | $d=M-a$ | Differential |
|---|---:|---:|---|
| $x$ | $c$ | $b$ | $U y+V^4 z$ |
| $y$ | $c+1$ | $b$ | $V^4 q$ |
| $z$ | $c-4$ | $b+3$ | $U q$ |
| $q$ | $c-3$ | $b+3$ | $0$ |

The conjugate negates $a$, keeps $d$, and interchanges $U,V$. On each arrow the changes are $\Delta a=u-v$ and $\Delta d=u+v-1$ for entry $U^uV^v$. Both compositions from $x$ to $q$ give $UV^4$ and cancel. Inverting either variable makes the rectangle contractible, so both axis specializations are acyclic. At $U=V=W$, replacing $y$ by $y+W^3z$ splits off the two required length-one pairs. The change of basis preserves level and Alexander parity with $W$ of degree $(-1,1\bmod2)$. Thus after removing the constant pairs on the cube side we have an actual graded equal-variable isomorphism with differential, including the connecting map. The two-variable complexes are free with no constant terms.

For $w=4$ take blocks at $b=0,1$. For $w>4$ take blocks at $0,1,w-4,w-3$, retaining repetitions. In either case add just one free origin $(a,M)=(0,0)$ and a single common unmatched Khovanov generator $(i,j)=(0,0)$. Each consecutive pair of blocks in this list translates $M$ by one at fixed $a$, so their Alexander contributions cancel identically. The result has $V=1$ by row Euler counts, $\Delta=1$ by Maslov signs, diagonal span $w$, half-quantum span three and top Alexander degree $\max(|c+1|,|c-4|)=g$. For $n$ blocks we have $h=24n+1$ and $R=8n+1$. One can add arbitrarily many pairs at $0,1$ without changing either span. At $w=6$ the two blocks $0,3$ alone also work, with positive linear ranks exactly $2,4,2$ at levels $0,3,6$. Thus three positive levels are attained in this formal model.

### Additional checks

The free axis survivor is at the origin, as is the localized tower generator. Exchange of a rectangle with its conjugate, semilinearly interchanging $U,V$ and fixing the origin, gives a chain symmetry swapping the two Maslov gradings. It squares to the identity. With $\Phi,\Psi$ the two formal derivatives of the differential, $\Phi\Psi=\Psi\Phi=0$ because the fourth powers differentiate to zero in characteristic two and each rectangle has only one variable occurring linearly. Hence even the involutive relation $\iota^2\simeq 1+\Phi\Psi$ holds strictly.

Check the top and next-to-top graded constraints in the [baseline's use of Wang](../../Detection_1/JVP_rank_nine.tex). At each bottom Alexander generator $a=-g$ of Maslov degree $m$, there is a distinct neighbor at $-g+1$ of degree $m+1$. For even $g$ the bottom is $z$ and $z\to q$ is a horizontal first arrow. For odd $g$ the bottom is conjugate $y$ and conjugate $x\to y$ is a vertical first arrow. Thus the two corresponding first-arrow ranks sum to the full bottom dimension in each Maslov grading, including when blocks overlap. The top statement follows by conjugation. Extra neighbors at $g=3$ do not alter these ranks. These are checks of the stated constraints, without any assertion that arbitrary formal complexes are realized by knots.

The first missing step for detection along this route is a further link between the cube and the full knot data, or a realizability obstruction excluding such simultaneous profiles. Merely requiring the reduced equal-variable data to lift to free two-variable complexes with the symmetries and numerical tests above leaves the controls intact. Sharpness at $R=15$ is undecided.

### Increasing either span without increasing Floer rank

There is a smaller variant at large widths. Keep only the two blocks $0,1$ and the common origin. Append two sets of four vertices each, indexed by $r=w-1,w$, with the following levels and edges.

$$
 A_r,\ B_r,\ C_{r-1},\ D_{r-1},\qquad
 N:\ A_r C_{r-1},\ B_r D_{r-1},\qquad
 BN:\ A_r B_r,\ C_{r-1}D_{r-1}.
$$

The minus arrows are both constant and the Bar–Natan arrows have length one. The two sets cancel each other's row Euler signs. Thus $h=57,R=17$ work for all $w\ge4$. Translating **just these eight vertices** by $(i,j)\mapsto(i+J-3,j+J-3)$ even allows every half-quantum span $J\ge3$ while preserving diagonal span $w$ and the same reduced Floer model. This is a formal extension of the controls only. The rank theorem above assumes $J=3$.

The [finite replay](three_check.py) checks the two-block construction with these eight added vertices across a grid of widths and top degrees, and checks the three-positive-level example separately.
