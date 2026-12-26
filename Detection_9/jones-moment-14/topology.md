# Which summands can persist at cofinal twist orders?

This addresses the geometric step on p. 23 of [Note 13](../jones-moment-13/levels.pdf) for the [Experiment 14 target](target.md). The starting material was that target and Note 13, pp. 19–23. The argument applies to arbitrary oriented tame knots in the oriented three-sphere and uses no Jones evaluations. It gives an obstruction to one proposed descent. The Jones unknot problem and finiteness of prime exceptions remain open here.

## Statement

Write \(P\mid K\) for oriented connected-sum divisibility. Let \(S(K,P)\) consist of the positive integers \(m\) for which a finite sequence of disk twists, each with count in \(m\mathbb Z\), takes \(K\) to \(P\#Q\) for some knot \(Q\). Allow arbitrary widths, signs, changes of disk and intervening isotopies. The empty sequence is allowed. Call a set of orders cofinal for divisibility if each positive integer divides some order in the set. Since \(S\) is divisor-closed, cofinality here means \(S=\mathbb N_{>0}\).

**Theorem.** If \(S(K,P)\) is cofinal for divisibility, then the prime factors of \(P\) inject into the prime factors of \(K\), counting multiplicity, with each matched pair having isomorphic profinite knot groups preserving the exact positive meridian and preferred longitude. In particular, using [Biswas–Singh, Theorem A](https://arxiv.org/pdf/2610.13260#page=2), one obtains
\[
 S(K,P)\text{ cofinal for divisibility}
 \quad\Longleftrightarrow\quad P\mid K.
\]
The reverse implication uses the empty sequence. The displayed equivalence uses the recent recognition preprint only to turn the matched groups into oriented isotopy. The group conclusion, and the finite certificates below when marked matching fails, are independent of it.

In fact there is a computable finite test at each size \(n\). Failure excludes every \(m\) divisible by \(L_n=\operatorname{lcm}(1,\ldots,n)\). Passing for every \(n\) already implies the group conclusion. In particular, with the recognition input, if \(P\nmid K\) the search for a failing test terminates, independently of all possible complements \(Q\). This says nothing about tests at arbitrary large primes.

## 1. The finite test

Write \(G_X=\pi_1(S^3\setminus X)\) with marks \((\mu_X,\lambda_X)\) and define
\[
 F_nG=G/\bigcap_{|H|\le n,\ f:G\to H}\ker f,
 \qquad X[n]=F_nG_X.
\]
All groups to which we apply this construction are finitely generated. These are finite functorial quotients, computable for knot groups by enumerating multiplication tables and images of Wirtinger generators. Any map \(G\to F_nD\) factors through \(F_nG\), by projecting the target to its defining finite groups. Applying \(F_b\) to \(F_nG\) gives \(F_bG\) canonically for \(b\le n\).

**Twist invariance.** If \(L_n\mid m\), an allowed move induces an isomorphism of \(X[n]\) before and after the move, preserving both marks simultaneously. To see this, drill out the circle bounding the twisting disk, using a path to the knot boundary in the common exterior. With meridian \(u\) and zero-framed longitude \(v\) of the circle, the two fillings kill \(u\) and \(uv^{\pm k}\) for \(k\in m\mathbb Z\), since \(1/(\pm k)\) surgery twists the disk \(k\) times up to sign convention. In every target of order at most \(n\), \(v^k=1\). Thus the two families of representations of the common exterior coincide. The knot meridian is unchanged. If the linking number with the circle is \(w\), the old preferred longitude has homology class \(w[u]\) and \([v]=w[\mu_X]\) in the common exterior. In the new filling the longitude must therefore be adjusted by \(\mu_X^{\pm k w^2}\), invisible in the same quotients. This proves the marked assertion. One may adjust base paths by simultaneous inner conjugation at each step. Composition handles arbitrary sequences.

Choose the usual base paths for a connected sum so the knot group is the amalgam of the factor groups over the common meridian, and the longitude is the ordered product of their longitudes. This follows by cutting the exterior along the decomposing annulus, with the preferred push-off obtained by joining the zero-framed push-offs. Projection to one factor sends the other by abelianization to the shared meridian. Inclusions and projections descend functorially to all the finite tests.

Put \(R=P\#K\). Write \(i_P,i_K\) for its inclusions and \(\pi_P\) for projection to \(P\). At size \(n\) ask for meridian-preserving homomorphisms
\[
 s:P[n]\to K[n],\qquad
 d:K[n]\to R[n],\qquad
 h:R[n]\to K[n]
\]
satisfying
\[
 d s=i_P,\qquad h i_P=s,\qquad h i_K=1_{K[n]},\qquad
 h d=1_{K[n]},\qquad (\pi_P d)(\lambda_K)=\lambda_P.                 \tag{1}
\]
Here \(1_{K[n]}\) means the identity map. The auxiliary summand in \(R\) is the **fixed input \(K\)**. Existence in (1) is a finite group calculation.

Suppose \(P\) occurs with complement \(Q\) at some \(m\) divisible by \(L_n\). Write \(J=P\#Q\), \(a_P,a_Q\) for its inclusions, and \(\theta:K[n]\to J[n]\) for the marked isomorphism. Set
\[
 s=\theta^{-1}a_P,\qquad b=\theta^{-1}a_Q,\qquad
 h=(s,\mathrm{id}),\qquad d=(i_P,i_K b)\theta.
\]
Parenthesized pairs specify maps on the two summands. They agree on the common meridian, hence define maps from the discrete amalgam to the finite target which factor through its size-\(n\) quotient by the preceding observation. The first four identities follow on the factor generators. For the last, \(\pi_P i_K b\) has cyclic image, so kills the longitude of \(Q\). This proves necessity of (1) without a bound on \(Q\).

## 2. A split map independent of the complements

Suppose (1) passes for every \(n\). Reduction to smaller sizes preserves (1). The tree of solutions at finite sizes, with edges given by reduction and an initial trivial level, has finite branching and arbitrarily high levels. Hence there is a compatible infinite path. Its inverse limit gives continuous meridian-preserving maps
\[
 \widehat G_P\xrightarrow{s}\widehat G_K
 \xrightarrow{d}\widehat G_R\xrightarrow{h}\widehat G_K
\]
satisfying (1), since every finite quotient occurs in the defining tests. In particular \(r=\pi_P d\) satisfies \(rs=\mathrm{id}\) and \(r(\lambda_K)=\lambda_P\). Both \(s\) and \(d\) have left inverses. The additional information that **\(d s\) is the actual inclusion of \(P\) into \(P\#K\)** will control multiplicities.

## 3. Detecting the factors using cyclic branched covers

For \(q\ge2\) define
\[
 A_q(X)=\widehat G_X/\overline{\langle\!\langle \mu_X^q\rangle\!\rangle},
 \qquad B_q(X)=\ker(A_q(X)\to\mathbb Z/q),
\]
using normalized abelianization. All the maps above descend to \(A_q\) and restrict to \(B_q\), since they preserve positive meridians. All splitting identities persist. The longitude belongs to the kernel.

The group \(B_q(X)\) is the profinite completion of the fundamental group of the \(q\)-fold cyclic branched cover of \(X\). Indeed at the discrete level the cyclic cover of the exterior is filled by killing the lift of \(\mu_X^q\). The normal closure of that element in the cyclic kernel equals its normal closure in the whole group, since coset representatives are powers of \(\mu_X\). Completion of the quotient is the quotient of the completion by the closed normal closure, by the finite-quotient universal property. Completion preserves the finite-index kernel here, since every subgroup of finite index in the kernel contains a subgroup normal of finite index in the whole group.

For a connected sum \(X=\#_a X_a\) we have
\[
 B_q(X)=\coprod_a B_q(X_a)
\]
as a free profinite product, with the stated factor inclusions and projections. In the discrete meridian-order quotient, the amalgam of groups \(B_a^{\rm disc}\rtimes C_q\) identifying the meridians is \((*_a B_a^{\rm disc})\rtimes C_q\), with the action given factorwise. This follows directly from the amalgam universal property. Completing the kernel gives the formula by the universal property of free profinite products.

For a nontrivial prime \(X_a\), its cyclic branched cover is closed, orientable and irreducible, as recalled in [Hillman, §16.3, p. 229](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/hillman.pdf#page=241). We need the following consequence of [Wilton–Zalesskii, §1.1, Corollary 1.13 and proof of Theorem 2.2](https://arxiv.org/pdf/1703.03701#page=9). Every continuous **injection** of \(B_q(X_a)\) into a finite free profinite product of the above groups has image contained in a conjugate of a factor. Indeed the standard profinite tree has trivial edge stabilizers and vertex stabilizers conjugate to the factors. Restricting along the injection leaves trivial edge stabilizers. The fixed-point corollary applies to the completed fundamental group of the closed irreducible cover, including the finite case. A single target factor is immediate. A nontrivial subgroup contained in a conjugate of one factor cannot be contained in a conjugate of a different factor, by projecting to the first factor.

Use \(q=t!\) for \(t\to\infty\). For any fixed nontrivial prime \(X_a\), \(B_q(X_a)\ne1\) eventually. Knot groups are residually finite and a nontrivial knot has nonabelian group, so there is a nonabelian finite quotient. It factors through \(A_q(X_a)\) once \(q\) is divisible by the order of its meridian. A trivial kernel would make \(A_q\) cyclic. These same factorial quotients detect every finite quotient of a knot group, a fact used again below. The integer \(q\) indexes a construction on the limiting maps and is unrelated to the twist order \(m\).

## 4. Matching with multiplicities and both marks

Write \(P=\#_{\ell=1}^a P_\ell\) and \(K=\#_{j=1}^b K_j\) in primes. The case \(a=0\) is immediate. If \(b=0<a\), then the injection on \(B_q\) induced by \(s\) is impossible for large factorials. Otherwise fix a sufficiently large factorial, and abbreviate
\[
 U_\ell=B_q(P_\ell),\qquad V_j=B_q(K_j),\qquad
 U=\coprod_\ell U_\ell,\quad V=\coprod_j V_j,\quad W=U\amalg V .
\]
We use \(\amalg\) for the free profinite product, and keep the map names \(s:U\to V\), \(d:V\to W\), \(h:W\to V\). All individual factors are nontrivial. In each of the following containments “in” allows conjugation inside the target.

1. For every \(\ell\), \(s(U_\ell)\) lies in a conjugate of some \(V_{j(\ell)}\) by the fixed-point result. Similarly \(d(V_j)\) lies in a conjugate of one factor of \(W\), either \(U_k\) or a copy of \(V_i\).
2. Since \(ds(U_\ell)=U_\ell\) in \(W\), applying \(d\) to the first containment shows that the factor for \(d(V_{j(\ell)})\) must be \(U_\ell\). Thus \(j(\ell)\) is injective as a function of \(\ell\), including for repeated isomorphic factors.
3. Conversely, if \(d(V_j)\) lies in a conjugate of \(U_\ell\), applying \(h\) puts \(V_j\) in a conjugate of \(s(U_\ell)\), hence in a conjugate of \(V_{j(\ell)}\). Therefore \(j=j(\ell)\). This uses the other splitting \(hd=\mathrm{id}\). In particular no unmatched \(V_j\) contributes to the projection of \(d\) onto \(U_\ell\).

For \(j=j(\ell)\), project \(d\) to \(U_\ell\) and restrict to \(V_j\). This is onto. Indeed the image of \(s(U_\ell)\) under that projection after \(d\) is all of \(U_\ell\), and \(s(U_\ell)\) is contained in a conjugate of \(V_j\). The reverse map \(U_\ell\to V_j\) obtained by projecting \(s\) to \(V_j\) is also onto, since \(V_j=hd(V_j)\) lies in a conjugate of \(s(U_\ell)\).

Use the corresponding maps on the original completed knot groups
\[
 f_{\ell j}=\pi_{P_\ell}d|_{\widehat G_{K_j}},\qquad
 g_{j\ell}=\pi_{K_j}s|_{\widehat G_{P_\ell}} .
\]
Both are meridian-preserving. On the quotients \(A_q\), they are onto because they are onto on the kernels just considered and carry a generator of the split \(C_q\) to its generator. Also,
\[
 \lambda_{P_\ell}
 =\pi_{P_\ell}d(\lambda_K)
 =\prod_i f_{\ell i}(\lambda_{K_i})
 =f_{\ell j}(\lambda_{K_j})\qquad\text{in } A_q(P_\ell).
\]
The first equality uses (1) and the projection of the ordered longitude product of \(P\). For the last equality, each longitude is in the relevant \(V_i\), and each \(i\ne j\) maps to a conjugate of a different factor, killed by the projection. Thus no ambiguity in a conjugator, a sign, or a longitude power enters this equality.

There are finitely many injections \(\ell\mapsto j(\ell)\). Pass to an infinite subsequence of the factorials on which one injection works. Every finite quotient of either marked knot group still factors through some \(A_q\) on this subsequence. Hence the longitude equality holds in the completion, and \(f_{\ell j},g_{j\ell}\) are onto there, since their compact images are closed and surject to every finite quotient. A topologically finitely generated profinite group is Hopfian. Indeed precomposition by an epimorphism permutes the finite set of continuous maps to each finite group, so every finite quotient kills its kernel. Applying this to \(g_{j\ell} f_{\ell j}\) proves \(f_{\ell j}\) is a marked isomorphism. This proves the group assertion.

[Biswas–Singh, Theorem A, (iii) ⇒ (i)](https://arxiv.org/abs/2610.13260) now gives \(K_{j(\ell)}\simeq P_\ell\) as oriented knots. Together with oriented prime decomposition this proves the geometric assertion.

## 5. Consequences for descent

Assume the recognition input for the geometric conclusions in this section.

* For every fixed \(K,D\) there is a computable positive integer \(M(K,D)\) such that for **every** \(m\) divisible by \(M(K,D)\), the oriented summands with crossing number at most \(D\) attainable at order \(m\) are exactly the actual such summands of \(K\). To compute it, enumerate the finitely many oriented diagrams of at most \(D\) crossings, including the unknot. For each diagram \(P\) run in parallel the test-failure search and the search for \(Q\) and a Reidemeister sequence from \(K\) to \(P\#Q\). Exactly one succeeds. Take \(L_n\) for the maximum failed size among the negative results, or 1 if there are none. This procedure avoids a bound on the complexity of complements and is intended only as a computability result.
* Taking the maximum size also over all diagrams of \(K\) with at most \(C\) crossings gives a uniform computable \(M(C,D)\). Thus even a choice of \(P\) depending on the order, within a fixed crossing bound, cannot evade this obstruction. More generally any finite list of candidate summands works.
* If \(K\) is a hypothetical nontrivial Jones unit of least crossing number, every actual summand is itself a unit, by multiplicativity, the Laurent unit group and the normalization at \(1\) including the first derivative. Hence no nontrivial summand with \(c(P)<c(K)\) occurs at any multiple of \(M(K,c(K)-1)\). This uses no additivity conjecture for crossing number and no assumption that \(K\) is prime. For a prime input the same conclusion holds without any Jones hypothesis.
* If searching the finite initial interval \(3\le m\le T\) of Note 13, take \(T\ge\max(3,M(K,D))\) with \(M(K,D)=L_n\) chosen using \(n\ge3\). Then some order in the interval already allows only actual short summands. This gives no comparison with the particular endpoint \(\lfloor2X(D)\rfloor\) of Note 13. No estimate relates the obstruction to a specific prime or to \(n_0(D),n_1(D)\). An unbounded set of primes misses the divisibility condition, and a fixed input bound is essential for the uniform statement.

## 6. What happens to the complement at a fixed finite size?

There is a stronger finite statement. Assume the oriented recognition input. Fix \(K=P\#E\) up to oriented equivalence. For every \(n\) there exists an effectively searchable \(N\ge n\) such that for any knot \(Q\) and **any** marked isomorphism
\[
 \theta:K[N]\longrightarrow (P\#Q)[N],
\]
its reduction at size \(n\) induces a marked isomorphism \(E[n]\simeq Q[n]\) after quotienting out the appropriate factor commutator subgroups. In particular, the assertion applies to all occurrences at multiples of \(L_N\). This controls even complements of unbounded crossing number.

Here are the details. In §4 the containment of \(s(U_\ell)\) in a conjugate of \(V_j\) is equality. Indeed \(V_j=hd(V_j)\) lies in some conjugate of \(s(U_\ell)\) by step 3. Two closed subgroups of a profinite group, each contained in a conjugate of the other, are conjugate with equality in both containments. The inclusions become equalities by comparing orders in every finite quotient. Now fix \(n\) and take a sufficiently large factorial from the matched subsequence divisible by \(L_n\). In \(A_q\), \(B_q\) is the closed derived subgroup because the abelianization is \(C_q\). Its image at size \(n\) is the full derived subgroup. Thus the reduction of \(s\) at size \(n\) carries the images of the prime-factor derived groups of \(P\) onto conjugates of those for matched prime factors of \(K\).

At this size put \(Z_s\) equal to the normal closure of \(s(P[n]')\) in \(K[n]\), where a prime on a group denotes its derived subgroup. This is also the normal closure of the derived groups of the matched factors. Indeed, within a connected sum, killing the factor derived subgroups leaves a cyclic group generated by the shared meridian, and normal closure ignores conjugation. Consequently \(K[n]/Z_s\) is marked isomorphic to \(E[n]\). To verify this quotient description, pick an ordered prime decomposition of \(K\) with the matched subset as selected in §4. After killing the selected factors' commutators, all their elements become meridian powers. Inclusion from the remaining sub-sum therefore surjects onto the quotient and projection back is its left inverse. The selected longitudes vanish, so the remaining product is the correctly marked longitude. If no factors remain, use the unknot's meridional cyclic group. The remaining sub-sum is \(E\) by oriented prime decomposition and recognition. This argument works for **every path** of solutions to (1).

If no such \(N\) forced \(K[n]/Z_s\simeq E[n]\) for all size-\(N\) solutions of (1) reduced to \(n\), there would be solutions at arbitrarily high levels with bad reductions. The same finite-branching argument as §2 would give a path with a bad reduction, contradicting the preceding paragraph. One can therefore search for \(N\) by enumerating these finite tests. For an actual marked isomorphism \(\theta\), use the solution constructed in §1. Its reduction identifies \(Z_s\) with the normal closure of the derived group of \(P[n]\) in \((P\#Q)[n]\), so the quotient on that side is exactly \(Q[n]\), as claimed.

**Limitation at prime powers.** At a single order \(m\) the surgery argument applies directly to any finite target with exponent dividing \(m\). For \(m=p^a\) all such groups are finite \(p\)-groups, by Cauchy's theorem. Every knot-group image in one is cyclic. The image is normally generated by a meridian, and if that element generated a proper cyclic subgroup it would lie in a maximal subgroup, normal in a finite \(p\)-group, a contradiction. Thus all these targets see just the abelianization with trivial longitude for every knot. This limitation concerns the bounded-exponent representation argument. It makes no assertion of geometric equivalence at prime powers.

**Status and dependencies.** This is a proposed proof, self-reviewed. The two main external steps are the fixed-point theorem for closed irreducible covers and the recent oriented recognition theorem. The latter is [Biswas–Singh, v1 of 9 October 2026](https://arxiv.org/abs/2610.13260v1), which in turn uses Xu's genuineness assertion stated as Theorem 1.1 there. These papers' statements were checked for the hypotheses used here. Their proofs have not been independently certified in this note. The nonabelian finite quotient fact used above is also reviewed in [Lackenby, Algorithms in 3-manifold theory, p. 38](https://people.maths.ox.ac.uk/lackenby/algorithmic-3-manifold-theory-21012020.pdf#page=38). The new argument uses two compatible split maps to handle varying, unbounded complements. A single retraction alone would not justify the factor matching proof above. Further review should check the factorization of maps at each size, passage to the cyclic kernels, and both directions of the factor containment argument. No strict exclusion in the frozen comparison is asserted. The remaining geometric challenge is to force a cheaper nontrivial summand at enough of the specific orders from Note 13 that can avoid this obstruction, or obtain a different descent.
