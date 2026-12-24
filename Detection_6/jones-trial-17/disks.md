# Short intervals and common chords in a minimum prime unit diagram

The target is finiteness of the number of oriented nontrivial prime classical knots in the three-sphere with normalized ordinary Jones polynomial one. This is a partial result on [route 2](../jones-trial-16/FINITENESS-ROUTES.md) (SHA-256 starting `9b028b86`), with the Jones project at `ab17fb76c90e6d98f90120aca6980a79e43abd7a`. The target remains open.

Assume **single-site rigidity** throughout. If two distinct integral full twists of an antiparallel site give Jones units, its rim bounds a disk missing the knot. The hypothesis includes sites exposed by isotopy. Fix **any** crossing-minimal diagram of a nontrivial prime Jones unit, with $C$ crossings. Work on the projection sphere. There are $2C$ open edges indexed by the cyclic order of visits along the knot.

## A quadratic set of forbidden pairs

Mark any two distinct edges. Join the marks by a simple bridge above the entire projection, rising vertically at the marks. Take a thin disk around this path, transverse to the knot at the two marks only, with opposite intersection signs. Such a disk is obtained by choosing a ribbon framing along the bridge with the desired behavior at its two ends. Use the boundary as crossing circle. The same test can be made below the projection. Put

```math
 b=\left\lfloor\frac C3\right\rfloor .
```

**Interval bound.** If any nonzero full twist gives a unit, one of the two intervals between the marks has at most $b$ visits. Its projected interior is simple, and it realizes the shortest crossing distance between the marks in the projection left by removing that interval. In particular, for at least

```math
 \binom{2C}{2}-2Cb=\frac43 C^2+O(C)
```

unordered pairs, every such test on either side has only the original unit index. These count marked pairs. Different pairs might yield equivalent sites or knots.

### From the twist to a shortest path

For a punctured disk $P$ with nugatory rim, there is a sphere meeting the knot twice whose joining arc between the marks is the bridge, up to isotopy in $P$ fixing the marks. Here and below a punctured disk includes its two intersections with the knot. To see this, span the rim by a disk $E$ missing the knot. The two disk framings agree, so a collar of $E$ can miss the interior of $P$. Minimize the number of transverse interior intersection circles. An intersection circle enclosing neither mark on $P$ can be removed by surgery on $E$ using an innermost such subdisk of $P$. An innermost circle on $E$ therefore cuts a disk on $P$ containing both marks by parity on the resulting sphere. Use that sphere, or $E\cup P$ if there were no intersections. A simple joining arc in that subdisk is isotopic to the original one in $P$ relative to its endpoints.

The sphere expresses the knot as a connected sum, capping the two intervals by copies of the bridge. Primeness makes one capped interval an unknot. Discard that interval $I$ and close the other interval $B$ by the bridge to retain the knot. Any simple replacement path above the whole projection with those ends gives the same closure of $B$. Indeed the horizontal part can move on a sphere above the diagram fixing its two endpoints, with the tails at the marks left in place. The analogous assertion holds below.

Write $s$ for the self-crossings of $I$ and $d$ for its crossings with $B$. Following $I$ and erasing projected loops gives a simple route crossing $B$ at most $d$ times. The resulting closure costs at most $C-s$. Thus $s=0$ and the route of $I$ itself must be shortest, or the same construction would reduce the crossing number. Hence the number of visits on $I$ is $d>0$.

### Counting the separating cycles

No simple closed curve missing the vertices and transverse to the diagram in two points can leave crossings on both sides. Otherwise capping in the two disks gives a connected sum of two cheaper diagrams, impossible by primeness and minimality.

Regard the projection of $B$ as a graph with two univalent endpoints $p,q$ and $f=C-d$ four-valent vertices. Assign each face its dual distance from the face at $p$. A simple path of the minimum possible crossing cost has that dual distance as its length. In particular the face at $q$ has label $d$, and the successive faces along $I$ have labels $0,1,\ldots,d$.

