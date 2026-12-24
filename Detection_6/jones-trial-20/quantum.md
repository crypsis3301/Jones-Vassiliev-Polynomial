# What simultaneous Jones congruences can force

I used [ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76c90e6d98f90120aca6980a79e43abd7a) and [Trial 19](../jones-trial-19/RESULTS.md), including its [linear obstruction](../jones-trial-19/quantum.md). The goal is finite rational prime support of
```math
a(K)=|\mathrm{Hom}(\pi_1Y_2(K),A_5)|
```
for classical knots with ordinary Jones polynomial exactly one. I do not prove or disprove this. The following obstruction applies to arbitrary tests on simultaneous residues, including nonlinear tests. It uses single classical knots at every finite stage. The number of bridges can stay fixed as the precision increases.

## Statement

Put $R=\mathbb Z[t,t^{-1}]$. For every integer $r\ge0$ there is an $m=m(r)$ such that for **every** finite-index ideal $I$ of $R$ and **every** positive integer $h$, some classical knot $K$ presented as a $2m$-plat has
```math
 a(K)=1+120r,\qquad
 V_K-1\in I\cap (t^2-1)^h R .
```
Thus $\det K=1$ exactly, and all Taylor coefficients of $V_K-1$ below order $h$ at both signs vanish integrally. Multiple residue tests can be put into one $I$ by intersection. The list $1+120r$ is the entire arithmetically possible list at determinant one by the free $\mathrm{Aut}(A_5)$ action on nontrivial maps. In particular, given any prime $p>5$, one can choose $r$ once so that $p$ divides the count at all precisions. There is no primeness assertion about these knots.

Moreover one element of the profinite completion of the pure braid group on these same $2m$ strands gives the unknot Jones residues at **all** finite precisions simultaneously, with the indicated finite coloring data. This assertion concerns continuous extensions of the finite tests. There is no deduction that an ordinary braid realizes the limit.

## Recognizing the count by three kinds of surjections

Let $G=A_5$, $\Gamma=\pi_1Y_2(K)$ and $D=\pi_1(S^3\setminus K)/\langle\!\langle\mu^2\rangle\!\rangle$ with meridian $\mu$. Then $D=\Gamma\rtimes\langle\mu\rangle$ by the index-two covering construction and filling along the lifted meridian square. Write $\alpha$ for the involution of $\Gamma$ induced by $\mu$. At determinant one $\Gamma$ is perfect, so every nontrivial map $f:\Gamma\to G$ is surjective since the proper subgroups of $G$ are solvable.

Use these three targets and meridian classes.

| Target | Class | Size |
|---|---|---|
| $G$ | Double transpositions | $15$ |
| $S_5$ | Transpositions | $10$ |
| $W=G^2\rtimes\langle s\rangle$, with $s$ swapping factors | $L(x)=(x,x^{-1})s$ for $x\in G$ | $60$ |

If $\alpha$ moves $\ker f$, then $g\mapsto(f(g),f(\alpha g))$ maps $\Gamma$ onto $G^2$. Indeed a proper subdirect product of two copies of a simple group is a graph, which would make the kernels equal. Sending $\mu$ to $s$ extends this to a surjection onto $W$ of the indicated kind.

Otherwise $\alpha$ induces an automorphism of $G$ of order dividing two. Since $\mathrm{Aut}(G)=S_5$, this is conjugation by a unique $u\in S_5$ with $u^2=1$. Extending $f$ by $\mu\mapsto u$ gives a homomorphism to $S_5$. The identity is impossible since $\mu$ normally generates $D$. We have a surjection to $G$ or $S_5$ according as $u$ is even or odd. Conversely a surjection to $G$ in the first row restricts to a surjection on $\Gamma$ by the index bound, and gives exactly this unique extension. Thus if rows two and three have no surjections, and row one has $r$ orbits of surjections modulo $\mathrm{Aut}(G)$, the count is $1+120r$. A stabilizer fixes the generating meridian tuple pointwise and is trivial. Equivalently, at a fixed double transposition there are $120/15=8$ members of each orbit, with $15$ choices for that meridian.

## Two large alternating actions

Take $n=2m$ strands. For either $(H,C)$ in the first or third row consider the generating tuples in $C^n$ of product one modulo simultaneous $\mathrm{Aut}(H,C)$. The braid action uses $(x,y)\mapsto(xyx^{-1},x)$. Let $X_H$ be the braid orbit containing the tuples with repeated adjacent pairs. We justify that these paired generating tuples lie in one orbit for large $m$, that
```math
 |X_H|=\Theta(|C|^n),
```
and that the image contains $\mathrm{Alt}(X_H)$.

