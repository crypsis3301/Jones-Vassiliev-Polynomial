# A simultaneous incidence bound from separated stars

Fix a labelled oriented classical knot shadow. Resolve crossings by independent fair writhe signs. Write
\[
 f_j=[u^j]V_K(1+u),\qquad V_U(t)=1.
\]
These are integers, including when the Laurent polynomial has negative powers. We use the interlacement graph of the shadow, in which two crossings are adjacent when their two pairs of visits alternate in the cyclic traversal.

## Hypothesis and conclusion

Let \(s\ge1\). A star here consists of a center \(B\) and \(2s-1\) pairs of arms \((A_i^0,A_i^1)\), all distinct crossings. Take \(M\) vertex-disjoint stars satisfying the following conditions.

* In each star the \(4s-2\) arms together form either a clique or an independent set. The choice may depend on the star.
* The center is adjacent to precisely one member of each of its pairs.
* For each pair, every vertex of every other selected star has the same adjacency to both members.

There are no restrictions on adjacencies to unselected crossings. One sufficient geometric condition uses two disjoint traversal intervals \(I,J\) for each star. Each arm joins \(I\) to \(J\), with partner order monotone in either direction. One visit to \(B\) in \(I\) separates the two members of every pair, and the other visit is outside \(I\cup J\). No visit of another selected star lies in \(I\cup J\). Indeed all arms then have the same adjacency to any chord with both ends outside those intervals, and the central visit changes the adjacency to \(B\) between the two sides. Intervals can be shortened to the selected visits.

For any integer \(m\ge2\) coprime to six, and any specified residues \(a_1,\ldots,a_s\), we have
\[
 \Pr(f_{2j}\equiv a_j\bmod m\text{ for }1\le j\le s)
 \ \le\ m^{-s}+\exp\!\left(-2^{3-6s}M/m^2\right).                 \tag{1}
\]
This holds conditionally on arbitrary fixed resolutions outside the selected stars. In particular it bounds the fraction of resolutions with \(V_K=1\), including all unknots. It requires no minimality assumption. For fixed \(s\), taking \(m=5^{\lfloor(\log_5 M)/3\rfloor}\) when \(M\ge125\) gives \(O_s(M^{-s/3})\). More generally \(m\) can be taken within a factor of five of \(M^\theta\) for any fixed \(0<\theta<1/2\), giving \(O_{s,\theta}(M^{-s\theta})\).

## The top difference

Encode each sign by a bit, positive at one. Every integer function of the bits has a unique multilinear polynomial with integer coefficients, by successive finite differences at the all-zero assignment. For \(f_d\) this polynomial has degree at most \(d\). Indeed the ordinary oriented skein relation gives
\[
 V_+-V_-=(t^2-1)V_-+t^{1/2}(t-1)V_0 .
\]
At \(t=1+u\) each further positive-minus-negative difference at a fresh crossing gains a factor of \(u\), also on the oriented smoothings. We can do this calculation over the rationals before reducing the integer coefficients. On \(d\) distinct crossings \(D\), the coefficient of their product in \(f_d\) is therefore
\[
 W(D)=\sum_{S\subseteq D}2^{d-|S|}(-2)^{\nu(S)},                \tag{2}
\]
where \(\nu(S)\) is the nullity over \(\mathbb F_2\) of the induced interlacement adjacency matrix on \(S\). In fact a link with \(\ell\) components has value \((-2)^{\ell-1}\) at one, by switching to the unlink. Smoothing just \(S\) gives \(1+\nu(S)\) components. To see this, label the smoothed components by bits and read labels on the original traversal. At the two visits of each smoothed crossing the jumps are equal. Conversely prescribe one jump per crossing of \(S\) and integrate along the traversal from one initial label. Across each oriented smoothing, equality of the paired labels says that the sum of jumps strictly between its two visits is zero. This is exactly the adjacency kernel equation, since interior pairs cancel. Thus the dimension of the component labellings is \(1+\nu(S)\). The same symbol calculation appears in [Finite-order tests for Jones triviality and unknot detection, Section 6](../../Detection/01-limits/JVP_limits.tex).

Fix an even \(d\) with \(2\le d\le2s\) and retain \(d-1\) arm pairs and the center in each star. On opposite signs in a pair substitute the two bits as \((\alpha_i,1-\alpha_i)\), and denote a center bit by \(\beta\). In degree \(d\), a monomial containing one bit of each arm role \(1,\ldots,d-1\) and a center bit can arise only by choosing exactly one original bit for each of these roles. A repeated occurrence would already use more than \(d\) factors. Its coefficient is the alternating sum of (2) over the choices within the pairs.

