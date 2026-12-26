# When an entire subgroup preserves one Jones polynomial

Fix a five-braid $Q$ whose closure is a knot. Write $W$ for the generic
five-dimensional Temperley–Lieb representation on link states with one
through strand, normalized by $\sigma_i\mapsto I+x e_i$ with loop value
$\delta=-x-x^{-1}$. Let $H$ be **any** subgroup of the kernel of the
generic Burau representation of $B_5$.

**Theorem.** If
$$
 V(\widehat{hQ})=V(\widehat Q)\qquad\text{for every }h\in H,
$$
then $W(H)$ is abelian. In particular, given $a,b\in H$ with
$W(a)W(b)\ne W(b)W(a)$, some product of at most **25** letters from
$\{a,b\}$ changes the Jones polynomial of the closure. For such a product
$w$, the closures of $w^n Q$ have pairwise distinct Jones polynomials for
all sufficiently large positive integers $n$. The letters may themselves
contain crossings of either sign.

The same conclusions hold for insertion into five co-oriented parallel
intervals of a knot, with a fixed arbitrary exterior tangle. No normality
or density hypothesis on $H$ is needed.

The subgroup hypothesis enters when we multiply two insertions.
The proof uses products to obtain an algebra of matrices orthogonal to a
fixed trace functional. At $x=1$ the exterior acts, up to a scalar, as a
5-cycle. The key restriction comes from the rational inner product on
this cycle. A vector perpendicular to its translate has squared length
of odd 3-adic valuation, whereas the ambient Gram determinant has even
valuation. This will rule out every noncommutative factor of the algebra.

## 1. Reducing the closure to a matrix trace

Work over $K=\mathbb Q(x)$. The Burau matrix of a generator at $q=x^2$
has local block
$$
 \begin{pmatrix}1-q&q\\1&0\end{pmatrix}
$$
acting on rows. At $q=1$ it interchanges the two positions, and its
determinant is $-q$. Hence every $h\in H$ is pure with exponent sum zero.
The one-cup link module (three through strands) is the restriction to the
span of $x^i(f_i-f_{i+1})$, $1\le i\le4$, with $f_j$ the standard rows.
Indeed $\sigma_i$ multiplies the $i$th such row by $-x^2$, adds $x$ times
that row to either neighbor, and fixes the others. This is also the
reduced Burau block over $K$, since the complementary invariant row is
$(1,q,q^2,q^3,q^4)$. The five-through-strand block is trivial.

Here is a direct way to isolate the remaining trace. Cut a basis diagram
with $r$ through strands into a pair of link states. On the $r$-through
module, diagrams with fewer through strands act by zero. A diagram with
exactly $r$ acts by pairing with one state and outputting the other.
The pairing counts loops, with value zero if the gluing loses a through
strand. Its Gram matrix has diagonal $\delta^{(5-r)/2}$ and off-diagonal
entries of smaller degree or zero. Thus it is generically invertible.
Starting with $r=5$ and then $r=3$ shows that the normalized diagram
element of $h$ minus the identity is a combination of diagrams with
exactly one through strand. On this ideal, closing with each circle
valued at $\delta$ gives $\delta$ times the matrix trace on $W$. Indeed
closing a pair of states contributes their pairing and one extra circle.
The representation $W$ is injective on this ideal by the same Gram argument.

Write $B=W(Q)$, or use the matrix of the exterior tangle after expanding
its crossings in the bracket skein. The opposite ball to the insertion
box can be drawn as a second box in the trace closure. Co-orientation
ensures that every exterior interval joins the outgoing end of one
strand to the incoming end of another. There are no extra circles in
the exterior tangle. The permutation of these intervals is a 5-cycle
because the original closure is a knot. With $x=A^{-2}$ one can remove
a common power of $A$ from the exterior expansion to obtain entries
Laurent in $x$. Since insertion leaves the writhe unchanged, the Jones
normalization and all removed scalar factors are common to both diagrams.
Consequently the equality for $h$ is equivalent to
$$
 \operatorname{tr}\big((W(h)-I)B\big)=0.                         \tag{1}
$$

At $x=1$ the two crossing choices coincide. Switching crossings turns
the exterior into a permutation braid with its prescribed matching,
up to isotopy and framing. For example, one can homotope the intervals
relative to their ends to the corresponding braid arcs in the ball,
allowing isolated transverse double points, each a crossing change.
Any framing corrections are nonzero scalars. Thus $B(1)$ is a nonzero
scalar multiple of the matrix $T$ of a 5-cycle. The normalized braid
matrices at this point factor through $S_5$ since each generator squares
to the identity.

