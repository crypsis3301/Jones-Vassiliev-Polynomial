# An integral orbit obstruction for the six-point bracket

The [parent note](../README.md) gives the knot-theoretic application. Here we examine the algebraic realization problem. The exact equations for a Jones unit admit a column of an integral unitary matrix that no integral automorphism preserving the cap line can obtain from the standard unknot. **Braid realization of the column is unresolved.** Our finite checks concern this column alone.

The starting point was a proposed integral version of Witt extension for a pair of matching vectors. Over the fraction field the pair has the prescribed Gram matrix and the isometry extends. The obstruction below comes from a prime ideal moved by coefficient inversion. [Note 28](../../../jones-moment-28/exact.md) tested the closure and norm equations. [Note 30](../../../jones-moment-30/forward.md) produced integral isometries in the cap stabilizer with an impossible first derivative. Here even the full integral cap stabilizer misses the candidate, which passes that derivative test. These conclusions concern the six-point matching representation.

## Coordinates and equations

Take $x=-A^{-2}$, $t=x^2$, $d=x+x^{-1}$, $D=d^2$, $L=t+t^{-1}=D-2$. Coefficient inversion on $\mathbb Z[x^{\pm1}]$ sends $x$ to $x^{-1}$. Use the ordered basis

$$
\begin{split}
u&=(23)(45)(16),\qquad v=(12)(34)(56),\\
z_1&=(14)(23)(56),\qquad z_2=(12)(36)(45),\qquad z_3=(16)(25)(34).
\end{split}
$$

Gluing, with one circle removed, gives $G$ with diagonal $D$, entries $d$ between the first two and last three coordinates, and all other entries one. Write $(y,w)=y^*Gw$. For a translated column $w$ we require

$$
(u,w)=1,\qquad (w,w)=D.
$$

Write the ordinary column as $w=(a,h,xg_1,xg_2,xg_3)^t$ and the rescaled coordinates as $[a,h,g_1,g_2,g_3]$. For the construction take $g_j=g$ and put $f=h+(1+t)g$. Then the closure equation gives $Da=1+2h-3f$. Completing the square gives

$$
D(w,w)=1+(D-1)(L|h|^2+3|f|^2),\qquad |p|^2=\bar p p.
$$

