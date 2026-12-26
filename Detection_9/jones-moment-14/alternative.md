# Independent exploration of Note 14

Initial data comprise the research skill and Note 14 target, based on 9886e08473f894aaa4a4941c458e15037a510631 and Notes 08–13. The question is whether every classical oriented knot with V=1 is the unknot, or at least only finitely many nontrivial primes survive.

## Before looking at the archive

I considered amplifying the unit by connected sums. Simple insertions of a long knot multiply Jones evaluations by 1. This supplies no automatic control of parallel copies of a knot. I then looked for a restriction uniform in the number of strands in a full twist. My first candidate is that *any* sequence of j-fold full twists about arbitrary disks preserves V at all roots t with t^j=1 and order at least 3. Indeed the full twist acts on color a by an exponent quadratic in a whose difference between allowed colors is integral, with the framing shift determined by algebraic winding, whose parity equals geometric winding. Semisimplification should eliminate all denominators at those roots. This predicts divisibility by (t^j-1)/gcd(t+1,t^j-1), plus the derivative at 1, and therefore a crossing bound on the whole equivalence class of a unit. For three strands the eigenvalue gap 3 should sharpen this bound. A principal concern is how to reach a sufficiently small knot by these moves.

## Comparison and change of direction

[Note 13, Theorem 9](../jones-moment-13/levels.tex) already has that twist invariance and stronger consequences. The change of direction below asks how much *numerical divisibility* is already forced by the proposed descent. It does not require any coherent choice of complement from one test to the next.

# Detecting connected summands by divisibility of finite counts

Status is a proposed theorem with self-review. The knot recognition part uses the recent Biswas–Singh and Xu preprints. The profinite version can be read separately, using the older profinite JSJ results. No priority claim is intended.

For an oriented tame knot $J$ in $S^3$, put $G_J=\pi_1(S^3\setminus J)$ with positive meridian $\mu$ and zero-framed oriented longitude $\lambda$, based along a common path. For a finite group $F$ and $x\in F$, define
$$
 N_J(F,x)=\#\{f:G_J\to F:f(\mu)=x\},\qquad
 E_J(F,x)=\sum_{f(\mu)=x}[f(\lambda)]\in\mathbb Z[F].
$$
Write $J^\dagger$ for the reversed mirror. Its group identification keeps $\mu$ and inverts $\lambda$. Both tests multiply under connected sum by van Kampen, since representations agree just on the common meridian and the longitudes multiply. The Eisermann element $E$ lies in the center of $\mathbb Z[C_F(x)]$, by simultaneous conjugation.

**Claim.** Let $P,K$ be arbitrary oriented knots, including the unknot.

1. $N_P(F,x)\mid N_K(F,x)$ for every finite $F,x$ iff the multiset of prime factors of $P$ is contained in that of $K$ after identifying each prime with its reversed mirror independently.
2. $E_K(F,x)\in E_P(F,x)\mathbb Z[F]$ for every finite $F,x$ iff $P$ is an oriented connected summand of $K$.

The right-to-left implications are immediate. Part 2 needs neither nonnegativity of the individual quotients nor any compatibility between them. It is enough to test membership using the centralizer group ring. Indeed projecting a product onto the coset of the identity for this subgroup replaces the right factor by its projection.

**Application to Note 13.** If $P$ is not an oriented summand of $K$, there exists one finite $F,x$ witnessing failure in part 2. Then $P$ cannot occur as a summand after any sequence of full twists with counts divisible by $\exp F$. To see invariance, remove the circle bounding the twisting disk, obtaining a two-component exterior. Before and after filling, the extra relation on its group kills the circle's meridian $u$ or $u v^{\pm m}$ with $v$ its longitude. For $\exp F\mid m$ these impose identical conditions on all maps to $F$. The knot meridian is fixed and a preferred longitude changes by a meridian power $\pm m\ell^2$, with $\ell$ the linking number with the circle. This follows by abelianizing the added relation, since the old knot longitude represents $\ell u$ and $v$ represents $\ell\mu$. Repeat at every step. A test for all finitely many $P$ of crossing number below a fixed bound can therefore be made simultaneously by taking the lcm of witness exponents, leaving only actual summands. When $K$ is prime, part 1 already excludes every nontrivial $P$ with $c(P)<c(K)$ in this sense. For any fixed positive connected power of a prime $K$ it also excludes each $P$ with a prime factor outside $\{K,K^\dagger\}$, in particular every smaller nontrivial prime. This last statement makes no assumption about monotonicity of crossing number under connected sum.

