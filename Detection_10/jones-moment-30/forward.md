# Forward exploration, round 30

I started with the target and the research skill only. The baseline is sibling
86ed3865ded031693776f7a9decb3c9e98f73b95 and the prototype through 29.
For every oriented classical knot in the three-sphere, does ordinary
$V_K=1$ force $K=U$? Finite or asymptotic bounds for exceptional prime
types are secondary targets.

## Independent first approach

Use **every bridge presentation** of a putative counterexample. For $2b$
ends let $G$ be the matching Gram matrix with entries
$d^{\#\mathrm{loops}-1}$, $d=-A^2-A^{-2}$, and let $e$ be the cup
matching. Put $x$ equal to the writhe-corrected braid applied to $e$.
The involution is $A\mapsto A^{-1}$. Reidemeister II and reflection give
$x^*Gx=e^*Ge=d^{b-1}$. The extra information from detection failure is
$e^*Gx=1$ as a Laurent identity. Thus $y=d^{b-1}x-e$ is integral,
$e^*Gy=0$ and
$$
y^*Gy=d^{b-1}(d^{2b-2}-1).
$$
These identities are independent of presentation length, even for diagrams
with arbitrary extra twists. On the unit circle near $d=2$ the form is
positive definite, hence every orthogonal component has a uniform bound
on an arc depending just on bridge number.

Try to upgrade this to a finite orbit statement over the integral Laurent
ring, after allowing braid moves fixing the cap on either side. If only
finitely many relevant braid double cosets occur at fixed bridge number,
one must still control bridge number or force destabilization. Two serious
tests precede that step. First, do integral solutions of this particular
norm equation proliferate in the braid orbit, including away from the
positive arc? Second, even if the orbit vectors are controlled, can
stabilizers of a quantum cap include braids that change the plat type?
The target quantifies over all bridge numbers. An argument restricted to a
particular dimension cannot settle it.

This entry precedes comparison with any repository attempts.

## Comparison and a stronger test

[Note 10](../../Detection_9/jones-moment-10/explore.md) proves that pure cap-preserving
moves are dense on the prescribed sphere at each sufficiently small
irrational angle, even starting from the unknot.
[Note 28](../jones-moment-28/exact.md) gives extraneous *Laurent* solutions
to both norm and closure for every $b\ge3$. In width six its solutions
starting at the shifted matching $v$ have $u$ coordinate with nonzero
first derivative at $x=1$, impossible for a rephased braid. I test whether
this obstruction survives requiring a full isometry. Below $x=-A^{-2}$ is
the variable as in Note 28, replacing my earlier vector notation.

### A restriction on integral isometries in width six

Let $R=\mathbb Z[x^{\pm1}]$, $t=x^2$, $d=x+x^{-1}$, $D=d^2$.
Use Note 28's basis $u,v,z_1,z_2,z_3$ of planar matchings, with $u,v$
the two shifted adjacent pairings. $G$ has diagonal $D$, entries $d$
across the partition $\{u,v\},\{z_1,z_2,z_3\}$ and other entries one.
Write $J=\operatorname{diag}(1,1,-1,-1,-1)$.

**Rank-one restriction.** Suppose $M\in\mathrm{GL}_5(R)$, $M^*GM=G$, $Mu=u$,
$M(-x)=JM(x)J$, $M(1)=I$ and $M-I$ has rank one over the fraction
field. Then
$$
                  [u]M'(1)v=0.
$$
In particular Note 28's spurious vectors cannot be realized by a single
such isometry or a product of these isometries. The parity condition holds
for the skein braid letters $I-x^{\pm1}E_i$, because each reconnection
off the diagonal joins opposite parts of the partition. The rank condition
is a restriction on the proposed realization. It is not available on a
general plat.

**Proof.** Take a primitive vector $q=(a,h,z_1,z_2,z_3)^t$ spanning the
image of $M-I$, reusing $z_j$ for its coordinates. Primitive means the
gcd of the entries is a unit. This exists by clearing denominators and
removing common factors in the Laurent UFD. By parity $Jq(-x)$ is a unit
multiple of $q(x)$. Applying this twice forces the unit to be $\pm1$,
and multiplying $q$ by $x$ if necessary makes $a,h$ even Laurent
polynomials and the three $z_j$ odd. Here even and odd refer to the
exponents. Define $s=\sum z_j$. Isometry and $Mu=u$ give
$(u,q)=0$, so
$$
          r=da+s,\qquad h=-dr,\qquad
          Gq=(D-1)y,\qquad y=(0,h-a,z_1-r,z_2-r,z_3-r)^t.
$$
As a check, putting $|f|^2=\bar f f$ gives
$$
 Q=q^*y=|h-a|^2-|a|^2+\sum |z_j|^2-|r|^2.
$$
$Q$ is reciprocal in $t$ with integer coefficients, and $Q(1)>0$.
Indeed $q$ cannot vanish at an algebraic nonzero $x$ by primitivity,
and $G$ is positive definite on the unit circle for $D>2$. The
sum-zero directions within each part have eigenvalue $D-1$. The two
normalized constant vectors give the remaining block with diagonal
$D+1,D+2$ and determinant $(D-1)(D-2)$.

Since $q$ is nonisotropic, the fixed hyperplane is its orthogonal
complement. Thus, with $\lambda=\det M=t^k$ by parity and specialization,
$$
             M-I=(t^k-1)q y^*/Q,\qquad k\ne0.
$$
The gcd of $y$ divides $D-2$. To see this, reduce modulo the gcd. Then
$h=a$, $z_j=r$ and $a=-dr$, so $(D-2)r=0$. Hence $D-2$ times each
coordinate of $q$ vanishes modulo the gcd. Primitivity suffices by taking
valuations at each irreducible. Integrality of $M-I$ now implies
$Q\mid (t^k-1)(D-2)$ in $R$ and therefore also over $\mathbb Z[t^{\pm1}]$
by parity.

All factors of $Q$ up to units are cyclotomic. Order one is absent and
order two is impossible since a reciprocal Laurent polynomial has even
vanishing order at $-1$ and the upper bound allows only one.
Order $m\ge5$ is impossible by evaluation at $x=e^{\pi i/m}$ where
$D>2$. Order three is allowed once. For order four, take
$x=e^{\pi i/4}$, so $t=i$ and $d=\sqrt2$. At a zero the positive
semidefinite form forces $Gq=0$, whence $a=h=-dr$, $z_j=r$,
$r\ne0$. This zero is simple. In the derivative of $q^*Gq/(D-1)$
along the unit circle the terms differentiating $q$ and the denominator
vanish at the radical. The derivative of $G$ with respect to $d$ on this
fixed vector is
$2d(2d^2+3)|r|^2-12d|r|^2=2d|r|^2\ne0$,
and the circle derivative of $d$ is nonzero there.

Consequently $Q=(D-2)^e(D-1)^f$ for $e,f\in\{0,1\}$ by reciprocity
and the sign at one. For the rest of the proof use $a,h,r,z_j$ for the
integer values at $x=1$. Then
$$
 Q(1)=(2r+a)^2-a^2+\sum z_j^2-r^2
       \ \ge\ \frac{4(a+r)^2+6r^2}{3},
$$
by $\sum z_j=r-2a$. The integer on the left is even since
$\sum z_j^2\equiv r\bmod 2$. Thus $e=1$, $Q(1)=2$ or $6$.
At $t=i$ the radical identities above imply $a=-dr$ and all $z_j=r$.
Divide each odd Laurent polynomial by $x$ there and use
$dx=1+t$. Reducing these identities modulo $1-i$ in $\mathbb Z[i]$
yields $a\equiv0$ and $z_j\equiv r\bmod 2$ at $x=1$. If $r$ were even,
all entries would be even, giving $4\mid Q(1)$, impossible. So $r$ is
odd. The bound gives $|r|=1$ and $|a+r|\le\sqrt3$. Thus $a=0$ or
$a=-2r=h$. More precisely, writing $w_j=z_j-r$ gives
$Q(1)=2r^2+\sum w_j^2$. Since $a+r$ is odd the earlier bound excludes
$Q(1)=2$. The even $w_j$ therefore have a single nonzero entry equal
to $\pm2$. This permits only six lines at one. In every case the $u,v$
entry of the derivative,
$2k\,a(h-a)/Q(1)$, vanishes. At the identity derivatives add under
products. This proves the claim.

All six lines occur for genuine rephased braids. For this check start
the cyclic numbering so $u=(12)(34)(56)$ and put the three remaining
matchings in the order
$(12)(36)(45),(14)(23)(56),(16)(25)(34)$.
Write $R_j=I-xE_j$. The common kernel of $E_1,E_2$ is generated by
$g=(-d,-d,1,1,D-1)^t$. Indeed the two image spaces have bases
$u,z_1$ and $v,z_2$ respectively, and are self-adjoint turnback
images with zero intersection. Direct reconnection gives
$E_1g=E_2g=0$. On the sum of these images $(R_1R_2)^3=t^3 I$.
For example if $a$ is in the first image and $b=E_2a$, then
$E_1b=a$ and $R_1R_2$ takes $a$ to $-xb$ and $b$ to
$x^3 a-tb$, giving the stated cube. Thus $t^{-3}(R_1R_2)^3$ is
an example with image line of the difference generated by $g$.
Conjugation by $R_3$ still fixes $u$ and changes the specialized line
from $(-2,-2,1,1,3)$ to $(0,-2,1,1,-1)$. Cyclic relabelling by two
places gives the remaining choices. The turnback used in any cyclic
relabelling is an ordinary adjacent turnback on the boundary circle,
so these twists give genuine disk braids.

This was motivated by the small search in
[forward-search.py](forward-search.py), which checked some vectors with
$a=1$. The proof does not require a search bound.

### Rank two defeats the full isometry test

For **every nonzero integer** $n$ there is a matrix $M_n$ satisfying
all the preceding isometry, specialization, cap and parity conditions,
with $\operatorname{rank}(M_n-I)=2$ and
$$
                    [u]M_n'(1)v=48n.
$$
Thus even requiring the fake vector to be a column of a full integral
isometry does not force braid realization. The rank threshold for this
specific derivative failure is sharp under the stated conditions.

**Proof.** Write $L=D-2=t+t^{-1}$. The key is that the previous
completion of squares holds over the full Laurent field,
$$
     Q=L|r|^2+\sum |z_j-r|^2.
$$
Use just $r$ and $w_1=z_1-r$, setting $w_2=w_3=0$. For $H$ the
diagonal matrix with diagonal $L,1$, define
$$
 F=\begin{pmatrix}
 -2/d&-1/d\\ -d&0\\1&1\\1&0\\1&0
 \end{pmatrix},\qquad
 C=\begin{pmatrix}
 0&-1/d&0&0&0\\0&1/d&1&0&0
 \end{pmatrix}.
$$
Direct multiplication gives $CF=I_2$, $Cu=0$,
$F^*G=(D-1)HC$. Thus for any $H$-isometry $B$ on this plane the
matrix $I_5+F(B-I_2)C$ acts by $B$ on the plane and fixes its
orthogonal complement, including $u$. The only issue is the poles.

Use $p=(1,1)^t$, $E=\operatorname{diag}(0,1)$ and
$$
 R_0=I_2+t(t-1)p p^* H,\qquad
 T_m=\operatorname{diag}(1,t^{2m}),\qquad
 B_n=R_0 T_n R_0^{-1}T_{-49n}.
$$
Since $p^*Hp=L+1$ and $t(t-1)(L+1)=t^3-1$, the first matrix acts
by $t^3$ on the line of $p$ and fixes its $H$-orthogonal complement.
All factors and inverses are integral $H$-isometries in the $t$ ring.
Set $M_n=I_5+F(B_n-I_2)C$. The determinant is $t^{-96n}$.

At $t=-1$ both $T$ factors specialize to the identity, so
$B_n-I_2$ vanishes there. This removes every single denominator $d$.
Only the $u,v$ entry can still have a pole. Its value is
$$
 -\frac{(2,1)(B_n-I_2)(-1,1)^t}{D},\qquad D=(t+1)^2/t.
$$
Write $P=R_0 E R_0^{-1}$. At $t=-1$ this is the $H$-orthogonal
projector onto $(2,3)^t=R_0(0,1)^t$, of norm one for
$H=\operatorname{diag}(-2,1)$. Thus the bilinear expression
$(2,1)P(-1,1)^t$ is $7^2=49$, whereas for $E$ it is one. At
$t=-1$ the $t$ derivative of $B_n$ is $-2n(P-49E)$. It follows
that the numerator has a double zero and the matrix is integral.
The displayed $F,C$ give the required parity directly.

At $t=1$, $R_0=I_2$, $B_n=I_2$ and the $t$ derivative of $B_n$
is $2n(1-49)E$. Since $dt/dx=2$ at $x=1$ and $D=4$, the
claimed $x$ derivative follows. The rank is at most two by construction
and cannot be zero or one by the derivative and the rank-one restriction.
This proves the assertion. The check in [forward.py](forward.py)
uses exact integer convolution on $n=1,2,-1$, including the two exact
divisions by $d$ on every matrix entry, and verifies $M_n^*GM_n=G$.

**Braid obstruction.** The vector $M_n v$ has norm $D$, pairing one
with $u$, and specialization $v$. For a rephased braid acting on $v$
and specializing to $v$, the derivative at one is a linear combination
of the specialized braid and words missing one transposition. Indeed,
$d'(1)=0$ and the derivative of $I-x^{\pm1}E_i$ at one is $\mp E_i(1)$.
As in [Note 28](../jones-moment-28/exact.md), the specialized action
permutes the factors of a matching tensor up to sign. One can use products
of two-by-two determinants, one for each pair. Distinct matchings are
nonproportional by unique factorization, and the planar products are
independent by their distinct leading monomials. Hence the final matching
is $v$. Removing one transposition changes at most two pairs, leaving
one adjacent pair of $v$ unchanged. Resolving the other four endpoints
in the planar basis keeps that adjacent pair. Since $u$ shares no such
pair with $v$, the derivative has zero $u$ coordinate. This contradicts
the computed $48n$.

### A single six-strand operator for all bridge numbers

The construction can even be made an **integral unitary element of the
Temperley–Lieb algebra on six strands**, specializing to the identity
there. This gives full integral isometries in every width $2b\ge6$, with
the same fake-vector behavior. The extra difficulty is that the matrix
algebra of all integral endomorphisms of matchings need not lift
integrally to the diagram algebra.

Take $n\ne0$ divisible by six. In the preceding formula for $M_n$ replace
$B_n$ by
$$
   B=W_n J_0 W_{-7n} J_0 T_{-42n},\qquad
   W_m=R_0 T_m R_0^{-1},\qquad J_0=\operatorname{diag}(-1,1).
$$
Use the same notation $M=I+F(B-I)C$ for the resulting matrix.
Again $B$ is an $H$-isometry and at $t=1$ the sum $1-7-42=-48$
gives the same derivative $[u]M'(1)v=48n$ with respect to $x$.

For planar matchings $i,j$ of six points let $e_{ij}$ be their
juxtaposition as top and bottom of a six-strand rectangle, without
through strings. Products of their coefficient matrices use the middle
factor $dG$ by loop counting. Consider the element
$$
 \mathcal U=1+\sum A_{ij}e_{ij},\qquad
 A=\frac{F(B-I)H^{-1}F^*}{d(D-1)}.
$$
Its matrix on six-point matchings is $I+AdG=M$. Reflection with
coefficient conjugation gives the adjoint. Over the Laurent field
$A+A^*+A^*dGA=0$, either by substitution or from $M^*GM=G$
and nonsingularity of $G$. The reverse product gives the analogous
identity. Thus $\mathcal U$ is unitary.

**Integrality.** Apart from $d$, the only denominators divide
$(D-1)L$. At primitive third and fourth roots of $t$, $B-I$ vanishes
because $6\mid n$. These simple factors therefore cancel. For the pole
at $t=-1$ put $t=-e^\epsilon$, let $H_0=\operatorname{diag}(-2,1)$,
$N=(-1,1)^t$, $\ell=N^t H_0=(2,1)$ and write
$B=I+\epsilon B_1+\epsilon^2 B_2+\cdots$. Then
$$
     B_1=2n(P_+-7P_- -42E),
$$
where $P_\pm$ project with respect to $H_0$ onto $(\pm2,3)^t$.
These vectors have norm one and pair with $N$ to give $7,-1$.
It follows directly that $B_1N=0$. By self-adjointness for $H_0$
we have $\ell B_1=0$ as well.

In this parameter the involution on $t$ takes $\epsilon$ to
$-\epsilon$, and $H=H_0+O(\epsilon^2)$. The order-two equation
in $B^*HB=H$ is
$$
   B_2^tH_0+H_0B_2-B_1^tH_0B_1=0.
$$
Pairing both sides with $N$ gives $\ell B_2N=0$. The only singular row
of $F$ is its first, equal to $-\ell/d$. For the first diagonal entry
of $A$, the numerator after extracting the three factors $1/d$ is
therefore proportional to
$\ell(B-I)H^{-1}\ell^t=O(\epsilon^3)$.
The entries involving just one first index have at most two factors
$1/d$ with numerator of order at least two by the identities for
$B_1$. All remaining entries have only the external $1/d$ and $B-I$
vanishes. Since $d=(t+1)/x$ all poles cancel. Division is integral
by monicity after Laurent shifts. Also $A(1)=0$.
[forward.py](forward.py) verifies exact division, the adjoint equation
and the derivative for $n=6,-6,12$.

**Extension.** Label the six-point caps so
$v=(12)(34)(56)$ and $u=(23)(45)(61)$. Act by $\mathcal U$ on the
first six points and by identity elsewhere. The larger adjacent
matching $v_b$ is sent to $Mv$ padded with its remaining adjacent pairs.
The shifted matching $u_b$ is fixed. Indeed for $b>3$ the first
six positions in $u_b$ have two connections out, at $1$ and $6$.
Applying a diagram $e_{ij}$ connects the two external ends by a path,
leaving $c(j,u)-1$ closed circles, so its coefficient on $i$ with
that fixed external wiring is $G_{ju}$. The entire correction vanishes
because $AGu=0$. For $b=3$ use $Mu=u$. Parity of the larger action
also holds. In the six-point partition the two first rows of $F$ are
odd and the remaining rows even. Thus $A_{ij}$ has parity
$1+\delta_i+\delta_j$ modulo two, where $\delta_i=0$ on $u,v$
and one on the three others. Substituting $e_{ij}$ on a larger
matching adds precisely this parity from its closed loops and the
change of matching sign. Indeed close the output with the reference
matching. A planar re-pairing of $i$ or $j$ switches the parity of
the total circle count, since the outside matching on the four free
ends is itself planar. Such re-pairings connect all planar matchings
by successively imposing adjacent pairs. For $i=j=v$ the diagram is
the product of three adjacent turnbacks.

We have exact closure one and exact norm $d^{b-1}$. The padded $u$
coordinate of the derivative remains $48n$, impossible for a rephased
braid by the same unchanged-pair argument. Even if an omitted
transposition uses an endpoint outside the six, it cannot change all
three designated pairs. When resolving the two affected pairs the
untouched adjacent pairs can be retained. This argument is independent
of any faithfulness question for braid group representations.

### Arbitrary agreement at the braid specialization

The first-derivative test itself can be postponed to arbitrarily high
order, at the cost of increasing width. For every $k\ge1$ and
$b\ge2k+1$ there is an integral unitary Temperley–Lieb element fixing
$u_b$ and agreeing with the identity modulo $(x-1)^k$, whose action on
$v_b$ cannot be a rephased braid action even modulo $(x-1)^{k+1}$.
Thus the specialization, isometry and exact closure tests still fail
when supplemented with any fixed number of Taylor coefficients of an
actual braid. Width here grows with the requested precision.

**Construction.** Take $n=6$ in the six-strand operator above and
choose $z_1=(14)(23)(56)$, which shares the last pair with $v$.
For $1\le j\le k$ let $U_j$ be this operator on adjacent pairs
$2j-1,2j,2j+1$ of $v_b$. Every $U_j$ fixes $u_b$ by the preceding
argument. Define $C_1=U_1$ and $C_j=U_j C_{j-1} U_j^{-1} C_{j-1}^{-1}$
for $j>1$. With $h=x-1$, write $U_j=I+hX_j+O(h^2)$. Multiplication
gives
$$
 C_k=I+h^k[X_k,[X_{k-1},\ldots,[X_2,X_1]\ldots]]+O(h^{k+1}),
$$
using the ordinary additive commutator for the displayed coefficient.
The coefficient uses only the algebra specialized at $x=1$.

Use the two-state tensor realization at $x=1$ from Note 10. On each
pair put the singlet $s=|+-\rangle-|-+\rangle$, with odd endpoint
first for any planar matching. In this convention a six-point
$e_{ij}$ is the outer product of the two matching tensors. Indeed the
adjacent turnback acts by $s s^t$, contraction along a path reconnects
the two free ends with odd endpoint first, and a closed circle gives
$2$. Thus $X_j$ is a nonzero multiple of the rank-one operator
$q q^t$ on the three pairs, where
$$
                   q=z_1-\tfrac12 u.
$$
This follows from the $E$ derivative of $B$ at one in the formula
for $A$. In particular $q^t v\ne0$ since its value is
$2(2-1/2)=3$.

Test on the physical tensor $v_b=s^{\otimes b}$, with triplet
outputs $+=|++\rangle$, $0=|+-\rangle+|-+\rangle$, $-=|--\rangle$
on the first $2k+1$ pairs, in the order
$$
                       (+,-)^{k-1},\quad +,0,- .
$$
Use singlets on any remaining pairs. In every monomial of the nested
commutator the last-acting block must have total output weight zero on
its three pairs, as $q$ has that property. A block other than $k$
would have weights $+,-,+$, so is impossible. Block $k$ gives nonzero
output there. Only $u$ contributes to its $+,0,-$ component, with
exactly one compatible choice of the middle two signs. On input to
this block the last two pairs are untouched singlets. Contracting $q$
against them leaves a nonzero multiple of the singlet on the overlap
pair, by the singlet contraction rule and $q^t v\ne0$.

The shortened test now ends in $+,-,s$. Again all blocks other than
the rightmost have output $+,-,+$ on their three sites. The rightmost
output is nonzero, since contracting the third pair of $q$ against
$s$ gives $(2-1/2)$ times the four-point matching $(14)(23)$,
which has nonzero $+,-$ component. Continue inductively. Exactly the
term $X_k\cdots X_1$ contributes, with nonzero coefficient. Thus the
degree-$k$ term has nonzero projection onto triplets at all $2k+1$
designated pairs.

**Bound for actual braids.** To apply the same tensor test at higher
order, realize a turnback by the cup
$|+-\rangle-x|-+\rangle$ times the row
$x^{-1}\langle+-|-\langle-+|$. The loop is $d$ and the two snake
contractions are $-I$. These formulas give the matching representation
by taking nested cups in increasing endpoint order with a sign
$(-1)$ per nested pair of arcs. One direct check uses the cup matrix
$S=\left(\begin{smallmatrix}0&1\\-x&0\end{smallmatrix}\right)$
and the row matrix $S/x$. Contracting two different arcs at adjacent
positions gives $-S$ on their remaining endpoints using
$S^2=-xI$. For two left or two right endpoints the contraction uses
$S^t(S/x)S=-S^t$ or $S(S/x)S^t=-S^t$, followed by the reversal of
the two remaining indices relative to the incident arcs, again giving
$-S$. The parity of the number of nested arc pairs equals the parity
of the number of even left endpoints, by counting open arcs at each
left endpoint. This sign changes at a reconnection since one left
endpoint moves to an index of opposite parity. At one these signs
give exactly the odd-first orientation used above.

The letter $I-x^{\pm1}E_i$ is a swap at one. A degree-$k$ term in a
rephased braid applied to the adjacent cups has at most $k$ differentiated
factors, each a cup or a two-site crossing or a scalar. Following
the undifferentiated swap permutation, these can touch at most $2k$
of the final pairs. The underlying permutation carries the input
matching to itself, since the output at one is $v_b$ and distinct
matchings give nonproportional tensors. At least one of the $2k+1$
designated pairs therefore remains a singlet in each term. Its
projection onto the tested triplets is zero. The identity contribution
of $C_k$ on the variable cups also vanishes under this test through
order $k$. This contradicts the computed nonzero coefficient.

### Scope

This strengthens the obstruction to an approach in Note 28. It does not
exclude an actual knot. It explicitly tests the missing full isometry
requirement there and finds counterexamples already in the smallest
possible rank of the difference from the identity under these conditions.
The data do not ensure that the translated matching comes from a braid.
An actual knot supplies that extra hypothesis. I do not know how to use
it to force a cancelling pair of bridge disks or to bound the bridge
number of a prime unit. The detection and prime finiteness questions
remain open here. There is no change to the inherited comparison class,
attainable crossing numbers, reduced Khovanov ranks or absolute growth
estimates in either population.
