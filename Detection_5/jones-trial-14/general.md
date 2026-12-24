# Vertical pairs and graded minus pairs at arbitrary width

The target at dcdfcce1 is that every classical knot in the three-sphere with $V_K=1$ is trivial. This note gives necessary conditions at every reduced Khovanov width. It does not prove detection. It uses the [two-variable conventions and inputs](../../Detection_1/JVP_rank_nine.tex) and develops the [offset argument in Sections 8–10](../jones-rows.tex). Claims about a two-variable knot complex use only those Floer inputs and the Alexander consequences of unity. Reading the ranks on the marked Khovanov side requires the graded comparison specified below.

Write $a$ for Alexander degree, $M$ for Maslov degree, $d=M-a$, $p=a\bmod 2\in\{0,1\}$ and $\epsilon=(-1)^M$. Cancel constant entries in the two-variable complex. Its generator counts $n_{d,p}$ are hat Floer counts, with $|a|\le g$ for Seifert genus $g$. Conjugation negates $a$ in each $(d,p)$ separately. We use
$$
 \sum\epsilon=1,\qquad \sum(-1)^d=1,\qquad \sum\epsilon a^2=0.
$$
Here the second sum is $\Delta(-1)$, of absolute value one and congruent to $\Delta(1)=1$ modulo four by symmetry. The third follows from $V_K''(1)=-3\Delta_K''(1)$ and symmetry. A term $U^uV^v$ changes $(a,d)$ by $(u-v,u+v-1)$.

## One matching obeys all interval bounds

Let $E$ be the differential at $(U,V)=(1,1)$ and $F$ the vertical differential at $(0,1)$. Both preserve the filtration by lower bounds on $d$, reverse $\epsilon$ and have rank-one homology. A pair means a source and target of a split differential. Split both matrices by filtered changes of basis respecting sign, and respecting $M$ for $F$. Label each basis vector by its original filtration level and sign. The new $F$ labels still determine the original Alexander degrees by $a=M-d$. For every integer interval $I$ and each source sign $s$, we have simultaneously
$$
 \#\{F\text{ pairs inside }I\text{ of sign }s\}
 \ \le\ \#\{E\text{ pairs inside }I\text{ of sign }s\}. \tag{1}
$$
The right side equals the rank of the restriction of $E$ to the interval subquotient on sources of sign $s$.

To see that the splitting exists, choose a nonzero entry of smallest filtration increase, from $x$ to $y$. Replace $y$ by $\partial x$ and clear its coefficient in all other images by adding $x$ to their sources. Minimality allows only additions of vectors of equal or higher filtration. For $F$ the first change stays in one Maslov degree and so do the source changes. Now $\partial^2=0$ isolates a pair. Iterate. Passing to any interval subquotient retains precisely the internal pairs and cannot change its rank.

Before splitting, every square minor of the two-variable differential with fixed source and target sets is zero or a monomial. Indeed all nonvanishing determinant products have the same sum of $u$ by the Maslov differences, and the same sum of $v$ by the Alexander differences. Thus any minor nonzero at $(0,1)$ remains nonzero at $(1,1)$. Apply this to the prescribed submatrix for each interval and sign. This proves (1). In particular the linear vertical rank in either direction at each level is bounded by the corresponding linear equal-variable rank. Over the whole range equality holds for each sign since the total ranks agree.

For the equal-variable complex over $\mathbb F_2[W]$ each pair from $d$ to $d'$ has length $1+d'-d$. The splitting of $E$ lifts by weighting every addition from level $d$ to a basis vector at $d''\ge d$ by $W^{d''-d}$. This is homogeneous in $(d,p)$ and invertible, as seen by lifting the inverse. Thus (1) uses graded Smith data. To transfer **all** of (1) to a marked model one needs a relatively $(d,p)$-graded equivalence after constant cancellation. In that case the minimal models are isomorphic by reduction modulo $W$ and homogeneous lifting, and specializing to one preserves the filtration. The singleton-interval bounds and the two-level application below need only the graded mod-$W$ and connecting-map comparison in Trial 13. The relative shifts are determined modulo two by the two signed totals equal to one, with the Khovanov signs $(-1)^i,(-1)^{j-i}$ before cancellation. An absolute $d$-shift requires calibration.

