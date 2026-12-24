# A coherent band to the unknot

The [original question](CONJECTURE.md) concerns every knot in $S^3$ with normalized ordinary Jones polynomial one. Write $D_1$ for the claim that no such knot has unknotting number exactly one. Put $V_U=1$ and $\delta=V_{U\sqcup U}=-(t^{1/2}+t^{-1/2})$.

**Proposition.** The following statements are equivalent.

1. $D_1$ holds.
2. Every oriented two-component link $L$ in $S^3$ with $V_L=\delta$ that admits a single coherent band to $U$ is split.
3. Every such $L$ is the two-component unlink.

The following check uses the two-string picture from [recognition](recognition.md) and [mirror-review](mirror-review.md). It gives a direct proof independent of the project's long-filling theorem.

## The band and its twists

Take a ball thickening the given embedded rectangle, with the original attaching arcs horizontal and the two replacement arcs vertical. This marking absorbs all pre-existing twists of the band into the complementary tangle $Y$. The attaching arcs belong to distinct components, so $Y$ pairs endpoints by rows and has no closed component. The horizontal closure is $L$. The vertical closure is $K_0=U$. Coherence means that the same orientation of the outside arcs extends across either filling. In particular the two vertical strands run in opposite directions.

Write $K_n$ for the knot obtained by inserting $n$ signed full turns on the vertical strands. One switch in the added full turn relates adjacent indices by cancellation. The oriented smoothing at that crossing pairs the two upper ends and the two lower ends. Any remaining crossings curl off against the caps. The result is $L$ with its given orientation, since the outside arcs have kept their directions. The Jones relation
\[
 t^{-1}V_+-tV_-=(t^{1/2}-t^{-1/2})V_{\rm sm}
\]
has left side $t^{-1}-t$ when both knots have polynomial one, equal to the right side for $V_{\rm sm}=\delta$. Thus, given $K_0=U$, the condition $V_L=\delta$ is equivalent to $V_{K_1}=1$ and propagates to $V_{K_n}=1$ for every integer $n$.

There is also an immediate bracket check. Use $t=A^{-4}$ and multiply the bracket of $Y$ by $(-A^3)^{-w(Y)}$ for the outside orientation. Both crossing-free closures have the same total writhe $w(Y)$. Writing the adjusted skein as $xH+yI$ for the row and column pairings, the two closures give
\[
 x+\delta y=1,\qquad \delta x+y=\delta .
\]
Since $1-\delta^2\ne0$, this gives $x=1,y=0$. Under $D_1$, statement 3 of [recognition](recognition.md) now identifies $Y$ with $H$ rel boundary, proving the unlink conclusion. The next argument proves it directly.

## Framing and the two implications

The branched double cover of $Y$ is the exterior of the core $X$ of the vertical filling solid torus in $\Sigma_2(K_0)=S^3$. Let $\mu$ be its meridian and $\lambda$ its preferred longitude. The horizontal filling slope $h$ meets $\mu$ once, so write $h=a\mu+\lambda$ after choosing its sign. Indeed the lifts of arcs joining adjacent branch points along a row and a column are meridian curves of the two filling solid tori and meet once at their shared branch point. A half twist of the upper pair lifts to a Dehn twist about the row curve, by taking the annular double cover of a disk around that pair. Consequently the filling slope for $K_n$ is
\[
 \mu+\epsilon\,2n h,\qquad \epsilon\in\{1,-1\}
\]
with a single handedness convention. The orders of first homology for $n=\pm1$ are $|1\pm2a|$ by killing the slope in $H_1(E(X))$. Both are one by the Jones determinant for these knots. Hence $a=0$ and $\Sigma_2(L)=S^3_0(X)$. Using both signs avoids a spurious second solution from one determinant alone.

