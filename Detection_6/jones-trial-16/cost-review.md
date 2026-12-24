# Independent review of the crossing bound

I checked [cost.md](cost.md) at SHA-256 `1c8f91de30437fbcf15aa5dd21b1a11ab4f245ddda426b486b2336f6ace4327c` against Jones revision [ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76c90e6d98f90120aca6980a79e43abd7a) and [trial 15](../jones-visibility.tex) at SHA-256 `475f6143f9f11c9ecacc3c7307164a69b9dc07090e100211beac048d1a9bfb1e`. I read the proposed argument before reconstructing its critical steps.

**Verdict.** The two convergence claims and the modified visibility estimate pass review. For oriented classical knot types in $S^3$, counting distinct mirrors separately, I obtain

```math
\sum_K x^{c(K)}\le \exp(x/(1-x))
```

at $x=1000/10101$ for all types and at $x=10/101$ with the sum restricted to $V_K=1$. In particular the number of nontrivial oriented prime units with $c(K)\le N$ is $o(10.1^N)$. The shell criterion for Jones unknot detection remains open.

## Tangle descriptions

Removing a crossing from a diagrammatically prime minimal knot diagram leaves a connected projection. Each component would otherwise have two ends, as an internal component would already be a separate link component. Disjoint pairs in the disk cannot interlace, so disconnectedness gives a separating loop through the removed crossing, making it nugatory. Any interior circle meeting the remainder twice encloses no crossings, since the deleted crossing lies on the other side.

