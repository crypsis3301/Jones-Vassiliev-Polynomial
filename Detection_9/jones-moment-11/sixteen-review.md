# Independent check of the bound 16

I read [target.md](target.md), [algebra.md](algebra.md) and the proposed sharpening in [algebra-review.md](algebra-review.md), in that order. The adjacent Jones–Vassiliev checkout was at `9886e08473f894aaa4a4941c458e15037a510631`. I saw the candidate argument before reconstructing it. Below I use a different determinant calculation for the asymmetric case. It includes $X+Y=0$ without division by that quantity.

**Verdict.** The bound 16 holds conditional on the indicated use of [Note 07, Theorem 1](../../Detection_8/jones-moment-07/detours.tex). I checked the hypothesis of that theorem at the free twist axis and take its construction of prime knots and ranks as given. For clarity, write $\mathcal P$ for existence of fixed positive integers $a,b,d$ such that for each integer $k\ge2$ some rank $R_k$ supports at least
\[
  \frac{1}{bk}\binom{\lfloor (N-a-dk)/2\rfloor+k}{k}
\]
distinct unoriented prime knots of Jones polynomial one and crossing number at most $N$, at **every** integer $N\ge a+dk$. Rank means total reduced mod-two Khovanov rank. The rank may depend on $k$.

Under $\neg\mathcal P$, for **each** pair of fixed two-string tangles in oriented balls, all orientation-reversing endpoint-preserving identifications of the two boundary spheres together give at most **16 unoriented knot types** of Jones polynomial one. The identifications may permute endpoints. This gives at most 32 oriented types. If the separating punctured sphere is incompressible on both sides the bound 16 applies to relative gluing classes as well. The estimate for nonzero $xy$ below is unconditional.

## Recovering the grid and the exceptional axes

Assume a successful marking exists. The double branched cover has trivial integral first and second homology by determinant one and duality. Mayer–Vietoris identifies the homology of the separating torus in degree one with the direct sum of the first homologies of the two sides. Each piece has one torus boundary and Euler characteristic zero, hence positive first Betti number. Both groups are infinite cyclic and their boundary kernels form a basis of the torus homology. Independently mark these primitive kernels by $P=e_1$ on the first side and $Q=e_2$ on the second, accounting for the fixed orientation reversal in the reference gluing.

For each successful marking the slope matrix $M$ has determinant one and $|\det(e_1,M e_2)|=1$. Choose sign so $M_{22}=1$. Then $M$ is the product of the upper shear of parameter $M_{12}$ and the lower shear of parameter $M_{21}$. Boundary half twists along the two matched arcs lift to primitive shears on the torus. The slope ambiguity has order four. The four half-period translations of the pillowcase fix slopes and act transitively on the image of one point. A slope-kernel map fixing one point fixes the other three by the three partitions into pairs. It can be isotoped to preserve an essential separating circle by the pillowcase slope classification. Fixing its rim, the pure maps on the two resulting disks are full-twist powers, hence give a power of the separating twist on the sphere. The action on a transverse slope forces that power to vanish. Thus, after absorbing one of four translations into a side and transporting the upper shear to that side by inversion, it suffices to count a single grid of independent integer twists $a,b$ for each label choice.

Capping each side along its kernel gives a cover with infinite first homology, so the closure has determinant zero. A knot has odd determinant. Therefore these closures have two components, identifying both actual string matchings with their own longitude matchings. Each twist interchanges ends of the same string, so in a knot these ends have opposite directions. The matchings remain $P,Q$, hence every grid point gives a knot.

Put $q=-A^{-4}$ and $\delta=-A^2-A^{-2}$. On the first side use the longitude bracket divided by $\delta$ and the transverse bracket, denoting them by $f$ and $f+x$ after a common monomial shift. Use $g,g+y$ on the second. The two closure exponent classes differ by two modulo four, and the longitude bracket vanishes at $q=1$. Thus $\delta=-A^2(1-q)$ divides it after stripping the power of $A$ and the four quantities are integral Laurent polynomials in $q$. In the first side subtract $fP$ to obtain a vector orthogonal to $P$ with transverse pairing $x$. Its expression is $x(Q-P/\delta)/(\delta-\delta^{-1})$. The second side uses the exchanged formula. The complementary vectors with transverse pairing one pair with each other to give $-1/(\delta^2-1)$. After dividing each twist by its turnback curl and choosing coordinate signs, its complement eigenvalue is $q$. This gives
\[
 F_{a,b}=fg+xgq^a+fyq^b+hxyq^{a+b},\qquad h=\frac q{1-q+q^2}.
\]

