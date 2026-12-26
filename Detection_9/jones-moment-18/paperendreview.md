# Independent review of the closing argument in Note 18

I checked the seven sections from “Can the reflected bracket recognize a unit?” through the end of [fillings18.tex](fillings18.tex) against [the target](target.md). The initial manuscript had SHA-256 prefix `1be98b749a04`. I rechecked the revision with the phase-independent squared moduli and the final panel giving the unknot isotopy. The revised seven sections have SHA-256 prefix `f2e4f3681b00` from the line containing that section heading through the end of the file. The comparison uses Jones-Vassiliev-Polynomial at `9886e08473f894aaa4a4941c458e15037a510631` and the prototype through Note 17. I used the manuscript, its earlier bracket identities, the supplied script and transcript, and the cited local dependencies. I did not consult other Note 18 reviews.

**Verdict.** The two-parameter norm criterion, including the simultaneous list, and both six-plat examples check out. The criterion characterizes ordinary Jones equality to one. Its reverse argument begins with a nonunit and supplies no proof that a nontrivial knot is a nonunit. The two prime knots separate a necessary condition from the frozen tests. They already violate the stronger polynomial disjunction in Note 13. Neither global detection nor the possibility of finitely many positive prime exceptions is settled.

## Norm and lifting

For entries $a,b$ write $F=a+db$, $s=d^2$ and $v=1-s$. Expanding $F\bar F$ gives $v a\bar a+dH$. In the reflected gluing any common boundary change cancels with its reflected inverse. Equivalently a quarter-turn preserves the Gram form by swapping entries, and the half-twist $AI+A^{-1}E$ has adjoint $A^{-1}I+AE$ whose product with it is the identity. Framing monomials cancel too. Thus an unmarked tangle admitting any rational unit filling has $Q=P\bar P$ after moving that filling to the cap and removing the common phase of the through entry.

Both zeros of $v$ kill $1-N$. At $A=e^{i\pi/3}$ one has $d=A+A^{-1}=1$ and $x=-A^{-4}=e^{-i\pi/3}$. Conjugation gives the other root. Monic division gives the claimed integrality. The equality $N=1$ forces a signed monomial by span, then $V(1)=1$ and $V'(1)=0$ force $V=1$. Moreover $R(1)=\det(K)^2\ne0$.

The two added boxes have unknot cap, and their through-entry norms are $G(x^m)/s$ and $G(x^n)/s$ by the displayed formula for $a_{D_j}$. This yields $L=s^2 B_0+R G(z)G(w)$ upon specialization. If $P\bar P=s^2 Q$, then $(x-1)^2$ divides $P$ since inversion preserves that valuation and $s=-(x-1)^2/x$. The zero case is immediate.

The constant coefficient of a specialized norm bounds the sum of the absolute integer coefficients of its factor by $\|L\|_1$. Enumerating signed terms and partitions with zero coefficient sum therefore gives finitely many integral affine systems. Each such system is sufficient even with accidental further coincidences, and every successful pair occurs in one. A projection of rank two has rational affine span the plane. A rational section of the linear equations lifts the matching identities after clearing denominators. This produces a norm for $L(X^k,Z^k,W^k)$. Over $\overline{\mathbb Q(X)}$ both factors have the same number of distinct $(Z,W)$ monomials by inversion, so a unit factor would force their product to be a monomial. The curve argument below contradicts all other factorizations. A rank-one translate contributes $O(M+1)$ lattice points in the box and meets $(m,m^2)$ at most twice.

## The curve and a uniform finite list

With $Y=x+x^{-1}$, the exclusions on $x$ follow by avoiding the zeros of
\[
 (1-x)Y,\quad Y^2-4x,\quad x^2Y^2-4x,\quad
 (1+x)^2Y^2-16x,\quad (1+x)Y .
\]
They have bounded total Laurent span. They ensure that $G$ has four simple nonzero zeros and every finite value except possibly the critical value of $g$ has a simple preimage. Indeed the two inverse images under $g$ cannot both be branch inputs of $z+x/z$.

