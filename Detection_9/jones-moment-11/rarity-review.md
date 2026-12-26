# Verification of the rarity estimate and a bound for F1

I checked [rarity.md](rarity.md) against the [Note 11 target and baseline](target.md), [Trial 25 F2](../../Detection_7/jones-trial-25/02/VERDICT.md), its [braid proof](../../Detection_7/jones-trial-25/02/forward.md) and [Trial 26 §1](../../Detection_7/jones-trial-26/asymptotics.md). The estimate $\exp(0.014X)$ for determinant-one F2 failures is valid. The reconstruction below also gives smaller constants. It concerns actual knot types, without the assumption that the marked diagram has minimum crossing number.

Let $E_2(X)$ count oriented classical knots with $c(K)\le X$ admitting at least one marked pure braid power past the F2 threshold for which the absolute determinant is nonconstant as the exponent varies over the integers. At determinant one this is exactly failure of F2. Let $E_1(X)$ count all knot types up to that crossing bound failing [F1](../../Detection_7/jones-trial-25/01/VERDICT.md), also with orientation. Then
$$
 E_2(X)\le \exp\left(\frac{2\log 32}{957}X+o(X)\right),\qquad
 E_1(X)\le \exp\left(\frac{\log 32}{43440}X+o(X)\right).
$$
In particular $\exp(0.00725X)$ and $\exp(0.00008X)$ suffice eventually. The bounds also apply on forgetting orientation, restricting to primes or fixing any rank. Both allow either mirror. The first bound does not count knots of determinant greater than one whose replacement determinants are constant, since the literal F2 requirement of determinant one can then fail even for an identity block.

## The F2 parameters

Write $S=\operatorname{span}_A V_K(A^{-4})$ and $M$ for its number of distinct nonzero roots. Then $M\le S\le4X$ by clearing a monomial and the ordinary Jones span bound. For the latter, the extreme state bounds give span at most $2c+2(a+b-2)$ where $a,b$ count the two uniform states of a connected $c$-crossing diagram. The surface with these circles capped and one saddle per crossing is connected, so $a+b-c\le2$. The writhe correction preserves span.

Choose any witnessing presentation. Write $n,\ell,h,s$ for width, base word length, exterior crossing count and exponent, and $V_u=V_{K_u}(A^{-4})$. Purity gives knots at every replacement. A trivial braid, in particular width one, cannot witness nonconstancy.

### Width two

Write $\beta=\sigma_1^{2a}$ with $0<2|a|\le\ell$. For $\delta=-A^2-A^{-2}$, the two projectors are $I-e/\delta$ and $e/\delta$. With the common exterior writhe monomial suppressed,
$$
 \delta V_u=(\delta E(I)-E(e))x^u+E(e)y^u,
$$
where $E$ closes the indicated matching with the exterior and removes one loop factor. The crossing eigenvalues $A,-A^{-3}$ give normalized monomials $x,y$ differing by $8|a|$ in exponent. A single surviving term gives $V_u=V_0$ times a Laurent monomial of unit coefficient for all $u$, contradicting determinant variation. This cancellation is made as a Laurent identity before evaluating at a zero of $\delta$.

Before smoothing, the two closures have at most two components, since the exterior consists of two arcs. Each smoothing adds at most one. Thus both coefficients have radius at most $h+2(h+1)+2=3h+4$. The threshold $|s|>240h+864\ell+4$ separates their translates. Since $\delta$ adds four to span,
$$
 4X\ge S\ge8|as|-6h-12,\qquad h<\frac{4X+12}{1914}.
$$
Consequently $|s|\le(160/319)X+O(1)$ and $\ell,|a|=O(X)$. Only the integers $a,s$ need be retained for the power. This also verifies the looser constants $0.51$ and $0.00213$ in the draft.

### Width at least three

Put $d=1+\mathrm{Cat}_n\ge6$, $Q=\binom d2$, $p=6\ell$, $C=6h+Qp$, $b=\binom{d-1}2$, $m=(d-1)(d-2)$ and $L=(d-3)!$. Thus
$$
 |s|/m>L[4C+b(8(d-1)C+2+4Qp)].
$$
I checked the following ingredients of the Wronskian estimate.

