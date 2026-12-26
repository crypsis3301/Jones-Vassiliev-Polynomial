# Adversarial check of the Mahler bound

Baseline is [Experiment 14](target.md) at the supplied parent revision 9886e08473f894aaa4a4941c458e15037a510631 plus Notes 08–13. The auxiliary question is whether every classical knot satisfies
\[
 M(J_3(K))\le H(K)=\int_{S^1}|V_K|^2=\sum_i a_i^2.
\]
Here the circle has mass one, \(V_K=\sum a_i q^i\), the two Jones invariants are reduced and zero framed, and \(M\) is multiplicative Mahler measure. No counterexample emerged in this bounded check. The question of unknot detection remains open in this analysis.

## Torus knots and repeated connected sums

For coprime \(2\le a<b\), [Morton’s formula as quoted in Garoufalidis, equation (26)](https://guests.mpim-bonn.mpg.de/stavros/publications/printed/the_jones_slopes_of_a_knot.pdf#page=23), divided by the unknot value, gives up to monomials, signs and inversion
\[
 J_3(T(a,b))\doteq\frac{1-q-q^{ab-a-b+1}+q^{ab-a+b}
 +q^{ab+a-b}-q^{ab+a+b+1}}{1-q^3}.
\]
Indeed use weight indices \(-1,0,1\). The six exponents in increasing order are \(0,1,(a-1)(b-1),ab+a-b,ab-a+b,ab+a+b+1\). Thus Jensen and Parseval give \(M(J_3)\le\sqrt 6\), since the denominator has measure one. For the ordinary polynomial the corresponding quotient is
\((1-q^{a+1}-q^{b+1}+q^{a+b})/(1-q^2)\).
It cannot be a monomial by counting numerator terms. As \(H\equiv V(1)=1\pmod 2\), this gives \(H\ge3\). The mirror follows by inversion.

More generally any individual knot satisfying the bound passes it for every connected sum of \(n\) copies of itself and its mirror in any order, since \(M(J_3)\) multiplies and \(\int |V|^{2n}\ge H^n\). This argument does not cover mixed sums of unrelated knots. A sufficient way to disprove the bound would be to find finitely many knots \(K_i\) and positive weights \(w_i\) summing to one with
\[
 \max_{|q|=1}\prod_i |V_{K_i}(q)|^{2w_i}<\prod_i M(J_3(K_i))^{w_i}.
\]
By continuity on the compact circle for positive weights one can perturb to rational weights and clear the denominators to get a connected sum. The geometric mean of the left-hand expression gives the necessary preliminary test \(\prod_i M(V_{K_i})^{2w_i}<\prod_i M(J_3(K_i))^{w_i}\) for this strategy.

## Numerical search on Montesinos knots

Use fractions \(0<r_i<1\) in lowest terms with denominators at most 10, in nondecreasing tuples of length \(k=3,4\) and sum of denominators at most 23. Add an integer twist \(-k\le j\le0\). Keep exactly one even denominator, or all odd denominators with \(j+\sum_i\operatorname{numerator}(r_i)\) odd. This gave 26,214 tuples, with repeats possible. Sampling the geometric mean of \(|J_3|\) and arithmetic mean of \(|V|^2\) at \(q=\exp(2\pi i(s+0.288)/224)\), \(0\le s<224\), gave a largest estimated ratio of about 0.724 among tuples with estimated \(H>1.5\). A maximizer was \((-1;1/3,1/3,2/5)\). Fourier interpolation for it gave, up to units,
\[
 V\doteq -1+q-q^2+q^3+q^8,\quad H=5,
\]
and the candidate coefficients of \(J_3\) in ascending order were
\[
 (1,-1,-1,2,-1,-1,2,-2,1,2,-4,2,2,-5,2,2,-5,4,2,-4,2,1,-1,0,0,1).
\]
Root evaluation gave \(M(J_3)\approx3.61706\) and \(M(V)\approx1.55562\), so it passes the preliminary geometric-mean test for a mixed sum. For the displayed polynomial \(P\) itself, three applications of \(G(P)(x^2)=P(x)P(-x)\) give squared coefficient norm 6802060695, certifying \(M(P)\le6802060695^{1/16}<5\). The identification with the knot here is numerical.

For reproduction let \(u=q^{1/4}, e=u^2+u^{-2},d=q+1+q^{-1},c=d^2-d-1\). Use eigenvalue vectors in the two colors. Compose by entrywise multiplication. The integer twist \(T(a)\) has vectors
\[
 ((-u^{-3})^a,u^a),\qquad(q^{-2a},(-q^{-1})^a,q^a).
\]
For a quarter turn \(R\), send \((v,w)\) to \((ew+h,h)\), with \(h=(v-w)/e\). Send \((m,n,r)\) to
\[
 (dx+yq^2+z,-yq+z,y/q+z),\quad
 y=(r-n)/(q+1/q),\quad x=n+y/q,\quad z=(m-x-y/q^2)/d.
\]
The latter rule expands in the identity, crossing and cup-cap basis, which rotation sends to cup-cap, inverse crossing and identity. For positive rational \(t\) and \(\epsilon=\pm1\), use \(F(t,\epsilon)=T(\epsilon t)\) on integers, otherwise
\[
 F(t,\epsilon)=T(\epsilon\lfloor t\rfloor)R(F(1/(t-\lfloor t\rfloor),-\epsilon)).
\]
Close \(T(j)\prod F(r_i,1)\) by the normalized traces \((v+dw)/e\) and \((m+dn+cr)/d\). Framing phases have modulus one. The finite grid and floating arithmetic give a screen only. The individual-family proof and the numerical checks leave a universal relation between the two colors unproved.
