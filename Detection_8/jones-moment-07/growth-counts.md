# Uniform counts after the split-resolution construction

This is the quantitative continuation of [the band construction](growth.md). Start with its locally unknotted tangle $A$, with no separating disk, horizontal matching and skein a signed monomial times $H$. Its closure by horizontal caps is split, and the rank of its denominator closure is $r>1$. The rank means reduced Khovanov dimension over $\mathbb F_2$ throughout.

## A fixed rank for each number of leaves

There are constants $d\in\mathbb N$, $B=4^d$ and integers $r_k$ for every $k\ge2$ such that
\[
         r^k\le r_k\le B^k.
\]
For integer $N\ge dk-2$, put $S=\lfloor(N+2-dk)/2\rfloor$. Then
\[
 \#\{P\text{ prime unit}: h(P)=r_k,\ c(P)\le N\}
       \ \ge\ \frac12\binom{S+k}{k}.
\]
Either unoriented types or oriented types can be counted here. Families constructed for different $k$ are disjoint even when ranks repeat. The constants depend on the input tangle alone.

### Construction and recognition

Specialize the nested construction of [Detection 4](../../Detection_4/02b-primefamilies.tex) to fixed internal and closing twists. Write $Y(n)$ for $n$ full twists on the upper endpoints, and $+$ for horizontal juxtaposition. Form
\[
 X_k=A(n_k),\qquad X_i=(A(n_i)+X_{i+1})(1)\ (k-1\ge i\ge2),
\]
and close the row $A(n_1),X_2,D(1)$ cyclically, with $D(1)$ one full turn of a vertical braid. Take $n_i\ge n_0$ as fixed below. Each $X_i$ has horizontal matching and bracket a signed monomial times $H$. Indeed two juxtaposed copies of $H$ give $H$ and upper twists put curls on it. The closed diagram gives a knot and skein substitution leaves an unknot with curls. Thus all are units.

Here is the topological recognition argument, included to specify the uniformity in $k$.

