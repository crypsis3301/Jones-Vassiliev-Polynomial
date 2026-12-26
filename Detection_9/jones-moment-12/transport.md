# What a rational reduction can preserve

I worked from [the target](target.md), Jones–Vassiliev revision `9886e08473f894aaa4a4941c458e15037a510631` and Notes 08–11. The original question asks whether every classical knot in the three-sphere with normalized ordinary Jones polynomial one is the unknot. Call such a knot a unit. The following results do not assume that a least-crossing nontrivial unit is prime. They do not prove detection, finiteness of prime exceptions, or a strict new global exclusion against C2 plus the extra Note 05 tests.

My initial approach used the double branched cover to keep a shorter unit filling nontrivial. The common-color criterion in [Note 11](../jones-moment-11/geometry.md) need not work when the shorter knot is the unknot. Here I use the uniqueness of an unknot filling instead. The main additional result is that a particular obstruction to a third unit filling **cannot occur simultaneously on both sides of a unit gluing**. In fact only one compatible filling on the other side is needed.

## 1. A unit gluing with extra rational fillings

A tangle here consists of two strings in a ball, without closed components. Call it essential if the four-punctured boundary is incompressible in the tangle exterior. Rational fillings are classified by unoriented slopes in the double cover of the boundary. Count distinct slopes, even if the closed knots are isotopic. By a unit filling I mean a rational filling giving a unit knot. All endpoint comparisons below use the actual boundary identification in the given gluing.

**Theorem.** Suppose a unit knot is the union of essential tangles $T,S$. Suppose $T$ has two distinct unit fillings. Suppose $S$ has a unit filling with the same pairing of its four ends as the two actual strings of $T$. Then the prime growth conclusion of [Note 07, Theorem 1 and Corollary 2](../../Detection_8/jones-moment-07/detours.tex) holds. In particular for each $k\ge2$ some one reduced mod-two Khovanov rank occurs on $\gg_k N^k$ different prime units through minimum crossing number $N$ for all large $N$. The total prime unit count grows at least exponentially.

The same holds if either of these conditions replaces the assumption on $S$.

* $S$ has one unit filling of any pairing, and its longitude closure has linking number zero.
* $S$ has two distinct unit fillings of any pairings.

The algebraic assertion is unconditional on essentiality. In the situation of the theorem, at least one side has relative bracket equal, up to a signed monomial, to its rational longitude tangle. In particular a pair with two unit fillings each and both longitude linking numbers nonzero admits **no** unit gluing at any marking. The result covers mirrors. No common exterior drawing or complexity restriction is imposed.

### Coordinates and single-side inputs

I use the two independent twists of [Note 11, sections on the grid and two-twist polynomial](../jones-moment-11/approximation.tex) and the endpoint calculation in [Detection 4, Rational fillings with two unit endpoints](../../Detection_4/05-colors.tex). Here are the precise inputs and the parts needed without any hypothesis on prime growth.

A determinant-one filling gives an integral homology sphere upstairs. Mayer–Vietoris makes the tangle-cover homology infinite cyclic and the kernel on the boundary a primitive longitude. For a unit gluing the same argument says the two longitude slopes meet once. Filling by its longitude gives a two-component link, since the determinant is zero. Thus the longitude pairs the ends like the actual strings. Relative to a given unit slope $\mu$ and longitude $\lambda$, every determinant-one slope is $\mu+j\lambda$ for an integer $j$, choosing its sign appropriately. The slopes of even and odd $j$ give the two transverse pairings. They differ by a half twist on two ends of the same string.

Identify the two longitude markings independently with the two planar matchings $P,Q$, choosing a transverse unit filling on each side as index zero. For a unit gluing the relative slope matrix has bottom-right entry one after choosing the sign and absorbing the reference reflection. Thus it factors as two opposite triangular shears with integer parameters. They act as independent half twists on the two tangles. The four possible half-period translations fix every slope and can be absorbed in the marking. The resulting integers $a,b$ are the respective displacements of the other side's longitude from the transverse zero slopes, up to sign choices for the half twists. In particular $b$ is even precisely for the pairing condition on the selected unit filling of $S$.

