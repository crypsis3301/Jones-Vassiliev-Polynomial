# Audit of the balanced words

I reviewed the candidate in [blank-review.md](blank-review.md) against
[target.md](target.md) at 9886e08473f894aaa4a4941c458e15037a510631.
I checked the three TeX digests against their manifests and used
[I, §§5–6](../prime-jones-distribution/prime-jones-distribution.tex),
[II, §6](../jones-moment-20/jones-all-genera.tex) and
[III, §§1,4](../jones-moment-21/fixed-fields.tex). The geometric checks
below rely on the orbifold splitting, incompressible torus and Smith
theorems in the forms stated in I. This review concerns the candidate
construction and the proposed common polynomial. The order-sensitive
product of arbitrary prime summands is a separate question.

**Conclusion.** The balanced word proof works, including recognition of
both signs. A strengthening uses a multiset containing the same number
of each letter and its mirror. With \(m\ge2\) even and \(L=N-m\) large,
there are at least
\[
 \lambda^L\exp(-O(L^\delta)),\qquad
 \lambda=1/\rho,\quad \delta=\log(\sqrt2)/\log\lambda<1,
\]
oriented prime types through \(N\) sharing a single nonconstant polynomial,
where \(\rho\) is as in the candidate. The implied constant and the threshold
are absolute, independently of \(m\). The polynomial is congruent to one
modulo \((t^m-1)(t-1)^2(t^2+t+1)\). Its span is \(m+n-l\), with \(n\) the
total cost of the letters and \(l\) their number. This lower bound on
\(P_N(S)-U_N\) for the covered tests does not control \(U_N/P_N(S)\)
pointwise.

## Slopes, caps and recognition

For a sign \(s=\pm1\), the unturned letter is the actual row of boxes
\(sa/p,-sb/q\), with \(1<p<q\), \(aq-bp=1\), \(0<a<p,\ 0<b<q\).
In I's coordinates the two relations in the cover give the primitive
integral homology vector
\[
 (f,x_1,x_2,x_0)=(pq,-saq,sbp,-s).
\]
The minors \(pq,aq,bp\) have gcd one. Thus the kernel is \((s,pq)\)
and the fiber is \((1,0)\). A quarter turn sends these to
\((-spq,1),(0,1)\) up to signs. Vertical closure fills the unturned
piece along \((0,1)\). It has zero first homology and the base of the
filled fibration has just two cone points. Splitting between them gives
a genus-one splitting, with meridians meeting once, hence \(S^3\).
I's mod-two formula gives one branch component and the Smith theorem
makes it the unknot. In particular no letter contains a closed component.
Its two strings run through, possibly interchanging the levels. A
non-through pairing would give two components under vertical closure.

In the product cover for the row of turned letters the seam relations
are \(x_i=s_i p_iq_i f_0\), with \(f_0=e\) the central fiber. Each
attached leaf boundary surjects onto the leaf homology, so eliminating
leaf generators leaves precisely these relations. For a balanced row
\(x_0=\sum x_i=0\), and \(f_0\) generates infinite cyclic homology.
The two-component horizontal closure now forces straight pairing by the
mod-two formula. Vertical closure is the connected sum of the individual
vertical closures. The final slot \(R([m])\) has vertical pairing,
cost \(m\), and meridian with coefficients of absolute value 1 on the
fiber and \(m\) on the section. Thus the output is a knot and the
closed cover is an integral homology sphere. The base of the central
piece is a sphere with \(l\) holes and one cone of order \(m\).

For \(l\ge3\), all bases have negative orbifold Euler characteristic,
also for \(p=2,q=3\) and \(m=2\). The free product base groups have
torsion-free finite index kernels under projection to the product
of cone groups, yielding the surface product covers used in I. Hence
the pieces are irreducible with injective boundary. Gluing gives
irreducibility and injective seams, so the resulting cover cannot be
\(S^3\) or a nontrivial connected sum. By I's lifting and Smith argument
the knot is nontrivial and prime.

The star of pillows is the minimal orbifold splitting. Indeed the closed
orbifold is irreducible by the parity and prime-knot argument of I.
The pieces are Seifert by reflection and equivariant filling. The
lifted seams inject, implying injectivity downstairs by the covering
character. There is no complementary product by the boundary counts,
hence no parallelism by the product criterion in I. Any omitted seam
would remain essential in its new piece, precluding atoroidality.
A Seifert structure there would lift to the double cover. Its base is
orientable since a Klein bottle cannot embed in a homology sphere.
The omitted tori can successively be made vertical by the torus theorem
used in I, since each separates and a horizontal torus would have
nonzero algebraic intersection with a fiber. The induced structures
would have matched slopes. Each original piece has regular fiber
subgroup equal to its group center, since its base group has trivial
center. Thus its slope on the injective seam is forced, contradicting
the distance one between the displayed fiber slopes. Orbifold
uniqueness now identifies the pillows up to isotopy.

