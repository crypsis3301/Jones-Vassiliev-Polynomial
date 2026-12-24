# Independent check of the 25-crossing unknot

**Verdict.** [The candidate](control.md) refutes the universal `hit_coverage` premise of [the planner](planner.md). I found no repair required. This premise includes all positive-crossing unit diagrams with no immediate I or II reduction, including unknots. No conclusion follows for a least-crossing *nontrivial* unit, for reachability allowing type III or flype moves, or for the [Jones detection conjecture](CONJECTURE.md).

I used Detection_4 at dcdfcce1e3889396c889ecd871b7abbe9cff4740, especially [isolation](../../Detection_4/06-isolation.tex) and [two changes](../../Detection_4/08a-reconnections.tex). I saw the candidate routines before writing [my verifier](control_review.py). I ran the author's certificate and used different computations for both polynomial tests. The verifier reads only the three data constants from the author's script. From the Detection_5 directory run

```sh
python3 -IB jones-trial-11/control.py
python3 -IB jones-trial-11/control_review.py
```

## Geometry

The seed is the first joint rerouting braid of Trial 8 with the caps of Trial 7, also used in [Trial 9](../../Detection_4/check_no_hits.py). The exterior pairs are noncrossing in cyclic order 01237654. Reversing a strand reverses each of its incident signs once. The traversal gives the signed one-component map in `provenance`. The check can start directly on this map. I trace faces by reversing each edge dart then applying the cyclic rotation at its new vertex. At positive crossings this rotation uses over-out, under-out, over-in, under-in, and at negative ones its inverse. The face test at every stage gives Euler characteristic two.

The initial triangle, the all-over reduction from 18,3,6 across the gap between −15 and −16, and all 18 following moves reduce this map to the crossingless circle. At every triangle or bigon I check for an all-over and an all-under side as well as distinct visits. Starting again from the seed, all 18 logged replacements give the asserted drawing. The crossing counts including the seed are
`18 18 19 21 21 22 23 23 23 23 25 25 25 25 25 25 25 25 25`.

There is an independent way to check bridge validity without trusting the path search. Every removed block has constant height type and the inserted block has the same type. Each uses distinct labels, so is projected simple. After erasing either bridge and suppressing its crossings, the same connected interval with the same rotations, signs and labelled ends remains. Connected spherical maps with identical rotations agree by a homeomorphism preserving orientation, extending over the face disks of a regular neighborhood. Thus after alignment each bridge can be lifted above or lowered below the interval with short end tails. Simple arcs between two marked points in that sphere are isotopic relative to the points. This proves invariance at every replacement. The author's dual walk also checks the actual paths.

All eight bigons have mixed-height sides and there are no monogons. All seven triangles are legal. The antiparallel bigons give precisely the nonsingleton groups
$\{1,14\},\{3,16\},\{5,6,7\},\{8,19\},\{9,10\},\{15,18\}$. Adding singletons gives 18 strip variables.

## Independent line test

I used $y=11$ modulo $998244353$ and $D=-y-y^{-1}$, both invertible. With $e$ the oriented turnback, the normalized crossing $-y^s e-y^{2s}I$ acts as one on $e/D$ and as $-y^{2s}$ on its complement. Hence the strip operator in the candidate follows by multiplication, for either sign and all integral totals.

I kept the last label of each group and formed the binary interlacement matrix of the compressed word. For a through set $B$, delete the rows and columns of even through sites and flip the diagonal of odd through sites. The nullity $d$ equals the number of smoothing circles minus one. Indeed assign one binary color per circle. Along the word the changes at the two visits of a site agree. An even through site forces zero change. At a turnback the sum of changes strictly between visits must be zero, and at an odd through site that sum must equal its own change. These are exactly the displayed matrix rules, since paired interior changes cancel. Conversely these rules permit consistent colors from either initial color.

The state table is therefore $D^{d+|B|}$ for $D^{18}V$ before interpolation in the strip weights. I took subset differences, multiplied each resulting coefficient by $(-y^2)^{\sum_{i\in B}x_i}$, subtracted $D^{18}$ at the constant coefficient and performed the ordinary sum-and-difference transform. Only mask zero vanishes among 262144. A line gives an identity in a formal variable $Z$ by infinitely many distinct substitutions $Z=t^{2n}$ over $\mathbb Q(y)$. Dividing its direction by the gcd preserves equal-slope groups, and $Z=-1$ now gives a nonzero parity mask. The contradiction uses specialization only after this formal argument.

## Surgery and independent evaluation

A projected simple interval starting and ending in open edges gives a consecutive cyclic block without repeated absolute labels. I looped by length and then start. There are 251 eligible blocks, 3769 choices with an opposite-sign pair, and 7538 including sides. In a narrow collar, the tracks in transverse order are original, returning and forward. At each end the original turns onto the returning track and the outer track continues onto the complement. These are disjoint turns without any crossing or inserted twist. The return runs backwards, so its crossing signs are reversed. The forward copy keeps its signs. At each selected barrier both added signs reverse. The two mixed signs at such a barrier are then both the original sign and otherwise cancel, giving linking zero in the stated range. The order along a barrier is determined by the oriented intersection sign of the original track with the barrier, namely the crossing sign times the over/under sign on the original track up to a single global convention. Using both sides absorbs that convention. The revised heights do not change this order. I reconstructed both signed component words and verified the spherical face count for every side before changing heights.

For a separate evaluation I checkerboard-colored the faces. A smoothing selects either the two black corners or the other two. The former leaves the corresponding edge of the black graph absent and the latter adds a band along it. For $v$ black vertices and a spanning subgraph with $a$ selected edges and $k$ components including isolates, the regular neighborhood has $2k-v+a$ boundary circles by planar Euler characteristic. Thus one can compute $V$ by starting at $D^{-v-1}$, multiplying by $D$ per selected edge and $D^2$ per completed component, with weights $-y^s$ for orientation-preserving smoothing and $-y^{2s}$ for the other. The verifier retains only the partition of the vertices still touching unprocessed edges. This calculation differs from the author's matching recursion computing $D V$.

The unmodified knot evaluates to one and none of its 25 switches does. Each unchanged surgery evaluates to $D$. Across all 7538 two-change surgeries the 148 distinct residues exclude $D$. These inequalities at one specialization certify Laurent inequalities. The diagram's unknot type follows separately from the geometric reduction above.
