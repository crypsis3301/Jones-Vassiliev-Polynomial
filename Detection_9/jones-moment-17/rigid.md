# Finite prime support and changes of decomposition

## First pass before archive review

I started with the round 17 target alone, snapshot 9886e08473f894aaa4a4941c458e15037a510631 plus Notes 08–16. The question concerns all oriented knots in the three-sphere. Does ordinary Jones value one force the unknot, and could the number q of exceptional oriented prime types be positive and finite?

A finite nonempty exceptional prime set would allow arbitrary powers of one exceptional prime P under connected sum. I propose to try genus-two mutation on powers, seeking a way to merge visible prime factors while preserving the ordinary Jones polynomial. For example, if mutants of P to the nth connected power were prime for unbounded n and retained an unbounded invariant such as genus or branched-cover homology rank, finite support would fail. More generally, forcing bounded summand count and unbounded genus would suffice by genus additivity. No general claim that such mutants exist is being assumed.

First test the topological obstruction. A decomposing annulus in the exterior intersects a closed genus-two mutation surface in circles. The hyperelliptic involution preserves isotopy classes of simple closed curves. Can all the annuli be reassembled after cutting, with both sides still nontrivial? Can a power retain the same surface data yet lose the summand count? If closed-surface mutation preserves connected-sum decomposition, this version of the proposed global mechanism fails. I will compare against the archive and test applicable results before pursuing a construction.

## What the archive already had

