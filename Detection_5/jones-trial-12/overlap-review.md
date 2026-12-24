# Checking the protected region and shortening its exterior

**Verdict.** The [proposition](overlap.md) holds. The same proof geometry with a shorter exterior below gives $3m+194$ crossings and a connected patch of $m-2$ faces, a limiting fraction of **one third**. This is an obstruction to local simplification in actual unknot drawings. At revision `dcdfcce1e3889396c889ecd871b7abbe9cff4740` the question remains whether every classical knot in $S^3$ with normalized ordinary Jones polynomial one is an unknot. These examples say nothing decisive about a crossing minimum of a hypothetical nontrivial example.

## Independent span check

I read the candidate and its script, then reconstructed the degree and geometric arguments. In the candidate's notation, direct multiplication gives
$$
 C^2=\begin{pmatrix}A^2&0\\1-A^{-4}&A^{-6}\end{pmatrix},
 \qquad D^{-2}=\begin{pmatrix}A^6&1-A^4\\0&A^{-2}\end{pmatrix}.
$$
Their product $B=D^{-2}C^2$ agrees with the displayed recurrence. At the first step the two entries of $BP$ have extrema $(-4,8)$ and $(-6,-2)$. At each subsequent step the second summand in each row gives the unique lowest term and the first gives the unique highest. This yields the proposed formulas. Consequently $\langle Q,WP\rangle$ has lowest exponent $-2m$ from $\delta b_r$ and highest $2m$ from $a_r$. This is span $4m$ in $A$, equivalently span $m$ in $t=A^{-4}$ after normalization. The closure is a knot by endpoint permutations.

For any four-ended $n$-crossing diagram with no closed components, define its width as the difference between the largest and smallest exponents in the **union** of the two coefficient supports. It is at most $4n$. Indeed the common interval in the candidate follows since each smoothing switch can gain at most one internal circle while losing two powers of $A$ from the all-$A$ weight, and likewise at the other end. Closing by a planar pairing different from the actual pairing makes a knot even if the actual pairing is diagonal. The connected saddle surface on that closure gives $s_A+s_B\le n+2$, since its Euler characteristic is $s_A+s_B-n$. Each cap adds at least one state circle, giving the asserted bound. The same closed argument with a single circle worth one bounds knot bracket span by $4n$.

For $Z=W^{-1}Y=aP+bQ$ with $Y$ a putative cheaper unit-producing replacement, the cap identity after dividing by $(-A^{-3})^L$ is
$$
 \delta u=\delta a+b+A^{4L}(\delta^2-1)b,\qquad
 u=(-A^{-3})^{-L}\langle Q,D^L Z\rangle.
$$
Here $L$ is even and $u$ is a signed monomial because writhe normalization gives one. All skein equalities are over Laurent polynomials after clearing the eigenvector denominator. At $A=1$ the absolute bracket of any nonempty $c$-component link is $2^{c-1}$ by crossing changes and curl factors. In particular $\delta a+b$ is nonzero as the $P$-closure bracket. In the candidate with $L=2m+4$, the unshifted supports fit inside a common interval of width $4(2m-1)+8=8m+4$, so the two shifted intervals are separated by at least $12$. Thus $b=0$ since the left side has span four.

## A shorter exterior

Take **$L=m+2$**. The following replaces that separation argument. Both $W=B^r$ and $W^{-1}$ have all entries supported in $[-2m,2m]$. Indeed $B$ has support in $[-8,8]$ and determinant one, so its inverse has the same bound. The only entry of $B$ attaining $8$ is the upper left, and the only entry attaining $-8$ is the lower right. The corresponding extreme powers persist in $W_{11}$ and $W_{22}$ respectively, by the unique constant index paths.

Suppose $b\ne0$ with least and greatest exponents $d,e$. Write $l,H$ for the two endpoints of the joint support of $Y=WZ$. Since $Y$ has at most $m-1$ crossings, $H-l\le4m-4$. A closed component of $Y$ would survive to the final drawing, so the width bound applies.