* The normalized Temperley–Lieb matrix $P$ and its inverse have Laurent radius at most $p$ by the one-loop bound per generator and the writhe correction. Purity gives $P(1)=I$. Generic diagonalizability follows from unitarity on the unit arc near $i$. At $\delta=2$ the matching Gram matrix is positive definite by the binary-word vectors constant on matched pairs. Flipping alternate positions gives vectors with distinct lexicographically least words, the parenthesis words. Positivity persists, and the adjoint crossing equals the inverse. Hence the squarefree part of the generic characteristic polynomial annihilates the matrix after infinitely many specializations and therefore identically.
* On the splitting curve of degree $D$ over $A$, the distinct eigenvalues are units off the ends by integrality for $P$ and $P^{-1}$. Each end order has absolute value at most $p$ times ramification by rescaling the matrices to be integral there. The discriminant of the distinct roots is a nonzero Laurent polynomial of radius at most $2Qp$. Away from its zeros and the ends the roots split locally, so Riemann–Hurwitz gives $2G-2\le4DQp$. Distinct eigenvalue ratios are nonconstant since all specialize to one over $A=1$. Their pole degrees are at least $D/m$ by passing to the field generated by the two roots, of degree at most $(d-1)(d-2)$, and pulling a pole back to the splitting curve.
* Clear the Vandermonde $W$ of just the distinct eigenvalues to write $WV_u=\sum_i a_i\lambda_i^u$. The first samples have radii at most $6h+jp$ at index $j\ge0$ by the state count. Cramer's rule costs at most $6h+p\sum_{j<d-1}j\le C$ at each end in base orders. Hence $W,a_i$ are regular off the ends with pole degrees at most $2DC$. Discard identically zero $a_i$. If a single term remains, its base is $V_1/V_0$, a rational Laurent unit with value one at one. It is a monomial, forcing constant absolute determinant.

For a minimal constant dependence among $k$ nonzero functions, divide by one member to obtain $f_i$, including $1$. Write $H_*=\sum_v-\min_i\operatorname{ord}_v f_i$. It bounds each pole degree. All Wronskians omitting one column are proportional nonzero differentials of weight $b_k=\binom{k-1}2$. Minimal dependence gives proportionality and independence of each retained family. Distinct initial orders after a constant basis change at a regular point give nonvanishing by a Vandermonde determinant. The chain rule gives the weight. At each point omit a member of least order. The Wronskian order is at least the sum of the remaining orders minus $b_k$ by differentiation, with no loss if all are units. Summing over the curve bounds $H_*$ by $b_k(2G-2)$ plus the total local losses.

First, a dependence among the surviving eigenvalue terms at $s$ alone would have $k\le d-1$ and at most $D(2+2kC)$ exceptional points, counting the ends and coefficient zeros. The second eigenvalue term relative to the denominator has pole degree at least $D(|s|/m-4C)$ by subadditivity and the pair-field bound. Therefore
$$
 |s|/m\le4C+b(2dC+2+4Qp),
$$
contradicting the strict threshold. This proves independence without using the number of target roots.

Adjoining $WV_s$ now gives a minimal dependence with $3\le k\le d$, since the expression uses all surviving terms. Divide by an eigenvalue term again. Count the ends, coefficient zeros and zeros of $W$ at cost $b_k$ each, at most $D(2+2kC)$ points in total. At each further target zero omit a unit. Only the target column can lose order, by at most $k-2$ because that is the greatest derivative order. At most $DM$ points incur this cost. Thus
$$
 |s|/m\le4C+b(2dC+2+4Qp)+(d-2)M.
$$
Subtracting the strict threshold with $L\ge1$ gives
$$
 4X\ge M>\frac{Lb(6d-8)}{d-2}C
 =\frac{(d-3)!(d-1)(6d-8)}2 C\ge420C.
$$
The last factor is increasing from $420$ at $d=6$. We get $h+Q\ell<X/630$, $d=O(\log X)$ by factorial growth, and $|s|=X^{O(1)}$ by the preceding upper estimate. These bounds are uniform in the chosen witnessing diagram. In particular $n=O(\log X)$. The braid word needs at most $(2n)^\ell\le e^{Q\ell}$ choices, since $d\ge n+1$.

## Counting disk diagrams and knot types

For a connected spherical map with $e$ edges, loops and multiple edges allowed, the bound $\mathrm{poly}(e+1)16^e$ follows by choosing a spanning tree with $t$ edges. Mark a starting corner. There are at most $4^t$ rooted plane trees, and the other $2(e-t)$ half-edges are distributed in contour order among the $2t$ corners with at most $\binom{2e}{2t}\le4^e$ choices by weak compositions. Outside a regular tree neighborhood the residual arcs form a noncrossing pairing, giving at most $4^{e-t}$ choices. For $t=0$ use a single marked vertex with cyclically ordered ends. Summation over $t$, orientation and a root cost at most polynomial factors. This encoding recovers a map up to spherical homeomorphism.

