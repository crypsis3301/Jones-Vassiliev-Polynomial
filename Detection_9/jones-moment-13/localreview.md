# Independent review of the local factor tests

I started with the supplied proof outline, [target](target.md) and [levels](levels.md), and compared the reconstruction with [strategy13](strategy13.md) afterwards. The frozen archive reference is 9886e08473f894aaa4a4941c458e15037a510631 with Notes 08–12. Both formal asymptotics and the actual-knot lower bound check out. The following refinement gives exact arithmetic criteria for all sufficiently large degrees.

## A criterion for each order

For every integer Laurent polynomial \(F\) with \(F(1)=1\), \(F'(1)=0\), require that equality to one on the tested roots exclude every nonmonomial irreducible rational factor of degree at most \(D\) after clearing powers of \(t\). The other factors have no restrictions. Let \(m(D)\) and \(m_-(D)\) be the least sufficient positive orders when testing all \(n\)-th roots and when exempting \(-1\), respectively. For each prime put
\[
 a_p=\varphi(p^{v_p(n)+1})=(p-1)p^{v_p(n)}.
\]
For all sufficiently large \(D\), uniformly in \(n\), the full test succeeds if and only if
\[
 a_p a_q>D\quad\text{for every pair of distinct primes } p,q. \tag{1}
\]
The exempted test succeeds if and only if (1) holds and **every odd prime through \(D+1\) divides \(n\)**.

For necessity let \(S\) be the product of \(\Phi_r\) over the tested orders \(r\mid n\), including 1. If (1) fails, set
\[
 j=p^{v_p(n)+1}q^{v_q(n)+1},\qquad g=\Phi_j.
\]
Then \(g(1)=1\) and \(\deg g\le D\). In characteristic \(\ell\) the roots of \(\Phi_b\) have order exactly the prime-to-\(\ell\) part of \(b\). Indeed for \(\ell\nmid u\) one has \(\Phi_{u\ell^h}\equiv\Phi_u^{\varphi(\ell^h)}\pmod\ell\) for \(h\ge1\), and \(t^u-1\) is separable. Removing the \(\ell\)-parts of \(j\) and \(r\) preserves at least one of the two strict exponent discrepancies. Thus \(g,S\) have no common root in any characteristic. For the exempted test and an absent odd prime \(p\le D+1\), the same conclusion holds for \(j=2p\). Only \(\ell=p\) could remove the discrepancy at \(p\), and that would require \(r=2\), which is exempt.

In either case the resultant is \(\pm1\), giving \(gB=1+SC\) over \(\mathbb Z[t]\). Then
\[
 F=g(B-C(1)S)=1+S(C-C(1)g)
\]
passes every test, has derivative zero at 1 by the double zero on the right after subtracting 1, and retains the prohibited factor. These witnesses work at every \(D\).

For sufficiency, (1) forces all but at most one prime through \(1+\sqrt D\) into \(n\). Hence \(\log n\ge(1-o(1))\sqrt D\) by the prime number theorem. Part A of [levels](levels.md) now excludes any individual noncyclotomic factor of degree at most \(D\). An independent elementary justification appears below. Each remaining candidate \(\Phi_j\) has \(j\) divisible by at least two distinct primes, since its value at 1 must be a unit. Put \(r=\gcd(j,n)\). If two primes divided \(j/r\), the totient of \(j\) would be at least \(a_pa_q>D\). Thus \(j=r\) or \(j/r\) is a prime power. In the first case \(\Phi_j\) vanishes at a primitive \(r\)-th root. In the second case \(\Phi_j,\Phi_r\) share roots modulo the underlying prime, contradicting \(\Phi_j\mid F\) and \(\Phi_r\mid F-1\) when \(r\) is tested. Integral divisibility follows from Gauss's lemma, and powers of \(t\) are invertible at these roots. For the exempted test every such \(j\) contains an odd prime \(p\le D+1\), hence \(p\mid r\) by the added hypothesis and \(r\ne2\).

## Precision of the minima

Write \(s=\sqrt D\), \(T=\sum_{a\ge2,\ \varphi(p^a)\le s}\log p\), summed over primes, and let \(\vartheta\) be Chebyshev's prime function. Then
\[
 \log m(D)=\vartheta(1+s)+T+O(\log D),\qquad
 \log m_-(D)=\vartheta(1+D)+T+O(\log D).
\]
Indeed (1) implies that at most one prime fails to occur to its full prescribed exponent in the least common multiple of prime powers with totient at most \(s\). The omitted logarithmic contribution is at most \(\log(2s)\), since \(p^a\le2\varphi(p^a)\). Conversely the least common multiple satisfies (1), and adjoining all primes through \(D+1\) gives the second upper bound. Prime squares contribute \(\vartheta((1+\sqrt{1+4s})/2)\), and powers of exponent at least three contribute \(O(s^{1/3}\log s)\) by bounding the number of bases and the contribution of each. Thus \(T\sim D^{1/4}\), giving both proposed leading asymptotics. The correction is relative to \(\vartheta\), whose error from replacing it by its argument is not estimated here.

## Checking noncyclotomic exclusion

The relevant analytic dependencies of A are [Voutier, theorem and Corollary 2](https://arxiv.org/pdf/1211.3110#page=3) and [Bugeaud, Luca, Mignotte and Siksek, §8.2, Theorem 3, second inequality](https://www.numdam.org/item/10.5802/jtnb.642.pdf#page=17). The latter applies to \(\beta^n-1\ne0\), allowing complex fields. With \(H=\log M(g)\), \(d=\deg g\), the bound on the modified height is \(H+4\), using the Mahler measures of \(g\) and its reciprocal. Since \(H\gg(1+\log d)^{-3}\), the resultant logarithm is \(nH+O(d^3(1+\log d)^4(1+\log n)H)\). The total over all tested roots contributes zero and the remaining term is at most \(H+d\log 2\), impossible uniformly at the above exponential lower bound on \(n\).

The elementary alternative of [strategy13](strategy13.md) also works when one small prime is missing. Here is a variant requiring six primes per order. A primitive noncyclotomic irreducible \(g\) with nonzero constant term satisfies \(H\gg1/d\). It suffices to consider monic \(g\), as otherwise \(M(g)\ge2\) after choosing positive leading coefficient. Choose a prime \(4d<P<8d\). For a root \(\alpha\) let \(L=\mathbb Q(\alpha^P)\) and \(b=[\mathbb Q(\alpha):L]\le d<P\). The relative norm \(z\) of \(\alpha\) satisfies \(z^P=(\alpha^P)^b\). Bézout for \(b,P\) gives \(y\in L\) with \(y^P=\alpha^P\). Since \(\mathbb Q(\alpha)\) cannot contain a primitive \(P\)-th root by degree, \(\alpha=y\). Consequently the \(P\)-th powers of the \(d\) roots are distinct. Their monic polynomial \(g_P\) is integral and congruent to \(g\) modulo \(P\) by Frobenius. It has no common root with \(g\), as otherwise the power map permutes the roots and all are roots of unity.

Multiplication by \(g_P\) on \(\mathbb Z[t]/(g)\) is zero modulo \(P\), so the resultant is divisible by \(P^d\). The Vandermonde on the two sets of roots has absolute value at least \(P^d\), by the cross resultant and the nonzero integral discriminants. Hadamard on its rows gives at most \((2d)^d\exp((P+1)(2d-1)H)\), proving the claimed bound.

Take \(D+1\) distinct products \(k\) of six distinct primes dividing \(n\) in \((s/2,s]\). There are \(\gg D^3/(\log D)^6\) such products by (1) and the prime number theorem, and \(k,\varphi(k)\asymp D^3\). For every root of \(g\), replace it by its reciprocal if outside the closed unit disk, yielding the list \(\beta_i\). From the unit evaluations and reciprocity,
\[
 1=|\operatorname{Res}(g,\Phi_k)|=e^{\varphi(k)H}\prod_i|\Phi_k(\beta_i)|.
\]
Some \(\beta_i\) has \(|\Phi_k(\beta_i)|\le e^{-cD}\) for an absolute constant \(c>0\).

For \(|z|\le1\), \(|1-z^e|\gg\operatorname{dist}(z,\mu_e)\), where \(\mu_e\) denotes the set of \(e\)-th roots. For left side below \(1/2\) take the principal logarithm of \(z^e\) and divide by \(e\) to see this, and otherwise use distance at most two. In the Möbius product for \(\Phi_k\) there are at most 64 terms. Outside the \(k^{-3}\) neighborhoods of \(\mu_k\) each numerator has size \(\gg k^{-3}\) and each denominator is bounded by two, contradicting exponential smallness. Inside such a neighborhood about \(u\), terms for \(u^e\ne1\) have size \(\gg k^{-1}\) by separation. The others have size comparable to \(e|z-u|\) by summing the geometric series after dividing \(z\) by \(u\). At a proper-order root the net exponent of \(|z-u|\) is zero, again leaving a polynomial lower bound. Thus \(u\) is primitive. Distinct \(k\le D^3\) yield distinct primitive roots separated by at least \(4D^{-6}\), exceeding the sum of two radii \(O(D^{-9})\). This requires \(D+1\) different entries in a list of length at most \(D\).

## Jones polynomial witnesses

I checked [Mroczkowski, Theorem 2](https://arxiv.org/pdf/2102.10364#page=3) and [Proposition 1](https://arxiv.org/pdf/2102.10364#page=5). With \(k\ge2\), the knots \(W_{k-1,k}\) and \(W_{2k-2,k-1}\) yield respectively \(N=k^2+k-1\) and \(N=2k^2-1\), with
\[
 Q_N=t^{-(N-1)/2}(1+t^N)/(1+t).
\]
In the second family the parameter appearing in Theorem 2 is \(k-1\). The examples used here are nontrivial prime knots. For \(k\equiv0\bmod 2n\), \(N\equiv-1\bmod 2n\), so the shift at a tested \(\zeta\ne-1\) equals \(\zeta\) and the quotient equals \(\zeta^{-1}\). At \(-1\) the absolute value is \(N\). If an odd prime \(p\le D+1\) is missing from \(n\), require \(p\mid N\) by imposing a second congruence on \(k\) modulo \(p\). This works for the first family when 5 is a square and for the second when 2 is a square. In either case the odd multiple \(N\) of \(p\) gives \(\Phi_{2p}\mid Q_N\) of degree \(p-1\). For primes away from 2 and 5, quadratic reciprocity gives the two conditions \(p\equiv\pm1\bmod5\) or \(p\equiv\pm1\bmod8\). Their union occupies 12 of the 16 reduced classes modulo 40. The prime number theorem for fixed progressions yields the lower bound \((3/4-o(1))D\) on the log of the least sufficient order even when restricted to actual prime knots. It does not determine the sharp constant.

At the first proposed least common multiple with \(-1\) exempt, the only possible small factors have \(r=2\), hence \(j=2p^a\) with odd \(p\nmid n\). In fact \(a=1\) because \(p-1>s\) implies \(\varphi(p^2)>D\). The determinant and Conway coefficient consequences in [strategy13](strategy13.md) follow by the stated pairwise factor calculation and \(V''(1)=-6a_2\). The local exclusions supply no required transformation of a hypothetical nontrivial Jones unit. They do not improve the frozen bounds on crossing number, reduced mod-two Khovanov rank or prime counts, or establish strict geometric exclusion. Both global questions in [target](target.md) remain open.

## The constant for the entire two-parameter family

There is a matching upper bound for the class of arbitrary connected sums of \(W_{x,y}\) with \(x\in\mathbb Z,\ y\ge0\), allowing mirrors. This includes the nonsymmetric Jones polynomials. For an odd prime \(p\), some member admits a factor \(\Phi_{2p}\) if and only if 2 or 5 is a square modulo \(p\), counting zero. Sufficiency was proved above by the two symmetric subfamilies.

For necessity, [Mroczkowski's Theorem 1](https://arxiv.org/pdf/2102.10364#page=3) gives, up to a monomial and the denominator \(t^2-1\), the numerator
\[
 -t^A+t^B+t^C-t^E+t-1,\qquad
 (A,B,C,E)=(xy+2x+1,\ xy+x+2y+2,\ xy+x+y+1,\ xy+3y+1).
\]
Take \(t=-\zeta_p\). Fold the exponents modulo \(p\) after absorbing signs. Vanishing forces the folded coefficients to be all equal by the minimal polynomial of \(\zeta_p\). Their sum is zero because the numerator vanishes at \(-1\), so each is zero. The final two terms give negative signs at 1 and 0. Thus among \(A,B,C,E\), two exponents coincide modulo \(p\) and the other two are 1 and 0 in some order. These are necessary congruences even in the presence of repeated residues.

Write \(f(z)=z^2+z-1\) and \(h(z)=2z^2-1\). The possibilities follow from the four differences \(A-B=x-2y-1,\ C-E=x-2y,\ A-C=x-y,\ B-E=x-y+1\).

| Equal pair | Constraint | Remaining zero exponent |
|---|---|---|
| \(A=B\) | \(x=2y+1\) | \(E=h(y+1)\) |
| \(C=E\) | \(x=2y\) | \(A=h(y+1)\) |
| \(A=C\) | \(x=y\) | \(E=f(y+1)\) |
| \(B=E\) | \(x=y-1\) | \(A=f(y)\) |

If \(A=E\), then \(2x=3y\) and \(B-C=y+1=\pm1\). The choices \((x,y)=(0,0),(-3,-2)\) give remaining exponents \(\{1,2\}\). If \(B=C\), then \(y=-1\) and \(A-E=2x+3=\pm1\). The choices \(x=-1,-2\) give remaining exponents \(\{-1,0\}\). Both cases are impossible for odd \(p\). Thus the table forces a root of \(f\) or \(h\) modulo \(p\), as claimed. Reciprocation preserves the factor and products create no new irreducibles.

Adjoin only the indicated square-condition primes through \(D+1\) to the first least common multiple. At this multiple every surviving small factor would have to be \(\Phi_{2p}\) with \(p\) absent, which the criterion excludes. The new order has log \((3/4+o(1))D\), matching the lower bound. This remains sharp for the single-knot family itself. Improving the unrestricted knot lower bound by forcing additional missing primes of size comparable with \(D\) requires examples outside this class.

### A stronger bound for the family

In fact if \(V_{W_{x,y}}\) vanishes at a primitive \(j\)-th root \(\xi\) and a prime \(p\ge7\) divides \(j\), then it vanishes at a primitive \(2p\)-th root. Group the six terms of the numerator by exponent modulo \(p\). Each group sums to zero. Indeed, the degree of \(\xi\) over \(\mathbb Q(\xi^p)\) is \(p\) if \(p^2\mid j\). Otherwise it is \(p-1\) and one can write \(\xi=\eta\zeta_p\) with \(\eta\) in the base field and \(\zeta_p\) primitive. The relation on the \(p\) coefficients then forces equality of all coefficients, and at least one is absent since \(p>6\).

There are at least two groups since the last two exponents are distinct. Every group has size at least two. Four terms of modulus one summing to zero split into opposite pairs, since a nonzero sum of two unit vectors determines that unordered pair. Two groups of size three would force the multiset of \(A,B,C,E\) modulo \(p\) to be \(\{0,0,1,1\}\). The difference identities above exclude simultaneous \(A=B,C=E\) and simultaneous \(A=C,B=E\). The last pairing \(A=E,B=C\) forces \(y=-1,x=-3/2\), hence \(A=-1/2\), impossible. Thus all terms pair off, with cancellation in each pair.

The pair among the first four terms must be a row of the table modulo \(p\). In each row the term matching \(t\) has positive sign, so \(j\) is even. All paired exponents agree modulo \(j/2\). In each row the equality in the second column persists modulo \(j/2\), and the exponent paired with the constant term is the third column, zero modulo \(j/2\). These quadratic values are always odd, forcing \(j/2\) odd. Raising each signed term to the odd power \(j/(2p)\) preserves the cancellations and produces the claimed zero. The denominator is nonzero there.

Consequently the minimum in this family has log
\[
 \sum_{\substack{p\le D+1,\ p\ {\rm odd}\\ 2\text{ or }5\text{ square mod }p}}\log p+O(\log D).
\]
For the upper bound, take the product of the indicated primes and additionally include by least common multiple every power of 2, 3 or 5 through \(2D^2\). Part A excludes the small noncyclotomics. For any cyclotomic candidate, \(j\le2D^2\) by the totient formula. If \(j\) has a prime divisor \(p\ge7\), then \(p\le D+1\) and the forced factor \(\Phi_{2p}\) vanishes at a tested root. Otherwise \(j\mid n\) and \(j>2\), also impossible. The matching lower estimate is the prime-by-prime CRT argument above.

One can even replace the error by \(O(1)\) and the extra powers in this upper bound by the fixed multiple \(900=2^2 3^2 5^2\). If \(p^3\mid j\) for \(p=2,3,5\), group by exponents modulo \(p^2\). The extension degree over \(\mathbb Q(\xi^{p^2})\) is exactly \(p^2\), so all groups again vanish. The two groups of size three are impossible by the same differences modulo \(p^2\), since \(2x=-3\) has no solution modulo 4 and \(-1/2\) is neither 0 nor 1 modulo 9 or 25. The last two pairings outside the table are impossible modulo any modulus greater than two. For \(A=E\), one has \(2x=3y\) and \(y+1=\pm1\), giving \(B+C=3(y+1)^2=3\). For \(B=C\), one has \(y=-1\) and \(A+E=-1\). Neither equals the required sum 1. Thus the table still applies. The oddness of \(j/2\) excludes \(p=2\), and \(f,h\) have no root modulo 3, excluding \(p=3\). When \(p=5\), raising to the odd power \(j/10\) forces the tested factor \(\Phi_{10}\). Every remaining order supported on \(2,3,5\) divides 900.
