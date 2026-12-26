# Independent exploration, snapshot 9886e084 plus local Notes 08–16

The target is the implication \(V_K=1\Rightarrow K=U\) for every oriented classical knot, in particular whether the number \(q\) of oriented nontrivial prime exceptions can be finite and positive. I track crossing number, reduced mod-two Khovanov rank, and the prime counting function separately. A counterexample to detection must be nontrivial and an ordinary unit. A counterexample to the dichotomy must also bound the entire prime population.

## Choice before consulting the archive

Cut the knot along a sphere at four points. At generic bracket parameter the two complementary tangle vectors \(v,w\) pair to a unit. Thus the rank-one operator \(v w^*\), with \(w^*\) given by gluing, is idempotent up to an invertible framing factor. Investigate whether recoupling multiple such operators by braids or gluing complementary tangles can realize genuinely new prime units. The naive products alone just give separate closures or connected sums. A secondary direction is to quantify the restrictions on both tangle vectors imposed by this exact integral duality, including at nonsemisimple specializations. Neither direction presumes unity of any cable.

## Candidate restriction after comparison

For every sphere meeting a unit knot in four points let \(T,W\) be the two unmarked tangles. For \(|A|=1\), write \(t=A^{-4}\), \(d=-A^2-A^{-2}\). For the bracket vector \(u=(a,b)^t\) of a tangle in the through and cup-cap basis \(I,E\), put
\[
 G=\begin{pmatrix}d&1\\1&d\end{pmatrix},\qquad H(T)=u^*G u.
\]
This is the reduced bracket of the reflected double, with one circle removed. Reflection conjugates the bracket and cancels any writhe or framing phase. Changing the boundary marking on both copies gives the same double. Equivalently each half twist preserves \(G\), since the opposite crossing is its adjoint under reflected gluing and cancels it. A mirror also preserves \(H\). For any knot gluing of \(T,W\) choose the markings so that its reduced bracket is \(u^tG w\), with \(w\) the vector of \(W\). Its modulus is \(|V_K(t)|\). Taking the determinant of the Gram matrix on \((\bar u,w)\) gives
\[
 H(T)H(W)-|V_K(t)|^2=(d^2-1)|\det(\bar u,w)|^2.
\]
Consequently **every four-point cut of every unit satisfies \(H(T)H(W)\le1\) whenever \(0<d^2<1\)**. Only \(|V_K(t)|\le1\) at the point under consideration is needed. This tests two unmarked pieces against each other before any gluing map is chosen. It also applies inside any connected summand, by Jones multiplicativity and the fact that the only knot Jones polynomial invertible in the Laurent ring is one (value and derivative at one).

## A whole set of gluings forbidden by the inequality

Use vertical stacking, with \(I\) vertical. For a rational tangle \(R\) let \(p(R)=|a(e^{\pi i/4})|\). This is the determinant of its \(E\)-closure since \(d=0\) there. Form each of two tangles by the following steps.

1. Stack two rational tangles with \(p\ge2\).
2. Any number of times, change the boundary marking arbitrarily and stack one further rational tangle with \(p\ge2\).

**No boundary identification between the resulting two tangles can produce a Jones unit knot.** In particular this rules out a cut with such pieces on both sides in any presentation of a hypothetical counterexample. The signs, lengths, interposed boundary maps and final identification are unrestricted. Here is a proof giving one common strict lower estimate for all these maps.

Let \(M\) be the largest \(p\) on either side. Choose \(x=-A^{-4}=e^{i\theta}\) with \(\theta=3/(4M)\), and the fourth root giving \(d=2\sin(\theta/2)>0\). Then \(d\ge7/(10M)\) by \(\sin u\ge u-u^3/6\), and \(v=1-d^2\ge5/6\).

