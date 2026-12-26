# Independent check of the obstruction for every stack length

**Verdict.** The argument in [cone.md](cone.md) works. Fix the words and
the cup and cap of [Note 08](../jones-moment-08/companions.tex). In a
cyclic product of \(r\ge1\) blocks use any powers \(n_i\in\mathbb Z
\setminus\{0\}\) and any three-braid in each gap, including the closing
gap. Whenever the result is a knot, its wrapping is three and its
satellite on **every** knot companion has Jones polynomial different
from one. No deduction about arbitrary Jones units or the number of
prime units follows. The [target](target.md) at archive revision
`9886e08473f894aaa4a4941c458e15037a510631` remains open.

I checked the reduction in [algebra.md](algebra.md) up to the choice
of gap representatives, the wrapping argument and the all-length
certificate. I reran `python3 -B jones-moment-09/algebra_test.py`
and `python3 -B jones-moment-09/cone.py` from the workspace root and
separately computed the transfer, cone and cable checks with tensors.
The derivative congruence, root-of-unity tests and writhe formula
are unnecessary for this obstruction.

## Transfer and scalar checks

Set \(x=A^{-2}\), \(q=-x^2\). The stripped crossing is \(I+x^s e_i\)
for generator sign \(s=\pm1\). On the one-through space conjugate by
\(\operatorname{diag}(x,1)\), with its inverse on the left. This gives
\[
 U=\begin{pmatrix}q&1\\0&1\end{pmatrix},\qquad
 L=\begin{pmatrix}1&0\\-q&q\end{pmatrix}.
\]
On the initial three-through state the stripped braid \(B=uTu^{-1}\)
acts by \(x^2\). Invertibility permits every integer power. Capping the
first two positions kills that state in the three-through quotient.
Thereafter no product can restore three through strands. Closing the
four remaining Temperley–Lieb diagrams \(e_1,e_2,e_1e_2,e_2e_1\) gives
the coefficients \(\delta,\delta,1,1\) of the core, equal to their
one-through traces, where \(\delta=-x-x^{-1}\).

Consequently the annular bracket is \(A^a f(-A^{-4})z\) for an integer
\(a\), with
\(f(q)=\operatorname{tr}\prod_i M_{n_i}S_i\in\mathbb Z[q^{\pm1}]\).
Here \(S_i\) acts immediately before the corresponding block on
columns. On filling, the framed core evaluates to the companion
bracket up to a framing monomial. Dividing by \(\delta\) once and
correcting writhe gives the satellite polynomial as \(f(-A^{-4})\)
times the normalized companion polynomial times a signed power of \(A\).
A product equal to one in \(\mathbb Z[A^{\pm1}]\) has only signed
monomial factors. Distinct \(q\)-powers give distinct \(A\)-powers.
Thus \(f=\pm q^m\) is necessary, independently of orientation conventions
for the writhe.

The stripped five-site operator \(T\) on one-through states satisfies
\((T-q^2 I)(T-q^4 I)=0\). Interpolation over \(\mathbb Q(q)\) gives
\[
 M_n=q^{2n}\{R+[n]_{q^2}(q^{-2}M_1-R)\},\qquad
 R=M_0=\begin{pmatrix}0&0\\q-1&1\end{pmatrix}.
\]
This formula is regular at \(q=1\) since \([n]_w=(w^n-1)/(w-1)\) is
a Laurent polynomial even for negative integers \(n\).

For an independent calculation I used the cup \(10-x\,01\) and cap
\(01\mapsto1,\ 10\mapsto-x^{-1}\), zero on equal bits. The stripped
positive crossing fixes equal bits and acts by
\[
 01\mapsto(1-x^2)01+x\,10,\qquad 10\mapsto x\,01.
\]
For its inverse exchange \(01,10\) and invert \(x\). These operations
permit exact integer Laurent arithmetic. The following are reproduction
details for the tensor checks.

* Put a 0 on each free end. The word \(B\) sends
  \(000\otimes(10-x\,01)\) to \(x^2\) times itself. On the five
  cup configurations \((12,34),(14,23),(12,45),(23,45),(25,34)\),
  applying \(T^2-(x^4+x^8)T+x^{12}I\) gave zero on every tensor.
  The five tensors are independent since their lexicographically
  largest bit strings are distinct. In the three-through calculation
  any matching with a cap on free inputs kills \(000\).