Put $q=-t=-A^{-4}$ and $Q_6=q^2-q+1$. The two twist eigenvalues after removing the turnback curl are $1,q$ in an appropriate direction on each axis. Write the transverse bracket of $T$ after $j$ half twists, divided by its signed monomial at zero, as
$$
 P_j=f+xq^j,\qquad f+x=1.
$$
Write $g+yq^j$, $g+y=1$ for $S$. Here $f$ is the longitude closure bracket divided by the loop and the same monomial, and likewise for $g$. These are integral Laurent polynomials in $q$ since the longitude determinant vanishes. The reduced pairing of matchings has diagonal $\delta=-A^2-A^{-2}$ and off-diagonal one. The component complementary to $P$ is $(Q-P/\delta)/(\delta-1/\delta)$ on the first side, and similarly with $P,Q$ exchanged on the other. Their pairing is $-1/(\delta^2-1)=q/Q_6=h$. Thus a unit gluing requires
$$
 F=P_a+ D y=q^k,\qquad
 D=q^b(f+h x q^a)-P_a.                                      \tag{1}
$$
Indeed $h(1)=1$ gives $F(1)=1$, fixing the sign. At $q=-1$ we have $x(-1)=y(-1)=0$ by the actual pairings at $A=1$.

For $T$, changing from index zero to any odd index reverses one string up to simultaneous reversal. After removing the twist curls the exterior writhe changes by $\pm4\ell$ with $\ell$ the linking number in the longitude closure. Write $U=\pm3\ell$ with the sign giving this change of monomial in $t$. Thus a second unit at $m\ne0$ requires $P_m=t^{U(m\bmod 2)}$. If $x\ne0$, then $m$ is odd, $U\ne0$ and
$$
 x=\frac{1-q^U}{1-q^m},\qquad U=mX,\qquad
 X\in12\mathbb Z\setminus\{0\},\qquad \gcd(m,6)=1.       \tag{2}
$$
For the divisibilities, the determinant-zero longitude has $4\mid\ell$ by the Conway polynomial at $2i$ as in Note 11. Hence $U$ is even and $t^U=q^U$. Integrality gives $m\mid U$. To exclude $3\mid m$, at $t=e^{\pi i/3}$ one then has $q^m=1$ and $x=U/m\ne0$. The index two knot, of determinant one, would have nonreal Jones value $1+(q^2-1)U/m$, contrary to the Lickorish–Millett evaluation used in [Detection 4, One rational replacement from the unknot](../../Detection_4/03-primes.tex). This calculation is prior to any use of a growth assumption.

The exponent in (1) is
$$
 k=p U,\qquad p=a\bmod 2\in\{0,1\},                         \tag{3}
$$
if $b$ is even or the second longitude linking number vanishes. For example take logarithmic derivatives at $q=-e^u$, $u=0$, of
$$
 F=P_a(1+(q^b-1)y)+(h-1)xyq^{a+b}.
$$
The last term has order at least two. The first factor contributes $pU$ by (2). The second contributes zero for even $b$, and for odd $b$ when the second linking number is zero, by the same writhe change and the vanishing knot Jones derivative at $t=1$.

### Laurent estimate for a single compatible filling

Suppose $x\ne0$ and (3) holds. I prove $y=0$. By interchanging the two chosen endpoints on $T$ if necessary take $m>0$. Reflect the whole diagram to arrange $b\ge0$, then relabel the endpoints on $T$ again if needed. Relabeling on $T$ only changes the first index, since $b$ measures the longitude of $T$ against the zero slope of $S$. Let $A_0=pm$. Equations (1)–(3) give
$$
 Dy=x(q^{A_0}-q^a).                                        \tag{4}
$$
If $b=0$ then $D=(h-1)xq^a$ and $h-1=-(q-1)^2/Q_6$. The right side has only a simple zero at one unless $a=A_0$. Hence $a=A_0$ and $y=0$. If $b>0$ then $D$ has derivative $b$ at one, so $a=A_0$ again implies $y=0$.

