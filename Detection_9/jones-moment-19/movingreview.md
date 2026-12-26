# Independent check of the moving tests

I checked [the cubic construction](moving.md), [the linear construction](linear.md) and Sections 20–21 of [the paper](markers19.tex) against [the target](target.md), based on the Note 19 working files following revision `9886e08473f894aaa4a4941c458e15037a510631`. I used the earlier sections of the paper for the tether count, the topological gluing and recovery theorem and the exponential count of diagrams. I checked the hypotheses needed to reuse them here. The two constructions and the original weighted bounds pass. The final argument below improves the condition to
\[
                         h(N)=o(\log\log G(N))
\]
for arbitrary \(G(N)\to\infty\).

## Linear cost and field

Take any positive even common period \(D\) as in Section 9. With \(p=8D,\ q=4D+1\), we have \(p=2q-2\), so \(\gcd(p,q)=1\). Both cone orders exceed two and \(1/p+1/q<1\). The relations \(p x_1=h,\ q x_2=-h\) give the free cyclic group with \(x_1=qz,\ x_2=-pz,\ h=pqz\). The outer map in order \((a,b)\) sends a slope to \((apq+b(q-p))z\). Its primitive kernel and the fiber have intersection number \(pq\). Applying \(U_j(a,b)=(ja-b,a)\) gives
\[
 (4D-1,32D^2+8D)\ \xrightarrow{8D+4}\ (-4,4D-1)
 \ \xrightarrow{-D}\ (1,-4)\ \xrightarrow{-4}\ (0,1).
\]
Every map has determinant one, so the transformed fiber differs from the recovered meridian. A nonzero twist about that meridian moves the fiber. This verifies the two choices required at the seam. The primitive kernel and surjective boundary map give the same homology and pairing as the original two caps by Sections 12–13. The recognition and site recovery of Sections 14–15 use only these properties, the indicated Seifert piece with unique fiber slope, and the marking-independent zero test below.

In the old tests the initial twist boxes reduce to \(0,-1\), giving \(e+[1]\) and hence a vertical matching up to curls. The three corrections reduce to \(4,0,-4\), giving slopes \(4,-1/4,0\). Each change of exponent is a multiple of the even period, preserving endpoint pairings and the writhe factor. The optional \(D\) twists disappear too. The determinant handles the complex value at \(-1\) as in Section 13. The crossing count is at most
\[
       8D+(4D+1)+(8D+4)+D+4+D=22D+9.
\]

Let \(a,\bar a\) be the roots of \(x^2-x+2\). They have modulus \(\sqrt2\). The monic resultant with \(x^{4D}+1\) is \(|1+a^{4D}|^2\ge (2^{2D}-1)^2>2\). The sequence \(r_n=a^n+\bar a^n\) satisfies the displayed recursion in Section 20, and \((r_2,r_3)\equiv(1,3)\pmod 4\). This pair repeats modulo four, so the resultant is two modulo four. Thus it has an odd prime factor. Both leading coefficients are one, and reduction modulo that prime gives a common root \(y\) in an extension of degree at most two. Repeated roots are harmless. We may extend again to get \(A^4=(-y)^{-1}\).

Now \(y^{4D}=-1\) implies \(y\ne0,1,\ y^D\ne1,\ y^p=1\). The quadratic gives \(y+y^{-1}-1=-y^{-1}=y^{-q}\). At \(t=-y\),
\[
       d^2=-(y-1)^2/y\ne0,\qquad d^2-1=-y^{-q}\ne0 .
\]
The idempotent \(e/d\) gives \(A^{-n}[n]=I+(y^n-1)e/d\) for every integer \(n\). Thus, up to units, the rotated boxes multiply to
\[
                  e\bigl(e+(y^{-q}-1)I/d\bigr)=0 .
\]
The closure form has determinant \(d^2-1\ne0\), so this is the same intrinsic zero test used in the paper. Extension of fields preserves nonvanishing. Every genuine Jones unit passes the nonvanishing input test, independently of the choices of prime and root. Neither a prime \(q\) nor an argument fixed in advance at \(-2\) is needed.

## Cubic construction

