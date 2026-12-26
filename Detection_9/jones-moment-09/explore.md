# Independent approach before comparison

Starting point is jones-moment-08/target.md and revision 9886e08 of the adjacent archive. I seek to rule out 0 < p < infinity for the number of oriented nontrivial prime Jones units by a prime construction from a single Jones unit. My first ideas are universal solid-torus winding-one satellites admitting a trivial annular skein, genus-two mutation of a composite, and a two-port tangle circuit. The first seems to require violating skein detection of geometric wrapping. The second faces the fact that the involution preserves compressing disk boundaries up to isotopy. For the third, cutting K twice gives a two-strand Temperley–Lieb element with one closure 1, the other closure arbitrary. A homogeneous degree n circuit in n copies with resulting value 1 independent of the latter coordinate necessarily equals the nth power of the first closure by homogeneity. This identifies why this naïve approach seeks a universal prime representation of a composite Jones polynomial. I will compare this with the archive and look for nonhomogeneous substitutions and independent obstructions.

## Comparison and change of direction

The repeated-input obstruction already appears more strongly in [Moment 02](../../Detection_7/jones-moment-02/tangle.md). [Moment 08](../jones-moment-08/fresh-wrap.md) gives a genuine pattern of wrapping three and annular degree one, with Jones multiplier of span 32. I considered every possible three-braid return of its cut tangle and general six-ended tangles. The results below are candidate proofs and an exact computation for the previous tangle. There is no assumption that an arbitrary unit arises as one of these closures.

## The matrix setting

Work in the framed bracket over the rational function field in $A$. Put $x=A^{-2}$, $q=-x^2=-t$, and $d=-x-x^{-1}$. For a three-input three-output tangle $D$ let $\alpha$ denote its three-through coefficient and $M$ its two-by-two action on the one-cup states. The columns are the images of a top cup at positions 1,2 and at positions 2,3. In these coordinates the turnbacks $e_1,e_2$ have matrices
$$
\begin{pmatrix}d&1\\0&0\end{pmatrix},\qquad
\begin{pmatrix}0&0\\1&d\end{pmatrix}.
$$
Act on both matrices by $M\mapsto \operatorname{diag}(x,1)^{-1}M\operatorname{diag}(x,1)$. Remove the common powers $A^{\pm1}$ from positive and negative crossings. The braids $\sigma_1$ and $\sigma_2^{-1}$ are now
$$
T=\begin{pmatrix}q&1\\0&1\end{pmatrix},\qquad
R=\begin{pmatrix}1&0\\1&q^{-1}\end{pmatrix}.
$$
They have three-through coefficient 1. The normalized $M$ and $\alpha$ of a general tangle can share a further scalar $x^\epsilon$, $\epsilon\in\{0,1\}$, to give entries in $\mathbb Z[q,q^{-1}]$. To see this, each $e_i$ in the changed basis has odd Laurent parity in $x$. A smoothing gives one of $I,e_1,e_2,e_1e_2,e_2e_1$ times a loop power $d^s$. The number of circles after ordinary braid closure is $s+3$ minus the length of the indicated word. Every change of a smoothing changes this count by one and changes the parity of the crossing weight. This proves common parity, including the diagonal high coefficient. We retain this choice of normalization in $M,\alpha$. Removing any of the stated scalar powers preserves the monomial test.

The ordinary annular closure of the tangle has framed bracket, up to these scalars,
$$
\alpha(z^3-2z)+\operatorname{tr}(M)z.
$$
Check directly on the five basis diagrams, whose traces on the low block are $2,d,d,1,1$. The standard filling in $S^3$ with the first circle normalized to one gives
$$
\operatorname{tr}(M)-(q+q^{-1})\alpha.
$$
The closure after an arbitrary braid return has $M$ replaced by $M X$ for some product $X$ of $T,R$ and inverses. Matrix order in this description can be reversed from word order since the state vectors are columns. This does not change the set of return braids.

## A wrapping test by the twofold lift

Suppose $\alpha=0$ and $\det M\ne0$ as a Laurent identity. Every braid return whose annular closure is a knot has wrapping exactly three.

Indeed a meridional disk meets it in three points, so a smaller wrapping number would be one by parity. Cut the framed pattern instead on a disk meeting it once. Its bracket in this cut is a scalar times the single strand. The twofold cyclic cover of the solid torus in the longitudinal direction, with the pulled-back framed link, is obtained by concatenating two copies of any meridian cut and taking the annular closure. Every meridian disk is isotopic to every other, so both descriptions give the same invariant of the lifted framed link. Equivalently one can move the disk onto the original seam by an ambient isotopy and lift that isotopy. The one-point cut thus computes the lifted core coefficient as the square of the original one. Restoring the framing scalars on the original three-point cut, which contribute twice to the lift, gives
$$
\operatorname{tr}((M X)^2)=\operatorname{tr}(M X)^2.
$$
This contradicts $\det(MX)\ne0$ in characteristic zero.

