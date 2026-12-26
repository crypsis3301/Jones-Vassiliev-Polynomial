# Verification of the integral isometries and Taylor obstruction

I reviewed [forward.md](forward.md) and [forward.py](forward.py) against
the [round target](target.md), sibling revision
86ed3865ded031693776f7a9decb3c9e98f73b95 and prototype through 29.
I saw the proposed construction before checking it. I used the matching
conventions of [Note 28](../jones-moment-28/exact.md) and the singlet
model of [Note 10](../../Detection_9/jones-moment-10/explore.md).

**Verdict.** The rank-one restriction and its sharpness in rank two,
the integral six-strand lift and its extensions, and the obstruction at
every prescribed Taylor order all hold under the stated hypotheses.
For the last claim I get the explicit test value
$288\cdot432^{k-1}2^{b-2k-1}$ for $k\ge1$, $b\ge2k+1$.
The examples rule out a sufficiency claim about formal plat data.
The question whether every classical oriented knot in $S^3$ with
$V_K=1$ is the unknot remains open.

## The rank threshold in width six

Keep the notation $R=\mathbb Z[x^{\pm1}]$, $t=x^2$, $d=x+x^{-1}$,
$D=d^2$, $L=D-2$ and the matching Gram matrix $G$ of the proposal.
Suppose $M$ is an integral $G$-isometry fixing $u$, with the indicated
parity, $M(1)=I$ and $\operatorname{rank}(M-I)=1$ over the fraction field.
A primitive generator $q=(a,h,z_1,z_2,z_3)^t$ of its image line can
be made parity homogeneous as in the proposal. In fact applying the
parity involution twice to $q$ makes the multiplying unit satisfy
$c(x)c(-x)=1$, forcing $c=\pm1$. Set $r=da+\sum z_j$, $w_j=z_j-r$.
Orthogonality to $u$ gives $h=-dr$. Direct expansion yields
$$
 y=Gq/(D-1)=(0,h-a,w_1,w_2,w_3)^t,\qquad
 Q=q^*y=L|r|^2+\sum |w_j|^2.
$$
Primitivity precludes a common nonzero algebraic root of the entries
by the primitive minimal polynomial. Thus $Q(1)>0$. The fixed space is
$q^\perp$ by isometry and dimension. The determinant has the form
$t^m$ by parity and specialization, giving
$M-I=(t^m-1)q y^*/Q$ with $m\ne0$.

Modulo any prime power dividing all entries of $y$ we have
$a=h=-dr$, $z_j=r$, $Lr=0$. Primitivity therefore makes that prime
power divide $L$. Taking valuations in the rank-one formula gives
$Q\mid(t^m-1)L$ in $R$, hence in $\mathbb Z[t^{\pm1}]$ since the
quotient is even in $x$. This reasoning needs no Bézout identity.
Reciprocity forces even multiplicity at $t=-1$, hence zero multiplicity.
At any primitive order $s\ge5$ we can test the entire cyclotomic factor
at $x=e^{\pi i/s}$, where $L>0$ and the sum of squares is positive.
At $t=i$ a zero requires all $w_j=0$, $r\ne0$, so it is simple by the
nonzero derivative of $L$ along the circle. Order three has multiplicity
at most one by divisibility. This leaves $Q=L^e(D-1)^f$ with $e,f$
either zero or one, using reciprocity and positivity at one.

At $x=1$, $\sum w_j=-2(a+r)$ gives even $Q(1)$, forcing $e=1$ and
$Q(1)\in\{2,6\}$. At $t=i$ reduce $w_j/x=0$ and
$a=-(1+t)r/x$ modulo $1-i$ in $\mathbb Z[i]$. This gives even
$w_j(1)$ and $a(1)$. Thus $r(1)=\pm1$ by the norm and reduction
modulo four. Since $a(1)+r(1)$ is odd, exactly one $w_j(1)$ is
$\pm2$, giving $a(1)=0$ or $a(1)=h(1)$. Either choice kills
$[u]M'(1)v$. Derivatives add for the products in question.