For $c\ne0$, at any zero of $G(W^k)$ the quadratic in $S$ has discriminant of valuation $-1$. The extension has degree two with ramification there, and $S$ has pole order one upstairs. At least one $\sigma=\pm2\sqrt x$ has $c/g(\sigma)$ away from the critical value. Choosing a simple preimage under $G(W^k)$ is legitimate since the power map is unramified on the torus. Here the branch $S=\sigma$ is unramified and $S^2-4x$ has a simple zero. The next extension for $z$ thus has degree two. At the pole of $S$, the roots of $z^2-Sz+x$ split locally with orders $1,-1$. Eisenstein at the zero of $z$ gives the final degree $k$, including the trivial case $k=1$. Recovering $z,S$ from $Z$ proves degree $4k$ over the field in $W$. The leading and middle coefficients after clearing $Z$ powers have no common nonunit factor, by $c\ne0$. This proves the needed Laurent irreducibility.

For diagrams with at most $C$ crossings, both $R$ and $N$ have mass at most $16^C$ and span at most $3C$. Reciprocity puts zero between their extremal powers. Thus the nonzero product $(N-1)R$ has span at most $6C$ and mass at most $2\cdot256^C$. The prime interval in the manuscript works since $\log 256 <20$. Within a norm-one group of order $p+1$ the bad indices cost at most $(p+1)p^{-1/8}\tau(p+1)=o(p)$ by the stated elementary divisor bound. The polynomial zeros cost at most $6C$, leaving a choice of order $M>6$ with $k=(p+1)/M\le p^{1/8}$. In particular $v,s,R$ are invertible there.

Under the two fractional linear maps, the denominator in each affine coordinate $u$ is $(u^2-b^2)^{2k}$ up to a scalar. This has no rational zero. Coefficient Frobenius inverts both maps and $x$, preserving the product. The projective change preserves geometric irreducibility, and clearing the reduced denominators introduces no components. The total degree is at most $8k$. The cited affine estimate costs at most $64k^2\sqrt p+8k$ from $p+1$. At most $4k$ bad first coordinates each lose at most $4k$ points, since $c\ne0$. Together these costs are $o(p)$.

Each surviving pair of powers has at most $k^2$ preimages. The $k$ lifts per coordinate into $[0,p]$ recover at least $p/2$ pairs. The two choices $m$ and $m+p+1$ have distinct logarithmic derivatives because $p+1$ is nonzero modulo $p$ and the other factors in the shift formula are nonzero. Different initial pairs have disjoint choices. Avoiding the derivative of the target gives a simple root of $Q$ with irreducible reciprocal quadratic minimal polynomial. A nonzero reduction of a Laurent norm has even valuation there. The shift fits the square of side $80C+1$. There are $O(C^5)$ quadruples and each accepts a proportion $\gg C^{-1}$ of the square. Removing at least the average at every step gives $O(C\log(2C))$ choices with absolute constants. Enlarging the budget once for small $C$ is valid.

## Independent verification of the six-plats

Running `python3 -I jones-moment-18/plats18.py` reproduced [the transcript](plats18.txt) exactly. I also computed the entries with a two-dimensional tensor representation independent of the script's matching recursion. To reproduce it, take cup $u$ and cap $w$ with entries $(1,-A^{-2})$ and $(-A^2,1)$ on $01,10$, zero otherwise. Their contraction is $d$ and the two straightening identities hold. Start with $u^{\otimes3}$. Apply $A^\epsilon I+A^{-\epsilon}uw$ on successive adjacent bit pairs for letter sign $\epsilon$. Contract with caps on $(12)(34)(56)$ for the original and $(12)(36)(45)$ for the turnback. After multiplying by $A^{-6}$ these scalars give $df$ and $dY$. Divide the first exactly by $d$ and use $t=A^{-4}$. For the cut marked with original closure $E$, $f-dY=va$ uses the same writhe correction on $a$ as on both closures. This phase cancels in $P$.

| $(k,r,s)$ | Letters | Degrees | Mass | $D^9f(1)$ | $Df(i)$ | $j$ | Remainders of $t^j(P,DP)$ |
|---|---:|---|---:|---:|---|---:|---|
| $(10,2,2)$ | 322 | $[-49,79]$ | 2419941287 | 19595520000 | $-128i$ | 130 | $0,3+10t$ |
| $(20,-4,4)$ | 610 | $[-99,163]$ | 1482595470802655 | 2508226560000 | $0$ | 263 | $0,32+9t$ |