Only the central vertex has valence \(l\). In its quotient there are
two singular arcs across each successive gap, and the closing slot
joins each end pillow to itself. Removing loops and multiplicities
leaves a path. Each leaf recovers \(p,q\) as the orders of the maximal
finite subgroups up to conjugacy in \(C_p*C_q\), the quotient by the
center. For the sign, orient each seam from the leaf side. The ordered
unoriented lines of central and leaf fibers admit a basis with a
prescribed orientation, unique up to simultaneous negation. The kernel
line has coordinate ratio \(-s pq\) in the model basis. The orientation
of this model basis is constant across all slots since their boundary
charts are translates. Mirroring changes the tangle inside the fixed
chart. An orientation-preserving output equivalence lifts with the
same orientation and respects both labeled lines. It cannot change
their relative signs. Each type therefore accounts for at most two
signed words by path reversal, even if one orientation per output is
chosen arbitrarily.

## Exact bracket and span for every mirror-balanced multiset

The vertical caps orient the stack with opposite directions at the two
left endpoints. This propagates through each through pairing, including
a diagonal pairing, hence the orientations extend to the individual
vertical caps. Each cap closure is a knot, so its orientation is unique
up to simultaneous reversal of both arcs, which preserves writhe.
Thus the normalized coefficient of \(I\) multiplies and depends only
on the multiset. Write the normalized relative bracket of the stack
as \(\alpha I+\beta e\). We have \(\alpha+d\beta=1\) by vertical closure.

Put \(y=-A^{-4}=-t\), \(d=-A^2-A^{-2}\). The closing slot carries
antiparallel strands in the twist region since one endpoint on its
top edge enters and one leaves. Its writhe is \(-m\), and
\([m]=A^m(I+(y^m-1)e/d)\). Turning and normalizing gives
\(y^{-m}(e+(y^m-1)I/d)\). The numerator trace on \(I,e\) is \(d,1\),
respectively. Thus for \(m\) even
\[
 V=t^{-m}+(1-t^{-m})(\alpha+\beta/d)
   =1+(1-t^{-m})\frac{d^2-1}{d^2}(\alpha-1).
\]

Here is a direct width calculation that removes any need for a special
prefix. A positive rational box of Euclidean cost \(h\) has bracket
up to a signed monomial in \(A\) of the form \(u(y)I+A^{-2}v(y)e\).
Start at fraction \(1\) with \((u,v)=(1,1)\). The two moves
\[
 x\mapsto x+1,\qquad x\mapsto x/(1+x)
\]
act on the pair by
\[
 (u,v)\mapsto(u,u+yv),\qquad (u,v)\mapsto(u+yv,yv).
\]
The latter is the quarter-turn conjugate of a negative twist. The
inverse moves are the subtractive Euclidean algorithm, so each forward
move adds one to the cost. Inductively \(u(0)=1\), \(v\) is monic of
degree \(h-1\), and \(\deg u\le h-1\). A proper positive fraction ends
with the second move, so \(u-v\) has constant term one and degree at
most \(h-2\).

Let \((u,v),(U,V_0)\) be the pairs of \(a/p,b/q\), of costs \(h,k\).
Use a star for \(y\mapsto y^{-1}\). The vertical coefficient of the
unturned positive letter, up to a monomial, is
\[
       v(U^*-V_0^*)-y^{-1}(u-v)V_0^* .
\]
Indeed the three contributions before collecting are
\(A^{-2}vU^*+A^2uV_0^*+d vV_0^*\). The first term of the collected
expression has unique top degree \(h-1\) with coefficient one, and the
second has unique bottom degree \(-k\) with coefficient minus one.
The intervening bounds are \(2-k\) from below for the first and
\(h-3\) from above for the second. Turning makes this the horizontal
coefficient. Each mirror pair cancels all writhe and monomial factors
and contributes a reciprocal Laurent polynomial in \(t\) with extreme
degrees \(\pm(h+k-1)\). Thus \(\alpha\) has extreme degrees
\(\pm(n-l)/2\), where \(n\) is total letter cost and \(l\) is length.

