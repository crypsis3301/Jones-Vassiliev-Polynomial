# Distinct third colors in ordinary Jones fibers

This is a proposed conditional growth theorem for [Experiment 15](target.md), starting at revision 9886e08473f894aaa4a4941c458e15037a510631 and local Notes 08–14. All Jones polynomials are reduced and zero framed, with dimension indexing. The generic braid representation is the full unnormalized fundamental $U_q(\mathfrak{sl}_2)$ representation, or equivalently its image in generic Temperley–Lieb. Using a writhe scalar instead makes no difference on exponent-zero braids.

**Theorem.** Suppose some generic fundamental braid representation is unfaithful. There is an $m_0$ with the following property. Fix any $m\ge m_0$ and any ordinary Jones polynomial $P$ realized by a knot of braid index at most $m$. For some $c=c(m,P)>0$ and every sufficiently large $N$, at least $\exp(cN)$ **distinct** polynomials $J_3$ occur among hyperbolic knots of braid index exactly $m$, crossing number at most $N$ and ordinary Jones polynomial $P$. These knots can all have genus at least $cN$, after reducing $c$.

More precisely the examples for any specified closing braid $\gamma$ of $P$ on $m$ strands are closures of $h\gamma$ with $h$ a pure exponent-zero generic fundamental kernel element. The theorem gives a dichotomy for these kernel insertions. Either all fundamental representations are faithful or there is exponential growth within every such fiber in all sufficiently large widths. A projective kernel strictly beyond the center suffices, by taking a nonidentity commutator.

For $P=1$ the theorem counts prime Jones units distinguished by the first higher color. All but at most one polynomial in this count violate (Q). Indeed the order-two cancellation and the root argument of [Note 14](../jones-moment-14/zeros.tex) give $M(J_3)>1$ whenever $V=1$ and $J_3\ne1$. In particular even the implication $V=1\Rightarrow J_3=1$ forces generic braid faithfulness. No kernel element or Jones unit is exhibited here.

