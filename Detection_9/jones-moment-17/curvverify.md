# Independent verification of the curvature argument

**Verdict.** I find the splitting identity, the conditional sign test on arbitrary cuts, and strict positivity for every nontrivial determinant-one knot in the stated rational tree class proved by [curvature.md](curvature.md). I read [the target](target.md) first, then the candidate, then its dependencies, at 9886e084 plus local Notes 08–16. No assumption about essential spheres or the primeness of a capped knot is needed. These claims leave unrestricted detection and \(0<q<\infty\) undecided. They do not exhibit strictness against all the previous filters or give new bounds on crossing number, reduced mod-two rank or the prime count through \(N\).

## Caps and signs

With \(A^2=-i e^{-i\theta/2}\) one has \(d=2\sin(\theta/2)\), \(d/A^2=x-1\) for \(x=e^{i\theta}\). The reduced trace gives \(d,1\) on \(I,E\), so gluing is bilinear with diagonal \(d\), off-diagonal \(1\). For \(aI+bE\) the two entries \((a,A^2 b)\) have a common monomial phase times integral Laurent polynomials in \(x\). Indeed a state using \(j\) opposite smoothings and having \(h\) internal circles contributes \(A^{n-2j}d^h\), whose exponents are \(n-2j+2h\bmod4\). After closing with \(I\), parity of \(j\) tracks parity of the total number of circles. The extra \(A^2\) compensates for the one-circle difference of the two matchings. This also shows \(\Re(\bar a b)=0\) at zero for arbitrary markings.

Write \(r_T,r_W\) for the resulting integral columns at zero and \(J=\operatorname{diag}(1,-1)\). Gluing has absolute value \(|\det(r_T,Jr_W)|=1\). Thus these columns form a basis after choosing signs. The twist \(I+A^{-2}E\) acts on the first column by \((p,r)\mapsto(p,p+r)\). Its inverse on the other side acts by the same shear on \(Jr_W\). Quarter-turn acts projectively on both by \((p,r)\mapsto(-r,p)\). These changes of markings preserve the gluing and realize the inverse basis matrix. Consequently \(P=I,Q=E\) in the new coordinates, with \(T=(a,b)\), \(W=(e,c)\) in the original bracket basis and \(b(0)=e(0)=0,\ |a(0)|=|c(0)|=1\).

