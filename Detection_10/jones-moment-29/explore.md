# Round 29, independent exploration

The target from `target.md` is the implication from the Laurent identity
\(V_K=1\) to isotopic triviality for every classical knot in the three-sphere.
Starting snapshot 86ed3865ded031693776f7a9decb3c9e98f73b95 and prototype
through Note 28. This opening records my approach before archive comparison.

My first proposal is to promote a scalar identity to an operator identity
in the Temperley–Lieb category. A \(b\)-bridge presentation with normalized
vacuum vector \(u\) gives a matrix coefficient with modulus
\(d^{1-b}|V_K|\) at unitary levels, where \(d=2\cos(\pi/r)\).
Thus for \(b>1\) and \(d>1\) the desired value is strictly inside the
unit disk. A saturation argument would need a further construction.

I am looking for a construction of a larger tangle which tests the
vacuum channel, interacts with an auxiliary strand conditional on that
channel, and only uses the knot through that one matrix coefficient.
If this makes the scalar assumption give a generically invisible
nonlocal tangle, one might try to propagate exceptions to infinitely
many prime examples or use a faithful representation. In the two-strand
version cutting a knot gives one known eigenvalue and a free second
eigenvalue. A crossing around the entire pair is blind to the vacuum
channel and acts on its complement, the wrong conditional operation.
I will test whether identities in larger tangle algebras can reverse
this and whether the invisible-tangle conclusion suffices.

## A scalar criterion for a kernel of the full braid representation

This is a self-reviewed reduction for a braid construction. It does
not supply a detection proof. I use the generic conventions of
[Note 15A](../../Detection_9/jones-moment-15/matrices15.tex), including its ribbon
twist and capping formulas.