**Rational input estimate.** For each rational factor, \(y=|a(A)|^2\ge (5/6)p^2\). Here are details to keep the required bound uniform in all the twists. In coordinates \((a,A^2 b)\) the two choices of adjacent boundary half twist, one vertical and the other horizontal with opposite crossing, act up to phase by
\[
 U=\begin{pmatrix}1&0\\1&x\end{pmatrix},\qquad
 L=\begin{pmatrix}x^{-1}&1\\0&1\end{pmatrix}.
\]
Indeed vertical multiplication by \(I+A^{-2}E\) gives \(U\) since \(E^2=dE\). Rotating the inverse crossing and interchanging the coordinates in the original basis gives \(L\). At \(x=1\) a rational vector is a primitive integer pair up to phase, by starting with a matching and applying twists. Its ratio determines the marked rational tangle. For this last fact see [Sikora, §2.1 and Corollary 19](https://arxiv.org/pdf/2005.08162#page=15). In that convention the ratio is \(A^{-2}a/b\), with vertical matching indexed by infinity, so it is the first coordinate divided by the second here.

Choose the sign to make the first entry \(p\). Vertical twists reduce the second entry modulo \(p\) to \(r\) with \(0<r<p\) without changing \(|a(A)|\). By subtracting the smaller entry from the larger until \((1,1)\), the maximum falls by at least one per step. Reversing and starting with \(U(1,0)^t\) therefore realizes \((p,r)\) with at most \(p\) positive letters \(U,L\). Classification identifies the result with the adjusted tangle up to framing. The first coordinate is now a Laurent polynomial in \(x\) with nonnegative coefficients summing to \(p\), supported in an interval of length at most \(p\). Indeed each letter increases the joint exponent range of both coordinates by at most one. Rotating the midpoint phase to one shows \(|a(A)|\ge p\cos(3/8)\), and \((1-(3/8)^2/2)^2>5/6\).

**Propagation.** Put \(P=H/d\), \(Y=|a|^2\), \(Z=|a+db|^2\) for any tangle. Then \(d^2P=Z-vY\), and \(Y,Z\) each multiply under stacking by \(E^2=dE\). For a rational tangle \(P=1\) because it is a boundary image of a matching. Thus for the first pair of rational factors
\[
 P=1-v(y_1-1)(y_2-1)\ \le -p_1^2p_2^2/5.
\]
Indeed \(y_i-1\ge(7/12)p_i^2\), and \((5/6)(7/12)^2-1/16>1/5\). A change of marking preserves \(P\). Stacking another rational factor then gives
\[
 P_{\rm new}=P Z_R-vY(y_R-1),\qquad
 Z_R=d^2+v y_R\ge(25/36)p_R^2>1 .
\]
On both sides \(-P\ge16/5\). On the side containing \(M\), \(-P\ge4M^2/5\) whether the largest factor was initial or later. It follows that
\[
 |V_K(-x)|^2\ \ge H(T)H(W)\ \ge
 \frac{49}{100M^2}\frac{16}{5}\frac{4M^2}{5}>1.
\]
All uses of unity precede this calculation. The bound concerns the whole orbit of gluings at a point selected from the constituent fractions alone.

## Tests and limits

Let \(R_j\) be a quarter turn of a vertical two-braid of signed exponent \(j\), and \(T=R_2 R_{-3}\) stacked vertically. Its \(I\)-closure is the unknot. After both boxes are unrotated, their top ends are joined in pairs across the two boxes and so are their bottom ends. Traversing the second box in reverse rotates it by a half turn and adds its signed exponent to the first, yielding the two-braid closure of exponent \(2-3=-1\). Algebraically the \(I\)-closure of a stack is the bilinear \(G\)-pairing, unchanged by exchanging both vectors' coordinates. Thus the ordinary ideal generated by reduced brackets of its closures is the entire Laurent ring.

At \(A=e^{\pi i/4}\), after removing crossing phases, \(R_j=(-ij,1)^t\) in the original basis, so \(p=|j|\) and \(T=(6,i)^t\). A horizontal boundary twist with six negative crossings, taken in the rotated vertical convention, adds \(6i\) times the second entry to the first, giving \((0,i)^t\). Apply this to both copies and quarter-turn one copy. The pairing now has modulus one at \(d=0\), hence determinant one. This is a knot since the two copies after identical twists have the same planar pairing (the original stack has one even and one odd exponent and pairs the two top ends and the two bottom ends, unchanged by six crossings), and rotating one makes the two pairings different. Nevertheless the inequality rejects **every** knot gluing of the two copies. No check against the full [strict comparison](target.md) is claimed.

[Note 11, Theorem 12](../jones-moment-11/approximation.tex#L1268) bounds the number of unit gluings of a fixed pair unless a prime-growth conclusion holds. The present obstruction proves zero for all the indicated pairs without that alternative. [Note 10](../jones-moment-10/composition.tex#L780) uses reflected gluing near a positive definite point. [Trial 26](../../Detection_7/jones-trial-26/forward.md) uses an indefinite Gram determinant for a special braid orbit. Here the input is the two independent reflected doubles of arbitrary unmarked pieces, and the new step for the geometric restriction is the sign and size estimate that persists under unrelated changes of marking at every stage. The initial recoupling idea yielded no operation beyond the overlap with [Note 16](../jones-moment-16/operation.md).

As a numerical check, I used \(B_j=(1,(x^j-1)/d)\), \(R_j=\operatorname{rot}(B_j)\) where rotation swaps entries, and \(T_M=R_{M-1}R_{-M}\) for \(M=3,4,5,10\) at the stated \(\theta\). For all \(-4\le m,n\le4\), the vector \(C=\operatorname{rot}(\operatorname{rot}(T_M B_m) B_n)\) gave \(H(C)=H(T_M)\) and \(|T_M^tG C|^2\ge H(T_M)^2\) to tolerance \(10^{-8}\). At \(M=3\) the latter lower bound was approximately \(24.93017\). The exact general bound above is \(784/625\). These tests only check the conventions.

This is a preliminary candidate for review. There is no reason established here that an arbitrary nontrivial unit must have a cut violating the inequality. Even in a branching decomposition, stacking two already negative pieces instead of appending one rational factor loses the displayed growth estimate. At the level of the two coordinates, \(Z_1=Z_2=0\) gives \(-P_{\rm new}=d^2|P_1P_2|/v\), which can be small. This illustrates a limitation of the estimate. Realizability by such tangles has not been shown. No strict object exclusion against the frozen class, no change in attainable crossing numbers or reduced mod-two ranks, and no change in the bound for the count of oriented prime units through \(N\) crossings follow here. Detection and the possibility \(0<q<\infty\) remain open.