## 2. The rational geometry of the 5-cycle

Glue link states to their reflections and evaluate loops at $-2$.
In the order of [the link-state calculation](../../math_explorer/compatibility.py),
specify each state by its two pairs, leaving the unlisted point unmatched.
The ordered list is
$$
 (23,45),\quad (25,34),\quad (12,45),\quad (12,34),\quad (14,23).
$$
For the cycle $\sigma_1\sigma_2\sigma_3\sigma_4$ the Gram and action
matrices in this row basis are
$$
 G=\begin{pmatrix}
 4&-2&-2&1&-2\\
 -2&4&1&-2&1\\
 -2&1&4&-2&1\\
 1&-2&-2&4&-2\\
 -2&1&1&-2&4
 \end{pmatrix},
 \qquad
 T=\begin{pmatrix}
 0&0&0&1&0\\
 0&0&0&0&1\\
 0&-1&0&-1&0\\
 -1&0&0&0&-1\\
 0&0&-1&-1&0
 \end{pmatrix}.
$$
For the latter computation a generator negates a state already paired
at its positions. Otherwise it adds to the state the result of pairing
these positions and reconnecting their former partners. Each generator
is an isometry since $e_i$ is self-adjoint and $e_i^2=-2e_i$. All
5-cycles are therefore isometrically conjugate.

For the standard rows $u_j$ the orbit $u_2T^i$, $0\le i<5$, is
$$
 u_2,\quad u_5,\quad -u_3-u_4,\quad u_1+u_2+u_4+u_5,\quad -u_1-u_3.
$$
Its Gram matrix is $3I+J$ with $J$ the all-ones matrix. This gives a
positive definite rational basis in which $T$ is the cyclic shift,
$\operatorname{tr}(T)=0$, and the Gram determinant is $3^4\cdot8$.
The parity of the valuation of a Gram determinant is independent of
the rational basis, since a change of basis contributes a square.

**Line calculation.** If $0\ne z\in\mathbb Q^5$ and
$\langle z,zT\rangle=0$, then $v_3(\langle z,z\rangle)$ is odd.
Scale to primitive integral coordinates $c_i$ in the orbit basis. Put
$S=\sum c_i$ and $C_j=\sum_i c_i c_{i+j}$ with indices modulo five.
Perpendicularity gives $3C_1+S^2=0$, so $3\mid S$ and $3\mid C_1$.
If $3\mid C_0$, then $S^2=C_0+2C_1+2C_2$ gives $3\mid C_2$ as well.
Thus $f(t)=\sum_{i=0}^4 c_i t^i$ satisfies
$$
 f(t)f(t^{-1})=0\quad\text{in }\mathbb F_3[t]/(t^5-1).
$$
The factor $\Phi_5(t)$ is irreducible over $\mathbb F_3$, since the
order of 3 modulo 5 is four. In its field quotient inversion of $t$
is an automorphism, forcing $f=0$ there. Also $f(1)=0$ modulo 3.
Together these force all $c_i$ divisible by 3, contradicting primitivity.
Hence $3C_0+S^2=\langle z,z\rangle$ has valuation one before undoing
the scaling.

**Plane calculation.** There is no rational plane $U$ with $UT\perp U$.
Otherwise $UT$ and $UT^{-1}$ both lie in the three-space $U^\perp$.
A nonzero vector of their intersection gives $z,zT^2\in U$ with
$z\ne0$. Now $z$ is perpendicular to $zT$ and $zT^3$, hence also to
$zT^4$ and $zT^2$ by symmetry and invariance. Its orbit is an orthogonal
basis. The Gram determinant $\langle z,z\rangle^5$ has odd valuation
at 3 by the line calculation, contradicting the even ambient valuation.

## 3. Specializing the algebra without losing commutators

The differences in (1) span an associative algebra
$$
 \mathcal A=\operatorname{span}_K\{W(h)-I:h\in H\},
$$
possibly without identity. This follows by expanding a product of
differences. With scalar involution $x\mapsto x^{-1}$ and the generic
loop Gram matrix, the adjoint of $I+x e_i$ is $I+x^{-1}e_i$, its
inverse. Hence $\mathcal A$ is closed under adjoints.

Simply evaluating the generators at $x=1$ would give zero. Instead
take the local ring $R=\mathbb Q[x]_{(x-1)}$, put $s=x-1$, and use
$$
 L=\mathcal A\cap M_5(R),\qquad A_0=L/sL\subseteq M_5(\mathbb Q).