Take $b>0$ and $a\ne A_0$. Write $W=|U|-m\ge11m$ for the span of $x$, and let $\operatorname{sp}$ denote Laurent span. Since $Q_6$ divides $x$, $D$ is Laurent integral. Every nonzero root of $x$ is simple. Apart from the two roots of $Q_6$, at such a root $D=q^b-1$. Equation (4) therefore gives
$$
 \operatorname{sp} y\ge W-b-2.                              \tag{5}
$$

For the opposite estimate set $G=1+q^m+\cdots+q^W$. Write $x=\rho G$ with $\rho=1$ for $X>0$ and $\rho=-q^U$ for $X<0$. The lowest and highest exponents of $f/\rho$ are $L,W+H$ with
$$
 (L,H)=(m,0)\quad(X>0),\qquad (L,H)=(0,m)\quad(X<0).
$$
Both extreme coefficients are $-1$, and $f/\rho+q^HG=\pm1$. Notice $a\ne L$ since $L$ equals zero or the odd number $m$, both excluded by $a\ne A_0$. I claim
$$
 \operatorname{sp}D\ \ge\ W+b-2+\max(H,a-1)-\min(L,a).     \tag{6}
$$
Indeed
$$
 D/\rho=(q^b-1)f/\rho+(hq^b-1)q^a G.
$$
The low exponent is $\min(L,a)$. For $b\ge2$ the high exponent is $W+b+\max(H,a-1)$ unless $a=H+1$. In this tie use
$$
 D/\rho=\pm(q^b-1)+q^H G(q-1)(q^b-Q_6)/Q_6 .
$$
The second term has high exponent $W+H+b-1$ for $b>2$ and $W+H$ for $b=2$, both greater than $b$. For $b=1$ instead use
$$
 D/\rho=(q-1)(f/\rho+q^aG/Q_6).
$$
Its high exponent is $1+W+\max(H,a-2)$ unless $a=H+2$. In that tie the parenthesis is $\pm1+q^H G(q-1)/Q_6$, giving high exponent $W+H$ for the product. This verifies (6) including the possible cancellations.

Span additivity in (4) now gives
$$
 \operatorname{sp} y\le |A_0-a|+2-b-\max(H,a-1)+\min(L,a)
                       \le m+3-b .
$$
The last inequality follows by considering $a<0$, $0\le a\le m$, and $a>m$. This contradicts (5) since $W\ge11m$. Thus $y=0$ as claimed. In fact $a=0$ or $m$.

If $S$ has two unit fillings and $y\ne0$, (2) on that side makes their indices opposite parities. Choose the even displacement relative to the gluing to recover (3). If $y=0$ or $x=0$ the algebraic conclusion already holds.

### Returning to actual knots

When $x=0$ the decomposition gives the bracket of $P$ up to the normalization monomial, and similarly for $y=0$. All full twists of the corresponding longitude pair in the given gluing preserve unity. Their strands have opposite directions since they belong to one arc on that side. The separating curve enclosing these two ends is essential in the four-punctured sphere and injects in the knot exterior by incompressibility on both sides and van Kampen. A crossing circle is a push-off of this curve, so it cannot bound a disk there. This is precisely the hypothesis of Note 07. This proves the theorem. If the other side is a rational filling giving the unknot, incompressibility of both sides is unavailable. In that case one nontrivial and one trivial endpoint already ensure the full-twist family is non-nugatory when all indices are units, since at most one slope gives the unknot.

## 2. A strict crossing decrease or an explicit obstruction

This part addresses a **single** proposed cheaper rational replacement. It uses the original knot itself, without a primeness assumption, and does not require the complementary tangle to be essential. The existence of such a replacement is not established.

Use one planar disk chart for rational slopes. Give the two crossingless axes height zero, and any other primitive $(p,q)$ the sum of partial quotients for $|p|/|q|$ by the ordinary Euclidean algorithm. This is the crossing count of the standard rational drawing in the chart. Only this upper bound on the cost of a replacement is needed. Suppose a nontrivial unit $K$ has a crossing-minimal drawing with exterior $E$ of $n$ crossings and standard rational tangle $\alpha$ of height $r>0$. Suppose $\beta$ is any slope of height below $r$ making a unit. Write $C=c(K)=n+r$, $d=\Delta(\alpha,\beta)$ for the distance, and $l$ for the height of the homological longitude of $E$.