The proposal itself recurs in [Trial 03](../support/S1.md) and [Notes 09](../jones-moment-09/explore.md), [10](../jones-moment-10/explore.md) and [11](../jones-moment-11/explore.md). [Trial 03's mutation calculation](../support/R1B.md) bounded handlebody mutant orbits under finite q by third-color span. Note 11 anticipated the annulus problem. In the supplied archive I found no proof that general closed genus-two mutation respects prime factors individually. I give a candidate proof below. For ordinary Conway mutation, [Stoimenow–Tanaka, Corollary 3.9 and proof](https://arxiv.org/pdf/math/0607794#page=9) already invoke prime-factor correspondence as well known. Their introduction and Remark 3.6 distinguish that operation from general genus-two mutation. I make no priority claim.

## A topological obstruction to this construction

**Claim.** Allow orientation reversal of a knot, elliptic mutation along an embedded torus, and hyperelliptic mutation along an embedded closed genus-two surface, in each case disjoint from the knot. If K goes to L by finitely many such moves, the prime factors of K and L can be put in bijection, matching each prime to a prime obtainable by these same moves on that prime alone. In particular any number of moves on a nontrivial connected power preserves its number of factors.

Here reversal never means mirroring. All manifolds are oriented, all embeddings tame and all gluings understood up to isotopy. Write E(K) for the exterior. The claim is independent of the Jones condition.

### Inputs and the unknot

I use [Dunfield, Garoufalidis, Shumakovitch and Thistlethwaite, Proposition 2.1, Remark 2.2 and §2.6](https://arxiv.org/pdf/math/0607258#page=6) (DGST). These mutations in the ambient sphere give the sphere again. If the genus-two surface compresses in E(K), one can compress once and instead mutate on one or two tori. The ball reattachment in their proof is away from the boundary of E(K). A compressible torus gives a trivial change by the analogous compression to a sphere, and a boundary-parallel torus allows at most reversal of K. Thus the argument keeps the meridian slope. For two disjoint tori one may mutate in succession, retaining the second as an embedded torus regardless of its compressibility after the first operation. This uses neither the false Proposition 2.7 nor its unproved corollary identifying a handlebody reduction.

A solid torus has no incompressible closed surface of genus one or two, by the Loop Theorem and its cyclic fundamental group. Thus these moves preserve the unknot. They are reversible, so also preserve nontriviality.

### Removing one factor in the incompressible case

Let K have n at least two nontrivial prime factors. Let F be the connected incompressible mutation surface, of genus one or two. Cut E(K) by a chain of n−1 disjoint decomposing annuli, obtaining the prime exteriors X_i with the cutting annuli marked in their boundaries. This is the usual meridional annulus description of connected sum, seen by puncturing the summing spheres. Compare [Sakuma, §§2.3–2.4](https://arxiv.org/pdf/2002.00564#page=9). Each X_i has some open meridional subannulus exposed on the outer boundary of E(K). In an interior piece one can arrange this by leaving gaps between the two gluing annuli. Linking number with K makes the cutting annuli incompressible.

Isotope F to minimize the number of intersection circles. They are essential on both surfaces by the innermost disk argument for incompressible surfaces in an irreducible knot exterior. Every cut component of F with boundary has an even number b of boundary circles. Indeed these are meridians, and the oriented boundary sums to zero in the first homology of its X_i, generated by a meridian. Its Euler characteristic is therefore even and nonpositive. Since the sum is 0 or −2, at most one piece X_i contains a component of negative Euler characteristic. If F misses the cutting annuli entirely, avoid the single piece containing F. In every case there is some prime P whose piece X=E(P) meets F only in annuli, possibly none.

Each annulus in X is boundary-parallel. Cap its two meridians by disks in the restored knot tube of P. Primeness implies that the resulting sphere cuts off a trivial arc on at least one side, giving the parallelism. See also [the meridional annulus criterion](https://msp.org/agt/2002/2-1/agt-v2-n1-p14-p.pdf#page=4). Consequently one can take a smaller, peripherally marked copy Y of X in its interior, obtained by removing a collar, that misses F. To see this for nested annuli, cut off a parallelism product for one annulus. The retained piece is homeomorphic to X by pushing the boundary across the product. Any other annulus lies entirely on one side of the chosen annulus, and those retained still have meridional boundary under this identification. Repeat on the retained side, then trim a thin final collar. The nested boundary pushes give a boundary-parallel inner torus T=∂Y with its original marking.

Replacing Y by the exterior of the unknot, with meridian and preferred longitude matched, deletes P from the connected sum. Denote the resulting knot by K₀. In this replacement the solid torus E(U) has **disk boundary the old longitude** of Y. The assertion follows directly by replacing X in the assembly by meridional annuli, with its collar left in place. F persists as an embedded surface in E(K₀), though it might now compress. Since F misses Y, the same replacement after mutation gives precisely the mutant of K₀ along F.

### Why the removed prime still splits off after mutation

Before mutation there is a properly embedded annulus C in E(K) minus the interior of Y joining the marked meridian on T to a meridian on ∂E(K). Use the collar and an exposed meridian of X. The region containing C is irreducible. Indeed a sphere separating Y from the knot tube is impossible since a marked meridian pushed inside Y links K once in absolute value, and any sphere with both on the same side bounds a ball on the other side. C is incompressible by the same linking number and F remains incompressible here. Isotope C so its intersection circles with F are essential in both.

The elliptic or hyperelliptic mapping class fixes every unoriented essential multicurve up to isotopy. For the genus-two case see [DGST's corrected proof of Theorem 3.2](https://arxiv.org/pdf/math/0607258#page=25). Choose a representative preserving the multicurve of C setwise. This is sufficient, even if parallel circles are permuted. Cutting C along these circles gives annuli. Regluing them by the chosen representative produces a properly embedded annulus between the two original boundary circles, possibly with extra closed components that we discard. In fact the joining graph of these annular pieces is a union of cycles and one path, since there are exactly two free ends. A path of annuli glued at boundary circles is an annulus. When there are no cuts just keep C.

In the mutated sphere let L denote the mutated knot and Z the closure of the complement of Y. Cap the surviving annulus at the L end by a meridian disk. This gives a disk D in Z whose boundary is the marked meridian of Y and whose interior meets L once. Cutting Z along D gives a ball. Indeed D is nonseparating since its boundary on the torus has a dual curve meeting it once, and the compressed torus is a sphere in the ambient three-sphere. Thus Z is a solid torus with meridian D and core P up to reversal, because its gluing to the marked exterior Y is ordinary meridional filling.

Cutting at D turns L into a single properly embedded arc in the ball. Closing the arc by a trivial arc gives a knot J. Equivalently the sphere around the cut-open ball exhibits L as J summed with the core of Z, since the remaining arc crosses the thin disk neighborhood just once as a product strand. Replacing Y by E(U) as above leaves the cut-open ball unchanged and makes that core an unknot. Hence J is exactly the mutant of K₀, up to orientation. We have proved

$$
  K=P\mathbin{\#}K_0
  \quad\Longrightarrow\quad
  L=P^{\pm}\mathbin{\#}(K_0^{F})^{\pm}
$$

for at least one prime factor P, with the superscript signs allowing reversal. This argument only follows **one** meridional annulus, so it needs no simultaneous choice of mutation representative for several different markings.

### Completing the proof

First consider just torus mutations. A composite remains composite by the displayed splitting for an incompressible torus and nontriviality of the mutant of K₀. Compressible cases are already covered. Therefore a prime remains prime by reversibility. Induct on n in the displayed splitting to match the prime factors for a single torus move. Composition gives the result for any sequence of torus moves and reversals.

For a genus-two move, the compressible case now follows from the torus result. In the incompressible case the displayed splitting again shows that composites stay composite, so primes stay prime by reversibility. Induction on n again matches every factor for a single genus-two move, allowing F in the smaller exterior to be compressible. Compose the bijections for a sequence. This proves the claim.

### Exact orbit of a power

Conversely a mutation of an individual factor can be performed in the connected sum. Choose a tiny ball meeting that factor in a trivial arc away from the mutation surface, and insert the other summands on the arc. The ball and its oriented tangle persist unchanged in the mutated sphere. Even reversal of the individual factor is available. Use the elliptic involution on the boundary of a tubular neighborhood before inserting the other summands in a tiny ball inside that neighborhood. On the inside this involution extends as complex conjugation on both factors of $S^1\times D^2$, an orientation-preserving map reversing the core. It transports the small ball by an orientation-preserving map with the arc oriented as the new core, so the inserted oriented knot is unchanged. Rechoose a connected-sum presentation after each move.

Let $\mathcal O(P)$ denote the oriented orbit of a prime under these moves, with no mirror operation included. Thus the orbit of $P^{\#m}$ is exactly the set of size-m multisets from $\mathcal O(P)$, by [oriented prime factorization, Sakuma Theorem 2.1](https://arxiv.org/pdf/2002.00564#page=9). In particular for $s=|\mathcal O(P)|<\infty$,

$$
             |\mathcal O(P^{\#m})|=\binom{m+s-1}{s-1}.
$$

Write $P_1,\ldots,P_s$ for the orbit and $x_i$ for multiplicities summing to m. Each output L satisfies

$$
 2m\le c(L)\le\sum_i x_i c(P_i),\qquad
 r(L)=\prod_i r(P_i)^{x_i}
$$

where r is the total reduced mod-two Khovanov rank. The crossing bounds follow by genus additivity, the Seifert algorithm and joining diagrams, as in [Note 04](../../Detection_7/jones-moment-04/cuts.tex#L372). For the rank equality, use a marked arc at each join. On the reduced cube the marked circle is always labeled by X in $\mathbb F_2[X]/X^2$. Merging the two marked circles in the diagram of the sum identifies the two fixed labels with a single fixed label, leaving all free circle labels independent. Each resolution differential acts on its original factor, including at the marked circle since multiplication by X on an incoming label and $\Delta X=X\otimes X$ obey the same rules as before joining. Hence the reduced complex is a tensor product up to grading shift and the field Künneth formula applies. Different multiplicities can have equal rank. The orbit count concerns knot types.

### Consequences and limits

Ordinary Jones is preserved by the corrected [DGST Theorem 3.2](https://arxiv.org/pdf/math/0607258#page=25), and a torus move can also be realized by adding a trivial handle and compressing it as in Proposition 2.1. Thus a single prime unit P can yield no new prime factors via mutations of its arbitrary powers beyond the mutation and reversal orbit of P itself. This also covers Conway mutation by [DGST Lemma 2.5](https://arxiv.org/pdf/math/0607258#page=8). In particular the merger proposed in my first pass cannot occur.

For a **hyperbolic** P even the entire prime orbit is finite, independently of q. [Ruberman's theorem as stated before DGST Theorem 2.4](https://arxiv.org/pdf/math/0607258#page=8) preserves hyperbolicity and the exact volume at each step. [Jørgensen–Thurston, Sakuma Theorem 8.1](https://arxiv.org/pdf/2002.00564#page=51) gives finitely many hyperbolic manifolds of that volume. [Gordon–Luecke, Sakuma Theorem 2.4](https://arxiv.org/pdf/2002.00564#page=11) leaves finitely many oriented knots even allowing both ambient orientations. Consequently starting from any finite list of hyperbolic primes, closing under these moves, connected sum and passage to factors still yields only finitely many prime types. One may include mirrors by putting them in the initial list. This statement about support does not require a Jones assumption.

For that restricted closure the prime count through N eventually stabilizes, and the prime crossing numbers and total reduced mod-two Khovanov ranks have finite maxima when the list is nonempty. No invariance of rank under genus-two mutation is used. There is no bound here on those maxima independent of the starting primes. These conclusions about prime outputs do not bound composite powers.

For the original problem the unsupported step would be to force infinitely many prime outputs from an arbitrary prime unit. This mechanism cannot do so from a hyperbolic one. I have neither shown that all hypothetical units are satellites nor produced an infinite orbit of a satellite. There is no strict object exclusion against the round 17 comparison, no lost attainable crossing or rank value, and no new bound on the global prime count. Both global questions remain open in this investigation. The obstruction above is a candidate result for independent review.
