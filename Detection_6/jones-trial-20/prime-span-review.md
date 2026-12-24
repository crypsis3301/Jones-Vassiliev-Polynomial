# Independent verification of the integral span on hyperbolic prime knots

**Verdict.** The [prime replacement argument](prime-span.md) passes against the supplied revision ab17fb76, including the [finite residue refinement](integral-review.md). The conclusion extends to any fixed lower bound on Jones span. In particular every summand can be required to have $V_K\ne1$. A further corollary gives simultaneous congruences of finitely many coefficient observables on **one** prime knot for one prime power.

Write $F_d(J)=\prod_{i=1}^d V_J(t_i)$ and $a(K)=|\mathrm{Hom}(\pi_1Y_2(K),A_5)|$. For every classical determinant-one knot $J$, integers $d\ge1$, $r\ge0$, finite-index ideal $I$ in $\mathbb Z[t^{\pm1}]$ and thresholds $g,b\ge0$, the verified assertion is
```math
 F_d(J)=\sum_K n_K F_d(K),\qquad n_K\in\mathbb Z,\qquad \sum_K n_K=1
```
with finite support among hyperbolic prime knots satisfying
```math
 \det K=1,\quad a(K)=1+120r,\quad V_K\equiv V_J\bmod I,\quad
 g(K)>g,\quad \mathrm{span}(V_K)>b .
```
Span means largest exponent minus smallest exponent. The unit ideal is allowed. The original question asks for finite rational prime support of $a(K)$ on nontrivial prime knots with ordinary normalized Jones polynomial identically one. It remains open.

## Arithmetic inputs and the span restriction

I checked the use of [quantum.md](quantum.md) and [rigidity.md](rigidity.md) for an arbitrary plat $\gamma$. Perfectness at determinant one makes every nontrivial cover map onto $A_5$ surjective. Each kernel gives $120$ maps. Fixed kernels of the meridian action give a unique extension up to automorphism in one of the $G,S$ rows, since $\mathrm{Aut}(A_5)=S_5$ and an identity meridian would kill the orbifold quotient. Two exchanged kernels give one $W$ orbit by the subdirect product argument. Conversely the two projections on the derived subgroup of $W$ recover the unordered pair, and their kernel intersection determines the surjection up to automorphism. Thus keeping all three paired-set intersections keeps the count, including when it equals one.

