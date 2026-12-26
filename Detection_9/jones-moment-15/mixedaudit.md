# Review of connected sums, the diagram filter and the certificates

I checked the version of [mixed.md](mixed.md) supplied with
[Experiment 15](target.md), based on parent revision
`9886e08473f894aaa4a4941c458e15037a510631`. I found one minor convention
correction below. The estimates and the common-measure equivalence hold.

* For any nonempty sum of \(n\) nontrivial torus knots, with arbitrary types and
  mirrors, \(M(J_3)\le 30^{n/4}<E\). The displayed lower bound on \(\log E\)
  holds as well.
* For any nonempty sum chosen with repetition and mirrors from the 10,207
  retained rows, \(M(J_3)<E\). For \(n\ge2\) the certified lower bound on
  \(\log(E/M(J_3))\) is \(0.35n-0.63\). The one-factor result is also strict,
  as checked below.

These are separate classes. The estimates leave (Q) for arbitrary knots, Jones
detection of the unknot and the size of a possible prime exceptional set open.

## Analytic checks

For a bounded density \(f\) of mean one and \(U=\prod |V_i|^2\), one has
\(\int U\,d\mu\ge\int_{\{f>0\}}(U/f)f\,d\mu\). Taking logs and applying Jensen
gives precisely the claimed sum of weighted logarithms less a single entropy.
The finitely many logarithmic singularities are integrable against a bounded density.
Reduced Jones polynomials multiply under connected sum by cutting a strand
and composing the scalar endomorphisms of the corresponding simple object
at generic \(q\). Mirrors, sign changes and Laurent shifts preserve all
moduli here. Parseval gives \(E\) from the ordinary coefficient list.