## Arbitrary offsets with explicit error terms

Use a sector $P=(d,p)$ and let $\epsilon_P=(-1)^{d+p}$. Let $x_{PQ}$ be the multiplicities of the split vertical pairs. Write $P_*$ for the unique surviving sector. The survivor has $M=0$ and $a=-d_*$. For each pair from $P$ to $Q$ put $v=1+d_Q-d_P$. The target label has Alexander degree $a-v$, where $a$ is its source degree. Hence $1\le v\le2g$ and $p_Q=p_P-v\bmod2$. These facts hold after the filtered splitting because its labels retain their Maslov degrees.

For any real offsets $C_P$ and center $H$ put
$$
 B=C_{P_*}-d_*,\qquad b_{PQ}=C_Q-C_P-v,\qquad A=\sum_P\epsilon_P n_P C_P.
$$
The following necessary conditions hold for the **same** counts $x_{PQ}$ at all choices of offsets and centers.
$$
 A=B-\sum_{P,Q}\epsilon_P b_{PQ} x_{PQ}, \tag{2}
$$
$$
 \left|\sum_P\epsilon_P n_P(C_P-H)^2-(B-H)^2\right|
 \le \sum_{P,Q} x_{PQ}|b_{PQ}|
 \left(2g-v+|C_P+C_Q-2H|\right). \tag{3}
$$
Sum the signed first and second powers of $a+C_P-H$. On the unpaired count side the $a$ terms vanish by conjugation and the signed squares of $a$ sum to zero. On the paired side the first-power contribution of each pair is $-\epsilon_P b_{PQ}$. The second-power contribution is
$-\epsilon_P b_{PQ}(2a-v+C_P+C_Q-2H)$.
Both Alexander degrees lie in $[-g,g]$, so $|2a-v|\le2g-v$. This proves the assertions. In particular (3) bounds the number of exceptions to offset conservation whenever the left side is positive.

One can keep the signed errors exactly in a finite linear test. Introduce $m_{PQ}$ equal to the sum of source Alexander degrees on that channel. Require
$$
 (v-g)x_{PQ}\le m_{PQ}\le gx_{PQ},\qquad
 m_{PQ}\equiv p_P x_{PQ}\pmod2.
$$
In addition to the incidence counts $n_P=\mathbf1_{P=P_*}+\sum_Q(x_{PQ}+x_{QP})$ and (1), impose
$$
 \sum_Q m_{PQ}+\sum_Q(m_{QP}-v_{QP}x_{QP})=d_*\mathbf1_{P=P_*},\qquad
 d_*^2+\sum_{P,Q}\epsilon_P(2v_{PQ}m_{PQ}-v_{PQ}^2x_{PQ})=0. \tag{4}
$$
Here $v_{PQ}=1+d_Q-d_P$ on allowed channels. The two equations are conjugation's first moments and the Alexander second moment. Thus the test retains the correlations between the errors in (3). It is necessary only.

A first-moment check also fixes the absolute shift of fully graded minus data. If $d_E$ labels the equal-variable free generator, then
$$
 d_E=\sum_{E\text{ pairs}} \epsilon_{\rm source}(1+d_{\rm target}-d_{\rm source}). \tag{5}
$$
Indeed $\sum\epsilon d=\sum\epsilon M$ by conjugation. On vertical pairs the latter equals the sum of source signs because $M$ drops by one and the survivor has $M=0$. By (1) on the full range this sum also equals the sum of equal-variable source signs. Expanding $\sum\epsilon d$ on the equal-variable splitting gives (5).

There is also a length bound for every positive integer $k$ and either source sign. Write $v=1+d_{\rm target}-d_{\rm source}$ on both sides. Then
$$
 \sum_{F,s}\min(k,v)\ge\sum_{E,s}\min(k,v).
$$
Indeed sum (1) over intervals of $k-1$ consecutive levels. Each pair occurs $(k-v)_+$ times, and the total pair counts of each sign agree. At $k=1$ this is just equality of counts. In particular if $T_F,T_E$ are the two total lengths, then
$$
 T_F\ge T_E+|d_*-d_E|.
