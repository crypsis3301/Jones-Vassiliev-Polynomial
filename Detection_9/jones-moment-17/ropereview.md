# Verification of parallel leaves and a bound for ordinary graph knots

I used [the assigned snapshot](target.md), Jones-Vassiliev-Polynomial 9886e084 plus Notes 08–16, and read [the splitting formulas](curvature.md) before [the parallel-leaf draft](ropes.md). I checked the parallel argument under the splitting and rational-tree results of that note. I found no gap in the extension. A stronger estimate for the third color also gives the following separate result using even colors.

**Proposition.** Let $K$ be generated from the unknot by connected sums and zero-framed cables, allowing either sign of meridional coefficient and mirrors. If $\det K=1$ and $K$ is nontrivial, then
\[
 C(K)=\left.\frac{d^2}{d\theta^2}\log |V_K(-e^{i\theta})|\right|_{\theta=0}\ \ge 48 .
\]
Equality occurs for $T(3,5)$. Thus this ordinary graph-knot class admits no counterexample to strict positivity. The proof uses no classification of graph manifolds.

## Color conventions and odd colors

Use $q=A^{-4}=-e^h$ with $q^{1/2}=i e^{h/2}$. Write $[n]=(q^{n/2}-q^{-n/2})/(q^{1/2}-q^{-1/2})$. The unreduced zero-framed color is $D_n=[n]J_n$, where $J_n$ is reduced. Thus $J_2=V$. Reduced colors multiply under connected sum by composing the scalar endomorphisms of a simple color, as in [Note 15B](../jones-moment-15/satellite15.tex). Write primes for the cable with winding $p\ge2$, meridional coefficient $r$ and $\gcd(p,r)=1$. With $k$ in unit steps, [Kalfagianni–Tran, §§1.1, 2.1 and (3)](https://arxiv.org/pdf/1501.01574#page=11) gives
\[
 D'_n=\sum_{k=-(n-1)/2}^{(n-1)/2}
 q^{r H}D_{2pk+1},\qquad H=p((n^2-1)/4-k^2)-k .
\]
Their $(p,q,v)$ are $(r,p,q)$ here. They set $D_{-n}=-D_n$, so $J_{-n}=J_n$. No hypothesis about degrees in their proposition is needed for this identity.

For $n=2m+1$ put $M=m(m+1)$. Expand
\[
 (-1)^m D_{2m+1}=1+M(\alpha h^2+\beta h^3)+O(h^4),\qquad
 \alpha=(1-c)/2,\quad\beta=-e/2 .
\]
This holds for the unknot with $c=e=0$ since $(-1)^m[2m+1]=\cosh((m+1/2)h)/\cosh(h/2)$. For $m=1$ it yields $J_3=1-ch^2-eh^3+O(h^4)$. Dividing by the quantum dimension shows that $c,e$ add under connected sum. These expansions extend to negative $m$ by $m\mapsto-m-1$.

For the induction, $M$ is even and $r(p+1)+p$ is odd. The summand signs after multiplication by $(-1)^m$ are therefore $(-1)^{m+k}$. Denote this signed sum by $\langle\cdot\rangle$. Adding the sums for $m$ and $m-1$ gives exactly the endpoint terms, so the even moments through degree six are
\[
 1,\quad M,\quad M^2-M,\quad M^3-3M^2+3M .
\]
The odd moments vanish. For $N=pk(pk+1)$, substitution gives
\[
 \begin{split}
 \langle H\rangle&=0,\quad \langle H^2\rangle=(1-p^2)M,\quad
 \langle H^3\rangle=-3p(p^2-1)M,\\
 \langle N\rangle&=p^2M,\qquad \langle NH\rangle=p(p^2-1)M.
 \end{split}
\]
Expanding $e^{rhH}(1+N(\alpha h^2+\beta h^3))$ yields
\[
 D=(p^2-1)(r^2-1),\qquad
 c'=p^2c+D,\qquad e'=p^2 e+rp(p^2-1)(c+r^2-1).
\]
Mirror image changes the sign of $e$ only.

In fact **$4|e|\le c^2$**, with $c\ge24$ for every nontrivial input in this class. For $|r|\ge2$ the minimum of $D$ is 24 by coprimality and $D\ge4p|r|$ since $(p-1/p)(|r|-1/|r|)$ increases from 4 at $(2,3)$ or $(3,2)$. In
\[
 (c')^2-p^2c^2=p^2(p^2-1)c^2+2p^2Dc+D^2,
\]
the last two terms dominate $4p|r|(p^2-1)c+4p|r|D$, using $p(r^2-1)\ge2|r|$. For $|r|=1$, the first term dominates $4p(p^2-1)c$ since either $c=0$ or $pc\ge4$. Cabling the unknot with $|r|=1$ gives the unknot. Addition preserves the bound by nonnegativity of $c$. This simultaneous induction proves both claims and gives the draft's strict $2|e|<c(c-1)$ for nontrivial inputs.

## Parallel tangle and induction

Put $d=-A^2-A^{-2}$, so that $d=2\sin(\theta/2)$ for $h=i\theta$. Write $aI+bE$ for the zero-framed two-parallel of a long knot. Closing against $E$ gives the boundary of its embedded band, a zero-framed unknot. In a zero-writhe diagram each crossing of the core contributes net writhe zero on this closure, and the end arcs have no crossings. Hence $a+db=1$. Closing against $I$ gives the unreduced bracket $d^2a+db$. By [Lê, §1.3](https://arxiv.org/pdf/math/0407521#page=6), the polynomial $S_2(z)=z^2-1$ in parallel cores represents $D_3$. Thus
\[
 D_3=d^2a+db-1=(d^2-1)a,\qquad d^2-1=[3],
\]
which directly verifies $a=J_3$. These identities hold generically, before taking the limit $d\to0$.

Consequently $a=1+c\theta^2+i e\theta^3+O(\theta^4)$ and $b(0)=0$. From $d^2P=1-(1-d^2)|a|^2$ we get $P(0)=1-2c$ and $X=c$. Any rational cap giving determinant one has second primitive coordinate of absolute value one because the parallel has line $I$. After a quarter turn it is an integral vertical braid by [Conway's classification, Kauffman–Lambropoulou, Theorem 1](https://arxiv.org/pdf/math/0311499#page=3). Any boundary re-marking can be moved to the cap. A framing change is an end twist. In the convention of the splitting formulas the cap thus has vector $((x^j-1)/d,1)$ up to phase, $x=e^{i\theta}$ and $j\in\mathbb Z$. This follows since a vertical twist multiplies the ratio $(a+db)/a$ by $x$. Its reduced pairing is
\[
 1+(x^j-1)(a+(1-a)/d^2)
 =1+i j(1-c)\theta+\bigl(je-j^2(1-c)/2\bigr)\theta^2+O(\theta^3).
\]
For $j=0$ this bounds the band disk. For $j\ne0$ and nontrivial core the curvature is
\[
 j^2c(c-1)+2je\ \ge\ c(c/2-1)\ \ge264.
\]
The first bound uses $|j|\le j^2$ and $4|e|\le c^2$. A trefoil has $(c,|e|)=(24,144)$, so a choice $j=\pm1$ attains 264.

Here is the induction check using (1) and (2) of [the splitting note](curvature.md). In a tree with arbitrary edge markings, absorb trivial parallels as rational leaves. Two leaves reduce to the rational case, the cap computation, or two nontrivial parallels. In the last case both transverse rational closures have nonnegative curvature and $2X_1X_2>0$. For more leaves the rational $p_{\rm leaf}=0,1$ reductions still decrease the number of leaves, since separating a connected sum or absorbing a braid acts only on the adjoining branches. The determinant-one connected sum has determinant-one factors. After those reductions every remaining rational leaf has $p_{\rm leaf}\ge2$. Every nontrivial parallel has $u=-P(0)=2c-1>0$ independently of its marking. The opposite subtree of any parallel has at least two leaves. Formula (2) makes its $u$ positive inductively. For two positive children the only way to fail would be for both through coordinates to vanish, giving zero stacked vector at $d=0$ and contradicting determinant one. A rational child with $p_{\rm leaf}\ge2$ and a positive child give strict positivity even if the latter through coordinate vanishes. Cut off a parallel. Its own transverse curvature is nonnegative, and the opposite transverse closure replaces it by one rational leaf. This decreases the pair (leaf count, parallel count) lexicographically. Formula (1) now gives strict positivity. The case without parallels uses the rational-tree theorem from the splitting note.

## Ordinary graph knots via even colors

For $m\ge1$ put $M=m^2-1/4$. Now
\[
 [2m]=-i(-1)^m m h\left(1+(M/6-1/12)h^2+O(h^4)\right).
\]
We prove simultaneously for determinant-one graph knots that there are real $u,f$, independent of $m$, with
\[
 J_{2m}(-e^h)=\delta e^{uh}\left(1-\bigl(C/2+f(m^2-1)\bigr)h^2+O(h^3)\right),
 \quad \delta=V(-1),\qquad f\ge c/6,\quad C\ge c/4 . \tag{A}
\]
The value $m=1$ and substitution $h=i\theta$ identify $C$ with the stated curvature. This $u$ denotes an exponential coefficient, independent of the tangle parameter above. The unknot gives zero coefficients. Under connected sum of determinant one each factor has determinant one, $\delta$ multiplies and $u,f,C$ add. Mirrors change the sign of $u$. We check the two winding parities separately, allowing arbitrary graph companions until the determinant condition is used.

### Odd $p$

Write $k=j+1/2$ with $-m\le j\le m-1$ and $w=pk+1/2\in\mathbb Z$. For the summand $q^{rH}D_{2w}$, the phase including the sign of the dimension is
\[
 \exp(i\pi rH)(-1)^w
 =(-1)^{r p m^2+(1-r)(p+1)/2+(p-r)j}.
\]
Here $H=p(m^2-j(j+1)-1/2)-j-1/2$. We first prove for every graph knot that all even reduced colors at $-1$ have the same constant. For the unknot all even reduced colors at $-1$ equal $1$, and the property of a common constant is multiplicative. Assuming it for the companion, odd $p$ and odd $r$ give phase $(-1)^m$ and $\sum w=m$, so division by $[2m]$ preserves the common constant. If $r$ is even the phase is a fixed sign times $(-1)^j$ and $\sum(-1)^j w=p(-1)^{m-1}m$. The resulting constant is again independent of $m$ and is multiplied in absolute value by $p$. For even $p$ the next subsection proves the common constant directly using only odd colors of the companion. Thus for odd winding the cable can have determinant one only for odd $r$ and a determinant-one companion. This constant-term argument precedes the induction for (A).

Take both $p,r$ odd and assume (A) for the companion. After cancellation of phases the averaging functional is $E(g)=\sum_k w g(k)/m$. Direct summation gives
\[
 E(1)=1,\qquad E(H)=0,\qquad E(H^2)=(1-p^2)M/3,\qquad E(w^2-1/4)=p^2M .
\]
Indeed the unweighted means of $k^2,k^4$ are $M/3,M(3M-1)/15$ and odd means vanish. Weighting the means by $1+2pk$ gives $E$. Inserting (A) into the cable formula, the quantum dimensions contribute $(p^2-1)M/6$ at second order, and the exponential $e^{rhH}$ contributes $r^2(1-p^2)M/6$. The remaining quadratic contribution is $-C/2-f(p^2 M-3/4)$. Therefore
\[
 f'=p^2 f+D/6,\qquad C'=C+\tfrac32(p^2-1)f+D/4,\qquad u'=u .
\]
Both bounds of (A) follow from the ones for the companion.

### Even $p$

Now $r$ is odd, and all the inputs $D_{2pk+1}$ are odd colors. The phase including the sign of the odd input is
\[
 \exp(i\pi rH)(-1)^{pk}=(-i)^r(-1)^j.
\]
Normalize the alternating sum by
\[
 W(g)=\frac{1}{(-1)^{m-1}m}\sum_{j=-m}^{m-1}(-1)^j g(j+1/2).
\]
The even moments vanish by reflection. The odd moments are
\[
 W(k)=1,\qquad W(k^3)=M-1/2,\qquad W(k^5)=(M-1)^2 .
\]
Subtracting the unnormalized sums at $m$ and $m-1$ gives $2(-1)^{m-1}(m-1/2)^\ell$ for odd degree $\ell$, verifying all three formulas. Thus for $N=pk(pk+1)$,
\[
 \begin{split}
 W(H)&=-1,\qquad W(H^2)=-p,\qquad W(H^3)=-3p^2(1-M)-M+1/2,\\
 W(N)&=p,\qquad W(NH)=p^2(1-M).
 \end{split}
\]
The sum after removing the phase and alternating normalization is
\[
 \begin{split}
 W\left(e^{rhH}(1+N(\alpha h^2+\beta h^3))\right)
 ={}&-rh+p(\alpha-r^2/2)h^2\\
 &+\left(\tfrac{r^3}{6}W(H^3)+r\alpha p^2(1-M)+p\beta\right)h^3+O(h^4).
 \end{split}
\]
Restoring the prefactor $(-i)^r(-1)^{m-1}m$ and dividing by $[2m]$ gives the constant $i r(-i)^r$ independently of $m$ or the companion. Hence $|r|=1$ is necessary and sufficient for determinant one. This calculation also completes the constant-term induction above.

For $r=\pm1$ the constant is one. The coefficients after division are
\[
 J'_{2m}=1+\frac{rpc}2 h+\left(\frac{p^2c(1-M)}2+\frac{pe}{2r}\right)h^2+O(h^3).
\]
Comparing with (A) gives
\[
 u'=rpc/2,\qquad f'=p^2c/2,\qquad
 C'=p^2c(c-1)/4-pe/r .
\]
Here the companion can have arbitrary determinant. Since $c'=p^2 c$ and $4|e|\le c^2$,
\[
 C'\ \ge\ \frac{p^2c}{4}\big((1-1/p)c-1\big).
\]
For nontrivial companion this is at least $11c'/4\ge264$. Otherwise the output is trivial. This proves (A).

Finally, for odd $p,r$ with $|r|>1$ the smallest possible $D$ is $192$ at $\{p,|r|\}=\{3,5\}$. The odd-winding recursion therefore gives $C'\ge48$, with equality on that torus knot. If $|r|=1$, a nontrivial output requires a nontrivial determinant-one companion and the recursion does not decrease $C$. The even-winding estimate gives $C'\ge264$ for nontrivial outputs. Connected sums add nonnegative curvatures. This proves the proposition.

As an arithmetic check I tested the even-color moment identities and phase parities by rational summation for $1\le m\le11$, $2\le p\le9$, $|r|\le9$ and $\gcd(p,r)=1$ (1,012 triples). The proof uses the identities for arbitrary fixed $m$, with no uniform remainder in $m$ needed.

These exclusions apply to the indicated classes and to summands of ordinary Jones units by multiplicativity. The unrestricted detection and prime-count questions in [the target](target.md) remain open. No change to crossing, rank or counting bounds follows here.