For $1\le i\le d$, take the edges separating labels $i-1$ and $i$. They are the mod-two boundary of the faces of label below $i$, since adjacent labels differ by at most one. Degrees in this edge set are even. It decomposes into edge-disjoint simple cycles, allowing loops and digons. Exactly one edge of the set meets $I$, in one point. Choose the cycle $Z_i$ containing it. These $d$ cycles are pairwise edge-disjoint and each separates $p$ from $q$. Along $I$ they are met in order.

Let $\ell_i$ be the length of $Z_i$. On either side count half-edges of $B$ leaving cycle vertices into that side, omitting cycle edges. The count is odd by the degree sum on that side, since just one endpoint of $B$ is there. If the side contains a crossing strictly off the cycle, the count is at least three. Indeed, a close parallel copy of $Z_i$ on that side meets $I$ once and meets those half-edges once each. A count of one gives a forbidden two-point cut, with the crossing on $I\cap Z_i$ on the other side. Such a crossing strictly off the cycle is supplied by $I\cap Z_{i-1}$ toward $p$ when $i>1$ and by $I\cap Z_{i+1}$ toward $q$ when $i<d$. The two side counts sum to $2\ell_i$. Consequently

```math
 \sum_i\ell_i\ge 3d-2 .
```

At a shared vertex the two cycles cannot cross transversely. Otherwise each quadrant face has label in both $\{i-1,i\}$ and $\{j-1,j\}$, forcing all four labels equal or an empty intersection. Either contradicts the edge definitions. Thus at a shared vertex the other cycle contributes zero or two half-edges on a given side. Oddness forces each $Z_i$ to have at least one vertex on no other selected cycle. Since no vertex belongs to more than two cycles,

```math
 C-d=f\ \ge\ \tfrac12\Big(\sum_i\ell_i+d\Big)\ \ge\ 2d-1 .
```

Equality $C=3d-1$ would force exactly one private vertex on each cycle. At that vertex one unused half-edge must be on each side by oddness. Thus the cycle uses opposite edges. At shared vertices all four edges are used by the selected cycles. Their union would be nonempty and closed under straight passage through crossings, yet miss both endpoints of the single immersed interval $B$. This is impossible. Thus $C\ge3d$, including when $d=1$.