$$
For the last assertion use $d_*=\sum_F\epsilon_{\rm source}v$ from $\sum\epsilon a=0$, use (5), and take $k$ large on the two signs separately.

## Two Floer levels at any quantum width

Suppose precisely two levels occur. Write $e$ for the even value, $o$ for the odd one, $D=o-e+\operatorname{sgn}(o-e)$ and $L=|D|$. The signed totals give
$$
 n_{e,1}=n_{o,1}=m,\quad n_{o,0}=m+u,\quad n_{e,0}=m+u+1.
$$
The integer $m$ is even. Let $r_0,r_1$ be total ranks of the linear equal-variable differential on sources of even and odd Alexander parity, respectively.

**A forced linear direction.** Put $r=r_0$ if $D>0$ and $r=r_1$ if $D<0$. Then
$$
 2Lm+L^2u(u+1)
 \le 4r\left(g+L\max(|u|,|u+1|)\right). \tag{6}
$$
In particular $r>0$ even when higher torsion is present. If the other rank is zero, then
$$
 2m=L u(u+1),\qquad
 e\in\{Du,\ Du+2\operatorname{sgn}D\}. \tag{7}
$$
Thus $m$ is a positive multiple of $L$, $u\notin\{0,-1\}$, and both absolute levels have the same strict sign. The graded part of (7) uses the actual absolute Floer grading.

For the proof take $\sigma=\pm1$ and offsets
$$
 C_{e,p}=\sigma p,\qquad C_{o,p}=D+\sigma p.
$$
Every crossing of levels has even $v=L$ and preserves $a+C$. Within a level only arrows starting at $p=(1+\sigma)/2$ fail to preserve it, with $b=-2$. If there are $f$ such vertical pairs then $f\le r_{(1+\sigma)/2}$ by (1). Direct summation gives
$$
 A=-Du,\qquad \sum\epsilon n(C-A)^2=2D\sigma m-D^2 u(u+1).
$$
Apply (3) at $H=A$. On an exceptional pair $|C_P+C_Q-2A|\le1+2L\max(|u|,|u+1|)$. Choosing $\sigma=-\operatorname{sgn}D$, the left side of (3) equals $2Lm+L^2u(u+1)+(B-A)^2$. Dropping the square gives (6). Its left side is strictly positive since $m=0$ would imply $u>0$ by occupancy. Choosing $\sigma=\operatorname{sgn}D$ when the other rank vanishes gives $f=0$, hence (7) by $B=A$ and the two possibilities for the vertical survivor, whose $p$ equals $d\bmod2$. If $m=0$ then (7) is impossible. For $u\ge1$ or $u\le-2$ the two possibilities for $e$ put $e,o$ strictly on the same side of zero.

In the one-direction case the number $z$ of longer equal-variable bars satisfies
$$
 z\ge\min(|u|,|u+1|)=\frac{\sqrt{1+8m/L}-1}{2}.
$$
Indeed, at level $o$ each linear bar contributes zero to $u$, each longer bar contributes $\pm1$, and a free generator there has odd Alexander parity since it has positive Maslov sign. Thus $u$ or $u+1$ is a sum of $z$ signs. Equation (7) gives the stated radical.

If there are only length-one equal-variable bars, the singleton forces $u=0$ or $u=-1$. Consequently both linear directions must occur in that case. At quantum span three Trial 13 allows only one direction, recovering its two-level exclusion. Equations (6) and (7) also apply with arbitrarily many longer bars.

## Remaining gap

With many levels or mixed directions, (1)–(4) allow nonzero errors in the second moment. A proof using these tests still needs to rule out feasible counts for every nontrivial unit or use additional restrictions on the actual two-variable maps. None of these calculations establishes such a step.

## Finite self-check

Run `python3 -IB jones-trial-14/general_check.py` from the Detection_5 directory. The script tests 409,088 choices of counts, absolute levels and offset sign. It verifies the signs and defects in the two-level calculation and the conclusions for 86 choices satisfying $B=A$ for one of the two possible survivor labels and zero signed centered square. This only checks the algebra. It imposes neither actual differential realizability nor the full interval bounds.
