# How large a field can a crossing obstruction require?

Starting revision `86ed3865ded031693776f7a9decb3c9e98f73b95` of Jones-Vassiliev-Polynomial, Detection_9, and local prototype through Note 26. The goal remains triviality of every oriented classical knot in the three-sphere with ordinary normalized Jones polynomial one, or at least finiteness of the nontrivial prime exceptions. This is a candidate limitation on one strategy, with a proof and a finite check. Neither goal is settled.

## Claim

Let $\alpha=\log_2((1+\sqrt5)/2)$. There is $b>0$ such that for all sufficiently large integers $N$ there are at least $\exp(bN)$ prime knot types $K$ with $bN\le c(K)\le N$ having **pairwise distinct** Jones polynomials different from one, and satisfying all of the following.

* $V_K-1$ vanishes to order at least $bN^\alpha$ at **both** $1$ and $-1$. In particular they have determinant one and zero curvature.
* $V_K(t)=1$ in every field at every nonzero $t$ of multiplicative order at most $bN^{1/3}$.
* $V_K(t)=1$ at every nonzero $t$ of every finite field of size at most $bN^{1/3}(\log N)^{2/3}$.

In particular **every crossing exterior in every diagram**, including every minimum diagram, has coefficients generating the unit ideal after specialization to each of those fields and parameters. The same holds on every ball cut of any width. In fact the gluing functional recovers a unit up to phase. For the phase one may adjoin a fourth root of $t^{-1}$, which cannot turn zero into a unit.

Thus a positive solution of the [Note 26 crossing question](../../Detection_9/jones-moment-26/census.md) for determinant-one, zero-curvature primes would sometimes require fields larger than the last bound even with freedom to choose the minimum diagram. This is a lower bound on any successful test, without an existence claim for successful cuts on these knots.