## 1. Integral quotients of exponential sums

For $a\in\mathbb Q_{>0}^r$ write $a^n=\prod_j a_j^{n_j}$. Let $\Gamma$ be a finitely generated subgroup of this multiplicative group and $L$ a number field. For $U,V\in L[\Gamma]$ nonzero write $U(n),V(n)$ for the specializations $[a]\mapsto a^n$.

**Lemma.** Suppose there is a positive integer $D$ such that $D U(n)/V(n)$ is an algebraic integer for every $n\in\mathbb N^r$ with all coordinates positive and $V(n)\ne0$. Then $V$ divides $U$ in $L[\Gamma]$.

Choose a vector $w$ with positive coordinates for which $h(a)=w\cdot\log a$ separates the elements of $\Gamma$. This omits only countably many hyperplanes. Divide $V$ by its highest term $v[b]$, giving $1-R$ with every term of $R$ of strictly negative height. Form the formal series
$$
 S=(v[b])^{-1}U\sum_{m\ge0}R^m.
$$
Only finitely many terms lie above any height bound. If $S$ is finite we are done. Otherwise, after combining terms, list them as $c_i[a_i]$ with heights $h_i$ strictly decreasing to $-\infty$. Choose $k$ with $h_1+\cdots+h_k<0$, and a positive integer vector $d$ separating $a_i^d$ for $1\le i\le k$, possible by avoiding finitely many hyperplanes.

Set $n=\lfloor tw\rfloor$, $t\to\infty$. For each $s=0,\ldots,2k-2$, evaluated at $n+sd$, the leading term of $V$ dominates, and
$$
 (U/V)(n+sd)=\sum_{i=1}^k c_i a_i^n (a_i^d)^s+O(\exp(t h_{k+1})).
$$
Indeed, if $-\delta<0$ is the largest height of $R$, its evaluation is $O(e^{-\delta t})$. Truncate the geometric expansion at a fixed depth making the remaining tail $O(e^{t h_{k+1}})$ by that estimate and the largest height of $(v[b])^{-1}U$. The finite retained terms below the cutoff obey the same bound. The argument works for each field embedding, since coefficients are conjugated and the bases remain positive rationals.

Form the $k\times k$ matrix of these ratios with $s=i+j$, $0\le i,j<k$. Its leading sum is a Vandermonde matrix times $\operatorname{diag}(c_i a_i^n)$ times its transpose. The inverse of this leading matrix has norm $O(e^{-t h_k})$, so the determinant of the full matrix is asymptotic to the nonzero leading determinant. Its absolute value tends to zero in every embedding, since the sum of the first $k$ heights is negative. Multiplying by $D^k$ gives a nonzero algebraic integer whose absolute norm tends to zero, impossible. This proves the lemma.

## 2. A grading detected by finite tests

Fix a finite $H$ and $x\in H$, and take the finite list of distinct oriented prime types in $P,K$, also adjoining their reversed mirrors. For each such $J$ use every decoration $f:G_J\to H$ with $f(\mu)=x$. A test $A$ consists of a finite group with a chosen element $y$, and a homomorphism $p:A\to H$ sending $y$ to $x$. Write
$$
 b_f(A)=\#\{g:G_J\to A:g(\mu)=y,\ pg=f\}.
$$
Use first only the tests on which every $b_f$ in the list is positive. They include $A=H$ with the identity projection.

Fix a prime $T$ in the list. Assign the integer
$$
 e_f=\mathbf 1_{\{J\simeq T\text{ or }J\simeq T^\dagger\}}\mathbf 1_{\{f(\lambda)\ne1\}}.
$$
The central assertion is that every multiplicative relation among the functions $b_f$ on the positive tests respects this grading.

