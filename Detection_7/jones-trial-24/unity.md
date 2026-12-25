# The surgery core as a detector

Trial 24, Explorer. The [independent opening](unity-opening.md) preceded comparison with the archive at 1cef0bf04425265b9c0c4023190469d831350e9f and the Trial 23 supplement bad36e8d. The original questions concern all oriented knots with $V=1$ and the number of their nontrivial oriented prime types. Both remain open.

**Two tests.** Put $M_n(K)=S^3_{1/n}(K)$, with $M_0=S^3$. Let $C_n$ denote the core of the added solid torus with its zero framing. Use $\mu+n\lambda$ as filling meridian and $\lambda$ as longitude, where $\lambda$ is the preferred longitude of $K$. It bounds the old Seifert surface, so the indicated framing is zero. Write $x=-C_n$ in bracket skein notation, $u=A^2+A^{-2}$, and set
$$
B_n=x-u\varnothing .
$$
A polynomial in $x$ always means the image of a polynomial in the solid torus before inclusion. No multiplication on the skein module of a closed manifold is assumed. At odd prime level $r\ge5$, take $A=-v^{(r-1)/2}$ with $v$ primitive of order $r$. Let $Z_r(K)$ consist of the residues $n\bmod r$ for which the $SO(3)$ WRT evaluation of $B_n$ vanishes. An overall nonzero normalization for both terms is irrelevant.

* For a fixed knot either all reduced colors equal one, giving every residue at every level, or $|Z_r(K)|$ is bounded independently of sufficiently large $r$. The bound is explicit in the first nonzero coefficients of Habiro's expansion.
* If the number of prime exceptions is finite, there are constants $D,R$ such that **every** nontrivial ordinary unit satisfies $|Z_r(K)|\le D$ at **every** prime $r>R$. The knot and its number of summands may depend on $r$ without restriction.
* For every nontrivial knot, every $n\ne0$, there are at least $|n|$ distinct traces of $C_n$ on irreducible $SU(2)$ representations of $M_n$. Consequently if all colors are one there are $|n|$ independent differences in the classical skein module represented by links with vanishing WRT differences at all odd levels. For hyperbolic knots a linear lower bound also holds in the generic skein module. The last assertion uses a recent preprint.

The first two assertions concern one marking and many fillings. The third uses many markings on one filling. Ordinary unity gives $0\in Z_r(K)$ for all $r$. The step from that one residue to many others is missing.

## A calculation at one prime

