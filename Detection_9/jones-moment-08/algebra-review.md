# Independent algebra review of the companion transfer

I checked [the proposed transfer](transfer.md) against [the target](target.md), [the pattern](fresh-wrap.md) and baseline `9886e08473f894aaa4a4941c458e15037a510631`. The reverse implication holds. In fact **every integer power \(r\ge16\)** works in place of 64. No geometric assumption on the prospective unit enters this implication. The geometric constraints apply to the presentation of the knot being tested. The conclusions concern that restricted portion of the fiber of \(W\). Detection and finiteness of prime units remain open.

## Framing and integrality

Let \(t=A^{-4}\), \(\delta=-A^2-A^{-2}\), and use \(AI+A^{-1}e_i\) for a positive braid generator. Let \(w\) be the writhe of the untwisted oriented annular diagram filled into the plane. The unnormalized bracket with contractible circles worth \(\delta\) is \(Fz+Dz^3\), since smoothing preserves winding mod two and the seam meets three strands. With \(e_1=z,\ e_3=z^3-2z\) the closures on the zero-framed unknot have values \(\delta,\ \delta(\delta^2-2)\) respectively. Thus set
\[
 a=(-A^3)^{-w}(F+2D),\qquad b=(-A^3)^{-w}D(\delta^2-2).
\]
Here \(\delta^2-2=t+t^{-1}\). The zero-framed embedding on the companion preserves the self-linking of the chosen pattern framing, since the framing difference times winding squared is zero.

Choose the meridional twist whose framed core gains a positive curl. Its eigenvalue on \(e_j\) is \((-1)^jA^{j(j+2)}\). On the Jones–Wenzl projector the \(j(j-1)\) crossings of the full twist contribute \(A\) each because all turnbacks vanish, and the \(j\) individual curls contribute \(-A^3\) each. The annular closures of these projectors satisfy the Chebyshev recursion. In the pattern the framing gained is one per twist. In fact the three signs \(\epsilon_i\) at the seam give \(3+2\sum_{i<k}\epsilon_i\epsilon_k=(\sum_i\epsilon_i)^2=1\). This cancels the label-one eigenvalue on normalizing, leaving \(A^{12m}=t^{-3m}\) on label three. The opposite convention changes the sign of \(m\). Label one means dimension two, or spin \(1/2\).