In general the nonzero spectrum counted with algebraic multiplicity of each unnormalized standard Temperley–Lieb block is independent of meridional cut. Here is a direct justification. For the annular Chebyshev basis $S_0=1$, $S_1=z$, $S_{j+1}=zS_j-S_{j-1}$, the coefficient of $S_j$ in closure is the trace on the standard module with $j$ defects. One may prove this by induction on width. Write a nonidentity planar matching without loops as a product of a morphism from width $w$ to a smaller width $r$ and one back, by cutting across the through strands. The annular closure of their product in opposite order is isotopic to the original, and the trace is likewise equal by cyclicity of rectangular products on the standard modules. These modules at cut width $w$ are morphisms from $j$ to $w$ modulo those having fewer than $j$ through strands. Thus all morphisms act by composition. For the identity the trace is module dimension, which counts nonnegative walks of length $w$ from 0 to $j$ in steps of one via the usual partial matching of each downstep to its most recent unmatched upstep. These same counts expand $z^w$ in the $S_j$ by the recurrence. This proves the coefficient formula, including the empty matching. Traces of all positive powers are therefore coefficients of cyclic lifts. They determine the reciprocal characteristic polynomial $\det(I-u M_j)$ by Newton identities. Its degree cannot exceed the corresponding walk count for any possible width. In particular a nonsingular block at width $w$ with dimension strictly larger than at $w-2$ certifies wrapping $w$ for every braid return at that seam. No literature priority claim is made.

## The specialization at $q=1$

For every actual six-end tangle,
$$
\det M(1)=\alpha(1)^2.
$$

Proof. At $x=i$ the circle value is zero. We may undo all scalar factors and the basis change, since the displayed condition is homogeneous of degree two. Write $Q$ for the quadratic difference. Changing one crossing gives two smoothing vectors $v_0,v_1$ and the two crossing vectors proportional to $v_0+i v_1,v_0-i v_1$. If both smoothings have $Q=0$, then vanishing for either crossing is equivalent to vanishing for the other, by polarization. By induction on the total crossing number both smoothings satisfy the condition. We may therefore switch crossings freely to reach a descending representative. To justify the base geometry, order the arcs, choose directions and traverse them in turn, putting each earlier visit over any later one. Closed components traversed last are split descending unknots and yield zero. Otherwise each arc can be made strictly decreasing in height outside short endpoint collars while different arcs occupy disjoint height intervals. In each interval straighten the planar path by a homotopy keeping the end collars separate. Such a homotopy lifts to an isotopy by strict monotonicity and disjoint height intervals, with the collars reserved along the boundary. If all arcs run through, take the paths of a three-braid with the appropriate overpasses. If a top cap and bottom cup occur, put them respectively near the top and bottom, with all their intersections confined to the lone through strand. This gives a braid, one of $e_i$ or $e_ie_j$ with $i\ne j$, and another braid. Framings only contribute scalars. In the through case the normalized braid determinant at $q=1$ is one and the high coefficient is one. In the latter case the low block has rank at most one and the high coefficient is zero. This proves the identity.

## All braid returns are decidable when the high coefficient vanishes

Let $\alpha=0$ identically. The possible braid-return closures with normalized Jones polynomial one can be represented effectively by finitely many affine sublattices in two integer parameters, with an arbitrary central power. For any satellite on a nontrivial companion the output can be a unit only if the companion and the closure on the unknot both are units. This follows from the single core coefficient and the absence of nonconstant Laurent polynomial divisors of a monomial in $\mathbb Z[q,q^{-1}]$. Conversely the two unit conditions suffice for a knot closure.

For the closure on the unknot it is necessary and sufficient that $\operatorname{tr}(M X)$ be $\pm q^m$ for an integer $m$. Indeed absolute value one at $A=1$ forces a knot by the component count, and the normalized Jones value and first derivative at $t=1$ fix the monomial. At $q=1$ a necessary condition is that $M(1)$ have content one. By the quadratic identity this matrix has rank one. Write it as a product of a primitive integral column and a primitive integral row. Unimodular integral changes on the left and right with determinant one put it in the form $E_{22}$. They lift to products of $T,R$ by the Euclidean algorithm and can be absorbed by reindexing the braid return cyclically. The transformed matrix $N$ has $N(1)=E_{22}$.

The projection of the braid group onto $\mathrm{PSL}_2(\mathbb Z)$ by these two matrices at $q=1$ has kernel the powers of $(\sigma_1\sigma_2)^3$. Indeed quotienting by this central element gives the presentation on $\sigma_1\sigma_2\sigma_1,\sigma_1\sigma_2$ of orders two and three, identified with the modular presentation. The latter presentation follows also by the ping-pong argument on the positive and negative real half-lines. In these coordinates $S=T R^{-1}T$ acts by $-1/z$ and $H=T R^{-1}$ by $1/(1-z)$. Thus $S$ takes positive to negative and both $H,H^2$ take negative into positive. Any cyclically reduced mixed word can be conjugated so it starts and ends in the order-three factor, taking negative into positive. The central element acts by $-q^3 I$ in the low block by direct multiplication.

