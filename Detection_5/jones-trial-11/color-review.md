# Verification of the band criterion and the third color

**Verdict.** The equivalence in [band.md](band.md) and both conditional bounds pass. Under $D_1$ (no ordinary Jones unit of unknotting number one), $J_3$ detects the unknot among **all** knots. For every $K\ne U$ with $V_K=1$, the two ordinary cable tests below then hold with no growth assumption. I used the [round 11 baseline](CONJECTURE.md) and checked the needed part of [the coefficient argument](../../Detection_4/05-colors.tex) separately from its fourth-color claims.

## Band criterion

The band box has row closure $L$ and vertical closure $K_0=U$. Coherence makes the vertical strands antiparallel. Switching one crossing in a full twist connects adjacent $K_n$, and smoothing leaves $L$ with the given orientation after cancelling curls. The sign check is
\[
(t^{1/2}-t^{-1/2})\delta=t^{-1}-t,\qquad
\delta=-t^{1/2}-t^{-1/2}.
\]
Thus $V_L=\delta$ propagates unity to all $K_n$. Both untwisted closures use the same outside writhe, so the adjusted bracket equations in [band.md](band.md) indeed give the horizontal pairing with scalar one.

Under $D_1$, $K_1=U$. Its slope differs from that of $K_0$ by two twists, so [Kotelskiy et al., Theorem 1.2](https://arxiv.org/pdf/2109.14049#page=2) gives a rational exterior tangle. In the branched cover, the horizontal slope $h=a\mu+\lambda$ has distance one from the vertical meridian. The two full-turn fillings kill $\mu\pm2h$. Their determinants $|1\pm2a|=1$ force $a=0$. Thus $h$ is the disk slope in the solid torus exterior. Rational tangle classification gives the horizontal tangle and $L$ is the unlink.

Conversely, at an unknotting crossing of a nontrivial unit, put the exterior pairing in rows. The diagonal crossing and each row join opposite endpoint directions, so the oriented smoothing is horizontal. Absorbing the unknot-producing crossing into the exterior leaves the smoothing unchanged up to a curl. It has $V_L=\delta$ by skein and a coherent band to $U$. If split, the exterior would be rational with horizontal trivializing disk by [Scharlemann's theorem and its proof in Taylor, p. 161](https://msp.org/pjm/2009/241-1/pjm-v241-n1-p04-p.pdf#page=37). The original full twist would curl off, a contradiction. This verifies both directions without invoking the general recognition theorem.

## Parallel and cable signs

In a writhe-zero diagram the blackboard parallel $P$ has zero total writhe for either choice of relative orientations. With $t=A^{-4}$ the unreduced bracket of the parallel is
\[
 [P]=\delta V_P=1+(\delta^2-1)J_3(K)
\]
by $e_2=x^2-1$ as in [Counts, §7](../../Detection_4/jones-unit-counts.tex). Orient $P$ as the annulus boundary. A transverse strip leaves a disk after fusion. If $J_3(K)=1$, the band criterion under $D_1$ makes $P$ an unlink. Either component has knot type $K$ up to orientation, proving detection.

For the preferred $2\lambda+\mu$ cable use parallel orientations and one **positive** crossing. Its normalized bracket is $-t^{1/2}I-tE$. The identity closes to $P$ and the turnback to the boundary of the cut annulus, an unknot of writhe zero. For $D=K\#(-K)$ with reverse mirror $-K$, let $J=J_3(K)$, $X=J(t)J(t^{-1})$, $S=\delta^2-1=1+t+t^{-1}$ and $R_n=V_{C_2(D^{\# n})}$. Thus
\[
 \delta R_n=-t^{1/2}(1+SX^n)-t\delta,\qquad
 (1+t)R_n=tSX^n-t^2 .
\]
The opposite cable sign inverts $t$ here. Clearing denominators and taking constant terms gives
\[
 A_0=[t^0]R_1-[t^{-2}]R_1
 =[t^0]\big((1-t^3)X\big)=\tfrac12\|(1-t^3)J\|_2^2.
\]
Also $R_n-1=t(R_n(t^{-1})-1)$. Multiplying the cable equation by $S/t$ and taking constant terms therefore gives
\[
 T_n=3+2([t^2]R_n+2[t]R_n)=[t^0]S^2X^n.
\]

## Bounds when $V_K=1$ and $J\ne1$

Set $P_0=J-1$ and $Q_0=(1-t^3)P_0$. The inherited [Dubrovnik congruence, §§1–3](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/dcdfcce1e3889396c889ecd871b7abbe9cff4740/Detection_1/JVP_ribbon.tex) gives $P_0=-BH$ with $H(1)=H(-1)$, where
$B=(1-t)(1-t^2)(1-t^4)(1-t^{10})(1+t^3)$.
The leading terms of $B(\pm e^z)$ are $160z^4,480z^4$ respectively. A nonzero integral Laurent polynomial vanishing to order at least $r$ at one has coefficient absolute sum at least $2r$. Indeed the positive and negative exponent lists with multiplicities have equal sizes and equal power sums below $r$, so smaller lists would coincide by Newton's identities.

If $H(1)\ne0$, both exponent parities of each of $P_0,Q_0$ have order four at one by taking half-sums and half-differences at $\pm e^z$. Restoring $1$ and $1-t^3$ loses at most one and two in absolute sum, respectively. Thus $N=\|J\|_2^2\ge15$ and $A_0\ge7$ by integrality. If $H(1)=0$, $P_0$ has order at least five, giving $N\ge9$. Each nonzero parity of $Q_0$ has order at least five, giving $A_0\ge9$ if both occur. A sole parity has order at least six from the extra factor at one. Restoring $1-t^3$ then gains one in the missing parity, offsetting any loss. Hence **$A_0\ge6$** in all cases.

Finally $T_n$ is the circle integral of $X^n$ with full-support weight $S^2$ against normalized Haar measure, so $T_n^{1/n}\to M=\max_{|t|=1}X(t)$. Let $d=\operatorname{span}J>0$ by $J(1)=1$, $J'(1)=0$ and $J\ne1$. With $c=[t^d]X\ne0$, averaging over $t^d=\operatorname{sgn}c$ gives $N+2|c|$. Equality with $M$ forces $t^d(M-X)$ to be a nonzero multiple of $(t^d-\operatorname{sgn}c)^2$ by double zeros and degree. This contradicts $X(e^z)=1+O(z^4)$ by the second derivative. Thus **$M>N+2\ge11$**.

The only use of $D_1$ in these bounds is to guarantee $J\ne1$ for nontrivial $K$. Neither $D_1$ nor a contradiction to these bounds for an arbitrary ordinary unit has been proved.