**Dichotomy.** Either there is a nontrivial unit with fewer than $C$ crossings, or $E(\beta)$ is the unknot, $K$ is prime, and one of the following statements holds.

1. Every determinant-one filling is a unit. The slope $\beta$ is the unique cheaper determinant-one slope. We have $d=1$ and either $l=r+1$ or $l=0,r=1$. The full prime growth conclusion of Note 07 holds.
2. There are exactly two unit slopes, $\alpha$ and $\beta$. The signature has $|\sigma(K)|=8dv$ for an integer $v\ge1$, and $\gcd(d,6)=1$. In this case
   $$
   C\ge |U-d|-d+1+r-l,\qquad |U|=3|\sigma(K)|/2,
   $$
   using the endpoint labeling with $m=d>0$. For $d>1$ in particular
   $$
   C\ge\tfrac32(|\sigma(K)|-d+1)\ge(21d+3)/2 .
   $$

Thus a cheaper rational unit filling at **even** distance always gives strict descent, perhaps through a different lower-cost slope. For arbitrary distance $d>1$ the same conclusion holds if $3\mid d$, if the signature is zero, or if $2C<21d+3$. In the first alternative there is actual descent on the indicated crossing budget. The growth conclusion alone in case 1 does not contradict crossing minimality.

**Proof.** If $E(\beta)$ is nontrivial it itself works. Otherwise, the cover of $E$ is a knot exterior in the three-sphere, obtained by removing the filling core. Its surgery knot is nontrivial, since a solid torus gives only the three-sphere at determinant one and the Smith theorem would make $K$ trivial. At most one rational slope gives the unknot by the [two-filling theorem used in Trial 11](../../Detection_5/jones-trial-11/band.md). Any other determinant-one knot filling is prime by the surgery argument in [Trial 22 C, final section](../../Detection_7/jones-trial-22/c.md). Indeed a composite knot would have reducible double cover and such surgery would have a nontrivial lens summand, impossible in an integral homology sphere. In particular every unit slope other than $\beta$ automatically preserves nontriviality, regardless of the color action.

Use the one-side calculation of Section 1. If $x=0$ all indices give units. If the unknot index is zero, index two is nontrivial by uniqueness. This exhibits a non-nugatory full twist as required for Note 07. If $x\ne0$, all even indices except the designated even endpoint are excluded by $P_j=1+x(q^j-1)$. All odd endpoints require the identical $P_j=q^U$, so there is just one. Formula (2) and the signature calculation of [Detection 4, Rational fillings with two unit endpoints](../../Detection_4/05-colors.tex) give the stated signature and distance. That signature computation only uses the two endpoints and the singular longitude form. Its absolute change is twice the absolute linking number, and one endpoint here is the unknot. Since the longitude link has nonzero linking number, its diagram is connected. Its bracket, up to a monomial, is $\delta f$ with $f=(q^U-q^d)/(1-q^d)$. Its span is therefore $|U-d|-d+1$, at most the $n+l$ crossings of the longitude closure by the connected state bound.

For the crossing costs consider all Farey neighbors of the longitude, precisely the determinant-one slopes. If $l=0$ they are indexed by $j\in\mathbb Z$ with costs $|j|$ and distances $|i-j|$. Otherwise let the two Farey parents be $u,w$, signed so the longitude is $u+w$. Their heights are below $l$, with maximum $l-1$. Every neighbor is
$$
 u+j(u+w)\quad\text{or}\quad w+j(u+w),\qquad j\ge0 .
$$
This follows by expanding a primitive neighbor in the basis $u,w$. The two coordinates differ by one. The costs for $j\ge1$ on either side are $l+j$ by repeated Farey insertion. For the height rule start with the axes in the chosen quadrant and insert their sum, then keep the subinterval bracketing the target. The two coefficients of the target in the bounding basis update by subtracting the smaller from the larger, until they are $(1,1)$. Thus the insertion number is its Euclidean height and the later parent was inserted one step earlier.