If $x=0$ or $y=0$, the corresponding axis is free. In each parity of both indices the writhe outside the twist strips stays fixed, since the endpoint orientations are unchanged up to overall reversal. The curl factors already account for the variable contributions. Thus in each parity every successful point has the same $F$, and when just one axis is free there is at most one nonfree index by the formula. Here $f,g$ are nonzero by the specialization at $A=1$ below. Every step by two on a free axis gives another unit. Its twisting disk meets the knot twice with opposite signs. If its boundary bounds no disk in the complement, these two points satisfy the hypothesis of Note 07 and give $\mathcal P$. Otherwise the full turn is nugatory and preserves knot type. Applying this at each step gives at most one type per parity even with two free axes. Under incompressibility the punctured sphere injects on fundamental groups by van Kampen. The twisting circle is an essential two-two curve on a parallel copy, so no successful free axis occurs under $\neg\mathcal P$.

## Two specializations

Now let $xy\ne0$. Count all points with $F=\epsilon q^k$. This includes all units by the writhe formula and the common exponent class. At $q=1$, $\epsilon=(f+x)(1)(g+y)(1)$, so both integer factors are $\pm1$. At $q=-1$ take $A=1$. Changing crossings leaves the bracket unchanged, so straightening both strings gives the matching up to a common sign from curls. Thus $f(-1),g(-1)=\pm1$ and $x(-1)=y(-1)=0$.

Set
\[
 X=\frac{x(1)}{(f+x)(1)},\quad Y=\frac{y(1)}{(g+y)(1)},\qquad Z=x/f,\quad W=y/g.
\]
Write $\lambda,\mu$ for the derivatives at $u=0$ of $Z(-e^u),W(-e^u)$. I checked the key congruences $4\mid X,Y$ as follows. In a transverse closure of the first side, changing $a=0$ to $1$ reverses exactly one string's orientation up to global reversal. Excluding the twist itself, the writhe difference has magnitude $4|\ell|$ since the mixed crossing sum in the longitude closure is $2\ell$ and the planar caps add no crossings. Both transverse knots have normalized Jones derivative zero at one. With $A=e^{-u/4}$ and the twist curl removed, the difference of logarithmic derivatives of $f+x$ and $f+xq$ is therefore $\pm3\ell$, and directly it is $2\lambda$ up to sign.

For the determinant-zero two-component longitude closure the Jones skein relation at $t=-1$, $t^{1/2}=i$ gives the Conway value at $-2i$ by the same skein and unlink values. The Conway polynomial is $\ell z+z^3p(z^2)$ with integral $p$. Indeed the parity follows by skein reduction, and the linear term changes by one under a mixed switch and by zero under a self switch. Evaluation at $-2i$ thus gives $4\mid\ell$. Now $\lambda=-x'(-1)/f(-1)$ is even, giving $x(1)\equiv2x'(-1)\equiv0\pmod4$ by expansion of the Laurent polynomial at $-1$. The second side gives the other congruence.

Each exponent occurs at most twice. To see this, two distinct points with the same exponent differ in both coordinates, since the singly varying coefficients after extracting $x$ or $y$ have nonzero values at one. Subtract their formulas and expand near one. The orders of $x,y$ there must agree, say $r$, since each difference of powers has a simple zero. If $r>0$, degree $r+1$ places all points of that exponent on a line with nonzero direction components $u,v$ satisfying $A_0u+B_0v=0$, where $A_0,B_0$ are the nonzero leading coefficients of $xg,fy$. Three points force the quadratic coefficient on that line at order $r+2$ to vanish, giving $A_0u^2+B_0v^2=0$ and hence $u=v$. But along that diagonal the common-value equation is quadratic in one varying power of $q$ with nonzero leading coefficient from $hxy$. If $r=0$ the ellipse and first line below suffice instead. Different orders exclude any repetition.