The inputs are [Roberts and Venkatesh, formulas (3.7), (4.6), Lemma 4.1, Theorem 5.1 and Proposition 5.2](https://math.stanford.edu/~akshay/research/full.pdf#page=6). In their notation these are the starred sets, so the automorphism quotient has already been taken. A lift of $C$ to a conjugacy class in the reduced Schur cover gives lifts whose squares are central and identical since $C$ consists of involutions. Consequently the lifted product of each paired tuple is the same. The Conway–Parker lemma identifies this fiber, after automorphisms, with a single braid orbit for large $n$. The two mass formulas give the size estimate since all groups and the lift set have bounded size independent of $n$. The full-monodromy theorem gives the alternating action under its three hypotheses.

For $G$ these hypotheses hold by simplicity. For $W$ the derived subgroup is $G^2$, and any nontrivial normal subgroup contains $G^2$ since the factors are interchanged and the centralizer of $G^2$ is trivial. Thus $W$ is centerless and pseudosimple. The class is one $G^2$-orbit and generates $W$. Its abelianization quotient splits and is cyclic. For condition E of Proposition 5.2, every $z$ centralizing $c\in C$ can be written $z=z_0 c^\epsilon$ with $z_0\in G^2$ centralizing $c$. The commutator of lifts of $c,z$ in a Schur cover therefore equals that for $c,z_0$. This proves condition E and hence the homological hypothesis.

Use top pairs $(12)(34)\cdots(n-1,n)$ and bottom pairs $(23)(45)\cdots(n,1)$. In $X_H$ write $T_H,B_H$ for the corresponding sets of generating paired tuples. The bottom set also lies in $X_H$, either by the same lifted product or by cyclic rotation. Both have the same cardinality $b_H=\Theta(|C|^m)$ since nongenerating choices lie in the finitely many proper subgroups, each missing some class element. In particular $b_H$ grows and $2b_H<|X_H|$ eventually. By Wirtinger, the number of surjection orbits for the plat with braid $\beta$ is exactly
```math
 |\beta(T_H)\cap B_H|.
```
Indeed the top assignments propagate uniquely, the bottom conditions are equality on the pairs because the meridians are involutions, and the braid preserves the generated group. These conditions are invariant on automorphism orbits. The identity braid closes to the unknot.

## Preserving the Jones tests

Use the bracket representation on the free module of noncrossing pairings of $n$ points, of rank $d=\mathrm{Cat}_m\le 2^n$. The generator is $A(1+A^{-2}e_i)$, with $e_i$ the cap-cup and loop value $\delta=-A^2-A^{-2}$. We use $t=A^{-4}$. In the pure braid group, work with braids of zero signed crossing sums between each pair of strands. The oriented writhe is then zero for these caps. This holds on the commutator subgroup since those sums are additive on pure braids.

First impose the exact jets. Let $N$ be the normal closure in the full braid group of $z=(\sigma_1\sigma_2)^6$, which is pure. At $A^8=1$, $z$ acts by a scalar. Here is a direct check in the three-strand algebra. Set $u=A^{-2}$ and $M=(1+u e_1)(1+u e_2)$. On the two-dimensional left ideal with basis $e_1,e_2e_1$, the matrices of $e_1,e_2$ are
```math
\begin{pmatrix}\delta&1\\0&0\end{pmatrix},\qquad
\begin{pmatrix}0&0\\1&\delta\end{pmatrix}.
```
Hence $M$ has trace $-u^2$, determinant $u^4$ and $M^3=u^6\,1$ there. At $u^4=1$ we have $M^6=1$ there and also on the quotient killing both $e_i$. Together these representations are faithful at these values since the four images of $e_1,e_2,e_1e_2,e_2e_1$ are linearly independent when $\delta^2\ne1$, here $\delta^2=0$ or $4$. Thus $z$ is scalar as claimed.

The derived subgroup $N'$ therefore acts by identity modulo $A^8-1$ over $\mathbb Z[A^{\pm1}]$, since the polynomial is monic with distinct complex roots. Commuting two matrices congruent to identity modulo a power of this ideal doubles the exponent. For sufficiently deep derived subgroup $N^{(j)}$, $j\ge1$, the bracket action is identity modulo $(A^8-1)^h$ and all crossing sums vanish. Closing against the fixed caps is integral with each diagram worth $\delta^{\ell-1}$ for $\ell$ loops. Thus the Jones polynomial agrees with one modulo $(t^2-1)^h$, since $\mathbb Z[A^{\pm1}]$ is free over $R$ on $1,A,A^2,A^3$.

The image of $N^{(j)}$ on $X_G\times X_W$ contains the product of the two alternating groups. To see nontriviality of $z$ on either orbit, its action on a triple $(a,b,c)$ is simultaneous conjugation by $(abc)^2$ up to inversion. In $G$ take
```math
 a=(12)(34),\qquad b=(13)(24),\qquad c=(12)(35).
```
The product is a five-cycle so its square fails to centralize $a$. In $W$ use $s,L(x),L(y)$ with $x=(14)(23)$ and $y=(12)(35)$. The square of the triple product is $((xy)^2,(xy)^2)$ and fails to centralize $L(x)$ since $xy$ has order five. Either triple can be put first by starting with $(a,a,b,b,c,c)$ and using inverse Hurwitz moves to bring $b,c$ left unchanged, leaving a separate generating tail of pairs. That tail rules out identification by any nonidentity automorphism. By normality each projection of $N$ contains the corresponding alternating group. The projections of $N'$ equal those alternating groups, which are perfect, simple and of distinct sizes for large $n$. The subdirect product is therefore the product by Goursat's lemma, and remains so under further derived subgroups.

## Keeping the bridge bound independent of the finite ring

We need an elementary size restriction on simple sections. If a subgroup of $\mathrm{GL}_d(F)$ for a finite field $F$ surjects onto $\mathrm{Alt}(q)$, then $q<10d+5$. Choose $\ell=3$ or $5$ different from the characteristic. Disjoint $\ell$-cycles give a subgroup of rank $\lfloor q/\ell\rfloor$ elementary abelian. A Sylow $\ell$-subgroup of its preimage maps onto it. Any finite $\ell$-subgroup in this linear group is conjugate over the algebraic closure to a monomial group. Indeed, split reducible representations by semisimplicity and argue by induction on dimension. In the irreducible nonabelian case a noncentral element central modulo the center generates with the center an abelian normal subgroup acting nonscalarly. Its distinct weight spaces are permuted transitively. Induct on the stabilizer action on one space and transport the resulting basis to the other spaces by coset representatives. The abelian case is diagonal. Thus the diagonal kernel needs at most $d$ generators and the permutation image at most $v_\ell(d!)\le d$ generators, proving the restriction.

The same restriction on nonabelian simple sections holds over a finite commutative ring. Reduction modulo the nilpotent radical has solvable kernel by the filtration by its powers, and the reduced ring is a product of fields. For a subgroup in a product, a simple quotient must come from a subgroup in one factor, by taking the kernel of projection to one factor and using simplicity, then inducting.

Now intersect $N^{(j)}$ with the kernels of the following two finite actions.

* Reduce the bracket module modulo $I\mathbb Z[A^{\pm1}]$, a finite ring by freeness.
* Act on all $10^n$ tuples of transpositions of $S_5$ by Hurwitz moves.

Neither image can have either alternating group as a section when $n$ is large independently of $I,h$. For the first use $|X_G|,|X_W|>10d+5$, and for the second compare $(10^n)!$ with $|X_H|!/2$. Consequently the intersection still maps onto both alternating groups and hence their product. Otherwise the normal kernel of these two actions would have trivial image in a simple factor, making it a section of the product of the finite images.

Choose an even permutation on $X_G$ taking $T_G$ to a set meeting $B_G$ in exactly $r$ points, and the identity on $X_W$. This is possible once $b_G\ge r$ and $2b_G<|X_G|$, with parity adjustable inside a set of size at least two. Realize them by a braid in the intersection. It is pure, so the plat is a knot. Row one has exactly $r$ surjection orbits and the remaining rows have none since the bottom conditions are those of the unknot on those rows. The Jones conditions follow by closure as above, with finite-ring contraction again by freeness. This proves the statement.

## The unresolved passage

Keep $m$ and these two permutations fixed. In the profinite pure braid group impose those finite permutation conditions, the transposition condition, vanishing pairwise crossing sums modulo every integer, and the bracket identity over every finite quotient of $R$ extended by $A$. Each finite subcollection has a genuine braid solution by the proof. Compactness gives the asserted profinite solution. The congruences really do separate Laurent polynomials on ordinary knots, as seen by reducing modulo $(p,t^k-1)$ for sufficiently large $p,k$ depending on the polynomial. But a dense subgroup need not meet an infinite intersection of closed sets. We lack a bound on the Laurent span independent of precision or another means to get a single classical solution. If $r>0$ and the desired finite-support assertion excludes a divisor of $1+120r$, the corresponding finite data still coexist with Jones unity in this completion. A proof of that exclusion must distinguish the classical realizations at unbounded precision from an actual identity on one classical knot.
