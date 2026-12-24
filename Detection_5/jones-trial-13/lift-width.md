# Removing the interior linear pairs at span (3,3)

Use [flow.md](flow.md) and the graded comparison and two-variable conventions in [lift.md](lift.md), at baseline dcdfcce1. Label the four half-quantum rows $A,B,C,D$ and the relative levels $0,1,2,3$. Let $x_d$ count the linear minus pairs at level $d$. The following argument shows that both interior counts vanish. It uses the Jones unit hypothesis including $\Delta''(1)=0$.

Give $A_2,D_1$ weight $+1$ and $B_0,B_2,C_1,C_3$ weight $-1$, with zero elsewhere. Every constant minus pair has weight zero. The linear pairs contribute $x_1+x_2$ in total. Each Bar–Natan pair has nonpositive weight. Indeed $A_2$ can go only to $B_2,C_3$ and $D_1$ can come only from $C_1,B_0$. Both matchings leave an even-$i$ singleton since all pairs have opposite $i$ parity and the total signed count is one. The positive and negative weight sets have opposite $i$ parities, so the two singleton weights differ by at most one. Hence $x_1+x_2\le1$.

If equality holds, mirror if necessary so $x_1=1$. This reflects the two indices and reverses the arrows, preserving all hypotheses. Each linear pair contributes one odd Alexander generator at its level. Conjugation therefore puts the minus singleton at level one in odd Alexander parity, and $X=x_0,Z=x_3$ are even. The alternating sum over levels has magnitude one, so $|2X-3-2Z|=1$ and $X=Z+2$.

At each level call Alexander parity matching the $A$ row the source parity and the other the target parity. The $W$ coefficient goes only from source to target as in [lift.md](lift.md). Write $s=1$ if the singleton has source parity and $s=-1$ otherwise. At level one the even Alexander space has dimension one, hence degree $a=0$, and the odd space has dimension two. Its degrees are $\pm1$ because the linear coefficient there is nonzero and conjugation pairs the degrees.

Use Maslov signs up to a common sign, chosen positive on source parity at level zero. The signs on source and target are $(+,-)$ at zero, $(-,+)$ at one and three. Give these spaces offsets $L$ as follows.

| Level | Source | Target |
|---|---:|---:|
| 0 | 0 | 1 |
| 1 | 2 | 3 |
| 3 | 4 | 5 |

Take a matching along actual vertical entries with one singleton, obtained by a maximal minor as in [flow-review.md](flow-review.md). A vertical differential changes $(a,d)$ by $(-v,v-1)$ for $v\ge1$. For $v=1$ it goes from source to target. Every matched pair therefore preserves $a+L$ except possibly a level-one target going to a level-three source. Such a pair contributes $t^{a+3}-t^{a+1}$ to the signed polynomial $P(t)$ of $a+L$, with $a$ the starting Alexander degree. Let $F$ be the multiset of these exceptional starts and $f=|F|$. The total sign is $-s$, so the vertical singleton contributes $-s t^b$ for some integer $b$. Thus
$$
P(t)=-s t^b+\sum_{a\in F}(t^{a+3}-t^{a+1}).
$$

Set $l=2$ for $s=1$ and $l=3$ for $s=-1$. By conjugation the sum of $a$ in each space vanishes. The signed sum of $a(a-1)$ vanishes by the Alexander moment identity, independent of the common sign choice. From the offsets and $X=Z+2$ we obtain
$$
-1-sl=P'(1)=-s b+2f,\qquad
8Z+4-sl(l-1)=P''(1)=-s b(b-1)+\sum_{a\in F}(4a+6).
$$
For $s=1$, $F$ is a submultiset of $\{0\}$ and $b=3+2f$. The right side of the second equation is $-6$ or $-14$, impossible since the left side is $8Z+2$. For $s=-1$, $F$ is a submultiset of $\{-1,1\}$ and $b=2-2f$. The right side is at most $18$ by direct substitution, so $8Z+10\le18$. Since $Z$ is even, $Z=0$. But then the level-three space is empty, so $F$ is empty. This gives $b=2$ and $10=2$, impossible. Thus in fact $x_1=x_2=0$.
