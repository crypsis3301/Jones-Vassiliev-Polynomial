# Review of gluing two fixed tangles

I read [the target](target.md) and the draft [algebra.md](algebra.md) beginning “At most 32 Jones-unit knot types from two fixed tangles”, then checked the argument against the adjacent Jones–Vassiliev checkout at `9886e08473f894aaa4a4941c458e15037a510631` and the local notes. This is an independent reconstruction after seeing the proposed proof. I use [Note 07, Theorem 1](../../Detection_8/jones-moment-07/detours.tex) as a dependency and check that its precise hypothesis holds in each invocation.

**Verdict.** The bound 32 is sound. I obtain the following sharpening, with an elementary intermediate bound 24 in §3.

**Claim.** Unless the fixed-rank prime count $\mathcal P$ of [algebra.md](algebra.md) holds, any two fixed two-string tangles in oriented balls yield at most **16 unoriented** Jones-unit knot types, hence at most **32 oriented** ones, under *all* orientation-reversing boundary identifications carrying endpoints to endpoints. When the punctured sphere is incompressible on both sides the bound 16 also counts relative mapping classes. The strengthening is a candidate proof from this review.

## 1. Coordinates and the original count

If a successful gluing exists, its double branched cover has trivial $H_1$ and $H_2$. Mayer–Vietoris identifies the first homology of the common torus with the direct sum of those of the pieces. Each piece has Euler characteristic zero, hence first Betti number at least one. The pieces have integral $H_1=\mathbb Z$ and the two boundary kernels form a basis. In particular each is primitive and they have distance one.

Mark those lines independently as $P=e_1$ and $Q=e_2$, after reflecting across the gluing sphere. Then $|\det(e_1,M e_2)|=1$, so an overall change of sign makes $M_{22}=1$. Determinant one forces $M_{11}=1+M_{12}M_{21}$. This is the product of two shears in the stated order. Half twists about the capped arcs realize the primitive shears, since the branched cover of a two-point disk is an annulus in which they lift to single Dehn twists. A nontrivial twist of the separating curve downstairs induces a nontrivial *even* shear. The draft's cutting argument thus shows the slope kernel fixing one point is trivial. The four translations exhaust the label ambiguity. A left translation may be absorbed in the first tangle before moving the first shear across by inverse transport.

Longitude filling has infinite first homology, so the corresponding link has determinant zero and two components. Therefore the actual strand matching is the longitude matching. After the two independent twists the two matchings remain distinct and their union is one cycle. Each twist is antiparallel. This last fact holds throughout the integer grid.

Using $\langle P,Q\rangle=1$ and $\langle P,P\rangle=\langle Q,Q\rangle=\delta$, division of the longitude closure by $\delta=-A^2(1-q)$ is legitimate after stripping common powers. Indeed its specialized value is zero at $q=1$, and changing the closure changes the exponent class by two modulo four. The longitude and transverse closures at $A=1$ are nonzero. In the two turnback decompositions the complementary summands pair with factor
$$
 \frac{\delta^{-2}-1}{(\delta-\delta^{-1})^2}
   =-\frac{1}{\delta^2-1}=\frac{q}{1-q+q^2}=h.
$$
Normalizing each half twist by the curl scalar on the turnback, the other eigenvalue is $q$ or $q^{-1}$. Reversing the integer coordinate when necessary gives exactly
$$
 F_{a,b}=fg+xgq^a+fyq^b+hxyq^{a+b}.
$$
For a successful marking $F_{a,b}=\epsilon q^k$. Here $\epsilon=(f+x)(1)(g+y)(1)$ is independent of the marking within one label choice, and each integer factor is $\pm1$. I call $(a,b)$ a point below. The argument bounds these monomial points.

