# Independent review of the Alexander moment obstruction

**Conditional pass.** For each integer $k>0$, the repeated table plus origin in [flow.md](flow.md) cannot be the reduced mod-two Khovanov bidegrees of the mirror of a classical Jones unit. The bidegrees already force the minus data used in [lift.md](lift.md). The general question at spans $(3,3)$ and the Jones detection problem remain open.

I used the supplied dcdfcce1 baseline, the proposed offsets and polynomial, and the local candidate. I assume the [marked comparison](../marked-grading.md) over $\mathbb F_2[W]$ with the **simultaneous** relative gradings $(j-i,j\bmod 2)$ corresponding to $(M-a,a\bmod 2)$, and the [reduced knot Floer conventions, §§2–3](../../Detection_1/JVP_rank_nine.tex). The review does not reprove that comparison. Agreement of ungraded ranks or Smith lengths alone would leave the direction of linear arrows unjustified.

## What the table forces

All allowed entries go from rows $A,B$ to $C,D$ with $\Delta i=3$. The target has dimension $6k$ and the source $6k+1$. Localized homology of rank one forces surjectivity onto the target. Projection to $C_0,C_1$ forces the constant maps from $A_1,A_2$, respectively, to be isomorphisms since each is square of size $k$. To hit $D_1,D_2$ with zero $C$ component, the $A_1,A_2$ inputs must then vanish. Thus the constant maps from $B_2,B_3$ are also isomorphisms. This reasoning works over the fraction field and all four matrices are constant, so it works for their ranks over the ground field.

Modulo $W$, homology therefore consists of $A_0,D_0,A_3,D_3$ of dimensions $k+1,k,k,k$. The $2k+1$ even-$j$ copies force the parity shift to vanish. Indeed conjugation pairs nonzero opposite Alexander gradings, so the odd Alexander total is even and the even total odd. Conjugation preserves $M-a$ by sending $(M,a)$ to $(M-2a,-a)$. In particular $k$ odd fails already.

In the exact sequence for reduction modulo $W^2$, multiplication by $W$ identifies the kernel of reduction with the mod-$W$ complex up to grading shift. For a mod-$W$ cycle lifted to $x$, the connecting map is represented by $(\partial x)/W$ modulo $W$. This construction is natural under the graded comparison, since reduction modulo either power preserves quasi-isomorphisms of free complexes by the multiplication exact sequence. Here it goes only from $A_d$ to $D_d$ for $d=0,3$. In the reduced two-variable model it is the sum of the $U$ and $V$ linear terms. On any fixed Alexander summand these terms land in distinct degrees $a+1,a-1$. Vanishing on odd sources therefore holds separately for each term, even though the comparison only tracks parity.

## Signs and moments

A vertical $V^v$ entry has $v>0$, drops $a$ by $v$ and raises $M-a$ by $v-1$. Only $1$ and $4$ occur. For $v=1$ it goes from even to odd, for $v=4$ from level zero to three at fixed parity. Both raise the proposed offset $L$ by $v$. Thus $a+L$ grades the vertical complex. The Maslov signs on $E_0,O_0,E_3,O_3$ are $(+,-,-,+)$ up to simultaneous reversal. Their signed dimension is $1$ in this order, fixing the choice by $\Delta(1)=1$.

Write $F$ for the four unsigned polynomials and $\sigma_F$ for these signs. Each $F'(1)=0$ by conjugation. The vertical homology has rank one in Maslov grading zero, so its Euler polynomial in $a+L$ is $P=t^b$. In integer Laurent polynomials,
$$
 b=\sum_F \sigma_F L_F F(1)=-k-4k+5k=0,
 \qquad
 P''(1)-\Delta''(1)=\sum_F \sigma_F L_F(L_F-1) F(1)=-12k+20k.
$$
Thus $\Delta''(1)=-8k$, impossible by the [skein calculation under “Alexander and Jones normalizations”](../../Detection_2/jones-two-skill.tex). At $k=0$ the free origin gives zero as expected.

For the $k=2$ control the rectangle has Maslov degrees $(0,1,-1,0)$. The two paths from $x$ to $w$ both contribute $UV^4$, and on either axis the rectangle splits into two unit pairs. After equalization $\partial x=W(y+W^3z)$ and $\partial z=Ww$ give the two claimed pairs in a homogeneous basis. The conjugate and free origin yield
$$
 \Delta(t)=3-(t+t^{-1})-(t^4+t^{-4})+(t^3+t^{-3}),
 \qquad \Delta''(1)=-16 .
$$
The example therefore passes those formal complex tests and fails exactly the required second derivative identity among the tests considered here.
