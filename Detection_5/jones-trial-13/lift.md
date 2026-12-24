# The displayed control fails the Alexander moment test

At baseline dcdfcce1 use the [two-variable conventions and Jones second derivative identity, §§1–3](../../Detection_1/JVP_rank_nine.tex) and the graded marked comparison assumed in [flow.md](flow.md). Consider exactly the displayed control with its specified minus matching, $k>0$. The following calculation excludes that family as data of a Jones unit. It leaves the general span $(3,3)$ case open.

Cancel the constant pairs. Write $E_d,O_d$ for even and odd Alexander degrees $a$ at relative level $d=M-a$ up to a common shift. In order $E_0,O_0,E_3,O_3$ the dimensions are $k+1,k,k,k$. Indeed, the surviving $j$ values are zero and three, and the common parity shift vanishes because both the even-$j$ and even-Alexander totals are odd. Each of the two odd-Alexander dimensions must be even by conjugation.

The coefficient of $W$ goes only from even to odd on these survivors. Here we need the comparison to respect relative level and parity. The coefficient is intrinsic as the connecting map for reduction modulo $W^2$, using $W C/W^2 C$ identified with $C/W C$ by multiplication by $W$ with the grading shift understood. For a reduced complex the differential modulo $W$ vanishes and this map is exactly the linear coefficient. In the two-variable complex the $U$ and $V$ contributions to a fixed source have distinct target Alexander degrees $a+1,a-1$, so neither can conceal a forbidden direction by cancellation.

Assign offsets $L=0,1,4,5$ to the four spaces in the displayed order. For the vertical differential $(U,V)=(0,1)$ a term $V^v$ changes $a$ by $-v$ and level by $v-1$. Thus either $v=1$ from $E_d$ to $O_d$, or $v=4$ from level zero to three preserving parity. **Every vertical arrow preserves $a+L$.** The Maslov signs on the four spaces are $+,-,-,+$, since their signed sum must be one.

Let the same four symbols evaluated at $t$ denote the unsigned sums of $t^a$ with multiplicities. Each polynomial is symmetric by conjugation, so its first derivative vanishes at one. The ordinary Alexander Euler polynomial is
$$
\Delta(t)= E_0(t)-O_0(t)-E_3(t)+O_3(t).
$$
Taking the Euler characteristic at fixed $a+L$ instead, one-dimensional vertical homology gives
$$
P(t)=E_0(t)-t O_0(t)-t^4 E_3(t)+t^5 O_3(t)=t^b.
$$
Hence $b=P'(1)=-k-4k+5k=0$. Differentiating again gives
$$
0=P''(1)=\Delta''(1)-12k+20k,\qquad \Delta''(1)=-8k.
$$
This contradicts $V_K''(1)=-3\Delta_K''(1)=0$ for a Jones unit.

The moment test matters even when $k$ is even. For $k=2$ a formal two-variable example consists of a free origin and the rectangle
$$
\partial x=U y+V^4 z,\quad \partial y=V^4 w,\quad
\partial z=U w,\quad \partial w=0
$$
together with its conjugate interchanging $U,V$ and negating $a$. In order $x,y,z,w$ take $a=0,1,-4,-3$ and $M-a=0,0,3,3$. The two paths cancel in characteristic two, both axis specializations are acyclic on the rectangles, and at $U=V=W$ the basis change $y'=y+W^3 z$ splits off two length-one pairs per rectangle. Thus these basic algebraic tests allow the profile. Moving a rectangle's origin by one to reverse its moment sign would reverse the required Alexander parity of the linear sources.