It follows that the remaining return matrix at 1 has bottom right entry $\pm1$, and changing sign projectively we may take $+1$. It is then uniquely
$$
\begin{pmatrix}1+kl&k\\ l&1\end{pmatrix}=T(1)^k R(1)^l.
$$
At indeterminate $q$ we need only examine $T^kR^l$ since the central scalar is a signed monomial. Now the value of the trace at $q=1$ is $+1$. For $N=\left(\begin{smallmatrix}a&b\\c&d_0\end{smallmatrix}\right)$, $y=q^k$ and $z_0=q^{-l}$ the trace is
$$
a\left(y+\frac{q(y-1)(1-z_0)}{(q-1)^2}\right)
 + b\frac{q(1-z_0)}{q-1} + c\frac{(y-1)z_0}{q-1}+d_0 z_0.
$$
Multiply by $(q-1)^2$ and subtract $(q-1)^2q^m$. Expand everything as a finite list of integral coefficients at affine integral exponents in $k,l,m$. Enumerate partitions of this list into groups with zero coefficient sum. For each partition equate the exponents within groups and solve the integral linear system by Smith normal form. Distinct groups may coincide in exponent since each sums to zero already. Conversely every identity gives a partition by equal exponent. Project the finitely many resulting affine sublattices onto $k,l$. This proves decidability.

The same method handles $\alpha(1)=0$ with $\alpha$ nonzero for closures on the unknot. Include the central exponent $n$, multiply the low term by $(-q^3)^n$, and subtract $(q+q^{-1})\alpha$ for the high term. Split $n$ by parity, with the monomial target sign given by evaluation at one. The left and right normalizing braids have high coefficient one. All expressions are again Laurent polynomial sums at affine exponents. In the top-zero case with nonsingular low block, any successful braid closure would have geometric wrapping three by the preceding lift test. Its annular degree one forces winding one in absolute value by the specialization to $A=-1$ of [Trial 16, §3](../../Detection_6/jones-trial-16/satellite.md). Every meridional twist on the unknot would be a unit. Trial 16, §§2–3 then supplies infinitely many prime units.

## Excluding every braid return for the Moment 08 tangle

Use the capped five-braid of [Moment 08](../jones-moment-08/fresh-wrap.md). [The exact program](explore.py) verifies the three-through vanishing and finds
$$
M(1)=\begin{pmatrix}0&0\\98&-293\end{pmatrix}.
$$
Here $N=M T^3 R^{-98}$ has $N(1)=E_{22}$. Every possible unit return therefore requires
$$
f_{k,l}(q)=\operatorname{tr}(N T^k R^l)
$$
to be a monomial. This cannot happen. At $q=2$ and $q=1/2$, respectively, direct exact lower bounds for $|f_{k,l}|$ are $73\,587\,750$ and $18\,449$, simultaneously for every pair of integers.

To check the certificate, on $k=0$ first replace $N$ by $M T^3$ and let $l$ there run through $\mathbb Z$ shifted by $-98$, again all of $\mathbb Z$. Partition both integer axes into the two tails $(-\infty,-4]$, $[4,\infty)$ and the seven singletons in between. Divide the two matrices $T^k,R^l$ by $\max(1,q^k),\max(1,q^{-l})$, respectively. For $y=q^k$ the normalized first matrix has entries affine in $(1,y)/\max(1,y)$, which varies on a line segment on each cell. For $z_0=q^{-l}$ the second likewise varies on a line segment. Include limiting endpoints $(1,0)$ and $(0,1)$ as appropriate. The divided trace is bilinear in the two vector variables. On each of the 81 cells all four corner values have a common strict sign. The minimum absolute corner values for the two respective evaluations are
$$
\frac{9419232061}{128},\qquad
\frac{24523824251396315965992721446316656151621}{1329227995784915872903807060280344576}.
$$
Convex combinations prove the bounds. The two reciprocal arguments rule out even a signed unit monomial. This excludes the entire braid-return construction on every companion. It neither excludes arbitrary units in the comparison class nor gives a general finiteness theorem.

Reproduce from the project directory with Python 3 by running

    python3 -IB jones-moment-09/explore.py

The program loads the planar recurrence of Moment 08 and uses only standard-library arithmetic. It does not independently verify that earlier recurrence.

## A shorter obstruction for every nonzero power