The ingredients are the erasure and depth arguments of [Note 11, §§3–4](../../Detection_9/jones-moment-11/approximation.tex#L227), the four-strand partial closure of [Note 18](../../Detection_9/jones-moment-18/explore.md), and the reflected form of [Note 26](../../Detection_9/jones-moment-26/arith.md). The new steps here are a free two-generator projective action where **both** generators specialize to the identity at the determinant, recovering the action from finitely many closures, and budgeting separately for field sizes and orders. The root-order conclusion alone of Note 11 would give no derivatives at the determinant.

## A pair of three-strand twists on four strands

Use $z=A^{-2}$, $t=z^2$, $d=-z-z^{-1}$ and $s=d^2$. In the four-strand braid group put
$$
 D=(\sigma_1\sigma_2)^3,\quad X=D^4,\quad
 Y=\sigma_3 X\sigma_3^{-1}.
$$
Use the bracket convention $\sigma_i=A(I+z e_i)$, with $e_i$ the cup-cap. In $TL_3$,
$$
 (D-A^6)(D-A^{-6})=0.
$$
Indeed on the straight quotient $D=A^6$, and on the two link states with one cup the product $\sigma_1\sigma_2$ has trace $-A^{-2}$ and determinant $A^{-4}$, so its cube is scalar $A^{-6}$. Generically these blocks together are faithful since the four cup diagrams give rank-one matrices from the nonsingular pairing with diagonal $d$ and off-diagonal $1$. The identity is integral and survives specialization.

At a complex parameter with $t^3\ne1$, the two roots are distinct. If $t^j=1$ then $X^j=Y^j=I$ since $A^{24j}=1$. In particular **both $X,Y$ equal $I$ at $t=-1$**, since $A^{24}=1$ there too. At $t=1$ the operators $A^{-1}\sigma_i$ are involutions and satisfy the braid relation, so again $X,Y$ equal $I$.

For a word $h$ in the commutator subgroup of the free group on $X,Y$, join positions $2,3$ at both the top and bottom of $h\sigma_3$, leaving strings $1,4$. Call this two-string ball $B_h$, with bracket $aI+uE$ after dividing by the curl $-A^3$ of $B_1$. Each generator is pure. Pairwise signed crossing counts, additive on pure braids, vanish on $h$. Hence the writhe correction is just the fixed curl, for either orientation of each string. The actual matching is $I$ and the $E$-closure is an unknot. Indeed this closure is a four-plat with nested caps. On the four-punctured sphere the twist $D$ about the first three points is a twist about the remaining single puncture, hence trivial as a mapping class with unframed punctures. The same applies to its conjugate. Thus $h$ can be removed from the plat by isotopy, leaving the one-crossing unknot. Consequently
$$
 a+du=1,\qquad a\in\mathbb Z[t^{\pm1}]
$$
by the bracket grading of [Note 18, §2](../../Detection_9/jones-moment-18/fillings18.tex#L137).

Glue $B_h$ to a quarter-turned copy, exchanging $I,E$ on one side. There is a single component and no extra writhe. The ordinary Jones polynomial of the resulting knot is
$$
 V_h=a^2+u^2+2dau=1+(s^{-1}-1)(a-1)^2.             \tag{1}
$$
Equivalently the whole gluing is multilinear in the two bracket columns over the integral bracket ring, with no division at $d=0$. The latter observation preserves jets of the columns at $-1$.

## Free action and recovery from four bracket coefficients

Work over $\mathbb Q(z)$. On the three link states $b_1,b_2,b_3$ with one cup in the indicated position and two continuing strands, the Gram matrix $G$ has diagonal $d$, adjacent entries $1$ and other entries zero. Here $e_i=b_i b_i^t G$ by stacking modulo fewer through strands. Put
$$
 g=I+z e_3,\quad p=b_3+\frac{b_1-d b_2}{s-1},\quad
 \kappa=p^tGp=\frac{d(s-2)}{s-1},\quad P=pp^tG/\kappa,\quad Q=gPg^{-1}.
$$
Thus $Gp=(0,0,\kappa)^t$. On $\langle b_1,b_2\rangle$ the triple twist acts by $A^{-6}$, on $p$ by $A^6$. After dropping the scalar $A^{-24}$ on each generator, the two matrices are
$$
 M_X=I+(\lambda-1)P,\qquad M_Y=I+(\lambda-1)Q,
 \qquad \lambda=t^{-12}.
$$
No scalar remains on a commutator word. The common fixed space $\ker P\cap\ker Q$ complements the invariant plane $L=\langle p,gp\rangle$, as also follows from the formulas below.

Write
$$
 f=1+z\kappa,\quad j=1+\kappa/z,\quad
 R=fj=(s-1)^{-2},\quad r=gp-fp.
$$
On the plane take $(p,r)$ as the $P$ eigenbasis, with eigenvalues $1,0$. In this basis $Q$ has column-row expression $(f,1)^t(j,1-R)$. A $Q$ eigenbasis in the same eigenvalue order has transition matrix and inverse
$$
 T=\begin{pmatrix} f&1-R\\1&-j\end{pmatrix},
 \qquad
 T^{-1}=\begin{pmatrix} j&1-R\\1&-f\end{pmatrix}.
$$
In particular all entries are nonzero. Degrees at infinity measured in powers of $t$ lie in $[-3,1]$, since $f$ has degree one and $R$ degree $-2$.

**Freeness.** The action on $L$ is projectively free. Conjugate a nonempty freely reduced word to a cyclically reduced one. Powers of a single generator are clear. Otherwise cyclically permute so the cyclic runs alternate with exponents $m_1,\ldots,m_l\ne0$. Expand the trace of the product of alternating diagonal matrices $\operatorname{diag}(\lambda^{m_i},1)$ and basis changes $T,T^{-1}$. The term choosing the larger-degree diagonal entry at every run is the unique largest. Changing $k$ choices loses at least $12k$ in diagonal degree and affects at most $2k$ transitions, each gaining at most four. Therefore
$$
 \deg_\infty\frac{(\operatorname{tr} M)^2}{\det M}
 \ \ge\ 12\sum_i |m_i|-6l>0 .
$$
A scalar matrix gives the constant four, impossible.

**Reading the action.** Let $w=b_2^tG|_L$ and $\eta$ be the projection of $g b_2$ onto $L$ along the common fixed line. In the $P$ basis
$$
 w=(0,z\kappa),\qquad
 \eta=(z,-j z/(1-R))^t .
$$
Indeed $P g b_2=z p$ and $Q g b_2=0$. The through coefficient is the matrix element between the two cups, divided by the same element for the empty word. Since $b_2^t G g b_2=d+z=-1/z$, this gives
$$
 a_h=1-z w(M_h-I)\eta .                              \tag{2}
$$
Only the two-through quotient enters because the discarded states have no through strings after this partial closure.

There are four fixed words $k_i$ such that $a_{k_i h k_i^{-1}}$ together determine $M_h|_L$. In fact the orbit span of $C=\eta w$ under conjugation contains $E_{12}$ and $E_{22}$, by separating its two nonzero entries using $M_X$. Conjugate $E_{22}$ by $M_Y$. The resulting $(1,1)$ and $(2,1)$ entries are both nonzero, since the two off-diagonal entries of $M_Y$ and its $(2,2)$ entry $R+\lambda(1-R)$ are nonzero. Conjugating by $M_X$ separates the three weights $1,\lambda,\lambda^{-1}$ by interpolation, so the span also contains $E_{21}$ and $E_{11}$. Select four orbit members forming a basis and use (2) with the nondegenerate matrix trace pairing. More explicitly one can take $k_i=1,X^{-1},Y^{-1},Y^{-1}X^{-1}$. Since $Q\eta=0$, the first column of $M_Y C M_Y^{-1}$ is $\eta z\kappa(\lambda^{-1}-1)Q_{21}$, nonzero in both entries. Conjugating this matrix by $M_X$ separates these entries modulo the first two matrix units.

## Simultaneous tests and cost

Choose a large integer $m$. Set $H=\lfloor m^{1/3}\rfloor$ and $F=\lfloor m^{1/3}(\log m)^{2/3}\rfloor$. Make a list of leaf exponents
$$
 1,\ldots,H,\qquad q-1\quad(q\le F\text{ a prime power}).
$$
For the first list make a balanced binary commutator tree on leaves $X^i$, padding to the next power of two by repeats. Separately do the same for the second list. At each node, before taking the commutator, conjugate the second word by one of $1,X,Y$ so the children do not commute. This is always possible for nontrivial words in a free group. If they already commute they have the same translation axis in the free Cayley tree. At least one generator moves it, since the free action on the tree has no inversions and elements preserving a line act on it by translations and commute. The resulting word at every node is nontrivial. If any leaf specializes to identity, its whole tree becomes identity. Join the two trees by the same commutator rule, obtaining $U$.

For $k$ padded leaves of exponent at most $B$, the length in $X,Y$ is $O(k^2(B+1))$ by the recurrence $L(2k)\le4L(k)+4$. The number of prime powers up to $F$ is $O(F/\log F)$ by the usual Chebyshev bound for primes and the elementary $O(\sqrt F\log F)$ for higher powers. Consequently
$$
 |U|=O(H^3+F^3/(\log F)^2)=O(m).
$$
The separation into two trees avoids charging every small exponent for the larger field-size threshold.

For depth use the [Note 11 recursion](../../Detection_9/jones-moment-11/approximation.tex#L271)
$$
 (A_0,B_0)=(X,Y),\qquad
 (A_{i+1},B_{i+1})=(A_i B_i,A_i^{-1}B_i^{-1}).
$$
Each pair fails to commute. Otherwise $A_i$ preserves the axis of $A_iB_i$ since $B_{i+1}=A_i^{-1} A_{i+1}^{-1} A_i$, contrary to the preceding noncommutation. At either $t=1$ or $t=-1$ both ordinary bracket matrices start at identity in the full tangle algebra. Orders of agreement of two invertible elements with identity add as lower bounds under commutation by $[a,b]-1=((a-1)(b-1)-(b-1)(a-1))a^{-1}b^{-1}$. Since $A_{i+2}=[A_{i+1},B_i]$ and the two elements at each positive level are conjugate up to inversion, the orders are at least the Fibonacci numbers $F_{i+1}$ with $F_1=F_2=1$. Work locally at every lift in $A$, where the change of variable to $t$ has nonzero derivative. Take $V=A_{\lfloor\log_2 m\rfloor}$. Its length is at most $m$ and the order at both points is $\Omega(m^\alpha)$.

Finally take a nontrivial commutator of $U$ and a conjugate of $V$ by the same three choices. Call it $h_0$. It has length $O(m)$. Its conjugates $h$ preserve all this agreement. At each tested complex root with $t^3\ne1$ a leaf disappears, so $B_h$ has the empty-word column. At $1$ and $-1$ the depth calculation applies, including on the entire glued diagram. At the primitive cube roots $V_h=1$ for every knot by taking $A=e^{\pm\pi i/3}$, where $d=1$, $A+A^{-1}=1$ and $-A^3=1$. Consequently the integral Laurent polynomial $V_h-1$ is divisible by $t^i-1$ for every listed exponent $i$, by monic division and evaluation at all complex roots. This proves the two field assertions by reduction, including in characteristics dividing some tested exponents.

## Distinctness, prime types and minimum crossing number

Conjugate $h_0$ once more so its reduced word starts and ends in the letter $Y$ with either sign. For example, use $Y^{|h_0|+1}$ as conjugator, since a nontrivial commutator word is no pure power of $Y$. Now conjugate by all positive length-$m$ words ending in $X$. The $2^{m-1}$ reduced words are distinct since the two seams are free of cancellations. Their plane matrices are distinct by freeness. Applying the four fixed conjugators in (2) gives at least $2^{(m-1)/4}$ distinct through coefficients across the four lists. Discard the value one. Formula (1) has fibers of size at most two in the remaining values. This retains exponentially many distinct nonunit Jones polynomials.

For each retained value the ball is nonrational. In fact its cap is one and a rational ball has reflected polynomial one. The identity $sP_{B_h}=1-(1-s)a_h\bar a_h$ from [Note 17](../../Detection_9/jones-moment-17/curvature17.tex#L216) would give $a_h\bar a_h=1$, hence a signed monomial. Agreement with one to order two at $t=1$ then gives $a_h=1$, which was discarded. The unknot cap precludes any local knot. Thus the double branched cover of the ball is irreducible with incompressible boundary by the prime tangle criterion as used in [Note 12, §4](../../Detection_9/jones-moment-12/joint-review.md#L39). Gluing these two covers gives an irreducible cover. A nontrivial connected sum would split this cover as a connected sum of two manifolds different from the sphere by the branched covering theorem, as in [Note 18](../../Detection_9/jones-moment-18/fillings18.tex#L557). Each retained knot is prime.

Each generator costs a bounded number of crossings. Including both copies and the four possible conjugators the diagram cost is at most $C m$ for an absolute $C$. The number of knot types of minimum crossing number at most $n$ is at most exponential in $n$. For example encode a connected plane projection by a rooted plane spanning tree, the distribution of the remaining edge ends among the tree corners, and a noncrossing matching in the complementary disk of a tree neighborhood. All three counts are at most exponential by the Catalan and binomial bounds. Crossing choices and orientation cost another exponential factor at most. Discarding types with $c(K)<\epsilon m$ for sufficiently small fixed $\epsilon>0$ therefore retains exponentially many. Take $m=\lfloor N/C\rfloor$ and decrease the common constant $b$ as needed.

## Scope

The construction leaves open whether **one** crossing exterior must be nonunimodular over the full integral Laurent ring on some minimum diagram of every nontrivial prime of determinant one and zero curvature. A unit knot has unimodular columns by direct gluing. The examples here have full polynomial different from one. No contradiction to the unrestricted crossing assertion, upper count on prime units, or solution of detection follows. The unresolved step is to use primality and crossing minimality to force a witness without a field-size cutoff. The test above shows that a fixed field list or a uniform smaller size cutoff cannot supply that step.

The finite check in [synth.py](synth.py) tests the representation and contraction formulas against the original cup matrices and verifies sample jets and field reductions. Run `python3 -IB jones-moment-27/synth.py` from the Detection_10 directory. It compared 96 contractions at three finite-field parameters and checked the orbit ranks. For $[X^5,Y^7]$ it computed $V-1$ directly from the cup action and (1), finding 285 terms with extreme exponents $-168,118$. It verified divisibility by $t^i-1$ for the ten listed test orders in the script, agreement through at least degree three at both signs and all nonzero parameters over six prime fields. These finite checks supplement the symbolic proof.