The one-third bridge estimate itself is known. [Korablev and Tarkaev, §3.3](https://arxiv.org/pdf/2009.02718) give it for a longest bridge of a minimal diagram. Here it applies to a diagram obtained after replacing the discarded interval by an upper or lower bridge of the same cost. The layer argument supplies a direct proof in the present setting.

This proves the interval bound. At most $2Cb$ pairs have cyclic distance at most $b$, by counting forward from each of $2C$ starting edges.

## Simultaneous constraints on disks

For a transverse disk in the projection, call a chord **common** if it belongs to every planar matching with nonzero coefficient in the relative Kauffman bracket. The bracket cannot vanish, since gluing the actual exterior gives a unit. Use the conventions of [Detection 4, testing tangles](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/ab17fb76c90e6d98f90120aca6980a79e43abd7a/Detection_4/09-tangles.tex). A proper disk contains strictly between zero and $C$ crossings.

**Common chords.** Suppose a proper disk cuts out $k$ arcs and has $a$ common chords. Put $r=k-a$.

1. Each common chord is an actual arc. These $a$ arcs project simply and pairwise disjointly. They simultaneously minimize total intersections with the remaining projection among disjoint paths in the disk with their prescribed ends.
2. If a chord separates the other $2r$ unmarked endpoints into sets of sizes $2u,2v$, its arc has an even number of crossing visits, at most $\min(b,2u,2v)$. A side with any unmarked endpoints has at least four. In total at most $a\,2\lfloor r/2\rfloor$ crossings are incident on common arcs.
3. In particular a common chord with even one crossing forces at least four other arcs outside the common set. If $r\le3$, every common arc is crossing-free. This covers disks with many supported matchings and includes the exclusion of a single supported matching as $r=0$.

Here the cyclic distance restriction applies to the common arc itself, even if the other interval between its ends is shorter a priori. The joint argument also applies to overlapping disks in the following form.

**Overlapping disks.** Select disjoint closed knot intervals with distinct ends. Each must occur as a common chord in a proper certifying disk. Several intervals may use one disk. For distinct disks require that the marked ends of one miss the other closed disk. Suppose there are mutually disjoint simple paths in the projection joining the paired ends, each path running inside its own disk except at its ends. Then the number of distinct crossings incident on any selected interval is at most the total number of transverse intersections of these paths with the projection after deleting all selected intervals. Ignore the endpoints and choose paths missing vertices. The disks may have crossings in common.

### Recognizing the actual pairs

At $A=1$ the actual pairing can be drawn by straight chords in a round disk, up to an overall sign in the bracket. Indeed crossing changes preserve the bracket there, and a homotopy of arc systems relative to the ends gives isotopies and crossing changes, with framing curls contributing signs. In particular actual tangles with the same pairing and no closed components agree there up to sign.

For straight chords, resolving an interlacing pair gives the two uncrossings with positive coefficients at $A=1$. After either resolution straighten the new chords. The sign in this straightening is positive. The parity of crossings before and after straightening agrees, since there are no self-crossings of the two new arcs, they do not meet one another, and mutual crossing parity for any pair is determined by its ends. Only Reidemeister I changes the parity and contributes a sign. The straightened number of crossings is no greater than the number after smoothing, by the same pairwise parity argument. Induction therefore gives a positive sum of the final planar matchings, up to the initial overall sign.

If a proposed chord is absent initially, keep it absent throughout the resolution. When its two ends belong to the two arcs being resolved, one of the two choices avoids joining them. If the proposed chord occurs initially but interlaces another, resolve that crossing first to eliminate it. In either case some planar matching omitting that chord has nonzero coefficient at one, hence generically. A common chord must therefore be an actual pair interlacing no other actual pair. In particular every other arc has both ends on one side of this chord.

### Placing all twists and removing the marked intervals

Draw each chosen joining path above the diagram, with vertical tails to the marked ends. Use thin disjoint crossing disks along these bridges. A matching containing the chord can be pushed up to show its arc as a cap against the associated crossing disk. Indeed a simple path in a disk between two boundary points is isotopic in that disk to the matching chord, fixing the boundary. Move the other matching arcs by the same isotopy, then raise the chord to the top of the diagram ball. The crossing disk can be taken in a narrow patch of the boundary of this ball along the lifted path. For several common chords in one disk the same construction works simultaneously, since disjoint paths with those pairs form the same planar matching on the chosen endpoints. All inserted twists release as curls. Thus on the whole relative bracket each twist acts by the same framing monomial on all supported matchings.

For overlapping certifying disks, do this calculation one disk at a time with twists in all other disks fixed. To justify the geometry, take the diagram in a thin slab and the crossing disks at a common height above it except for narrow strips down to the marks. Their projections lie in small neighborhoods of the disjoint paths. For any one certifying disk, take its diagram ball with roof just below the high horizontal strips, and sides vertical over the boundary. Other marked tails miss this ball. Its own patches can be moved onto its boundary by a short collar move clear of all other sites. Hence the other surgeries are exterior during this calculation. Every independent full-twist assignment has monomial bracket, thus unit normalized polynomial by value and derivative at one. All sites are antiparallel since each pair belongs to one actual interval in its disk.

We use the [fixed reduced link multiplicity theorem and reductions](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/ab17fb76c90e6d98f90120aca6980a79e43abd7a/Detection_4/02-filling.tex), as in the tangle theorem's full-grid argument. Single-site rigidity makes every edge of this integer grid a nugatory twist, so every filling gives the same knot. In the reductions every surviving count is a sum on a nonempty block of original variables, the blocks disjoint. All surviving counts could be made independently long, contradicting bounded multiplicity if even one survived. There are no constant counts in the reduction. Reversing a split deletion adds a split subunlink, and reversing a merger restores a zero-framed parallel along an annulus missing the rest. Thus the rims bound mutually disjoint disks missing the knot. Individual nugatoriness alone would not justify this step.

Here are the details allowing **simultaneous** replacement. Denote the crossing disks by $P_i$ and the disjoint complementary spanning disks by $E_i$. Straighten their collars as in the one-disk case and minimize all interior intersection circles between the two systems. Any circle enclosing no puncture on a $P_j$ can be removed using an innermost such subdisk, disjoint in its interior from all $E_i$. If circles remain, an innermost one on the $E$ side yields a disk with interior disjoint from all $P_i$. It encloses both marks on its $P_j$ by sphere parity. Otherwise use a whole $E_j$. In either case there is a sphere through just the two marks of one pair, missing the other crossing disks.

The closure of that marked interval against its bridge costs strictly less than $C$. After deleting all other strands, redraw the bridge around the outside of its proper disk, leaving only self-crossings of the interval. Therefore that interval, capped along the sphere, is the trivial summand. An arc in a ball with unknotted simple boundary closure is boundary-parallel, by cutting a spanning disk along the ball sphere and removing innermost circles. The other crossing disks all lie on the opposite side, since they are connected and meet the complementary knot interval. Isotope the trivial arc onto the joining path on the sphere and then to the prescribed bridge in the patch $P_j$, avoiding all other crossing disks. This preserves joint splitting for the remaining rims by transporting their spanning disks. Repeat. Each step replaces just the specified interval, and at the end the knot is the residual projection closed by the chosen bridges. Counting its crossings proves the overlapping-disk inequality.

### Costs for one disk

For a single common arc the preceding argument identifies the discarded interval in the shortest-path proof. If it has visits then its ends are on distinct open edges, since some crossing lies outside the disk. Its visits are bounded by $b$ and it is simple. For multiple common arcs in the same disk their end pairs do not alternate. Any two of their paths that intersect therefore intersect at least twice. At two such intersections exchange the portions between them, smoothing the four branches at each chosen vertex to connect the exchanged pieces to the original tails. Either order of traversal works, since the two possible smoothings at each vertex allow either direction along the exchanged piece. Erase any resulting self-loops. This preserves paired endpoints and does not increase the total number of intersections with the remaining projection or with other paths. Repeating gives disjoint paths. If the initial common arcs met one another at all, the simultaneous inequality would now save all crossings among those arcs. This is impossible. The same inequality proves the claimed simultaneous minimization.

In fact each path separately minimizes its intersections with the projection left after deleting **all** common arcs. If a cheaper route existed, use it and keep the other common paths initially unchanged. Uncross this system by the same two-intersection exchanges, charging only intersections with the remaining projection. The resulting disjoint system would be cheaper in total. Thus following either boundary interval in a thin collar of the disk gives the individual bounds $2u$ and $2v$ using just the endpoints of the remaining strands. Visits are even since every other actual arc has its ends on the same side of the chord. Each supported matching pairs all unmarked ends on either side among themselves. Exactly two such ends on one side would therefore form another common chord. This proves all the stated costs.

## What the bounds leave open

The [Trial 11 marked-circle control](../../Detection_5/jones-trial-11/control-disk.md) uses common membership on a state circle as a test for a disk with just one matching. Here the restriction applies to even one common chord on a disk with many supported matchings. For example, let a disk have a crossing on every actual arc and at least one common chord. Then there are at least four arcs outside the common set. With exactly four such arcs, every common arc separates them two against two and has at most four crossings.

These are upper bounds on how many marked intervals can pass the twist test and how much of the diagram can lie on common chords. To use the interval bound for finiteness one sufficient missing assertion is that, beyond an absolute cutoff, each prime unit has a minimum diagram with a successful upper or lower twist on a pair at cyclic distance greater than $b$. Even the original one-matching coverage assertion of route 2 would suffice. The quadratic count gives no lower bound on successes. The simultaneous disk inequalities can also be vacuous on a disk with no common chord. For instance the two alternating adjacent matchings on $2k$ ends, $k\ge2$, have no chord in common. This illustrates the support issue only, with no claim that arbitrary collections of such supports occur on a minimum unit diagram. I have no deduction from the global monomial closure to either kind of coverage.
