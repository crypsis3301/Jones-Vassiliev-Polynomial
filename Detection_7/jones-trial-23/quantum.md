# Full Jones coefficients and a nested tower of quantum invariants

**Status.** The argument below rules out one class of deductions from the exact polynomial identity for an arbitrary classical knot. It proves neither unknot detection nor finiteness of prime exceptions. Its witnesses are actual knots with nonconstant Jones polynomial. The obstruction concerns polynomial identities valid before imposing the value one. It leaves open restrictions special to knots realizing that value.

Write $Y_n(K)$ for the cyclic branched cover of $S^3$ along $K$ of degree $n$. Let
$$
 X_n(K)=|Z(Y_n(K))/Z(S^3)|^2
$$
for the unitary Fibonacci theory (odd level five). Thus $X_n(U)=1$. Let $V_K$ be the ordinary normalized Jones polynomial, $V_U=1$.

## A limitation valid simultaneously up the tower

Fix **any prime $p\equiv1\pmod {15}$** and any $a\ge1$. Choose any finite list of pairs $(d,r)$ with $d\ge1$, $r\ge5$ odd and $p\nmid dr$. For example one can use all earlier degrees $1\le d<p$ at arbitrarily many such levels. Restrict attention to determinant-one knots for which $Y_d(K)$ is $r$-congruent to $S^3$ at every listed pair, in [Trial 22's sense](../jones-trial-22/RESULTS.md). This retains the unknot. The list may be empty.

**Theorem.** Suppose that for every such knot
$$
 \sum_{e\in E} L_e\left(\prod_{j=1}^h V_K(t_j)\right)
                 \prod_{i=1}^{a} X_{p^i}(K)^{e_i}=0.                 \tag{1}
$$
Here $h\ge1$ is arbitrary, $E\subset\mathbb N^a$ finite (zero allowed), and each $L_e$ is an arbitrary complex linear functional on Laurent polynomials in $h$ independent variables. Then **$L_e(1)=0$ for every $e$**. In fact each summand vanishes separately for every knot under consideration.

These functionals allow an arbitrary array of coefficients multiplying Jones coefficients up to any fixed total degree, since unused variables can be set to one. They also allow derivatives and specializations, and the list permits conditioning on earlier congruence classes. In particular no identity of this kind, even using the whole ordinary polynomial, gives any nonzero polynomial constraint on $(X_p,\ldots,X_{p^a})$ upon substitution of one. The prime and tower can be fixed before the degree $h$. The statement concerns equalities over characteristic zero. It does not include congruences modulo a prime, inequalities, infinite-degree tests, or identities required only for prime knots.

## 1. Producing different behavior at successive depths

Let $M=30\prod_{(d,r)} dr$. Fix $1\le b\le a$. Choose $A=5u$ with $u$ positive and coprime to $Mp$, and let $m>1$ vary along the progression
$$
 m\equiv 0\pmod {p^b},\qquad m/p^b\equiv1\pmod p,\qquad
 m\equiv1\pmod {AM}.
$$
These are compatible since $p\nmid AM$. In particular $A,m$ are odd and coprime. Write $T_{A,m}=T(A,m)$ and $H_{A,m}=T_{A,m}\#\overline{T_{A,m}}$. Their determinants are one, by the [torus knot Jones formula](https://educ.jmu.edu/~taalmala/OJUPKT/FinalPaper.pdf#page=10)
$$
 V_{T_{A,m}}(t)=t^{(A-1)(m-1)/2}
 \frac{1-t^{A+1}-t^{m+1}+t^{A+m}}{1-t^2}                         \tag{2}
$$
up to inversion. The quotient is a polynomial of degree $A+m-2$ with constant term one. Both knots are nonunits.

Changing $m$ by $Ak$ twists the $A$ braid strands by $k$ full turns. This is surgery with slope $\mu\pm k\lambda$ on the unknotted axis, with $\lambda$ its zero longitude. For the degree $d$ cover, if $dr\mid k$ the new cover is $r$-congruent to the original one. Indeed on the axis torus the covering character is zero on $\mu$ and $A$ up to sign on $\lambda$. It extends over the new filling and still takes a branch meridian to one, so gives the required cover. Each lifted torus has basis lifting $\mu$ and $(d/\gcd(d,A))\lambda$. The lifted slope has first coordinate one and second coordinate divisible by $r$. All such fillings are allowed moves, without any framing convention on the individual lifted components. Comparing to $m=1$ proves all the listed congruences for $T_{A,m}$, its mirror and their sums.

## 2. Exact Fibonacci calculation

Set $D=\sqrt{1+\phi^2}$ with $\phi=(1+\sqrt5)/2$. We claim
$$
 X_{p^i}(T_{A,m})=(D^2)^{g-1},\qquad
 X_{p^i}(H_{A,m})=(D^2)^{2(g-1)},\qquad g=p^{\min(i,b)}.          \tag{3}
$$
The covers admit the [Brieskorn presentation](https://ahl.centre-mersenne.org/item/10.5802/ahl.89.pdf#page=15) $\Sigma(A,m,n)$ for $n=p^i$. Put $m'=m/g,n'=n/g$. By [Neumann–Raymond, Theorem 2.1](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/neumraym.pdf#page=5) this is Seifert fibered over the sphere with $g$ fibers of multiplicity $A$ and two of multiplicities $m',n'$ (allowing one). Indeed the least common multiple is $Amn/g$, orbit counts are $g,1,1$ and twice the genus is $2+g-(g+2)=0$. This fills a product of a $(g+2)$-holed sphere and a circle by slopes $\alpha\mu+\beta\lambda$, where $\mu$ is the base boundary and $\lambda$ the fiber. For the $A$ fibers the Seifert formula gives $\beta(mn/g)\equiv1\pmod A$, hence $\beta\equiv1\pmod5$ since $m,n,g\equiv1\pmod5$. Reversing conventions may negate the slopes' second coefficients. Both remaining multiplicities are one modulo five.

The vacuum and nontrivial label give
$$
 S=D^{-1}\begin{pmatrix}1&\phi\\\phi&-1\end{pmatrix},\qquad
 T=\operatorname{diag}(1,e^{\pm4\pi i/5})
$$
up to common phases, with $T$ the meridian twist. These are [the odd-level torus formulas](../jones-trial-22/surgery.md#all-odd-moduli) in the Fibonacci basis. Equivalently use [Gilmer, §§5.1–5.2](https://arxiv.org/pdf/math/0612282#page=20) on odd functions modulo five. In coordinates $(\lambda,\mu)$ take a gluing matrix $f$ with second column $(\beta,\alpha)$. Let $v$ be the associated filling state, the image of the vacuum $e_1$. For the $A$ fibers the second column of $S_{\rm geom} f$ is $(A,-\beta)\equiv(0,\pm1)\bmod5$ with geometric generator of top row $(0,1)$. Thus $S v=e_1$ up to phase by the vacuum stabilization calculation in the cited torus formulas. At each of the two remaining fibers $\alpha\equiv1\bmod5$. Change its section by an integer $k$ so that $\beta+k\alpha\equiv0\bmod5$. Compensate for these two changes by the negative sum of the two integers at an $A$ fiber. This does not change its coefficient modulo five and all changes extend over the punctured sphere since the total boundary degree is zero. Now each remaining $v=e_1$ up to phase.

Filling the product by ordinary solid tori with core labels gives $S^2\times S^1$ with vertical labels. Its invariant is the dimension of the sphere block, the vacuum coefficient of the fusion product. The nontrivial label squares to the sum of both labels, and $S$ diagonalizes its multiplication matrix with eigenvalues $\phi,-1/\phi$. Multilinearity therefore gives
$$
 Z=\sum_{k=1}^2 S_{1k}^{2-(g+2)}\prod_{j=1}^{g+2} (S v_j)_k
$$
up to a global phase. Only the vacuum term survives and $|Z|=D^{g-2}$. As $|Z(S^3)|=1/D$, this proves the first equality of (3). Squared moduli multiply under connected sum since a sphere meeting a knot twice lifts to a sphere and the normalized invariant is multiplicative. Mirroring preserves squared modulus, proving the second equality. Also $D^2=\phi+2$ has norm five, so its valuation at any place over five is positive.

## 3. Disjoint sets of simultaneous Jones evaluations

For a fixed $b$ index all the probes just constructed by $s=(A,m)$. Write
$$
 G_s(t)=V_{H_{A,m}}(t)=V_{T_{A,m}}(t)V_{T_{A,m}}(t^{-1}),
 \qquad F_s(t_1,\ldots,t_h)=\prod_{j=1}^h G_s(t_j).
$$
**Lemma.** For distinct nonnegative integers $l,l'$ put $w=(D^2)^l$ and $w'=(D^2)^{l'}$. There is a polynomial $P$ in finitely many coordinates indexed by $s$ such that
$$
      P((w F_s)_s)=1,\qquad P((w' F_s)_s)=0                           \tag{4}
$$
as Laurent identities.

First there are no two tuples $t,z$ of nonzero algebraic numbers satisfying $wF_s(t)=w' F_s(z)$ for all probes. Fix an additive valuation $v$ above five on a common number field. Choose $A=5u$ as above with $A\equiv1$ modulo all the orders of the residues of the valuation-unit arguments among $t_j,z_j$. These orders are prime to five. We can arrange $u$ coprime to $Mp$ by the Chinese remainder theorem, imposing $u\equiv1$ at any extra prime divisor outside those orders.

For any valuation-unit argument $x$, (2) gives $v(G_s(x))=0$. In fact at a residue $y\ne\pm1$ the numerator reduces to $1-y^2$ since $y^A=y$, and the prefactor is a unit. At $y=\pm1$ use the Laurent polynomial value one directly. For any argument $x$ of nonzero valuation the two extreme coefficients in the quotient of (2) are $1,-1$, with span $A+m-2$. Thus
$$
                        v(G_s(x))=-(A+m-2)|v(x)|.
$$
All values are nonzero. The asserted equality of scaled products now forces the fixed nonzero $(l-l')v(D^2)$ to be a fixed multiple of $A+m-2$ for infinitely many $m$. This is impossible.

To obtain a **polynomial** separator we must also prove closedness of the images. We give the details to justify use of unrestricted linear functionals in (1). Work over $k=\overline{\mathbb Q}$. It suffices first to use $h+1$ distinct indices with $A=5$. In this subfamily the polynomials $G_s(t)=Q_s(t+t^{-1})$ are pairwise coprime. In fact any root $t$ of $V_{T_{A,m}}$ has $t\ne0,\pm1$ and
$$
                 R(t)=\frac{1-t^{A+1}}{1-t^{A-1}}=t^{m+1}.
$$
The denominator cannot vanish, since simultaneous vanishing forces $t^2=1$. A common root at two different $m$ with the same choice of inversion gives a root of unity by division. Opposite choices also give a root of unity by $R(t^{-1})=t^{-2}R(t)$. Yet any root on the unit circle would have $|1-t^{A+1}|=|1-t^{A-1}|$, hence $t^{2A}=1$ or $t^2=1$. For $t^A=1$ the numerator in (2) is $(1-t)(1+t^m)$, which cannot vanish for odd $A$. For $t^A=-1$ it is $(1+t)(1-t^m)$, impossible for odd $m$. Every root of $Q_s$ lifts to a nonzero $t$, proving the assertion.

Use the elementary symmetric coordinates of $t_j+t_j^{-1}$, writing
$$
 R_y(X)=\sum_{j=0}^h y_j X^{h-j},\qquad
 A_s(y)=(-1)^{h r_s} b_s^h\prod_{Q_s(\alpha)=0}R_y(\alpha)
$$
with multiplicities, $r_s=\deg Q_s$, $b_s=\operatorname{lc} Q_s$. This homogeneous form of degree $r_s>0$ gives $F_s$ when $R_y(X)=\prod_j(X-t_j-t_j^{-1})$. Every tuple $(1,y_1,\ldots,y_h)$ is obtainable this way over $k$. The forms $A_s(0,y_1,\ldots,y_h)$ for the $h+1$ chosen indices have only the origin as common zero. Otherwise a nonzero polynomial of degree at most $h$ would vanish at $h+1$ distinct roots.

Consequently $k[y_1,\ldots,y_h]$ is finite as module over the subalgebra generated by these $F_s$. Indeed by the Nullstellensatz all monomials of sufficiently large degree lie in the ideal of their highest homogeneous forms. Express each using homogeneous multipliers, and replace the leading forms by the full polynomials. The remainders have smaller degree, and so do the multipliers, proving finite generation by induction. This adapts [Trial 20's homogenization](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/1cef0bf04425265b9c0c4023190469d831350e9f/Detection_6/jones-trial-20/explore.md).

By the Nullstellensatz applied to two independent tuples of symmetric coordinates, the absence of a simultaneous solution above holds already for finitely many probes. Include the chosen $h+1$ as well. The map from the symmetric coordinates to this finite set of evaluations is finite by the preceding module argument, hence has closed image by lying over. The same holds after scaling. The two scaled closed images are disjoint, so their vanishing ideals are comaximal, giving (4).

## 4. Eliminating all monomials using the different depths

For fixed $b$, adjoining any $H_{A,m}$ of its progression by connected sum preserves the knot hypotheses and multiplies the $e$ term's quantum monomial by
$$
 W_b(e)=(D^2)^{2\sum_{i=1}^a (p^{\min(i,b)}-1)e_i}.
$$
It multiplies the tensor inside $L_e$ by $F_s$. Fix a group of indices with the same weight $w$. Multiply the separators in (4), one for each other weight $w'$ at that depth. The resulting polynomial $B$ takes value identically one on $(w F_s)_s$ and identically zero on all other scaled tuples.

Take the linear combination of (1) prescribed by $B$, interpreting each monomial as adjoining the indicated multiset of probes by connected sum to an arbitrary allowed base knot $K$. The constant term uses $K$ alone. For the $e$ term this multiplies the tensor **inside** the functional by $B((W_b(e) F_s)_s)$. Hence precisely the desired group survives with its original tensor unchanged. This is an identity for every allowed $K$, so repeat within each group at the next depth.

The first weight fixes $\sum_i e_i$. Subtracting consecutive exponents of $D^2$ gives $2(p^b-p^{b-1})\sum_{i\ge b} e_i$ at depth $b\ge2$. Thus all groups become singletons. Evaluating at the unknot proves the theorem.

## Extension to all degrees coprime to ten

The theorem also holds with $p^i$ replaced by **any distinct integers $n_i>1$ prime to ten**, provided the listed $dr$ are prime to $N=\operatorname{lcm}_i n_i$. In particular one can take the full tower for any odd prime other than five. For depth $b$ use $M=10\prod dr$, $A=5u$ with $u$ prime to $MN$, and $m\equiv n_b\pmod N$, $m\equiv1\pmod{AM}$. Then $g=\gcd(m,n_i)=\gcd(n_b,n_i)$.

In the calculation of Section 2, $\beta$ at each of the $g$ fibers of multiplicity $A$ is the same nonzero residue modulo five up to sign, since $\beta(mn_i/g)\equiv1\bmod A$. Thus $Sv_j$ is the same single basis label up to phase at all these fibers. Indeed for second column $(0,c)$ modulo five with $c\ne0$ the odd-function torus action sends the vacuum to the label of $c^{-1}$ up to sign and phase. At each of the two remaining fibers $\alpha$ is nonzero modulo five. To use the same assertion for $v_j$, first observe that our coordinates give column $(\beta,\alpha)$, so its top entry may be nonzero. **Choose the Seifert representatives** by replacing $\beta$ by $\beta+k\alpha$ to make it zero modulo five at these two fibers separately. Compensate by subtracting the sum of the two integers $k$ from the section choice at one $A$ fiber, a change of its coefficient by a multiple of $A$. These section changes extend over the punctured sphere since their boundary degrees sum to zero. Thus the two remaining $v_j$ are single basis labels. The surviving term in the fusion formula gives
$$
        X_{n_i}(T_{A,m})=(D^2)^{g-1}\phi^{k}
$$
for some integer $k$, because every matrix entry has modulus $1/D$ or $\phi/D$. The labels, and hence $k$, are fixed across this progression and the permitted $A$ since $m\equiv1\bmod5$ and $g,n_i$ are fixed. The number $\phi$ is an algebraic unit. Likewise in Section 2 the two remaining columns may be adjusted this way when necessary, even if their top entries were nonzero initially.

In Section 3 the same proof separates any two nonzero algebraic weights with distinct valuations above five. Group the terms by weight valuation. For each group the union of its finitely many scaled images is closed after choosing enough coordinates to separate each pair across groups, so again one can keep a group unchanged and kill all others. Dividing the valuations by $2v(D^2)$ now gives the matrix $[\gcd(n_b,n_i)-1]$ on the exponent vectors. This matrix is positive definite, since
$$
 \gcd(n_b,n_i)-1=\sum_{d>1,\ d\mid n_b,\ d\mid n_i}\varphi(d)
$$
with Euler's totient $\varphi$, and the incidence columns at $d=n_i$ alone form a triangular matrix with diagonal one in increasing order. Thus all exponent vectors separate.

## Comparison and remaining gap

The [opening](quantum-opening.md) preceded archive consultation. Its suggested marked traces need the surgery weights in [Trial 22](../jones-trial-22/a.md), and the ordinary first trace is not generally zero. At level five the two degree-one equations do fix the two transfer traces, but the actual geometric probes above have different higher traces in aggregate while matching the unknot at any prescribed finite set of earlier coprime stages and levels. The [frozen archive](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/1cef0bf04425265b9c0c4023190469d831350e9f) supplies the tensor method cited above and [Trial 19's Fibonacci calculation](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/1cef0bf04425265b9c0c4023190469d831350e9f/Detection_6/jones-trial-19/quantum.md) at the double cover. The present obstruction uses a variable multiplicity divisible by five to separate entire evaluation images at each depth.

The probes have nonconstant ordinary polynomial. The proof does not realize a nontrivial Jones unit, nor does it preclude constraints conditioned on that exact value. In particular a vanishing implication restricted to $V_K=1$ need not extend to any identity (1) before this specialization. Neither the number of primes realizing unity nor even the existence of one is resolved.