For $xy\ne0$ two distinct points with the same $k$ differ in both coordinates. Subtract their equations. The factors $g+hyq^{b'}$ and $f+hxq^a$ are nonzero at $1$, so $\operatorname{ord}_1 x=\operatorname{ord}_1 y=r$. As in (I) of the draft, degree $r+1$ puts each such fiber on a single line with nonzero direction coordinates $u,v$. Three points force the quadratic coefficient in their line parameter at degree $r+2$ to vanish. For $r>0$ this gives $u=v$ by comparing with the line equation. For $r=0$ put
$$
 X=\frac{x(1)}{(f+x)(1)},\qquad Y=\frac{y(1)}{(g+y)(1)}.
$$
Then $uX+vY=u^2X+v^2Y+2uvXY=0$, giving $v/u=1-2X$ and $u/v=1-2Y$, both integral. Thus $u=\pm v$. In either case the equation is quadratic in $q^{uz}$ after clearing at most one power, with nonzero leading coefficient $hxyq^{a_0+b_0}$ or $xgq^{a_0}$. This excludes three points. This proof works across parities for **each fixed exponent**. The original bound follows since writhe after removing the twist contributions depends only on parity.

The finite search in the draft is valid. Top-degree ties give at most four axial and two diagonal lines. The axial equations are nonidentical by specialization at one after extracting $x$ or $y$. Each has at most one degree tie. The diagonals give at most three ties each. The bound ten is a bound on candidates per parity before equality checks.

If $x=0$ or $y=0$, every successful point supplies an entire free axis and there is at most one nonfree index per parity. Every step of two on a free axis is twisting on a disk meeting the knot twice with opposite signs. If its boundary bounds no disk in the knot complement, two successive points give exactly the hypothesis of Note 07. Otherwise that step is nugatory and preserves the type. This proves at most one type per parity per label unless $\mathcal P$ holds. On a sphere incompressible on both sides the separating circle injects by van Kampen and cannot bound such a disk, so no successful free axis remains. These arguments already give the improved 16 bound in the degenerate cases.

## 2. A constraint at the other specialization

Assume $xy\ne0$ from here on. Set $Z=x/f$, $W=y/g$. At $q=-1$ both ratios vanish and $f(-1),g(-1)\in\{1,-1\}$. In fact at $A=1$ crossing changes preserve the bracket, so each tangle specializes, up to sign, to its matching. This can also be checked on the two closures, whose specialized magnitudes are two and one, with the same crossing-change normalization. Define
$$
 \lambda=\left.\frac{d}{du} Z(-e^u)\right|_{u=0},\qquad
 \mu=\left.\frac{d}{du} W(-e^u)\right|_{u=0}.
$$

One useful arithmetic constraint is
$$
                4\mid X,\quad 4\mid Y. \tag{1}
$$
Here and below $X,Y$ are defined as in §1 even when one vanishes. To see this, take just the first side, with transverse planar cap. Its bracket after removing the variable curl is $f+xq^a$ up to a fixed monomial. Both $a=0,1$ give knots. Between these diagrams, after discarding the variable crossing, exactly one string of the original tangle has reversed orientation up to global reversal. Hence the internal writhe changes by $\pm4\ell$, where $\ell$ is the linking number of the two components of the longitude closure. The planar caps add no crossings. The derivative of a normalized knot Jones polynomial at $t=1$ vanishes. Consequently the logarithmic derivatives at $q=-e^u$, $u=0$, of $f+x$ and $f+xq$ differ by $\pm3\ell$ from the writhe change, using $A=e^{-u/4}$. Directly their difference is $2\lambda$.

For clarity, $4\mid\ell$ for a two-component determinant-zero link. At $t=-1$ the Jones skein relation specializes to the Conway relation at $z=-2i$ using $t^{1/2}=i$, with the same unlink values. The Conway polynomial of a two-component link lies in $\ell z+z^3\mathbb Z[z^2]$. The parity and absence of the constant term follow by resolving to unlinks. Its linear coefficient changes by one at a mixed crossing and is unchanged at a self crossing, proving the linking-number assertion. Evaluation at $-2i$ gives the divisibility. Thus $\lambda$ is even. Since $x(-1)=0$ and $f(-1)=\pm1$, the ordinary derivative $x'(-1)$ is even. Expand $x$ at $-1$ modulo four to get $x(1)\equiv2x'(-1)\equiv0\bmod4$. This works also for Laurent polynomials. Interchange sides for $Y$.

## 3. Two first derivatives and one second derivative

Use formal logarithms after dividing each nonvanishing series by its value at zero. Write $s=(-1)^a$, $t=(-1)^b$. At $q=e^u$, the first logarithmic derivative gives
$$
                 k=k_+ + Xa+Yb, \tag{2}
$$
because $h(1)=1$ and $h(e^u)=1-u^2+O(u^4)$. At $q=-e^u$, factoring out $fg$ gives
$$
                 k=k_- + s\lambda +t\mu. \tag{3}
$$
The constants $k_\pm$ are independent of the point. If $\lambda\mu=0$ there are at most two exponents and thus at most four points by §1. If $X=Y=0$ there is only one exponent. If exactly one of $X,Y$ vanishes, the orders in §1 differ so each exponent has at most one point. This leaves $\lambda\mu XY\ne0$.

The second logarithmic derivative at $q=-e^u$ vanishes, so $s\lambda a+t\mu b$ is fixed within each parity. Comparing with (2) and (3), the two lines are independent except possibly for two opposite parities. There are thus at most six points, giving **24** after the four label choices.

To improve this, suppose at least five points exist. One parity contains a pair. Change the sign convention for $s,t$ individually so that this pair has signs $(+,+)$. Formally multiply each of $Z(-e^u),W(-e^u)$ by the corresponding original sign and absorb it into the new signs $s,t$. The two linear equations for the double parity are dependent. The resulting series have the form
$$
  \alpha X u(1+\beta u+O(u^2)),\qquad
  \alpha Y u(1+\gamma u+O(u^2))
$$
for a common nonzero real $\alpha$. At $(+,+)$ and $(-,-)$ there are at most two points apiece. At each mixed sign there is at most one. In particular $(-,-)$ is represented.

## 4. The ellipse and cubic

At $q=e^u$, let $b_1,b_2$ be the logarithmic derivatives of $Z(e^u),W(e^u)$ at zero. These ratios are regular and nonzero there by (1) and $XY\ne0$. Set
$$
 \xi=a+b_1,\qquad \eta=b+b_2,\qquad C=X(X-1)>0,\quad D=Y(Y-1)>0.
$$
The second and third logarithmic derivatives of $F$ give a circle after rescaling the axes, and a cubic with no quadratic part. More explicitly there are constants $R>0,L_1,L_2,L_3$ such that every point satisfies
$$
 \begin{aligned}
 C\xi^2+D\eta^2&=R^2,\\
 C(2X-1)\xi^3+D(2Y-1)\eta^3+L_1\xi+L_2\eta+L_3&=0. \tag{4}
 \end{aligned}
$$
Indeed, with $P=Z(e^u)e^{au}$ and $Q=W(e^u)e^{bu}$, write
$$
 F=fg(1+P)(1+Q)
       \left(1+(h-1)\frac{P}{1+P}\frac{Q}{1+Q}\right).
$$
The last factor in logarithmic degree two contributes a constant, and in degree three an affine function. For $\log(1+P)$ apply the chain rule to $\log(1+Z(1)e^v)$ with $v=\xi u+c_2u^2+c_3u^3+\cdots$, $c_2,c_3$ fixed. Its first three derivatives in $v$ at zero are $X,-C,C(2X-1)$. This gives (4) by adding the corresponding formula for $Q$.

Put $A=b_1-\beta$, $B=b_2-\gamma$. Equations (2), (3) and the vanishing second logarithmic derivative at $q=-e^u$ read
$$
 \begin{aligned}
 X\xi+Y\eta &= l+\alpha(sX+tY),\\
 sX(\xi-A)+tY(\eta-B)&=d+\tfrac43 st\alpha XY. \tag{5}
 \end{aligned}
$$
The $4/3$ comes from $h(-1)=-1/3$ and the mixed product subtracted in the logarithm. Both equal-sign choices occur, so
$$
 l=XA+YB,\qquad d=\alpha(X+Y-\tfrac43 XY).
$$
Consequently the mixed-sign points, whenever present, are
$$
 (A,B)\ \pm\ \frac{\alpha}{3}(U,-V),\qquad
 U=3-4Y,\quad V=3-4X. \tag{6}
$$

Let $(m,n)$ be the midpoint of a pair with $s=t=\sigma$. Its chord direction is $(Y,-X)$ by (5). The ellipse gives $(X-1)m=(Y-1)n$. There is also a midpoint equation
$$
 (m-A)-(n-B)=\sigma\frac{\alpha}{3}(Y-X). \tag{7}
$$
To verify it, subtract the series $F/(fg)$ at $q=-e^u$ for the two points, which have the same exponent. Write their difference vector as $(\Delta\xi,\Delta\eta)$. The coefficient of $u^3$ is
$$
 \sigma\alpha X\Delta\xi(m-A)+\sigma\alpha Y\Delta\eta(n-B)
   -\frac{\alpha^2}{3}XY(\Delta\xi+\Delta\eta).
$$
Division gives (7).

## 5. Excluding five points for unequal $X,Y$

Write $S=X+Y$, $P=XY$, $\delta_0=X-Y$. If both equal-sign choices contain pairs, then their midpoints are
$$
       (Y-1,X-1)\frac{l+\sigma\alpha S}{2P-S}.
$$
Subtracting (7) for the two choices gives $S/(2P-S)=1/3$, since $X\ne Y$. Hence $P=2S$. This is impossible by $|X|,|Y|\ge4$ and $X\ne Y$, which give $S/P=1/X+1/Y<1/2$.

Thus the only configuration left has a pair at $(+,+)$, one point at $(-,-)$ and both mixed points. Let $(m,n)$ be the midpoint of the pair. The midpoint equations for the two chords are
$$
  (X-1)m=(Y-1)n,\qquad CUA=DVB. \tag{8}
$$
In addition
$$
 X(m-A)+Y(n-B)=\alpha S,\qquad (m-A)-(n-B)=-\alpha\delta_0/3. \tag{9}
$$
When $S=0$ these are incompatible. Assume $S\ne0$.

We use the sixth intersection of the ellipse and the cubic, counted with multiplicity. Put $z=\sqrt C\,\xi+i\sqrt D\,\eta$ on the circle $|z|=R$ and
$$
 c=\frac{2X-1}{\sqrt C}+i\frac{2Y-1}{\sqrt D}.
$$
Substitute $2\sqrt C\,\xi=z+R^2/z$, $2i\sqrt D\,\eta=z-R^2/z$ into the cubic and multiply by $8z^3$. This gives a sextic of leading coefficient $c$, zero coefficient of $z^5$, and constant term $\bar c R^6$. The five distinct known roots all have modulus $R$. The sixth must have modulus $R$ too. The sum of the roots is zero and their product is $R^6\bar c/c$.

Group the roots in three pairs, the first two being the chords in (8). For any chord with nonzero complex normal $N$, the product of its two endpoints is $R^2 N/\bar N$, by reflection across that normal through the center. This works even on a diameter. For the first two normals take
$$
 N_1=X/\sqrt C+iY/\sqrt D,\qquad N_2=\sqrt D\, V+i\sqrt C\, U.
$$
The sum of roots shows that
$N_3=\sqrt C(m+A)+i\sqrt D(n+B)$
is minus the third midpoint. Thus $\operatorname{Im}(cN_1N_2N_3)=0$ by the product of the roots. This equation is automatic if $N_3=0$, and remains valid for a repeated last pair. Expanding it gives
$$
 (4P-S)[V(m+A)-U(n+B)]
  -\frac{\delta_0}{(X-1)(Y-1)}
    [DV(n+B)+CU(m+A)]=0. \tag{10}
$$

For the elimination, rescale $m,n,A,B$ together by $3S/\alpha$. The rescaled values satisfy
$$
 \begin{gathered}
 m-A=H=3S-Y\delta_0,\qquad n-B=J=3S+X\delta_0,\\
 (m,n)=(Y-1,X-1)
 \frac{CUH-DVJ}{3(X-1)(Y-1)\delta_0}
 \end{gathered}
$$
by (8) and (9). Insert these in (10), multiply by $3(X-1)^2(Y-1)^2\delta_0$ and cancel $2\delta_0^2P(X-1)(Y-1)$. This gives
$$
       48P^2-110PS+43S^2+18P-21S=0. \tag{11}
$$
[ar11_factor.py](ar11_factor.py) verifies the polynomial expansion exactly by interpolation. Write $w=S/P$. Then $|w|\le1/2$, $|P|\ge16$. After division by $P^2$ the first three terms in (11) are at least $48-55+43/4=15/4$, while the remaining two have absolute sum at most $(18+21/2)/16<2$. This is impossible.

## 6. The symmetric case

When $X=Y$ the double pair has $a+b=a'+b'$. Subtracting the two equal values gives $W=q^{a'-b} Z$. Shift the integer coordinate $b$ by $a'-b$ so that the formula uses $W=Z$. The equation is now invariant under exchanging $a,b$. The monomial condition suffices for this symmetry. For the chosen pair in a single parity the signs agree on the two coordinates after this shift, since dependence of the two lines in §3 requires equal signs when the derivatives are equal. Choose the same sign change for both in §3, making the double pair positive. Then $A=B$, $b_1=b_2$ and $L_1=L_2$.

There are three distinct values of $v=(\xi+\eta)/2$ by (5), namely $A+\alpha,A,A-\alpha$. With $w=(\xi-\eta)/2$, the ellipse gives $w^2=R^2/(2C)-v^2$. Substitution into the cubic, using $\xi^3+\eta^3=2v^3+6vw^2$, gives a cubic in $v$ with no quadratic term and nonzero leading coefficient $-4C(2X-1)$. Its roots sum to zero, so $A=0$. For the mixed sign point (6) gives $w^2=\alpha^2(3-4X)^2/9$. For an equal-sign point its half-difference $p$ therefore satisfies
$$
                   (3p/\alpha)^2=(3-4X)^2-9.
$$
All shifts and $\alpha$ are rational, so the rational square root of this integer is integral. Two integer squares differing by nine have larger root at most five by factoring their difference. But $|3-4X|\ge13$. This contradiction proves the bound **four per label**, over all parities together.

## 7. Relative length and packing

I also checked the two auxiliary bounds in [algebra.md](algebra.md).

* The exponent intervals for columns and rows follow from $u+v\le a$ for the extreme state circle counts, including the disconnected case. Before shifts the width is at most $2a+2(u+v)$. The column adds at most two in $A$-degree, the row at most six. Dividing by four and rounding down even gives the column bound $e\le m_V$. At $q=1$ the vanished loop value gives the claimed $2^a$ height bound.
* A rising row always ends with strict dominance of coordinate one. A column rises precisely when its incoming first coordinate has full degree and then that coordinate retains full degree. Thus if $p+s<n$, the split just after $p+1$ leaves a right column whose first coordinate has full degree even at $p+s=n-1$. Equations (1) and (2) of the length proof follow, including under inversion and swap. A step covered by more than two delays is only possible if an entire pair already covers the word. A long run inside one delay gives a scalar eigenvector on that side by the displayed recurrences. Integer replacement preserves a signed monomial, and the resulting link value of absolute magnitude one at $t=1$ forces one component. With both parities yielding knots the complementary pairing is the cap pairing, giving opposite orientations. On a minimal diagram a nugatory disk would let one delete two crossings, while a nonnugatory one supplies Note 07. For an incompressible sphere each intermediate sphere in the collar has the same injection by isotopy.
* At the last prefix with weakly opposite signs the rotated row is a nonnegative integral vector up to sign. After the next letter, strict equal signs force weak opposite signs on the complementary column by the unit dot product. The prefix identity and reversed suffix identity work also with an empty segment at either end. The potential inequality in (3) follows by minimizing $(rx+y+x/\phi)/(x+y/\phi)$ over $0\le y/x\le1$, with minimum at $y=x$ for $r\ge1$. The two longer delays, one prefix and one suffix, can overrun a single-run allowance from both ends on at most one run. Splitting the word into segments does not introduce a second such run. With the initial omission on each segment the extra allowance $3L+1$ suffices. The resulting asymptotic inversion $m=\Omega(\sqrt{c\log(c+2)})$ follows from $c=O((m+2)^2/\log(m+2))$.
* In the packing argument the wedge identity is exact up to the choice of the sign of the quarter turn. The span of the right side is $d+\operatorname{span}\det(F_i,F_j)$, since multiplication by a nonzero scalar adds extremal degrees to both joint extremes. Equal exponents therefore force identical normalized columns. When $k_i<k_j$, the lower extreme is $k_i$ and the upper must exceed $k_i+n_j$, hence is exactly $k_j+n_i$. This proves the spacing and the stated count. At $A=1$ crossing changes leave the bracket unchanged, so identical strand pairings give proportional specialized columns. The determinant of distinct such columns is divisible by $1+q$.

I reproduced the output of `python3 -IB jones-moment-11/alg11_checks.py` and ran `python3 -IB jones-moment-11/ar11_factor.py`. Only the latter is an exact interpolation check of the new elimination.

**Scope.** These estimates concern each fixed pair of tangles. They give no global upper bound on how many pairs an arbitrary prime Jones unit may require as its crossing number grows. Neither unknot detection nor finiteness of prime exceptions follows. The use of Note 07 here is conditional on its stated theorem. This review does not independently reprove its rank and prime-count construction.
