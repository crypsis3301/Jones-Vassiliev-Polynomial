# A fifth-root identity for the lift of a band

Let $L$ be an oriented two-component link of determinant zero, with a coherent band taking it to the unknot $U$. In the double cover of the three-sphere branched over $U$, itself a three-sphere, let $X$ be the lift of the dual band arc. Write

$$
\zeta=e^{2\pi i/5},\qquad \omega=e^{\pi i/5},\qquad
\phi=(1+\sqrt5)/2,\qquad D=\sqrt{1+\phi^2}=2\cos(\pi/10).
$$

**Proposition.** In the convention $V_U=1$ and $\delta(t)=-(t^{1/2}+t^{-1/2})$,

$$
\left|V_X(\zeta)-1\right|
=(1+\phi^{-2})\left|\frac{V_L(\omega)}{\delta(\omega)}-1\right|.
$$

Use the same square root in numerator and denominator. The ratio is independent of the choice. In particular $V_L=\delta$ implies $\Phi_5(t)\mid V_X(t)-1$ in the integral Laurent ring. The proposition uses only the indicated value of $V_L$ once the determinant and the band are given.

## Fillings and skein

Take the band tangle with $K_0=U$ the vertical closure and $L$ the horizontal closure. Let $K_n$ be the result of inserting $n$ full twists into the two antiparallel vertical strands. One switch relates successive indices, and smoothing gives $L$ after removing curls. In $t^{-1}V_+-tV_-=(t^{1/2}-t^{-1/2})V_L$ the constant solution is $V_L/\delta$. Subtracting it leaves a geometric progression. Thus for one fixed sign and $b=V_L(\omega)/\delta(\omega)$,

$$
V_{K_n}(\omega)=b+(1-b)\omega^{\pm2n}.
\tag{1}
$$

The double cover of the exterior tangle is the exterior of $X$. The unknot filling has slope $\mu$, the meridian. The horizontal slope $h$ has distance one from $\mu$ and so is $a\mu+\lambda$ for the preferred longitude $\lambda$, after choosing sign. The first homology of the filling is $\mathbb Z/a\mathbb Z$. Since the determinant of a link is the order of first homology of its double branched cover, counted as zero for infinite homology, $a=0$. Each half twist lifts to a Dehn twist around $h$. The fillings for $L$ and $K_n$ therefore have slopes $\lambda$ and $\mu\pm2n\lambda$, respectively. See [Trial 11, framing](../../Detection_5/jones-trial-11/band.md#framing-and-the-two-implications).

## Two evaluations of the same covers

For the unitary Fibonacci invariant $Z$, [Trial 19, double-cover formula](../../Detection_6/jones-trial-19/quantum.md#a-genuine-cover-implication-and-its-limitation) gives

$$
\left|Z(\Sigma_2(M))/Z(S^3)\right|=|V_M(\omega)|.
\tag{2}
$$

The argument applies to links as well. To see the normalization, take a $2m$-plat with $m\ge2$. Its bridge sphere lifts to genus $m-1$ regardless of the number of components. The vacuum projections $P_i$ along the consecutive lifted arcs satisfy $P_iP_{i+1}P_i=D^{-2}P_i$. On the vacuum boundary summand of the one-holed torus around the pair, this follows from $|S_{11}|=1/D$. On the other summand both projections vanish by the fusion rule. Hence $D P_i$ obey the Temperley–Lieb relations. At $A_0=i e^{-\pi i/20}$ the loop value is $D$ and the braid generators have the lifted twist eigenvalue ratio $-A_0^4=e^{4\pi i/5}$. The product of the projections at the paired ends fixes the unit handlebody vector. Sandwiching the braid between these products evaluates the unnormalized plat bracket divided by $D^m$, by closing the paired ends. The normalized Jones polynomial removes one loop factor and the writhe phase. The absolute vacuum entry is therefore $|V_M(\omega)|/D^{m-1}$. Normalized Heegaard gluing supplies $D^{m-1}$ as in Trial 19. The choice $A_0^{-2}=-e^{\pi i/10}$ affects only the possible sign in (2).

Use the vacuum and $\tau$ basis on the torus. The modular data of [Wang, `1.5.2](https://web.math.ucsb.edu/~zhenghwa/data/course/cbms.pdf#page=35) give, up to projective phases,

$$
 S=\frac1D\begin{pmatrix}1&\phi\\\phi&-1\end{pmatrix},
 \qquad T=\mathrm{diag}(1,\theta),\qquad \theta=e^{4\pi i/5}.
$$

Here $T$ represents a meridian twist. Normalize the exterior functional $F$ by dividing by the vacuum meridian filling, so $F=(1,\phi v)$. Indeed, a meridian filling with core label $\tau$ evaluates the zero-framed knot $X$ in that color, with unknot dimension $\phi$. The label is the even label 2 at level three, so $v$ is the reduced third color at $\zeta^{-1}$, equal to $V_X(\zeta^{-1})$ by [Lê, Proposition 4.9](https://letu.math.gatech.edu/Papers/Lectures_Luminy_2014_new.pdf#page=23). Equivalently, at $B=-\zeta^{-1}$ Wang's two braiding eigenvalues are $-B^{-3}, B$, the loop value is $-B^2-B^{-2}=\phi$, and the twist is $-B^3$. This gives directly the zero-framed bracket at $B^{-4}=\zeta^{-1}$. Reversing all conventions conjugates the result.

Write $e=(1,0)^t$ and $A=(1+\phi^2v)/D^2$. The longitude filling exchanges meridian and longitude. A twist along the longitude is conjugate by $S$ to a meridian twist. Since $S^2=I$, matrix multiplication gives representatives of the two amplitudes

$$
FSe=DA,\qquad FST^{\pm2n}Se=A+(1-A)\theta^{\pm 2n}.
$$

The arbitrary common phase of a filling drops out in absolute value. Equation (2) for $L$ gives $|A|=|b|$ since $|\delta(\omega)|=D$. For $K_n$ combine (1) and (2) and average the squared magnitudes over $n=0,\ldots,4$. Both ratios $\theta^{\pm2}$ and $\omega^{\pm2}$ have order five, so all cross terms vanish. This gives

$$
|A|^2+|1-A|^2=|b|^2+|1-b|^2.
$$

It follows that $|1-b|=|1-A|=\phi^2|1-v|/D^2$, proving the proposition.

## Consequence for prime summands

If $V_L=\delta$, every prime factor $Q$ of $X$ has **real** $V_Q(\zeta)$. Indeed these algebraic integers multiply to one, so each $u=V_Q(\zeta)$ is a unit. The conjugates of $u/\bar u$ all have absolute value one because conjugation commutes with every automorphism of the cyclotomic field. Kronecker's theorem makes the ratio a root of unity in $\mathbb Q(\zeta)$, hence $\pm\zeta^k$. Since $V_Q(1)=1$ and $V'_Q(1)=0$, both $u$ and $\bar u$ are congruent to one modulo $(1-\zeta)^2$. Reduction modulo $1-\zeta$ gives characteristic five and excludes the negative sign. The expansion $\zeta^k\equiv1-k(1-\zeta)$ modulo $(1-\zeta)^2$ excludes $1\le k\le4$. Thus $u=\bar u$.

For instance a trefoil summand is excluded, since $\zeta+\zeta^3-\zeta^4$ and its conjugate are nonreal. This conclusion concerns the lift $X$. The argument supplies no splitting sphere for $L$ and yields no identity of Laurent polynomials $V_X=1$.