For \(q=D+1,\ \ell=D-2,\ p=q^2\ell+q+1=D^3-2D\), the cost is \(D^3+D^2+4D+1\le2D^3\) for \(D\ge4\). The congruences, coprimality, signed kernel calculation and permitted corrections are those of Section 19. The field calculation above uses just \(y^p=1,\ y+y^{-1}-1=y^{-q}\) and \(y\ne0,1\). These suffice also in characteristic two.

Here is an independent check of the existence estimate. Write \(R=x^q+\sum_{i=0}^{q-2}x^i\). Its reciprocal is \(R^*(x)=x^qR(1/x)\). The outer factor \(H\) in [moving.md](moving.md) has \(H(0)=\prod_\rho\max(1,|\rho|)=M\) by factoring directly. There are no boundary roots of \(R\). Indeed
\[
  (e^{i\theta}-1)R(e^{i\theta})=e^{iq\theta}(2\cos\theta-1)-1
\]
can vanish only at \(1,\pm i\), and at \(\pm i\) the right side has modulus \(\sqrt2\) for odd \(q\). Also \(R(1)=q\). Thus \(R/H,R^*/H\) are bounded by one on the disk, by equality of boundary moduli. They equal \(1/M\) at zero and the derivatives there differ by \(1/M\). The disk derivative bound at zero gives \(1/M\le 2(1-M^{-2})\), hence \(M\ge(1+\sqrt{17})/4\).

For every nonidentity \(p\)th root \(\zeta\), the absolute difference between \(|2\cos\theta-1|\) and one is bounded below by a constant times the squared angular distance to \(\{0,\pm\pi/2\}\). This follows by the local orders of vanishing and compactness. Off these angles the distance is at least \(\pi/(2p)\). Including \(\pm i\) separately and using \(|\zeta-1|\le2\) gives \(|R(\zeta)|\gg p^{-2}\), also true at one. On \(|x|\le1+1/q\) the derivative is bounded by \(e\sum_{j=1}^q j\), hence \(|\rho-\zeta|\gg p^{-2}q^{-2}\) for every root \(\rho\) of \(R\), trivially so outside distance \(1/q\).

If \(\big|p\log|\rho|\big|\ge1\), then \(|\rho^p-1|/\max(1,|\rho|^p)\ge1-e^{-1}\). Otherwise write \(\rho=\zeta e^{w/p}\) using the nearest grid angle. On \(|\Re w|\le1,\ |\Im w|\le\pi\), the continuous extension of \((e^w-1)/w\) stays away from zero. Also \(|\rho-\zeta|\le e|w|/p\). This yields the claimed ratio bound \(\gg p^{-1}q^{-2}\). Multiplying with multiplicity and dividing by \(\prod_\rho|\rho-1|=q\) shows that the log absolute resultant with \((x^p-1)/(x-1)\) is at least \(p\log M-O(q\log(pq))-\log q>0\) for large \(D\). All implied constants are absolute. A prime divisor gives a common root over a finite extension. At zero both polynomials are one, and at one their values \(q,p\) are coprime. This excludes both forbidden roots even when the characteristic divides \(p\).

## Uniform counting

Use the oriented nontrivial prime convention throughout. Clearing Laurent powers preserves divisibility by \(t^r-1\). Monic division and the \(r\) distinct complex roots give the claimed equivalence to all evaluations. At any of these other than \(-1\), \(A^{4r}=1\) and the distinct eigenvalues \(A,-A^{-3}\), as well as the writhe scalar, have period dividing \(4r\). Thus \(C_r=88r+9\) works for every positive integer \(r\), including \(r=1\).

Let \(U_N\) count all genuine units through \(N\), let \(U_N(G)\) be the subset with genus at least \(G(N)\), and put \(s_N=\lceil\log_6(4G(N)-2)\rceil\) on the tail where \(G(N)\ge1\). Section 15 gives for **every** \(r\)
\[
                 P_{r,N}\ge U_N,\qquad
                 P_{r,N+C_r}\ge s_N U_N(G).                 \tag{1}
\]
Indeed each of the inputs contributes at least \(s_N\) distinct outputs, and recovery separates different inputs for fixed \(r\). Distinguishing outputs across different \(r\)'s is unnecessary. The absolute exponential bound \(P_{r,N}\le e^{bN}\) follows by counting all diagrams as in Section 16.