Collapse the boundary of a disk diagram with $h$ crossings and $2n$ ends to a vertex. The projection is connected when each component meets the boundary, as holds here because cutting a knot leaves only arcs. There are $2h+n$ edges. The boundary order, a first end and a direction specify how to reopen the vertex and attach the braid. The matching at each crossing is opposite in cyclic order, with two choices of overpass. This proves the draft cost $h\log512+n\log16+O(\log(h+n+2))$. Even using $0.00213X$ for width two gives $0.00213\log512<0.01329$. At higher widths the word cost is absorbed using $h+Q\ell<X/630$. No enumeration of presentations outside this encoding is necessary. A single code specifies one knot type up to a bounded number of orientation or reflection choices.

Here is a smaller cost when $h+n=O(X)$ and $n\log(X+2)=o(X)$. For $n\ge2$, expand the marked vertex inside its disk to a path of $n-1$ vertices, each of degree four after attachment, attaching the old ends in cyclic order to the free half-edges. There are exactly $2n$ such slots. Mark the path edges and first outside end for reversal, marking just the vertex and first end if $n=2$. The expanded projection is connected and four-valent. It has a checkerboard shading because all degrees are even. Put a vertex in each black face and an edge across each crossing joining the opposite black sectors. This spherical map is connected, since consecutive crossings along a projection edge have black faces in common. Its medial graph recovers the projection by putting a crossing on each map edge and joining consecutive edge ends around each black face vertex. This also works with loops and bridges. Thus one can record a map with $h+n-1$ edges, the expansion marks in $(X+2)^{O(n)}$ ways, and the $h$ actual overpasses. Contracting the marked path and reopening recovers the disk. The resulting logarithmic cost is
$$
 (h+n-1)\log16+h\log2+O(n\log(X+2))=h\log32+o(X).
$$
All F2 integer parameters have polynomially many choices. The width-two logarithmic cost is at most $2X\log32/957+o(X)$ and the other widths together cost at most $X\log32/630+o(X)$ including the braid words. Taking the union proves the first bound.

## F1 without any determinant assumption on the output

Use [Trial 25 round 1](../../Detection_7/jones-trial-25/01/forward.md). A failure supplies a preferred satellite $K=P(L^{\#s})$, with absolute winding $m\equiv2\bmod4$, $m+3>3c(L)$, and an annular pattern diagram with $h$ crossings and a generic radial cut of size $r\ge m$. Its threshold is
$$
 C=12h+4+4r,\qquad N=\lfloor r/2\rfloor+2,\qquad
 s>B=C+2(N-1)\binom{N-1}{2}(C+1).
$$
The meridian of the companion maps to $2\bmod4$, so each lifted exterior is a double cyclic exterior cover. The lifted longitude bounds a lifted Seifert surface, and filling along the meridian square gives the double branched cover. The homology modulo the peripheral image thus has order $(\det L)^s$. Failure requires $\det L>1$. Hence $c(L)\ge3$ and $m\ge10$. The symmetric normalized Alexander polynomial of $L$ has span at least two. By the satellite and connected-sum formulas,
$$
 \Delta_K(t)\doteq\Delta_{P(U)}(t)\Delta_L(t^m)^s,\qquad
 X\ge\operatorname{span}_t\Delta_K\ge2ms.
$$
Indeed the Seifert matrix bounds span by twice genus, at most the crossing number by the Seifert algorithm. Laurent spans add under products. This also shows immediately that $\Delta_K=1$ suffices for F1, as used in the candidate family.

Since $N\ge7$, $B\ge181C+180$, whence $h<X/43440$. Also $B$ grows at least as a positive constant times $r^4$, so $r=O(X^{1/4})$ and $m=O(X^{1/5})$ by $2ms\le X$. The latter and $3c(L)<m+3$ give at most $\exp(O(X^{1/5}))$ companion choices by encoding an ordinary minimum diagram as a spherical map with crossing choices. The exponent $s$ is at most $X$.

Cutting the annular pattern along the radius gives a disk with $2r$ ends and $h$ crossings. Each component meets the cut since the pattern is a single knot and $r>0$. The two boundary blocks glue by matching their radial orders. A first end, direction, and the block size specify this gluing up to the choice of inner boundary. The preferred framing fixes the satellite once the pattern and oriented companion are known. With $r$ in place of $n$, the disk estimate gives $h\log32+o(X)$ since $r\log(X+2)=o(X)$. Summing all choices proves the second bound.

The F1 count actually covers every such long presentation with $m\ge10$, $\Delta_L\ne1$ in symmetric normalization with $\Delta_L(1)=1$ and $c(L)\le m^4$, even omitting the congruence and peripheral test. Indeed the same span calculation gives $c(L)=O(X^{4/5})$, still a subexponential cost.

These estimates bound the excluded populations. They do not bound the number of exact Jones units or establish the existence or finiteness of nontrivial prime units.
