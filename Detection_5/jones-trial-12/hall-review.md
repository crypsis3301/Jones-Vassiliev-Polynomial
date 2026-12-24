# Independent review of the matching theorem

I checked [the proof](hall.md) and its use in [the plan](planner.md) against the target at Jones-Vassiliev-Polynomial revision dcdfcce1. The target is that every classical knot in the three-sphere with normalized ordinary Jones polynomial one bounds a disk. I found no gap in the matching theorem. The parity bound remains open. I used the usual reduced cube and the stated Khovanov detection input, with no new external verification of the latter.

## Checking connectivity

Use $1,X$ of respective degrees $1,-1$. At a fixed unreduced resolution with $k$ circles the number of $1$ labels determines the quantum degree. Contract the circles individually in the projection with crossing traces restored. The resulting graph is connected for a knot. Its nonloop edges allow any permutation of the labels by transpositions. A transposition of unlike labels has a two-edge path through a common $X$ output of multiplication, or a common $1$ input of comultiplication. Those paths may leave the chosen resolution, which is allowed. This proves connectivity of that resolution's contribution in the whole row.

Along an increasing bit the interval of available degrees has exactly one endpoint rise by two, with parity fixed. At a feasible intermediate word with both increasing and decreasing bits pending, either the degree strictly exceeds the lower endpoint and every increase works, or it equals the lower endpoint and every decrease works since the upper endpoint is at least two higher. When all remaining bits point the same way, monotonicity and feasibility of the target justify the rest. Consecutive feasible words have an edge at that degree. A split always works. A merge excludes precisely the bottom input degree from the intersection, so the input can place a $1$ on a merging circle. Thus the entire row is connected. This includes the crossingless case.

In the marked curl's isolated half the fixed $X$ contributes just a shift to the unreduced cube. In the joined half the marked circle has label $X$. For any such state the edge to the isolated half exists by $m(X,1)=X$ or $\Delta(X)=X\otimes X$, including at extreme degrees. This step proves connectivity for that placement of the basepoint. It need not prove the assertion for the arbitrary based presentations in the original universal formulation of `hall`. One chosen presentation per knot is sufficient in the detection argument.

## Checking the product and rank arguments

On each connected nonsingleton factor $P_i(t)$ preserves constants and averages. At any fixed $\epsilon>0$ its entries are strictly positive by the nonnegative shifted matrix series and connectedness, so $\|P_i(\epsilon)\chi_i\|_\infty<1$. The same bound persists by contraction. The finite list gives a common $u<1$ also bounding all absolute means. The spectral gap gives $\|P_i(t)\chi_i-\eta_i\|_\infty\le A e^{-\gamma t}$ uniformly. Reversing any color changes neither estimate.

The product heat kernel factors since the coordinate Laplacians commute. Integrating its action on the centered coloring therefore solves $Lf=\chi-\eta$. Choose $M>0$ larger than every absolute initial derivative bound on a common small interval and take $0<M\epsilon<1$. For $\ell$ factors the pointwise lower bound for $\chi f$ is
$$
\frac{1-(1-M\epsilon)^{\ell+1}}{M(\ell+1)}
-\epsilon u^\ell
-\frac{\ell A e^{-\gamma\epsilon}u^{\ell-1}}{\gamma}.
$$
The last term follows by replacing one heat value at a time with its mean. This is positive eventually, uniformly over every word and vertex. Thus each positive endpoint has larger potential than its negative neighbors. With $\eta\ge0$ the incident edge weights after division by $1+\eta$ sum to one on the negative side and to $(1-\eta)/(1+\eta)\le1$ on the positive side. Summing on a negative subset proves Hall's condition, including when the two sides tie.

One tensor differential term can contribute to any specified nonzero entry, since the changed coordinate identifies it. Hence the graphs are Cartesian products and parity imbalances multiply. Connectivity identifies the one-copy sum of absolute imbalances with $J$, giving the stated lower bound. The count of words with fewer than the threshold number of nonsingleton letters correctly bounds the excess. The matching rank inequality uses only $d^2=0$. The span of an independent set of column coordinates misses $\ker d$, so deleting the corresponding rows preserves rank. An invertible minor on the remaining rows provides disjoint matched pairs. Künneth over the field then gives $a_n+2b_n=h^n$. A unit with $h>1$ necessarily has $2b_n/h^n\to1$. Conversely $h=1$ forces $a_n=1$ and $b_n=0$ in every power.

