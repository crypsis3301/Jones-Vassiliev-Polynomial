# Crossing profile review

**Verdict.** The signed test is necessary at every crossing of every classical knot diagram with \(V=1\). The modular test gives the stronger conclusion \(m\mid D\) for every \(m\ge2\) with \(V\equiv1\bmod m\). Neither test needs determinant or curvature hypotheses.

## Sign and integral obstruction

With \(z=A^{-2}\), loop weight \(\delta=-z-z^{-1}\) and the crossing represented by \((1,z)\), [Note 17's gluing](../../Detection_9/jones-moment-17/curvcheck.py) gives
\[
 (\delta+z)a+(1+z\delta)b=-z^{-1}(a+z^3 b).
\]
This differs from \(V(z^2)\) by a signed monomial. Align \(x_i=[z^i]a\), \(y_i=-[z^i]z^3 b\), covering both supports with zeros allowed. Then \(s=\sum(x_i-y_i)=\pm1\) by \(V(1)=1\). The actual pairing costs \(\|V\|_1\). Matching sorted lists minimizes total absolute difference by uncrossing inverted pairs. Appending common zeros preserves this minimum. Thus [profile.py](profile.py) computes a lower bound \(L\ge1\) on \(\|V\|_1\). A unit closure forces \(L=1\). This is equivalent to one replacement \(h\mapsto h+s\) from the padded \(y\)-multiset to the \(x\)-multiset. A closure equal to a signed monomial modulo \(m\) likewise forces exactly one such residue replacement. This concerns the net multiplicities, without uniqueness of a matching.

Put \(q=\sum(x_i^2-y_i^2)\), \(c=\sum(x_i^3-y_i^3)\). The auxiliary variable \(T\) records **coefficient values**. Define
\[
 H(T)=s\frac{\sum_i(T^{x_i}-T^{y_i})}{T-1},\quad
 \mu=H'(1)=(sq-1)/2,\qquad
 R(T)=\frac{T^{-\mu}H(T)-1}{(T-1)^2}.
\]
Both polynomials are integral Laurent polynomials since \(H(1)=1\) and centering kills its first derivative. Expansion at one gives
\[
 R(1)=\frac{sc-1}{6}-\frac{q^2-1}{8}
     =\frac{4sc-3q^2-1}{24}=D.
\]
In particular \(L=1\) iff \(R=0\), by comparing the coefficients in \((T-1)H\).

For a residue replacement, \(H-T^d\) is divisible by \(S_m=1+\cdots+T^{m-1}\), with \(d=h\) for \(s=1\) and \(d=h-1\) for \(s=-1\). Indeed multiply by \(T-1\) and compare exponents modulo \(m\). The quotient vanishes at one because \(S_m(1)=m\), so \(T^m-1\mid H-T^d\). Differentiation gives \(\mu\equiv d\bmod m\). Now \(T^m-1\mid T^{-\mu}H-1\), and the quotient again vanishes at one. Thus \(S_m\mid R\), giving \(m\mid D\). Conversely \(S_m\mid R\) implies a residue replacement by reversing the coefficient comparison. This proves the sharper divisibility even at 2 and 3.

## Checks and counterexamples

I used [Note 26's cut](../../Detection_9/jones-moment-26/census.py), its [52 DT records](../../Detection_9/jones-moment-26/census.tsv) and the 4,069 determinant-one rows of its [PD screen](../../Detection_9/jones-moment-26/census.md). For an independent score calculation let \(h\) be the difference of padded histograms. At each \(k\ge1\) put \(P_k=\sum_{i\ge k}h_i,\ N_k=\sum_{i\le-k}h_i\). Summing \(|P_k|+|N_k|\) gives \(L\) by counting sorted pairs crossing each integer boundary. Summing \(|P_k+N_k|\) gives the unsigned score. I also checked the explicit closure against gluing throughout and verified \(D\) by three Laurent divisions of \(sT^{-\mu}\sum h_iT^i-(T-1)\) by \(T-1\) on the DT sample. The counts agree with [profiles.txt](profiles.txt) and [small.txt](small.txt).

| Sample | Cuts | Mass > 1 | Unsigned > 1 | Signed > 1 | Nonzero \(D\) | Diagrams by gcd of \(D\) |
|---|---:|---:|---:|---:|---:|---|
| DT | 975 | 510 | 912 | 940 | 940 | 52 with 1 |
| PD | 63,848 | 54,951 | 61,954 | 62,773 | 62,679 | 3,901 with 1, 158 with 2, 10 with 3 |

* DT `fIPHNaDkRmgoqEjClB` has \(L=1\) at positions 7, 8, 11 despite a nonunit Jones polynomial, determinant one and zero curvature. Mass distance equals one everywhere.
* In the PD sample 94 cuts have \(D=0\) but \(L>1\). At K10n30 position 3, \(h=\delta_1+\delta_2+\delta_{-2}-\delta_4-2\delta_{-1}\) gives \(s=-1,q=-9,c=-61,L=5\). I checked this and the preceding position 7 by Note 17's direct smoothing enumeration.
* Fold \(h\) modulo \(m\) and test whether the sum of absolute multiplicities is two. All DT diagrams fail this test somewhere already for \(m=2\). Among PD rows with gcd 2, 154 pass everywhere modulo 2 but only seven have \(V\equiv1\) there. For instance K10n1 passes everywhere with \(V=t^4+t^6-t^{10}\) up to inversion. K16n196555 fails at position 4 despite even \(D\) throughout. All ten rows with gcd 3 pass everywhere modulo 3 and none has \(V\equiv1\) there. For the Jones comparison shift each reduced coefficient list \(v\) by \(-\sum i v_i\) using \(V'(1)=0\).

## Global scope

For every nontrivial prime with determinant one and zero curvature, finding **some minimum diagram** with at least one nonzero \(D\), or just \(L>1\), would suffice for Jones detection. Multiplicativity would force each prime factor of a unit-Jones knot to have a Laurent unit, hence \(V=1\) by its value and derivative at one. The data verify one diagram per listed prime, with incomplete coverage at 19 crossings. Existence in general remains unproved, as does the stronger assertion for every minimum diagram. With arbitrary diagrams allowed, adding a Reidemeister-I curl gives a cut with exterior \((V,0)\) up to swap and signed monomial, hence \(L=\|V\|_1\). For a nonunit \(V\), \(Q=\sum v_i^2\ge3\) by parity, and \(|c|\le Q^{3/2}\) at that curl. Thus \(24D\le 4Q^{3/2}-3Q^2-1<0\). With unrestricted diagram choice either existence question recovers exactly the original nonunit test.
