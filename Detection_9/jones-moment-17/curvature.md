# A splitting formula and detection by the first two even terms at the determinant

Candidate for independent verification. [Target](target.md) at snapshot 9886e084 plus Notes 08–16. Here a knot is classical and $V_U=1$. Work with
\[
 C(K)=\left.\frac{d^2}{d\theta^2}\log|V_K(-e^{i\theta})|\right|_{\theta=0}.
\]
It is additive under connected sum and is the coefficient of $\theta^2$ in $|V_K(-e^{i\theta})|^2$ when $\det K=1$. All ordinary units have determinant one and $C=0$.

## Unrestricted four-point splitting

Take any sphere cutting a determinant-one knot in four points, with sides $T,W$. Define $P_T=H(T)/d$ as in [the Gram calculation](free.md), with $d=2\sin(\theta/2)$, $t=-e^{i\theta}=A^{-4}$, $A^2=-i e^{-i\theta/2}$, and put
\[
 X(T)=(1-P_T(0))/2 .
\]
Here $A^2=-i e^{-i\theta/2}$ gives $-A^2-A^{-2}=2\sin(\theta/2)$. We specify the limit below. Choose the two primitive longitude slopes of the sides as coordinate matchings $P,Q$, with $P$ the longitude of $T$. A longitude is the slope whose cap gives determinant zero. The two transverse closures $K_T=T\cup Q$, $K_W=W\cup P$ are knots of determinant one. Then
\[
 \boxed{\quad C(K)=C(K_T)+C(K_W)+2X(T)X(W).\quad} \tag{1}
\]
In particular on every cut of an ordinary unit, if both $X$ are positive then at least one transverse closure has strictly negative curvature. This is a sign test on actual, independently defined capped knots. Neither closure needs to be a summand or a unit. A fixed gluing specifies the two closures.