For the original proof with \(C_r\ll r^a\) (\(a=1\) or \(3\)), set \(L_{r,N}=\log\max(1,P_{r,N})\). A fraction above a fixed \(\epsilon>0\) forces
\[
       L_{r,N+C_r}-L_{r,N}\ge\log(\epsilon s_N)
                          \ge\tfrac12\log\log G(N)
\]
eventually, uniformly in \(r\). Such a numerator requires \(G(N)\le N\) by the Seifert algorithm, hence \(C_r\le N\) on offending indices in the proposed range for large \(N\). Truncation to \(C_r\le N\le X\) costs at most \(b(X+C_r)C_r\le2bXC_r\) in the telescoping sum for each \(r\). Weighting by \(r^{-a-1-\delta}\) gives bounded means by summability. The proposed divergent threshold therefore forces density zero. For \(G(N)=N^\alpha\), the condition \(h^{a+1}=o(\log\log N)\) implies \((\sup_{N\le X}h(N))^{a+1}=o(\log\log X)\) by splitting off a fixed initial segment. Thus the unweighted proof on \([\sqrt X,X]\) works as written.

## Stronger conclusion by selecting indices

In fact \(h(N)^a=o(\log\log G(N))\) suffices for any \(G(N)\to\infty\) and \(C_r\le c r^a\), \(a>0\). Neither sequence need be monotone.

Fix \(0<\epsilon<1\) and call \(N\) bad if the maximum exceeds \(\epsilon\), using zero for empty fractions. Set \(T_N=\log\max(1,U_N)\), a nondecreasing function bounded by \(bN\). For bad \(N\), (1) gives \(U_N(G)>\epsilon e^{T_N}\). Round \(h(N)\) up to a power of two \(H_N\) so that \(h(N)\le H_N<2h(N)\). Fix an arbitrary \(M>0\). Start far enough out that
\[
             \log(\epsilon^2s_N)\ge M H_N^a,\qquad
             H_N^a\le \log\log G(N).
\]
Select the earliest bad \(N\) on this tail through \(X\), skip the interval \([N,N+\lceil c H_N^a\rceil)\), then repeat from the first remaining bad index.

Suppose the next selection \(N'\) has \(H_{N'}\le H_N\), with a witnessing test \(r'\le H_{N'}\). Then \(N'\ge N+C_{r'}\). Applying (1) at \(N\) for this **later** witness gives
\[
 e^{T_{N'}}\ge U_{N'}(G)>\epsilon P_{r',N'}
          \ge\epsilon s_N U_N(G)>\epsilon^2 s_N e^{T_N}.
\]
Hence \(T_{N'}-T_N\ge M H_N^a\). This comparison uses monotonicity of the total count \(U_N\) and of each fixed \(P_{r,N}\). It works even if \(U_N(G)\) decreases.

Partition the selected heights into maximal strictly increasing runs. Each run contributes at most \(H_{\rm last}^a/(1-2^{-a})\) to the sum of \(H_N^a\). The final heights of all runs except the last are followed by the increases of \(T\) just proved. Their \(a\)th powers sum to at most \(bX/M\). The last height contributes at most \(\log\log X\), since badness forces \(G(N)\le N\le X\). The number of bad indices on the tail is therefore bounded by
\[
            \frac{c+1}{1-2^{-a}}\left(\frac{bX}{M}+\log\log X\right).
\]
Divide by \(X\), send \(X\to\infty\) and then \(M\to\infty\). The bad set has density zero for every \(\epsilon\). The maximum lies in \([0,1]\), so its Cesàro mean tends to zero as well. Taking \(a=1\) proves the announced improvement with the linear construction.

I rechecked the revised Section 21 against this argument. Its constants \(c=97\) and \(194\) follow from \(88r+9\le97r\) and the dyadic sum for \(a=1\). Taking \(\log U_N\) only at selected indices is valid since \(U_N\ge1\) there. The added assertion about lists follows by substituting into the Laurent divisibility relation in each ring. Whenever all arguments satisfy \(t^r=1\), the denominator of the list is at least \(P_{r,N}\), and zero denominators cause no difficulty because \(U_N(G)\le P_{r,N}\).

This controls a high-genus fraction at a common crossing budget. It gives no bound on the bounded-genus exceptions or reduced mod-two Khovanov ranks, and it leaves unknot detection and the possibility of a positive finite number of prime exceptions open.