I also checked realization of the six specialized lines. Use the
numbering in the rank-one example with $u=(12)(34)(56)$. To avoid a
wraparound generator, use $(R_iR_{i+1})^3/t^3$ for $i=1,2,3$.
Each consecutive pair of turnbacks has a four-dimensional sum of
images containing $u$. On it the cube acts by $t^3$ by the displayed
two-vector calculation in the proposal. The common kernel has first
two entries $-d,-d$ and all remaining entries one except $D-1$ on
$z_3,z_1,z_2$ respectively, as follows by reconnection. Conjugating
the three examples respectively by $R_3,R_1,R_5$ gives the other three
lines at one while preserving the fixed vector $u$.

## Rank two and the lift

With $F,C,H,R_0,E,T_n$ as in the proposal, direct multiplication gives
$CF=I$, $Cu=0$, $F^*G=(D-1)HC$. Thus $M=I+F(B-I)C$ preserves $G$
for $B^*HB=H$ and $\operatorname{rank}(M-I)=\operatorname{rank}(B-I)$.
The identity $t(t-1)(L+1)=t^3-1$ verifies the $H$-isometry of $R_0$
and gives its Laurent inverse by replacing $t(t-1)$ by its conjugate.

For $B=R_0T_nR_0^{-1}T_{-49n}$, put $P=R_0ER_0^{-1}$.
One independent rank check, by expanding in columns, is
$$
 \det(B-I)=(t^{2n}-1)(t^{-98n}-1)P_{11},\qquad
 P_{11}=L|t(t-1)|^2 .
$$
This is nonzero for every nonzero integer $n$. At $t=-1$ the two
twists are identities. The sole possible double pole of $M-I$ has
numerator $-\ell(B-I)N$, with $\ell=(2,1)$ and $N=(-1,1)^t$.
Here $\ell P N=49$, $\ell E N=1$ at $-1$, so the first derivative
vanishes too. At $t=1$ the $t$ derivative of $B$ is $-96nE$,
giving $[u]M'(1)v=48n$ in $x$ after division by $-D$. The row and
column parities of $F,C$ give the required matrix parity.

For the lift take $6\mid n$, $n\ne0$, and the modified product
$B=W_nJ_0W_{-7n}J_0T_{-42n}$. Its derivative at one is unchanged.
The six-strand correction has coefficient matrix
$A=F(B-I)H^{-1}F^*/(d(D-1))$. The simple factors $D-1$ and $L$
cancel because $t^{2n}=1$ at their roots. For $t=-e^\epsilon$,
write $B=I+\epsilon B_1+\epsilon^2 B_2+\cdots$. I get
$$
 B_1=2n\begin{pmatrix}48&48\\-96&-96\end{pmatrix},
 \qquad B_1N=0,\qquad \ell B_1=0.
$$
Indeed the two conjugate projectors at $-1$ are the outer products
of $(\pm2,3)^t$ with $(\mp4,3)$. Writing $H_0=H(-1)$ in the
$t$ variable, $\ell=N^t H_0$. The second-order isometry equation
paired with $N$ gives $2\ell B_2N=(B_1N)^tH_0(B_1N)=0$, since $H$
is even in $\epsilon$. As $H^{-1}\ell^t=N+O(\epsilon^2)$, we get
order three in $\ell(B-I)H^{-1}\ell^t$, order two for only one
singular index, and order one elsewhere. These are the exact orders
needed to cancel the powers of $d=(t+1)/x$. Monic Laurent division
after shifting clears the factors over the integers.

Multiplication of the zero-through diagrams inserts $dG$. Hence
$M=I+AdG$, and $M^*GM=G$ implies
$A+A^*+A^*dGA=0$ by invertibility of $G$ over the field. Applying the
same argument to the inverse gives the reverse product. Both identities
descend to the integral diagram algebra. Also $A(1)=0$. The modified
six-point matrix still differs from the identity by rank two, since
the plane factorization bounds the rank by two and the nonzero derivative
excludes ranks zero and one under the same parity and cap conditions.

