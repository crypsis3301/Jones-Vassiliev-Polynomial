# Separating a contribution by its surgery-core trace

**Conditional research note.** The analytic inputs below are the statements of [Xuyang Peng, *The asymptotic expansion of SU(2) Witten–Reshetikhin–Turaev invariants*, v1](https://hexagonmath.org/2612.02653v1). The hosting site labels this December 2026 preprint primarily AI-generated and reports no human verification of understanding. We have not verified its 81-page argument. All consequences using those inputs are conditional. No use of the AJ conjecture or Andersen's claimed surgery theorem is made here.

Let $M_n=S^3_{1/n}(K)$ for a nonzero integer $n$. Take the surgery meridian to be $\mu\lambda^n$ in the knot exterior and the zero-framed core $C_n$ to be represented by $\lambda$. For an $SU(2)$ character $A$ of the filling put

$$
 Q(A)=\arccos(\mathrm{tr}_A(C_n)/2),\qquad
 c(A)=\mathrm{CS}(A)\bmod 1,\qquad
 h(A)=\dim_{\mathbb R} H^1(M_n;\mathrm{ad}\,A).
$$

Characters here are conjugacy classes. An irreducible has $0<Q(A)<\pi$, since $\mu=\lambda^{-n}$ and a meridian normally generates the knot group. The only reducible character is trivial because the filling is an integral homology sphere.

**Conditional criterion.** Suppose that for one $n$ there is an isolated irreducible character $A$ with $h(A)\le3$ and no other character with both its core angle and its action. Then some reduced, zero-framed colored Jones polynomial of $K$ differs from one.

In particular, for a nontrivial knot with all colors one, each $1/n$ filling either has at least $2|n|$ irreducible characters or has an isolated irreducible with $h\ge4$. More precisely, if exactly one character lies over an angle and action, and it is an isolated irreducible, then its $h$ must be at least four.

## 1. Why all colors allow localization

Suppose all colors agree with $U$. At each integer shifted level $k$ the two knot exterior functionals agree on every allowed simple core color, since the unreduced evaluations are the common quantum dimensions times the reduced ones. The meridian and preferred longitude identify the boundary parametrizations. Apply the same filling map and gluing correction. Thus the invariants with any linear combination of core parallels agree for the two fillings. This uses the full $SU(2)$ theory along all integer levels, extending the odd-level comparison of [Trial 24](../../Detection_7/jones-trial-24/unity.md). The framing and the surgery coefficient agree on both sides.

Take a smooth $f$ compactly supported in $(0,\pi)$, equal to one near $Q(A)$ and vanishing near all other angles at action $c(A)$. Such a cutoff exists by isolation, uniqueness at the pair and compactness of the rest of the action fiber. By [Peng, Proposition 11.5](https://hexagonmath.org/pdf/2612.02653v1#page=54), at each level the spectral insertion of $f$ on the parallel representing the core is a polynomial of that level's curve operator. Its coefficients may depend on $k$. The same proposition supplies uniform asymptotics for this fixed smooth function. On the unknot side the filling is $S^3$, with only the trivial flat connection, so every coefficient of the inserted expansion vanishes. On the $K$ side only the orbit of $A$ remains at its action. Contributions at distinct actions cannot cancel it because [Theorem 1.1](https://hexagonmath.org/pdf/2612.02653v1#page=4) separates the frequencies modulo one using all integer levels.

The issue is therefore local. We have to verify nonvanishing after summing over the one conjugation orbit. No assertion that a count of representations is itself a nonzero quantum coefficient is needed.

## 2. The isolated orbit

By [Peng, Theorem 1.2 and Sections 11.1–11.3](https://hexagonmath.org/pdf/2612.02653v1#page=50), after removing the action, the integral near the orbit has power prefactor $k^{h/2}$ and residual analytic phase $F$ on $\mathbb R^h$ of order at least three. The infinitesimal conjugation directions are separate. In the based space the irreducible orbit is connected. Its isolation means that the only critical point of the transverse germ is the origin. At $h=0$ the clean rule yields a nonzero contribution of order $k^0$ with constant argument along the orbit. This case already proves the criterion for acyclic characters.

For $h>0$ the phase cannot vanish identically. Let $\lambda_0$ be the local integrability threshold of $|F|^{-w}$ and $m$ the order of the first pole for a smooth positive density near the origin. If the order of $F$ is $a$, the estimate $|F(z)|\le C|z|^a$ implies $\lambda_0\le h/a$. In particular $\lambda_0<1$ for $h=1,2$. Write $P_\pm(w;b)$ for the integrals of $|F|^{-w}b$ on $\{\pm F>0\}$ with compactly supported density $b$ in a small chart. Up to a fixed choice of sign of the phase the Mellin expression of [Peng, (8.4) and (11.2)](https://hexagonmath.org/pdf/2612.02653v1#page=50) is

$$
 \Gamma(w)\left(\cos(\pi w/2)(P_++P_-)+i\sin(\pi w/2)(P_+-P_-)\right).
 \tag{1}
$$

For $\lambda_0<1$, the coefficients of $(\lambda_0-w)^{-m}$ on the two sides are positive functionals in the sense of nonnegativity, obtained by taking the limit from below after multiplying the integrals by $(\lambda_0-w)^m$. At least one is nonzero. Away from zero all zeros of $F$ are regular, so those functionals vanish on tests supported away from zero. They are therefore nonnegative multiples of evaluation at zero. Their two phase factors $e^{\pm i\pi\lambda_0/2}$ have strictly positive real part. The leading coefficient in (1) is nonzero for positive $b(0)$.

## 3. The borderline case in three transverse dimensions

Here is the additional argument for $h=3$ if $\lambda_0=1$. It uses the local resolution and signed Mellin rule, without an assumption that the two signs contribute equally. Necessarily $a=3$. The nonzero cubic part takes both signs on the two-sphere.

First, $m\ge2$. Write $z=r\theta$. On a strip of the sphere joining two small caps of opposite sign, the functions $r^{-3}F(r\theta)$ have opposite endpoint signs on each of a positive-width family of paths, uniformly for small $r$. To construct the strip, thicken a short embedded path between the caps, in a smooth rectangular coordinate chart along the path. The angular Jacobian has a positive lower bound there. The functions have a common Lipschitz bound along the paths and a zero on each, a fixed distance from the ends. Integrating the lower bound from the Lipschitz estimate on one side of the zero gives an angular integral at least $c/(1-w)$ for real $w$ approaching one from below. The radial factor $\int_0^\epsilon r^{2-3w}\,dr$ gives another factor of that order. Hence the unsigned zeta function has pole order at least two.

Second, the polar part of (1) at one depends only on $b(0)$. Use a local embedded resolution with the origin blown up first, an isomorphism off the origin, and normal crossings for the total transform and exceptional set. This is the usual relative form of resolution, since all nonzero real zeros in the small neighborhood are regular. Along an exceptional coordinate $y_i$ the pulled back integrand has absolute power $\nu_i-1-N_iw$, where the threshold condition gives $\nu_i\ge N_i$. If $b(0)=0$, its smooth coefficient pulls back to a function divisible by every exceptional coordinate present, hence by their product by repeated smooth division. The exceptional integrals now converge absolutely in a neighborhood of $w=1$.

There is at most one strict transform through a real chart center. Two would, by normal crossings with the exceptional set, also intersect off that set, contrary to regularity. The strict transform, if present, has multiplicity one and the phase changes sign across its coordinate hyperplane. Its simple pole in the unsigned sum is canceled by the cosine in (1). Its two simple residues in the difference are equal before subtraction, as seen by subtracting the integrand's smooth coefficient at the strict coordinate zero on both sides. The exceptional powers are integrable uniformly in this subtraction. Thus (1) is regular at one for $b(0)=0$.

For real positive $b(0)$ the real part on the real axis in (1) has a pole of order $m-1\ge1$ because the cosine has a simple zero. The imaginary part cannot remove it. Consequently the highest surviving pole gives a nonzero multiple of evaluation at zero, also for complex amplitudes by linearity. Higher amplitudes have an extra negative power of $k$ and cannot affect that term.

## 4. Summing the local charts

In both singular cases the leading functional on transverse densities is a nonzero multiple of their value at zero. The order and scalar argument are unchanged by analytic coordinate changes, which transform densities at zero by positive real factors. This same argument applies in higher dimension if the threshold is less than one, or if it equals one with unsigned pole order at least two. Along the orbit the residual germs agree by conjugation, using one metric for the Coulomb slice. With the conjugation variables restored, the principal symbol of any insertion therefore multiplies a smooth positive density on the orbit times a locally constant phase by the local density rule. These are exactly the hypotheses needed for [Peng, Lemma 11.1](https://hexagonmath.org/pdf/2612.02653v1#page=50). That comparison gives agreement on overlaps and a common phase on the connected orbit. The cutoff equals one there, so the integral is nonzero. This contradicts Section 1.

For the counting assertion, [Zentner, Theorem 7.1](https://arxiv.org/pdf/1605.08530#page=53) and the [Trial 24 argument](../../Detection_7/jones-trial-24/unity.md#what-happens-when-all-colors-equal-one) supply at least $|n|$ distinct irreducible core traces for each nonzero $n$. If the irreducible character set is finite and every $h\le3$, every occupied irreducible pair of angle and action must occur at least twice by the criterion. Infinite sets already satisfy the count.

## 5. A sufficient geometric condition on the exterior

One useful test avoids choosing a filling in advance. Suppose a nondegenerate compact arc of irreducible exterior characters is parametrized smoothly by the longitude angle $Q$ in $(0,\pi)$. Suppose the arc has smooth representatives, its peripheral characters have unique lifts among **all** exterior $SU(2)$ characters, and the adjoint first cohomology on the exterior has dimension one along the arc.

Let $\alpha(Q)$ be a smooth real lift of the meridian angle on the longitude eigenline of angle $+Q$. For all large $|n|$, the function $\alpha(Q)+nQ$ is strictly monotone with range of length greater than $2\pi$. It attains a multiple of $2\pi$ transversely in the interior. The corresponding representation extends over $M_n$. Pullback identifies the filling cohomology with a subspace of the exterior cohomology since the group map onto the filling group is surjective. The derivative along the arc is nonzero in cohomology by the longitude trace. It does not descend, since its value on the killed slope has nonzero angle derivative $\alpha'(Q)+n$ and a coboundary vanishes there. Hence the filling has $h=0$. The core trace fixes the whole peripheral character because $\mu=\lambda^{-n}$ in the filling. Uniqueness now gives the acyclic case of the criterion.

This arc is an additional hypothesis. Trial 24 guarantees many traces. It does not prove uniqueness of their character lifts, regularity, or noncancellation when several orbits have both the same trace and action. These are the unresolved geometric issues even assuming the analytic input.
