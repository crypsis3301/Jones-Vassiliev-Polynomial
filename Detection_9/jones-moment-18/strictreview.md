# Independent review of the two six-plats

**Accepted for the frozen comparison.** Both knots in [strategy.md](strategy.md) are nontrivial primes that pass every specified test and have zero determinant curvature. On the stated cut of each, no rational filling yields a Jones unit. The two spans are different, so the knots remain distinct even allowing reflection or reversal.

I used the supplied baseline `9886e08473f894aaa4a4941c458e15037a510631` plus prototype Notes 08–17. I read the [target](target.md), the [precise comparison](../jones-moment-14/target.md) and the candidate argument before independently deriving the checks below. The strategist sent me the second set of parameters and proposed numerical answers. I checked both using a separate bracket computation and also ran the candidate code with the specified substitutions. This is local mathematical and computational review, relying on the standard knot-theory results cited in the local notes.

## Scope of the comparison

[Notes 15](../jones-moment-15/target.md), [16](../jones-moment-16/target.md) and [17](../jones-moment-17/target.md) retain the class fixed in Note 14. Its mixed-disk requirement for **every connected summand** and **every mixed three-point disk** is
\[
  (\exists i\ \det K_i>1)\ \Longrightarrow\
  (\forall j\ne0\quad c(K_j)\ge 3|j|).
\]
The hypotheses matter. Both examples fail the stronger polynomial disjunction of [Note 13, Theorem 12](../jones-moment-13/levels.tex#L925) on a visible disk. They also fail the nonzero-index conclusion of [Note 16](../jones-moment-16/three-strands.md) there. Neither stronger conclusion belongs to the frozen list. The twentieth-root diagnostic T in [Trial 26](../../Detection_7/jones-trial-26/BASELINE.md) is additional to C2. The second example passes it as well.

## Independent bracket calculation

Use the candidate's word \(W=[D^k,gD^kg^{-1}]\sigma_2\sigma_4\), with \(D=(\sigma_1\sigma_2)^3\), \(g=[[\sigma_2^2,\sigma_3^x],\sigma_4^y]\) and \((k,x,y)=(10,2,2),(20,-4,4)\). The prefix before the last two letters is pure. In labels at the top the bottom matching is \(13,25,46\). Joining with the top matching gives the cycle \(1,2,5,6,4,3\). The arrows \(+--++-\) agree with both matchings. Writhe adds on the pure blocks, vanishes on their commutator and is \(+2\) on the suffix. The two lengths of \(g\) are 20 and 32, giving \(24k+4|g|+2=322,610\) crossings.

I computed from bottom to top using \(z=A^{-2},\ d=-z-z^{-1}\). Strip \(A^\epsilon\) from each crossing of sign \(\epsilon\) in the braid word, retaining \(1+z^\epsilon e_i\). The exponent sum is two, so together with the writhe correction the stripped scalar is \(A^{-4}=z^2\). Use the following five matchings in order.

| Index | Pairs | \(e_1\) | \(e_2\) | \(e_3\) | \(e_4\) |
|---|---|---|---|---|---|
| 1 | 12,34,56 | * | 3 | * | 2 |
| 2 | 12,36,45 | * | 4 | 1 | * |
| 3 | 14,23,56 | 1 | * | 1 | 4 |
| 4 | 16,23,45 | 2 | * | 5 | * |
| 5 | 16,25,34 | 1 | 4 | * | 4 |

A star keeps the matching and multiplies by \(d\). Every other entry joins the indicated adjacent endpoints and their former partners. For \(f\) start with \(z^2\) in position 1. For the alternative reconnection \(Y\) start in position 2, obtained by applying \(e_4\) directly to position 1. Run the letters of \(W\) in reverse order with their original signs. Close with row \((d^2,d,d,1,d)\), determined by the number of circles minus one. In this way the check of the second closure avoids the auxiliary crossing and the formal writhe correction for \(h\).

Write \(D_t=t\partial_t\), \(t=z^2\). The following results use exact integers. The nonzero coefficients of \(f\) occupy every degree between the endpoints.

| Quantity | \(k=10\) | \(k=20\) |
|---|---:|---:|
| Degree interval | \([-49,79]\) | \([-99,163]\) |
| Coefficient mass | 2419941287 | 1482595470802655 |
| \(f\bmod(t^k-1)\) | 1 | 1 |
| \((D_t^j f)(1)\), \(1\le j\le 8\) | all zero | all zero |
| \((D_t^9 f)(1)\) | 19595520000 | 2508226560000 |
| \((f,D_tf,D_t^2f)(-1)\) | \((1,0,0)\) | \((1,0,0)\) |
| \((f,D_tf)(i)\) | \((1,-128i)\) | \((1,0)\) |

These checks give [C0](../../Detection_7/jones-trial-25/BASELINE.md) since \(a_2=-f''(1)/6\) and ordinary and logarithmic derivatives give equivalent vanishing through the indicated orders at a nonzero point. The Taylor expansion along \(t=-e^{i\theta}\) gives curvature zero. The Jones span bounds the respective minimum crossings below by 128 and 262. Graded Euler characteristic bounds reduced mod-two Khovanov rank below by the masses and occupied half-quantum span below by the Jones spans. This meets \(h\ge9,\ J\ge4\) of [Note 13](../jones-moment-13/levels.tex#L1069). The extra \(J=3\) restrictions do not apply. The Floer interval inequality under its stated inputs and the [Bar–Natan exponent bound](../../Detection_7/jones-moment-04/cuts.tex#L68) hold generally for actual knots. These are the rank and width conventions in the frozen list.

## Signature, primality and F1

Deleting the middle \(D^{-k}\) cancels the two conjugate blocks, leaving \(D^k\sigma_2\sigma_4\). A cap on strands 1 and 2 slides across a full twist by carrying its short arc with the rotating three points at each height. It avoids point 3 throughout, returns after full turns and leaves only a braid of one point in the disk, isotopic to the straight strand. This removes the initial twists and leaves a two-crossing knot, necessarily the unknot.

Immediately before the middle block the first two directions are opposite by purity. An oriented saddle there puts just such a cap at the head of the block. Its oriented output is therefore identical up to isotopy for the original and deleted diagrams. The saddle and the reverse saddle form a connected orientable cobordism of Euler characteristic \(-2\) between knots, hence genus one. By the signature bound \(|\sigma|\le 2g_4\le2\). For a \(2g\)-row Seifert matrix \(S\), the symmetric normalization gives
\(\Delta(-1)=(-1)^g\det(S+S^t)\equiv\Delta(1)=1\bmod4\)
by pairing opposite exponents. Determinant one makes this value \(+1\), so the negative index is congruent to \(g\bmod2\). Thus \(4\mid\sigma\) and \(\sigma=0\).

The six-plat has bridge number at most three. By bridge additivity minus one, a nontrivial decomposition would have two two-bridge factors. Each would have determinant one by multiplicativity, impossible for a nontrivial two-bridge knot by the lens-space description and rational knot classification. The polynomial spans exclude the unknot. For [F1](../../Detection_7/jones-trial-25/01/VERDICT.md), the winding has absolute value at least two in every relevant presentation. A nontrivial \(L^{\#s}\) would require at least four bridges by the satellite inequality. For \(L=U\) each connected lift of its exterior is a finite cover of a solid torus, itself a solid torus. Boundary homology surjects integrally, as required. These use the classical inputs cited in [Note 13](../jones-moment-13/levels.tex#L1085).

## F2 on arbitrary presentations

I checked the propagation argument of [Trial 25](../../Detection_7/jones-trial-25/02/forward.md) at the original [F2 threshold](../../Detection_7/jones-trial-25/02/VERDICT.md) with any target radius \(R\le652\) in \(A\). This includes \(316,652\) from the table independently of the presentation. Width one and identity braids are immediate. Otherwise purity gives \(\ell\ge2\). At width two the signed exponent is a nonzero even \(a\), with \(|a|\le\ell\). The two normalized monomial exponents are \((-2a,-6a)\) or \((4a,0)\). For bases \(x,y\) and replacement polynomials \(V_u\), the identity
\[
 (x-y)(V_s-f)=(V_1-yV_0)x^s+(xV_0-V_1)y^s-(x-y)f
\]
has coefficient radii at most \(6h_0+6\ell+652\). After grouping equal bases the centers are spaced at least \(4|s|\) apart. Beyond \(B_0=240h_0+864\ell+4\) this exceeds twice the radius, so each grouped coefficient vanishes and \(V_u=f\) for all integers.

For \(n\ge3\) put \(d=1+\operatorname{Cat}_n,\ q=\binom d2,\ p=6\ell,\ C=6h_0+qp,\ C'=\max(6h_0,R)+qp\) in this paragraph. The normalized regular representation matrix and its inverse have radius at most \(p\), allowing one circle per crossing and the writhe correction. It specializes to identity at \(A=1\) by purity. Near \(A=i\) on the circle it is unitary for the gluing form. Indeed at loop value two this form is the Gram matrix of binary-word indicators constant on each matched pair. Flipping alternate bits makes their least words distinct parenthesis words, giving independence. Positivity persists and the turnbacks are self-adjoint. The generic squarefree characteristic part thus annihilates the matrix by specialization. The quotient killing all turnbacks supplies one rational root, so the splitting degree \(m\le(d-2)!\).

The distinct bases, including 1, have nonconstant pairwise ratios since all specialize to 1. They and their inverses are regular away from the two end fibers, with pole orders there at most \(p\) times ramification by scaling the matrices. The distinct-root discriminant has Laurent radius at most \(2qp\), so at most \(4qp\) branch values away from the ends. Riemann–Hurwitz gives \(2G-2\le4mqp\). Clearing the Vandermonde on the first \(r\le d\) samples of \(V_u-f\) bounds each resulting coefficient's pole degree by \(2mC'\), as row \(j\) costs \(jp\) at each end with one additional \(\max(6h_0,R)\) per determinant term.

If terms survive, a minimal constant dependence among \(k'\ge2\) terms at \(s\), divided by its last term, gives a list including 1. Each other member has pole degree at least \(|s|-4mC'\). Their zeros and poles occupy at most \(8m(k'-1)C'+2m\) points by the coefficient bounds. The Wronskians omitting a member are proportional nonzero differentials of weight \(b=\binom{k'-1}2\). Omitting a least-order member locally loses at most \(b\) orders to differentiation on the indicated set, with no loss outside. Summing orders bounds the sum of the negated local minima by \(b(8m(k'-1)C'+2m+2G-2)\), bounding each pole degree as 1 occurs. This includes \(k'=2\) and either sign of \(s\). Consequently
\[
 |s|\le m\left(4C'+\binom{d-1}2[8(d-1)C'+2+4qp]\right)\le B_0 .
\]
The last step uses \(qp\ge180,\ C'\le C+652\le5C\le(d-1)C\) and the splitting-degree improvement. Thus equality propagates beyond the original threshold, giving determinant one on every replacement in every diagram.

## Every mixed disk

The normalized full twist on a mixed disk has eigenvalue 1 on the turnback ideal and \(t^{-3}\) on the quotient. In the two-dimensional left ideal of the first turnback, stripping the braid scalar from \(\sigma_1\sigma_2\) gives columns \((0,z),(-z^3,-z^2)\), with cube \(z^6I\). The braid scalar \(A^6\) and mixed writhe correction \(A^6\) together cancel \(z^6=A^{-12}\), and centrality handles the other turnback. Closing the two eigenspaces for any fixed exterior gives
\[
 f_j=f+(t^{-3j}-1)b .
\]
The numerator \(f_1-f\) vanishes at all cube roots by the knot evaluation, hence \(b\) is integral Laurent. All knot values at \(i\) are real by the evaluation in [Note 16](../jones-moment-16/three-strands.md). The multipliers at \(j=2,1\) are \(-2,i-1\), forcing \(b(i)=0\).

For \(N=3|j|>0\), a span below \(N\) makes reduction modulo \(t^N-1\) injective on the supported exponents of \(f_j\). I checked all intervals by taking each \(0\le u<N\), moving each term \(c_rt^r\) of \(f\) to degree \(u+((r-u)\bmod N)\), then summing and removing zeros. Discard the interval if degree \(u\) disappears. For the resulting \(a\) the only admissible representative is \(t^{-a'(1)}a\), since \(a(1)=1\) and the knot derivative vanishes. Its shift is a multiple of \(N\) since \(f'(1)=0\). Test its value at \(i\) against \(f(i)\), and also its logarithmic derivative there when \(4\mid N\), because the difference then has a double zero.

| \(k\) | Range of multiples of three | Surviving \(N\) | Representative in each case |
|---|---|---|---|
| 10 | \(3\le N\le128\) | 3, 6, 15, 30 | 1 |
| 20 | \(3\le N\le262\) | 3, 6, 12, 15, 30, 60 | 1 |

In each case \(b(-1)=0\). For odd \(N\) the multiplier is \(-2\) there. For even \(N\) it has a simple zero, and both polynomials have zero derivative there.

For \(N>\operatorname{span} f\) the unshifted support already fits. Up to translation, a different cut moves a nonempty proper prefix \(P\) of \(f\) to the right by \(N\). Derivative normalization translates the whole result back by \(NP(1)\). Setting \(\zeta=i^N,\ m=P(1)\), equality at \(i\) requires \(P(i)=(\zeta^m-1)/(\zeta-1)\), interpreted as \(m\) at \(\zeta=1\) by derivative equality. At 1 this is real, and at the other fourth roots each coordinate has absolute value at most one for every integer \(m\). The 128 and 262 prefix checks gave no real values. The only pairs \((P(i),m)\) within the coordinate bounds were \((-i,1)\) for \(k=10\), and \((i,1),(1+i,0)\) for \(k=20\). For \(m=1,0\) the required value is respectively 1, 0. Thus only \(f_j=f\) survives here, forcing \(b=0\).

This proves that any short span at a nonzero index forces determinant one for the **whole** family on that disk. The Jones span bound and primality give the comparison on all summands, with the unknot covered by Theorem 12. On the displayed middle disk \(j=k\) unknots the input, while \(f\ne1\) makes \(b\ne0\) and \(f_1\ne1\). This explains the distinction from the stronger polynomial disjunction. I also checked the suggested failed extension keeping \(x=y=2\) and taking \(k=20\). At \(N=57,\ u=35\) the lift has interval \([-22,25]\) and value 21505 at \(-1\). This is a failure of the certificate alone.

## Rational filling test

With common phase removed the gluing matrix is \(\left(\begin{smallmatrix}d&1\\1&d\end{smallmatrix}\right)\), \(v=1-d^2\), and \(H(T)\) the associated Hermitian value. For \(T=(a,b)\) we have \(f=a+db,\ Y=da+b,\ va=f-dY\) and \(f\bar f-dH(T)=v a\bar a\). The auxiliary crossing in the candidate gives \(Y=-A^{-2}h-A^2f\), hence \(f-dY=-t^{-1}f-(1+t)h\), agreeing with my direct turnback computation. The Gram determinant identity of [Note 17, Proposition 9](../jones-moment-17/curvature17.tex#L991) makes \((1-dH(T))/v\) an integral Laurent norm if any rational filling is a Jones unit. Indeed the rational side has reflected value \(d\) under every marking, and the two entries of a bracket vector have relative phase \(A^{-2}\) modulo powers of \(t\), so the determinant is integral Laurent in \(t\) up to a common phase. Multiplying by \(v^2=v\bar v\) thus requires a norm
\[
 P=v(1-f\bar f)+(f-dY)\overline{(f-dY)} .
\]

I computed this in \(t=z^2\) and compared both \(f\) and \(P\) coefficient by coefficient with the two candidate runs. Both agreed exactly. To reduce \(t^rP\) and \(t^rD_tP\) modulo \(t^2-bt+1\) over \(\mathbb F_p\), generate \(t^j\) starting at \((1,0)\) and iterating \((u,w)\mapsto(-w,u+bw)\), then sum with weights \(P_{j-r}\) and \((j-r)P_{j-r}\).

| \(k\) | Degree interval \([-r,r]\) | \((p,b)\) | Discriminant | Two remainders |
|---|---|---|---|---|
| 10 | \([-130,130]\) | \((13,7)\) | 6 | \(0,\ 3+10t\) |
| 20 | \([-263,263]\) | \((41,31)\) | 14 | \(0,\ 32+9t\) |

Both discriminants are nonsquares in the indicated fields. The nonzero derivative remainder gives multiplicity one at the irreducible reciprocal quadratic, impossible for a Laurent norm even after reduction. The distinguished filling is rational and realizes the given nonunit. The conclusion excludes **unit** fillings for all markings.

## Population and limits

Reflection gives two more excluded oriented prime types. It preserves the absolute degree radius and coefficient mass used above, reverses the signature, preserves bridge number, and exchanges twist indices \(j,-j\) on mirrored disks. It preserves the rational filling obstruction by mirroring fillings. The mirrored intervals \([-79,49]\) and \([-163,99]\) are distinct from each other and the original two. Thus adding the norm test to the **frozen candidate population** removes at least two prime types through 322 crossings and at least four through 610, counting mirrors separately.

The strict exclusions need neither the auxiliary two-parameter theorems nor a choice of a complicated cut. For the strategic remarks, the single-reflected-vertex argument leaves the closed hyperbolic case, and a bridge sphere has trivial tangles on both sides up to markings, with reflected brackets \(d^{n-1}>0\) at the positive loop values used in the higher-width test. Neither forces a violating cut on an arbitrary nontrivial knot. The examples do not rule out a crossing or rank value for all realizations, give a new asymptotic bound on oriented prime units, settle detection, or decide \(0<q<\infty\).