1. In the double branched cover attach the $k$ copies of $M=\Sigma_2(B^3,A)$ to the chain of $k-1$ Seifert pieces. Each three-slot region before filling is a circle times a pair of pants with column fiber $\alpha$, as explained in [the two-box model](growth.md). The root after braid filling has base annulus with one cone point of order two. These pieces are irreducible with incompressible boundary, as are the $M$ by Bleiler. Gluing along full boundary tori retains irreducibility and the tori remain incompressible. Thus the knot is nontrivial and prime by the connected-sum rule for branched covers and the Smith theorem.
2. In the pillowcase cover the small upper-row loop lifts to the slope $\lambda$ of distance one from $\alpha$. A full twist on top lifts to two parallel Dehn twists, one around either lift, so in consistent charts the parent fiber on a leaf is $\alpha+2n_i\lambda$. Adjacent Seifert pieces along the internal chain meet with fiber distance two. If the outer JSJ piece of $M$ is Seifert, avoid its fiber slope by taking $n_0\ge1$ sufficiently large. There is at most one forbidden index, independent of $k$. The only exceptional Seifert pieces with nonunique fiber slope are ruled out as follows. Incompressibility and JSJ minimality exclude solid tori and product collars. A twisted interval bundle over the Klein bottle would give a closed one-sided surface in the integral homology sphere obtained by filling $M$ along the denominator slope. Such a surface has a loop meeting it once mod two, impossible. The filling is a homology sphere since that knot has determinant one. Thus the chain tori, the leaf attachments and all internal JSJ tori of $M$ are exactly the JSJ tori by [Aschenbrenner, Friedl and Wilton, Theorem 1.7 and Proposition 1.9](https://arxiv.org/pdf/1205.0202#page=10).
3. Every torus separates in the closed integral homology sphere, giving a tree. If $M$ has $v$ JSJ vertices, the total $kv+k-1$ recovers $k$. Edges cutting off exactly $v$ vertices identify the leaves, since a cut within a leaf detaches fewer and an internal cut has more on both sides. Collapse each leaf copy. The only degree-two vertex is the root, so the internal path is ordered and only the last two leaves may be exchanged. This includes $k=2$.
4. A knot isotopy induces orientation-preserving homeomorphisms between identified copies of $M$. Their boundary actions preserve the rational kernel line from $H_1(\partial M)\to H_1(M)$, by the homology-sphere filling and Mayer–Vietoris. A determinant-one integral matrix preserving a rational line is, up to sign, a twist power in an adapted lattice basis. A nonzero power would after squaring extend a nontrivial boundary twist, impossible by [McCullough, Corollary 0.3](https://arxiv.org/pdf/math/0604358#page=2). Hence these actions are $\pm I$. The parent fiber slopes recover every $n_i$ with only the final interchange left open.

### Why the rank forgets the indices

By [KLMWZ, preprint Theorem 5.6](https://arxiv.org/pdf/2109.14049#page=17), all compact reduced Khovanov components of $A$ lie at the horizontal slope, denoted by $\lambda$. Their lengths sum to $r$ by pairing with the denominator arc. A full upper twist fixes $\lambda$, preserves rational and special types and lengths, and changes only irrelevant grading data for the following rank formula. One may equivalently change the marking on the opposite ball by the inverse twist.

Use the knot gluing theorem in [round 06, “What survives an arbitrary gluing”](../../Detection_7/jones-moment-06/unrolling.tex), and denote by $E$ the rest of the knot in the reflected coordinates of a given leaf. If $a_j$ and $e_j$ count special components at $\lambda$ of length at least $j$ on the two sides, that formula reads
\[
 h(A(n_i)\cup E)
     = r\,N_E(\lambda)+2\sum_{j\ge1}a_je_j
     \ \ge\ r\,h(H\cup E).
\]
Indeed $H\cup E$ is still a knot because $A$ has matching $H$. A horizontal rational component of $E$ is therefore excluded by the matching theorem in round 06, and the filling formula gives $h(H\cup E)=N_E(\lambda)$. Equivalently apply the compact gluing formula a second time with the single rational component of $H$. The expression above is independent of $n_i$ with all other indices arbitrary. Change one leaf at a time. All words of given length $k$ have one common rank $r_k$. Iteratively replacing leaves by $H$ preserves knot connectivity, and with all leaves replaced one has the unknot. This proves $r_k\ge r^k$.

The independence alone has another proof avoiding the round 06 gluing formula. Cap only the upper ends of $A$. There is a splitting sphere between the resulting circle and remaining string in this ball. In fact closure by the sole remaining cap gives a split link, and a splitting sphere can be chosen disjoint from this last trivial one-string cap ball. Intersections with its boundary cannot enclose just one puncture by linking number. Surgery on a puncture-free innermost disk and retention of a separating sphere remove all circles as in [the extraction argument](growth.md). A sphere inside the cap ball cannot separate the components. Thus for any complementary $E$, the horizontal resolution at the upper twist is split. It has two components because a full-twist filling is a knot and the ends on the $A$ side already connect. KLMWZ Theorem 5.6 and the transverse arc rank calculation give independence of this twist in all surroundings. The lower bound $r^k$ above uses the additional rank pairing of round 06.

### Crossing and counting estimates

Let $C$ be the crossings in a fixed diagram of $A$ and $d=C+2n_0+2$. The word $n_i=n_0+u_i$, $u_i\ge0$, costs at most
\[
            dk-2+2\sum_i u_i
\]
crossings, including the $k-2$ internal turns and the one root turn. Evaluating at all $u_i=0$ proves $r_k\le4^{dk}$, since a $c$-crossing knot has $2^c$ states, each with at most $c+1$ circles and reduced state dimension at most $2^c$. There are $\binom{S+k}{k}$ ordered tuples of nonnegative $u_i$ summing to at most $S$. Sorting the last pair loses at most a factor of two. This gives the claimed finite inequality.

## Consequences

* For fixed $k$, infinitely many prime units have rank $r_k$. Their count at that rank with $c\le N$ is at least $(1+o(1))N^k/(2^{k+1}k!)$ as $N\to\infty$. The ranks of such infinite sets are unbounded.
* For **every fixed real** $s\ge0$, choose a positive integer $L$ with $L+1>B^s$. Taking $0\le u_i\le L$ and $k=\lfloor(N+2)/(d+2L)\rfloor$ proves
\[
 \sum_{\substack{P\text{ prime unit}\\c(P)\le N}} h(P)^{-s}
     \ \ge\ \tfrac12\big((L+1)B^{-s}\big)^k.
\]
  For all sufficiently large $N$ this is exponential in $N$, from a single rank which itself goes to infinity. The same conclusion for negative $s$ follows from $s=0$. In particular any subexponential bound along an unbounded sequence for even one fixed $s$ would exclude the input tangle.
* For every $a>0$ there is a finite $D_a$ such that for all large $X$, more than $X^a$ prime units have a **common** rank in $[r^{-1}X^{\log_B r},X]$ and crossing number at most $D_a\log X$. Take $k=\lfloor\log_B X\rfloor$ and $L+1>B^a$. This gives a finite count even in the presence of infinite rank fibers.
* For every integer $j\ge1$ the oriented connected sums of $j$ members of one such family have rank $r_k^j$. With $m$ available primes through crossing budget $N$, they give exactly $\binom{m+j-1}{j}$ different sums with crossings at most $jN$, by oriented prime decomposition, rank multiplicativity and crossing subadditivity. It is enough to choose one orientation for each unoriented prime.
* If one seeks a rank series with finite coefficients, choose one arbitrary finite set of $\lceil r_k^k\rceil$ primes at each $k$ in the constructed families. Since $r_k\ge r^k$ each rank then occurs only finitely often and the prime series diverges for every finite real exponent. The same holds with a condition of the form $c\le D\log h$ for any **prescribed** exponent $s$ if $D$ is allowed to depend on $s$. Indeed the bounded alphabet above works with $D=(d+2L)/\log r$. No claim of a single such $D$ working for all $s$ is possible by the exponential diagram count.

These statements concern a conditional subclass. They do not decide whether there is an ordinary nontrivial unit, or rule out an infinite set of unrelated prime units with finite reciprocal sum.