For any collection of knots, the proposed common-measure criterion
has the stated equivalence. Clearing positive rational denominators corresponds
to repeating the respective factors. Truncation from below then only increases
the maximum, which remains nonnegative for real nonnegative coefficients by
uniform approximation. For each finite family of continuous truncations the
convex hull of the value vectors is compact. A strict separator from the
positive orthant would have nonnegative coordinates and strictly negative
maximum on that hull, a contradiction. A point of intersection gives a
finitely supported probability measure. The closed integral constraints
therefore have the finite intersection property on the weakly compact space
of probability measures. Passage to the untruncated functions follows by
monotone convergence after subtraction from finite upper bounds. Conversely,
integration gives the supremum bound. Cauchy–Schwarz gives the support-size
loss, and taking \(m\)-th roots after repetition removes the loss since
\(s(P^{\#m})\le1+m\,\operatorname{span}(V_P)\). Failure indeed gives a
finite \(P\) with \(M(J_3(P))>\|V_P\|_\infty^2\), hence an exponential
violation under repetition. No such \(P\) was identified here.

### Torus knots

In [Garoufalidis, formula (26)](https://guests.mpim-bonn.mpg.de/stavros/publications/printed/the_jones_slopes_of_a_knot.pdf#page=23),
index 1 gives \(A/(1-q^2)\) directly after a monomial shift. At index 2
the numerator over \(1-q^3\), up to a shift, is
\[
 C=1-q^{2a+1}-q^{2b+1}+q^{2c}+q^{ab+c}-q^{ab+c+1}.
\]
Thus \(B=-q^{ab+c+1} C(q^{-1})\). Only the second displayed quotient in
the reviewed text requires inversion with these conventions. This corrects
the wording about the substitution and has no effect on the proof.

Factor \(A=\prod(1-u_j q)\). The first two power sums vanish by Newton's
identities. The triangle bound at \(3/4\) has right side \(999/1024\), so
\(|u_j|<4/3\). In the second cosine moment, reflecting each
\(u_j=e^{t_j+i\phi_j}\) with \(t_j>0\) across the unit circle adds
\((e^{2t_j}-e^{-2t_j})\cos(2\phi_j)/2\) relative to the vanishing
unreflected sum. The mean contributes \(2\sum t_j\), summed over the
same roots, and \(\sum t_j\le\log2\) by Parseval and Jensen. Bounding
\(\sinh(2t_j)\le2t_j\sinh(L)/L\) proves the lower estimate for \(A\).
For \(f=1+\cos(2\theta)\) the denominator contributes \(-1\) before
subtraction, and \(f\log f\) has mean \(1-\log2\), by the first harmonic
of \(\log|1\pm q^2|^2\) in \(2\theta\).

I obtained the same Graeffe expansion by squaring the even and odd parts
separately. Before combining terms the squared mass is 30. The only
same-sign collisions possible among positive entries require \(p=2a\)
or \(p=2b\), since the upper two exponents exceed both middle exponents.
These equations reduce to \((a-1)(b-3)=2\) and \((a-3)(b-1)=2\).
Among negative terms the two possibilities give \(p=2\) or
\((a-3)(b+1)=-2\). Under \(2\le a<b\) this leaves
\((2,5),(3,4),(2,3)\). Direct integer multiplication gave masses
30, 30 and 38 at the first step. The trefoil then gives 1494 and
211318 at steps 2 and 3. Since
\(M(B)^{2^{i+1}}\le\|G^i(B)\|_2^2\), step 3 suffices.

For the constants, the first eleven terms of
\(2\sum_{r\ge0}z^{2r+1}/(2r+1)\) have tail bounded by
\(2z^{23}/(23(1-z^2))\) for \(0<z<1\). Taking \(z=1/3,1/7,1/31\)
gives the needed bounds on \(\log 2,\log(4/3),\log(16/15)\), with
\(\log30=5\log2-\log(16/15)\). At \(x=0.5754\), summing
\(\sinh(x)/x\) through \(x^8/9!\) and bounding the rest by
\(x^{10}/(11!(1-x^2/156))\) gives \(<1.0562\).
This suffices from \(n=5\). For \(n=2,3,4\), the displayed three
coefficients give \(1+n^2+\binom n2^2\) as a lower bound. For \(n=1\)
the two unit coefficients and odd squared mass give \(E\ge3\).

## Input, replay and independent enumeration

The source is the supplied archive of
[KnotInfo's PD enumeration](https://knotinfo.org/homelinks/database_download.php).
Its identification with a complete prime-knot census through 16 crossings
is an external dependency. I checked the diagrams and computations on
the actual archive. I did not re-prove the census classification.

```text
SHA-256
984fea5f1276b4c51e39bc4e70e7d1638a8666503b0e57b5afc26e6f9840e8fb  PD.zip
133cd604989a43f5350621ab79e5c71268561716d67e0e34209b43d903845aba  mixed.md
f8fc5b0a56f986731dd62a093650e3a189186fe1adfebafbc72d8852cfadca5f  energy.cpp
8f6aa5cb8fa8f4418992f80cb31de3eec764f21c9f60cfb2e1a18f04168b39e4  table.py
1573ba5bcde9eecaf780f72b43d9cf00cf0aeec980be74b625cf82109bb1e84f  mixedverify.py
23f6893468d309db2de06e23793b208a4deac9cfd483ff5ea27519679418559d  extended.jsonl
3bf522b631c8d25138d6773cf450ed0111d649c9f0c64beb7e7de3fe326618b5  certificates.jsonl
```

The following replays the supplied programs from this directory with
`PD_ZIP` set to the archive location.

```bash
set -eo pipefail
tmp=$(mktemp -d)
g++ -O3 -mpopcnt -std=c++17 -fopenmp energy.cpp -o "$tmp/energy"
unzip -p "$PD_ZIP" PD_3-16.txt | OMP_NUM_THREADS=8 "$tmp/energy" 175 >"$tmp/hits"
python3 -I table.py 8 <"$tmp/hits" >"$tmp/out"
cmp "$tmp/out" extended.jsonl
python3 -I mixedverify.py "$tmp/out" 8
python3 -I mixedverify.py certificates.jsonl 4
```

The replay regenerated `extended.jsonl` byte for byte. The 329-row file
agrees with the prefix through \(E=21\). All 10,207 retained names are
distinct. The lists contain 9,671 distinct ordered polynomial pairs
before identifying reversals. The counts at crossings 3 through 16 are
\(1,1,2,3,7,19,23,43,86,227,668,1342,2814,4971\).

### Review of the two bracket implementations

Write \(x=A^2,\ d=-x-x^{-1}\). Every partial smoothing has closed
circles and paths pairing the exposed edge ends. Joining two ends in the
same path closes one circle. Otherwise the remaining ends are paired,
with an unseen end serving as its own endpoint. This is exactly the
update in both programs. Reordering affects only the intermediate states.
The ordinary C++ crossing weights \(1,x\) differ from the bracket weights
by a common factor \(A\), allowing a global mirror. Every closed circle
multiplies by \(d\). Division by \(1+x^2\) removes one circle up to a unit.
Keeping every other power converts to \(A^4\), the reciprocal of the
usual variable. The divided coefficients have the correct energy.

For a connected \(m\)-crossing projection each smoothing can increase
the number of components by at most one. A full state therefore has
at most \(m+1\) circles, also bounding the number already closed in
any partial state. In the C++ program \(m\le16\), so unreduced
coefficient mass is at most \(2^{2m+1}\). The nonzero entries have offsets
from 17 in \([-(m+1),2m+1]\). The possibly wider loop indices were
checked by assertions on every update. In the reduced polynomial each
state contributes a shifted signed binomial row of order at most \(m\).
The triangle inequality in coefficient \(\ell^2\) gives
\[
 E\le 4^m\binom{2m}m\le2581620617316925440<2^{63}.
\]
Partial sums of squares are also safe. Each division update subtracts a
quotient coefficient from an original coefficient two positions higher,
well within signed 64-bit arithmetic.

For the cable, the two edge labels reverse in the cyclic orders at
opposite ends. The four specified grid vertices have the same
underpassing direction and connect each pair of parallel strands
straight through the grid. In the bracket convention with circle
\(d\) and empty diagram 1, the third color before reduction is
\(\langle D^2\rangle-1\) up to framing and sign, by
[Kalfagianni and Lee, equations (5) and (6)](https://users.math.msu.edu/users/kalfagia/KaLee.pdf#page=7).
Dividing by its unknot value \(d^2-1\) gives the reduced color.
This justifies the subtraction **before** normalization and the
divisor \(1+x^2+x^4\) up to a unit.

The packed Python evaluation uses \(x=2^{2m+5}\), crossing weights
\(x,x^2\), hence a common factor \(A^{3m}\), and an initial shift
\(x^{m+1}\). Every division by \(x\) for a loop is exact by the circle
bound. In the cable \(4\mid m\), so the subtracted monomial is exactly
\(x^{m+1+3m/2}\). The total absolute coefficient mass including that
subtraction is at most \(2^{2m+1}+1\), below half the base. Signed
digit extraction is therefore unambiguous. The parity and exact
remainder assertions and the check at 1 succeeded on every retained row.

### Independent graph calculations

I separately parsed every input line and checked consecutive zero-based
indices, distinct incident labels at each crossing, two occurrences of
each used label, one component under opposite-end traversal, and
\(n+2\) faces under cyclic traversal at \(n\) crossings. The checkerboard
coloring gives a connected plane graph on the black regions. For a
spanning edge subset \(S\) with \(k(S)\) components including isolated
vertices, the boundary of its regular neighborhood has
\(2k(S)-v+|S|\) circles by Euler characteristic, where \(v\) is its vertex
count. Assign \(s_e=1\) when the black sectors follow PD positions 0 and 2,
and \(-1\) otherwise. Up to a monomial the reduced bracket is
\[
 \sum_S x^{\sum_{e\in S}s_e} d^{2k(S)-v+|S|-1}.
\]
I computed this by deletion and contraction. An ordinary edge contributes
the deletion plus \(x^{s_e}\) times the contraction. A loop gives the
factor \(1+x^{s_e}d=-x^{2s_e}\), and a bridge gives
\(d+x^{s_e}=-x^{-s_e}\) times the contraction. This second calculation
found energies from 3 to 1,393,933 on 1,701,935 diagrams. It recovered
the same indices at \(E\le175\) and exactly the saved ordinary coefficients
on all hits after shift and sign normalization.

I also computed every retained third color independently of the grid
and endpoint code. The doubled diagram has a checkerboard graph with one
vertex for each original face and one for each original crossing. Its
edges are the four incidences at each crossing, with signs \(+,-,+,-\)
in cyclic order starting after PD position 0. The original sectors and
the central square at each crossing are black. Thus \(v=2n+2\), and
there are \(2n\) negative signs. Their common crossing shift \(x^{2n}\)
cancels \(A^{4n}\) exactly. For \(y=x^2\) the polynomial
\[
 C(y)=\sum_S(-1)^{|S|} y^{2n-|S_-|+v-k(S)}(1+y)^{|S|+2k(S)}
    =y^{2n+v/2}(1+y)^v\langle D^2\rangle
\]
follows from the same boundary count, with \(S_-\) the selected
negative edges. I evaluated it by tracking partitions of active graph
vertices. Selection merges components and multiplies by \(-(1+y)\).
Skipping a negative edge multiplies by \(y\). Each forgotten vertex
contributes \(y\), with one such factor per completed component replaced
by \((1+y)^2\). The resulting
\(C-y^{2n+v/2}(1+y)^v\) always agreed up to sign and shift with
\((1+y)^v(1+y+y^2)J_3(y)\) from the saved list. Both a greedy edge order and an order processing each
crossing as a block passed on all 10,207 diagrams. Evaluation at \(y=2^{205}\)
was exact for this comparison. The coefficient mass of \(C\) is at
most \(2^{8n+2v}\le2^{196}\), and every saved third-color coefficient
has magnitude at most 194, so the compared polynomials have unambiguous
balanced digits.

## Weighted certificates

The constant term of \(H^2\) for \(H=2h\) is 384. Direct convolution
gave the following moments of \(f=H^2/384\).
\[
 \int (f,f^2,f^3,f^4)\,d\mu =
 \left(1,\frac{39877}{18432},\frac{18120577}{3145728},
            \frac{44502248449}{2717908992}\right).
\]
The fourth derivative of \(\log y\) is negative. The cubic Taylor
upper bound at 2 times \(y\) extends to zero and yields the stated
entropy bound \(639160425760681/1019215872000000<0.63\).

For the weighted root formula, the mean contribution is
\(\log\max(1,|z|^2)\), globally 2-Lipschitz. Outside the unit circle the
map \(z\mapsto1/\bar z\) scales distances by \(1/(|z||w|)\) on an
exterior pair \(z,w\). It joins continuously to the identity inside.
Splitting a segment at the circle proves the global 1-Lipschitz bound.
The \(k\)-th power has constant \(k\) on the unit disk, so the 18
Fourier terms together contribute at most 36 to the Lipschitz constant.
The error debit of \(38\cdot10^{-6}\) per disk is sufficient.

I checked the program's Horner recurrence for the scaled polynomial and
recomputed the disk tests separately using the program's proposed centers
and factorizations. For degree \(d\), center \((a+ib)/S\) and radius
\(R/S\), the explicit coefficient of \(X^j\) used for this check was
\[
 R^j\sum_{\ell=j}^d p_\ell\binom{\ell}{j}
                (a+ib)^{\ell-j} S^{d-\ell}.
\]
The certified coordinate inequality implies strict Rouché domination
by the linear term. The disjoint disks account for the full degree
within each factor. Integer multiplication checks splits, so overlapping
roots of different factors are counted correctly. The positive series
above and termwise floors after binary scaling give lower bounds, including
negative Fourier terms. For \(J_3\), direct products \(P(q)P(-q)\)
confirmed the even/odd recurrence and all recorded single-factor steps.
At each step the bit-length test bounds \(\log M(J_3)\) from above.

| Final step | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Single-factor test, extended | 2866 | 6187 | 1153 | 1 | 0 | 0 | 0 | 0 |
| Combined tests, extended | 162 | 4520 | 5504 | 9 | 2 | 7 | 1 | 2 |
| Combined tests, smaller file | 11 | 116 | 182 | 8 | 2 | 7 | 1 | 2 |

The separate binomial and fixed-point check reproduced the extended
combined counts. At the first accepted step the smallest certified
weighted gap in this run was \(875108073/2500000000>0.35\), at
`K15n58116`. This is a lower bound from the certificates. The actual
gap could be larger. Jensen with the common density now gives the
product estimate, positive already at \(n=2\).

Four rows attain equality in the first successful single-factor
coefficient comparison, all at step 0. They are `K8n1`, `K16n368468`,
`K15n65023` and `K15n147351`. Each polynomial has distinct nonzero
extreme terms, so its squared modulus has a nonzero outer Fourier
coefficient. Strict Jensen gives \(M(J_3)^2<\|J_3\|_2^2\) on those
rows. All remaining rows had strict coefficient comparisons.

The independent graph and binomial checks used temporary implementations.
The files in this directory suffice for the direct replay above.
