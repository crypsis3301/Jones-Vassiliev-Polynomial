# Estimating a knot gluing from rational fillings

I used the supplied [lattice comparison](farey.md), [pairing review](pairgeo-review.md), [curve review](curves-review.md) and [unrolling review](unroll-review.md) for the [round target](target.md), with sibling baseline 1cef0bf. The inputs are their rank and connectivity formulas over the field of two elements and the area inequalities proved in the pairing review. I take the first side reflected into the gluing coordinates. The estimates and searches below concern the ungraded data.

## Certificates

Write $a_v,b_v$ for total component lengths at primitive unoriented slopes, $s_A(v),s_B(v)$ for the special parts of these lengths, and
$$
 N_A(x)=\sum_v a_v|\det(v,x)|,\quad P=\sum_v a_v N_B(v),\quad
 Q=N_A(e)N_B(f)+N_A(f)N_B(e)
$$
for a unimodular basis $e,f$. Let $L\ge2$ bound all special lengths on both sides. The curve review permits $L=\max(2,d_A-1,d_B-1)$ for diagrams with $d_A,d_B$ crossings. Use $H=\sum_{i=1}^2(N_A(u_i)+N_B(u_i))$ for the standard basis $u_1,u_2$.

A probe at a primitive vector means the polynomially unrolled module of a doubly marked rational filling, as in [the unrolling review, §4](unroll-review.md). Its free rank gives $N_A$ there. Its torsion length gives the sum of rational lengths at that slope. Evaluation at any nonzero rational vector costs one such probe by homogeneity. For $M\ge N_A(f)$ integral,
$$
 a_e=\frac{N_A(f+Me)+N_A(f-Me)-2M N_A(e)}2.
$$
Indeed a slope $v=xe+yf$ contributes $2a_v\max(|x|,M|y|)$ to the first two terms. When $y\ne0$, $|x|\le N_A(f)$ on the support. When $y=0$, $|x|=1$. This includes $M=0$ if $N_A(f)=0$. Subtract torsion length at $e$ to get $s_A(e)$. Interchange sides or basis vectors as needed.

By connectivity a knot gluing has no parallel rational pairs. Thus $h=P+\sum_v C_v$ where $C_v$ sums $2\min(\ell,m)$ over parallel special pairs at $v$. In particular
$$
 C_v\le s_A(v)s_B(v)\le (L/2) C_v
$$
since special lengths are even and at least two. In $Q$, a pair at $xe+yf,x'e+y'f$ receives coefficient $|xy'|+|yx'|$ times its length product. This dominates the transverse coefficient. For a parallel pair off the two basis directions it is at least two. Consequently **every** basis certifies
$$
 h\le W=Q+s_A(e)s_B(e)+s_A(f)s_B(f).
$$
Also $s_A(f)s_B(f)\le N_A(e)N_B(e)=V$. Hence the proposed $U=Q+2V+s_A(e)s_B(e)$ is valid, and even $Q+V+s_A(e)s_B(e)$ suffices.

The exact basis search below attains $Q\le2P$ and $2V\le Q$. There
$$
 h\le W\le\max(2,L/2)h,\qquad
 U\le\max(4,L/2)h.
$$
With just the mass at $e$, the intermediate certificate has factor $\max(3,L/2)$. These estimates cover a single-slope side by taking it as $e$, with $Q=P,V=0$. The number of further probes for either certificate once the basis is given is absolute.

## An exact search in $O(\log(2+H))$ probes

The proof in [the pairing review](pairgeo-review.md) needs only that $e$ be a shortest nonzero lattice vector of $N_A+tN_B$ **at** $t=N_A(e)/N_B(e)>0$, with $f$ shortest independent for that norm. Indeed after reciprocal scaling to balance the values at $e$, the sum norm is proportional to this norm. Its two minima have product $2Q$, bounded by $4P$ by the area and signed-distance calculations there. The first minimum squared is $4V$. The proof works when either summand is a seminorm provided the sum is a norm. A zero factor at $e$ gives the single-slope branch directly.

### Finding the balanced parameter

Start at $t=1$ and find the two successive minima with a unimodular pair. A zero factor stops the search. Otherwise put $t'=N_A(e)/N_B(e)$. Stop if $t'=t$. Update to $t'$ and repeat, retaining $e$ when still shortest there. For $t_1<t_2$ any minimizers $v_i$ satisfy
$$
 N_A(v_1)\le N_A(v_2),\qquad N_B(v_1)\ge N_B(v_2)
$$
by adding the minimizing inequalities and then substituting back. Thus the parameters move monotonically until termination.

All positive updates lie in $[H^{-2},H^2]$. For a proper sum norm, take the fan of rays given by the support vectors of either side and their negatives. The norm is linear on each sector. A shortest lattice vector on a ray is primitive. Within a sector it is in the parallelogram spanned by the two adjacent primitive rays, since otherwise subtracting an integral generator leaves a nonzero lattice vector of smaller norm. Its coordinates are therefore bounded by $H$, and the two integral evaluations are at most $H^2$. If the sum is degenerate the initial reduction finds a zero.

