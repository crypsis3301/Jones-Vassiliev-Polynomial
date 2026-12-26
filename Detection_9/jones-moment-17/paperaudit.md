# Independent check of Sections 1–10

I read [the target](target.md) first and then the 551-line version of [curvature17.tex](curvature17.tex) through the parallel-tree induction. I reconstructed the calculations and checked the cited mathematical inputs before considering [the Note 16 comparison](../jones-moment-16/target.md). I saw no earlier attempted proofs or reviews of these arguments.

**Verdict.** I found no counterexample, arithmetic mistake or missing mathematical hypothesis in the two lower bounds or in the four-point formula. I recommend clarifying the bracelet-to-tree conversion and the framing choice for the parallel before circulation. The link for Sikora §2.1 currently goes to the wrong page. The details below include direct repairs.

## What follows

For any knot of determinant one in the three-sphere and **any** four-point cut, both transverse rational closures are knots of determinant one and the displayed curvature splitting holds. The formula needs no essentiality assumption on the sphere. In particular, if the Jones polynomial is 1 and both local integers are positive, the two closure curvatures sum to a strictly negative number.

The bound \(C\ge48\) applies to every nontrivial determinant-one knot in the three specified classes, including composite arborescent trees and arbitrary numbers of the specified parallel leaves. It is sharp for arborescent knots and also for graph knots. Consequently no nontrivial member of these classes has \(V=1\), since \(|V(-1)|=1\) and \(C=0\) would then be automatic. For a connected sum with \(V=1\), each summand has polynomial a Laurent unit. The knot identities \(V(1)=1\) and \(V'(1)=0\) force that unit to equal 1. Thus the exclusion applies summand by summand.

These sections leave the signs for unrestricted pieces open. They decide neither unrestricted detection nor the possibility of a finite positive prime population. They supply no instance satisfying all prior tests, including Note 13 Theorem 12 on every summand, that is newly rejected. They yield no specific improvement in crossing number, reduced mod-two Khovanov rank, the filtered prime counts, realizable values, or asymptotic bounds relative to the required baseline. The equality example witnesses sharpness of the curvature inequality only.

## Sections 1–4

- In the state sum let \(b_E\) indicate the cup-cap output. The number of closed circles after vertical closure equals the number of internal circles plus \(2-b_E\). Under a smoothing change the bracket exponent changes by \(2\bmod 4\), and the parity of the closed count flips. Thus the exponent including \(2\) per internal circle and the correcting \(2b_E\) is constant modulo four. Removing a common power of \(A\) leaves Laurent entries in \(x=-A^{-4}\). At zero, the gluing is the signed cross sum times a phase. Determinant one enforces primitivity of both pairs and unimodularity after negating the opposite second entry.
- Up to a phase the marking matrices in the integral coordinates are \(T(a,c)=(a,a+xc)\) and \(S(a,c)=(-xc,a)\). At \(x=1\), the opposite action after the indicated sign change is the same projective action, by invariance of the determinant pairing. Hence one common change makes the lines \(I,E\). The rational classification and its bracket interpretation are [Sikora §2.1, pp. 4–5](https://arxiv.org/pdf/2005.08162#page=4) and [§6, Corollary 19](https://arxiv.org/pdf/2005.08162#page=14). His ratio is \(A^{-2}a/b=a/c\) in these coordinates. The classification concerns unframed isotopy. Framing phases disappear in the modulus. The parity argument for the closures works since at the prime over two in the eighth cyclotomic ring \(A\) goes to 1 and extra circles vanish.
- In bracket coordinates a twist acts up to phase by \((a,b)\mapsto(a,A^{-2}a+xb)\). Direct multiplication gives \(T^*GT=G\), and swapping also preserves \(G\). Adjacent endpoint half twists arise by conjugation by the quarter turn. These generate changes of marking on the four-point sphere. Reflection, if used for conventions, conjugates the coefficients. With line \(I\), \(b/(da)=(c/a)/(x-1)\) has integral limit by primitivity. Thus \(X=-\lim b/(da)\). Swapping proves the analogous limit on the \(E\) side. The exact bracket is \((a+db)(c'+de)+(1-d^2)be\). Since both factors of the product at zero have modulus one, the extra logarithmic second derivative is exactly \(2X(T)X(W)\).
- [Futer–Guéritaud, Definitions 1.2–1.4](https://arxiv.org/pdf/math/0610775#page=2) call the class including composites *generalized arborescent*. For a direct bridge to the proof, add that the unknotted band of a \(d\)-bracelet with \(d>0\) is cut at \(d\) fibers. Its two boundary arcs between consecutive slots give the cyclic stack, with any twists moved into a slot marking. A 2-bracelet is a collar, and parenthesizing a longer cyclic stack introduces trivalent vertices along four-point spheres. The 1-bracelets are the rational leaves. A standalone band with no slots has a two-strand braid closure, also covered by the two-leaf case.
- From \(Z=vY+sP\) one gets \(P_{12}=-vY_1Y_2+v(P_1Y_2+P_2Y_1)+sP_1P_2\). This gives the claimed stacking identity. The stack at zero has integral entries \(a_1a_2,a_1c_2+a_2c_1\) after removing phases, so a common divisor of the two \(p_i\) is impossible at a cut. Two rational children of \(p_i\ge2\) therefore have \(u\ge(4-1)(9-1)-1=23\). An additional rational leaf gives \(p^2u+(p^2-1)p_{\rm old}^2\). For two large-\(u\) children both \(p_i\) cannot vanish. This verifies propagation even through markings that send one child to \(p=0\). In the introductory illustration one can specify “glue with a determinant-one marking” since the denominators alone do not prescribe the gluing.
- A rational leaf of \(p=1\) is a vertical braid. A rational leaf of \(p=0\) gives the cap on both adjacent pieces and a two-point connected-sum sphere. A knot on the whole tree precludes an extra component in either closure. Both reduced trees have fewer leaves. The internal-edge induction removes at least two leaves on either side and adds one, so the \(288\) lower bound in the reduced four-or-more-leaf case is valid.

## Sections 5–6

The positive horizontal shear is \(ST^{-1}S^{-1}\). Starting with a positive reduced pair \((p,r)\), \(0<r<p\), subtractive reduction decreases the maximum until \((1,1)\). Reversing and adding the initial step gives at most \(p\) letters. This proves the nonnegative Laurent-coefficient and exponent-span claims, hence the variance bound. Vertical twists leave the variance and cubic term unchanged.

For the quarter turn, \(\lambda_{\rm new}=1+s/(\lambda-1)\). Put \(h=(m^{-2}-1)/2\) and \(\ell=iw\theta+h\theta^2+i\beta\theta^3+O(\theta^4)\). The coefficients of \(\theta,\theta^2,i\theta^3\) in \(s/(e^\ell-1)\) are
\[
 -i/w,\qquad h/w^2-1/2,\qquad
 \beta/w^2+h^2/w^3+w/12+1/(12w).
\]
Taking the logarithm adds \(h/w^3-1/(2w)+1/(3w^3)\) to the last coefficient, giving exactly the proposed recurrence. The factor \(1-5/w^2+(1+3/m^4)/w^4\) lies in \([-1,1]\) for \(|w|\ge2\). For \(m\ge2\) and \(m\le p/2\) the normalized bound uses \((m/p)^3+1/m\le1/8+1/2\). For \(m=1\) the old cubic is zero.

In the trace, the phase term expands as
\[
 B^2\theta^2+\bigl(2BF-B^4/12-(5-L)B^2/2\bigr)\theta^4+O(\theta^6).
\]
The radial term gives \((1-L)^2\theta^4/4\), and \(\prod Y_i/s\) supplies the additional \(1/12-\sum\sigma_i^2\) in the curvature because \(D^2B^2=1\). The exact right sides of the strict lower bound after multiplication by \(D^2\) are

| Triple | Lower estimate |
|---|---:|
| \((2,3,5)\) | \(67321/3600\) |
| \((2,3,7)\) | \(470569/7056\) |
| \((3,4,5)\) | \(6070561/14400\) |

The normalized right side increases coordinatewise and is already positive at \((2,3,5)\). All other sorted pairwise coprime triples dominate one of the remaining rows.

For the exceptional triple the residues are unique for each sign by reduction of \(DB\) modulo each denominator. The choice \(r=(1,-1,-1)\) gives \(DB=-1\). Set \(y_j=x^j-1\) for \(j=-2,3,5\). Direct Laurent multiplication gives
\[
 \frac{\prod_j(y_j+s)-(1-s)\prod_j y_j}{s^2}
 =x^{-2}+1-x^4=-x^3(x-x^{-3}-x^{-5}).
\]
This is an actual rotated-braid closure. Its modulus at zero is one, so it is a knot. The signed moments of \(x-x^{-3}-x^{-5}\) are \(-1,9,-33\), giving \(81-33=48\). This proves nontriviality independently of any pretzel-knot identification.

## Sections 7–10

[Sakuma, Example 3.6 and Theorem 3.7](https://arxiv.org/pdf/2002.00564#page=21) give the asserted Seifert possibilities at the root. [Baker–Motegi–Takata, §4, pp. 691–692](https://nyjm.albany.edu/j/2021/27-26p.pdf#page=16) explicitly give the iterated construction and multiplicativity of reduced colors, with their normalized color indexed by one less than dimension. [Lê, §1.3](https://arxiv.org/pdf/math/0407521#page=6) uses \((-1)^{n-1}S_{n-1}\) for dimension \(n\), giving precisely \(z^2-1\) at \(n=3\). [Kalfagianni–Tran, p. 11, (3)](https://arxiv.org/pdf/1501.01574#page=11) use the draft's \(D_n\) and parameters \((r,p)\) in that order. Their cabling identity applies to positive colors, coprime parameters and winding \(p>1\). The degree hypotheses in their surrounding proposition are unnecessary for the identity. Negative colors in the sum carry the indicated minus sign.

For the ribbon argument, choose a long diagram whose blackboard parallel has zero framing, by adjusting curls on the core. The oppositely oriented sides of the capped ribbon contribute cancelling writhe at every core crossing. The closing caps can be drawn without extra twists. The boundary is an unknot of writhe zero, proving the **exact** \(a+db=1\). The parallel trace has zero-framed components. Thus \(D_3=d^2a+db-1=(d^2-1)a\). This framing explanation would avoid the possible objection that the disk alone only controls the bracket up to phase. An arbitrary additional band twist can move to the edge collar.

For the graph induction, the odd signed sums \(S_m(l)=\sum_{k=-m}^m(-1)^{m+k}k^{2l}\) satisfy \(S_m(l)+S_{m-1}(l)=2m^{2l}\). This verifies the four stated moments including the sixth. The quadratic coefficient divided by \(M\) is \(p^2\alpha+r^2(1-p^2)/2\). The cubic one is \(p^2\beta+rp(p^2-1)(\alpha-r^2/2)\). Therefore
\[
 c'=p^2c+D,\qquad e'=p^2e+rp(p^2-1)(c+r^2-1).
\]
For \(|r|\ge2\), \(D/(p|r|)=(p-1/p)(|r|-1/|r|)\ge4\) by coprimality and monotonicity. This proves the claimed domination of \(4|e'|\). The \(|r|=1\) case needs only \(c=0\) or \(pc\ge4\). The resulting cap polynomial has curvature \(j^2c(c-1)+2je\). At \(|j|\ge1\) this is at least \(c(c/2-1)\ge264\). For \(j=0\) the ribbon disk gives the unknot.

For even colors all constants in the exponential expansion can be taken real by induction. The denominator is \(-i(-1)^m\sinh(mh)/\cosh(h/2)\) and has a simple zero. The constant \(\delta\) starts at 1, multiplies under connected sum and stays an odd integer.

- For odd \(p\), the sign is obtained from \(H=pm^2-pj(j+1)-(p+1)/2-j\) and \(w=pj+(p+1)/2\). For even \(r\) the constant becomes \((-1)^{(p-1)/2}p\delta\). For odd \(r\) it is \(\delta\). In the determinant-one case \(E(g)\) is the ordinary mean of \((1+2pk)g\). In particular \(E(H)=0\), \(E(H^2)=(1-p^2)M/3\), and \(E(N)=p^2M\). After removing \(e^{uh}\), the quadratic coefficient is \(-C/2-f(p^2M-3/4)-DM/6\), giving the displayed updates and \(C'\ge c'/4,\ f'\ge c'/6\).
- For even \(p\), the phase is \((-i)^r(-1)^j\). Writing \(S_m(g)=(-1)^{m-1}mW(g)\) gives \(S_m(g)-S_{m-1}(g)=2(-1)^{m-1}g(m-1/2)\) for odd \(g\). This verifies \(W(k),W(k^3),W(k^5)=1,M-1/2,(M-1)^2\). In particular \(W(k(M-k^2)^2)=1-M\), giving the stated \(W(H^3)\). The first coefficient \(-r\) and restored phase give \(\delta'=ir(-i)^r\), independently of the companion determinant. Thus \(|r|=1\) in the determinant-one case, and **no** determinant assumption on the companion is needed. After dimension division the terms independent of \(c,e\) cancel, leaving \(u'=rpc/2,\ f'=p^2c/2,\ C'=p^2c(c-1)/4-pe/r\). Both inequalities follow using \(4|e|\le c^2\). For \(c\ge24\) the lower bound is \(264\). With odd winding and both absolute parameters odd and greater than one, the least possible \(D\) is \(192\), attained by \((3,5)\). The cable of the unknot for \((3,5)\) has \(C=48\).
- Trivial parallel leaves can be treated as rational. After the two rational reductions each nontrivial parallel has \(u=2c-1\ge47\), regardless of marking. The opposite side of a parallel cut is a single rational leaf, a parallel with this bound, or a stack of \(u\ge23\). The first case uses the cap argument. The other cases give at least \(2\cdot24\cdot12\) after applying induction to the closure with one fewer nontrivial parallel. The lexicographic descent is valid even if one remaining branch has \(p=0\).

**Additional exact arithmetic check.** I evaluated the full cabling sum in \(z=q^{1/2}\) for colors \(1,\ldots,12\) and 123 constructions. They were the unknot, every single cable with \(2\le p\le5,\ |r|\le6,\ \gcd(p,r)=1\), all those same outer cables on \((2,3),(3,5),(2,-3)\), and the two iterated constructions \(((2,3),(2,1),(3,-1))\) and \(((3,-5),(3,2),(2,-1))\). I divided Laurent coefficients exactly by \([n]\) before taking moments. If \(d_i=[z^i]D_n\), then descending in steps of two gives \([z^{i-n+1}]J_n=d_i-d_{i+2}+[z^{i+n+1}]J_n\). I checked the remainder, odd reduced Taylor coefficients through degree three, even constants, and determinant-one even coefficients through degree two. All matched, including the two winding-two unit-meridian cables of the trefoil with curvatures \(264,840\) for \(r=1,-1\), respectively, in the convention of the displayed cabling formula. These finite checks supplement the symbolic verification above.