Logarithmic differentiation at $q=e^u$ and $q=-e^u$ gives, respectively,
\[
 k=k_++Xa+Yb,\qquad k=k_-+s\lambda+t\mu,\qquad s=(-1)^a,\quad t=(-1)^b.
\]
Here $h(e^u)=1-u^2+O(u^4)$ and $h(-1)=-1/3$. If $X=Y=0$ there is a single exponent. If exactly one vanishes, the orders differ. When $XY\ne0$ and $\lambda\mu=0$ there are at most two exponents. Thus after the ellipse check the desired four-point bound only needs analysis when $XY\lambda\mu\ne0$.

## Repeated parities and chords

For $XY\ne0$, define $\xi=a+b_1,\eta=b+b_2$, where $b_1,b_2$ are the logarithmic derivatives at zero of $Z(e^u),W(e^u)$. These series are regular with nonzero constants since neither $X$ nor $Y$ is one. Put $C=X(X-1)>0$, $D=Y(Y-1)>0$. At $q=e^u$ set $p=Zq^a$, $r=Wq^b$. Factor
\[
 F=fg(1+p)(1+r)\left(1+(h-1)\frac{p}{1+p}\frac{r}{1+r}\right).
\]
The final factor contributes a constant to logarithmic degree two and an affine form to degree three. For the first variable the first three derivatives of $\log(1+Z(1)e^v)$ are $X,-C,C(2X-1)$ at $v=0$, with $v=\xi u+O(u^2)$ having all higher coefficients fixed. Likewise for the second. Thus vanishing of the two higher logarithmic derivatives yields
\[
 C\xi^2+D\eta^2=R^2,\qquad
 C(2X-1)\xi^3+D(2Y-1)\eta^3+L_1\xi+L_2\eta+L_3=0.
\]
Every fixed exponent lies on a line by the first derivative and this proves the remaining two-point assertion.

Suppose five or more points exist. One sign pair repeats. At $-e^u$ the second logarithmic derivative imposes a line with coefficients $s\lambda,t\mu$, so at the repeated pair it must be proportional to $(X,Y)$. Absorb the original pair of signs into the respective series and relabel that pair $(+,+)$. The two resulting series are $\alpha Xu(1+\beta u+O(u^2))$, $\alpha Yu(1+\gamma u+O(u^2))$, for common nonzero rational $\alpha$. Write $A=b_1-\beta$, $B=b_2-\gamma$ from here on. Equating the first derivatives and setting the second logarithmic derivative at $-e^u$ to zero gives
\[
 X\xi+Y\eta=l+\alpha(sX+tY),\qquad
 sX(\xi-A)+tY(\eta-B)=d+\tfrac43 st\alpha XY.
\]
In the second line the mixed logarithmic coefficient before rearrangement is $(h(-1)-1)st\alpha^2XY$. Each mixed sign has at most one point by independence, each equal sign at most two. Hence $(-,-)$ occurs too. Substitution for the two equal signs yields $l=XA+YB$, $d=\alpha(X+Y-4XY/3)$. The two possible mixed points are
\[
 (A,B)\pm\tfrac\alpha3(U,-V),\qquad U=3-4Y,\quad V=3-4X.
\]

For a repeated equal sign $s=t=\sigma$ write its midpoint as $(m,n)$ and endpoint difference as $(p,r)$. We have $Xp+Yr=0$. Subtraction of the ellipse values gives $(X-1)m=(Y-1)n$. Subtracting the cubics in **the expansion at $-e^u$ of $F/(fg)$** gives
\[
 0=\sigma\alpha Xp(m-A)+\sigma\alpha Yr(n-B)-\tfrac13\alpha^2XY(p+r).
\]
Here the common exponent makes the series identical. Dividing by $\sigma\alpha Xp$ gives
$(m-A)-(n-B)=\sigma\alpha(Y-X)/3$.

## Unequal parameters by a homogeneous determinant

Put $P=XY$, $S=X+Y$, $\Delta=X-Y\ne0$. If both equal signs repeat, their midpoints are
$(Y-1,X-1)(l+\sigma\alpha S)/(2P-S)$.
The denominator is nonzero since $|S/P|\le1/2$. Subtracting the two midpoint differences forces $S/(2P-S)=1/3$, or $1/X+1/Y=1/2$, impossible for unequal nonzero multiples of four. Thus five points require a double positive sign, a single negative sign and both mixed points.