* If $a$ has any term below $d+2$, the least exponent of $\delta a$ is below $d$. The cap identity forces the exponent of $u$ below $d+2$. The highest term of the shifted product at $e+4L+4$ must therefore cancel with $\delta a$, giving $\max\deg a=e+4L+2$. The first component of $WZ$ reaches $e+4L+2+2m$ uniquely from $W_{11}a$. Conversely $Z=W^{-1}Y$ gives $d\ge l-2m$. Hence $H-l\ge e-d+4L+2>4m-4$.
* Otherwise, including $a=0$, the second component of $WZ$ reaches $d-2m$ uniquely from $W_{22}b$, so $l=d-2m$. Now $H\le d+2m-4$ and $Z=W^{-1}Y$ has no powers above $d+4m-4$. Thus $\delta a+b$ has no powers above $d+4m-2$, whereas the shifted product starts at $d+4L-4=d+4m+4$. Its full span $e-d+8$ survives, impossible for $\delta u$.

In both versions $b=0$ gives $a=u$ and $Y=uWP$ in the relative skein module. The $Q$ closure of $Y$ has absolute bracket one at $A=1$, hence is a knot, but its span $4m$ violates the closed bound. This checks the exclusion even when the replacement changes the pairing. Any simultaneous change confined to the disk and saving at least one crossing gives precisely such a $Y$. This includes transverse subdisks cutting the same edge repeatedly. A changed diagram containing a separate closed component cannot be a knot. Empty regions admit no strict saving. The [integral identities](../jones-trial-11/global.md) apply at each ordinary disk cut. For several disjoint disks one may expand successively in the planar matching bases, picking knot probes by the same triangular argument on each disk after the previous choices. The exclusion requires a strict saving in total, irrespective of the probe sizes separately.

## Faces and interfaces

Write $p_i,q_i$ for the first and second crossings of block $i$ in $X$ and $s=2r$. There are two edges $p_i q_i$ in each block, edges $q_i p_{i+1}$ and $q_i p_{i+2}$ for indices in range, and $p_1p_2$ from the top arc. The bottom arc runs out to the bottom left. In the collar drawing each new block closes the region between the incoming leads, first the triangle $p_1q_1p_2$, then the quadrilaterals $q_{i-2}p_{i-1}q_{i-1}p_i$. With the $s$ bigons this gives $s+1+(s-2)=m-1$ faces, exhausting the cycle rank of the connected disk graph. Adjacent polygons share edges, and they meet bigons $1$ through $s-1$ along the doubled edges. The final bigon meets the last polygon only at $p_s$. For $r=1$ this leaves exactly the triangle and first bigon connected.

The top-right incoming height is constant within each layer because quarter-turn and hand reversal both exchange heights there. Each outgoing height on an active lead is opposite its incoming height. The other lead skips to the next block of the same side and hand. The initial top arc enters opposite positions. Therefore every edge internal to one layer joins opposite heights and there are no self-loops. This excludes all reducing bigons and movable triangles there, also for the shorter final block.

Mark six **disjoint subsegments** before inserting the auxiliary unknots. The bottom-left lead continues to the left cap without a crossing, so two marks can be on the same edge. Perform the sums successively at the marked points. At each step the host is a connected closed even-valent graph, hence has no bridge. The two sides of the cut edge lie in distinct faces. Each affected face gains the length of the corresponding auxiliary face, since replacing two cut edges by two spliced edges preserves their total count. A second sum on a surviving segment only increases those lengths. Every possible move crossing a seam would require a face using such a spliced edge, now of length at least five. The insertions preserve the number of components and can be removed topologically before cancelling $W^{-1}W$ and removing the $D^L$ curls. For alternate replacements they can likewise be removed before using the cap identity.

With the shorter block the full connected diagram has $2m+(m+2)+6\cdot32=3m+194$ crossings and $3m+196$ faces by Euler. The fraction $(m-2)/(3m+196)$ tends to $1/3$. The original $4m+196$ crossings similarly give $(m-2)/(4m+198)\to1/4$.

## Replay

I ran both commands from the Detection_5 directory.

~~~sh
python3 -IB jones-trial-12/overlap_check.py
python3 -IB jones-trial-11/disk32_review.py
~~~

The first verifies the auxiliary diagram and samples 40 recurrences. The second independently replays the moves as described in the [earlier review](../jones-trial-11/disk32-review.md). In its face convention the edge between zero-based visits $0,1$ has incident lengths eight and four. Only geometry and unknot type are used here. The arbitrary-size bound and the shorter exterior follow from the symbolic arguments above.
