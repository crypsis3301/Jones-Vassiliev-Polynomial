# Trial 12 planning record

`detect` says every classical knot in the three-sphere with ordinary normalized Jones polynomial one is the unknot. I used Detection_4 at dcdfcce1e3889396c889ecd871b7abbe9cff4740 and the Trial 11 [state](../jones-trial-11/STATE.json), [proof](../jones-trial-11/doubling.md) and [report](../jones-trial-11/RESULTS.md).

For unoriented unit types through minimal crossing number N, including the unknot and distinguishing mirrors, the doubling ratio tends to $2^q$, where q counts oriented prime exceptions and infinity is allowed. A single prime P reaches the threshold two. Already its powers give at least $1+\lfloor N/c(P)\rfloor$ types by genus additivity. Thus a rarity estimate against all types leaves the decisive issue untouched. Both proposed routes bypass the ratio. Neither is established. No hypothesis on unknotting number is used.

## A two-arc replacement at a crossing minimum

Work in a marked four-point disk. Use a common slope convention for rational tangles and exterior caps such that the determinant of a closure of slopes $p/q,a/b$ is $|pb-qa|$. The exterior chart includes the gluing reflection. For primitive coordinates take $r(p/q)$ to be the number of single subtractions of the smaller positive coordinate from the larger in $(|p|,|q|)$ until reaching an axis, including the final subtraction at equality. Both axes cost zero. This is a standard rational drawing cost, obtained by reversing the subtractions as single twists with rotations and mirroring as needed. No minimality of that cost is required.

* `fillings` uses the inherited theorem that two distinct rational unknot fillings force a two-string tangle to be rational, plus the rational tangle slope classification and rational closure determinant formula above. See Detection_4/03-primes.tex, “A long twist at a crossing minimum”, case $a=0$. In particular distance one closes to the unknot. These topological inputs are inherited, without fresh external verification.
* `parents` says every model of cost $r>0$ has two distinct distance-one caps of cost at most $r-1$. For $r=0$ they cost at most one. To check it, start with the two axes bounding the positive quadrant. Insert the sum of the primitive bounding vectors and follow the subinterval containing the target until its vector is the sum. The bounds have determinant one throughout. Writing the target as a positive linear combination of the two bounds, each interval choice subtracts the smaller coefficient from the larger. The final pair is $(1,1)$, so the target occurs at insertion r. The bounding vectors were inserted strictly earlier or were axes. Restoring signs preserves costs and absolute determinants. At an axis use the other axis and slope one.

A witness in a c-crossing drawing is a transverse two-arc subdiagram T with $0<m<c$ crossings and relative bracket
$$
 [T]=\pm A^j[R]
$$
for a rational diagram R in the same marking of cost $r<m$. A witness meets the budget if $c-m\ge r$ for $r>0$ or $c-m\ge2$ for $r=0$. A move orbit allows planar isotopies, flypes and Reidemeister III moves in either direction. Call a positive-crossing drawing resistant if nowhere in that orbit can one immediately reduce by I or II.

* `model` asks that every resistant unit drawing have a witness somewhere in its orbit.
* `budget` asks that every resistant unit drawing with a witness somewhere in its orbit have a witness meeting the budget somewhere in that orbit, possibly at a different cut.
* `exposed` asks that every resistant unit drawing have a witness meeting the budget somewhere in its orbit.

For the corresponding rule suppose a nontrivial unit has least crossing number C among all nontrivial units. Every drawing with C crossings of this knot is resistant. At an exposed witness, closing T with either parent cap gives a monomial bracket. These closures are knots since a link with b components has absolute bracket $2^{b-1}$ at $A=1$. Their normalized Jones polynomials are one by the value and first derivative at one. Each costs below C, so both are unknots. By `fillings`, T is rational. Closing it with the cap of slope R gives determinant zero by bracket proportionality and the determinant formula, forcing T to have slope R. Substitution rel boundary saves $m-r>0$ crossings, a contradiction. This argument allows two nonzero planar coefficients. The Trial 11 [32-crossing test](../jones-trial-11/control-disk.md) addresses scalar matching brackets in a single drawing.

