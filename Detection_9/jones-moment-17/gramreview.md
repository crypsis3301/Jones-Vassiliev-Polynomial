# Verification of the four-point Gram argument

I read [the target](target.md) first and checked [the candidate](free.md) against snapshot 9886e084 plus local Notes 08–16. The global questions concern every oriented classical knot in $S^3$ with $V_U=1$, and whether the count $q$ of oriented nontrivial prime knots with $V=1$ can be finite and positive.

**Verdict.** The exclusion in [lines 23–55](free.md#L23) holds, with the advertised lower bound $784/625$ for the squared Jones modulus at a single point for all the indicated identifications. I found no gap in that implication. I give a further limitation below. Allowing a branch where both inputs are already stacks can defeat this lower bound even for knot gluings, and the Gram product test at that point can fail even at determinant one.

## Gluing and markings

Write $u=(a,b)^t$ in the vertical and cup-cap basis $I,E$. Closing two equal matchings gives two circles, closing different matchings gives one. With the unknot bracket one this gives $G=\left(\begin{smallmatrix}d&1\\1&d\end{smallmatrix}\right)$, $d=-A^2-A^{-2}$, and bilinear pairing $u^tGw$ after choosing compatible diagrams. In particular its modulus on $|A|=1$ is $|V_K(A^{-4})|$. Reflection conjugates coefficients. In the reflected double any change of marking on both copies cancels in the seam, and reflected framing factors cancel. Equivalently, writing $x=-A^{-4}$, a vertical half twist up to phase has matrix
\[
 B=\begin{pmatrix}1&0\\A^{-2}&x\end{pmatrix}
\]
because $1+dA^{-2}=x$. Direct multiplication gives $B^*G B=G$. Swapping coordinates also preserves $G$ and conjugates vertical twists to horizontal ones. These moves and their inverses cover twists along consecutive pairs of ends, hence the spherical braid action. Mirroring also leaves $H(u)=u^*G u$ unchanged since $G$ is real symmetric. Thus $H$ only depends on the unmarked piece at that $A$.

For $C=(\bar u,w)$ the diagonal entries of $C^*GC$ are $H(u),H(w)$ and the off-diagonal ones are $u^tGw$ and its conjugate. Taking determinants gives the exact identity
\[
 |V_K|^2=H(u)H(w)+(1-d^2)|\det C|^2.
\]
In particular a product above one excludes every unit gluing when $d^2<1$. The identity itself allows $d=0$, though the propagation below divides by $d$. For a connected sum with Jones polynomial one, each factor must be a Laurent unit. The knot value one and derivative zero at $t=1$ force that unit to equal one. These normalizations follow from the skein relation at one and its first derivative at a knot crossing, where the two-component smoothing has value $-2$. The exclusion applies to every summand.

## Rational estimate and constants

The $E$-closure has bracket $a+db$, so at $A_0=e^{\pi i/4}$ its determinant is $|a(A_0)|$. [Sikora, §5 and Proposition 26](https://arxiv.org/pdf/2005.08162#page=11) uses the same closure and bracket normalization. The rational classification used here follows from the bijection in [§2.1](https://arxiv.org/pdf/2005.08162#page=5) and [§6 and Corollary 19](https://arxiv.org/pdf/2005.08162#page=14). His variables are $[T]_\infty=a$, $[T]_0=b$ and $q_{\rm Sikora}=-A^4=x^{-1}$. His fraction at $q_{\rm Sikora}=1$ is $A_0^{-2}a(A_0)/b(A_0)$, exactly the ratio of the two entries of $(a,A^2b)$ there. This use only compares two rational tangles.

In these rescaled coordinates $B$ and the rotated inverse $S B^{-1} S$ with $S(a,b)=(b,a)$ become
\[
 U=\begin{pmatrix}1&0\\1&x\end{pmatrix},\qquad
 L=\begin{pmatrix}x^{-1}&1\\0&1\end{pmatrix}.
\]
At $x=1$ they are integral elementary matrices. Starting at a matching yields a primitive integral pair up to phase. For $p=|a(A_0)|\ge2$, choose the overall sign and apply $U^n$ to obtain $(p,r)$ with $1\le r<p$. No such twist changes $|a(A)|$ anywhere on the circle. The subtractive Euclidean algorithm lowers the maximum by at least one each time until $(1,1)$. Reversing it after the initial $U(1,0)^t$ costs at most $p$ letters $U,L$. This produces the same marked rational tangle up to framing by the cited classification. Both coordinate polynomials have nonnegative coefficients and each step extends the joint exponent range by at most one. The first coordinate sums to $p$ at $x=1$.

Let $M$ be the maximum $p$ over both finite constructions, $\theta=3/(4M)$ and $x=e^{i\theta}$. Take $A=e^{-i(\pi+\theta)/4}$, so $t=-x$ and $d=2\sin(\theta/2)>0$. Since $M\ge2$,
\[
 \frac7{10M}<\theta(1-\theta^2/24)\le d\le\theta,\qquad
 v=1-d^2\ge55/64>5/6.
\]
Centering the phases of the first coordinate puts all its terms within $p\theta/2\le3/8$ of the positive real axis. Hence
\[
 y=|a|^2\ge p^2\cos^2(3/8)\ge p^2(119/128)^2>(5/6)p^2,\quad
 y-1\ge(7/12)p^2 .
\]

Put $Y=|a|^2$, $Z=|a+db|^2$, $P=H/d$. Expansion gives $d^2P=Z-vY$. Both $Y$ and $Z$ multiply under stacking since $E^2=dE$. For rational $R$ we have $P_R=1$ by invariance from a matching, and $Z_R=d^2+vy_R$. Consequently a pair of rational factors has
\[
 -P=v(y_1-1)(y_2-1)-1
 \ \ge\left(\frac56\left(\frac7{12}\right)^2-\frac1{16}\right)p_1^2p_2^2
 =\frac{191}{864}p_1^2p_2^2>\frac15p_1^2p_2^2.
\]
After any change of marking, write $Q=-P>0$. Appending a rational factor gives $Q'=Q Z_R+vY(y_R-1)\ge Q(25/36)p_R^2$. Thus each side has $Q\ge16/5$ and the side containing $M$ has $Q\ge4M^2/5$. If $M$ first occurs later the bound there is even $(16/5)(25/36)M^2$. This proves
\[
 |V_K(-x)|^2\ge d^2Q_T Q_W
 \ge\frac{49}{100M^2}\frac{16}5\frac{4M^2}5
 =\frac{784}{625}>1 .
\]
The size hypothesis concerns $p$ in the stacking marking of each rational input. The intermediate changes of marking of the accumulated piece and the final gluing are arbitrary.

## Checks on the example

Take $R_j$ as in [the tests](free.md#L59). In the $I$-closure of $R_2R_{-3}$ the gluing is the ordinary trace pairing. Undo one quarter turn on the first box and the opposite quarter turn on the second. These rotations agree along the reflecting seam. The extra planar half turn on the second braid preserves it. This gives the trace of the two-braid of exponent $-1$, an unknot. Hence the closure bracket generates the unit ideal.

At $A_0$ the unscaled vectors up to phase are $R_j=(-ij,1)^t$ and $T=R_2R_{-3}=(6,i)^t$. The rotated vertical power $-6$ sends this to $(0,i)^t$. Pairing with its quarter turn gives modulus one at $d=0$. The two endpoint matchings are $E$ and $I$, so the result is a knot. This checks the two claims about the closure ideal and the determinant. It gives no certificate for the whole comparison class.

I also recomputed all 324 tests of [line 65](free.md#L65), with the braid vector $(1,(x^j-1)/d)$, the stack law $(a,b)(c,e)=(ac,ae+bc+dbe)$ and rotation by interchanging entries. The largest absolute change in $H$ was below $1.4\cdot10^{-9}$ in double precision. All squared pairings exceeded $H(T_M)^2$, which at $M=3$ was $24.9301721271$.

## What can fail at a branch

The loss suggested in [line 67](free.md#L67) can be approached with actual tangles and without creating an interior circle. Here the angle is still the one specified above. For two negative pieces $Q_i=-P_i>0$, multiplication gives
\[
 Q_{12}=\frac{Z_1Z_2+Z_1Q_2+Z_2Q_1+d^2Q_1Q_2}{v}.
\]
I first show that pure changes of marking can make $Z$ arbitrarily small on either negative piece, even when all the powers used must be multiples of a prescribed even integer $h>0$.

Set $s=\sqrt v$ and $z=(a+db)/(s a)$. Negativity gives $a\ne0$, $|z|<1$ and
\[
 Y=\frac{d^2Q}{v(1-|z|^2)},\qquad
 Z=\frac{d^2Q|z|^2}{1-|z|^2}.
\]
Vertical twists send $z$ to $xz$, and the coordinate swap acts by $F(z)=(s-z)/(1-sz)$. Since $\theta/(2\pi)$ is irrational, powers of $x^h$ are dense among rotations. The closure of the group of vertical and horizontal $h$-fold twists therefore contains all rotations about zero and their conjugates by $F$. These two circles generate a transitive group on the open disk. Indeed with $J(z)=-z$ the group contains $FJFJ=(FJ)^2$, where $(FJ)(r)=(s+r)/(1+sr)$ increases $0\le r<1$ towards one under iteration. Each such even iterate of zero is connected to zero by a path in the orbit, by varying the rotation angles. All radii below one occur and rotations give every argument. Thus the allowed pure words have dense orbits.

Fix odd $M\ge25$. Take two copies of $S_0=R_2R_{-3}$, quarter turn each so its endpoint pairing is $I$, then make independent pure changes of marking and stack them to form $B_0$. Take $W=R_2R_{-M}$, whose pairing is $E$. This stack and gluing have no internal loops and give a knot. As $|a(R_j)|=|(x^j-1)/d|\le |j|$, the pair formula gives $0<Q_{S_0}\le23$ and $0<Q_W<3M^2$. As both $Z_i\to0$,
\[
 H(B_0)H(W)\ \longrightarrow\ \frac{d^4}{v}Q_{S_0}^2Q_W
 \ <\ \frac{(3/4)^4(6/5)\,23^2\cdot3}{M^2}
 =\frac{385641}{640M^2}<1 .
\]
Thus some finite words already give a product below one. For such $B_0$, a further pure change on $W$ can make its disk coordinate approach $\overline{z(B_0)}$. The formula for $Y$ bounds both first coordinates in this limit, so $\det(\overline{u_{B_0}},w)$ tends to zero. The Gram identity then gives actual knot gluings with $|V_K(-x)|^2<1$. For these knots the same identity forces the Gram product below one on **every** four-point cut at this angle. This disproves extending the candidate's uniform lower estimate to the indicated branching construction.

**One can separately keep determinant one while the product is below one.** At $A_0$ use the integer pairs $(a,A_0^2b)$ up to phase. Each rotated copy of $S_0$ starts at $(1,6)$ and $W$ starts at $(2M,2-M)$, primitive since $M$ is odd. Use $h=2$ on the first copy to reach small $Z_1$ with pair $(a_1,b_1)$, where $a_1$ is odd. Use $h=2|a_1|$ on the second. Density still gives small $Z_2$, now with $a_2\equiv1\bmod |a_1|$. The integer pair of $B_0$ is
\[
 (c,e)=(a_1a_2,\ a_1b_2+a_2b_1).
\]
It is primitive since $\gcd(a_1,a_2)=1$ and both input pairs are primitive. Also $c$ is odd and $e$ even. Solve $c f+e g=1$ with $g$ even and $f$ odd by Bézout and adding a multiple of $(c,-e)$ to $(g,f)$. Mark $W$ to give $(g,f)$, possible since $U,L$ at $x=1$ generate $\mathrm{SL}_2(\mathbb Z)$. The parity of the pair remains $(0,1)$, hence the endpoint pairing remains $E$ because the elementary matrices modulo two permute the three matchings just as the associated half twists do. Gluing gives a knot with determinant $|c f+e g|=1$. Its Gram product stays below one. This last choice of marking need not give $|V_K(-x)|<1$. The argument shows near-vanishing of $Z_i$ suffices and does not assert exact vanishing.

## Scope against the target

[Note 11](../jones-moment-11/approximation.tex#L1268) gives a bound of sixteen unoriented unit types for a fixed pair unless its prime-growth conclusion holds. Here zero follows for the stated pairs without that alternative. [Note 10](../jones-moment-10/composition.tex#L780) and [Trial 26](../../Detection_7/jones-trial-26/forward.md#L14) provide context for the Gram form. None of those bounds or the [Note 16 wiring proposal](../jones-moment-16/operation.md) enters the proof.

The first missing global implication is that any putative nontrivial unit must contain an excluded cut, or satisfy some other condition forcing a contradiction. The branch example only limits this particular point and estimate. Neither it nor the determinant-one example in the candidate certifies passage of the [frozen tests](../jones-moment-16/target.md), including [Note 13's mixed-disk condition](../jones-moment-13/levels.tex#L925) on every summand. Hence no strict exclusion relative to that class has been proved here. There is no resulting change in attainable crossing numbers, total reduced mod-two Khovanov ranks, or bounds for the count of oriented prime unit types through $N$ crossings. Detection and the possibility $0<q<\infty$ remain unresolved.
