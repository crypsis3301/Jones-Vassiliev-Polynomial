# Doubling the exterior of an antiparallel strip

**Verdict.** If a nonnugatory antiparallel strip has two distinct Jones-unit fillings, there exists such a family with pairwise distinct nontrivial prime tails and positive rank growth coefficient. This includes the case when the family obtained by the first removal of local knots has constant rank. The hypothesis itself is open.

I used the first proposition and the skein calculation at the beginning of the next proof in [Prime families and equality in the plane bound](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/1cef0bf04425265b9c0c4023190469d831350e9f/Detection_4/02b-primefamilies.tex), together with the polynomial, split-closure and band results in [unrolling.tex](unrolling.tex). I take the earlier proposition and its conclusion about the residual tangle in the proof as inputs.

## Orientation and writhe

After removing the fixed summands, denote the remaining rectangular tangle by \(T\). Its two strings connect the ends in their own rows, the matching \(H\). It has no closed component and no disk separating its two strings. Orient the top string from left to right and the bottom string back. Simultaneous reversal of both orientations leaves the local writhe unchanged. With writhe correction \((-A^3)^{-w(T)}\) absorbed, write the skein as \(xH+yD\), with \(D\) the column matching. The two equations \(x+\delta y=1\) and \((\delta x+y)/\delta=1\) of the earlier proof give \(x=1,\ y=0\). The first uses denominator closure. The second uses the constant coefficient in the antiparallel twist expansion. A nonconstant coefficient would distinguish the two unit indices.

Join two copies of \(T\) horizontally in identical charts, and close the row cyclically with a vertical braid \(D(m)\) of \(2m\) signed crossings, obtaining \(U_m\). The two horizontal strings traverse the copies in opposite directions, and the two braid strands point oppositely. The orientation on each copy of \(T\) therefore agrees with the one used for the skein calculation for every integer \(m\). The resulting diagram is a knot, and all joining arcs are crossingless. The total writhe is the sum of the two local writhes and that of this antiparallel braid. Replacing the two normalized \(T\)'s by \(H\)'s leaves exactly the normalized bracket of the braid capped at top and bottom, an unknot by removing successive curls. Thus \(V_{U_m}=1\), with no residual twist-dependent monomial. At \(m=0\) a sphere across the middle gap gives the connected sum of the two denominator closures. In particular \(h(U_0)=h(Q_0)^2\).

## The splitting sphere test

Replace the braid ball by \(H\). This gives a two-component link \(L\), with one component tracing the upper strings and one tracing the lower strings. Mark both filling arcs. A Conway sphere \(C\) around the first copy meets both components twice. Its complementary ball contains the second copy with four straight collar extensions, up to a boundary reparametrization. Indeed, the two cap arcs simply extend the outer connecting arcs along the corresponding rows. Neither side admits a disk separating the two strings.

