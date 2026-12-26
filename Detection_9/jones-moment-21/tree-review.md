# Independent check of the two JSJ bounds

I reviewed [median.md](median.md) against [target.md](target.md) and
[the second manuscript](../jones-moment-20/jones-all-genera.tex), whose
SHA-256 I checked against the full hash beginning `c2e00814`.
**Verdict.** Both bounds follow, with absolute constants, for every
diagram and allowed simultaneous displacement of a nontrivial prime
knot. The counts may even be restricted to nonperipheral members.
I use the manuscript's diagram model, JSJ description and rigidity,
visibility lemma, and invariant composing primitive with its change
formula. This review checks their use in the strengthening of
Proposition 6. It does not establish finiteness of knot types from a
bound on the tree alone or a fixed crossing allowance in the target.

## Aligning the two sides

Work with endpoints of *occurrences* on the abstract disk. Put the
initial leaf of the chosen corner at \(L_0\) by lifting the initial
basing of \(y\). Write \(E(x)\) for the second edge on the geodesic
from \(L_0\) to \(xL_0\) when \(x\notin P\). This edge exists even if
the path has length two. For \(p,p'\in P\) we have
\(E(pxp')=pE(x)\), since \(p\) fixes the first edge. Put
\(p=B_y c B_z^{-1}\), with the direction of \(c\) as in the note.
Following \(B_y c=p B_z\) to the second initial foot makes the other
two leaves \(x_yL_0,p x_zL_0\). The return basings run in a single
plane at each endpoint. Thus no common ending basing is needed.
The paths measure the same triangle as the original disk since the
two tracks of each displacement extend the basings by the inverse
tracks and the truncated arcs give the intervening homotopy.

Measure longitude in turns on the oriented knot. For direct original
basings the total is \(t_y-t_z+d\), with \(0\le t_y,t_z<1\) and
\(|d|\le1\) for the torus strand. This integer has modulus at most one.
For each foot the extended basing differs from the direct one by an
integer of modulus less than two, using the short track of modulus
less than one. This includes a foot on the cut or crossing the cut.
Hence \(p=\lambda^a\mu^b\) has \(|a|\le3\). Meridian adjustments can
affect only \(b\).

For a nonroot center the paths have at least their first two edges
in common. Consequently
\[
                  E(x_y)=\lambda^a\mu^b E(x_z).
\]
Two solutions for \(b\) would make their meridian difference fix
both the first and second edges. The intersection of these edge
stabilizers at the root lift is trivial for a hyperbolic root and
the regular fiber for a Seifert root. The latter has nonzero
longitude coefficient on the exterior boundary, since the knot is
a regular fiber in the cable or torus knot model. The excluded
composing root would invalidate this argument. Thus for each \(a\)
there is at most one solution.

An ordered directed pair equivalence takes the first displaced cut
to the target cut. Forward basings then agree in longitude, since an
orientation preserving map of the knot takes the chosen subinterval
to the corresponding subinterval, including the zero interval.
Transport in the cut meridian circle and the choice of meridian
portions of basings therefore give
\(\alpha(x_e)=\mu^{u_e}x'_e\mu^{v_e}\), with \(\alpha\) fixing
peripheral coordinates. Lifting the JSJ isotopy from the based lift
keeps the same equivariance and the same image of \(L_0\), since the
basepoint track lies in its boundary plane. Composing with
\(\mu^{-u_y}\) aligns the first geodesic and changes the exponent
on the second to \(b+u_z-u_y\). Right factors fix the terminal model
leaf \(L'_0\) before the left translations. Uniqueness gives
\(b+u_z-u_y=b'\) when the recorded \(a\)'s agree. This matches both
geodesics simultaneously, hence the end of their common segment.

This calculation never identifies distinct occurrences of the
same tether upstairs. With equal directed sides and identical
basings, \(a=0\) would force \(b=0\), making two leaves equal and
preventing a nonroot center. For \(a\ne0\) uniqueness still applies.
For reversed sides the second element can be the inverse of the
first, and the transport formula simply interchanges and negates
the two exponents on inversion. Coincident feet need no independent
meridian choices.

## Reusing the distance

The pair and \(a\) determine both the distance \(n\) and the projected
depth up to rooted tree symmetry. These quantities need not be equal.
Visibility therefore bounds the number of distances by \(7b_2\)
and the number of levels by \(1+7b_2\), allowing the root separately.
Once \(n\) is retained, a map matching the directed \(y\)'s alone
matches that vertex of the lifted segment and both adjacent edges
up to one deck translation. A repeated quotient visit causes no
ambiguity. With a directed auxiliary \(w\), comparisons thus cost
at most \(B=7b_2^2\) types via \(((y,w),n)\), or \(B=7b_3\) via
\(((y,z,w),a)\). In the latter case the first two entries recover
\(n\). Repetitions are allowed in both counts.

Choose one parent of maximum child count at each level. For a
hyperbolic parent the code locates a child, hence determines the
parent depth. Equal codes compare children of the same chosen
parent and preserve its directed auxiliary. A new deck correction
can fix a chosen lift of that auxiliary segment pointwise because
the endpoints are ordered. The child correspondence in the
quotient survives this correction. At one fixed visit to the
parent two different cusp points are fixed, even if they project
to the same cusp. In coordinates \(0,\infty\), rigidity and the
torus homology action \(\pm I\) at infinity leave only \(z\mapsto
\pm z\), by the action on two independent translations. These
give at most two images of a fixed source child. Thus the child
count is at most \(2t_V\) with \(\sum t_V\le B\).

For composing pieces each code locates the parent itself. Compare
only codes of the same kind. The symmetry then preserves \(V\)
and takes the relevant entrance or exit label to its counterpart.
It must match the first exit of the directed reference with that
label by order along its path. At every lift the change formula
for \(q\) uses the same sign and potential by deck equivariance.
The first visit enters via \(0\), and between visits the quotient
excursion stays in one component of the tree minus \(V\), so
successive potential terms cancel. The corrections for \(p_i,u_-\)
are both \(\psi(i)-\psi(0)\), including a first turn with empty
prefix and \(i=0\). For \(p_j,u_+\) they are both
\(\psi(j)-\psi(0)\). This includes \(i=j\) and references equal
to the side itself. Each difference is determined up to its own
sign. Counting the two kinds separately gives \(\sum s_V\le2B\).

Independent signs suffice because one fixes an actual expression
for \(q'=(p_i-u_-)-(p_j-u_+)\) per unordered active orbit, then
negates it on reversal. No surface deck element swaps two distinct
cusps, as its square would fix both and the group is torsion free.
Thus even order-two residues give alternating formal columns. Three
turns yield row norm at most six in \(Ay+Lw=u\), where \(L=2r-2\),
\(w\) is integral and \(u\) has entries \(\pm1\). A real solution
to \(Az=u\) would give a finite-support primitive on the piece
cover by assigning the corresponding signed sums to active pairs
and zero elsewhere. Distinct endpoint directions force the path
through the selected lift, giving finite support modulo its
stabilizer. Repeated directions cancel on the other disks. This
contradicts visibility. Thus adjoining \(w\) increases rank from
\(k\) to \(k+1\). In a nonsingular minor replacing \(w\) by \(u\)
multiplies the determinant by \(L\). Expansion and Hadamard give
\(L\le(k+1)6^k\le(s_V+1)6^{s_V}\).

For maximum child counts \(m_d\) at the occupied depths, every
level size is at most \(\prod_d\max(1,m_d)\). The remaining piece
types contribute factors of one.
Consequently \(J\le(1+7b_2)\exp(O(1+b_2+B))\). Using
\(b_\ell\le1+\ell(2\ell)^\ell D_\ell\) and \(b_2\le b_3\)
gives both \(J\le\exp(O(1+D_2^2))\) and
\(J\le\exp(O(1+D_3))\), including the single-root case.
