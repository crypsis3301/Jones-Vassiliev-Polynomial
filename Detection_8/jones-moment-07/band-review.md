# Independent review of the band construction

I checked [growth.md](growth.md) against [the target](target.md) and the two-box construction in [Detection 4](../../Detection_4/02b-primefamilies.tex) at `1684ecf3224a358500fe43f5c55e726e53ecd396`. I read the candidate argument before reconstructing its inferences. I did not need the gluing formula of round 06 for this review.

**Verdict.** The conditional implication holds. Assume a two-string tangle with horizontal pairing, no circles, no separating disk and bracket a Laurent unit times the horizontal matching $H$. Then there are infinitely many distinct unoriented prime Jones units of a single reduced mod-two Khovanov dimension. Choosing one orientation each proves divergence of the oriented prime sum for every real exponent. The argument below also proves that in this particular construction the band exterior already has no local knots. Thus one can keep both nontrivial components of the split resolution. There remains no implication here from a lone nontrivial Jones unit to the input.

## The knot and the loop

Removing a knotted subarc multiplies the bracket back by the bracket of its knot closure, up to a framing unit. The denominator closure is a knot with monomial Jones polynomial. The value at one and vanishing derivative force the monomial to equal one. Every connected summand is likewise a unit by additivity of Laurent span. Genus decreases on removal, and reinsertion in a small ball off any separating disk preserves such a disk. This gives the required locally unknotted input $T$. If only the absence of a horizontal splitting disk is assumed, [KLMWZ, Theorem 5.3](https://arxiv.org/pdf/2109.14049#page=15) gives eventual distinctness of the denominator twists. A separating disk of any slope would make the locally unknotted tangle rational. All these fillings would then be two-bridge knots of determinant one, hence unknots.

Trace the row $T,T,D(1)$ cyclically. Traversing the top of the two $T$ boxes leads through a column of the full-turn braid to the bottom row, which returns through the other column. Thus there is one component $K$. Replacing the two $T$ boxes by $H$ leaves the two-strand braid with its two ends on each side capped. The turns disappear by curls. This proves $V_K=1$.

Here are details of the incompressibility check, including primeness for later use.

* The external solid torus of the untwisted cyclic row lifts twice since its core links the row evenly, as seen by cutting across a straight two-string gap. Each gap is a disk times an interval with two constant branch points in the disk. Its cover is an annulus times an interval. Both annular attachments are longitudinal on the external solid tori. The circle directions on the two copies can be chosen oppositely to match the fibers. The base has two disks and three connecting strips, with a boundary circle at each box. This is a pair of pants and its oriented circle bundle is trivial.
* At each box the fiber $f$ runs around a column. In the pillowcase the top row and a column lift to slopes at distance one. The two half twists in $D(1)$ move its meridian from $f$ by twice a transverse slope. Writing $d_0,d_1,d_2$ for section boundaries with product one, filling on the third slot imposes $d_0^2 f^q=1$ with $q$ odd after choice of signs. The fiber is central and infinite, witnessed by the homomorphism to $\mathbb Z$ taking $(f,d_0,d_1,d_2)$ to $(2,-q,0,q)$. Modulo $f$ the group is $C_2*\mathbb Z$ and $d_1,d_2$ both have infinite order. Thus each remaining boundary group injects. The filled Seifert manifold is irreducible by [Hatcher, Proposition 1.12](https://pi.math.cornell.edu/~hatcher/3M/3M.pdf#page=19).
* Both $T$ covers are irreducible with incompressible boundary by [Bleiler, Lemma 1.2](https://msp.org/pjm/1982/100-2/pjm-v100-n2-p02-s.pdf#page=3). Gluing along the tori preserves irreducibility and injectivity of the torus groups. The resulting closed cover cannot be $S^3$ and cannot be the branched cover of a composite knot, since branched covers respect connected sum and a nontrivial knot cannot have double cover $S^3$ by [Smith's theorem in Sakuma, Theorem 4.8](https://arxiv.org/pdf/2002.00564#page=29). Thus $K$ is nontrivial and prime.

The small upper-row circle $\lambda$ has two essential lifts on the corresponding torus. A null-homotopy in the complement would lift to the ordinary cover of the complement, then persist in the branched cover, which is impossible. Moreover $\operatorname{lk}(\lambda,K)=0$ since one upper end enters the box and the other exits. This gives a nonidentity element of the knot group with zero abelianization. After substitution by $H$, a separating disk in the box extended over a narrow collar bounds $\lambda$ off the knot.

## The two detours and the group obstruction

Place the two copies in disjoint balls with the exposed outer closing arcs facing the gap. Arrange the reference joining arc $c$ straight there, with the capped braid curls removable away from its attachments. The two detour paths start at separate small intervals on $c$, the one to ball 2 first. Each can be chosen in the gap and its own ball, avoiding all tangle boxes and their short collars up to its terminal interval on $\lambda_i$. The complement of slightly enlarged disjoint boxes in a ball is connected and deleting finitely many arcs leaves it path connected. General position makes these two paths disjoint and embedded off $c$ and both loops except at their designated ends. Thicken the paths to narrow strips. After substitution the two new arc segments cobound disks with the original intervals, each disk consisting of the strip and the collared disk just described. Their interiors miss the remaining core, the other disk and the link. Sliding across them is an isotopy fixing the attachments. An arbitrarily narrow band about the core then lies in the ordinary joining tube, up to its relative twisting. Even allowing half twists, the two spanning disks joined by that band form an embedded disk. All twists therefore give unknots after substitution. Skein linearity works before writhe normalization since the band misses every box. Restoring the four boxes multiplies by a Laurent unit, so the resulting knot polynomial is one for every index.

Use the short truncations at $x_1,x_2$ in the complement and transport the second group by $c$. The link group is $G_1*G_2$. The difference of the modified path $\gamma$ and $c$ is
\[
 w=[\gamma c^{-1}]=g_2g_1,\qquad 1\ne g_i\in G_i,\qquad [g_i]_{\rm ab}=0 .
\]
Indeed the based loop for each replacement uses the *original* prefix of $c$ and the corresponding strip. Relative to $x_2$, the first prefix becomes the reversed final segment of $c$ by cancellation. The gap is simply connected and each strip stays out of the other ball. Each factor is thus a transported copy of $\lambda_i$ or its inverse.

For any splitting sphere take the truncations sufficiently short that the basepoints and their tiny meridians lie on the corresponding sides. Write $U_i$ for the group image of each side at its own basepoint. Its meridian $\mu_i$ normally generates it, by filling the sphere by an empty ball and using meridional generation for knot groups. The intersection $U_i\cap G_i$ is a free factor of $U_i$. Indeed the covering space of two based spaces joined by an interval, corresponding to $U_i$, is a graph of spaces with interval edges. The based vertex group is this intersection and survives as a free factor after choosing a maximal tree. Killing that factor kills the meridian and hence all of $U_i$, so $U_i\le G_i$.

For any path $d$ from $x_1$ to $x_2$ crossing that sphere just once, let $\alpha=[dc^{-1}]$. Van Kampen gives
\[
 G_1*G_2=\langle U_1,\alpha U_2\alpha^{-1}\rangle
       \le \langle G_1,\alpha G_2\alpha^{-1}\rangle .
\]
Consequently $\alpha\in G_1G_2$. To check this, strip an initial $G_1$ and terminal $G_2$ syllable if present. The displayed right-hand subgroup is unchanged. A nonempty remainder begins in $G_2$ and ends in $G_1$, so every nontrivial conjugated $G_2$ factor expands to a reduced word starting and ending in $G_2$ with an internal $G_1$ syllable. Alternating these with nonidentity $G_1$ factors can never produce a nonidentity element of $G_2$.

Taking $d=\gamma$ would violate $\alpha\in G_1G_2$. A horizontal splitting disk for the band exterior completes by the standard cross-section in the band ball to just such a sphere. Hence the exterior is not horizontally split. The horizontal caps themselves still restore the split link.

## A strengthening specific to this construction

Suppose a local knot ball $B$ in the exterior cuts out a nontrivial summand of $K_1$. It is disjoint from the entire band and from $K_2$. Since $K_1$ is prime, replacing that subarc by a trivial one leaves an unknot.

Choose a splitting sphere for the original link disjoint from $B$. To justify the choice, every intersection circle on $\partial B$ has zero linking with $K_1$, as it bounds a disk on the splitting sphere disjoint from the link. Hence it cannot separate the two punctures. Surger on an innermost puncture-free disk of $\partial B$. One resulting sphere separates the link by mod-two intersection with a path joining the components. Iteration removes all intersections, and a sphere inside $B$ cannot separate the components. This argument also works for a trivial cap ball.

Take a path $d$ crossing the sphere once and avoiding $B$, so $\alpha=ab$ with $a\in G_1,b\in G_2$ by the preceding argument. Let $U$ be the image of the link complement outside $B$, based at $x_1$. On the $K_1$ side outside $B$ the group is cyclic generated by $\mu_1$. In fact, filling the splitting sphere with an empty ball does not change this group, and putting back a trivial arc in $B$ also leaves it unchanged, since the punctured boundary annulus includes by a fundamental group isomorphism into the trivial-arc exterior. The resulting complement is that of the unknot. On the other side the original $U_2\le G_2$ is unchanged. Van Kampen now gives
\[
 U=\langle\mu_1,\alpha U_2\alpha^{-1}\rangle
    \le \langle\mu_1,aG_2a^{-1}\rangle .
\]
Both $d$ and $\gamma$ avoid $B$, even if $c$ does not. Therefore $w\alpha^{-1}\in U$ and
\[
 a^{-1}w=(a^{-1}w\alpha^{-1}a)b
   \in \langle a^{-1}\mu_1a,G_2\rangle .
\]
Every $G_1$ syllable here belongs to $\langle a^{-1}\mu_1a\rangle$. The final syllable of $a^{-1}g_2g_1$ is $g_1$, which is nontrivial with zero abelianization. This is impossible for a meridian power. Reverse both paths and interchange labels for $K_2$. Thus **the band exterior is already locally unknotted**. This argument avoids any assumption that the original reference path stays outside a putative local knot ball.

## Skein, distinctness and the rank conclusion

Use $A$ for this exterior. The endpoint matching is horizontal since each original component has just one attachment. In normalized bracket coordinates $xH+yD$, closing by $D$ gives $x+\delta y=1$. The antiparallel twist operator, normalized to act trivially on $H$, has complementary eigenvalue $t^{\pm2}$ for a full twist. Its turnback projection sends $H$ to $H$ and $D$ to $H/\delta$ by the cup-cap relation. Thus the constant term in the twist expansion is $x+y/\delta$. Two distinct unit indices force this to equal one. Subtraction gives $(\delta-\delta^{-1})y=0$ over the rational function field, proving $y=0,x=1$. Undoing fixed writhe normalization gives a signed monomial times $H$.

The horizontal filling is split. [KLMWZ, Theorems 5.6 and 5.7](https://arxiv.org/pdf/2109.14049#page=17) give horizontal slopes only and distinct unoriented knots for all full twists. The filling directions $1/(2m)$ have distance one from horizontal, so the rank is the same sum of lengths for every $m$. Independently, [Wang, Theorem 1.8 and Remark 1.9](https://arxiv.org/pdf/2006.01070#page=7) give this constancy and strict inequality $r>h(K)^2$ for the nontrivial band. No separating disk of any other slope is possible by the rational-tangle test above. The exterior cover therefore satisfies Bleiler's hypotheses. Its knot filling slopes have pairwise distance $2|m-n|$. A composite knot would give a reducible filling, so [Gordon and Luecke's distance theorem](https://doi.org/10.1016/0040-9383(95)00016-X) permits at most one composite index. The rank inequality excludes the unknot throughout. The divergence claim follows from infinitely many terms of the same positive value $r^{-s}$.

## Independent lower bound for the nested construction

The preceding strengthening gives an alternative to the round 06 gluing formula when only an exponential lower bound is needed. For any surrounding tangle $E$ making $H\cup E$ a knot, cap just the upper ends of $A$. By the sphere surgery argument applied to the remaining trivial cap ball, the resulting circle splits from the one remaining string inside the partially capped ball. They have types $K_1$ and $K_2$ respectively. The resolution of the upper twisting site in the full diagram is therefore
\[
 K_1\ \sqcup\ \big(K_2\#(H\cup E)\big)
\]
as a split link, up to orientation choices. Here the remaining string is tied into the lower arc of $H\cup E$, precisely the local connected-sum construction. The twisted knots are band sums of this link. Wang's Theorems 1.7–1.8 and Remark 1.9 give rank independent of the twist index and
\[
 h(A(n)\cup E)\ \ge\ h(K)^2 h(H\cup E).
\]
For a trivial band the equality follows directly from connected sum. Replacing one leaf at a time preserves knot connectivity, so $k$ leaves give a common rank at least $h(K)^{2k}$, with $h(K)>1$ by [Kronheimer and Mrowka](https://arxiv.org/abs/1005.4346) and universal coefficients. This is a weaker numerical base than $r^k$ in [growth-counts.md](growth-counts.md) and suffices for unbounded ranks without that additional gluing theorem. Wang's Theorems 1.3 and 1.6 also give constancy of the stated knot Floer and instanton knot Floer groups across all words at fixed $k$ by varying one twist at a time. I did not assess the separate JSJ recognition and sharper gluing estimate here.
