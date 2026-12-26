# Review of the mixed invariant and its exponent test

I checked [the target](target.md), [interaction.md](interaction.md), the disk formula in [explore.md](explore.md), the local-knot calculation in [torus.md](torus.md), and [Paper XI, lines 463–475](../jones-moment-30/third-color.tex#L463-L475). I received the proposed nonmonic and cyclotomic extensions separately. My assessment covers the deductions from those formulas. The original target is whether every classical oriented knot in the three-sphere with normalized $V=1$ is trivial. The immediate case concerns genus-one surfaces with $\Delta=1$ and what the ordinary unit implies for the boundary's reduced zero-framed third color.

**Verdict.** The mixed invariant, the necessary tests, and the finite algorithm in the supplied note check out. I also checked the extension as incorporated into interaction.md. It gives an effective classification by finite sets and full two-sided arithmetic progressions for the stated Laurent polynomial problem at fixed $R\ne1$. No topological sufficiency of the resulting arithmetic tests follows.

## Reconstruction

The skew part of the Seifert matrix is unimodular. With determinant zero, its rank-one factorization $k uv^t$ with $u,v$ primitive satisfies $|k\det(u,v)|=1$. Quarter-turns of $u,v$ therefore give the two primitive kernel slopes forming a basis. The slope classification on a one-holed torus makes the unoriented curves intrinsic to the surface. In the notation of interaction.md, the disk calculation uses $D_{\rm disk}=d$ and $d_{\rm disk}^2=d+1$. Solving its formula at the first power for the mixed term gives
\[
 N=A+B-1-(d+1)(V-1)/d=(1+q^2)T-q^2 C.
\]
Independently the last local insertion formula in torus.md gives
\[
 dN'=1+d(Aa+Bb)-(d+1)V'=ab[1+d(A+B)-(d+1)V]=abdN .
\]
Thus $N/(AB)$ is invariant under these insertions. Actual colors are nonzero by their value at one. For actual $X,Y$ the boundary is a unit exactly when $RXY=X+Y-1$. At $R=1$ this reduces to $(X-1)(Y-1)=0$. At $R\ne1$ either equality $X=1$ or $Y=1$ would force the other color to vanish.

The two Habiro differences are $(q-1)^2(q^2+q+1)/q^2$ and $D=q^{-3}(q^2-1)^2(q^2+1)$. Thus $N$ is integral Laurent with $N(1)=1$ and both core colors are one modulo $D$. Canceling factors from $N/(AB)$ leaves coprime $P,Q$ with values one after a common sign choice. They are primitive, and $Q\mid AB$ forces $\gcd(Q,D)=1$. A solution satisfies
\[
 (Q-P)XY=Q(X-1)(Y-1).
\]
Since $XY\equiv1\bmod D$, we get $D^2\mid Q-P$ including multiplicities. This demands span at least 12 when $P\ne Q$ and implies $\gcd(P,D)=1$.

## Enumeration and the proposed extension

Write $L=\mathbb Z[q^{\pm1}]$. For each signed divisor $F$ of $Q(Q-P)$ normalized to lowest degree zero put $G=Q(Q-P)/F$, retaining the unit in $G$. Then
\[
 PX=q^sF+Q,\qquad PY=q^{-s}G+Q
\]
parametrize precisely the integral solutions when both right sides are divisible by $P$. Indeed subtracting the factored equation from its expansion leaves $P(PXY-Q(X+Y-1))=0$ and $P\ne0$. There are finitely many such $F$, including the integer content choices. Given integrality, $D\mid X-1$ iff $D\mid F$ because $P(X-1)=q^s F+(Q-P)$ and $\gcd(P,D)=1$. The same argument requires $D\mid G$. These cancellations use unique factorization, with no assumption of a Bézout identity in $L$.

At every nonzero root $\alpha$ of $P$, both $Q(\alpha)$ and $F(\alpha)$ are nonzero by coprimality and the factorization of $FG$. Put $\beta=-Q(\alpha)/F(\alpha)$. Then $\alpha^s=\beta$. The absolute-value bound off the circle is effective by real algebraic comparisons. For a repeated root, logarithmic differentiation of the two agreeing jets gives $s=\alpha(Q'/Q-F'/F)(\alpha)$. In all finite cases test the candidate in both Laurent divisibilities.

For the nonmonic case strip monomial factors and choose a primitive irreducible divisor $f$ of $P$ with $a=|\operatorname{lc}f|>1$. Such a divisor exists by primitivity. Take $\alpha$ a root of $f$ and $r=\deg f$. For $n\ge1$ the integral polynomial
\[
 H_n(y)=\operatorname{Res}_x(f(x),x^n-y)
       =\pm a^n\prod_{i=1}^r(y-\alpha_i^n)
\]
is primitive. Indeed up to sign this is the determinant of multiplication by $f$ modulo the monic polynomial $x^n-y$. Reduction modulo any prime $p$ preserves this determinant formula even if the degree of $f$ drops. Over $\mathbb F_p(y)$ every root of $x^n-y$ is transcendental over $\mathbb F_p$, so the nonzero reduction of $f$ has no common root with it. The determinant remains nonzero, also when $p\mid n$.

If $\gamma=\alpha^n$ has primitive integral minimal polynomial $g$, all its conjugates occur equally often, each $r/\deg g$ times by extension of embeddings in characteristic zero. Primitivity and Gauss's lemma give $H_n=\pm g^{r/\deg g}$. Hence
\[
             a^n=|\operatorname{lc}g|^{r/\deg g}.
\]
Try $\gamma=\beta$ for $s=n$, $\gamma=\beta^{-1}$ for $s=-n$, computing each minimal polynomial by linear dependence of powers in $\mathbb Q[x]/(f)$. The leading coefficient equality yields at most one positive $n$ in each test. Check $s=0$ separately. The alternative valuation argument is valid too, as $\alpha$ is not integral.

In the remaining case the normalized $P$ is monic and squarefree with all roots on the circle. The monic polynomials with the powers of these roots as roots have integral coefficients by symmetry and uniform binomial bounds. Finiteness of those polynomials forces each nonzero root to have finite order. Thus $P\mid q^m-1$ for the least common multiple $m$ of the orders, found by successive divisibility tests. A unit $P$ takes $m=1$. The two divisibilities by $P$ depend only on $s\bmod m$. Every successful residue works throughout its progression. In fact two successes for the same $F$ force $m$ to divide their difference by evaluating at all roots.

Optional filters $A\mid X$ and $B\mid Y$ should be imposed separately. They replace the two moduli $P$ by $PA,PB$ respectively. For a congruence $M\mid q^s F+Q$, divide $M,F,Q$ by $\gcd(M,F,Q)$. Reject if either reduced summand still shares a prime factor with the reduced modulus, since the other would then have to share it too. The reduced modulus is primitive as $PA,PB$ have value one at one. Apply the same exponent tests to each reduced congruence and intersect the results, reversing the exponent for the second. An original progression need not automatically meet these extra filters.

## Polynomial case and limit

If $Q=1$, then $D^2\mid 1-P$ forces $P(e^h)=1+O(h^4)$. A monomial must equal one. For any nonzero root $\alpha$ on the unit circle, the second logarithmic derivative contribution is $-\alpha/(1-\alpha)^2=1/|1-\alpha|^2$. The Laurent monomial contributes zero and $\alpha=1$ is impossible. Hence a nonconstant surviving $P$ has an off-circle root. Reducing the unit equation modulo $X,Y$ gives the two divisibilities and coprimality in the note. A pole of $R$ at either end requires one of $X,Y$ to vanish there by the reciprocal formula. A nonzero Laurent polynomial cannot vanish at both ends, proving the support assertion.

The enumeration addresses formal pairs at fixed $R$. It neither establishes realizability nor excludes all actual pairs. Even the $R=1$ alternative controls a kernel color only. A second successful power, a third-color unit on the boundary, and unknot detection remain unproved by this argument. This completes the assigned local verification.