On the ellipse use $z=\sqrt C\,\xi+i\sqrt D\,\eta$ and $c=(2X-1)/\sqrt C+i(2Y-1)/\sqrt D$. In the cubic substitute the real and imaginary parts via $z$ and $R^2/z$, then multiply by $8z^3$. The degree-six coefficient is $c$, degree five vanishes because the cubic has no quadratic terms, and the constant is $\bar c R^6$. Here $R>0$ because five distinct points occur. The five circle roots force the last root to have modulus $R$ by the product of roots. The sum vanishes.

For a chord on that circle with normal $N$ its endpoint product is $R^2N/\bar N$ by reflection through the line spanned by $N$. This holds on diameters and for a double endpoint using the tangent. For the repeated positive pair and mixed pair the normals can be taken as
\[
 N_1=X/\sqrt C+iY/\sqrt D,\qquad N_2=\sqrt D\,V+i\sqrt C\,U.
\]
By the root sum, $N_3=\sqrt C(m+A)+i\sqrt D(n+B)$ is minus the midpoint of the two remaining roots. If nonzero it is a normal for that chord. The product of all roots gives $\operatorname{Im}(cN_1N_2N_3)=0$, which is automatic when $N_3=0$.

Set $G=(X-1)(Y-1)(4P-S)$, $a_*=GV-\Delta CU$, $b_*=-GU-\Delta DV$. Multiplying out the imaginary part after clearing $(X-1)(Y-1)$ gives $a_*(m+A)+b_*(n+B)=0$. Combining both ellipse midpoint relations, the repeated pair's first derivative, its midpoint difference and this imaginary part gives a homogeneous system on $(m,n,A,B,\alpha/3)^t$ with matrix
\[
 M=\begin{pmatrix}
 X-1&1-Y&0&0&0\\
 0&0&CU&-DV&0\\
 X&Y&-X&-Y&-3S\\
 1&-1&-1&1&\Delta\\
 a_*&b_*&a_*&b_*&0
 \end{pmatrix}.
\]
Direct determinant expansion gives
\[
 \det M=-2\Delta^2P(X-1)(Y-1)
 (48P^2-110PS+43S^2+18P-21S).
\]
For $w=S/P$ in $[-1/2,1/2]$, $48-110w+43w^2\ge15/4$, and $|(18-21w)/P|\le(18+21/2)/16<2$. Thus $M$ is nonsingular, contradicting $\alpha\ne0$.

## Equal parameters

When $X=Y$, the repeated pair has the same sum of indices. Subtracting its two bracket identities gives $W=q^{a'-b}Z$. Shift the second index by $a'-b$ and use $Z$ on both axes. This bijective reindexing preserves the equal-parity repetition. Its two signs now agree by proportionality of the lines since the series derivatives agree. The sign adjustment can be made the same on both axes, yielding $A=B$, $b_1=b_2$ and $L_1=L_2$.

Write $v=(\xi+\eta)/2$, $w=(\xi-\eta)/2$. Then $v$ takes the three values $A,A\pm\alpha$. Substituting $w^2=R^2/(2C)-v^2$ into the symmetric cubic yields a cubic in $v$ of leading coefficient $-4C(2X-1)$ with no quadratic term. Its three roots sum to zero, hence $A=0$. The mixed point has $w^2=\alpha^2(3-4X)^2/9$. The circle now gives $(3w/\alpha)^2=(3-4X)^2-9$ for any equal-sign point. This rational square is an integer and therefore an integer square. Factoring the difference of squares nine gives larger root at most five, contradicting $|3-4X|\ge13$.

This excludes five points on a grid. Four choices of labels give 16 as claimed.

## Checks and limitation

Run `python3 -IB jones-moment-11/sx11_check.py` at the workspace root. The script independently expands the rescaled complex products and all 120 determinant terms in $\mathbb Z[X,Y]$. It checks both coefficients of the imaginary-part equation and all 27 nonzero terms of the expanded determinant. Separately it compares exact rational series coefficients at both specializations on 784 inputs, including negative indices and opposite, equal and unequal values of $X,Y$. These latter tests check formulas only. They impose no geometric realization assumption.

The estimate is uniform over relative markings of **one fixed pair**. No argument here bounds the number of tangle pairs needed for all prime units. Both global questions in [target.md](target.md) remain open.