At \(t=-1\), \(d=0\) and \(\alpha=1\) by the cap. Reciprocity gives
\(\alpha'(-1)=0\). Hence \(d^2=(1+t)^2/t\) divides \(\alpha-1\) in
the integral Laurent ring. The exact formula and \(V'(1)=0\) from I
give \(\alpha(1)=1\). Reciprocity again gives a double root of
\(\alpha-1\) there. Since \(d^2-1=(t^2+t+1)/t\), this proves the
claimed product congruence. The ratio \((d^2-1)/d^2\) tends to one
at zero and infinity, so the extremes of \(V\) are
\(-m-(n-l)/2,(n-l)/2\). The span is exactly \(m+n-l\).
In particular the ordinary crossing bound for Jones span gives
\(c(K)\ge m+n-l\).

For \(j\) of each sign of \((2,3)\), the positive letter before writhe
normalization has horizontal coefficient
\(a(A)=-A^7-A^{-5}+A^{-9}\), from the vertical coefficient of
\(R([-2])+R([3])\). Then
\[
 \alpha=(a(A)a(A^{-1}))^j
 =\big(3+t^3+t^{-3}-t-t^{-1}-t^4-t^{-4}\big)^j .
\]
The cost is \(m+10j\) and span \(m+8j\). For the geometric argument
above use \(j\ge2\).

## Threshold and counting

The candidate's letter series is correct. For \(q=jp+w\) with
\(j\ge1,\ 0<w<p\), the residues \(a,b\) are \(w^{-1}\bmod p\)
and \(-p^{-1}\bmod q\). Subtractive Euclidean cost is invariant
under complement and inversion modulo the denominator. For inversion,
transpose the continued-fraction matrix product for the reciprocal
fraction. The new denominator is the inverse up to sign by the
determinant, and reversing digits preserves their sum even with a
terminal one. Thus the box costs are \(h=L(w,p)\) and \(h+j\).
There are \(2^{h-2}\) choices of \(w,p\) by positive compositions
ending in a digit at least two. Including both signs gives
\[
 B(z)=\sum_{h\ge2,j\ge1}2^{h-1} z^{2h+j}
     =2z^5/((1-2z^2)(1-z)).
\]
It is strictly increasing from zero to infinity before \(1/\sqrt2\).
In particular \(b_k=[z^k]B(z)=O((\sqrt2)^k)\).

For the candidate's simpler fixed-base result, truncate symmetrically
as proposed, with costs five and six present. The word recurrence
gives the stated exponential lower bound by induction after an initial
window of positive counts. Partition by signed multiplicities, with
at most \((n+1)^d\) classes for alphabet size \(d\) at cost \(n\).
Concatenate any member of a largest class with the mirror of any
member of that class. The split after cost \(n\) is unique, and every
result has the same mirror-balanced composition. The fixed prefix
is unnecessary. Taking \(n=\lfloor L/2\rfloor\) leaves at most one
unused crossing, with polynomial losses absorbed by the strict
exponential slack. This yields the claimed uniform threshold.

For the stronger rate above, index signed letters by \(i\) with cost
\(c_i\), and put \(p_i=\rho^{c_i}\), \(\mu=\sum c_i p_i<\infty\).
Thus \(\sum p_i=1\). Increase \(x\) to the first jump at which
\(F(x)=\sum_i c_i\lfloor xp_i\rfloor\) exceeds \(L\). Only finitely many
terms contribute on each bounded interval, and \(F(x)\sim\mu x\)
by dominated convergence, hence \(x\asymp L\). Start with the counts
just before the jump and add the jumping pairs of mirror letters,
one pair at a time until the next pair would exceed \(L\). All
jumping letters cost at most \(H=\lfloor\log_\lambda x\rfloor\).
The resulting counts \(k_i\) have
\[
 L-2H<n=\sum c_i k_i\le L,\qquad
 0\le xp_i-k_i\le1,\qquad l=\sum k_i=x-O(x^\delta).
\]
The last bound follows by summing \(b_k\) through \(H\) and
\(x b_k\rho^k\) above \(H\), both \(O(x^\delta)\). Likewise
\[
 \sum_i\log(1+k_i)
 \ll\sum_{k\le H}(\sqrt2)^k(1+H-k)=O(x^\delta).
\]
Stirling's formula and \(k_i\le x\rho^{c_i}\) give
\[
 \log\frac{l!}{\prod_i k_i!}
 \ge n\log\lambda+l\log(l/x)-O(x^\delta)
 \ge L\log\lambda-O(L^\delta).
\]
All permutations have one common polynomial. Reversal costs at most
a factor two. This rate approaches the full alphabet's exponential
constant, itself an upper bound for the word growth rate by
\(\sum_{r\ge0}B(z)^r<\infty\) for every \(0<z<\rho\). A higher base
would require a further construction or crossing savings.