In a dyadic range $[u,2u]$ every minimizer has norm at most twice the first minimum for $N_A+u N_B$. There are at most 25 such lattice points by packing disjoint open balls of half the first minimum in the ball of radius $5/2$ times that minimum. A recurring vector gives the same update and monotonicity then forces termination. This proves $O(\log(2+H))$ updates.

### Two-dimensional reduction and its amortized cost

For a norm $N$ start with a lattice basis ordered by $a=N(u)\le b=N(v)$. Stop on a zero if dealing with a seminorm. Minimize $N(v+ku)$ for integral $k$ and call the minimizing vector $w$. The search costs $O(1+\log(b/a))$ evaluations by discrete convexity and $|k|\le2b/a$ for any improvement or tie. If $N(w)\ge a$, return $u,w$. Indeed among $xu+yw$ with $|y|=1$ the minimum is $N(w)$. For $|y|\ge2$, rounding $x/y$ gives
$$
 N(xu+yw)\ge |y|(N(w)-a/2)\ge N(w).
$$
Otherwise replace the ordered basis by $w,u$ and repeat.

For first minimum $\lambda>0$ and initial longer norm $b_0$, the total cost is $O(1+\log(b_0/\lambda))$. The logarithms telescope. For the number of steps, any replacement with $N(w)<2a/3$ reduces the shorter norm geometrically. At the first slower replacement the same rounding argument gives $\lambda\ge a/3$ since $N(w)\ge2a/3$. Hence at most an absolute number of further strictly shorter lattice vectors are available by packing. In the degenerate initial case the slower replacement is impossible, and the positive values are integers until zero is found.

For the initial reduction $b_0\le H$. On an update put $\alpha=\max(t'/t,t/t')$. Rescale the new norm so that the old norm is pointwise below it and the new is at most $\alpha$ times the old. If the previous minima satisfy $\mu/\lambda>\alpha$, the old shortest remains shortest and the update is final. Recompute the companion there. Otherwise the old basis starts the new reduction with longer norm at most $\alpha^2$ times the new first minimum. Thus the nonfinal costs sum to $O(\log(2+H))$ by monotonicity and the parameter bounds. Even the exceptional final reduction costs this much since at any parameter in the given range the longer minimum is at most $(1+t)H$ by the coordinate basis and the first is at least $\min(1,t)$.

## A constant number of probes

Here is a separate simple option with a larger absolute constant. On side $A$ write $N=N_A$ and query $m=N(u_1),n=N(u_2)$. If either vanishes a single support direction is known and the exact branch above applies. Otherwise query $d_\pm=N(u_1\pm(m/n)u_2)$. If either vanishes its argument gives a single support direction. In the remaining case form the polygon
$$
 K=\operatorname{conv}\{\pm u_1/m,\ \pm u_2/n,\
 \ \pm(u_1+(m/n)u_2)/d_+,\ \pm(u_1-(m/n)u_2)/d_-\}.
$$
Its gauge $G$ satisfies $N\le G\le3N$. The lower bound follows by convexity. At $u_1+y u_2$, choose the sign of $y$. The cost in the gauge is at most $d_\pm+\bigl|n|y|-m\bigr|$ by using the corresponding tilted ray and the vertical ray. The absolute difference is at most $N(u_1+y u_2)$ by the reverse triangle inequality, and $d_\pm$ is at most twice this value of $N$ by the triangle inequality. The vertical direction follows directly.

Compute a shortest and shortest independent basis $e,f$ for $G$ using the reduction above on this explicit gauge, with no further probes. Set $a=G(e)\le b=G(f)$. For $r\ge0$ and either sign write $g(r)=G(f\pm re)$. Then
$$
 b+ra\le3g(r).
$$
Indeed for $0\le r\le1$, both endpoint values are at least $b$, so $g(r)\ge b-a\min(r,1-r)$, which suffices on each half of the interval. Beyond one, convexity gives $g(r)\ge b$ since $g(1)\ge g(0)=b$, and the triangle inequality gives $g(r)\ge ra-b$. Taking the larger bound suffices.

By homogeneity $a|x|+b|y|\le3G(xe+yf)\le9N_A(xe+yf)$, also when $y=0$. Sum against the weights of $B$ to get
$$
 Q\le9P,\qquad h\le W\le\max(9,L/2)h.
$$
This uses at most four initial probes on one side and at most twelve further ones for the exact $W$. The count concerns oracle calls alone. A rational filling specified by a short binary vector can still have a long twist diagram. For a planar diagram cut, $\log(2+H)=O(1+d_A+d_B)$ by bounding the two crossingless closure ranks on each side by their cube dimensions. Each starts with at most two link components and smoothing each crossing increases the count by at most one.

## Limit of ungraded measurements

For abstract systems put rational length-one anchors at $(0,1)$ on side $A$ and $(1,1)$ on side $B$. Add special mass $M$ on each side at $(1,0)$. For even $L$ dividing $M$ take all special lengths two in one system and all $L$ in another. Every ungraded polynomial filling module agrees between systems. The two values of $h$ are $2M+1+M^2$ and $2M+1+2M^2/L$, whose ratio tends to $L/2$. This tests the information in the formulas alone. No tangle realization is asserted.

The searches apply to every four-ended knot gluing. Neither search supplies a subexponential bound on the returned certificate along Jones units. The uniform rank question, prime finiteness and detection therefore remain open here.