Consequently if $\beta$ is the only cheaper neighbor, the nonaxis case forces $\alpha,\beta$ to be the two parents, with $r=l-1$, $d=1$. At an axis the only possibility is $r=1$ and $d=1$. In every other case with $x=0$, select a second cheaper neighbor. It gives a Jones unit by the formula, a nontrivial knot by uniqueness of the unknot slope, and at most $n+r-1$ crossings by construction. For $d>1$ put $k=r-l$. We have $k\ge1$ and $d\le2k$ since the two parent rays have initial distance one and a cheaper index is at most $k-1$ on either ray. At an axis the bound is $2k-1$. In the nonzero $x$ case $d$ is odd so $k\ge(d+1)/2$. Substitution in the span bound proves the claim.

**Cost checks.** Without any knot realization, the unique cheaper cases are sharp for the height argument. Take longitude $(2,1)$ with parents $(1,0),(1,1)$ and take the latter as $\alpha$. Their heights are $0,1$ and every other neighbor costs at least three. Likewise longitude $(1,0)$ admits only $(0,1)$ below cost one. The calculation in [tr12check.py](tr12check.py), run with `python3 -IB tr12check.py`, checked 114 instances with a unique cheaper neighbor. It also checked the degree and span bounds of (4)–(6) in 7,904 cases with $m=1,5,7,11$ and $X=\pm12,\pm24$, including both cancellation regimes. These checks concern arithmetic only.

## 3. Independent algebraic check when both sides have two unit fillings

Here is a second derivation of the exclusion of two nonzero coefficients in that case. It avoids all Laurent degree comparisons. Write $(m,X,U)$ for the first parameters and $(n,Y,V)$ for the second, so $U=mX$, $V=nY$. Put $s=(-1)^a$, $t_0=(-1)^b$, $p=(1-s)/2$, $p'=(1-t_0)/2$, $A_1=a-pm$, $B_1=b-p'n$. The two logarithmic derivatives of (1), first at $q=e^u$ then at $q=-e^u$, give
$$
 XA_1+YB_1=0,
$$
$$
 X(X-1)a(a-m)+Y(Y-1)b(b-n)=-2XY,
$$
$$
 s U A_1+t_0 V B_1=-\tfrac23 s t_0 U V .
$$
Indeed the first derivatives give $k=Xa+Yb=pU+p'V$. For the second derivative of $\log P_a$ the two values are $-X(X-1)a(a-m)$ and $-sUA_1$ by (2). The correction from $(h-1)xyq^{a+b}$ uses $h(e^u)=1-u^2+O(u^4)$, $h(-1)=-1/3$, $x(-e^u)=-Uu/2+O(u^2)$ and the corresponding expansion for $y$.

Let $z=XA_1=-YB_1$. Then $3(t_0m-sn)z=-2UV$. At a primitive root $q=e^{i\theta}$ of order $|U|$, $x=0$ so $|1+(q^b-1)y|=1$. Subtracting one from the squared magnitude gives
$$
 \frac{4\sin(V\theta/2)\sin(b\theta/2)
 \sin((V-n)\theta/2)\sin((b-n)\theta/2)}{\sin^2(n\theta/2)}=0.
$$
The denominator does not vanish since $n$ is odd, and $V-n$ is odd. If $U$ does not divide $V$, either $U\mid b$ or $U\mid b-n$. Parity gives $U\mid B_1$, impossible since substituting $z=-YB_1$ in the equation for $z$ then forces $3\mid 2n$. Swap the sides to obtain $|U|=|V|$. It follows that
$$
 |A_1/m|=|B_1/n|=2|U|/(3|t_0m-sn|)\ge4,
$$
as $|X|,|Y|\ge12$. Now $a(a-m)=A_1(A_1-sm)\ge3A_1^2/4$ and likewise for $b$. Hence the left side of the second equation is at least $22 U^2$, whereas the right side has absolute value at most $2U^2$. This confirms the exclusion.

## Remaining step

A least-crossing counterexample supplies neither the second unit slope in Section 2 nor the unit fillings of both essential sides in Section 1. The [overlapping-cut examples](adverse.md) illustrate the risk of inferring a cheaper unit solely by working with exact identities on one diagram. Even if a cheaper rational replacement is found, a distance-one move to the unknot in the unique cheaper case, or the two exceptional unit endpoints above, can still evade the strict descent proved here. I have no way to force an eligible move from the one unrestricted input. The topology, equalities and cost bounds here concern the specified additional fillings only.