[Ito, Theorems 1–3](https://arxiv.org/pdf/1402.2028#page=1) already gives infinitely many hyperbolic examples with the ordinary invariant fixed under the same kernel hypothesis. The proof below establishes variation and exponential growth of a *prescribed* higher invariant, with a linear crossing budget. It does not bound exceptions produced without kernel insertions.

## 1. Some ordinary kernel must be seen in color three

Use $X_j$ for highest weight $j$, so $X_1$ is fundamental and $X_2$ is the three-dimensional object. Write $H_n$ for the pure exponent-zero subgroup in the kernel on $X_1^{\otimes n}$. It is normal in $B_n$ and embeds in $H_{n+1}$ by adding an idle strand. The top-weight line reads off the exponent as a nonconstant monomial power. At $q=1$ the braid action is permutation of the tensor factors. This proves the two extra conditions for an actual kernel element. Alternatively a noncentral projective kernel element has a nonidentity exponent-zero commutator in the linear kernel and a nonidentity pure power, by torsion-freeness. The full twist has nonconstant image on the top line, so that a nontrivial linear kernel is noncentral.

**Claim.** If some $H_n$ is nontrivial, then for some $b$ the representation on $X_2^{\otimes b}$ is nontrivial on $H_b$.

Suppose the contrary. Choose a nonidentity Brunnian $\beta\in H_n$, increasing $n$ to at least four if needed. To see the choice, intersect $H_n$ with the normal subgroup of pure braids becoming trivial on deleting any one strand. The latter contains a nontrivial iterated commutator of the $n-1$ free point-push generators moving the last puncture once about each other puncture. It is noncentral since its exponent is zero. Use [Long's normal-subgroup intersection lemma, as stated by Ito before Corollary 2](https://arxiv.org/pdf/1402.2028#page=1). The free point-push description is the usual pure braid exact sequence.

Write $\beta^{[d]}$ for parallel cabling with $d$ copies of each strand and no internal twists. The decomposition $X_1^{\otimes2}=X_0\oplus X_2$ shows $\beta^{[2]}\in H_{2n}$. On the all-$X_2$ summand this is our contrary assumption. On any other choice of summands, deleting the trivial labels gives an identity braid. These assertions use naturality of braiding along each pure strand, and the total exponent on the cable is multiplied by four.

If $\beta^{[d]}\in H_{dn}$ for $d\ge2$, the contrary assumption says that $\beta$ acts identically with each strand colored by $X_2^{\otimes d}$. For $d\ge2$ this contains every $X_{2i}$ with $0\le i\le d$, by Clebsch–Gordan. Hence $\beta$ acts identically with any independent choices of these labels, including their direct sums with arbitrary multiplicities. In particular $\beta^{[2d]}\in H_{2dn}$. Induction gives the identity on **all tuples of even labels**.

Here is the parity detail needed to use [Freedman–Walker–Wang, Proposition 3.2 and Section 5](https://arxiv.org/pdf/math/0209150#page=11). At any odd level parameter $r$ use the $SU(2)$ category with labels $0,\ldots,r-2$. Generic identities for even labels specialize, since the Jones–Wenzl projectors on each such input have denominators involving only nonvanishing quantum integers. One can specialize the projected cabled diagrams themselves before quotienting by negligible diagrams. The invertible simple $T=X_{r-2}$ sends $X_j$ to $X_{r-2-j}$, by truncated fusion. Thus each odd label is $T$ tensored with an even label. In a pure braid, separating these $T$ strands changes the action only by a scalar. Indeed shuffle them to the end at both source and target by the same identification. Forgetting them leaves $\beta$ on the even labels. The kernel of forgetting the extra strands is generated successively by point pushes about individual other strands, by the pure braid exact sequence. Each such push is a conjugate of a full two-strand twist involving an invertible object and a simple object, whose tensor product is simple. Each therefore acts by a scalar. This proves projective triviality on every fixed boundary-label block.

Cap the outer boundary of the punctured disk by a marked point. A noncentral pure braid acts nontrivially on the resulting punctured sphere, since the kernel is generated by the full twist. It moves a homologically essential simple closed curve on the sphere with punctures opened to boundary circles. Indeed fixing the curves surrounding every adjacent pair would commute with the corresponding half twists by uniqueness of the joining arc in the twice-punctured subdisk, forcing centrality. The proof of Freedman–Walker–Wang Proposition 3.2 distinguishes the curve operator from that of its image for every sufficiently large $r$. These operators are block diagonal in the boundary labels, so projective triviality *separately* on each label block already contradicts their conjugacy relation. This finishes the claim.

## 2. Every cyclic-permutation closure sees variation

Choose $b$ from the claim and take $m\ge m_0=\max(4,2b)$. Work over an algebraic closure $F$ of the rational function field in a suitable fractional power of $q$, in characteristic zero. Write
\[
 X_2^{\otimes m}=\bigoplus_{j=0,2,\ldots,2m} X_j\otimes W_j,\qquad
 R=\bigoplus_j R_j:B_m\longrightarrow\prod_j GL(W_j).
\]
The multiplicity spaces $W_j$ are irreducible by [Lehrer–Zhang, Proposition 1.2 and equations (1.1), (1.11)](https://arxiv.org/pdf/0806.3807#page=3), since the braid algebra surjects onto the quantum centralizer. Each remains irreducible on every finite-index subgroup of $B_m$. Such a subgroup contains a positive power of each standard generator. The three possible eigenvalues of a generator have distinct monomial exponents, so the generator is a polynomial in that power.

Let $H=H_m$. Restriction of each $W_j$ to $H$ is semisimple and isotypic. Indeed the braid translates of a simple $H$-submodule are simple and span $W_j$ by normality and irreducibility. The finitely many isotypic spaces are permuted by $B_m$, so their stabilizer of finite index fixes each of them, proving isotypy. On a nontrivial such restriction the simple $H$-type has dimension at least two. Otherwise $H$ acts by scalars, with determinant one because the exponent is zero, so every scalar is a root of unity. Specializing at $q=1$ gives the identity for every pure braid and rules out every scalar except one.

For an $m$-braid $\gamma$ with knot closure consider
\[
 f(h)=\sum_j [j+1]\,\operatorname{tr}\big(R_j(h)R_j(\gamma)\big)
      =L(R(h)),\qquad h\in H.
\]
This is the third-color quantum trace, differing from the desired reduced invariant by a fixed nonzero factor depending on the exponent of $\gamma$. Put $A=\operatorname{span}_F R(H)$. The foregoing semisimplicity and the matrix algebra structure theorem identify $A$ with the product of full matrix algebras on distinct simple $H$-types. Let $e\in A$ act as zero on the trivial type and as identity on all other types.

The restriction to $H$ is nontrivial on $W_0$. For $u\in H_b$ detected on some multiplicity space in $X_2^{\otimes b}$, the dual output label occurs in $X_2^{\otimes(m-b)}$, so $u$ embedded on the first $b$ strands is detected in $W_0$. On $W_{2m}$ the action of $H$ is trivial by the top-weight line.

Evaluate $L(e)$ at $q=1$, using only the sectors where $e$ is identity. The specialization of the multiplicity traces can be computed by subtracting traces on successive weight spaces, since the braid commutes with the quantum group and each $X_j$ has weight multiplicity one. Thus no denominator in a fusion basis is involved. At $q=1$ the braid is an $m$-cycle. Its trace with a diagonal torus variable on the tensor space is
\[
 z^{2m}+1+z^{-2m}=\chi_{2m}(z)-\chi_{2m-2}(z)+\chi_0(z).
\]
Consequently $L(e)|_{q=1}$ equals either $1$ or $1-(2m-1)$, both nonzero. This proves that $L$ is nonzero on at least one nontrivial simple block $D=\operatorname{End}(U)$ of $A$. In particular $f$ is nonconstant, as the linear functional yielding a constant on $R(H)$ factors through the trivial block. Put $\rho:H\to GL(U)$ for the corresponding representation.

## 3. Exponential matrix growth survives common left factors

Choose finitely many elements of $H$ whose matrices span $A$. Their images on $U$ generate an irreducible group $\Gamma$. Every finite-index subgroup of $\Gamma$ is still irreducible. For each $h\in H$, distinct eigenvalues of $\rho(h)$ cannot have a root-of-unity ratio. They occur among the eigenvalues on the tensor space where the matrix is regular and equal to the identity at $q=1$. Extending the valuation at this point to a splitting field, these eigenvalues are integral and reduce to one, whereas distinct constant roots of unity remain distinct. Thus $\rho(h)$ is a polynomial in each of its positive powers. This last assertion includes Jordan blocks by interpolating the local inverse of $x\mapsto x^d$ to finite order at each nonzero eigenvalue of the $d$th power. The finite-index claim follows.

Since $\dim U\ge2$, the Lie–Kolchin theorem excludes virtual solvability of $\Gamma$ by triangularizing the identity component of the Zariski closure of a solvable subgroup of finite index. The [Tits alternative](https://doi.org/10.1016/0021-8693(72)90058-0) supplies two elements freely generating a rank-two free subgroup. Choose a finite set $S\subset H$ containing the spanning elements, the identity, and lifts of the two free generators and their inverses.

For any $p\in H$ and integer $k$ put $D_k=p^k S$. Then
\[
 |\rho(D_k^l)|\ge(3/2)^l \qquad(l\ge0).
\]
Indeed any finite set of matrices $B\subset\rho(H)$ has at least $2|B|$ edges leaving it under right multiplication by the four free letters, since each free coset is a four-regular tree. Each outside vertex meets at most four of these edges. Apply this to $B=\rho(D_k^l)\rho(p)^k$ and include the identity letter.

The matrices $R(D_k)$ still span $A$, since left multiplication by $R(p)^k$ is invertible there. The tuple
\[
 \big(f(a h b)\big)_{a,b\in D_k}
\]
determines $\rho(h)$. Indeed a tuple equality implies $L(X(R(h)-R(h'))Y)=0$ for all $X,Y\in A$. If the difference is nonzero in $D$, its two-sided multiples supported in $D$ span $D$, contradicting the choice of that block. It follows that at least $(3/2)^{l/|S|^2}$ distinct third-color polynomials occur on the closures of $D_k^{l+2}\gamma$. The next step chooses a single $p,k$ making all those closures hyperbolic.

## 4. One common factor makes all the closures hyperbolic

Let $z=\Delta^2$ be the full twist. We use [Ito, Theorems 2 and 3](https://arxiv.org/pdf/1402.2028#page=2). In particular the noncentral normal group $H$ contains a pseudo-Anosov $\alpha>_D z$ in the Dehornoy order. Put $E=S\cup S\gamma$, a finite set. We work on the sphere with the $m$ points of the braid and the additional point at infinity. A braid acts there by its capped mapping class.

We claim some braid conjugate $p$ of $\alpha$ satisfies
\[
 x[u]\ne [v]\quad(x\in E),
\]
where $[u],[v]$ are its attracting and repelling projective measured laminations. If a new $x$ fails the condition it is noncentral, so moves some essential simple closed curve $a$, by the half-twist argument above. Conjugate the current pseudo-Anosov by a large positive power of the Dehn twist about $a$. Both new endpoints converge to $[a]$, since both old endpoints fill. Indeed the [single-twist case of Farb–Margalit, Proposition 3.4](https://euclid.nmu.edu/~joshthom/teaching/ma589/farbmarg.pdf#page=88) gives
\[
 |i(T_a^n w,b)-n\,i(w,a)i(a,b)|\le i(w,b)
\]
for every simple test curve $b$ and every measured lamination $w$, by density and continuity. Each element of $E$ moving $a$ then satisfies the condition. Every element fixing $a$ commutes with its twist and retains any previous inequality. Finitely many such steps prove the claim, with $p\in H$ by normality.

Write $pu=\lambda u$ and $pv=\lambda^{-1}v$ for $\lambda>1$. Each of $u,v$ has zero intersection only with its own ray among nonzero measured laminations, by minimality and unique ergodicity of [pseudo-Anosov invariant foliations](https://arxiv.org/pdf/1110.3601#page=11). Thus
\[
 B(w)=i(w,u)+i(w,v)
\]
is positive on nonzero measured laminations and the section $B=1$ is compact. Choose a closed projective neighborhood $C$ of $[u]$ with $[u]$ in its interior and $[v]\notin x C$ for all $x\in E$.

For every sufficiently large $k$ and every $x\in E$, the map $p^k x$ carries $C$ into its interior and increases $B$ by a factor greater than two on its cone. In fact for $B(w)=1$ and $[w]\in C$,
\[
 i(p^k xw,v)=\lambda^k i(xw,v),\qquad i(p^k xw,u)=\lambda^{-k}i(xw,u).
\]
The first initial intersection is uniformly positive and the second uniformly bounded. After normalization, the image tends uniformly to $[u]$ by the zero-intersection property and compactness. On the complement of the interior of $C$, the inverse $x^{-1}p^{-k}$ increases $B$ by a factor greater than two for large $k$, since $i(w,u)$ is bounded below there on the normalized section and each $x^{-1}$ has a positive minimum expansion factor. It also preserves that complement by the forward strict inclusion.

Consequently every nonempty product of the $p^k x$ is pseudo-Anosov. On each nonzero measured lamination either forward powers or backward powers expand $B$ exponentially. This excludes periodicity and also a periodic essential curve, ruling out reducibility by Nielsen–Thurston classification. In particular every element of $D_k^t\gamma$ for $t\ge1$ is pseudo-Anosov, absorbing $\gamma$ into the final letter.

For the order estimate, a lower bound $>_D z^a$ on one factor and $>_D z^b$ on another give $>_D z^{a+b}$ on their product by left invariance and centrality. Every fixed braid is bounded below by some power of $z$, for instance by the Garside decomposition and positivity of positive words. Thus $p^k=g\alpha^k g^{-1}>_D z^{k-O_g(1)}$. Increase $k$ once so that $p^k x>_D z^L$ for every $x\in E$, with $L>\max(2,r(m))$ integral and $r(m)$ the threshold of Ito's Theorem 2. Each closure of $D_k^t\gamma$ is a knot since the extra braids are pure. Its braid is above $z^{Lt}$, hence the knot is hyperbolic, has braid index $m$ and has genus at least $Lt$.

Finally let $C_1\ge1$ bound the word lengths of the fixed finite set $D_k$ in Artin generators, and let $C_0$ be the length of $\gamma$. A closure uses at most $C_1t+C_0$ crossings. Taking $t=\lfloor(N-C_0)/C_1\rfloor$ in the estimate of Section 3 with $l=t-2$ gives the claimed exponential bound and linear genus lower bound simultaneously. If one starts with any knot of braid index at most $m$, stabilize a braid representative to exactly $m$ before choosing $\gamma$.

## 5. Status and checks

The key support calculation uses only the permutation at $q=1$. At width $m\ge4$ the only possible nonzero sector contributions to $L(e)$ are $+1$ from label zero and $-(2m-1)$ from the penultimate label. In particular cancellation on the remaining many sectors cannot suppress all variation. In the matrix counting step common left factors preserve both the spanning property and the expansion by free letters. The word length constant depends on the fixed fiber and width and is independent of $N$.

The proof is conditional and has been self-reviewed. It invokes generic quantum Schur–Weyl duality in color three, the curve-operator proof of asymptotic faithfulness, the normal-subgroup intersection lemma, the Tits alternative, standard measured lamination theory and the braid-order theorems specified above. This does not decide generic faithfulness, prove (Q), or deduce a kernel element from a Jones unit. In particular a single trace identity need not supply an identity on every multiplicity space. The result gives no unconditional growth bound in that case.

The [independent starting note](bridge-first.md) preceded the archive comparison. Two pilot numerical scripts, [arborescent transfers](bridge_search.py) and [four-strand spectra](bridge_power.py), did not identify a convincing counterexample to (Q). They are exploratory only, and no numerical estimates enter the proof. The second test led to investigating exact kernels instead of small spectral radii.
