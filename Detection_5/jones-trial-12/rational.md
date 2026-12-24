# Relative brackets at a crossing minimum

The target is detection for every classical knot with normalized Jones polynomial one. I used [the Trial 12 plan](planner.md) and the inherited filling and rational-tangle inputs from Detection_4 at dcdfcce1e3889396c889ecd871b7abbe9cff4740. The argument below checks the proposed descent and tests removal of the exterior budget. It does not prove detection.

## The geometric step

Write $C=m+n$ for the least crossing number of any nontrivial unit. A two-arc disk $T$ with $0<m<C$ crossings has exterior $E$ with $n$ crossings. Suppose $[T]=\pm A^j[R]$ for a rational tangle of cost $r<m$. For $r>0$ the two bounding vectors in the subtractive Euclidean algorithm have determinant one and sum to the target primitive vector in the signed quadrant. Each is at distance one from the target and has cost at most $r-1$. At $r=0$ the other axis and slope one have costs zero and one.

If both caps cost less than $n$, closing $T$ against either yields a monomial bracket at fewer than $C$ crossings. The closure has one component by evaluation at $A=1$, and normalized Jones polynomial one by the value and first derivative at one. Minimality gives two unknots. By the inherited two-filling theorem $T$ is rational. The closure against the cap with slope $R$ has determinant zero by proportionality, so the rational slopes coincide. Replacing $T$ by $R$ now lowers the crossing count. These arguments verify the planner's implication, including its strict inequalities.

Suppose $r>n$. Replacing $T$ by $R$ algebraically gives a unit $R\cup E$ at cost $r+n<C$, hence an unknot. If $E$ has a rational-model bracket of cost **strictly below** $n$, the geometric step applies with $T,E$ exchanged because $m>r>n$. Equality of the exterior model cost with $n$ leaves no crossing saving. A disconnected exterior projection already has a one-coordinate bracket, since its two projected strands are disjoint. The nonzero coordinate divides the monomial closure bracket, so it is a signed monomial and this case descends.

## A finite uniqueness test for a connected exterior

Use the two planar pairings in the same picture on both sides with Gram matrix having diagonal $\delta=-A^2-A^{-2}$ and off-diagonal one. Put $q=-A^4$. After mirroring if needed, a rational drawing of cost $r>0$ starts from the crossing $(A^2,1)$ up to a common signed monomial. In coordinates $(A^2a,b)$ the two alternating twist operations are
$$
B(a,b)=(qa+b,b),\qquad T'(a,b)=(qa,qa+b).
$$
Indeed adding the twist fixing the second pairing acts on the unscaled basis by $(u,v)\mapsto(Au,A^{-1}u-A^{-3}v)$, and swapping the basis and inverting $A$ gives the other twist. Removing the common factors gives the displayed formulas. At $q=1$ these are the two additive steps on primitive coordinates.

Write the exterior as $A^J(x,A^2y)$ with $x,y$ integral polynomials in $q$ and at least one nonzero constant term, allowing a common sign. The grading follows from switching one smoothing. The power of $A$ changes by two modulo four when the pairing changes and by zero modulo four when the closed-loop count changes by one. Define
$$
F=(q-1)a+b,\qquad H=qa-(q-1)b.
$$
The closure, up to the common factor, is $Fx-Hy$. The initial pair is $(q,1)$ and the updates are
$$
B:(F,H)\mapsto(qF,H+qF),\qquad
T':(F,H)\mapsto(qF+H,H).
$$
Thus $F$ is monic of degree $r$, $\deg H\le r$ and $H(0)=1$. The polynomials are coprime over the rationals since a common factor other than $q$ would persist on inverting each update.

For a connected $n$-crossing exterior the joint $A$-span is at most $4n-2$. Indeed let $\ell_A,\ell_B$ count closed loops in the two extreme relative states. Close with the planar cap matching the all-A pairing. The two absolute circle counts are at least $\ell_A+2,\ell_B+1$ and sum to at most $n+2$ by the connected state-circle bound used in Detection_4, § “A long twist at a crossing minimum”. A smoothing change increases the loop count by at most one, giving the interval $[-n-2\ell_B,n+2\ell_A]$. This proves the bound and gives $\deg x\le n,\ \deg y\le n-1$ under the chosen normalization.

Hence for $r>n$ the monomial condition leaves at most one vector up to sign for each
$$
Fx-Hy=q^d,\qquad 0\le d\le r+n.
$$
Indeed the difference of two solutions is a multiple of $(H,F)$ and its second coordinate has degree below $r$. This gives a finite test by linear algebra. A useful direct case occurs at $d=r$ or $d=r-1$. Starting from the two axes $(1,0),(0,1)$, apply, in the rational construction order,
$$
B^*(x,y)=(x+qy,qy),\qquad {T'}^*(x,y)=(x,x+qy).
$$
These are the mirror twists on the exterior, directly by substitution in the basis formulas. Each multiplies the pairing by $q$. The resulting parent vectors have degree at most $r-1$ and pair to $q^r,-q^{r-1}$ respectively. Their values at $q=1$ are the two parents since both undergo the same additive steps as the original slope. Uniqueness therefore forces the corresponding rational-model bracket in these cases. More generally any Laurent shift of either parent with both coordinates polynomial of degree below $r$ gives the same conclusion at its shifted exponent. This test alone does not ensure a strict saving.

## Why width alone falls short

Start at $(F,H)=(q,1)$ and apply $B,T',T'$ in order. The cost is four and
$$
H=1+q^2,\qquad F=q^4+(1+q^2)(1+q).
$$
The formal exterior $x=1,\ y=q+q^2$ satisfies $Fx-Hy=1$. Its joint $A$-span is ten, the bound at $n=3$. Its value at $A=1$ is $(1,0)$ and its slope coordinates at $q=1$ are $(1,2)$. If rational up to a signed monomial, it would be the parent of coordinates $(1,2)$ by rational slope classification. This parent is $(1,1+q)$ by the displayed exterior twists starting at $(1,0)$. The ratios disagree.

The vector is **only a counterexample to the algebraic inference**. In fact it cannot be realized at three crossings. After restoring the factor $\pm A^J$, the highest exponent $J+10$ is at most $3+2(3-1)=7$ by the same loop estimate. Closing against the second planar pairing gives $\pm A^J f(q)$ with $f=1+(q-1)(q+q^2)$, $f(-1)=1$, $f'(-1)=2$. This is a knot closure. Its logarithmic derivative in $A$ at one must equal three times the writhe by the Jones first derivative, yet $J-8\le-11$ while the writhe has absolute value at most three.

The genuine remaining question is whether every over-budget witness at a hypothetical minimum can yield a strict geometric saving. Width and the pairing equation permit extra formal solutions. No realization theorem or general exclusion of these solutions follows here, and the exceptional axis case $r=0,n=1$ also lies outside the two-short-cap argument. No assertion about coverage of resistant drawings is used or proved.
