# Replicating an arbitrary cut of a knot

## Independent proposal before reading the archive

Cut out two short arcs of the input, retain the same two-arc tangle in two boxes, and reconnect their eight ends. Seek a connecting tangle whose bracket pairing on two identical boxes agrees with the square of the original closure. The two boxes have the same coordinates in a two-dimensional skein module. This permits an antisymmetric term in their bilinear pairing that would be forbidden for independent boxes. The proposed extra freedom concerns the external wiring. It could in principle interlace the copies without changing their Jones product. A proof would require a single actual wiring, framing control and a detectable change for the input class.

## Scope and comparison

I used the [frozen baseline](target.md) at 9886e08473f894aaa4a4941c458e15037a510631 plus Notes 08–15. The objective is to start with any nontrivial oriented classical knot $K\subset S^3$ with $V_K=1$ and produce further units with a provable change beyond the known operations. The proposal repeats the quadratic idea in [Note 09](../jones-moment-09/closures.tex#L559), there formulated with an annular output. [Note 10](../jones-moment-10/composition.tex#L1643) already identifies exactly the antisymmetric freedom for ordinary output. Its [unknot test](../jones-moment-10/composition.tex#L1840) shows that a fixed nonsplitting exterior preserving unity on all marked cuts as above would itself furnish a counterexample using prepared cuts of the unknot.

## A necessary linking test for the proposed wiring

Let $H,P$ be the two planar matchings in each slot, with $H$ the original caps. Use the bracket divided by one circle value $d=-A^2-A^{-2}$ on each closed diagram. Then the cap row is $l(P)=1, l(H)=d$. For a fixed exterior $W$, let $F(S,T)$ be its bilinear reduced bracket. The proposed identity is
\[
 F(T,T)=u l(T)^2,\qquad u=\pm A^j.
\]
It suffices for preservation whenever the output is a knot. Restoring writhe gives $V_{W(T,T)}=V_{H(T)}^2$ up to a signed monomial, which is one by value and first derivative at $t=1$. Comparing coefficients gives exactly
\[
 F(P,P)=u,\quad F(H,H)=ud^2,\quad
 F(P,H)+F(H,P)=2ud.
\]
The two mixed values may differ. Here is a test requiring no polynomial computation on $W$.

At $A=-1$ the absolute value for a link with $c$ components is $2^{c-1}$, since crossing changes have no effect and the unlink gives this value. Hence $W(P,P)$ is a knot and $W(H,H)$ has three components. There are no closed exterior components, and at least two arcs run between the slots. Four such arcs would give at most two components after closing. Thus there are two, and the one internal arc in each slot must join an $H$-pair to attain three components. Call the resulting two local circles $X,Y$ and the remaining circle $Z$. They need not be split.

Orient $W(P,P)$ and keep the orientations of the exterior strands for all four closures. This works because in each slot the two ends joined by the internal exterior arc have opposite directions, and hence so do the remaining ends. In particular the writhe is the same in all four diagrams. Since $V_{W(P,P)}=1$, the same common normalization gives $V_{W(H,H)}=d^2$ and the mixed Jones polynomials sum to $2d$, now with $d=-t^{1/2}-t^{-1/2}$.

Write $a=\operatorname{lk}(X,Y), b=\operatorname{lk}(X,Z), c=\operatorname{lk}(Y,Z)$. Then necessarily
\[
                       a=0,\qquad b=-c.
\]
Indeed for an oriented $m$-component link the derivative at one equals $-3(-2)^{m-2}$ times the total pairwise linking number. To see this, differentiate $t^{-1}V_+-tV_-=(t^{1/2}-t^{-1/2})V_0$ at one. The derivative difference is $2(-2)^{m-1}+V_0(1)$, zero at self crossings and $-3(-2)^{m-2}$ at mixed crossings. Changing crossings to an unlink gives the formula, including zero derivative for knots. Since $d'(1)=0$, the three-circle diagram yields $a+b+c=0$. The two mixed diagrams merge $Z$ with one of $X,Y$ along a crossingless band in a slot. Their linking numbers are $a+b$ and $a+c$, giving $2a+b+c=0$. Subtraction proves the test.

One further check concerns exteriors separated by a sphere meeting the strings twice, with one box on each side. Their bilinear form has rank at most one by cutting along that sphere, since the two-ended skein space has dimension one. In the ordered basis $P,H$ the displayed equations give a matrix $u\left(\begin{smallmatrix}1&d+s\\d-s&d^2\end{smallmatrix}\right)$, whose determinant is $u^2s^2$. Thus this simplest geometric construction cannot realize nonzero antisymmetric freedom.

## Decision

The first unsupported inference would be that a formal skew term is realizable by an actual nonsplitting exterior with the required diagonal. No such exterior or alternative input-dependent rule emerged. The linking test only rejects some wirings. It imposes no restriction on arbitrary Jones units, supplies no new operation under [the selection criteria](selection.md), and gives no change to the crossing, rank or prime-count conclusions.
