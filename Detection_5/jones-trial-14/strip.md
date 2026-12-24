# Exact completion at half-quantum span three

The question at dcdfcce1 is ordinary Jones detection for all classical knots. The following is a classification for the formal model used in [Trial 13](../jones-trial-13/flow.md), conditional as a necessary knot test on its [graded input](../jones-trial-13/levels-review.md). A formal completion does not realize a knot. We impose the Khovanov Euler identity, the graded equal-variable comparison up to homogeneous contractible pairs, and a Bar–Natan pairing, without any extra compatibility between the last two maps.

Use coordinates $(j,d)$, $d=j-i$, and four consecutive half-quantum rows $A,B,C,D$ in order, containing row zero. Restrict $d$ to a prescribed interval $[L,U]$ of integers with $U-L\ge3$. Fix the relative grading identifications and a prescribed Bar–Natan singleton $Y$ of $i=0$ in the box. One may choose the origin whenever allowed. All other Bar–Natan pairs increase $i$ by one and increase $j$ strictly.

In this strip every constant minus pair has type $A_d C_{d-1}$ or $B_d D_{d-1}$. After homogeneous cancellation the entire linear coefficient goes from $A_d$ to $D_d$, by the [strip argument](../jones-trial-13/flow-review.md). Thus the reduced equal-variable complex must have only length-one torsion and its linear coefficient must have one common source parity, that of row $A$ under the chosen identification. Conversely, take such a complex with exactly one free generator and let $H$ count its generators by row and level. Each linear pair contributes $A_d+D_d$ and the remaining minus singleton occupies a chosen cell of its required level and parity. Fix such a placement in the box. If no row is specified, test both parity-compatible choices. In the necessary direction the remaining singleton may lie at any row. Indeed, after removing the homogeneous constant pairs, in each level the two corresponding extreme populations bound the rank of the linear map there, with only one dimension left over globally. Splitting the linear map homogeneously allows precisely this description.

Require the two Euler counts
$$
 \sum_H(-1)^i=\sum_H(-1)^d=1.
$$
They are unchanged by adding constant pairs. For Floer data with $j\equiv a\bmod2$ and $d=M-a$, they are $\Delta(1),\Delta(-1)$, respectively. This paragraph uses sums over generators with multiplicity.

**Criterion.** Set $K=H-Y$ as a signed array, and write $K_A(z)=\sum_d K_A(d)z^d$, similarly for each row. Put
$$
 f=K_A-K_B-zK_C+zK_D,\qquad T=f/(1+z).
$$
The first Euler count gives $f(-1)=0$. For parity $p$ let $T_p$ denote the sum of the coefficients of $T$ on exponents congruent to $p$ modulo two. The target alternating row sums (using $(-1)^d$) after removing $Y$ are
$$
 E_r={\bf1}_{j_r=0}-(-1)^{j_Y}{\bf1}_{r=\mathrm{row}(Y)},\qquad
 \eta=E_A-E_B,\qquad S_p=T_p-(-1)^p\eta.
$$
The shift vanishes for the origin singleton. Test the following conditions.

1. $K_A(L),K_B(L),K_C(U),K_D(U)$ must all be nonnegative.
2. For each integer $d\in[L,U-2]$ give it capacity $K_A(L)$ at $d=L$, capacity $K_D(U)$ at $d=U-2$, and infinite capacity elsewhere. For each parity the sum of capacities of that parity must be at least $S_p$.

These conditions are necessary and sufficient for completing $H$ by nonnegative constant minus pairs in the box so the full Euler polynomial is one and the completed dimensions admit the indicated Bar–Natan pairing with singleton $Y$.

## Proof

Write $P_d,Q_d$ for the constant minus pairs $A_dC_{d-1},B_dD_{d-1}$ respectively. Write $u_d,v_d$ for the short Bar–Natan pairs $A_d B_d,C_d D_d$. Denote the other Bar–Natan pairs by counts
$$
 a_d:A_d C_{d+1},\quad b_d:B_d D_{d+1},\quad
 c_d:A_d D_{d+2},\quad m_d:B_d C_d.