Use the signed solid-torus basis and Fourier matrices of [Trial 22, torus calculation](../jones-trial-22/surgery.md#all-odd-moduli), with its $q$ here called $v$. Write $m=(r-1)/2$, $j_i=2i+1$ for $0\le i<m$, and $u_i=v^{j_i}+v^{-j_i}$, so $u_0=u$. Multiplication by the signed fundamental $x$ has the distinct eigenvalues $u_i$ in the Hopf basis, by the ratio $[2j_i]/[j_i]$. The vacuum is nonzero in every coordinate, by $[j_i]\ne0$. Thus the torus space is the polynomials in $x$ modulo $\prod_{i=0}^{m-1}(x-u_i)$, with vacuum $1$. The filling matrix in (longitude, meridian) coordinates is $ST^{-n}S^{-1}$. After division by its eigenvalue at $i=0$ it acts diagonally in that same basis by
$$
 f_i=v^{n(j_i^2-1)/2}.
$$
Reversing a twist convention replaces $n$ by $-n$ throughout. This establishes periodicity of the vanishing test.

Write $\Lambda_K$ for evaluation on the zero-framed knot in $S^3$ with the empty value one. Set $P_l=\prod_{i=0}^{l-1}(x-u_i)$. By [Habiro, §6.1, Theorem 6.4 and (6.5)](https://arxiv.org/pdf/math/0605314#page=21), using signed colors and the convention $q^{1/4}=-A$ for [the positive twist, §11.2](https://arxiv.org/pdf/math/0605314#page=37), we take Habiro's $q=A^4=v^{-2}$, and define $a_l$ by
$$
 \Lambda_K(P_l)=G_l a_l(K),\qquad
 G_l=\prod_{b=2}^{2l+1}(v^b-v^{-b}),\qquad
 a_l(K)\in\mathbb Z[v^{\pm2}],\quad a_0=1 .
$$
The factors defining $P_l$ and $y_j$ are unchanged by $v\mapsto v^{-1}$, and $G_l$ has an even number of sign changes. Indeed $P_l/G_l$ is his $P_l''$. His unreduced evaluation on the simple color of dimension $s$ is $[s]J_s(K)$. In particular $a_1=0$ iff $V=1$. Put $y_j=v^{2j}+v^{-2j}$. The reduced form of (6.5) is
$$
 J_s(K)=\sum_{l=0}^{s-1} a_l(K)\prod_{j=1}^l(y_s-y_j).                 \tag{1}
$$
Here $(v^{s+j}-v^{-s-j})(v^{s-j}-v^{-s+j})=y_s-y_j$. Hence all colors equal one iff all $a_l$ with $l\ge1$ vanish identically.

The filled marking is the polynomial with values $(u_i-u_0)f_i$. Newton interpolation, factoring out $x-u_0$, gives the following expression for its evaluation up to a common nonzero scalar,
$$
 D_r(n)=\sum_{l=1}^{m-1}G_l a_l(K)\,[u_1,\ldots,u_l]f .              \tag{2}
$$
The brackets in (2) mean divided differences of order $l-1$. At $n=0$ only $l=1$ contributes.

Work in $\mathcal O=\mathbb Z_r[v]$ with uniformizer $h=v-1$ and valuation $\nu(h)=1$, so $\nu(r)=r-1$. Then $\nu(G_l)=2l$, with $G_l/h^{2l}$ reducing to $g_l=2^{2l}(2l+1)!$. For the full summation range,
$$
 h^{l-1}[u_1,\ldots,u_l]f\equiv
 \frac{(n/2)^{l-1}}{(l-1)!}\pmod h,\qquad
 h^{l-1}[u_1,\ldots,u_l]f\in\mathcal O.                              \tag{3}
$$
Here is a derivation including the high indices. Use a formal variable $H$ before substituting $h$ and put $Y_i=(u_i-2)/H^2$ with $v=1+H$. Their residues $j_i^2$ are distinct nonzero squares mod $r$. Write $L=\log(1+H)$ and invert the series $F(z)=2\sum_{b\ge1} z^b/(2b)!$ under composition. Then
$$
 j_i^2=L^{-2}F^{-1}(H^2Y_i).
$$
In $\exp(n L(j_i^2-1)/2)$ the coefficient of $H^a$ is a polynomial in $Y_i$ of degree at most $a$, with coefficient of $Y_i^a$ equal to $(n/2)^a/a!$. Indeed the term of degree $b$ in $F^{-1}$ enters the exponent at order $2b-1$, strictly above $b$ for $b>1$. These formal calculations through order $l-1$ use only denominators prime to $r$, since even $(2l)!$ is prime to $r$ and series inversion has linear coefficient one. The congruence after specialization uses only this truncation of the original Laurent expressions, never a numerical logarithm of a root of unity. Divided differences on the $Y_i$ kill all degrees below $l-1$ and take $Y^{l-1}$ to one. Rescaling the nodes by $H^2$ gives (3).

If $d=\min_{l\ge1}(l+\operatorname{ord}_{v=1} a_l)$ is finite, for all sufficiently large $r$ the reduction of $h^{-d-1}D_r(n)$ is
$$
 \sum_{l+\operatorname{ord} a_l=d}
  g_l\,\operatorname{lead}_{h} a_l\ \frac{(n/2)^{l-1}}{(l-1)!}.       \tag{4}
$$
Only finitely many indices $l\le d$ need stabilization. Every larger index contributes higher order by (3). The powers of $n$ in (4) are distinct, so the polynomial is nonzero of degree at most $d-1$. This proves the fixed-knot bound. In particular, if the set of minimizing indices is a singleton, the only possible vanishing residue for an ordinary unit is zero. If $d$ is infinite the torus evaluation is the unknot's in every color. The same follows at composite odd levels directly by the signed torus basis.

## Uniformity for unbounded connected sums

The following argument applies to any finite list of knots $P_i$ and all connected sums of them whose full color sequence differs from the unknot's. By [Trial 22, cabling](../jones-trial-22/colors.md#the-two-alternatives), finiteness of prime units rules out even one nontrivial knot with $J_3=1$. Every prime factor of a unit is a unit, by multiplicativity and the value and first derivative at one. These observations give the claimed application to finiteness.

Take a rational basis among the sequences
$$
 L_i=(\log J_s(P_i;v^{-2}))_{s\ge1}\quad\text{at }v=1
$$
and relabel its members $L_1,\ldots,L_b$. If there is no nonzero member, the assertion for the list is vacuous. Select finitely many Taylor coordinates (color $s$ and order $a$) giving an invertible $b$ by $b$ minor and let $D$ be their maximum order. Exclude finitely many primes so that the change-of-basis coefficients are $r$-integral, this minor is invertible modulo $r$, all selected colors are at most $m$, and $D+2<m$. For a connected sum $K$ as above, its log sequence is $\sum_i c_i L_i$ with rational $r$-integral $c_i$, not all zero. Write $c_i=r^e b_i$ with $e\ge0$, all $b_i$ integral at $r$ and some $b_i$ a unit there.

For $s\le m$ at the primitive root the same multiplicative identity holds with these exponents. Indeed clearing the fixed denominators in the formal log relation and exponentiating gives a Laurent polynomial identity. All the $J_s$ belong to $1+h^2\mathcal O$ by (1), where the $r$-adic logarithm and exponential are mutually inverse and preserve the order of the difference from one. Thus rational powers with denominators prime to $r$ are unambiguous. Some selected color satisfies
$$
 \nu\left((J_s(K)-1)/r^e\right)\le D.                               \tag{5}
$$
In fact the sum of the logs with coefficients $b_i$ has some unit Taylor coefficient through degree $D$, by the minor. Truncating these logs at degree $D$ before evaluation is valid since the $k$th log term has order at least $2k-(r-1)\operatorname{ord}_r k$, which exceeds $D$ for $k\ge r$. For $k<r$ no denominator is lost. Since $D<r-1$, the first unit coefficient cannot cancel against earlier coefficients divisible by $r$. This proves (5) by multiplying the logarithm by $r^e$ and exponentiating.

It remains essential to show
$$
                   a_l(K)/r^e\in\mathcal O\qquad (1\le l<m).           \tag{6}
$$
Division of the point values in (1) alone would lose powers of $h$. Instead use the finite free interpolation algebra
$$
 \mathcal B=\mathcal O[Y]/\prod_{j=1}^m(Y-y_j),\qquad
 Q_l=\prod_{j=1}^l(Y-y_j).
$$
By (1) the interpolant for a basis knot is $1+F_i$ with $F_i\in Q_1\mathcal B$. Distinct nodes ensure that evaluation on them is injective. In any product of $k$ of the $F_i$, the coefficient of $Q_l$ has valuation at least $2\max(0,k-l)$. Indeed $Q_1 Q_l=Q_{l+1}+(y_{l+1}-y_1)Q_l$ and each difference belongs to $h^2\mathcal O$, with $Q_m=0$. Apply this $k$ times to the integral product left after factoring out $Q_1^k$.

Expand $\big(\prod_i(1+F_i)^{r^e b_i}-1\big)/r^e$ by the binomial theorem in $\mathcal B$. In total degree $k>0$ choose any positive multi-index entry $k_i$. The identity $\binom{r^e b_i}{k_i}=(r^e b_i/k_i)\binom{r^e b_i-1}{k_i-1}$ leaves a denominator loss at most $(r-1)\lfloor\log_r k\rfloor$ after division. For $k<r$ there is no loss. For $k\ge r$, $l\le (r-3)/2$, the bound
$$
 2(k-l)-(r-1)\lfloor\log_r k\rfloor
$$
is positive and tends to infinity with $k$ (check the left endpoints $k=r^a$). This proves convergence and integrality coefficient by coefficient. Evaluation on the nodes and injectivity give (6).

By (5), (6) and (1), some $l$ has $2l+\nu(a_l(K)/r^e)\le D$. Use (2) after division by $r^e$ and let $d_r=\min_{1\le l<m}(l+\nu(a_l(K)/r^e))\le D$. As in (4), after dividing by $h^{d_r+1}$ the reduction is a nonzero polynomial of degree at most $D-1$. Its coefficients now use the first nonzero residues of the normalized $a_l$. This proves the simultaneous bound, even when the multiplicities are all divisible by large powers of $r$.

## What happens when all colors equal one

**Classical traces.** By [Zentner, Theorem 7.1](https://arxiv.org/pdf/1605.08530#page=53), for every nontrivial knot the image of the $SU(2)$ character variety of the exterior in the cylinder $[0,\pi]\times(\mathbb R/2\pi\mathbb Z)$ contains an embedded homologically essential circle. Here $(\alpha,\beta)$ are the eigenangles of $(\mu,\lambda)$ in a common diagonalization. This circle stays off both boundary circles of the cylinder. Indeed near either endpoint of the meridional interval only abelian representations occur. To see this directly, all Wirtinger generators are conjugate and hence simultaneously close to the same central sign. If $d$ is the maximum operator norm distance between two generator images and each is within $\epsilon$ of that sign, a crossing conjugation changes the understrand image by at most $2\epsilon d$, by subtracting the central sign from the conjugator and comparing the understrand image to the conjugator. Traversing a diagram of $c$ crossings gives $d\le 2c\epsilon d$. Thus near the edge the image is a radial segment $\beta=0$, whose endpoint cannot belong to an embedded circle.

The map $\exp(i(\alpha+n\beta))$ on this circle has absolute degree at least $|n|$, so it attains one at least $|n|$ times, by lifting its argument. Each point extends over $M_n$ and has $\beta\ne0$, hence gives an irreducible representation. Its core trace is $2\cos\beta$. Equal traces would force $\beta'=\pm\beta$ modulo $2\pi$ and therefore $\alpha'=\pm\alpha$ with the same sign. The negative sign is impossible in the interior, so all these traces differ.

Include the trivial character. At $A=-1$ the signed core evaluates to its trace and $u=2$. By the Vandermonde determinant, $\varnothing,x,\ldots,x^{|n|}$ are independent in the classical skein module, and so are the $|n|$ differences
$$
                     x^j-u^j\varnothing,\qquad 1\le j\le |n|.         \tag{7}
$$
If every reduced color is one, gluing any marking to the exterior gives the same WRT value as for the corresponding unknot filling, by expansion on the signed color basis. The latter filling is $S^3$ with zero-framed unknotted core, so all of (7) have identically zero evaluation. In particular the kernel in the integral skein module has an image at $A=-1$ of dimension at least $|n|$.

Over $\mathbb Q[A^{\pm1}]_{(A+1)}$ the submodule generated by (7) is finitely generated over a discrete valuation ring. Its quotient by $A+1$ has dimension $|n|$ by classical independence. Thus its generic rank plus its number of cyclic torsion summands is exactly $|n|$. Its generic span is in the kernel of the [Gilmer–Masbaum evaluation map, Theorem 2](https://arxiv.org/pdf/1804.05746#page=3). Classical independence alone does not rule out torsion.

**Generic independence for a curve component.** Assume the exterior has a one-dimensional irreducible component of $SL_2(\mathbb C)$ characters with nonconstant longitude trace. This includes hyperbolic knots by the holonomy component and the peripheral norm property, as recalled in [Boden–Curtis, Definition 2 and following paragraph](https://arxiv.org/pdf/1411.5647#page=5). For every sufficiently large $|n|$ there are at least $c_K|n|$ distinct traces of the core at isolated noncentral filling characters, for some $c_K>0$.

Here are details of the count. On a finite eigenvalue cover of the component take a smooth projective model with meromorphic peripheral eigenvalues $M,L$. Use an irreducible lift dominating the component. The longitude eigenvalue $L$ is nonconstant. Remove finitely many points covering the missing affine points, intersections with other character components, singularities, $L=\pm1$, and ramification of the function $L$. For large $|n|$ the meromorphic function $f=M L^n$ has degree $|n|\deg L+O(1)$ by its polar divisor. The differential $df/f=dM/M+n\,dL/L$ is nonzero and has only simple poles in a fixed finite set. Its total zero order is bounded independently of $n$ by the degree of a canonical divisor plus the size of that set. Thus the sum of the multiplicity excesses over $f=1$ is bounded as well. Removing the exceptional points still leaves $|n|\deg L+O(1)$ distinct points. A fixed trace $L+L^{-1}$ occurs at most $2\deg L$ times. Since $L\ne\pm1$, the peripheral pair is diagonalizable, so $f=1$ gives a filling representation. Near its exterior character the unique component is this curve and the filling condition cuts a finite set on it, proving isolation. This argument needs no global properness assumption.

For these isolated characters and the trivial one, use [Detcherry, Corollary 4.2, Proposition 4.3 and proof of Theorem 1.5](https://arxiv.org/pdf/2612.22281#page=9). Specifically, any list of links independent on the selected characters is independent in their product of local rings by passing to residues. Extend the list to a basis there using links, over a number field of definition. After inverting finitely many primes this is a basis of the integral model. Corollary 4.2 gives independence at roots of order $2p$ for all sufficiently large primes $p$ and clearing denominators gives independence over $\mathbb Q(A)$. This step uses the localized module results in the cited preprint, not a general assertion of flatness. Taking the links to be the powers of the core starting at exponent zero and applying Vandermonde again proves the generic linear lower bound for the kernel if all colors are one.

The dimension-one component assumption has content. [Boden–Curtis, §2.3](https://arxiv.org/pdf/1411.5647#page=15) discuss untwisted Whitehead doubles with trivial $\widehat A$-polynomial. A curve inside a higher-dimensional character component does not suffice for the isolation argument.

## Checks and the unresolved inference

As a finite check of (3), I tested all 3,708 triples $(r,n,l)$ with primes $5\le r\le43$, $0\le n<r$, $1\le l<m$. To reproduce it, over $\mathbb F_r[H]/H^{m-1}$ expand $Y_i$ (compute the numerator through degree $m$) and $f_i$ by the binomial theorem. Iterate adjacent divided differences with successive denominators $Y_{i+k}-Y_i$ at step $k$. In the first entry of row $k=l-1$, all coefficients below $k$ vanished and the coefficient of degree $k$ was $(n/2)^k/k!$.

At $r=5$, $m=2$ and (2) has only the $a_1$ term. At $r=7$ for an ordinary unit it becomes $G_2 a_2(f_2-f_1)/(u_2-u_1)$. The exponents are $12n$ and $4n$ and their difference is prime to seven for $n\ne0\bmod7$. Thus at this level the only zero is zero unless $a_2$ vanishes at the root. These checks also show why a test at a single small level can lose all information about the higher colors.

A bound on the number of prime exceptions would follow neither from the trace count alone nor just from the uniform necessary condition above. One sufficient route to detection would be to prove both that ordinary units have unbounded $|Z_r|$ along some sequence of prime levels and that a nontrivial knot cannot have all the differences (7) invisible for every filling. The first claim would force the entire colored sequence to be one. The second needs a comparison of classical core traces with WRT evaluations. Generic independence for hyperbolic exteriors proves the existence of many independent vectors in the putative kernel but gives no upper bound on that kernel. Unrestricted injectivity for arbitrary closed manifolds would be too strong by [Kitaeff's mapping torus examples](https://nyjm.albany.edu/j/2026/32-20.html). No such example here is a surgery counterexample. [Trial 23](../jones-trial-23/RESULTS.md) supplies other ways to force the all-colors hypothesis and [Trial 22](../jones-trial-22/colors.md) explains why a nontrivial realization would already give infinitely many prime units. Neither comparison resolves the missing inference.
