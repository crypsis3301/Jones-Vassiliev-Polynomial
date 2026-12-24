# Independent review of the 32-crossing control

**Confirmed.** The [signed drawing](control_candidate32.txt) is an unknot with no immediate I or II reduction, no type III move, and at least two nonzero relative bracket coefficients in every proper disk. Here proper means a transverse boundary off the crossings and strictly between 0 and 32 crossings inside. This refutes [the planner's coverage premise](planner.md) with flypes omitted. It leaves reachability allowing flypes and [Jones detection](CONJECTURE.md) undecided.

I read the candidate routines before writing [a second computation](disk32_review.py). I used the [previous check](control-review.md) up to 25 crossings. The new proof checks the extra moves and computes all pairs independently by opening four terminals, followed by an exact test of the single survivor. Run from the Detection_5 directory with Python 3.10 or later.

~~~sh
python3 -IB jones-trial-11/control_disk_check.py
python3 -IB jones-trial-11/disk32_review.py
~~~

## Geometry

The first program checks the reduction of the 18-crossing seed to the circle and a separate sequence to the 25-crossing diagram. The second reruns the earlier independent replay through 25. From 25 the new log has 26 replacements of simple overpasses or underpasses and five triangle moves. I reconstructed each spherical map by reversing a half-edge along its edge, then rotating around the new vertex. The positive order is outgoing over, outgoing under, incoming over, incoming under. Negative order is reversed. The Euler characteristic is two at every stage.

For each replacement I checked that the old and new blocks have the same constant height type and suppress to the same signed connected interval. Its rotation system determines the embedding in the sphere up to orientation-preserving homeomorphism, by extending across the complementary disks of a regular neighborhood. Thus the two bridges can be compared over the same interval. Each can be lifted above or lowered below it with fixed short tails at the ends, where the two simple arcs are isotopic. This check does not require the dual path search. Each triangle has distinct vertices, six visits and sides lying respectively above and below at both ends, so all three swaps are valid together.

The final signed lists agree exactly. I found 10 bigons, 2 triangles, 13 quadrilaterals, 6 pentagons, 2 hexagons and one octagon. Every side of every bigon and triangle joins an over-visit to an under-visit, ruling out II and III. There are no monogons.

## Why the pair test is necessary

Even for the stronger formulation in [the source on tangles](../../Detection_4/09-tangles.tex), one can recover the actual pairing. A sole matching coefficient $f$ on $H$ is integral Laurent by smoothing. Close by the reflected $H$ and specialize to $A=1$. The absolute bracket of a nonempty $c$-component link is $2^{c-1}$, since crossing changes do not affect this specialization and curls multiply by a sign. Thus for $k$ arcs,
$$2^{c-1}=|f(1)|2^{k-1}.$$
There are no closed strands inside a proper disk of a knot. Since $c\le k$ and $f(1)$ is integral, $c=k$, forcing agreement of the two pairings. The zero bracket is also impossible.

Fix two boundary marks paired by an actual interior arc. For each exterior smoothing, keep only full smoothings in which these marks lie on **different** circles. This gives a linear functional on the relative bracket, since the interior loops already carry their ordinary factors and the condition depends only on the two pairings being glued. It kills $H$, hence the total different-circle contribution vanishes. The common writhe normalization does not change vanishing. Equivalently the [candidate's same-circle sum](control-disk.md) must be one for this unknot.

Each interior arc containing a visit cuts out a nonempty proper cyclic interval of visits. Both extremes lie on distinct edges. Even with repeated boundary crossings of one edge, two arcs using the same unordered pair either share visits or exhaust all visits, both impossible. The parity vector of each interval is independent of which direction is used, as every label occurs twice in total. The vectors on the resulting nonempty subset must sum to zero over the binary field because each inside crossing contributes two visits. Zero-visit arcs are immaterial.

## Four-terminal evaluation

For each unordered pair cut both marked edges. Match edge ends to four new terminals in two pairs according to the cut that produced them. Smooth all crossings with weights $-y^s$ on the oriented smoothing and $-y^{2s}$ on the other at sign $s$. Each completed internal circle contributes $D=-y-y^{-1}$. The algorithm retains the matching of all remaining half-edges and terminals, adding coefficients for identical matchings.

Let $B$ be the final coefficient pairing each cut to itself, and $C$ the sum for the two remaining terminal matchings. Upon reclosing, the former creates two circles and the latter one, so $DB+C=1$ and $DB$ is the different-circle sum. At $y=11$ modulo $998244353$, $D$ is invertible. The closure identity held for every pair. Among 2016 values of $B$ I found 1724 distinct residues, with only $(31,55)$ giving zero. This matches the author's test at $y=7$ modulo $1000000007$.

The survivor is an exact zero. Multiply each of the 32 steps by $y^4$ to clear negative exponents, since at most two circles close per step. In a full smoothing, restoring the removed edges yields at most 33 circles, because the original single traversal gains at most one per smoothing. Hence the coefficient absolute sum of $y^{128}B$ is at most $2^{32}2^{33}$. The integer evaluation at $y=2^{68}$ was zero. Reduction modulo this base and successive division force every coefficient to vanish.

Edges are numbered by the zero-based visit just before them. Visits 32 through 55 inclusive have odd multiplicity for exactly the labels
$$3,5,6,7,8,14,15,16,20,22,23,24,25,26,30,31.$$
The mask is $1676206324$ with label $i$ at bit $i-1$. Thus even the only surviving pair cannot supply the required zero sum. No assertion about a flype orbit enters this proof.