## A choice of curls giving exact eventual equality

Choose a marked curl whose increasing bit merges the isolated marked circle into the rest. Every isolated-half state with a $1$ on the adjoining circle has a merge edge. A mixed labeling has a swap path, so cannot be isolated. An all-$X$ state with any original bit equal to one has an incoming edge because both $m(1,X)=X$ and $\Delta(X)=X\otimes X$ are available on the unreduced part. Consequently the **only possible singleton** is the all-$X$, all-zero state of the original diagram in the isolated half. It is a singleton exactly when every original crossing merges distinct circles from that resolution. This is all-zero adequacy. A split at a single crossing already excludes it. For the other marked curl, reverse all bits and interchange labels on the unreduced part. The marked split reaches all-$X$ on the adjoining circle and the only possible singleton is the all-$1$, all-one state, exactly for all-one adequacy.

Thus one preparatory curl splitting at the all-zero resolution suffices before the marked merge curl. Its mirror works before a marked split curl. Adding both preparatory curls also works for either final choice. For every classical knot on these presentations the product lemma gives **$a_n=J^n$ for all sufficiently large $n$**.

## Removing the multiplicative polynomial for a single marked curl

Even for the original one-curl prescription, $a_n/J^n\to1$ and $a_n\le C_D J^n$ for every $n$. Indeed, there is at most one singleton. With exactly one, delete it to get a graph $G'$ and let $c_j$ count minimum unmatched vertices of its $j$th Cartesian power, with $c_0=1$. Sorting words by positions occupied by $G'$ gives
$$
a_n-J^n=\sum_{1\le j<\ell_0,\ j\le n}\binom nj\bigl(c_j-(J-1)^j\bigr),
$$
where $\ell_0$ is the matching threshold for the nonsingleton components. If $G'$ is empty the excess vanishes directly. This additive polynomial is negligible when $J>1$. It remains to check the singleton case with $J=1$.

By mirroring take the original diagram all-zero adequate. Write $k$ for its all-zero circle count, $e$ for the number of distinct pairs joined by crossings, $n_\pm$ for crossing counts by sign, and $k(S)$ for the circle count at the subset $S$ of one-bits. In standard conventions the reduced Euler polynomial is
$$
\sum_S(-1)^{|S|-n_-}q^{|S|+n_+-2n_-}(q+q^{-1})^{k(S)-1}.
$$
The bottom degree for $S$ exceeds $j_0=n_+-2n_-+1-k$ by twice the number of merges along an increasing path to $S$. Only the empty subset has zero merges. The subsets with one merge are precisely the nonempty selections supported on one pair. Two distinct pairs can be taken first and give two merges. For a single pair, remove the two disks on the sides of the circles away from one another. The traces between them are disjoint spanning arcs of the remaining annulus. Cutting along the first joins the two boundary circles into one. Each subsequent cut splits a disk, so each further bit is a split. Other circles are untouched by these surgeries.

Up to the common sign the coefficient at $j_0+2$ is therefore $k-1-e$, since the nonempty subsets on each pair contribute $-1$ in total. For $J=1$ the polynomial is a monomial, hence $e=k-1$. Its degree is zero by the knot normalization and vanishing first derivative at one. The derivative identity also follows by differentiating the Jones skein relation at one using the value $-2$ on two-component links there, so crossing changes preserve the derivative.

The connected graph with repeated edges collapsed is now a tree. Give the circles bipartition signs and multiply each by $(-1)^{\text{nesting depth}}$ in the plane. Use these resulting signs for counterclockwise or clockwise orientation. Adjacent nonnested circles have equal depth and opposite orientations. Nested neighbors differ by one depth and have equal orientations. In each case their adjacent arcs run parallel across the crossing site, so restoring crossings gives an orientation having the all-zero state as Seifert smoothing. All crossings are positive in this convention. Since the diagram is a knot, the only other orientation is its reversal, preserving the signs. Now $0=j_0=n_++1-k$. The connected Seifert surface has Euler characteristic $k-n_+=1$ and is a disk. The knot is trivial, whence $h=1$ and $a_n=1$ for every $n$ in this singleton case.

In particular **every Jones unit has $a_n=1$ eventually even with only the specified marked curl**. The proof supplies no parity estimate for the remaining case without singletons. A matching covering all but one vertex can still fail to give a maximal invertible minor, as the all-ones block in the plan demonstrates.