$$
Indeed $L\cap sM_5(R)=sL$ by division by $s$. This finite free
$R$-module spans $\mathcal A$ over $K$ by clearing poles. The involution
preserves $R$ and its maximal ideal, and the Gram matrix is invertible
over $R$ by Section 2. Thus $A_0$ is stable under the ordinary adjoint
for $G$. Equation (1) holds on all of $\mathcal A$ by linearity, so
$$
 \operatorname{tr}(CT)=0\qquad(C\in A_0).
$$

Adjoin the identity to form $A=A_0+\mathbb Q I$. The trace condition
still holds since $\operatorname{tr}(T)=0$. This algebra is semisimple.
Its radical is a nilpotent ideal stable under adjoint. For an element
$C$ of the radical the positive operator $C^*C$ would be nilpotent,
forcing $C=0$. The ideal $A_0$ is therefore semisimple as well.

If $A$ is commutative, then $\mathcal A$ is commutative. To see this,
suppose some commutator in $L$ is nonzero. Choose the largest $m$ such
that $[L,L]\subseteq s^m L$, using the additive matrix commutator.
Commutativity modulo $s$ gives $m\ge1$. The rule
$$
 (\bar C,\bar D)\longmapsto s^{-m}(CD-DC)\bmod sL
$$
is well defined on $A_0$ by the choice of $m$. It is nonzero and obeys
the derivation rule in each variable. But a commutative semisimple
rational algebra is a product of number fields. A derivation into itself
kills the factor idempotents by differentiating $e^2=e$, then kills
each field by differentiating separable minimal polynomials. This is
a contradiction.

## 4. Excluding each noncommutative factor

Suppose $A$ has a noncommutative simple factor $S$. By Artin–Wedderburn
write $S=M_m(D)$ for a rational division algebra $D$. The identity of
this factor is an orthogonal projection $P$ onto a rational subspace
$E$. Indeed the adjoint permutes the primitive central idempotents,
and if it sent $P$ to a distinct one we would have $P^*P=0$. In
particular $S$ is itself stable under adjoint. On $E$ the action is a
sum of $n$ copies of the simple module, so
$$
 \dim_{\mathbb Q} E=mn\dim_{\mathbb Q}D\le 5.
$$
If $D=\mathbb Q$ and $n=1$, every endomorphism of $E$ belongs to the
factor, extended by zero on $E^\perp$. Vanishing of $\operatorname{tr}(CT)$
for all these matrices forces the compression $PTP|_E$ to be zero by
the matrix trace pairing. Any plane in $E$ contradicts Section 2.

The remaining possibilities all have dimension four. They are
$M_2(\mathbb Q)$ acting twice, $M_2(F)$ acting once for a quadratic
field $F$, and a four-dimensional noncommutative division algebra acting
on itself. Indeed a division algebra of prime rational dimension is
a field, as any nonscalar element generates a subfield of dimension
dividing the prime. If a noncommutative division algebra of
rational dimension four had quadratic center, a noncentral element would
generate the whole algebra over the center as a field. Its center must
therefore be $\mathbb Q$.

In each case $E^\perp=\mathbb Q z$ has
$\langle z,zT\rangle=0$, since $\operatorname{tr}((I-P)T)=0$.
The line calculation and orthogonal direct sum give
$$
 v_3(\det G|_E)\ \text{odd}.                                      \tag{2}
$$
Also the compression $M=PTP|_E$ has rank three. Its kernel consists
of vectors in $E$ carried into $\mathbb Q z$ by $T$, precisely the
line spanned by $zT^{-1}$.

**The quadratic field case.** In an $F$-basis of $E$ every rational
endomorphism is the sum of an $F$-linear map and an $F$-antilinear
map for the nontrivial automorphism of $F$. This follows by splitting
under conjugation by a nonzero trace-zero scalar of $F$, whose square
is rational. The antilinear summand has rational trace zero, since
conjugation negates it. Multiplying it by any $F$-linear map preserves
this property. Thus $\operatorname{tr}_{\mathbb Q}(CM)=0$ for all
$C\in M_2(F)$ forces the linear summand of $M$ to vanish, by the
nondegenerate matrix trace pairing followed by the field trace.
An antilinear map has even rational rank, contradicting rank three.

