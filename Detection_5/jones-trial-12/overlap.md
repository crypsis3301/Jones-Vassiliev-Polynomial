# A connected region where every cheaper replacement loses Jones unity

The target at revision `dcdfcce1e3889396c889ecd871b7abbe9cff4740` is to prove or disprove that every classical knot in the three-sphere with normalized Jones polynomial one is an unknot. The following obstruction applies to [simultaneous face ideals](../jones-trial-11/global.md). The detection question and the [strict doubling estimate](../jones-trial-11/doubling.md) remain open.

**Proposition.** For each $m=4r$, $r\ge1$, there is an unknot diagram with at most $4m+196$ crossings, with no immediate Reidemeister I or II reduction or III move, containing a disk $X$ of $m$ crossings with the following properties.

* Of the $m-1$ interior faces, $m-2$ form a connected set under adjacency across edges. All lengths are two, three or four.
* Replacing the contents of $X$ by **any** diagram on the same ends with fewer than $m$ crossings cannot give a knot with Jones polynomial one. This includes arbitrary changes of the pairing.
* The same exclusion holds in every subdisk and for every simultaneous replacement supported in $X$ that lowers its total crossing count.

Thus the full integral identities for all these faces, and indeed for all disk unions contained in the region, can hold simultaneously with no cheaper unit generator in any of them. This excludes a local implication even for patches occupying an asymptotic fraction of one quarter of the faces. The diagrams have a global simplification. They do not settle any inference using actual crossing minimality, or requiring some successful cut somewhere in the whole diagram.

## A tangle with a maximal span closure

Use horizontal and vertical planar matchings $P,Q$ of a square, the bracket with one circle worth one, and $\delta=-A^2-A^{-2}$. Thus $\langle Q,P\rangle=1$ and $\langle Q,Q\rangle=\delta$. Let $C$ twist the right two leads with
$$
 CP=AP+A^{-1}Q,\qquad CQ=-A^{-3}Q.
$$
Let $D$ be its quarter-turn conjugate acting on the top two leads, so it exchanges the roles of $P,Q$ in this formula. Set
$$
 W=(D^{-2}C^2)^r,\qquad X=WP,\qquad m=4r .
$$
Write $X=a_rP+b_rQ$. Direct multiplication gives
$$
 \binom{a_r}{b_r}=
 \begin{pmatrix}
 A^8+2-A^4-A^{-4} & A^{-6}-A^{-2}\\
 A^{-2}-A^{-6} & A^{-8}
 \end{pmatrix}
 \binom{a_{r-1}}{b_{r-1}},\qquad (a_0,b_0)=(1,0).
$$
For $r\ge1$ the least and greatest exponents are respectively
$$
 a_r:\ (4-8r,8r),\qquad b_r:\ (2-8r,8r-10).
$$
The first column gives the base case. Thereafter the upper extreme in each row comes strictly from the first summand and the lower from the second. Consequently $a_r+\delta b_r$ has extremes $-8r,8r$, hence span $4m$. The closure by $Q$ is a knot because each double twist fixes the endpoint permutation of $P$.

## An exterior enforcing minimality relative to this disk

Outside $X$ perform $W^{-1}$, then $D^L$ with $L=2m+4$, then cap by $Q$. This is an unknot. The inverse word cancels and $D^LP$ is a curled $P$.

Suppose instead a tangle $Y$ of fewer than $m$ crossings gives a unit knot with this same exterior. Write $Z=W^{-1}Y=aP+bQ$. There are no closed components in $Z$ since the final drawing is a knot. Its crossing count is $h\le 2m-1$. Let $u,v$ count internal circles of its all-$A$ and all-$B$ smoothings. A change of one smoothing adds at most one closed component. Consequently $a,b$ are both supported in $[-h-2v,h+2u]$.