Assume $D_1$. Both $K_1$ and $K_{-1}$ are unknots since each is at most one switch from $U$. Already $K_0$ and $K_1$ give two distinct rational filling slopes yielding $U$, so [Kotelskiy et al., Theorem 1.2](https://arxiv.org/pdf/2109.14049#page=2) implies $Y$ is rational. Its cover is a solid torus, and $h=\lambda$ is its disk slope. A rational tangle is determined rel boundary by its separating disk slope on the four-punctured sphere, equivalently the lifted meridian slope. Thus $Y=H$ up to boundary-fixed isotopy. Its row closure is the unlink. This proves 1 implies 3, and 3 implies 2.

Conversely suppose $D_1$ fails. Take an unknotting crossing on a nontrivial knot with $V=1$. Rotate the crossing ball so the exterior pairs endpoints by rows. The diagonal pairing would give two components. The oriented smoothing is horizontal, since the two ends of each exterior arc have opposite directions and the crossing joins opposite corners. Absorb the unknot-producing half twist into $Y$, leaving $K_0=U$ and the original knot at $K_1$ or $K_{-1}$. The horizontal closure is the smoothing, as the absorbed crossing curls off against the cap. Thus it has two components, $V_L=\delta$ by skein, and a coherent band to $U$ in the remaining box.

If $L$ were split, [Scharlemann's theorem as reproved by Taylor, *Boring split links*, p. 161](https://msp.org/pjm/2009/241-1/pjm-v241-n1-p04-p.pdf#page=37) would make $Y$ rational. Its hypotheses are precisely a split and an unknot filling of the same tangle, here at distance one. As above the disk slope is $h$, so $Y$ is horizontal and all $K_n$ are unknots by removing curls. This contradicts the original knot. Hence $L$ is nonsplit, proving 2 implies 1. This route avoids any inference from the mere existence of a nonseparating sphere to the whole cover being $S^1\times S^2$.

## Consequence for the third color

**Corollary.** Under $D_1$, every knot $K\subset S^3$ with reduced zero-framed $J_3(K)=1$ is the unknot. There is no hypothesis on $J_2(K)=V_K$.

Let $P$ be the oriented boundary of a zero-framed annulus about $K$. The two longitudes have opposite orientations. A narrow strip across the annulus joining its boundary components gives a coherent band whose surgery leaves the boundary of the complementary disk, hence $U$. If a sphere separated the components of $P$, make it transverse to the annulus. Some intersection circle must be essential in the annulus, since finitely many inessential circles cannot separate its boundary components. This circle is isotopic to $K$ and lies on a sphere, forcing $K=U$.

In the solid torus bracket skein with empty value one and core $x$, the color-three element is $e_2=x^2-1$. Its unknot value is $\delta^2-1$. This is the [project's reduced convention](../../Detection_4/05-colors.tex), obtained by dividing the evaluation by the unknot value, using the [annular description in Detcherry–Kalfagianni–Yang, §2](https://users.math.msu.edu/users/kalfagia/paper2-2.pdf#page=5) with the variable chosen as $t=A^{-4}$ here. Draw the companion with writhe zero. In its blackboard double the self-writhes are zero and the mixed writhe is twice the linking number, also zero. Thus the unnormalized bracket evaluation of $x^2$ is $\delta V_P$, and
\[
 \delta V_P=1+(\delta^2-1)J_3(K).
\]
In particular $J_3(K)=1$ is equivalent to $V_P=\delta$. The proposition forces $P$ to split under $D_1$, proving the corollary.

## Orientation and scope

In fact $\operatorname{lk}(L)=0$. Differentiating the same skein relation at $t=1$ for a mixed crossing gives $V'_+(1)-V'_-(1)=-3$, since $V_\pm(1)=-2$ and the smoothed knot has value one. Mixed switches suffice to split the link, where the Jones derivative vanishes by the split product formula and vanishing of knot derivatives. Thus $V'_L(1)=-3\operatorname{lk}(L)$, while $\delta'(1)=0$. Reversing one component therefore leaves the writhe unchanged, hence also the normalized polynomial. An unoriented fusion band can be made coherent by choosing component orientations accordingly.

The equivalence requires a band to the actual unknot. It neither proves that every link in this class splits nor produces such a nonsplit link from a hypothetical unit of larger unknotting number. The unrestricted Jones question remains open here.
