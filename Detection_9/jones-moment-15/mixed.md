# Mixed connected sums and the third color

Starting point is [Experiment 15](target.md) at the supplied parent revision
`9886e08473f894aaa4a4941c458e15037a510631` and the
[Experiment 14 individual torus-knot estimate](../jones-moment-14/mahoverview.md).
Use dimension indexing and reduced zero-framed Jones polynomials. Write
\(q=e^{i\theta}\), \(d\mu=d\theta/(2\pi)\), \(M(F)=\exp\int\log|F|\,d\mu\)
and \(E(K)=\int |V_K|^2\,d\mu\).

**Claim.** If \(K\) is a connected sum of \(n\ge1\) nontrivial torus knots,
of arbitrary types and handedness, then
\[
 M(J_3(K))\le 30^{n/4}<E(K).
\]
In fact
\[
 \log E(K)\ \ge\ n\left[1-2\left(\frac{\sinh L}{L}-1\right)\log2\right]
                     -(1-\log 2),\qquad L=2\log(4/3).
\]
The square bracket exceeds \(0.922\). Thus the ratio decays exponentially
in the number of summands. This addresses the mixed-sum gap for this
class. It leaves the global question (Q) and unknot detection open.

## A common weight for products

For any finite list of knots \(K_i\) and any bounded probability density
\(f\) relative to \(\mu\), Jensen's inequality for the measure
\(f\,d\mu\) gives
\[
 \log\frac{E(\#_i K_i)}{M(J_3(\#_i K_i))}
 \ge \sum_i\left(\int f\log|V_{K_i}|^2\,d\mu-\log M(J_3(K_i))\right)
       -\int f\log f\,d\mu.
\]
Apply Jensen to \(\prod_i |V_{K_i}|^2/f\) on \(\{f>0\}\). Both reduced
Jones polynomials multiply under connected sum. The logarithms of
nonzero polynomials are integrable, and \(0\log0=0\).

For torus knots use \(f=1+\cos2\theta\). The entropy term is
\(1-\log2\), since
\(\log f=\log|1+q^2|^2-\log 2\) and the mean and \(\cos 2\theta\)
moment of the first term are 0 and 1. More generally
\[
 \int \cos(k\theta)\log|1-uq|^2\,d\mu=-\Re(u^k)/k,
 \quad |u|\le1,\quad k\ge 1.
\]
This follows from the logarithmic series, with its integrable boundary
limit (or the Fourier series of \(\log|2\sin(\theta/2)|\)).

## Lower bound on the ordinary Jones product

Take coprime \(2\le a<b\), put \(p=(a-1)(b-1)\), \(c=a+b\).
[Morton's formula in Garoufalidis, equation (26)](https://guests.mpim-bonn.mpg.de/stavros/publications/printed/the_jones_slopes_of_a_knot.pdf#page=23)
with his indices 1 and 2 gives, up to units and inversion,
\[
 V_{T(a,b)}\doteq\frac{A(q)}{1-q^2},\qquad
 A(q)=1-q^{a+1}-q^{b+1}+q^c,
\]
\[
 J_3(T(a,b))\doteq\frac{B(q)}{1-q^3},\qquad
 B(q)=1-q-q^p+q^{p+2a-1}+q^{p+2b-1}-q^{p+2c}.
\]
These operations preserve absolute values on the circle because the
coefficients are real. They include taking mirrors. The displayed
formulas use \(q\mapsto q^{-1}\) in (26), then a monomial shift.

Write \(A=\prod_j(1-u_j q)\). The zero coefficients in degrees 1 and 2
imply \(\sum_j u_j^2=0\). All \(|u_j|<4/3\), since a root \(q\) with
\(|q|\le3/4\) would give
\(1\le(3/4)^3+(3/4)^4+(3/4)^5<1\).
For each \(|u_j|>1\) write \(u_j=e^{t_j+i\phi_j}\) and replace it
by \(1/\overline{u_j}\) when computing the cosine moment. This changes
the log square modulus by a constant, so the moment formula gives
\[
 \int f\log|A|^2\,d\mu
   =2\log M(A)+\sum_{|u_j|>1}\sinh(2t_j)\cos(2\phi_j)
   \ge -2\left(\frac{\sinh L}{L}-1\right)\log 2.
\]
Indeed \(\sum t_j=\log M(A)\le\log2\) by Jensen and Parseval, and
\(\sinh x/x\) increases for positive \(x\). Subtracting the denominator's
weighted log square integral of \(-1\) proves the stated estimate after
summing and paying the entropy term only once.

## Uniform third-color estimate

Let \(G(B)(q^2)=B(q)B(-q)\). Then \(M(G(B))=M(B)^2\).
Since \(p\) is even, expansion gives
\[
 G(B)=1+q^p+2q^{p/2+a}+2q^{p/2+b}+2q^{p+c}+q^{p+2c}
 -q-2q^{p/2}-2q^{p/2+c}-q^{p+2a-1}-q^{p+2b-1}-2q^{p+c-1}.
\]
The sum of the twelve separate squared coefficients is 30.
Opposite signs can only decrease the sum of squares after grouping
within each sign. Among positive terms the only possible equalities
are \(p=2a\) or \(p=2b\).
The first is \((a-1)(b-3)=2\), giving \((2,5),(3,4)\).
The second is \((a-3)(b-1)=2\), impossible for \(a<b\).
Among negative terms the only possibilities are \(p=2\), giving
\((2,3)\), and \(p/2+c=p+2a-1\), which would give
\((a-3)(b+1)=-2\), impossible. For \((2,5)\) and \((3,4)\)
substitution gives exactly 30. Thus outside the trefoil
\(M(B)^4\le\int|G(B)|^2\,d\mu\le30\).

For \((2,3)\), the coefficients of \(G^3(B)\) in ascending order are
\[
 (1,-15,105,-246,150,-149,268,-143,44,-24,8,0,1).
\]
Their squared sum is \(211318<30^4\), giving the same upper bound.
As \(M(1-q^3)=1\), this finishes the third-color estimate.

## Small numbers of summands and constants

For \(n\ge5\) the weighted bound suffices since
\[
 1-2(\sinh L/L-1)\log2>0.922>
 \tfrac14\log30+\tfrac15(1-\log2).
\]
For elementary checks one may use \(L<0.5754\),
\(0.6931<\log2<0.6932\), \(\log30<3.402\), and
\(\sinh(0.5754)/0.5754<1.0562\), by Taylor series.
For \(n=2,3,4\), multiply the ordinary quotients as displayed, replacing
mirrors individually since the integrand is unchanged. The coefficients
at degrees \(0,2,4\) are \(1,n,\binom{n+1}2-m\), respectively, where
\(m\le n\) counts parameters equal to 3. This gives squared sums at
least \(6,19,53\), all greater than \(30^{n/4}\). For one factor the
coefficients in degrees 0 and 2 are 1 and the squared sum is odd
by evaluation at 1. Hence it is at least 3.

## An exact certificate for unbounded products from the table

Take the 10,207 pairs \((V,J_3)\) of polynomials in the extended table
filtered at \(E\le175\). The claim here concerns those actual input
pairs. Their identification with knots through 16 crossings uses the
separate diagram calculation in [table.py](table.py). Reversing either
coefficient list or allowing a monomial unit is harmless.

**Table result.** Every connected sum of \(n\ge1\) entries, with
repetitions and arbitrary mirrors allowed, satisfies (Q). For \(n\ge2\)
the quantitative estimate is
\[
 \log\frac{E(\#_iK_i)}{M(J_3(\#_i K_i))}\ge 0.35 n-0.63.
\]
No restriction on the total crossing number of the product is needed.
The argument applies to entries from the table with the same density.
Combining arbitrary torus knots outside the table with these entries
would require another check.

With \(c_j=\cos(j\theta)\), choose
\[
 h=8-5c_1+5c_2-2c_4-c_5-2c_6+c_7-2c_9,\qquad
 f=h^2/\int h^2\,d\mu.
\]
The entropy is at most \(639160425760681/1019215872000000<0.63\).
To see this, apply the cubic Taylor upper bound at \(y=2\)
\[
 \log y\le\log 2-11/6+3y/2-3y^2/8+y^3/24
\]
for all positive \(y\) (the fourth derivative is negative).
Integrate after multiplying by \(y=f\), using the constant terms of
\(f,f^2,f^3,f^4\) and \(\log2<0.693148\).

The [verification script](mixedverify.py) checks each one-factor
bound separately and certifies
\(\int f\log|V|^2\,d\mu-\log M(J_3)\ge0.35\) on every row.
The common-weight estimate above then proves the result.
Here are all details of the inequalities used by the script.

* Write \(f=\sum_{k=-18}^{18}f_k q^k\) with real symmetric coefficients
  and \(f_0=1\). For a polynomial of leading coefficient \(a\), the
  weighted log square integral is \(2\log|a|\) plus the sum over its roots
  \(z\), with multiplicity, of
  \[
    \log\max(1,|z|^2)-2\sum_{k=1}^{18}
     \frac{f_k}{k}\Re\left[\left(\frac{z}{\max(1,|z|^2)}\right)^k\right] .
  \]
  This is the same Fourier identity applied to \(q-z\), with inversion
  outside the disk. In this formula the real part is taken after the
  power. The map in parentheses has Lipschitz constant one, by
  inversion outside the disk and splitting segments at the boundary.
  The first term has Lipschitz constant two. Since \(|f_k|\le1\), the
  whole expression has Lipschitz constant at most 38.
* Approximate root centers are only guesses. At each rational center
  \(w\) and radius \(r=10^{-6}\) the script expands \(P(w+rX)\),
  clearing denominators. On \(|X|=1\), the largest absolute coordinate
  of the linear coefficient must exceed the sum of absolute real and
  imaginary coordinates of all other coefficients. Rouché gives one
  root in that disk. The disks must be disjoint and as numerous as
  the degree. Where repeated roots prevent this, the script splits by
  a polynomial gcd and verifies the proposed factorization by integer
  multiplication before recursing. Evaluating at each center and
  subtracting \(38r\) gives a rigorous lower bound after rounding down.
* For rational \(x\ge1\), remove factors of 2 until \(1\le y<2\).
  For a lower bound on \(\log y\) truncate the positive series
  \(2\sum_{j\ge0}((y-1)/(y+1))^{2j+1}/(2j+1)\) after eleven terms.
  The bounds \(0.693147<\log2<0.693148\) follow by the same series
  with a geometric bound on its tail. Fixed-point floors use scale
  \(10^{10}\).
* At step \(i\) let \(m=\|G^i(J_3)\|_2^2\), a positive integer. Then
  \(2^{i+1}\log M(J_3)\le\log m\le\operatorname{bitlength}(m)\log2\).
  Check \(m\le E^{2^{i+1}}\) for the one-factor bound and use the
  logarithmic estimate for the weighted gap. The two checks can
  succeed at different steps.

Run `python3 -I mixedverify.py extended.jsonl 4` in this directory, or
pass the path to the extended JSONL output of [table.py](table.py).
Four is the optional worker count. The checked distribution by last
Graeffe step, from 0 through 7, is
\((162,4520,5504,9,2,7,1,2)\). The smaller
`python3 -I mixedverify.py certificates.jsonl` run gives
\((11,116,182,8,2,7,1,2)\) on 329 entries.
No sampling, root finder accuracy assumption or estimated Mahler
measure enters either certificate. The optional NumPy files
[mixedopt.py](mixedopt.py) and [mixedsearch.py](mixedsearch.py) record
the search for a density and an exploratory torus and Montesinos screen.

## What the search by products can decide in general

For any collection of knots \(\mathcal A\), put
\(g_K=\log|V_K|^2-\log M(J_3(K))\), with value \(-\infty\) at zeros.
The following conditions are equivalent.

1. There is a probability measure \(\nu\) on the circle satisfying
   \(\int g_K\,d\nu\ge0\) for every \(K\in\mathcal A\).
2. Every connected sum \(P\) from \(\mathcal A\) satisfies
   \(M(J_3(P))\le\|V_P\|_\infty^2\).
3. Every such \(P\) satisfies \(M(J_3(P))\le s(P)E(P)\), where
   \(s(P)\) counts the nonzero coefficients in \(V_P\).

Integration proves 1 implies 2. Cauchy–Schwarz proves 2 implies 3.
Apply 3 to the \(m\)-fold sum of \(P\) and take \(m\)th roots, using
\(s(P^{\#m})\le1+m\operatorname{span} V_P\) and
\(E(P^{\#m})\le\|V_P\|_\infty^{2m}\), to get 2.

To see that 2 implies 1, take any finite list of the continuous
truncations \(g_{K,N}=\max(g_K,-N)\) for positive integers \(N\).
Every nonnegative rational combination of the list has nonnegative
maximum by clearing denominators and applying 2. By uniform
approximation of the coefficients this holds also for nonnegative
real combinations. The compact convex hull of the vectors of values
of the list intersects the closed positive orthant. Otherwise strict
separation would supply a nonnegative linear combination with strictly
negative maximum. Thus some probability measure satisfies the finite
list of integral inequalities. Compactness of probability measures in
the weak topology gives one measure satisfying every such inequality.
Monotone convergence for the truncations after subtraction from upper
bounds yields 1.

Hence failure of this common-measure condition would exhibit an
exponentially growing violation of (Q) under repetitions of a finite
product. Success gives the relaxed estimate in 3 and suffices to force
\(M(J_3)=1\) for Jones units in \(\mathcal A\), since \(M\ge1\) for
nonzero integral polynomials. The entropy and one-factor tests used
above are stronger and do give (Q) in the two stated classes. There is
no construction here of a common measure for all knots.