This common interval has width at most $4h$. Indeed choose a planar cap $P$ or $Q$ differing from the actual pairing of $Z$, so the resulting diagram is a knot. Its extreme smoothing circle counts $s_A,s_B$ satisfy $s_A\ge u+1$, $s_B\ge v+1$. The connected surface formed by the $h$ crossing saddles between these states and capped by $s_A+s_B$ disks has Euler characteristic at most two, giving $s_A+s_B\le h+2$. Hence $u+v\le h$. The same argument for a closed knot diagram gives the familiar bracket span bound $2h+2(s_A+s_B-2)\le4h$.

The eigenvectors of $D$ are $P$ with eigenvalue $\lambda=-A^{-3}$ and $Q-P/\delta$ with eigenvalue $A$. Thus
$$
 \delta\langle Q,D^L Z\rangle
 =\lambda^L(\delta a+b)+A^L(\delta^2-1)b.
$$
The first term cannot vanish. Its parenthesis is the bracket of the $P$ closure, nonzero at $A=1$ since crossing changes there preserve the bracket and the unlink, up to curls, evaluates to a signed power of two. Before their respective shifts both summands lie in the common interval enlarged by four at each end. The new width is at most $4h+8\le 8m+4$. The shifts are $4L$ apart, so the gap between the two support intervals is at least $4L-8m-4=12$. The left side has span four for a unit knot. Hence $b=0$, and $a$ is a signed monomial by writhe normalization. Applying $W$ gives $Y=aX$ in the relative skein module.

It follows that $\langle Q,Y\rangle$ has span $4m$ and absolute value one at $A=1$. The latter forces this closure to be a knot as well. Its span contradicts the closed diagram bound above since $Y$ has fewer than $m$ crossings. Any replacement supported inside $X$ with strict total saving would itself produce such a $Y$.

## Geometry and removal of immediate moves

Draw each successive twist block in a fresh collar, with the other leads continuing unchanged. In $X$ the $2r$ blocks each have two crossings. Each contributes a bigon. The initial horizontal top arc of $P$ gives a triangle through both crossings of block one and the first crossing of block two. For each $i=3,\ldots,2r$ there is a quadrilateral through the last crossing of block $i-2$, both crossings of block $i-1$ and the first crossing of block $i$. Indeed the top right lead runs from each block to the next, while the other active lead skips one block. These regions exhaust the $m-1$ interior faces of the connected four-ended drawing. The triangle touches the first bigon and the first quadrilateral, when present. Successive quadrilaterals share an edge and each meets the middle block's bigon. The last bigon needs a separate observation.

The last bigon in this drawing abuts the boundary regions on both sides. The connected interior patch therefore has $m-2$ faces, with the last bigon attached at a vertex.

The layer $W^{-1}$ followed by $D^L$ consists of alternating right and top blocks of opposite hands, starting with the top and ending there. Its last block has length $L$. In either layer each edge between crossings alternates height. Within a block this is the usual twist. At the shared top right lead the first crossing has the same height type in successive blocks because the side and the hand both change. The exiting end has the opposite type. On the other lead the next active block is two steps later with the same side and hand. For $X$ the initial top arc connects opposite heights since its ends enter different positions in the first two blocks. Neither layer has an edge from a crossing to itself. Thus no small face contained wholly in either layer supports an immediate move.

To protect the interfaces, insert a copy of the [certified 32-crossing unknot](../jones-trial-11/control-disk.md) on each of the four leads just outside $X$ and on each of the two final caps. Use diagram connected sum at an edge of the auxiliary diagram whose incident faces both have length at least four. When an edge is cut for this insertion each incident face merges with a face of the inserted diagram and their lengths add. The inserted diagram itself has no immediate move. Thus every face meeting one of the modified connections is too long for a move, and all unchanged faces remain free of moves. Insertions do not affect the knot type for any single-component replacement, and do not join components of a link. The exclusion above persists. The crossing cost is $m+m+L+6\cdot32=4m+196$.

Run `python3 -IB jones-trial-12/overlap_check.py` from the Detection_5 directory to replay the auxiliary isotopy, verify the edge and move conditions, and check the first 40 recurrences from the individual crossing operators. The degree and replacement arguments are symbolic. No unknotting-number premise is used.