**The two regular actions.** Both $S=M_2(\mathbb Q)$ acting twice and
the division algebra acting once have $E$ isomorphic to the regular
module of $S$. Use a left module for this calculation, passing to the
opposite algebra for row actions. Write $\sigma$ for the involution on
$S$ induced by the adjoint. In regular coordinates the form is
$$
 g(a,b)=g(1,\sigma(a)b)=\lambda(\sigma(a)b)
$$
for a rational functional $\lambda$. In both cases there is a functional
$\ell$ such that $(a,b)\mapsto\ell(ab)$ is nonsingular with determinant
of even 3-adic valuation, and right multiplication by every unit has
square determinant.

* For $M_2(\mathbb Q)$ take the ordinary trace. In the matrix-unit
  basis the pairing has determinant $-1$. Right multiplication acts
  identically on each of the two rows.
* In the division case choose a noncentral $i$ and subtract half its
  quadratic trace to arrange $i^2=u\in\mathbb Q^\times$. Every nonscalar
  has degree two, since degree four would generate the whole algebra
  as a field. Conjugation by $i$ is a nonidentity involution, so there
  is $j\ne0$ with $ij=-ji$. As $j$ is conjugate to $-j$, its quadratic
  trace is zero and $j^2=v\in\mathbb Q^\times$. The basis $1,i,j,ij$
  consists of two independent pairs in the two eigenspaces of conjugation
  by $i$. For $\ell$ equal to the scalar coefficient the pairing is
  diagonal with entries $1,u,v,-uv$. Right multiplication by a nonscalar
  $c$ acts on two copies of the field $\mathbb Q(c)$, using the algebra
  as a right vector space over this field. Its determinant is a square,
  as it is also for a scalar.

By nonsingularity, $\lambda(b)=\ell(bc)$ for some $c$, necessarily a
unit by nondegeneracy of $g$. Hence the Gram determinant of $g$ is
the determinant of the pairing $\ell(ab)$ multiplied by those of
$\sigma$ and right multiplication by $c$. The determinant of $\sigma$
is $\pm1$ since it is an involution. The resulting even valuation
contradicts (2).

This exhausts the noncommutative factors. Section 3 now gives
commutativity of $\mathcal A$, hence of $W(H)$.

## 5. A finite test and the remaining gap

For $a,b$ in the Burau kernel let $L_k$ be the $K$-span of $W(w)-I$
for products $w$ of at most $k$ letters from $\{a,b\}$, starting with
$L_0=0$. If $L_{k+1}=L_k$, right multiplication by either generator
matrix preserves $L_k$ since
$$
 (W(w)-I)W(a)=(W(wa)-I)-(W(a)-I)
$$
and likewise for $b$. Invertibility and finite dimension give invariance
under their inverses as well. The identity
$W(a^{-1})-I=-(W(a)-I)W(a^{-1})$ and its counterpart for $b$ then
show that $L_k$ contains every group difference. If no stabilization
occurs through step 25, $L_{25}$ already fills $M_5(K)$. Thus testing
(1) on these products suffices for the whole subgroup, proving the
stated bound.

For a product $w$ that changes the polynomial, put $N=W(w)-I$. Purity
gives $N(1)=0$. Choose a Taylor degree $d$ at $x=1$ at which
$\operatorname{tr}(NB)$ has nonzero coefficient. At that degree the
coefficient of
$$
 \operatorname{tr}\big((W(w)^n-I)B\big)
   =\sum_{j=1}^n \binom nj\operatorname{tr}(N^j B)
$$
is a polynomial in $n$, since only $j\le d$ contribute. It is nonconstant
by comparison of $n=0$ and $n=1$, hence strictly monotone for all large
positive $n$. The common closure and normalization factors in Section 1
give the claimed pairwise distinction. In particular, even a finite set
of Jones polynomials on $HQ$ forces $W(H)$ to be abelian.

If $H$ itself is nonabelian and satisfies the hypothesis, then a
nonidentity braid in $[H,H]$ acts trivially on **all** three generic
blocks. Section 1 puts it in the kernel of the full normalized
Temperley–Lieb braid action. Conversely a nontrivial such kernel
inside the Burau kernel would already have strong consequences.
It is normal, pure and of exponent sum zero. Applying the construction
of [Note 15A, §5](../../../Detection_9/jones-moment-15/matrices15.tex#L691) to this
kernel with singleton alphabet $\{1\}$ and the unknot braid
$\sigma_1\sigma_2\sigma_3\sigma_4$ gives a hyperbolic knot of braid
index five with Jones polynomial one.

The theorem supplies no such kernel element. It leaves open exact
equality for an individual insertion, and does not decide which
abelian images can preserve the polynomial for all products.