Here $D=t\,d/dt$. Both folds modulo $t^k-1$ give one. The lower moments agree with one through order eight at one and two at minus one, and $f(i)=1$. The quadratic discriminants $6\bmod13$ and $14\bmod41$ are nonsquares. The simple factors obstruct every rational unit filling of the indicated cuts.

The prefix of the braid is a commutator of pure braids, so the oriented writhe of the prefix is zero. The suffix has writhe two and joins the cap pairs into one cycle. Primality follows from the nonzero span, at most three bridges, Schubert's bridge formula, and the fact that every nontrivial two-bridge knot has determinant greater than one. The middle $D^{-k}$ is on mixed strands. Inserting $D^k$ there cancels that block and the conjugate with its inverse. The remaining $D^k$ next to the top cap disappears by moving the cap on strands one and two through the rotation, leaving one strand. The two-crossing plat is the unknot. This argument proves the topology independently of $f_k=1$.

## Every mixed disk and the comparison

The two eigenvalues in [Note 13, Theorem 12](../jones-moment-13/levels.tex) give $f_j=f+(t^{-3j}-1)b$ without requiring $f=1$. Integrality uses the cube-root evaluations. Reality at $i$ first forces $b(i)$ real from $j=2$ and then zero from $j=1$. Hence values agree at $i$ and logarithmic derivatives agree there for $4\mid 3j$.

For each multiple $N$ of three up to the span, I enumerated all $N$ starting residues of the length-$N$ interval, folding the tensor polynomial and shifting the lift $a$ by $-a'(1)$. This shift is divisible by $N$ by congruence and $f'(1)=0$. The only survivors were one, for $N=3,6,15,30$ in the first row and $3,6,12,15,30,60$ in the second. Evaluation at $-1$ for odd $N$, or differentiation at $-1$ for even $N$, forces $b(-1)=0$.

For larger $N$ a different normalized lift is $t^{-mN}(f+(t^N-1)P)$ for a proper nonempty prefix $P$ with $m=P(1)$. The value and derivative tests give the manuscript's geometric sum for $P(i)$, using $f(i)=1$. All prefixes have nonzero imaginary part. Those with both coordinates of magnitude at most one end at degree $-49$ in row one and $-99,162$ in row two. They give respectively $(-i,1)$ and $(i,1),(1+i,0)$ for $(P(i),m)$. The required sum would be one for $m=1$ or zero for $m=0$. Thus only $f_j=f$ can survive, forcing $b=0$. In both ranges a single short output forces all determinants on that disk to be one. Span is bounded by crossing number, proving the frozen mixed-disk condition for every disk. Primality and the unit case for the unknot cover every connected summand.

For completeness I checked how the other frozen tests apply.

* The fold, the Taylor data and $a_2=-f''(1)/6$ give C0. The bridge bound gives F1 by the satellite bridge inequality, with boundary-generated homology for the trivial companion.
* For F2 use the propagation proof at the end of Note 13 with $A$-radii $316,652$ in place of $268$. At width two $4(240h+864\ell+4)>2(6h+6\ell+652)$ for $h\ge0,\ell\ge2$. At width at least three the cost $C$ used there is at least $180$, so $C'\le C+652\le5C\le(d-1)C$. These are the required allowances in the all-presentations argument.
* Graded Euler characteristic bounds reduced mod-two rank below by the displayed masses and occupied half-quantum span below by $128,262$. For signature, an oriented saddle on the opposite strands atop the middle full-twist region produces the same link with or without those twists, by sliding the cap as above. Reversing the second saddle gives a genus-one cobordism to the unknot. Hence $|\sigma|\le2$. The symmetric Alexander polynomial satisfies $\Delta(-1)\equiv1\bmod4$ and determinant one forces $\Delta(-1)=1$. A size $2g$ Seifert matrix has symmetrization of determinant $(-1)^g$, so $4\mid\sigma$ and $\sigma=0$.

The crossing numbers lie in $[128,322]$ and $[262,610]$ respectively. These are distinct nonunit primes already excluded by the stronger disjunction because $c(K_k)=0$ and $f_0\ne1$. No lost numerical value, rank bound for actual units or change in the asymptotic count of oriented prime units follows.
