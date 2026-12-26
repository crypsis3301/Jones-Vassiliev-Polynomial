# A winding-one prime satellite operator supported in annular degree one

Candidate at 9886e08473f894aaa4a4941c458e15037a510631. A five-strand example and local proof. [Exact checks](fresh.py) use only Python. Use the ordinary normalized bracket with $t=A^{-4}$, loop factor $d=-A^2-A^{-2}$ and positive generator $A I+A^{-1}e_i$.

**Claim.** There is an explicit pattern $P$ of winding one and geometric wrapping three, free of local knots, such that for every oriented knot $K$,
$$
V_{P(K)}(t)=W(t)V_K(t).
$$
Here $P(K)$ uses zero framing. If $K$ is nontrivial the output is a nontrivial prime. The polynomial $W=V_{P(U)}$ has span 32 and $W(-1)=293$. In particular every nontrivial Jones unit yields a nontrivial prime satellite in this one fixed nonunit Jones fiber. The construction alone produces no new units.

## Construction and coefficient calculation

Read words from top to bottom. Write signed integers for braid generators and juxtaposition for concatenation. Set
$$
\begin{aligned}
x&=(-3,2,1,1,2,4,4,4,3,2),\\
y&=(-4,3,2,-1,-1,2,1,1,2,2,1,4,4,4,4,4),\\
u&=xy^{-1},\qquad T=(4,3,2,1,1,2,3,4),\qquad B=uTu^{-1}.
\end{aligned}
$$
The words are motivated by Bigelow's nonfaithfulness example for the Burau representation. No result on its kernel is needed. Give $B$ a top cap joining positions 4 and 5 and a bottom cup joining positions 1 and 2. Close its three remaining strands in their order around the annulus, with no extra crossings. The three return arcs run from bottom $3,4,5$ to top $1,2,3$, respectively. As $B$ is pure, starting down label 1 one visits labels $1,2,4,5,3$ with downward signs $+,-,-,+,+$ in visit order. This is a single knot of winding one. The axis meridian disk $D$ through the return arcs has three intersections. The oriented writhe is $-4$. The unsigned-orientation braid exponent sum is $8$.

For the highest annular coefficient one only needs to compute modulo Temperley–Lieb diagrams with fewer than three through arcs. In this quotient the given cap is a one-cup state on five ends, whose remaining ends go to the three input positions in order. With $A^{\operatorname{sign}(j)}$ divided out of every generator $j$, this state goes to $A^{-4}$ times itself under $B$. Hence closing bottom 1 and 2 kills the entire top coefficient. The unnormalized annular bracket with every contractible circle worth $d$ is therefore $F(A)z$ in the core variable $z$.

For an independent certificate of the geometric wrapping, double all the strands with blackboard framing. Each generator at $i$ becomes the four generators
$(2i,2i-1,2i+1,2i)$ with its original sign. The two cap arcs at the top of this doubled diagram span positions $(7,10)$ and $(8,9)$. Close bottom $(2,3)$ and then $(1,4)$. Modulo diagrams with fewer than six through arcs, the answer divided by $A^{32}$ at $A=2$ modulo $1000003$ is $861674$. In particular $[z^6]$ of this doubled bracket is nonzero. The computational recurrence below verifies both the vanishing and the nonvanishing.

If a meridian disk met $P$ once, a parallel copy could be put right next to it crossing the disk also once, with any prescribed framing twisted away from the disk. Thus the annular bracket of this doubled link could only have powers up to two. Indeed cut on the disk and resolve crossings in that ball. The number of essential circles after reclosing is at most the number of return arcs. This contradicts degree six, proving geometric wrapping three.