When these roles come from more than one star, take an arm pair in a star without the selected center. Exchanging its two members preserves every adjacency in the chosen subgraph, so the sum vanishes. When all roles come from one star, all terms omitting an arm cancel. The term on all arms but omitting the center cancels too, because the arm graph is fixed. Thus only \((-2)^{\nu(D)}\) remains to be differenced. Reordering the members of a pair costs just an overall sign. Let \(k\) be the number of chosen arms adjacent to \(B\).

* For independent arms the rank is zero at \(k=0\) and two otherwise. The contrast is \((-2)^d-(-2)^{d-2}=3\cdot 2^{d-2}\), up to sign.
* For clique arms the odd-size clique matrix has kernel spanned by the all-ones vector. Adding \(B\) raises the rank by two when \(k\) is odd, and by zero when \(k\) is even. Indeed the new column on the arms pairs nontrivially with the kernel exactly in the odd case. Otherwise it is in the image, and eliminating it leaves a zero diagonal entry by alternation. The values of \((-2)^{\nu(D)}\) are therefore one and four respectively. Each parity has \(2^{d-2}\) choices, giving the same absolute contrast.

Hence the nonzero coefficients across the \(d\) roles are exactly on the diagonal of equal stars and have absolute value \(3\cdot2^{d-2}\).

## Averaging all orders at once

Write \(e_m(v)=\exp(2\pi\mathrm i v/m)\). Take any nonzero frequency vector modulo \(m\) and form \(F=\sum_{j=1}^s\lambda_j f_{2j}\). Let \(d\) be the largest \(2j\) with \(\lambda_j\ne0\bmod m\). Retain the roles for this \(d\). A star is active if all its retained pairs have opposite signs. These events are independent with probability \(r=2^{1-d}\). Condition on the active set, and freeze all bits except the retained pairs and centers in active stars. With \(c\) active stars the remaining variables are independent fair bits \(\alpha_{bi},\beta_b\), where \(b\) indexes active stars. This follows by independence across stars and across pairs within an active star.

Use Cauchy–Schwarz successively in the \(d-1\) arm roles. More explicitly, to difference a role vector \(X\), write \(Y\) for all other variables and use
\[
 |\mathbb E_{X,Y}e_m(G)|^2
 \le \mathbb E_Y|\mathbb E_X e_m(G)|^2
 =\mathbb E_{X,X',Y}e_m\big(G(X,Y)-G(X',Y)\big)
\]
with \(X'\) an independent copy. Repeat on the next role with all previous copies included in \(Y\). A term missing any arm role disappears. Any surviving term involving a center must have degree \(d\), one occurrence in each role, by the degree bound. The diagonal calculation gives the differenced phase, up to terms independent of the centers, as
\[
 \sum_b \sigma_b\,3\cdot 2^{d-2}\lambda_{d/2}
       \left(\prod_{i=1}^{d-1}(\alpha_{bi}-\alpha'_{bi})\right)\beta_b,
 \qquad \sigma_b\in\{-1,1\}.
\]
Taking absolute values after averaging the centers removes all remaining center-independent terms. Each displayed coefficient is nonzero modulo \(m\) with probability \(r\), independently across \(b\). Here \(3\cdot 2^{d-2}\) is invertible modulo \(m\), so the leading frequency need not be invertible. A nonzero coefficient gives an average over the fair center bit of modulus at most \(\cos(\pi/m)\). Consequently the conditional bias satisfies
\[
 |\mathbb E e_m(F)|^{2^{d-1}}
 \le \left(1-r(1-\cos(\pi/m))\right)^c.
\]
After taking the root this is a bias bound \(\exp(-xc)\) with \(x=r^2(1-\cos(\pi/m))\). Average over \(c\sim\mathrm{Bin}(M,r)\). Using \(1-e^{-x}\ge x/2\) for \(0\le x\le1\) and \(1-\cos(\pi/m)\ge 2/m^2\) gives
\[
 |\mathbb E e_m(F)|\le (1-r(1-e^{-x}))^M
 \le \exp(-r^3 M/m^2)
 \le \exp(-2^{3-6s}M/m^2).
\]
Fourier inversion on \((\mathbb Z/m)^s\) contributes \(m^{-s}\) at the zero frequency and at most this last bound from the remaining frequencies together, proving (1).

The estimate counts sign assignments on one shadow. Its use for a uniform bound over shadows requires a separate supply of these configurations or another estimate when they are absent. It gives no conversion from assignment frequencies to counts of distinct prime knot types.
