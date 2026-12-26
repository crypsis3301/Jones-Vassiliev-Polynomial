# Every integer occurs on one prime knot

Start with [Round 29](target.md), [Note 28](../jones-moment-28/README.md) and the [Note 26 diagram data](../../Detection_9/jones-moment-26/census.md). Write $S(D)=\sum_e D_e$ for the sum in Note 28.

**Proposition.** There is a fixed nontrivial prime classical knot of determinant one and curvature zero for which every integer is $S(D)$ on some diagrammatically prime diagram with no decreasing Reidemeister I or II move. Among such diagrams of this knot the proportion of strictly positive $D_e$ can tend to one. So can the proportion of strictly negative $D_e$.

The prime identification uses the published table as in Note 26. All sign, graph and polynomial computations use the explicit diagram alone. The examples are nonminimum. This disproves a negative-sum or nonzero-sum claim based only on the two screens, primeness of knot and projection and absence of these visible reductions. It leaves both the every-minimum and some-minimum versions open, as well as individual nonvanishing somewhere. A minimum-diagram proof must exploit something beyond those local restrictions. There is no new exclusion under the forward comparison of Note 14.

## The disk and braid

Use the third line of [census.tsv](../../Detection_9/jones-moment-26/census.tsv), 18-crossing DT code `fIPHNaDkRmgoqEjClB`, mask 88681. The Jones polynomial, up to inversion, is

$$
 t^7-t^6+t^4-2t^3+t^2-t+1+t^{-1}-t^{-2}+2t^{-3}-t^{-4}+t^{-6}-t^{-7}.
$$

The certificate checks its reduced coefficient list, determinant and curvature by gluing at each cut. The original sum is $-134$.

Number PD half-edges by $4v+i$ for crossing $v$ and cyclic position $i$, starting at zero. On the three edges beginning at half-edges $(26,56,37)$ the opposite ends are $(17,18,53)$. The face walk following an edge then turning forward one position has cycles $(18,57,41,26)$ and $(19,53,38,56)$. Thus an embedded transverse arc can meet just the three indicated edges in order, passing from the first to the middle in one face and then to the third in the other. A small disk about this arc cuts out three parallel strands. Read a braid down them from the designated beginning half-edges. The local ordering here is independent of the knot orientation.

Use signed integers for braid letters, with positive letter $i$ putting the left incoming strand under the right at positions $i,i+1$. The PD convention is specified by `insert` in [adverse.py](adverse.py). Define

$$
 X=(1,-2),\qquad Z=(2,1,2)^2,\qquad B=(1) Z^{-1}(-1)Z.
$$

Here inverse reverses a word and negates each letter. The half twist $(2,1,2)=(1,2,1)$ interchanges the generators by conjugation, so $Z$ is central and $B$ represents the identity. For $r=4$ or $6$ and $a,b\ge1$, insert

$$
 W(r,a,b)=X B^a X^{r-1} B^b X^{-r}.
$$

This braid is the identity relative to its six endpoints. The resulting diagram has $18+4r+14(a+b)$ crossings and represents the same knot.

## Local reductions and primeness of the projection

The original graph stays connected after any two edges are deleted, by the finite graph check in the script. Its cut sizes are even, so every nonempty proper vertex subset has at least four outgoing edges. This persists after insertion. A cut separating old vertices must cross at least four edge-disjoint paths corresponding to original edges, since the braid has identity permutation and the three strand paths use disjoint edges. For a cut with all old vertices on the same side, take the topmost and bottommost vertices on the other side. Two incoming and two outgoing edges cross the cut, also when these vertices coincide. This proves diagrammatic primeness and excludes a monogon.

A removable bigon entirely inside the braid would involve consecutive inverse letters. Indeed two strands joining the same two vertices without intermediate crossings leave only one other strand, so no intervening letter is possible. No such cancellation occurs within or across the displayed words for positive $a,b$. Bigons meeting old vertices are unchanged as the two repetition counts vary. For each $r$ the first two and last two letters already touch all three strands and stay fixed. Thus old-to-new edges, their endpoint orders and their over or under status stay fixed. The finite face check at $a=b=1$ excludes all decreasing II moves, including any entirely on the old vertices. This proves the claimed local restrictions for all $a,b$.

## Why the sum is affine

At a marked crossing outside a copy of $B$, deleting that copy leaves an isotopic exterior relative to the four open ends. The braid identity acts exactly in the bracket up to common monomial normalization, which preserves $D_e$. This also follows by braid relations and adjacent inverse cancellations in the inserted disk away from the marked crossing. Consequently each marked letter of a first block has the same value in every copy, evaluated by retaining that block alone. The argument for the second block is identical. The remaining crossings have fixed values independent of both counts.

For each $r$, the script evaluates every crossing using the packed open bracket of [Note 26](../../Detection_9/jones-moment-26/census.py) and the integer formula of [Note 28](../jones-moment-28/profile.py). It does so for one and two copies at both positions and compares the lists. The following entries are sums on the remaining crossings and on a single block at each position.

| $r$ | Remaining | First block | Second block |
|---|---:|---:|---:|
| 4 | $-6196954$ | $-117268$ | $166698355$ |
| 6 | $10527028109$ | $-117268$ | $2497804777064$ |

For $r=4$ the sum is therefore $-6196954-117268a+166698355b$. The two slopes are coprime. For each target integer an integral solution exists, and increasing $(a,b)$ by sufficiently many multiples of $(166698355,117268)$ makes both positive. For example $(27813332,19566)$ gives zero. Even $(1,1)$ gives $160384133$ on just 62 crossings. For $r=6$ all fourteen first-block entries are strictly negative and all fourteen second-block entries strictly positive. Holding one count fixed and sending the other to infinity proves the two proportion assertions.

Replay from the Detection_10 directory with `python3 -IB jones-moment-29/adverse.py`. The proof uses the two finite block computations and the identity braid argument, without a search over large diagrams. The family keeps the individual old crossing values including $-57$ and $19$, so a zero total here never means that every obstruction vanishes. Global Jones detection remains open.