This supersedes the numerical exclusion above. In the five-braid word of Moment 08 write $u L^n u^{-1}$ where $L=(4,3,2,1,1,2,3,4)$ and $n$ is any integer. Use $M_n$ for the associated capped low block in the changed basis, after division of each crossing by $A^{\pm1}$ according to the generator sign. There is no additional parity factor in this case. The high block vanishes because the one-cup state at positions four and five is an eigenvector of $u L u^{-1}$ in the three-defect module, eigenvalue $A^{-4}$. The bottom cap at positions one and two annihilates it. The following identities are all with derivatives in $q$.
$$
\begin{aligned}
M_n(1)&=\begin{pmatrix}0&0\\98n&1-294n\end{pmatrix},&
M_n'(1)&=\begin{pmatrix}
117600n&-329280n\\294n^2+80689n+1&-882n^2-225847n
\end{pmatrix},\\
M_n(-1)&=\begin{pmatrix}0&0\\-2&1\end{pmatrix},&
M_n'(-1)&=\begin{pmatrix}0&0\\7n+1&-5n\end{pmatrix}.
\end{aligned}
$$

[The exact script](explore_powers.py) computes the eigenvector and all four identities at $n=0,\ldots,12$, additionally checking $-1,-2$. These finitely many checks suffice. The five-strand module with one defect has dimension five by the partial matching count. Before the final cap each column of the tangle is obtained by taking the $n$th power of a fixed invertible operator on this space acting on a fixed vector. At either evaluation take a local branch $x^2=-q$. First jets of the operator act by an invertible ten-dimensional matrix with diagonal blocks equal to the evaluated operator and lower-left block its derivative. Fixed caps, cups and changes of basis preserve the common linear recurrence of order ten provided by Cayley–Hamilton. Its constant term is nonzero. The displayed polynomials in $n$ have third differences zero. Thus the differences of proposed and computed sequences obey a recurrence of order thirteen with nonzero constant term, proving equality in both directions.

Write $N=M_n T^3 R^{-98n}$. Direct multiplication and differentiation, using the displayed powers of $T,R$ in the trace formula, give
$$
\begin{aligned}
N(1)&=E_{22},&
N'(1)&=\begin{pmatrix} A_0&B_0\\C_0&D_0\end{pmatrix}
=\begin{pmatrix}
117600n-2304960n^2&23520n\\
1+80640n-1622880n^2&3+16612n
\end{pmatrix},\\
N(-1)&=\begin{pmatrix}0&0\\2&-1\end{pmatrix},&
N'(-1)&=\begin{pmatrix}0&0\\-7-56n&3+100n\end{pmatrix}.
\end{aligned}
$$
The constant $+1$ in $M'_{21}(1)$ matters. It corrects an earlier exploratory interpolation omitting the value at zero and fixes $C_0,D_0$.

For $f(q)=\operatorname{tr}(NT^k R^l)$ a unit return requires $f=q^m$ by the modular group argument. At one this implies
$$
m=f'(1)=A_0(1+kl)+B_0l+C_0k+D_0-l.
$$
At minus one it implies
$$
m=-f'(-1)/f(-1)=k-l+h,\qquad
h=\begin{cases}3+100n& k\text{ even},\\3-44n& k\text{ odd}.\end{cases}
$$
For the latter identity, factor $N(-1)$ as the column $(0,1)^t$ times the row $(2,-1)$. The row is a left eigenvector of $T(-1)$ with eigenvalue $-1$ and the column a right eigenvector of $R(-1)$ with eigenvalue $-1$. Both matrices square to the identity there. More explicitly $T(q)^2=\left(\begin{smallmatrix}q^2&q+1\\0&1\end{smallmatrix}\right)$ and $R(q)^2=\left(\begin{smallmatrix}1&0\\1+q^{-1}&q^{-2}\end{smallmatrix}\right)$. At $-1$ the row multiplied by the derivative of $T^2$ equals $-2$ times the row and the derivative of $R^2$ on the column gives $2$ times the column. Therefore adding two to $k$ or $l$ changes the logarithmic expression by $2$ or $-2$, respectively. Substitution for the four parity representatives gives the formula.

Subtract. For $n\ne0$ this would require
$$
(A_0/n)(1+kl)+(B_0/n)l+((C_0-1)/n)k+(D_0-h)/n=0.
$$
The first three coefficients are divisible by 3360. The last term is $16512$ or $16656$, with residues $3072$ and $3216$. This contradiction excludes every return braid for every nonzero $n$ and every companion. At $n=0$ the initial tangle has a trivial unit closure, as expected. The computation also gives $(\det N)'(1)=A_0\ne0$ for $n\ne0$, certifying wrapping three for every knot return by the twofold lift argument.

Reproduce with

    python3 -IB jones-moment-09/explore_powers.py

The exact checks passed. This is an obstruction to this construction, with no claim that a general unit must have the indicated form. The original detection and finiteness questions remain unresolved.