$$
Use the same letters for Laurent generating polynomials in $z$.

Apply the linear functional defining $f$ to the equality $K+P+Q=u+v+a+b+c+m$ of population arrays, each pair counting both endpoints. The first four pair types vanish. The remaining identity is
$$
 T=(1-z)(a-b)+(1-z+z^2)c-m .
$$
The desired alternating sums in the four rows of $K+P+Q$ are $E_r$. Subtract those of rows $A,B$ on the right side of the population identity to get $(a-b+c-m)(-1)=\eta$. Combining with the formula above yields
$$
 T(1)=c(1)-m(1),\qquad T(-1)=2\eta+c(-1)+m(-1).
$$
Equivalently $S_p=\sum_{d\equiv p}c_d-\sum_{d\not\equiv p}m_d$. At the lower boundary $P_L=Q_L=0$, and no constant arrow reaches $C_U,D_U$. Thus the four required residuals are nonnegative and the capacities indeed bound the indicated $c$ counts. This proves necessity.

Conversely allocate $\max(0,S_p)$ copies of $c$ in each parity within its capacities. Put $\max(0,-S_p)$ copies of $m$ in the opposite parity strictly between $L$ and $U$, which is possible for either parity. Define
$$
 a-b=\frac{T-(1-z+z^2)c+m}{1-z}
$$
and split its positive and negative parts. The evaluation at one guarantees divisibility and the result is supported on $[L,U-1]$ because $T$ is supported on $[L,U]$. The evaluation at minus one gives the required alternating difference.

Subtract the four chosen long and middle pair types from $K$ to obtain $R$. For each index $d$ separately in the order $(A_d,B_d,C_{d-1},D_{d-1})$, $R$ has alternating sum with signs $(+,-,-,+)$ zero. At $d=L$ only the first two entries exist. Their common value is
$$
 \min(K_A(L)-c_L,K_B(L)-m_L)\ge0
$$
since just one of $a_L,b_L$ can be positive. Use this as $u_L$. At $d=U+1$ the same argument gives $v_U=\min(K_C(U)-m_U,K_D(U)-c_{U-2})$. For every $L<d\le U$ solve
$$
 R_1+P_d=R_2+Q_d=u_d,\qquad
 R_3+P_d=R_4+Q_d=v_{d-1}.
$$
The alternating identity is precisely consistency. Adding the same integer to all four variables achieves nonnegativity.

It remains to remove the common deviation from $E$ of the alternating sums of $K+P+Q$ on $A,B$. The deviations in the other two rows are their negatives by the two Euler counts. Increasing $P_d,Q_d,u_d,v_{d-1}$ together by one changes the first two sums by $(-1)^d$ and the others oppositely. Both parities of $d$ are available, so correction is exact. This proves sufficiency. The resulting dimensions support the minus differential as a direct sum of the prescribed complex and contractible pairs, and independently the Bar–Natan pairs. Each is square-zero.

## Consequence with no diagonal bound

Whenever $U-L\ge5$, both parities have infinite capacity, so only the four corner tests remain. Allow the interval to grow to contain the input and $Y$ strictly inside. Then all four tests are automatic. Thus at arbitrary diagonal span the only constraints in this formal completion problem are the two Euler totals, the common linear direction and the length-one condition. This includes the torsion-free one-generator case by allowing empty sets of pairs. For a required exact half-quantum span three, add two local squares at consecutive internal indices to use all four rows without changing the Euler polynomial. For prescribed parity and a permitted choice of level origin at the corner the tests above must be applied before enlarging the box. The simple addition of squares also puts any desired outer levels at the ends, by placing a square at $L+1$ or $U$ and one of the opposite parity.
