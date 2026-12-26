# What overlapping crossing cuts determine

Starting point [Note 26](README.md), local Notes 01–25 and archive revision `9886e08473f894aaa4a4941c458e15037a510631`. The target is to show that every oriented classical knot in the three-sphere with normalized Jones polynomial one is an unknot. The results below apply to any diagram, including a minimum diagram. They leave detection and finiteness of prime exceptions open.

For a five-crossing patch we can recover the squared modulus of the Jones polynomial from **four unmarked reflected doubles of crossing complements**. For example, write $P_i$ for their reduced brackets divided by the loop value. At $t=2$ in characteristic $101$, every Jones unit with the patch satisfies

$$
  P_1+73P_3+56P_4+99P_5=1.
$$

Even without the unit assumption, the four Laurent polynomials cannot all coincide. A second result uses just one cut. It excludes every gluing of $R(3,1)R(4,1)$ to every tangle of reflected bracket $d$, although both the coefficient ideal and the [Note 17 norm test](../jones-moment-17/curvature17.tex#L990) pass.

## Two linear forms at a cut

Use $z=A^{-2}$, $t=z^2$, $d=-z-z^{-1}$, $s=d^2$, $v=1-s$, $\Lambda=\mathbb Z[t^{\pm1}]$. The bar sends $A$ to $A^{-1}$. Write $N(f)=f\bar f$. A tangle $T$ has bracket column $u$, with through and cup-cap matchings in that order. Put

$$
 G=\begin{pmatrix}d&1\\1&d\end{pmatrix},\qquad
 H(T)=\bar u^t G u,\qquad P_T=H(T)/d.
$$

Here $H$ is the bracket obtained by gluing to the reflected copy. It is unchanged by independent boundary re-marking of $T$ before forming the double. The twist matrices preserve the displayed form. The parity calculation and integrality of $P_T$ are in [Note 17, §§1 and 19](../jones-moment-17/curvature17.tex#L108). Explicitly, choose monomial factors so that

$$
 u=(a,zc)^t,\qquad w=(ze,g)^t,\qquad a,c,e,g\in\Lambda .
$$

Indeed a change of smoothing reverses parity of the closed circle count after through closure, and the two output matchings differ by one in their closure count. This gives the indicated exponent classes modulo four in $A$. For example
$P_T=N(a)+N(c)-(t\bar a c+\bar c a)/(1+t)$, whose numerator in the fraction vanishes at $-1$.

Let $W$ be the complementary tangle with column $w$. Write $J=u^tGw$ and $F=\det(\bar u,w)$. Thus $J$ is the ordinary bracket up to phase, and $N(J)=N(V_K)$ for a knot gluing. Define

$$
 A_0=t c-(1+t)a,\qquad B_0=a-(1+t)c.
$$

Then

$$
 \begin{pmatrix}J\\F\end{pmatrix}
 =\begin{pmatrix} A_0&B_0\\ -\bar c&\bar a\end{pmatrix}
   \begin{pmatrix}e\\g\end{pmatrix},\qquad
 \Delta=A_0\bar a+B_0\bar c=-(1+t)P_T.                 \tag{1}
$$

The Gram determinant on $\bar u,w$ gives

$$
 N(J)=sP_TP_W+vN(F).                                  \tag{2}
$$

A Jones unit has $J=\pm t^k$, so we may divide $w$ by $J$ in $\Lambda$ without changing $P_W$. All the arguments below allow a single unit gluing, without hypotheses on any other filling.

## Interacting cuts in an arbitrary patch

Fix a two-string patch $T$ of a diagram, allowing its exterior $W$ to vary. The local crossings are indexed by $i$. Use either of the two crossing conventions $X_\epsilon=I+z^\epsilon E$ where $\epsilon=\pm1$. Let $m$ be the row mapping $y=(e,g)^t$ to $J$. Define the row $r_i$ by the same evaluation with just the $i$th crossing changed to the formal skein element

$$
  \frac{I-t^\epsilon z^\epsilon E}{1+t^\epsilon+t^{2\epsilon}}.     \tag{3}
$$

In this computation retain the original phase convention throughout. The denominator in (3) is harmless over $\mathbb Q(t)$. Both entries of each row are in this field by parity, or directly by taking the two basis fillings.

Let $W_i$ be the complement of the $i$th crossing in the whole diagram, with $P_i=P_{W_i}$. The substitution in (3) computes the second form in (1) at the crossing, up to phase. In fact if the complement there has coordinates $(z e_i,g_i)$, the two smoothing brackets are $-(1+t)e_i+g_i$ and $z e_i+d g_i$. Substitution gives $g_i-e_i$ for the positive convention and $g_i-t e_i$ for the negative convention, the determinants with the respective conjugate columns. Since a crossing has $P=1$, (2) gives

$$
 s P_i=N(m y)-vN(r_i y).                               \tag{4}
$$

Each $P_i$ discards the marking of the crossing complement. Only the patch needs to be marked.

**Two or three observations for units.** Suppose $V_K=1$. Normalize $m y=1$ and parametrize its solutions over $\mathbb Q(t)$ by $y=y_0+\lambda y_1$, with $y_1\ne0$ in the kernel. At each site with $b_i=r_i y_1\ne0$ put $h_i=-r_i y_0/b_i$. Equation (4) becomes

$$
 N(\lambda-h_i)=\frac{1-sP_i}{vN(b_i)}.              \tag{5}
$$

For two prescribed $P_i$ with distinct $h_i$ there are at most two possible normalized exterior bracket vectors, across arbitrary exterior tangles. For three prescribed $P_i$ with

$$
 \det\big[(h_i,\bar h_i,1)\big]_{i=1,2,3}\ne0,
$$

there is at most one. Indeed subtracting the first equation from the second gives a linear equation in $\lambda,\bar\lambda$ with both coefficients nonzero. Solving for $\bar\lambda$ in terms of $\lambda$ and inserting into (5) yields a genuine quadratic. The third equation under the stated determinant condition gives two independent linear equations. These are statements over the field. An actual solution must also be integral after normalization.

**Four observations even without unity.** Write $L(r)=(r_1\bar r_1,r_1\bar r_2,r_2\bar r_1,r_2\bar r_2)$ for a row $r$. With four sites form a matrix $M$ whose rows are $L(m)-vL(r_i)$. If $M$ is nonsingular then

$$
 (e\bar e,e\bar g,g\bar e,g\bar g)^t
       =sM^{-1}(P_i)_i,\qquad N(V_K)=sL(m)M^{-1}(P_i)_i.        \tag{6}
$$

This follows from (4). Thus the bracket line of the exterior is determined, since the column space of $y\bar y^t$ is that line. It is nonzero for knot closures by $V_K(1)=1$. The identity $sL(m)M^{-1}(P_i)_i=1$ is equivalent to polynomial unity for a knot. Indeed a Laurent polynomial of norm one is a signed monomial, and $V_K(1)=1,V'_K(1)=0$ fix its sign and exponent. The latter identities follow by taking the value and first derivative of the Jones skein relation at one, since the two-component smoothing has value $-2$.

## Explicit patches

Start at $I$ and apply the letters in the printed order. $U$ stacks $X_+$ and $L$ swaps the two coordinates, stacks $X_-$, then swaps back. Thus on $(a,c)$ the operations read

$$
 U:(a,c)\mapsto(a,a-tc),\qquad L:(a,c)\mapsto(c-t^{-1}a,c).
$$

To obtain row $r_i$ use a modified letter at site $i$. If the ordinary letter is $D$ and its sign is $\epsilon$, use
$(\mathrm{Id}-t^\epsilon(D-\mathrm{Id}))/(1+t^\epsilon+t^{2\epsilon})$. The final row is $(A_0,B_0)$ of (1). Positions start at one.

For $ULUL$ use sites $1,3,4$. If $m=(m_1,m_2)$ take $g=\lambda$ and $e=(1-m_2\lambda)/m_1$. At $t=2$ over $\mathbb F_{101}$, so $t^{-1}=51$, the rows $(h_i,\bar h_i,1)$ are

$$
 \begin{pmatrix}
 51&1&1\\40&61&1\\90&79&1
 \end{pmatrix}.
$$

Their determinant is $34$. This proves the nonzero rational function condition of (5).

For $ULULU$ use sites $1,3,4,5$. At the same specialization $s=55$,

$$
 L(m)=(59,43,7,77),\qquad
 M=\begin{pmatrix}
 55&98&49&55\\21&12&68&55\\55&22&99&55\\55&72&36&94
 \end{pmatrix},\qquad \det M=35.
$$

Hence (6) applies and $sL(m)M^{-1}=(1,73,56,99)$ at that specialization. More generally the four $P_i$ cannot coincide as polynomials. Otherwise, writing their common nonzero value as $P$, (6) would make $y\bar y^t$ equal to $P$ times the matrix formed from $sM^{-1}(1,1,1,1)^t$. That matrix has rank two over the rational function field since it reduces to $\left(\begin{smallmatrix}1&98\\52&49\end{smallmatrix}\right)$ of determinant $3$ at the displayed specialization. This argument needs no nonvanishing of $P$ at the chosen point.

A rational tangle has $P=1$, since twists preserve $H$ and $H(I)=d$. Thus at least one of these four crossing complements is nonrational. In fact at least one has bracket different from every rational bracket up to phase. This does not exclude the patch in an unknot.

## Refining the norm condition at one cut

Fix an arbitrary marked $T$. Prescribe just $P_W$ and allow all exteriors with that value, regardless of topology or marking. If a unit results, $R=F/J$ is integral Laurent, with

$$
 N(R)=Q=\frac{1-sP_TP_W}{v}.
$$

In addition to this norm condition, inverting (1) forces

$$
 \frac{e}{J}=\frac{\bar a-B_0R}{\Delta},\qquad
 \frac{g}{J}=\frac{\bar c+A_0R}{\Delta}                 \tag{7}
$$

to be integral. In particular these numerator congruences must hold at **every** root of $\Delta$ in every field, with $t\ne0$. The integrality of both entries together with the norm condition suffices at the formal skein level, by (1) and (2). Realizing a formal vector as a tangle is a separate problem.

**Finite ambiguity.** If $P_T$ is nonconstant, there is at most one normalized exterior vector per factorization $Q=N(R)$ up to Laurent units. In particular there are finitely many, even if infinitely many topological exteriors have the prescribed $P_W$.

To prove this, assume some unit gluing exists. The columns are primitive over $\Lambda$ by the gluing formula. The polynomial $P_T$ cannot have a cyclotomic factor. At $t=e^{2\pi i/n}$ for $n\ge4$, and also at $t=1$, the matrix $G/d$ is positive definite since $|d|>1$. The vector $u$ cannot vanish, so $P_T>0$. For $n=3$ choose $A=e^{\pi i/3}$. Then $d=1$, and summing the two smoothing weights at every crossing gives $A+A^{-1}=1$. Hence $P_T=1$. At $t=-1$ the expression for $P_T$ gives

$$
 P_T(-1)\equiv a(-1)^2+c(-1)^2-a(-1)c(-1)\pmod2,
$$

by differentiating the numerator of the fraction. Primitivity makes the right hand side odd. These values and rationality of the coefficients exclude every cyclotomic factor.

Also $P_T$ is reciprocal. If nonconstant it therefore has a nonzero complex root $\alpha$, and $\alpha$ cannot be a root of unity. At this root at least one of $A_0,B_0$ is nonzero by the unit identity. Equation (7) fixes $R(\alpha)$ uniquely. It is nonzero since $Q(\alpha)=1/v(\alpha)$. Two associates with the same value there have ratio $\pm\alpha^j=1$, hence coincide. Only finitely many associate classes of factors are possible in the Laurent unique factorization domain since $Q(-1)=1$. This proves the assertion.

**At a crossing of a unit.** If the complement has $P_W=1$, its bracket is a rational tangle bracket up to a monomial factor. Indeed change common markings to put the crossing side at $I$. Normalizing $J=1$ now gives $g-(1+t)e=1$, and (2) gives $N(g)=1$. Therefore $g=(-t)^k$ by $g(-1)=1$, and $e=(g-1)/(1+t)$. These are exactly the normalized vectors obtained by applying $L^k$ to $E$ on the other side. One step sends $(e,g)$ to $(e-g,-tg)$ after normalizing. Conversely a rational bracket up to phase gives $P_W=1$. This proves an equivalence of bracket conditions in a unit diagram. It does not prove the complement rational topologically.

## A separation at seven crossings

Put $T=R(3,1)R(4,1)$ in [Note 17 conventions](../jones-moment-17/curvcheck.py), with vertical stacking and $R(p,1)$ the swap of $U^{-p}I$. Direct multiplication gives

$$
 \begin{aligned}
 a&=t^{-1}-2t^{-2}+3t^{-3}-3t^{-4}+2t^{-5}-t^{-6},\\
 c&=-1+t^{-1}-2t^{-2}+2t^{-3}-t^{-4}.
 \end{aligned}
$$

The resultant of $t^6 a,t^4 c$ has absolute value one. For $P_W=1$,

$$
 Q=N(f),\qquad f=t^6-t^5-t^2+t-1.
$$

The reduction of $f$ modulo two has no divisor of degree one, two or three, so $f$ is irreducible. Its reciprocal is a different associate class. Every $R$ satisfying the norm identity is therefore $\pm t^k f$ or $\pm t^k\bar f$.

Work at $t=71$ modulo $89$. The ordered values of $(\Delta,A_0,B_0,\bar a,\bar c,f,\bar f)$ are $(0,57,43,35,84,6,29)$. Thus (7) forces $R=35/43$, a square. Yet $-1$ and $71$ are squares while $6,29$ are nonsquares, by raising to the power $44$. This contradiction excludes all unit gluings with $P_W=1$, beyond the two individual tests. In particular it excludes every rational filling. The arborescent conclusion of Note 17 already handles nontrivial arborescent knots. This calculation also applies when the exterior is specified only by its reflected bracket.

## Limit of the simultaneous primitive tests

Without data on the exterior there is an exact algebraic limitation. For every classical $T$ with $(a,c)=\Lambda$, there exists a formal exterior $(ze,g)$ over $\Lambda$ giving $J=1$. In fact the row $(A_0,B_0)$ generates the unit ideal. The matrix taking $(a,c)$ to that row has determinant $1+t+t^2$, so the row ideal contains this cyclotomic polynomial. Modulo it, $B_0$ is a unit. Indeed it is the $E$-closure bracket up to phase, and at $A=e^{\pi i/3}$ the bracket of that closure is one, as above. The phase there is a signed power of the primitive cube root $t$. Thus the row ideal contains $1$.

Using this single formal exterior, every complementary bracket vector at an internal crossing of $T$ is simultaneously primitive, since gluing in its crossing recovers $1$ up to a unit. More generally any collection of cuts contained in $T$ passes the analogous coefficient ideal tests in the full bracket ring by the same linearity. No geometric realization of this exterior has been proved. Consequently the internal coefficient ideals by themselves cannot obstruct a unit completion in the formal skein module once the outer vector is primitive.

**First unresolved step.** For a nontrivial prime of minimum crossing number among hypothetical nontrivial prime units, the relations (4)–(7) are necessary at every applicable cut. They do not force even one inconsistent set of actual reflected doubles in a minimum diagram. In particular (6) recovers the unit identity from different input data, and gives no proof that these data are impossible. Neither the presence of a given rational patch nor a simplifying move follows from the calculation. No growth estimate follows here.

[The check](arithcheck.py) runs with `python3 -IB jones-moment-26/arithcheck.py` at the workspace root. It uses exact Laurent multiplication, the two local bracket scripts and standard-library arithmetic. For the five-crossing patch it independently computes all sixteen reflected pairings by opening the specified crossing and stacking the remaining portions.