To see this, move negative powers to the other side. Multiply both sides by the product of all the $b_f$, twice if needed to ensure at least two nontrivial primes on each side. The resulting equality holds on **all** tests, since both products vanish at every omitted test. Each side counts maps over $H$ fixing the meridian into $A$, from a connected sum equipped with the combined map to $H$. The factors agree on their common meridian. Equality of all these counts implies a continuous isomorphism of the two completed groups fixing the meridian and commuting with the maps to $H$.

Here are details of the last deduction. Counts of surjections in this category agree by subtracting the counts with image in each proper subgroup containing $y$, with restricted projection. Each finite quotient of the first group refining its map to $H$ therefore receives a surjection from the second respecting both data. Such quotients are cofinal. The finite nonempty sets of surjections admit a compatible choice by compactness, since any finite system of quotients has a common refinement. This gives a continuous epimorphism on completions, and conversely. Compositions are automorphisms by Hopficity of finitely generated profinite groups. Indeed preimage under a surjective endomorphism permutes the finite set of open normal subgroups of any given index, forcing trivial kernel.

### Why the isomorphism preserves the grading

We include details since a meridian mark alone on a composite knot need not identify its outer longitude.

* For any knot group $G$, $C_{\widehat G}(\mu)=\overline{C_G(\mu)}$. Every finite index subgroup is conjugacy separable by [Hamilton, Wilton and Zalesskii](https://arxiv.org/abs/1109.2765) applied to the finite cover. Given $z\in C_{\widehat G}(\mu)$ and finite-index normal $N$, write $z=gn$ with $g\in G,n\in\bar N$. Then $g^{-1}\mu g=n\mu n^{-1}$ lies in $U=\langle\mu,N\rangle$ and is conjugate to $\mu$ in $\widehat U=\bar U$. Thus $g^{-1}\mu g=u\mu u^{-1}$ for some $u\in U$. Adjust $u$ on the right by a power of $\mu$ so $u\in N$. Then $gu$ centralizes $\mu$ and represents the prescribed coset.
* For a composite knot the discrete centralizer is the group of its composing root, $\mathbb Z\times F_r$ with meridian the first factor and individual prime longitudes freely generating the second. See [Eisermann, Theorem 37](https://www.sciencedirect.com/science/article/pii/S0022404902000683) and [Biswas–Singh, equations (5.1)–(5.4)](https://arxiv.org/pdf/2610.13260#page=14). Thus the marked profinite isomorphism takes the completed root group exactly onto the other. By [Xu, Propositions 5.2 and 5.4 and Theorem 5.5](https://arxiv.org/pdf/2410.16002#page=22), there is an equivariant JSJ tree correspondence and congruent vertex and edge maps. The roots correspond, since the nonabelian root stabilizer fixes exactly its vertex. For the uniqueness, a second fixed vertex would force a fixed adjacent edge with abelian stabilizer, as in [Xu, Lemma 6.8](https://arxiv.org/pdf/2410.16002#page=28).
* At this vertex, the incident edge groups are precisely the inner tori $\langle\mu,\lambda_i\rangle$ after completion, up to conjugation inside the root. In the tree take the representative of each source edge adjacent to the chosen root and use its corresponding target edge. The actual isomorphism therefore sends $\lambda_i$ to a root conjugate of $\lambda_{\sigma(i)}^{u_i}$ for some $u_i\in\widehat{\mathbb Z}^{\times}$. In fact it fixes $\mu$, which is central in the root, and abelianization excludes any additional meridional power of the longitude. Invertibility on the torus gives the unit exponent. In particular nontriviality of the longitude image in $H$ is preserved.
* The congruent maps on the subtree beyond each edge induce an isomorphism of completions of the two corresponding prime groups with precisely that boundary action up to conjugation. This is the restriction argument of [Biswas–Singh, Proposition 4.2(ii)–(iii) and the proof of Theorem C](https://arxiv.org/pdf/2610.13260#page=13). Although their full proposition starts with preservation of the exterior peripheral subgroup, the restriction step only uses the congruent graph data, efficiency, and the exposed edge maps. Explicitly, restrict the congruent graph isomorphism to those vertices and internal edges, apply [Xu, Proposition 3.11](https://arxiv.org/pdf/2410.16002) and identify the completed subtree groups by efficiency. The induced map agrees on each vertex with the prescribed vertex map up to inner conjugation. At the cut edge its restriction therefore agrees, up to a further conjugation, with the common edge map by the congruence identities. No outer longitude is used. Nor is it necessary to assume that the entire original isomorphism restricted to a prime group gives this map.
* [Biswas–Singh, Theorem D](https://arxiv.org/pdf/2610.13260#page=3) now identifies each matched prime up to reversed mirror. Hence the padded products have the same total grading. Removing the identical padding proves the assertion. Without the recent recognition inputs, replace the prime equivalence throughout this argument by isomorphism of completed groups preserving the meridian and the closed longitude subgroup up to one simultaneous conjugation.

Finitely many positive tests $A_1,\ldots,A_r$ suffice to retain all relations. In the rational vector space on the finite list of decorations take the equations
$\sum_f q_f v_p(b_f(A))=0$ for each positive test and each rational prime $p$. Their linear span in the dual has a finite basis among these equations. Select the tests occurring in that basis, including also the identity test. Then $a_f=(b_f(A_1),\ldots,b_f(A_r))$ generate a subgroup $\Gamma\subset\mathbb Q_{>0}^r$ admitting the homomorphism $e:\Gamma\to\mathbb Z$ with $e(a_f)=e_f$.

## 3. Recovering the multiplicities

Let $C=C_H(x)$. For the numerical test use the trivial character of $C$. For the group ring test take any irreducible complex character $\chi$ of $C$, of dimension $d$. Work over a number field $L$ containing its values. Set
$$
 W_J=\sum_{f:G_J\to H,\ f(\mu)=x}\frac{\chi(f(\lambda))}{d}[a_f]\in L[\Gamma]
$$
for the primes in the list and define $W$ for sums by multiplying. For every positive integer vector $n$, form $F_n$ as the fibre product over $H$ of $n_i$ copies of $A_i$ for each $i$, with distinguished tuple $y_n$ of their distinguished elements. A map to $F_n$ over $f$ is precisely a tuple of lifts, so their number is $a_f^n$. The centralizer of $y_n$ maps into $C$. Under projection to $\mathbb Z[C]$, we need $E_J(F_n,y_n)$ to be central there. This follows if every conjugation by an element of $C$ lifts to all $A_i$ fixing the chosen elements. Arbitrary tests need not have this property. The argument below uses an explicit modification of the tests to ensure it.

### Symmetrizing the tests

For each positive test $A$ and $c\in C$, let $A^c$ have the original group and distinguished element, with projection $\operatorname{Inn}(c)\circ p$. Replace $A$ by the product of these tests over $H$ indexed by $c\in C$. Its lift count is
$$
 b'_f(A)=\prod_{c\in C}b_{c^{-1}fc}(A),
$$
where $c^{-1}fc$ denotes conjugation of the values of $f$. A relation among these symmetrized functions on all positive tests still preserves $e$. Expand it into the original functions and use Section 2, noting that the expanded degrees on both sides are multiplied by $|C|$. Positivity holds because we used every decoration. Apply the finite selection argument to these new functions and henceforth use the corresponding product tests and new vectors $a_f$. Their weights are invariant under $C$, so the projected element is central, and its scalar action in the irreducible representation is precisely $W_J(n)$. This also verifies the multiplication rule for sums after projection. For the numerical test none of this symmetrization is necessary.

For part 2, project a group ring quotient first to $\mathbb Z[C_{F_n}(y_n)]$ by discarding the other cosets as above, then map it into $\mathbb Z[C]$. Taking traces of the resulting factorization gives
$$
 d W_K(n)/W_P(n)\in\mathcal O_L\qquad(W_P(n)\ne0),
$$
since the trace of an integral linear combination of finite group elements is an algebraic integer. For part 1 the same formula holds with $d=1$ for the trivial character directly by the given divisibilities.

First suppose a class $\{T,T^\dagger\}$ occurs in $P$. Choose $H,x$ so that some $f:G_T\to H$ sends $\lambda$ to a nonidentity element, possible by peripheral injectivity and residual finiteness. With the trivial character, the width in $e$ of $W_J$ is one for this class and zero for all others. The degree zero contribution exists by abelianization. All coefficients are positive. Width is additive in products since $L[\Gamma]$ is a Laurent polynomial ring and the extreme terms in the grading multiply without vanishing. Section 1 now gives the required inequality of multiplicities for this class. Repeat for each class to prove part 1.

For the orientation refinement several issues of possible vanishing deserve attention. If $T\not\simeq T^\dagger$, then [Biswas–Singh, Corollary 1.2](https://arxiv.org/pdf/2610.13260#page=3) gives $H,x$ distinguishing their Eisermann elements. Both are central in $\mathbb Z[C]$, so an irreducible character $\chi$ distinguishes their scalars by semisimplicity. For this choice the common degree zero part of $W_T,W_{T^\dagger}$ is nonzero, since the maps with trivial longitude have coefficient one, and the reversed-mirror identification preserves all lift counts. Their degree one parts differ as seen by sending every group monomial to one. These parts are coefficientwise complex conjugates, so neither vanishes.

A different prime type $J$ might have zero scalar on the finite test $H,x$. Nevertheless $W_J$ is nonzero as a formal polynomial. Apply the very same Section 2 to the grading for $\{J,J^\dagger\}$. The selected tests retain **all** multiplicative relations, so this grading still exists on $\Gamma$. The degree zero part for this auxiliary grading counts maps with trivial longitude of $J$ and is nonzero. Thus every prime contributes a nonzero polynomial, as required for the lemma.

The map $e$ onto $\mathbb Z$ splits by choosing a monomial of degree one. Over the fraction field of $L[\ker e]$ the ring embeds into a Laurent polynomial ring in a single variable $z$. Here $W_T$ and $W_{T^\dagger}$ become nonassociate linear factors with the same nonzero constant coefficient and distinct nonzero leading coefficients. All other prime types are nonzero scalars. Since $W_P$ divides $W_K$ by Section 1, the multiplicity inequality follows for $T$ and its reversed mirror separately. For a class consisting of one prime type part 1 suffices, by augmentation. This proves part 2.

## 4. Scope and checks

* For equality, part 2 specializes to the recognition consequence of Biswas–Singh. Part 1 cannot generally distinguish a prime from its reversed mirror, since the meridian-marked groups agree. For example the trefoil calculation in [Biswas–Singh, Section 10](https://arxiv.org/pdf/2610.13260#page=28) uses $A_5$ with a five-cycle $x$, giving $1+5[x^{-1}]$ and $1+5[x]$ in the cyclic centralizer. Neither divides the other in the integral group ring. Indeed, both act injectively on the rational group ring since $1+5z$ has no root on the unit circle. The quotient for $(1+5z^{-1})/(1+5z)$ has coefficient of the identity $(1-25)/(1+5^5)$, not an integer.
* For $P=U$ both conditions hold automatically. For $K=U$ and $P$ nontrivial a finite quotient detecting any nontrivial longitude already gives $N_P>1=N_K$.
* Given a pair failing the summand condition, there is a terminating search for a witness by enumerating finite multiplication tables and testing the integral linear system of group ring divisibility by Smith normal form. There is no quantitative bound here. Witnesses for finitely many candidates can be combined at the level of exponents. The numerical argument excludes each fixed wrong candidate for each fixed number of copies of a prime input. It does not establish a single exponent uniformly over unbounded copy counts, nor does it address the single large prime orders in Note 13.
* The knot recognition implication depends on [Xu’s 2026 preprint](https://arxiv.org/abs/2608.07350) through Biswas–Singh. Without it the part 1 argument proves containment up to the corresponding reduced profinite equivalence. The logic of this argument uses monomial relations only after padding, and the orientation step uses symmetrized lift counts. These two devices respectively handle missing lifts and a possible failure of conjugators to lift.
* This restricts an attempted descent independently of any Jones assumption. It does not prove a new exclusion from the frozen tests, detect the unknot by Jones polynomial, bound prime exceptions, or settle the asymptotic count. The missing link is any way to force occurrences at the useful orders, or to convert the Jones condition alone into these numerical divisibilities.