The [Roberts–Venkatesh hypotheses](https://math.stanford.edu/~akshay/research/full.pdf#page=11) hold for each of the three generating classes. For the two nonsimple targets the derived group is the unique minimal nontrivial normal subgroup with trivial centralizer. Each class is one orbit of that subgroup, and each centralizer element differs from one in the derived subgroup by a power of the chosen involution. This gives condition E on lift commutators. The paired tuples have identical lift product within each row. The three alternating degrees grow on the distinct scales $10^n,15^n,60^n$. The three test triples in the notes move under $(\sigma_1\sigma_2)^6$, with a fixed generating tail ruling out an automorphism. Normality, taking commutators and simplicity of the distinct factors yield the full product on $N'$. Cutting by the finite bracket kernel preserves it. Indeed loss of any simple projection would make that group a section of a finite linear group of rank at most $2^n$, contradicting the bound $q<10\cdot2^n+5$ for its alternating degree $q$ in [quantum.md](quantum.md). The bound uses the rank of disjoint $\ell$-cycles for $\ell=3$ or $5$ away from the field characteristic, with at most $2\cdot2^n$ generators in a monomial Sylow subgroup after removing the solvable radical kernel.

Consequently one may send the three translated top subsets for $\gamma$ to subsets with intersections $r,0,0$ by even permutations. Their sizes tend to infinity and are eventually less than half the orbit sizes. The inserted pure commutator has zero signed crossing sums on each pair, so the orientations dictated by $\gamma$ preserve writhe. The three-strand scalar calculation works even at $\delta=0$ since $\delta^2\ne1$. Hence $N'$ acts identically modulo $A^8-1$. Integral closure with loop factor $\delta^{\ell-1}$, and freeness over $\mathbb Z[t^{\pm1}]$ for $t=A^{-4}$, give exact equality at $t=-1$ and the requested finite residues.

For the [integral argument](integral.md) take $u=1+M,v=1+2M$ with $30\mid M$, $M>0$. The [torus formula](https://mathworld.wolfram.com/TorusKnot.html) gives up to inversion
```math
 V_{T(u,v)}=t^{M^2}\left(1+t^2(1-t^{2M})\sum_{j=0}^{M/2-1}t^{2j}\right).
```
This gives determinant one, span $3M$ and value one whenever $t^M=1$, even in a ring with nilpotents. As an independent count check, the [torus knot group](https://link.springer.com/article/10.1007/s40863-023-00375-7) has presentation $\langle x,y\mid x^u=y^v\rangle$. Any nontrivial cover map would give a surjection from this group onto one of the three centerless targets, killing the central element $x^u=y^v$. Both exponents are coprime to all three group orders. This would kill both generators. Thus the torus knot and its sum $L_M$ with its mirror have count one.

Restrict $M$ to multiples of the order of $t$ modulo $I$ when the quotient is nonzero. Then $V_{L_M}\equiv1\bmod I$, its span is $6M$, and the polynomials in $t+t^{-1}$ have unit leading coefficient. They can still take value one on any finite list over an algebraic closure of a finite field, by further accommodating orders of the lifted roots. Thus the homogeneous resultants in [integral.md](integral.md) have no common nonzero point over any finite field, even for a drop of the second formal degree. Inverting each coordinate and using [finite residue fields](https://stacks.math.columbia.edu/tag/00FZ) gives the coordinate power containments. Taking homogeneous components then setting $Y_0=1$ lowers the degree of the multipliers strictly. This verifies the finiteness of the full Laurent ring $R$ over the selected finitely generated ring $B$.

Now restrict the additive span to summands with the prescribed count, determinant and residues and with span $>b$. It is a $B$-submodule since span adds under multiplication of nonzero Laurent polynomials over $\mathbb Z$. For each maximal ideal $\mathfrak m$ and power $k$, use the finite-index ideal obtained by intersecting $I$ with the substitution kernels into $R/\mathfrak m^kR$. After approximation, take the connected sum with one more $L_M$ congruent to one modulo this **whole intersection**, choosing $6M>b$. This preserves each test and puts the approximant in the restricted span. The quotient module is finite over $B$, so [Krull intersection](https://stacks.math.columbia.edu/tag/00IP) after localization kills the reference class at every maximal ideal. This proves the strengthened integral result before prime replacement.

## Simultaneous high distance

For each intermediate knot $L$ of span $s>b$, choose a prime $\ell$ avoiding its two extreme coefficients and an integer $k>2s$. Enlarge the list of finite tests by reducing modulo $(\ell,t^k-1)$. The two extreme positions survive in distinct residue classes at cyclic distance $s$. Every polynomial with this residue has span at least $s$, even if many exponents collapse into either class. Only the replacements for this $L$ need satisfy this extra test.

Use the intersection $M$ of $N'$ with the bracket kernel for the combined tests and $H$ obtained by imposing the three permutation kernels as well. Both are normal in the full braid group. Applying [the distance lemma](prime.md) to $M$ at the identity is legitimate since $M$ still acts nontrivially on $X_G$. Its output lies in $H$ and some element $h$ moves an essential curve, since otherwise the initial finite disk distance would be unchanged. This step uses activity of $M$ alone. It never requires activity of $H$ on the finite sets.

The two disk closures for $\gamma D_1,D_2$ are nowhere dense by [Ichihara–Ma, Theorem 4.3](https://arxiv.org/pdf/1605.07267#page=5) with at least three bridges. The open set moved by $h$ is nonempty. The full mapping class group has dense pseudo-Anosov endpoints by minimality of its action on projective measured foliations, so [Maher, Lemma 3.4](https://arxiv.org/pdf/0809.4881#page=20) permits any finite number of distinct attracting points $a_i$ off both closures and repelling points $b_i$ moved by $h$. For each braid lift $f_i$ and either sign,
```math
 u_i(N)^{\pm1}=f_i^N h^{\pm1} f_i^{-N}\in H .
```
[North-south dynamics](https://gauss.math.yale.edu/~dk929/doc/papers/ChoiKim_ML.pdf#page=17) first sends compact sets missing $a_i$ toward $b_i$. Their images under $h^{\pm1}$ eventually lie in fixed compact neighborhoods missing $b_i$. The last power sends them uniformly to $a_i$. Using disjoint compact neighborhoods of the $a_i$ gives the same conclusion for each word with adjacent indices distinct, taking the leftmost limit point.

A bounded-length sequence of paths to $D_2$ would have simultaneous projective subsequential limits with zero intersection along each edge. The first limit is filling and uniquely ergodic, forcing the last to be the same point outside the second closure. Hence ordinary curve distance diverges. [Iguchi–Koda, equation (2)](https://arxiv.org/pdf/2105.00631#page=4) gives divergence of the arc-and-curve distance too. [Bachman–Schleimer, Corollaries 6.1–6.2](https://arxiv.org/pdf/math/0308297#page=13) imply hyperbolicity and genus tending to infinity. Purity preserves the knot connectivity of $\gamma$ even when $\gamma$ itself is impure. Hyperbolicity implies primeness.

## Matrix identity and scope of degree tests

At fixed strand number let $D$ be the dimension of the tensor of the $d$ generic bracket modules over the joint rational function field. For $s>D^2$ the map
```math
 (X_1,\ldots,X_s)\longmapsto
 \sum_\pi \mathrm{sgn}(\pi) X_{\pi(1)}Y_1 X_{\pi(2)}\cdots Y_{s-1}X_{\pi(s)}
```
is alternating multilinear on a $D^2$-dimensional space for any fixed $Y_i$. It vanishes. After substituting braid matrices, right multiplication by the matrix of $w_{\rm id}^{-1}\gamma$ is common to the entire sum. Its dependence on the substituted matrices causes no problem.

For $\pi\ne{\rm id}$ let $j$ be the largest moved position. After suffix cancellation the junction consists of $x_{\pi(j)}x_j^{-1}$. These indices differ. Every other adjacency alternates between the disjoint $x$ and $y$ lists. Each word is therefore covered by the convergence argument, and finiteness gives one common $N$. Contraction by the caps and the common writhe correction gives the claimed signed identity integrally since the Laurent ring embeds into the field. Its identity term has coefficient one. Evaluation at all ones confirms the total weight.

A coefficient monomial of degree $e\le d$ is recovered by setting $d-e$ tensor variables to one and extracting a coefficient. Thus any polynomial equality of bounded degree in Jones coefficients holding throughout the indicated class transfers to $J$. This includes arbitrary commutative coefficient rings and arrays with infinitely many indices, since the finite relation involves only finitely supported polynomials. The count and residue parameters of the test must stay fixed when evaluating at $J$, even if $a(J)$ differs. This conclusion concerns equalities. For instance $\sum_j([t^j](V-1))^2>0$ holds on these large-span summands and fails at $V=1$.

## One knot matching finitely many observables modulo a prime power

Fix a prime $p$, $h\ge1$, and finitely many integer polynomials $Q_i$ of bounded degree in the coefficient array, allowing arbitrary position weights. Put $q=p^h$ and
```math
 P(V)=\prod_i \binom{Q_i(V)-Q_i(V_J)-1}{q-1}.
```
This is integer-valued with rational coefficients of degree at most $(q-1)\sum_i\deg Q_i$ (constant factors may be omitted). For every integer $z$, the coefficient of $X^{q-1}$ in $(1+X)^{z-1}$ equals $\binom{z-1}{q-1}$. In $\mathbb F_p[X]/(X^q)$ the unit $1+X$ satisfies $(1+X)^q=1$. Reducing the exponent to $0,\ldots,q-1$ shows that this coefficient is one exactly when $q\mid z$, and zero otherwise, including negative inputs.

Take $d$ at least one and at least this degree bound. Apply the signed identity over $\mathbb Q$ to $P$ **before** reducing the resulting integer evaluations modulo $p$. This avoids dividing by factorials in characteristic $p$. It gives
```math
 1\equiv P(V_J)=\sum_K n_K P(V_K)\pmod p .
```
Some single summand therefore has $Q_i(V_K)\equiv Q_i(V_J)\pmod{p^h}$ for all $i$, together with every count, residue, genus and span restriction above. The argument uses one prime for these observables. It gives no uniform witness as the list or precision grows. Neither the signed tensor identity nor this individual congruence produces a nontrivial prime Jones unit.

As a separate finite check, I freely reduced all 46,225 nonidentity permutation words for $2\le s\le8$ and checked that each was nonempty with distinct adjacent indices. I also checked the binomial indicator on all 8,295 cases with $p\in\{2,3,5,7,11\}$, $1\le h\le3$ and $-2p^h\le z\le2p^h$, using $\binom{-a}{m}=(-1)^m\binom{a+m-1}{m}$ for $a>0$.