On any consecutive three adjacent pairs of $v_b$, the shifted cap $u_b$
has two external legs if $b>3$. Joining those legs locally would
recover $u$, so each bottom diagram $j$ produces $c(j,u)-1$ closed
circles and the same external path. The correction vanishes by $AGu=0$.
For $b=3$ use $Mu=u$. The parity in larger widths follows by counting
circles after closing with $v_b$. Each planar reconnection changes
circle parity since the complementary wiring of the four ends is planar.
The base diagram $e_{vv}$ is three turnbacks, and each change of its
top or bottom toggles parity, matching the parity of $A_{ij}$.
Unitarity and the fixed cap give norm $d^{b-1}$ and closure one.
The padded $u$ derivative is still $48n$. In a braid derivative at
one, deleting one swap changes at most two pairs of the final matching.
The other adjacent pairs survive planar resolution, precluding that
coordinate, as in Note 28.

## Exact leading commutator test

Use $v=(12)(34)(56)$, $u=(23)(45)(61)$ and $z_1=(14)(23)(56)$.
At one write each singlet $s$ with odd endpoint first. In the unscaled
tensor model the diagram $e_{ij}$ acts as $ij^t$ on these tensor
vectors. This holds for $e_{vv}$ by three disjoint turnbacks, then
for every $e_{ij}$ by reconnecting its top and bottom. For $n=6$,
$B'_x(1)=-192nE$ and $F(1)(0,1)^t=q=z_1-u/2$. Thus the
first-order operator on a block equals $X=-192qq^t$.
The ordinary group commutator differs from the identity by
$(AB-BA)A^{-1}B^{-1}$, giving the proposed nested additive commutator
at order $k$ even with the varying diagram product.

For the unnormalized triplets of the proposal I find
$$
 \langle +,0,-|q\rangle=-1/2,\qquad
 \langle +,-,s|q\rangle=-3/2,\qquad
 (I\otimes\langle s,s|)q=(3/2)s .
$$
For example the first component gets one positive contribution from
$u$ and zero from $z_1$. In the second the respective contributions
before taking the combination are $-1$ and $-2$. In the last,
contracting $z_1$ leaves $2s$ and contracting $u$ leaves $s$.

For the output $(+,-)^{k-1},+,0,-$ only block $k$ can act last.
Every earlier block would then have final output $+,-,+$, of nonzero
weight. The last two input pairs of block $k$ are untouched singlets.
Contracting them leaves the singlet functional on the overlap, so the
next forced block ends in $+,-,s$. Continuing leaves exactly the
monomial $X_k\cdots X_1$ with coefficient one. Pairing the last
remaining singlet with itself gives two. The full result is
$$
 2^{b-2k-1}(-192)^k(-3/2)(-9/4)^{k-1}
 =2^{b-2k-1}288\cdot432^{k-1}.
$$

The braid comparison needs the variable tensor map because a fixed
specialized map need not intertwine the deformed letters. For the cup
matrix $S$ of the proposal, the cap $S/x$ gives loop $d$ and
$S^2=-xI$ gives the reconnection sign $-1$. If both endpoints are
left or both right the remaining indices occur in reverse order,
turning $-S^t$ into $-S$. Counting even left endpoints compensates
for precisely this sign. This establishes the intertwining over $R$.
At one the crossing is a swap, so equality on $v_b$ at order zero
requires a permutation preserving its matching by distinctness of
determinant products. Follow its wires even through differentiated
letters, factoring each altered gate as a swap times a two-site map.
An order-$k$ term touches at most $2k$ final pairs, including all
effects of varying the input cups. Scalars touch none. Every remaining
pair is a singlet up to sign. Thus the test annihilates that term and
also the order-$k$ contribution of the identity on the varying cups.
This proves the asserted failure of agreement modulo $(x-1)^{k+1}$.

## Evidence and limits

Running `python3 -I -B jones-moment-30/forward.py` gave derivatives
$48,96,-48$ for $n=1,2,-1$ and $288,-288,576$ for the lifts at
$n=6,-6,12$. The script checks sample Laurent identities in width six.
It does not compute the higher commutators. In a separate integer
tensor check I formed $p=2z_1-u$ on binary words and recursively applied
$X_j=-48pp^t$ and $[X_j,C]$ to the singlet product. At minimal widths
for $k=1,2,3,4$ the tested values were $288,124416,53747712,23219011584$.

The order result allows width to grow. It gives no all-orders family
at fixed width. The formal vectors deliberately fail braid realization.
No actual knot type is excluded, and detection, prime finiteness, the
comparison class, attainable crossing numbers, ranks and growth bounds
receive no further conclusion from this argument.