To justify the marking directly, take $I,E$ (through, cup-cap) and write a tangle as $aI+bE$. At $\theta=0$ its coordinate pair $(a,A^2 b)$ is integral up to common phase by resolving crossings. Indeed at $A^2=-i$ each switched smoothing changes its phase by a factor $\pm i$, and, among states without circles, the parity of the number of changes is determined by the output matching. The parity follows by closing with $I$ and using that each change alters the number of planar state circles by one. Reduced gluing at zero gives the cross sum of the two coordinates up to phase. Reflect the sign of the second coordinate on one side to read this as a determinant. Boundary twists and quarter turns act projectively by the ordinary integral shears and inversion, with the dual action across the gluing. They generate the slope group. Hence absolute determinant one makes the two lines primitive and of distance one and gives the stated markings. Equivalently see the Mayer–Vietoris and tangle discussion in [Note 11](../jones-moment-11/approximation.tex#L1295). In the coordinates $P,Q$, the first vector is $(a,b)$, the other $(e,c)$, with $|a(0)|=|c(0)|=1$, $b(0)=e(0)=0$. In particular the transverse closures have determinant one, hence one component (at $A^2=-i$ the bracket modulo the prime above two agrees up to phase with the mod-two component test at $A=1$).

Set $F=a+db$, $G=c+de$. Reduced gluing is $FG+(1-d^2)be$. Both $b/d$ and $e/d$ have finite limits, and $(b/d)/a,(e/d)/c$ have real limits. For instance $A^2 b/a$ is a rational function in $e^{i\theta}$ with real coefficients, vanishing at $1$, by the same state parity with one extra factor of $i$ per circle. It follows from $P_T=|a|^2+|b|^2+2\operatorname{Re}(\bar a b)/d$ that $\lim b/(dF)=-X(T)$, and similarly on the other side. Divide by $FG$ and take logarithms of moduli to get (1). The quotient is $1+\theta^2 X(T)X(W)+O(\theta^3)$. This is also the second order term of the two-shear calculation in Note 11.

## How the sign propagates

Use a trivalent tree of cyclic vertical stacks as in [branch.md](branch.md), permitting arbitrary changes of boundary markings between vertices. The leaves can be arbitrary tangles. Write $p=|a(0)|$ in the coordinates of a leaf where it meets the vertex. Write $u=-P(0)$ for a side. $P$ is invariant under marking changes by reflected gluing and extends to zero by the state parity argument, which gives $\operatorname{Re}(\bar a b)=0$ there. Every rational tangle has $P=1$. Putting $Y=|a|^2,\ Z=|a+db|^2$ gives $d^2P=Z-(1-d^2)Y$. Both $Y,Z$ multiply under stacking. Taking the limit yields
\[
 u_{12}=p_1^2p_2^2+p_1^2 u_2+p_2^2 u_1 . \tag{2}
\]
Two rational leaves with $p_i\ge2$ have $u_{12}=(p_1^2-1)(p_2^2-1)-1>0$. Appending a rational leaf with $p\ge2$ to a positive $u$ preserves positivity. Two positive children give positive output because both through coordinates cannot vanish at zero. In fact both vanishing would give the zero stacked vector at $d=0$ and therefore determinant zero for the whole knot. These statements allow arbitrary positive-$u$ input tangles.

Consequently in **any** ordinary unit, no cut with positive $u$ on both sides can have both of its transverse closures of nonnegative curvature. On a tree with all terminal $u>0$ or rational with $p\ge2$, every internal edge forces this negative curvature alternative. The same conclusion holds for a connected summand by multiplicativity. More generally, recursively splitting along four-point spheres and retaining the two transverse closures at each step gives an exact sum of terminal curvatures and twice the products in (1) at the actual cuts of the recursion. No claim of commutation of different orders is needed.

## The rational tree case

For any determinant-one knot assembled from rational tangles by sums, rotations and closure, either the knot is trivial or $C(K)>0$. This covers connected sums as well. Thus the ordinary Jones polynomial detects the unknot throughout this class. The consequence for unrestricted units excludes any nontrivial such summand, and does not assume that a counterexample is built this way.

Use induction on the number of rational leaves of the unrooted tree. Two leaves give a rational link and determinant one gives the unknot by rational tangle classification, since the two slopes are neighbors and the second matching can be untwisted relative to the first. With three or more leaves, a terminal $p=0$ gives $E$ and a terminal $p=1$ gives a vertical braid by the same classification. A braid is absorbed into an edge, decreasing the leaf count. The $E$ separates a connected sum of the opposite two branch closures. Both have fewer leaves than the original and determinant one, so apply induction and additivity. The geometric reductions are as in [branch.md](branch.md) but here at integral slopes by isotopy. Now all terminal $p\ge2$. For at least four leaves choose an internal edge with at least two leaves on each side. By (2) both $X$ are positive. Each transverse rational closure has fewer leaves (at least two replaced by one), hence nonnegative curvature. Equation (1) proves strict positivity. This leaves the following computation.

## Three rational leaves

Set $x=e^{i\theta}$, $s=d^2$, $v=1-s$. For each rational leaf set $\lambda=(a+db)/a$. In coordinates $(a,A^2 b)$ the vertical twist up to phase sends the second coordinate $c$ to $a+xc$. Thus $\lambda=1+(x-1)c/a$ gains the factor $x$. Swapping the two original entries sends $\lambda$ to $1+s/(\lambda-1)$. If the slope at zero is $r/p$ in the sense $c(0)/a(0)=r/p$, then
\[
 \log\lambda=i(r/p)\theta-(1-p^{-2})\theta^2/2+i\beta\theta^3+O(\theta^4),\quad |\beta|\le p/12 .
\]
The real quadratic term follows from $|\lambda|^2=v+s/Y$ by $P=1$. The symmetry $\lambda(-\theta)=\overline{\lambda(\theta)}$ follows from the shears or the state expansion. For $p=1$ a braid gives $\beta=0$. Vertical twists leave $\beta$ unchanged, so for $p\ge2$ first arrange $0<|r|\le p/2$. Under a swap from denominator $m$ and slope $z\ne0$ the new cubic coefficient is
\[
 \beta'=\beta/z^2+(z-5/z+(1+3/m^4)/z^3)/12 .
\]
This follows by substituting $1/(e^w-1)=1/w-1/2+w/12+O(w^3)$ in the swap and taking the logarithm. Apply this from the swapped smaller input $m=|r|$, $z=-p/r$. For $|z|\ge2$ the absolute value of the parentheses is at most $|z|$ since $1-5/z^2+(1+3/m^4)/z^4$ lies in $[-1,1]$. For $m=1$ the old coefficient vanishes. Otherwise the inductive bound is $(m^3/p^2+p/m)/12\le p/12$.

Also, $Y/p^2\ge1-p^2\theta^2/4+O(\theta^4)$ in the sense of Taylor coefficients. By vertical twists take $0<r<p$. The subtractive Euclidean construction from $(1,0)$ uses at most $p$ letters of the two positive shears of [free.md](free.md). The first coordinate up to phase is a Laurent polynomial in $x$ with nonnegative coefficients of sum $p$ and exponent range at most $p$. Its squared modulus divided by $p^2$ has second coefficient minus the variance of the exponents, at least $-p^2/4$.

For the three leaves set $D=\prod p_i$, $L=\sum 1/p_i^2$, $B=\sum r_i/p_i$, $R=\prod|\lambda_i|$. Closing their cyclic stack gives
\[
 |V|^2=\frac{\prod Y_i}{s}\left[(R-v)^2+2Rv(1-\cos(\textstyle\sum\arg\lambda_i))\right].
\]
Thus $|DB|=1$, so the denominators are pairwise coprime. Now $R=1-(3-L)\theta^2/2+O(\theta^4)$ and $\sum\arg\lambda_i=B\theta+\sum\beta_i\theta^3+O(\theta^5)$. Using $s=\theta^2-\theta^4/12+O(\theta^6)$ gives
\[
 C\ \ge\ D^2(1-L)^2/4 -D\sum p_i/6-\sum p_i^2/4-5/2+(1-B^2)/12 .
\]
After division by $D^2$ the first four terms are minimized at $(2,3,5)$ among the sorted admissible triples. Indeed $L<1$ there and each penalty decreases coordinatewise. At that triple they give $[(30\cdot539/900)^2/4-50-38/4-5/2]/900>0$. This finishes the induction.

The original conjecture and the question concerning $0<q<\infty$ remain open. The branch arguments are mathematical drafts. No priority claim is implied.