Indeed, subtract the projection $u/D$ from $w$. For $q=(a',h,b_1,b_2,b_3)^t$ orthogonal to $u$, set $r=-h/d$, so $da'+\sum b_j=r$. Expanding in $G$ gives $(q,q)/(D-1)=L|r|^2+\sum |b_j-r|^2$. Here $b_j-r=f/d$. Thus it suffices to solve $L|h|^2+3|f|^2=L+3$.

## The column

Take

$$
\begin{split}
h&=1-3t+3t^2-3t^4+3t^5,\\
f&=t^2(1-2t+2t^2-t^4+2t^5-t^6),\\
g&=(f-h)/(1+t)=-1+4t-6t^2+4t^3+t^4-4t^5+3t^6-t^7,\\
a&=(1+2h-3f)/D=3t-12t^2+24t^3-30t^4+24t^5-12t^6+3t^7 .
\end{split}
$$

The coefficients of $|h|^2$ at shifts zero through six are $(37,-21,-6,18,-12,3,0)$ and those of $|f|^2$ are $(15,-10,1,6,-7,4,-1)$. Both are reciprocal and vanish outside the indicated range and its reflection. This proves the norm identity by convolution. At $x=1$, $w=v$ and $d w/dx=(0,12,-2,-2,-2)^t$.

At $t=2$ modulo $11$, one has $h=55$, $f=-44$ before reduction, $D=-1$ after reduction and $1+t\ne0$. Thus $w=-u$ after applying $\mathbb Z[x^{\pm1}]\to\mathbb F_{121}$ with $x^2=2$. No invertible integral matrix preserving the line of $u$ can carry $v$ to $w$ even projectively. Its first and second columns would be dependent after reduction. A projective equality over the fraction field gives a Laurent unit as multiplier since both columns are primitive, using $(u,w)=1$ for $w$. The obstruction uses no extension of the involution to this residue field. The coefficient inversion exchanges the ideals at $t=2$ and $t=6$.

## Full integral isometry

In fact **every** integral solution $w$ to the two displayed equations is the second column of an integral isometry. Let $q=u-w$, let $S$ interchange $u,v$ and fix the last three basis vectors, and set

$$
R=I-\frac{q q^*G}{D-1},\qquad M=RS.
$$

Modulo $D-1$ the rows of $G$ are multiples of its first row, since $d^2=1$ there. As $(u,q)=D-1$, all entries of $q^*G$ are divisible by $D-1$. Moreover $(q,q)=2(D-1)$ and $(q,u)=D-1$. Hence $R$ is an integral isometric involution with $Ru=w$, and $Mv=w$. If $w(1)=v$ then $R(1)=S$, so $M(1)=I$. In our case $M(-x)=J M(x)J$ with $J=\operatorname{diag}(1,1,-1,-1,-1)$, directly from the formula. We make no claim that $M$ lifts to an integral Temperley–Lieb algebra element.

## Braid tests

Strip the crossing scalar from each half twist to obtain $I-xE_i$, with $E_i$ the usual turnback. The six cyclic neighboring pairs are ordered $23,45,61,56,12,34$ and denoted by the letters a through f. The inverses are g through l in the same order. All words here act **left to right**. The first three letters, with $i=1,2,3$ respectively, act in rescaled coordinates by

$$
a\longmapsto -t\left(a+\sum_{j\ne i}g_j\right),\qquad
g_i\longmapsto -t g_i-h.
$$

All other entries stay fixed. Interchange $a,h$ in the rule for the last three letters. These formulas follow by reconnecting the five matchings. For example $E_{23}$ fixes $u,z_1$ with factor $d$, takes $v$ to $z_1$, and takes $z_2,z_3$ to $u$. The ordinary five adjacent half twists occur among the six. The cyclic pair is also realized by a half twist along the empty boundary interval from $6$ to $1$.

[check.py](check.py) verifies the full Laurent equations, the isometry, and the following identities with integer Laurent arithmetic. In each row the indicated word takes the target to the right hand side.

| Modulus | Word | Result |
|---|---|---|
| $(t-1)^3$ | aabbcc | $t^6 v$ |
| $t+1$ | gghhiigghhiigghhii | $v$ |
| $t^2+t+1$ | gghhiidefgbijbdd | $[0,-1,0,3,-2]$ |
| $t^2+1$ | aabbffaaeeaacc | $-v$ |
| $t^2-t+1$ | empty | $v$ |

The order-three reduction does not decide membership. At this specialization let $H$ be the sum of squared complex absolute values of the five rescaled coordinates. [height.py](height.py) exhausts the connected component of $v$ in the subgraph $H\le500$ up to phases and permutations of the two coordinate blocks. There are 157,530 classes and the reduced target of height 14 is absent. The normalization divides by $F=a+h+(1+t)\sum g_j$, initially one and multiplied by $-t$ by every positive generator. It always divides by a unit of absolute value one. Permutations within the first two and last three coordinates preserve $H$ and permute the generators. Thus the quotient includes every path staying under this cutoff. A path may go higher and return. On the full Laurent column the word gghhiig lowers the sum of absolute coefficients from 193 to 76. We have no monotone descent theorem for either height.

## An unconditional length bound for this vector

[search.cpp](search.cpp) works in rescaled coordinates at $t=3$ over $\mathbb F_{65521}$, taking all nonzero scalar multiples as equivalent. It sorts the first two and last three coordinates separately after scalar normalization. Permutations within these blocks conjugate the generator list into itself. The search therefore includes the image of every word. A projective equality of Laurent vectors would remain an equality in this specialization, as the scalar is a unit. One may also adjoin a square root of $3$ to change bases. Projectively proportional nonzero vectors over the base field are already proportional over that field if they become proportional after extension.

The sphere counts starting at radius zero are

~~~
v 1 2 7 16 43 122 377 1224 4348 16478 66049 274788 1171820
w 1 4 22 120 570 2672 12216 55114 246586 1097635
~~~

The two balls are disjoint. Any word of length at most $12+9$ would have a point in both, since inverses are in the list. **No signed word of length at most 21 in these cyclic half twists realizes the column projectively.** This is a bound on a specified braid presentation. It gives no bound on the crossing number of an arbitrary Jones unit.

Run from the project root with Python 3 and a C++17 compiler.

~~~sh
python3 -IB exploration/v4/plat/check.py
python3 -IB exploration/v4/plat/height.py
g++ -std=c++17 -O3 -Wall -Wextra -pedantic exploration/v4/plat/search.cpp -o /tmp/plat-check-65521
/tmp/plat-check-65521
~~~