Writing \(X=J_2(K;t)=V_K(t)\), \(Y=J_4(K;t)\) in reduced zero framing, the tested identity is exactly
\[
 aX^r+t^{-3m}bY^r=W.
 \tag{1}
\]
These are Laurent polynomials. For the colored inputs I use the conventions and references checked in [Trial 22, the diagonal and the colors](../../Detection_7/jones-trial-22/b-review.md), including [Habiro, Theorem 6.4 and §7](https://arxiv.org/pdf/math/0605314#page=21). Multiplicativity follows also by cutting a colored knot along its projector. Sandwiching any resulting tangle between projectors kills every diagram with a turnback and leaves a scalar times the projector. The scalar is the reduced value. The Habiro expansion is
\[
 J_n(K;t)=1+\sum_{k=1}^{n-1}H_k(t)\prod_{j=1}^k
 (t^n+t^{-n}-t^j-t^{-j}),\quad H_k\in\mathbb Z[t^{\pm1}],
\]
where \(H_k\) is independent of \(n\). In particular both inputs have value one and derivative zero at one.

For a state with \(j\) B-resolutions, \(S\) circles and \(e=1\) or \(3\) essential circles, all exponents in \(A\) after normalization are congruent to \(h-2j+2(S-e)-3w\) mod four. This residue is independent of the state since one smoothing change changes \(S\) by one and \(e\) by an even number. At the oriented smoothing \(h-2j=w\) and \(S\equiv h+1\bmod2\) by the Seifert surface Euler characteristic. The residue is zero. Thus \(a,b\) are integral Laurent polynomials in \(t\), and \(b\) is divisible by \(t+t^{-1}\) there. At \(A=-1\) the crossing choices agree and the curl factor is one, so a winding \(\pm1\) knot has the skein class of the core by a generic free homotopy. This gives \(a(1)=1,\ b(1)=0\) **in \(t\)**.

Since \(S\le S_A+j,\ S\le S_B+h-j\), either coefficient before normalization lies in the \(A\)-interval
\[
 [-h-2(S_B-1),\ h+2(S_A-1)].
\]
For the second coefficient the additional four units at each end from \(\delta^2-2\) are paid for by \(e=3\). The all-A and all-B state disks connected by \(h\) saddle bands give a connected closed surface of Euler characteristic \(S_A+S_B-h\le2\). Thus the common interval has length at most \(4h\le240\). The writhe only shifts the interval. Both widths in \(t\) are at most 60.

## Mason–Stothers with the gcd retained

Write \(\alpha,\beta,x,y\) for the widths of \(a,b,X,Y\) in \(t\), and \(d=\max(x,y)\). If \(b=0\), then \(rx\le32\), so \(x\le2\) for \(r\ge16\). Since \(X=1\) at all third roots by Habiro, its at most three successive powers have distinct residues and only a monomial with coefficient one can remain. The derivative forces \(X=1\).

Suppose \(b\ne0\). Divide (1) by a common Laurent gcd \(g\) and shift all three terms by the same power of \(t\) so their minimum order is zero. The resulting ordinary polynomials are pairwise coprime, since any two common factors also divide the third term. Put \(\gamma=\operatorname{span}(g)\). The largest degree is at least \(\max(\alpha+rx,\beta+ry)-\gamma\). By Mason–Stothers it is at most the number of distinct nonzero roots of their product. The possible root zero uses at most the one subtracted in the theorem. Equivalently, for \(P+Q=R\) the Wronskian \(P'Q-PQ'\) is divisible by \(PQR/\operatorname{rad}(PQR)\) and has degree at most \(\deg P+\deg Q-1\), with the same argument under permutation. A vanishing Wronskian forces all three coprime terms constant and the nonzero-root bound still holds.

Count the roots using \(a,b,X,Y,W/g\). The first two products after division have no new nonzero roots. This gives
\[
 \max(\alpha+rx,\beta+ry)-\gamma
 \le\alpha+\beta+x+y+32-\gamma,\qquad
 (r-2)d\le92.
 \tag{2}
\]
In particular no squarefreeness or irreducibility test is required. The draft's weaker \(A\)-bound \(62D_0\le736\) also checks out at \(r=64\). Indeed \(240+240+128+128=736\). Formula (2) already gives \(d\le2\) for \(r\ge33\).

## A short reduction to power 16

For \(r\ge16\) equation (2) gives \(d\le6\). The coefficients in [fresh-wrap](fresh-wrap.md) give \(W(-1)=293\), \(W(i)=-1\) and \(W(\xi)=-1\) for \(\xi=e^{\pi i/3}\). For a direct check the sums by residue mod six, in order from zero, are \(49,-49,49,-48,49,-49\), and mod four they are \(73,-73,74,-73\). I reran `python3 -IB jones-moment-08/fresh.py`, obtaining the listed 33 coefficients, determinant and doubled residue \(861674\).

At every sixth root \(Y=X\) since the \(n=4\) and \(n=2\) factors agree there and the second vanishes. Hence \(X(-1)^r\) divides 293, and \(X(-1)=1\) since \(2^{16}>293\) and \(X(-1)\equiv1\bmod4\) by the double zero of \(X-1\) at one. At \(i\) the factor \(b\) vanishes, and at \(\xi\) the two colors agree. Thus \(X(i), X(\xi)\) are units in the Gaussian and Eisenstein integers respectively, both of absolute value one. Now \(X-1\) is divisible by
\[
 (t-1)^2(t+1)(t^2+t+1).
\]
At \(i\) and \(\xi\) the displayed product has absolute value \(2\sqrt2\) and \(2\sqrt3\) respectively. Every nonzero element of either integer ring has absolute value at least one. Hence \(X(i)=X(\xi)=1\). Conjugation gives the other roots. Both \(X,Y\) equal one on all sixth roots, and \(Y\) also equals one on all fifth roots by the first Habiro factor.

If a Laurent polynomial \(L\) of width at most six equals one on sixth roots, only the two ends of its supporting interval can coincide mod six. In an interval \([k,k+6]\) covering its support, reduction gives
\[
 L=t^{6j}+c\,t^k(t^6-1),\qquad k\le6j\le k+6.
\]
Here \(L'(1)=0\) implies \(c=-j\). For \(L=X\) evaluate at \(u=i\), and for \(L=Y\) take \(u\) a primitive fifth root. If \(|j|>1\) then
\[
 \left|(u^{6j}-1)/(u^6-1)\right|<|j|
\]
by strict triangle inequality on successive powers of \(u^6\ne1\), contradicting \(L(u)=1\). Invert \(t\) if needed to take \(j=1\) in the nonzero case. Now \(0\le k\le6\) and \(u^k=1\), leaving only \(1\) or \(t^4+t^6-t^{10}\) for \(X\), and \(1\) or \(t^5+t^6-t^{11}\) for \(Y\), up to inversion. The possible second derivatives at one are \(0,-48\) and \(0,-60\). Inversion leaves them unchanged since the first derivatives vanish. Habiro gives \(Y''(1)=5X''(1)\), as the first factor contributes \(2(n^2-1)\) and every higher term vanishes to order at least four. This forces both polynomials to equal one. This last conclusion for \(Y\) applies only when \(b\ne0\).

## Scope of the counts

The forward realization uses \(P\), whose \(b=0\) and \(a=W\) survive all twists by (1). Thus the possible nontrivial roots are exactly all nontrivial units, conditional only on the geometric pattern proof for primeness. There is no general inference that \(J_4=1\) for units.

I checked the count arithmetic assuming the separate topological claims in [transfer](transfer.md). In exact genus \(G\) a fixed root and pattern give boundedly many indices by eventual linearity. The lower bound requires a uniform ambiguity bound for the fixed pattern as the twist varies. For the crossing cutoff and \(16\le r\le64\), \(c(K)\le G/128\) gives \(rg(K)\le G/4\) and cost at most \(60+7.5G+6G+O(1)\le15G\) eventually. For \(c(K)\le N/3000\), \(rg(K)\le64N/6000<N/24\) and every \(N/24\le G\le N/18\) has ample surplus. The cost is at most \(60+960N/3000+6N/18+O(1)<N\) eventually. Distinct genera count disjoint types. The reverse count uses \(rg(K)\le G\le N/2\), boundedly many patterns and indices per genus, and the separate satellite and connected-sum lower bounds on crossing number. The quantitative claims in the draft use power 64. If one uses power 16, replace the 64 in the genus rescaling accordingly. No assertion that 16 is optimal is needed.