The zero-determinant caps are unique as rational tangles up to isotopy. [Kauffman–Lambropoulou, pp. 1–2](https://arxiv.org/pdf/math/0311499#page=1) identify boundary images of matchings with the twist construction. [Sikora, §§2.1–2.2, 6 and Corollary 19](https://arxiv.org/pdf/2005.08162#page=14) gives the fraction \(A^{-2}a/b\) at \(-A^4=1\), the reciprocal of the slope coordinate used for the cubic calculation. Hence different choices realizing the basis do not introduce a new rational cap. Here \(\det L=|V_L(-1)|\) as in [Boninger, p. 2](https://arxiv.org/pdf/2110.03082#page=2). Both transverse caps have determinant one and are knots. Indeed reducing the primitive eighth root to \(1\) in characteristic two sends the reduced bracket to the value at \(A=1\bmod2\). Crossing changes there preserve the value, which on an unlink is \((-2)^{\#L-1}\), while determinant one gives a phase surviving reduction.

For \(F=a+db,\ G=c+de\) the actual glued bracket is \(FG+(1-d^2)be\). The phase calculation gives real limits for \(b/(da)\) and \(e/(dc)\), since a real Laurent quotient vanishing at \(x=1\) has purely imaginary \(\theta\)-derivative at zero and the compensating \(A^{\pm2}\) is imaginary there. The reflected gluing form is independent of markings by doubling the change of coordinates. Its quotient by \(d\) on \(T\) tends to \(1+2\lim b/(dF)\), and likewise on \(W\). The two ratios tend to \(-X(T),-X(W)\), giving the **plus** sign in the correction through
\[
 \frac{[K]}{FG}=1+(1-d^2)d^2\,\frac b{dF}\frac e{dG}.
\]
Taking two derivatives of log modulus yields \(C(K)=C(K_T)+C(K_W)+2X(T)X(W)\). For determinant one, symmetry of \(|V|^2\) gives the same \(C\) as its quadratic coefficient.

## Trees and induction

The disk sums and boundary closures of [Wu, §§0.5–0.6](https://arxiv.org/pdf/math/9704221#page=3) become the indicated trivalent trees by marking each gluing disk as one end of the stack. Cyclically choosing the omitted slot at a vertex leaves the other two stacked. The new marking, if needed, is carried by the edge. With \(s=d^2,\ v=1-s,\ u=-P\), one has \(Z=vY-su\), so multiplicativity yields
\[
 u_{12}=v(Y_1Y_2+Y_1u_2+Y_2u_1)-s u_1u_2 .
\]
At zero this gives (2). Vanishing of both through entries makes the stack zero there by \(E^2=dE\), impossible in a determinant-one gluing. With one rational child of \(p\ge2\), the output is \(p^2u_{\rm other}+(p^2-1)Y_{\rm other}\). Two rational children give \((p_1^2-1)(p_2^2-1)-1>0\). These checks prove the claimed sign propagation, even with a vanishing through entry on a positive child.

Two rational leaves of distance one become \(I,E\) under the simultaneous change of marking. A rational \(p=1\) leaf is a vertical braid and can be moved to the next edge. When \(p=0\), it is \(E\). The opposite branches are capped at their far ends and meet only along the two joining strands. Each branch with its far cap is a single arc since an extra circle would be a separate component of the knot. Closing the arcs gives two knots whose connected sum is the original. Their positive integral determinants multiply to one. For opposite branch sizes \(i,j\ge1\) the new sizes are \(i+1,j+1<i+j+1\). At an internal edge both sizes are at least two, so replacing either side by its rational cap also strictly reduces the count. Induction and the splitting sign therefore apply. Multiplicativity passes the unit test to each summand since a Laurent unit of constant modulus one already has determinant one and \(C=0\).

## Three leaves

Put \(w=\log\lambda=iz\theta+h\theta^2+i\beta\theta^3+O(\theta^4)\) for denominator \(m\), with \(h=(m^{-2}-1)/2\) by \(P=1\). The twist multiplies \(\lambda\) by \(x\). The swap gives \(\lambda'=1+s/(e^w-1)\). For \(z\ne0\) direct expansion gives
\[
 \lambda'-1=-i\theta/z+(h/z^2-1/2)\theta^2
 +i(\beta/z^2+h^2/z^3+z/12+1/(12z))\theta^3+O(\theta^4).
\]
The cubic imaginary coefficient after taking the log acquires \(h/z^3-1/(2z)+1/(3z^3)\). This is the proposed recurrence since \(h^2+h+1/3=(1+3/m^4)/12\). Balanced reduction makes \(m=|r|\le p/2,\ z=-p/r\). The factor \(1-5/z^2+(1+3/m^4)/z^4\) is between \(-1\) and \(1\). The case \(m=1\) needs the exact braid coefficient zero. Otherwise the ratio of the new upper bound to \(p/12\) is at most \((m/p)^3+1/m\le5/8\).

For the separate variance estimate, reducing to \(0<r<p\) preserves \(Y\). The two positive shears on the phase-adjusted pair are \((a,c)\mapsto(a,a+xc)\) and \((a,c)\mapsto(x^{-1}a+c,c)\). From \((1,1)\) the subtractive algorithm reversed takes at most \(p-1\) letters, besides the initial shear from \((1,0)\). Nonnegative coefficients and exponent range at most \(p\) follow letter by letter. The normalized second coefficient of \(Y\) equals minus the variance, bounded below by \(-p^2/4\) by measuring deviations from the midpoint.

Writing \(\sigma_i^2\) for these variances, the reduced trace is \((\prod F_i-v\prod a_i)/d\). Its squared modulus has constant \(D^2B^2=1\) and quadratic coefficient
\[
 C=D^2(1-L)^2/4+2D^2B\sum_i\beta_i
 -(5-L)/2+(1-B^2)/12-\sum_i\sigma_i^2 .
\]
In particular a prime dividing two denominators would divide \(DB=\pm1\). Sorted triples dominate \((2,3,5)\) coordinatewise. After dividing the lower bound by \(D^2\), the positive leading term increases and each negative penalty decreases in magnitude. Dropping the last nonnegative term, the resulting minimum is \((539^2/3600-62)/900>0\).

As a check independent of the series, I evaluated the Laurent quotient \(Q=(\prod F_i-v\prod a_i)/(x-1)\) for all 594 signed cases of pairwise coprime \(2\le p_1<p_2<p_3\le20\). For each sign choose \(r_i\equiv\pm(D/p_i)^{-1}\pmod {p_i}\) and adjust \(r_1\) by a multiple of \(p_1\) to get \(DB=\pm1\). Further integer shifts summing to zero leave the modulus unchanged. For \(Q=\sum q_j x^j\), the moment expression \((\sum j q_j)^2-(\sum q_j)(\sum j^2 q_j)\) always met the bound. The smallest value was 48 at \((2,3,5)\), with \(r=(1,-1,-1)\) giving \(Q=x-x^{-3}-x^{-5}\) up to phase. I found no counterexample.