Suppose a sphere \(P\) separates the components in the link complement. Minimize \(\#\pi_0(P\cap C)\) over transverse splitting spheres. If a loop bounds a puncture-free disk in \(C\), choose an innermost such disk and surger \(P\) along it, pushing the two capping disks off \(C\). Each resulting sphere meets \(C\) in fewer circles. At least one separates the components, since their sum is homologous to \(P\) modulo two in the complement, so their intersection parities with a path between components add to one. This contradicts minimality.

If intersections remain, an innermost disk on \(P\) is a proper disk in one ball disjoint from the tangle. Each string has its two ends on the same side of the boundary of this disk, by separation in a ball. Both sides contain punctures by the preceding surgery argument. Each contains exactly two, giving a separating disk for the strings. This is impossible. Finally \(P\cap C=\varnothing\) cannot occur because the connected sphere \(C\) meets both components. Thus \(L\) is nonsplit.

## Growth and primality

The two upper and lower caps make \(L\) the horizontal closure of \(T+T\). Replacing them with the braid is a merging band with \(m\) full twists, up to reversing all indices. Hence \(\nu(L)>0\) by split-closure detection, and
\[
  |h(U_m)-2|m|\nu(L)|\le h(Q_0)^2 .
\]
The rank is unbounded. In particular the new antiparallel strip cannot be nugatory. Apply the first proposition again to write \(U_m=J'\#P_m\) with prime tails. Since reduced rank multiplies, \(h(P_m)=h(U_m)/h(J')\) is unbounded. Its own band coefficient is \(\nu(L)/h(J')>0\), by comparing the two limits after division by \(2|m|\). This proves the stated transfer without needing a separate argument that a horizontal sum preserves local unknottedness.

There is also a shortcut to primality if one invokes the covering-piece argument in the following proof of the earlier note. For \(k=2\) the two leaves are the identical irreducible covers with incompressible boundary. At \(m\ne0\) the intervening piece has annular base and one cone of order \(2|m|\), irreducible with incompressible boundary. Gluing gives an irreducible closed cover containing incompressible tori. Thus \(U_m\) itself is a nontrivial prime for every \(m\ne0\). The large leaf indices in that earlier proof are needed for recognizing individual parameters, beyond this irreducibility argument. The transfer above uses only the first proposition.

## Additional candidate for the coefficient

This refinement is separate from the transfer. Suppose the first family has zero coefficient, so its multicurve has only horizontal \(r_1\)'s and horizontal specials. Write \(r\) for the former count and \(a_k\) for the number of specials of length at least \(k\). There is at least one special by [KLMWZ, Theorem 3.1(4b)](https://arxiv.org/pdf/2109.14049v1#page=9). The path calculation suggests
\[
 \mathcal M(L)\cong
 \mathbb F_2[t]^{\,2\sum_k a_k^2}\ \oplus\
 (\mathbb F_2[t]/t)^ {r^2}.
\]
The extra identification to check independently is the pointed gluing complex for two arbitrary balls. Use the two-object algebra \(A=\mathcal B/(G)\) of §4. With the star on the upper gap and the other mark on the adjacent lower gap, the predicted complex is the morphism complex between the reflected first and second marked cubes modulo \(G\), with second dot given by the central black loop \(z_B=S^2_B\), zero on white. At a resolution, equal colors give \(R\) and unequal colors give \(k\). The second dot acts as \(X\) precisely for the black-black pair. Pre- and postcomposition by saddles give quotient and inclusion of \(X\) in these bases. Delooping the extra circles should identify the complexes with their dots. Each cone doubles the resolved cube, cancelling the four copies from the two path splittings.

For this model \(P_1,P_1\) gives one cyclic factor of length one. Mixed pairs remain exact by quantum filtration. For \(Q_n,Q_m\) take \(n\ge m\) by trace duality over the fraction field. White source columns are unchanged. In a black source column write \(\beta_0=S\) in target position zero, \(\beta_i=1\) at black target \(i\), \(X_i=S^2\) there and \(X_{m+1}=S\) at the right end. Then
\[
 d_t\beta_0=X_1,\qquad
 d_t\beta_i=tX_i+X_{i+1},\qquad
 h(X_i)=\sum_{0\le a<i}t^{i-1-a}\beta_a .
\]
This contracts the black column. The only possible differential between surviving white columns must lift through \(n\) black columns. Each lift lowers target index at least once. If \(n>m\), evenness forces \(n\ge m+2\), so nothing survives the lifts. If \(n=m\), only the final white identity in target position \(m+1\) can contribute. Its images are in position one, a boundary, and position zero with coefficient \(mt=0\) from the \(m\) possible extra drops. Thus the free rank is \(2\min(n,m)\), equal to the dimension at zero. Other torsion is excluded by conjugating by \(t^i\) in cohomological degree \(i\) after inverting \(t\), which turns the differential into \(t(d+z_B)\).

A shorter proposed conjugation by \(1+th\), using reverse identities on disjoint adjacent pairs of black vertices, leaves the quadratic term \(t^2hz_B\) in the intertwining identity. It is nonzero on the even black vertices. The column argument avoids that issue.