## 4. One compatible filling on each side

There is also a weaker conclusion requiring only one unit filling on each side. In the coordinates of Section 1 suppose the gluing itself gives a unit and both $a,b$ are even. Equivalently each chosen filling pairs the ends as the actual strings in the opposite ball. Write $X=x(1)$, $Y=y(1)$ without assuming (2).

Unless one side has scalar longitude bracket, **all** of $a,b,X,Y$ are nonzero. Moreover $aX+bY=0$. Put $N=|a|+|b|$, $\epsilon=1$ for $ab>0$ and $\epsilon=0$ otherwise. Then there is the exact span constraint
$$
 \operatorname{sp}x+\operatorname{sp}y
 = 2\left|\frac{(ab-1)X}{b}\right|-N+2\epsilon
 \ \ge\ 2N .
$$
Thus for essential sides a zero displacement on just one side, or a zero of just one complementary coefficient at $q=1$, is enough to force Note 07 growth. This supplies no displacement-zero or vanishing assertion about an arbitrary cut.

**Proof.** Even displacements imply $k=0$ by logarithmic differentiation at $q=-e^u$, since $x(-1)=y(-1)=0$. Write
$$
 A=q^a-1,\quad B=q^b-1,\quad R=hq^{a+b}-q^a-q^b+1 .
$$
Equation (1) becomes $Ax+By+Rxy=0$. Assume $x,y$ are both nonzero. If $b=0$, division by $x$ gives $A+(h-1)q^a y=0$. The second term vanishes at least twice at one, forcing $a=0$ and then $y=0$, impossible. Thus $a,b\ne0$ by symmetry. First derivatives at one give $aX+bY=0$.

The polynomials $x,y$ are divisible by $Q_6$. In fact in the normalized matching decomposition $x=(\delta-1/\delta)c$ with $c$ the coefficient of $Q$ in the normalized first tangle. At a primitive sixth root of $q$ one has $\delta^2=1$, so this vanishes. Hence
$$
 D_x=B+Rx,\qquad D_y=A+Ry
$$
are Laurent polynomials. They satisfy $D_xD_y=AB$ by the equation. Each has a simple zero at one since $R(e^u)=(ab-1)u^2+O(u^3)$. Each has all nonzero roots on the unit circle. A real Laurent polynomial of this kind is reciprocal up to a sign and monomial, since conjugation pairs reciprocal roots. If $c_D$ is the midpoint of its extreme exponents, then $e^{-c_Du}D(e^u)$ is odd for a simple root at one. Consequently
$$
 c_{D_x}-c_B=\left.\frac{d}{du}\log(D_x(e^u)/B(e^u))\right|_{0}
            =(ab-1)X/b=:p_0,
 \qquad c_{D_y}-c_A=-p_0.
$$
Here $c_A=a/2$, $c_B=b/2$, and both ratios have limit one.

As $|a|,|b|\ge2$, the span of $Q_6 R$ is $N+2-\epsilon$ by inspecting the extreme terms. Thus $\operatorname{sp}(Rx)=N-\epsilon+\operatorname{sp} x>N$. If $X=0$, the centers of $D_x$ and $B$ agree. Both spans are at most $N$ by the product identity, so their difference cannot have span above $N$. This proves $X,Y\ne0$.

By the divisibility proof of [Note 11, Free directions and arithmetic](../jones-moment-11/approximation.tex), $X,Y$ are multiples of four. Indeed $x(-1)=0$ and $x'(-1)$ is even by the writhe change and divisibility of the longitude linking number by four. Taylor expansion modulo four gives $x(1)\equiv 2x'(-1)$. Now
$$
 |p_0|\ge 4\max(|a|,|b|)\,|1-1/(ab)|\ge 3N/2 .
$$
The extreme support intervals for $D_x$ and $B$ are disjoint, since the sum of their half spans is at most $N$. Thus
$$
 N-\epsilon+\operatorname{sp} x
 =|p_0|+(\operatorname{sp}D_x+|b|)/2 .
$$
Add the analogous formula for $y$ and use $\operatorname{sp} D_x+\operatorname{sp}D_y=N$ to obtain the claim.
