# The smoothing of an unknotting crossing

[Proof of the fifth-root identity](lift.md) · [Checkpoint](STATE.json) · [Previous paper](../jones-moment-31/two-bands.pdf#page=9)

Work with classical oriented links in the three-sphere. The baseline is [86ed3865](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/86ed3865ded031693776f7a9decb3c9e98f73b95) and local notes through 31. The question is whether changing one crossing of an unknot can give a nontrivial knot with Jones polynomial one.

## The exact missing implication

Suppose that at a crossing $i$ one sign gives the unknot $U$ and the other gives $D$ with $V_D=1$. Write $L$ for the oriented smoothing. The skein relation gives

$$
(t^{1/2}-t^{-1/2})V_L=t^{-1}-t,\qquad
V_L=\delta=-(t^{1/2}+t^{-1/2}).
$$

Here $\delta$ is the polynomial of the two-component unlink. There are infinitely many prime nonsplit two-component links with this same polynomial by [Eliahou, Kauffman and Thistlethwaite, Corollary 3.3.1](https://homepages.math.uic.edu/~kauffman/ekt.pdf#page=10). The smoothing has additional geometry. Reversing it on the unknot side supplies a coherent band from $L$ to $U$. Coherence means that the orientations agree off the band.

It would suffice to establish the following claim.

> If a two-component link $L$ has $V_L=\delta$ and admits a coherent band to $U$, a sphere separates its components.

Indeed, a split filling and an unknot filling force the exterior tangle to be rational by [Scharlemann's theorem, as reproved by Taylor, p. 161](https://msp.org/pjm/2009/241-1/pjm-v241-n1-p04-p.pdf#page=37). In its solid torus cover the smoothing slope bounds a disk since $\det L=0$. Both crossing slopes meet that disk slope once. Both corresponding rational closures are therefore unknots.

Conversely, start from any link satisfying the two hypotheses in the box. Insert a full twist in the band. This knot differs from $U$ by one switch and has polynomial one by skein. Detection for unknotting number one would give a second actual unknot filling. [Kotelskiy et al., Theorem 1.2](https://arxiv.org/pdf/2109.14049#page=2) gives rationality again. The smoothing slope bounds a disk as above and gives the unlink. This is the equivalence of [Trial 11](../../Detection_5/jones-trial-11/band.md). It remains open in this argument.

For the third color one can restrict the claim to oriented boundaries $P(K)$ of zero-framed annuli. Cutting the annulus along a spanning strip gives the required band to $U$, and

$$
\delta V_{P(K)}=1+(\delta^2-1)J_3(K).
$$

A separating sphere would meet the annulus in at least one essential circle after making the intersection transverse. This circle is a copy of $K$ on the sphere, so $K=U$. Thus splitting in this particular case is exactly detection by reduced $J_3$. See the [annular proof](../../Detection_5/jones-trial-11/band.md#consequence-for-the-third-color).

## Why one crossing gives no vanishing mixed symbol

Use $p=t^{1/2}-t^{-1/2}$ and $u_2(K)=[h^2]V_K(e^h)$. This is the coefficient of $p^2$ for a knot because its Jones polynomial is Laurent in $t$, $V'_K(1)=0$ and $p=h+O(h^3)$. For a two-component link the derivative is $V'_L(1)=-3\,\mathrm{lk}(L)$. Indeed, at a mixed crossing differentiation of skein gives a difference of $-3$, and crossing changes between components suffice to split the link, where the derivative vanishes. Extracting the quadratic coefficient at a knot crossing gives

$$
u_2(D_+)-u_2(D_-)=-3\,\mathrm{lk}(L).
$$

The two unit values force linking number zero. A crossing $j$ interlacing $i$ is a mixed crossing of $L$. Changing $j$ changes the linking number by one in absolute value, so the other difference in direction $i$ on this face is nonzero. In particular, the known vanishing on one edge gives no all-zero face for such a pair.

For an explicit check put $a=\sigma_1$, $b=\sigma_2$ in the three-strand braid group and set

$$
D_{\epsilon,\eta}=\widehat{a^\epsilon b^\eta a b^{-1}}.
$$

| First sign | Second sign $+$ | Second sign $-$ |
|---|---|---|
| $+$ | unknot | figure-eight |
| $-$ | unknot | unknot |

Indeed $abab^{-1}=ba$. For first sign negative use $a^{-1}b^\eta a=b a^\eta b^{-1}$ and conjugate to $a^\eta b^{-1}$. These three words close to unknots by destabilization. The remaining word $(ab^{-1})^2$ closes to the figure-eight. Smoothing the first crossing gives the closure of $b^\eta a b^{-1}$, conjugate to $a b^{\eta-1}$. Destabilization gives the two-strand closure with exponent $\eta-1$, respectively the unlink and negative Hopf link. The figure-eight polynomial is

$$
t^2-t+1-t^{-1}+t^{-2}=1+3p^2+p^4.
$$

Thus the mixed difference in the positive-minus-negative convention is $0-0-3+0=-3$. Even the extra information of a third unknot and an actual unlink smoothing leaves this symbol nonzero. The marked edge in this example has two unknot endpoints. The example tests the inference about the symbol, and gives no counterexample to detection.

## A restriction on the band

Let $X$ be the lift of the dual band arc in the double cover branched over the unknot. The [fifth-root identity](lift.md) gives $V_X(e^{2\pi i/5})=1$ and forces the value of every prime factor of $X$ there to be real. This tests the lifted knot using a single specialization together with zero determinant downstairs. It leaves the splitting claim unresolved.