* For column \(j=1,2\), start with cups \((j,j+1),(4,5)\), apply
  \(B\), and cap positions 1 and 2. Read the coefficients of \(100\)
  and \(001\), dividing the latter by \(-x\). Multiply row \(i\)
  by \(x^{i-j}\) and replace \(x^2\) by \(-q\). In row order the
  Laurent supports were the full intervals
  \([-13,20],[-14,21],[-13,19],[-14,20]\). The empty word gave \(R\).
  The values and derivatives were
  \[
    M_1(1)=\begin{pmatrix}0&0\\98&-293\end{pmatrix},\qquad
    M_1'(1)=\begin{pmatrix}117600&-329280\\80984&-226729\end{pmatrix}.
  \]

## Gap reduction

Let \(e=(0,1)^t,\ h_i=98n_i,\ w_i=(h_i,1-3h_i)\). Interpolation gives
\(M_{n_i}(1)=e w_i\). Hence \(f(1)=\prod_i w_iS_i(1)e\), including
when \(r=1\). For \(|f(1)|=1\) every integral factor must be \(\pm1\).
As \(w_i U(1)^3L(1)^{h_i}=e^t\), the matrix
\((U(1)^3L(1)^{h_i})^{-1}S_i(1)\) has bottom right entry \(\pm1\).
Choosing its overall sign to make this \(+1\), determinant one forces
\[
 \begin{pmatrix}1-jk&j\\-k&1\end{pmatrix}=U(1)^j L(1)^k.
\]

The projective lift is exact. In \(B_3\), \(a=ULU,b=UL\) generate
since \(U=b^{-1}a,\ L=U^{-1}b\), and \(a^2=b^3\) is central.
Modulo this central element words reduce with \(a^2=b^3=1\).
At \(q=1\) their projective maps are \(-1/t,1/(1-t)\).
Every cyclically reduced mixed word can be rotated to start with
\(b^{\pm1}\) and end with \(a\). It maps the positive half-line into
one of \((0,1),(1,\infty)\), a proper subset. Nonidentity one-factor
words are also detected. Thus no additional kernel is possible.
Since \((UL)^3=-q^3 I\), replacing each \(S_i\) by
\(U^3L^{h_i}U^{j_i}L^{k_i}\) changes the trace by a signed monomial.
This preserves both the monomial test and the absolute reciprocal
product. The central braid is pure.

## Reciprocal bounds

At \(q=2,1/2\), factor \(M_n=d_n(M_1+\lambda_nR)\) with
\(d_n=q^{2n-2}[n]_{q^2}\) and
\(\lambda_n=q^2(1/[n]_{q^2}-1)\). For \(n=-m<0\),
\([n]_w=-\sum_{j=1}^m w^{-j}\), so
\(|\lambda_n|\le w(w+1)\le20\) for \(w=q^2\). For \(n>0\)
the bound is \(w\). In both cases the absolute sums at reciprocal
arguments have termwise reciprocal summands. Their product is at
least one, and the monomial factors of \(d_n\) cancel.

If \(j=0\), merge the lower powers, set \(h=0\) and allow all \(k\).
Otherwise relax \(h\) to either tail \(|h|\ge98\). I recomputed the
corner bounds from the tensor \(M_1\) using the following actions on
column coordinates \(X,Y\). With
\((a,b)=(1,q^s)/\max(1,q^s)\), the normalized powers act as
\[
 U^s:(X,Y)\mapsto(bX+(b-a)Y/(q-1),aY),\quad
 L^s:(X,Y)\mapsto(aX,bY+q(a-b)X/(q-1)).
\]
Apply \(L^k,U^j,L^h,U^3\) in that order to \((1,z)\), then
\(M_1+\lambda R\). Use singleton cells from \(-5\) through \(5\)
and tails starting at \(\pm6\) for \(j,k\). Each tail needs its
finite endpoint and its limit. Take both endpoints of the stated
slope interval \(I\) and \(\lambda=\pm20\). Write \((X',Y')\) for
the output and \(m\) for the distance of \(Y'/X'\) from the nearer
endpoint of \(I\), divided by \(|I|\).