## A rank estimate from the full reduced cube

`cube` comprises the reduced Khovanov cube over the field of two elements, its Jones Euler polynomial, multiplicativity of its total homology dimension h under connected sum, and unknot detection by $h=1$. These are the inputs used in [powers](../jones-trial-11/powers.md) and its [review](../jones-trial-11/power-review.md). No preprint bound on the first possible nontrivial rank is required.

For each fixed based oriented unit diagram D take the nth tensor power of its reduced complex in the usual enhanced-state basis. Join two generators if the differential between them is nonzero, ignoring direction when computing a maximum vertex-disjoint matching of size $\mu_n$. Write $L_n$ for the number of generators and $s_n$ for differential rank. Define
$$
 a_n=L_n-2\mu_n,\qquad b_n=\mu_n-s_n.
$$
Both are nonnegative. For the latter choose $s_n$ independent columns of the differential d. Their coordinate span misses $\ker d$ and hence $\operatorname{im}d$. Therefore projecting the image off those coordinates is injective and gives an invertible minor disjoint in row and column labels. A determinant term supplies a matching. This is the square-zero argument in Detection_4/03b-gradings.tex applied to the actual cube. Conversely $s_n$ is exactly the largest size of such disjoint row and column sets admitting an odd number of perfect matchings across the directed submatrix. Thus
$$
 h(D)^n=a_n+2b_n.
$$

* `hall` asks that for every D as above, $\limsup_{n\to\infty}a_n^{1/n}\le1$.
* `parity` asks that for every such D, $\liminf_{n\to\infty}(1+b_n)^{1/n}\le1$.

The first bound is uniform eventually for each fixed D and each exponential tolerance. The second supplies the common subsequence. Together they give $h(D)\le1$ by taking roots, hence detection by `cube`. Each term measures a different obstruction. Their combined bound is equivalent to detection. This equivalence alone supplies no progress. In particular a small *fraction* of unmatched generators need not suffice.

Two abstract complexes test the inference from Jones coefficients alone. Place everything in quantum degree zero with a single degree-zero survivor. Add an isolated generator in each of homological degrees two and five to obtain Euler polynomial one but $a_n=3^n$. Alternatively add two generators in each of degrees two and three with the all-ones two-by-two differential. Its rank is one. Pair all four vertices across the block. In every tensor power pairing in the first nonsurvivor factor leaves just one vertex, yet $2b_n=3^n-1$. These complexes are controls, with no claim of realization by knots.

## Computation and assignments

I used the archived planning skill, its theory and its example schema. From the Detection_5 directory run

~~~sh
python3 -IB planner.py --self-test
python3 -IB planner.py jones-trial-12/graph.json
~~~

The self-test passed. In this [graph](graph.json) the [report](plan.json) gives minimal supports {model, budget} and {hall, parity}. Nine of sixteen formal subsets remain insufficient. Every candidate has gain three. The counts attach no probabilities or research difficulty to the assignments.

1. **Test rational models.** On a hard unknot control enumerate two-arc disks and fit the rational model by determinant evaluations on the two axes and a third slope to fix sign. Verify the relative bracket in both coordinates. A failure of coverage requires the entire allowed orbit. For an over-budget witness at a hypothetical minimum its complementary diagram E closes against R to an unknot at cost $c-m+r<C$. Test whether this forces another short filling or a width bound on R using the two bracket coordinates of E. One unknot filling gives no automatic second filling.
2. **Separate matching and parity.** For each connected component of the differential support graph record the absolute difference of its two parity populations. Their sum S satisfies $a_n\ge S^n$ since tensor support is the Cartesian power and each product of components has multiplicative imbalance. Seek $S=1$ directly via the local merge and split maps. Then test Hall deficits within components and the parity of maximum minors separately. A universal argument from Euler coefficients alone fails both controls above. Even $S=1$ does not by itself establish Hall's inequalities.

Outside this vocabulary, try the simultaneous cheaper closures of [overlapping faces](../jones-trial-11/global.md). The missing implication is from their shared exterior skein data to a geometric reduction or an actual upper bound on the number of new types. The unit ideal for each face separately already fails to select a unit generator.
