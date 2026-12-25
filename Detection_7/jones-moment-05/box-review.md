# Review of the eight-index block

I checked the proposed supplement against `target.md`, the local `pairing.tex` §§1–3 and 15 and `Detection_5/jones-widths.tex` §§1, 10 and 13 at the supplied baseline `1cef0bf04425265b9c0c4023190469d831350e9f`. The formal claim holds. The block already occurs as the correction term \((1+x)N_0B_1\) in §10. The application here records its whole-bar pairing and the behavior under powers.

## Direct verification

Take a free index at the origin and \(m\ge 0\) disjoint copies of the eight indices
\[
   (i,j)=(a+b+3c,a+2c),\qquad a,b,c\in\{0,1\}.
\]
Indices retain their labels even when coordinates coincide. Write \(A,B,C\) for raising the respective bit, with value zero if already raised or on the free index.

* The reduced formal differential \(HA\) over \(\mathbb F_2[H]\) has degree \((1,0)\) since \(H\) has degree \((0,-1)\). Each copy gives four length-one bars, with starts \((b+3c,2c)\). Flipping \(b\) is a fixed-point-free involution on starts at distance one, pairing their ends too.
* The independent transfer \(N=C\) over \(\mathbb F_2[W]\) has jump \((3,2)\) with exponent zero, so in \((d,p)=(j-i,j\bmod 2)\) its degree is \((-1,0)\). Lowering \(c\) on each copy gives a homotopy \(s\) of degree \((1,0)\) with \(Ns+sN=1\) there. Thus the transfer retracts onto the free origin.
* On the common labelled basis after extension to \(\mathbb F_2[H,W]\), the three raising maps square to zero and commute since they act on different bits. This also holds for \(HA,B,N\). In characteristic two their sums square to zero. The grading claims refer to the separate complexes. There is no geometric identification of these operators or of the two variables.

The mod-\(H\) dimension is \(h=1+8m\). Direct counting gives
\[
 P_0=1+m(1+x)(1+xz)(1+x^3z^2),\qquad P_t=1\ (t\ge1).
\]
Hence every \(V_t=1\). The free rank over each polynomial ring remains one. For each \(n\ge1\) the tensor power has \(P_t^{\,n}\) at cutoff \(t\), with \((h^n-1)/2\) bars of length one. The starts have polynomial
\[
   m(1+x)(1+x^3z^2)\sum_{k=0}^{n-1}P_0^k.
\]
Indeed one chooses the first nonfree factor for the distinguished shortest bar and any endpoints or free letters after it. Flip its \(b\) bit, leaving all later choices fixed. This pairs every bar at distance exactly one, including when equal-length factors tie. In the separate transfer tensor power, split by the positions of the occupied blocks. On each nonempty choice apply \(s\) to the first occupied factor. Cross terms cancel in characteristic two, leaving only the all-free summand in homology. The tensor differentials in the original basis retain their jumps and commutation.

## Scope and a stronger choice of initial data

The first invalid inference would be to use the free-origin model as the data of a nontrivial knot under the marked comparison. Reduction of the transfer modulo \(W\) leaves homology of rank one at \((d,p)=(0,0)\). Thus the corresponding hat Floer rank would be one, the unknot case, inconsistent with \(h>1\). The standalone example tests precisely the formal completion conditions in §1.

To retain the nontrivial Floer input of §13, start with its free origin and two copies of the eight labels
\[
         (i,j)=(-2+a+b+3c,-2+a+3c).
\]
Here \(d=-b\). Use \(HA\) and \(WC\), the latter with jump \((3,3)\) and exponent one. This is exactly the two copies of rows \(-2,-1,1,2\) at each level \(0,-1\) in §13. There are two linear arrows in each parity direction per level, as required by the Floer calculation there. I use that section's identification of this input with the Whitehead double's equal-variable complex. The arrows commute and flipping \(b\) again pairs the bars at distance one. Each copy contributes
\(x^{-2}z^{-2}(1+x)(1+xz)(1+x^3z^3)\)
to \(P_0\), hence zero to \(V_0\).

Now append \(m\) original contractible blocks, with no new free origins. This gives \(h=17+8m\), still all lengths one, every \(V_t=1\), and the same proof pairs all bars in every power. The new blocks leave the rank-17 Floer input unchanged up to graded chain homotopy. In powers any tensor summand involving one of the added blocks contracts on its first such factor. This argument needs only the contractibility of the additions, since the original \(WC\) pairs have positive length.

Neither construction supplies a common knot diagram or a crossing number. The exponent-one bars satisfy the numerical length bound in `jones-moment-04/cuts.tex` Theorem 1 for any positive crossing budget. This gives no bound on multiplicity for actual knots with \(V_K=1\) and does not settle the uniform sublinear target.