| \(q\) | \(I\) | Boxes | Lower bound on \(\min \lvert X'\rvert\) | Exact minimum \(m\) at corners |
| --- | --- | ---: | ---: | ---: |
| \(2\) | \([0.4291,0.4298]\) | 325 | \(50484\) | \(6737885642157494/16861262669997921\) |
| \(1/2\) | \([0.9096,0.9100]\) | 325 | \(557\) | \(571977606775/1436570469621\) |

Every corner slope was inside its interval. The exact minima of
\(|X'|\) agreed with `cone.py`. Within each box \(X'\) has a common
strict sign at the corners. Both coordinates are separately affine
in the segment parameters, slope and \(\lambda\). Multiplying the
two slope inequalities by the signed denominator therefore extends
the bounds to the whole box. Treating \(h,\lambda\) independently
only enlarges the domain.

Use the endpoint columns of the cone as a basis. After choosing the
sign of each factor, both entries in each column exceed one tenth
of their sum, and the sum exceeds \(b=50000\) or \(500\), respectively.
Positive combinations preserve the proportion and each multiplication
increases the column sum by a factor greater than \(b\). Thus each
diagonal entry of the signed product exceeds \(b^r/10\). Undoing
signs leaves the absolute trace unchanged. Undoing the positive braid
normalizations can only increase it. Restoring the \(d_n\)'s at both
arguments gives, **for gaps surviving \(|f(1)|=1\)**,
\[
 |f(2)f(1/2)|>(50000\cdot500)^r/25>1.
\]
The other gaps already fail at one. This exhausts the stipulated
family.

## Wrapping by two independent tests

**Cable.** With \(A=2\) I repeated the tensor calculation on ten bits,
initially \(000000\) followed by nested cups \((7,10),(8,9)\). For
each original crossing use the doubled braid and restore the factor
\(2^{4s}\). After doubled \(u\), write \(v\) for the tensor and \(H\)
for doubled \(T\). Direct successive subtraction gave
\(\prod_{a\in E}(H-2^a I)v=0\), \(E=(0,16,-8,-40)\).
For each \(a\), apply
\(\prod_{b\ne a}(H-2^b I)/(2^a-2^b)\) to \(v\), then doubled
\(u^{-1}\), then the caps at \((2,3),(1,4)\) in original numbering.
The output coefficient of \(000000\) isolates the six-through term.
In units of \(10^{30}\), the four coefficients were exactly zero and
values strictly in \((-19,-18),(19,20),(-2,-1)\), respectively.
I also checked the resulting expression against direct powers
\(n=-2,-1,0,1,2\).

For \(n\ge1\), \(18\cdot2^{16n}>20\cdot2^{-8n}\).
For \(n=-m\le-1\), \(2^{40m}>20\cdot2^{8m}\). The six-through
coefficient is therefore strictly negative for each allowed block.
It multiplies under composition, and a doubled braid has nonzero
top coefficient. Annular closure gives nonzero degree six since a
lower-through diagram closes with fewer than six essential circles.
A meridian intersecting the original knot \(w\) times can be made
to meet its parallel \(2w\) times, with framing twists placed away
from the disk. Thus \(w\ge3\), attained at the seam.

**Twofold lift.** The criterion of [explore.md](explore.md) also
works. For the entire stack let \(P=\prod_i M_{n_i}S_i\). From the
first row of the interpolation and the values above,
\[
 (\det M_n)'(1)=117600n(1-294n)+329280n\cdot98n
              =23520n(5-98n)\ne0 .
\]
Thus \(\det P\ne0\) as a Laurent polynomial by multiplicativity,
without needing to differentiate a product with several vanishing
factors. If wrapping were smaller than three, intersection parity
would make it one. Cutting on a one-point meridian gives a scalar
times a single strand. The longitudinal double cover concatenates
two copies, so its core coefficient is the square of the original
coefficient. Cutting at the three-point seam computes the same
lift of the framed pattern since meridian disks are ambient isotopic.
The original scalar normalization occurs twice and cancels. The
high block vanishes for both the product and its square. This would
give \(\operatorname{tr}(P^2)=(\operatorname{tr}P)^2\), contradicting
\(2\det P\ne0\).

The local-knot argument of Note 08 also extends to the union of
the seam disks. An innermost disk on a minimizing sphere with at
most one puncture has interior disjoint from every seam. Replacement
on its own seam cannot decrease the three punctures by minimal
wrapping. The resulting innermost surgery on that seam can be made
disjoint from the others. Once the local ball misses every seam,
each arc in its block is monotone or has one extremum by purity of
\(uT^nu^{-1}\). The extra braid contributes no extrema. Such an arc
is unknotted in the cut-open ball and cannot have a local summand.
This topological conclusion is independent of the obstruction to a
unit multiplier.