For the scalar $F$ take the trace of the three-end action on the two one-cup states. The unnormalized trace on this space sends the identity to 2, $e_1,e_2$ to $d$, and $e_1e_2,e_2e_1$ to 1. These last four are exactly the coefficients of $z$ in their annular closures. The identity coefficient has already vanished. Thus $W=A^{20}$ times the trace computed with the crossing scalars removed, since $(-A^3)^{-(-4)}A^8=A^{20}$. Its coefficients in increasing exponents from $-19$ through $13$ are
```
1 -6 22 -61 138 -269 463 -715 1001 -1277 1485 -1564 1468 -1180
721 -150 -448 983 -1376 1583 -1597 1449 -1194 895 -608 370 -197
88 -29 4 3 -3 1
```
Evaluation of $Fz$ in a zero-framed tubular neighborhood gives the ordinary bracket of $K$ times $F$. The normalized Jones identity follows by the framing correction. Equivalently the two polynomials agree up to a signed monomial and this monomial is fixed by value one and derivative zero at one.

**Recurrence.** Use a list of partner indices with $-1$ for a through arc. For encounter $j$ put $i=|j|$. Add the original state and $A^{-2\operatorname{sign}(j)}$ times the state obtained by joining positions $i,i+1$ and pairing their former partners. If both are through arcs the joined contribution is zero in the quotient. If already paired, keep the state and multiply the joined term by $d$. On a cap act by that joining rule without creating the new pair, then renumber. The ordinary calculation uses integral Laurent dictionaries. Only the doubled check needs one modular evaluation. Run `python3 -IB jones-moment-08/fresh.py`.

## No local knots

Suppose an embedded ball in the solid torus cuts out a nontrivial local knot on $P$. Among such balls take one whose boundary sphere $S$ has as few circles as possible in transverse intersection with the fixed minimal disk $D$. Use general position, including disjointness of $D\cap P$ and $S$.

If circles remain, choose a disk $C$ on $S$ with interior disjoint from $D$ and with at most one puncture. This is possible by taking one of two disjoint innermost disks, counting both sides for a single circle. The subdisk of $D$ it bounds has at most one puncture, since otherwise replacement by $C$ would reduce the number of intersections on a meridian disk. Within this subdisk choose a disk $E$ innermost for intersection with $S$. Then $E$ has at most one puncture and its interior misses $S$.

Surgery on $S$ using parallel copies of $E$ gives two spheres with fewer circles on $D$. If $E$ misses $P$, both endpoints on $S$ occur on the same side of $\partial E$ by parity, and one resulting sphere meets $P$ twice. If $E$ meets $P$ once, each resulting sphere meets $P$ twice. All spheres in the solid torus bound balls. If $E$ lies inside the original ball, the two balls after surgery split the original knotted arc into connected summands when there is a puncture. With zero punctures the original arc persists unchanged in one ball. If $E$ lies outside the original ball, attaching a thickening of $E$ gives a sphere times an interval, whose boundaries are the two surgery spheres. Of their complementary sides one contains the boundary of the solid torus. Consequently the other side of that surgery sphere is a ball containing the original ball, and meets $P$ since $P$ cannot lie wholly inside a ball. It has two punctures and its arc contains the original local knot as a summand. All cases preserve a nontrivial local knot on a sphere with fewer circles, a contradiction.

Thus $S$ is disjoint from $D$ and the ball lies in the cut-open solid torus. But in that ball each individual arc of the capped five-braid is unknotted. There is one monotone strand, one arc with a single maximum and one arc with a single minimum. Ignoring the others the latter arcs have spanning disks obtained by joining the two points at each level by a segment. A knotted local summand is impossible.

For any nontrivial $K$ apply the elementary satellite sphere argument in [Trial 16, §1](../../Detection_6/jones-trial-16/satellite.md). The companion torus is incompressible on the exterior side and on the pattern side. An essential innermost intersection on a decomposing sphere has at most one puncture and is excluded by the wrapping bound. Disjointness would give a local knot. Thus $P(K)$ is prime. Schubert's bridge inequality gives nontriviality.

The given diagram has 60 crossings. Cabling a diagram of $K$ with three strands and correcting its writhe with full three-strand twists costs at most $9c(K)+6c(K)$ more crossings, giving $c(P(K))\le60+15c(K)$. There is no assertion that this diagram is minimal.
