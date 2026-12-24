# Independent review of the span-three argument

**Verdict.** The conditional theorem and the formal examples in [three.md](three.md) pass. For a nontrivial classical knot in the three-sphere with normalized Jones polynomial one and reduced mod-two Khovanov half-quantum span three, the linear map has positive rank at three or more distinct levels. The total hat knot Floer rank is at least 17 in the even case and 15 in the odd case, with parity defined below. These bounds apply to potential counterexamples of this span. The examples concern formal complexes only.

I used the dcdfcce1 [two-variable conventions and derivative identity](../../Detection_1/JVP_rank_nine.tex) and the span-three differential degrees in [flow.md](../jones-trial-13/flow.md). I assume the marked comparison through reduction modulo $W^2$ with relative level and parity, as in the [two-level statement](../jones-trial-13/levels-review.md). I reconstructed both the two-level case and the isolated-dimension case below. I did not use other Trial 14 reviews or independently establish the comparison.

## Reconstructing the obstruction

Write $d=M-a$. Across four consecutive half-quantum rows, the constant blocks go from first to third and second to fourth. The sole possible positive-power block is linear from first to fourth. Restricting to the kernel of the first constant block and projecting to the cokernel of the second eliminates all constant pairs. There is no return path from a linear output through an inverse pivot to a second linear input. Homology of rank one after localization therefore forces linear rank $(R-1)/2$ on the $R$ surviving generators. The comparison carries its common source and target parities to the Floer side. A linear $V$ arrow cannot be hidden by a linear $U$ arrow since their Alexander outputs differ.

Let $x_d$ be the level ranks. At each level the two parity dimensions are at least $x_d$ each. Exactly one dimension remains, of parity $p$ at level $s$. Within each level the Maslov signs of the two classes are opposite. Consequently $1=\Delta(1)=(-1)^{p+s}$. Symmetry gives $\Delta(-1)-\Delta(1)=-4\sum_{a>0,\ a\ \mathrm{odd}}[t^a]\Delta(t)$, so the determinant condition forces $\Delta(-1)=+1$. If $E,O$ denote the sums of $x_d$ over even and odd levels, respectively, then
$$
1=2(E-O)+(-1)^s,\qquad E-O=p.
$$
Conjugation preserves level and pairs the odd Alexander degrees freely. Thus $x_d+p\mathbf1_{d=s}$ is even at every level, in particular $E$ is even. This gives $R=1+4E-2p$.

Here is a common moment calculation for the two cases. A vertical edge has $\Delta(a,d)=(-k,k-1)$ with $k\ge1$. On two levels $u,v$ of opposite parity give source and target offsets $(0,1)$ at $u$ and $(D,D+1)$ at $v$, with $D=\operatorname{sgn}(v-u)(|v-u|+1)$. The offset increases by $k$ along each such edge, since cross-level jumps have even $k$. This also works for $v<u$.

Select independent columns spanning the image of the vertical differential. Their coordinate span meets its kernel trivially, and therefore misses its image except at zero. Projecting to the remaining coordinates retains full rank. A maximal minor there supplies disjoint nonzero edges covering all but one generator because vertical homology has dimension one. Only these selected edges need preserve $a+L$ for offset $L$. Their signs cancel, so $P(t)=\sum(-1)^M t^{a+L}=t^B$ with positive sign by evaluation at one. In computing $P''(1)$ the Alexander term is $\Delta''(1)=0$ by the Jones derivative identity. The cross term vanishes within each level and parity by conjugation. With source sign $\sigma$ at $u$, the contributions of the paired dimensions to $P'(1),P''(1)$ are respectively
$$
\sigma(x_v-x_u),\qquad
-\sigma x_v[D(D-1)-(D+1)D]=2\sigma D x_v .
$$
These are dimension counts after summing the Alexander moments over whole classes.

* With at most two occupied levels, $R>1$ by genus detection and the determinant requires opposite level signs. Put $u=s$ and take $v$ to be the other level. Then $x_v>0$ and $x_v-x_u=p$. Write $l\in\{0,1\}$ for the excess dimension's offset, so $\sigma=(-1)^l$. We get $B=l+(-1)^lp\in\{0,1\}$ and $B(B-1)=2\sigma D x_v\ne0$, impossible.
* Otherwise, if only two levels have positive rank, the remaining occupied level consists of the excess dimension alone. Conjugation forces $a=0$ there, hence $p=0$. The two positive levels have opposite signs and equal rank. Assign the isolated generator offset $l$ by its single selected edge, or zero if unmatched. This imposes no other constraint even when its level lies between the other two. Now $B=l$ and $B(B-1)=l(l-1)+2\sigma D x_v$, again impossible.

For $p=0$, three positive even counts require $E=O\ge4$. For $p=1$, $E=2$ would force $O=1$ and leave room for only one positive even level and one positive odd level. Thus $E\ge4$ again. The formula for $R$ proves both lower bounds and residues modulo eight.

## Controls and scope

I reran `python3 -I -B jones-trial-14/three_check.py`. All 18 three-level and 2,340 extended cases passed. The script fixes two blocks. Separately I enumerated the unextended lists $[0,1]$ for $w=4$ and $[0,1,w-4,w-3]$ otherwise, and the lists $[0,1,0,1,w-4,w-3]$ for every $4\le w\le100$, $3\le g\le30$. All 5,432 profiles passed both signed Euler tests, the extremal degree checks, and equality of parity-by-level dimensions after subtracting the constant pairs. In particular, repeated blocks at $w=5$ must keep their multiplicities. Cancellation is between disjoint consecutive pairs in the displayed lists.

The full polynomial comparison requires a separate check beyond linear ranks. In one rectangle $y'=y+W^3z$ has the grade of $y$ and satisfies $\partial y'=0$, $\partial x=Wy'$, $\partial z=Wq$. The same change works in the conjugate. Axis specialization leaves two independent pairs per rectangle, and the derivatives in the two variables have zero products blockwise. The bottom first edge is $z\to q$ for even $g$ and conjugate $x\to y$ for odd $g$. The edges are on distinct copies even for overlapping grades. This verifies the stated extremal rank tests. The added eight vertices cancel in opposite-sign copies of each row and disappear under constant cancellation, including after simultaneous translation of both gradings.

I found no counterexample to the conditional inference. Three positive levels occur in the formal $[0,3]$ model with ranks $2,4,2$. Sharpness at rank 15 and realizability by a knot remain open. The argument does not exclude all nontrivial Jones units.