Let \(R\) be the generic braid action on \(X_1^{\otimes n}\), with
\(X_j\) the simple of highest weight \(j\), and let \(T_l\) denote
the full twist on \(l\) strands. Use the unnormalized quantum trace,
so that \(\operatorname{Tr}_q(1)=d^n\) with \(d=v^2+v^{-2}\).
A braid generator acts by \(v\) on \(X_2\) and \(-v^{-3}\) on
\(X_0\). Put \(B(\beta)=v^{-\mathrm{wr}(\beta)}R(\beta)\).
This action fixes the top \(X_n\). Choose any even \(k\), \(2\le k\le n\).
Let \(P\) project to the total \(X_0\) channel of the first \(k\)
strands, tensored with the identity on all others. There is also the
option to replace \(P\) by any orthogonal subprojection \(P'\le P\)
defined generically over the rational function field. Orthogonality
uses the unitary Temperley–Lieb form on the multiplicity spaces,
so that the involution sends \(v\) to \(v^{-1}\). In particular one
may choose the projection onto any one normalized cup matching of those
\(k\) strands, tensored with identity.

**Proposition.** Fix \(4\le k\le n\) even and such a \(P'\) (including
\(P\) itself). Nontrivial kernel of \(R\) on \(B_n\) is equivalent to
existence of a nonidentity braid \(\beta\) for which
\[
 \operatorname{Tr}_q((1-P')B(\beta))=\operatorname{Tr}_q(1-P').       \tag{1}
\]
For \(k=2\) and \(P'=P\), the exceptional braids one must exclude
from the test are exactly the powers of the first half twist. In
either case (1) can be relaxed to equality of the two squared moduli
with the indicated involution.

*Trace step.* In every multiplicity space use the usual orthogonal
fusion paths. At \(v=1\) the form is positive definite, since it is
the ordinary tensor product form on the classical compact
\(\mathrm{SU}(2)\) multiplicity spaces. For a direct construction,
take invariant cup tensors and the projections obtained by successively
removing traces (Jones–Wenzl projections). These have no pole at one
since their denominators are quantum integers nonzero there. Reflection
of the diagrams gives their Gram entries, which specialize to the
ordinary ones. Thus for fixed \(n\) positivity persists on an open
unit-circle arc near one. The quantum dimensions \([j+1]\) are also
strictly positive there. Braiding is unitary on these forms by the
crossing formula and reflection, and the rescaling of \(B\) is a phase.
Ignore any poles of \(P'\).

The left trace is the sum of \([j+1](e,B(\beta)e)\) over orthonormal
bases \(e\) of the complement of \(P'\) in the multiplicity spaces.
The triangle bound is the right side, and equality of moduli forces
every \(e\) to have a common phase as eigenvalue. This phase is one
by the top \(X_n\). By unitarity both off-diagonal blocks vanish.
Since this holds on an arc, the following identity is generic,
\[
 B(\beta)-1=P'(B(\beta)-1)P'=P(B(\beta)-1)P.                       \tag{2}
\]
The converse is immediate for the first equality in (2).

*Geometric step.* Suppose the full linear representation \(R\) has
trivial kernel. Every braid whose operator commutes with \(B(\beta)\)
then commutes with \(\beta\) geometrically, by taking a commutator.
Write \(D\) for the disk enclosing the distinguished \(k\) points.
The following full twists preserve \(P\) and are scalar on its range.

1. The twist on \(D\).
2. The twist about any curve in \(D\) enclosing \(k-1\) of its
   points, when \(k\ge4\). Indeed the \(k-1\) points must have total
   label 1 to give label 0 on adding the last point.
3. The twist about any curve containing \(D\) together with exactly
   one further point. The total label there is again 1.

For these assertions the twist on \(l\) points with total label \(j\)
acts by \(v^{j(j+2)-3l}\). Conjugation by a braid inside \(D\) or
by moving the outside points while keeping \(D\) as a disk gives
the indicated choices of curves. By (2) all these operators commute
with \(B(\beta)\). Thus \(\beta\) fixes every indicated essential
curve. Here we use conjugacy of Dehn twists and uniqueness of the
twisting curve. Two different essential curves give different twists,
as seen on either curve if they intersect, and on a transverse test
curve avoiding the other if they are disjoint.

In particular \(\beta\) preserves \(D\), with the whole disk case
understood. Its internal braid is central in \(B_k\). Indeed cap
the boundary of \(D\) by a point \(\infty\). The second family now
fixes each arc from \(\infty\) to any of the \(k\) points, by the
uniqueness of a joining arc in a twice-marked disk. Choose a disjoint
star of these arcs. The marked points are fixed individually and the
arcs can be fixed simultaneously by isotopy (cut successively along
the edges, removing bigons). The complement is a disk, so the class
on this sphere is trivial. For \(k=2\) the inside group is already
cyclic.

For the exterior collapse \(D\) to a marked point \(p\), and cap the
outer boundary at infinity. With \(m=n-k\ge2\), the third family gives
the analogous star from \(p\) to the \(m\) outside points. Its complement
is a disk containing the single marked point at infinity, whose
mapping class group relative to its boundary is trivial. For \(m=1\)
the exterior after collapsing \(D\) is a pure two-braid, a full twist
power. When \(m=0\) no exterior is needed.

The kernel of capping a boundary by a marked disk is generated by the
boundary twist, as used in [Note 15A, § on Brunnian braids](../../Detection_9/jones-moment-15/matrices15.tex).
Thus the exterior full twist is realized by a power of \(T_n\),
up to a twist on \(D\), which can be moved inside. We have proved
\[
 \beta=T_n^a T_k^b\quad(k\ge4),\qquad
 \beta=T_n^a\sigma_1^b\quad(k=2)
\]
with \(a=0\) if \(k=n\). For \(m>0\) restrict to label \(k\) inside
and label \(m\) outside. Overall labels \(n,n-2\) both occur, both
off \(P\). By (2) their eigenvalue ratio \(v^{4na}\) is one, so
\(a=0\). For \(k\ge4\) the same comparison of labels \(k,k-2\)
inside gives \(b=0\). For \(k=2\) each \(\sigma_1^b\) does satisfy
(1) with \(P'=P\).

Conversely \(R(\beta)=1\) forces writhe zero by the top channel and
therefore implies (1). No nonzero power of \(\sigma_1\) has writhe
zero. This proves the proposition.

## One ordinary knot testing an arbitrary braid kernel element

There is a simpler way to test the whole kernel with a single ordinary
knot of **quadratic** diagram cost even when the width varies. This
uses the separation idea of [Note 10](../../Detection_9/jones-moment-10/composition.tex).
Here all seams have the same parameter, avoiding the rapidly growing
separation constants for independently variable seams.

Given a pure \(n\)-braid \(\beta\) of word length \(L\), \(n\ge2\),
choose an odd positive \(M> 4L+12n\). Form the ordinary closure of
\(\beta T_1\cdots T_{n-1}\) where \(T_i\) is a quarter turn of the
two-strand \(M\)-crossing positive twist on positions \(i,i+1\).
These are tangle insertions, with no claim they are braids. Each
has transposition pairing and no closed component, giving a knot
\(K_M\). Then
\[
                     V_{K_M}=1 \iff R(\beta)=1 .
\]

Indeed use the bracket \(d=-A^2-A^{-2}\), generators
\(A I+A^{-1}E_i\), \(E_i^2=dE_i\), and the unreduced trace
of planar closure with each loop worth \(d\). On rotating the twist,
the coefficients of \(I,E_i\) interchange. Thus after a common
monomial \((-A^{-3})^M\) is removed one has
\[
 T_i=\frac{1}{d}\big(I+x(dE_i-I)\big),\qquad x=(-A^4)^M .
\]
Write \(U\) for the bracket operator of \(\beta\). Put
\[
 F(X)=\operatorname{Tr}\left(U\prod_{i=1}^{n-1}
                (I+X(dE_i-I))\right).
\]
Every coefficient has \(A\)-degrees in \([-D,D]\) for
\(D=3L+6n\). Crossing resolutions cost \(L\) in degree, at most
\(n-1\) explicit loop factors are present and closure creates at
most \(n+L+n-1\) circles, since each reconnection changes the number
by at most one. Thus the successive nonzero coefficient blocks
of \(F(x)\) have gaps at least \(4M-2D>4n\). Its constant block is
\(\operatorname{Tr}(U)\), nonzero by the ordinary permutation action
at \(A=\mathrm i\) up to phases. If \(V_{K_M}=1\), then \(F(x)\)
is a signed monomial times \(d^n\), from the \(n-1\) denominators
and one unknot normalization. It has span \(4n\). Only the constant
block survives, so \(\operatorname{Tr}(U)\) itself is a signed
monomial times \(d^n\).

The trace step above with no projection now makes \(U\) scalar.
Indeed the crossing and loop conventions agree up to phases and
signs with the ribbon calculation, or one can take \(A=\mathrm i v\)
and use positive loop value \(v^2+v^{-2}\). The ratio of the
eigenvalues of a generator in the two channels is \(-v^{-4}\).
Consequently \(B(\beta)=1\). On the whole tensor space the determinant
of each rescaled generator is \((-v^{-4})^{2^{n-2}}\), so the
writhe is zero, giving the asserted linear kernel. Conversely such
a kernel makes the evaluation the same as for the identity braid.
There the seams close as a connected sum of the individual ordinary
closures, all unknots by the rotated two-strand cap. Equivalently
partial trace of each \(T_i\) on its last strand gives identity up
to phase. Thus the Jones polynomial is a monomial and is one.

This last reduction is self-reviewed, including the degree bound
and the constant term. No assertion of nontriviality of \(K_M\)
is needed. A nonidentity pure input passing this single ordinary
knot test implies the exponential prime consequences of
[Note 15A, Theorem 2](../../Detection_9/jones-moment-15/matrices15.tex).
Neither reduction turns the given value on an arbitrary knot into
the value on this new knot. For instance the two-strand word
\(\sigma_1^{-2}\) closed with \(\sigma_1\) is an unknot, whereas
that pure word fails the rotated long-twist test. There is no argument
here that a hypothetical nontrivial exception can be presented with
the long seams. Detection, finiteness, and strict comparison under
Note 14 remain unresolved.