The projection can be decorated alternately by the checkerboard rule before deleting the crossing. Use [Sundberg and Thistlethwaite, §§2–3, pp. 335–341](https://msp.org/pjm/1998/182-2/pjm-v182-n2-p06-p.pdf#page=7) at the diagram level. Their hierarchy on pp. 337–338 precedes passage to equivalence under flypes. Their equation (3) counts templates for marked boundary ends. Fix local coordinates and an ordering of the slots once per template. The child class allows every placement in these coordinates, including rotated projections with remapped crossing choices. Thus no extra rotation factor is required. Restore arbitrary crossing data before collecting twists. The alternating flyping classification is unnecessary here.

At a sum, collect singleton crossings before recursively describing the remaining children. This accounts for flips even of asymmetric children. The isotopy preceding Lemma 2 of [Kauffman and Lambropoulou](https://arxiv.org/pdf/math/0311499#page=11) preserves the moved crossing sign. Opposite signs would cancel. For a designated rational child the flip preserves its type by that lemma. By Theorem 1 there, the opposite-sign pair with one free twist can be replaced relative to the ends at cost $L(q-p,q)=L(p,q)$ instead of $1+L(p,q)$. The Euclidean subtraction count is symmetric, and same-sign integer addition raises it by exactly the number of twists. This proves the cost induction, including the pure twists. Conversely Euclidean division produces every proper fraction in the designated class by reversing these steps. The continued fraction description only needs one representative of each such tangle.

## Exclusions and arithmetic

* An even denominator gives two side caps. Two such children leave a nonempty union of closed curves between them, even when adjacent. In the proper-fraction tree, each parent with one even entry gives one child in each odd-denominator class. An odd-odd parent gives two even-denominator children. Hence $E=x^2+xO$ and $O=R-E$. I also enumerated these parities through cost 16.
* The rooted tetrahedron has octahedral medial graph. Removing the distinguished vertex gives the equatorial cycle with a center. In cyclic order at an equatorial vertex the ports are exterior, next, center, previous. Pairing opposite ports therefore joins previous to next. Tracing the four such joins returns to the starting edge without touching a central or exterior port, for all three possible central pairings. The weight of an opposite pairing among the specified choices is $2x+4(O/2)=D$. Independent choices thus remove exactly $D^4W$ from the unique five-slot term. Expanding (3) gives $Q(w)=w^5+4w^7+6w^8+24w^9+\cdots$ and $Q(1/4)=1/540$.
* For $\pm1/3$, cubing the vertical twist matrix $I+M$ with $M^2=0$ gives $I$ over $\mathbb F_3$. Adding a horizontal half-twist on a constant pair leaves it constant, giving the same interpolation for $\pm2/3$. That auxiliary drawing may use four crossings. Its use for coloring is valid by relative isotopy, while its counted cost is three. With two such children the middle and exterior can be assigned different constants. [Przytycki, Theorem 1.13(a)](https://matwbn.icm.edu.pl/ksiazki/bcp/bcp42/bcp42120.pdf#page=7) rules this out for units. Hence $T=2x^3$ per allowed sign, disjoint from $E$.

For an independent arithmetic check I used $h_j=(1-a_j)^{-1}$ and counted all sequences by placing zero, one or two exceptional letters among ordinary runs. Subtracting lengths zero and one gives

```math
S_j=h_j+(b_j+d_j)h_j^2+2b_jd_jh_j^3-1-a_j-b_j-d_j .
```

With one child and a nonempty twist only $B$ remains after accounting for designated rationals. Without a twist at least two children are required. I evaluated the resulting gap $\Delta=X_*-S_2-2x(B+S_1)/(1-x)$ with exact rational arithmetic using $E=(x^2+xR)/(1+x)$. Rounded results follow.

| Class | $P_*$ | $X_*$ | $a_2$ | $\Delta$ |
|---|---:|---:|---:|---:|
| All | 0.001432273078 | 0.000842313035 | 0.006678054526 | $2.9606421290\cdot10^{-6}$ |
| Units | 0.001432099083 | 0.000827160335 | 0.002781743715 | $8.9539934412\cdot10^{-6}$ |

Both exact comparisons in the note hold. The polyhedral recursion is nondecreasing because $W^5-D^4W=W(W-D)(W+D)(W^2+D^2)$ and $W-D$ has nonnegative coefficients. The rest of $Q$ counts templates. At the endpoint the sum equals the limiting closed formula by monotone convergence. Iteration from zero includes every finite hierarchy and is bounded by the displayed pair. This proves convergence without assuming uniqueness of the solution.

## Transfer and scope

Each marked description yields at most two crossing closures and two knot orientations. Splitting at diagrammatic connected sums preserves the sum of costs and every piece must independently be minimal. If the total is a unit, each piece has zero Jones span and both normalizations at 1 force its monomial to be 1. The multiset bound therefore works for both populations, without assuming crossing number additivity. Indeed $\sum_{\mathcal A}x^{c(K)}\le4xW\le x$ and $-\log(1-z)\le z/(1-x)$ for $0\le z\le x$. For the little-oh estimate apply dominated convergence to $x^N\mathbf1_{c(K)\le N}\le x^{c(K)}$.

For the modified trial 15 statistic take $n=\lceil\lambda N^5\rceil$, $\lambda>4\log(10.101)$. The all-A state graph is connected, so switching a spanning tree merges its circles to one. The remaining switches give $s_A+s_B\le c+2$. The marked circle has a fixed reduced label. After an overall shift the two row bounds in quantum grading are $1-s_A$ and $c+s_B-1$, giving half-quantum span at most $c$. In trial 15, lines 320–351, $J=N$ is therefore valid and $n\ge256N^4$ eventually. Multiplication by $\ell$ bounds the two error terms by $N^3/n+2\sqrt3 N^2/\sqrt n$. Since $k\ell\le 2N^2$, this yields $y\ge(\lambda/4-O_\lambda(N^{-1/2}))N$ uniformly on nonunits. The number of unoriented types is bounded by the oriented count. Using $y\le n$, the nonunits and the unknot cost $O(e^{-c_0N})$ for some $c_0>0$. In trial 15, lines 138–218, the one-prime estimates are uniform in $n$ and every fixed finite list still has $\sqrt{nN}\rho^n\to0$ for $0<\rho<1$. The unit asymptotics thus carry over.

Three scope clarifications are useful.

1. The sharper [two-cutoff theorem](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/ab17fb76c90e6d98f90120aca6980a79e43abd7a/Detection_4/jones-unit-counts.tex#L118-L124) uses $N\ge2^{15g}$. The same source at lines 1001–1006 gives an unrestricted corollary with a higher exponential cost in $g^2$. [Stoimenow, Theorem 1 and proof](https://stoimenov.net/stoimeno/homepage/papers/nlpol.pdf) concerns unoriented prime links and gives the stated numerical comparison for knots, since at most two orientations are involved.
2. In §6 read “a single basic polyhedral template” as one polyhedral node **ranging over all templates with more than five slots**. For one fixed template of size $s$, $(2x/(1-2x))^s$ has radius $1/2$. For the displayed sum over templates, the inner argument has modulus below $1/4$ on $|x|<1/10$ and crosses $1/4$ with nonzero derivative at $1/10$. The $3/2$ branch persists there, proving radius $1/10$ for the stated subseries of descriptions.
3. The floor applies only to majorants retaining those independent assignments. The new upper bounds are consistent with a prime unit and its powers contributing $A_P\log 2$ to the limiting shell. No decay estimate for that contribution follows.
