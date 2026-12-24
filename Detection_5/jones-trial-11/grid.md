# The entire grid forced by a scalar disk

Assume the [disk construction](rotation.md) in the hypothetical least-crossing nontrivial unit at cost $C$, using Detection_4 at dcdfcce1e3889396c889ecd871b7abbe9cff4740. Write $m,k,H,s,e$ as there. After any erasures, restrict the eventual binary cube to the $r\ge1$ selected slots of a nontrivial vertex of minimal support. Fix all unselected slots at zero. Let $n_i$ count signed **half twists** in the active slots, starting at the unknot at the origin. Denote the resulting knot by $K(n)$. It always has $V=1$ by the sphere comparison. The following strengthens the single-parameter conclusion.

### An exact dichotomy

$$
K(n)=U\quad\Longleftrightarrow\quad \prod_i n_i=0.
$$

Every coordinate hyperplane has an all-unknot binary cube, so extends to unknots at all integers by the two-fillings argument. Starting at the chosen vertex, replace any one coordinate by any nonzero integer. If the result were an unknot, zero and that value would give two unknot fillings in the slice, making every entry of the slice an unknot, contrary to the starting point. Proceed one coordinate at a time.

Let $s=s(H)$ refer to the original cut. The charged crossings at the chosen vertex imply
$$
 \max\{\lceil e/2\rceil,\ e-\max(0,s-1)\}\le r\le k-1.
$$
Indeed at most $\min(r,\max(0,s-1))$ active slots cost two, the rest one. Erasure does not increase the number of nonconsecutive pairs.

### Growth of prime types

On the even grid use the crossing disks of the chosen slots. Each intersects the knot with opposite local signs, because the corresponding two ends are joined in $T$. The disks are disjoint and there is a common diagram-genus bound $b$. Expose the slots once and for all with an inverse pair at zero. In each box at a nonzero index the antiparallel Seifert smoothing has two turnbacks and internal circles numbering one less than the number of crossings in the box. Increasing any such count in magnitude by two thus adds two crossings and two circles. Signs do not affect this smoothing. The crossing budget is at most a fixed constant plus $\sum|n_i|$.

In the reduction of [§2](../../Detection_4/02-filling.tex), the full independent grid has no constant coordinate. A split deletion or a merger would preserve the knot type while setting a coordinate to zero, impossible at an all-nonzero even tuple. Thus the marked link is already reduced. Further, deleting any rim gives a split unlink. Indeed on that hyperplane the whole reduced family must empty since every knot is trivial. Reverse the mergers and split deletions exactly as in the [disk review](disk-review.md). Deleting the knot leaves the unlink by the disjoint disks. Thus the marked link is Brunnian in the sense that every proper sublink is an unlink, while the link is nontrivial.

By Theorem 2.1 all sufficiently long tuples have bounded multiplicity and a common prime or composite status. Fix all but one counts even, nonzero and long. On the remaining axis the origin in this coordinate gives $U$ and every nonzero value gives a nontrivial knot. The crossing circle is nonnugatory. In [Proposition 3.1](../../Detection_4/02b-primefamilies.tex) the fixed summand divides $U$, so the long one-coordinate fillings are prime. Choosing one sufficiently long value now gives a prime among the long simultaneous tuples. They are consequently all prime. Counting in a box of sidelength proportional to $N$ away from the coordinate hyperplanes yields
$$
 P(N,b)=\Omega(N^r)
$$
for the count of nontrivial prime unit types in the paper. This statement needs no uniform threshold as the starting diagram varies.

### The Alexander polynomial for at least three active slots

For $r\ge3$ every knot with at least three even coordinates has Alexander polynomial one. First use $n_i=2x_i$ on the all-even grid. A Seifert surface exposing a band at each twist has matrix $S+\sum_i \epsilon_i x_i p_i p_i^T$ by [§2.5](../../Detection_4/02a-directions.tex). At zero it presents an unknot. Set $A(t)=tS-S^T$, invertible over $\mathbb Q(t)$, and $B_{ij}(t)=p_i^T A(t)^{-1}p_j$. In the symmetrically normalized determinant, the common powers of $t$ cancel, giving the Alexander polynomial
$$
 \det\left(I+(t-1)\operatorname{diag}(\epsilon_i x_i)B(t)\right).
$$
It equals one on every coordinate hyperplane. All nonempty proper principal minors of $B$ vanish by coefficient comparison. Thus the diagonal is zero and, when $r\ge3$, $B_{ij}B_{ji}=0$. Since $A(t^{-1})=-t^{-1}A(t)^T$, the factors obey $B_{ji}(t)=-t^{-1}B_{ij}(t^{-1})$. Consequently $B=0$.

To transfer to other parities, fix a single coordinate and the remaining counts. The Alexander polynomial is affine in that coordinate on **each** parity separately. The even values alone do not generally determine the odd values. With all other counts fixed, the twists are on antiparallel strands and one half turn may reverse the orientation of a portion of the knot. The even-grid proof above also works if, after fixing some coordinates at arbitrary odd counts, at least three free coordinates remain even, since every free coordinate hyperplane is still unknotted. It proves $\Delta=1$ for every tuple having **at least three even coordinates**. No assertion is made on the remaining parities.
