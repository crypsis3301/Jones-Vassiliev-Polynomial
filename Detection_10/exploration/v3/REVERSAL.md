# Two distinct knots with the same Jones polynomial and trivial Alexander module

[Standalone replay](reversal.py) · [Five-strand inputs](../v2/FIVE.md)

**Theorem.** For every integer $m$ the two knots below have trivial integral Alexander module and the same ordinary Jones polynomial $V_m$. Their common polynomial satisfies

$$
V_m(q)\equiv 1\pmod{30},\qquad V_m(9)=5\pmod{11}.
$$

Here $q=A^{-4}$ and $9=2^{-4}\pmod{11}$. With one meridian fixed to the cycle $(0\,1\,2\,3\,4)$, their numbers of $A_5$ representations are respectively **one and six**. The polynomials $V_m$ are pairwise different for all sufficiently large positive $m$.

The comparison is exact over the Laurent ring. The second evaluation excludes $V_m=1$ throughout this family. Whether a nontrivial classical knot has Jones polynomial one remains open.

## Construction

Read words from top to bottom. A letter $i$ denotes the positive braid generator $\sigma_i$ and $-i$ denotes its inverse. Write $[a,b]=aba^{-1}b^{-1}$. Use $W,Z$ from [the five-strand calculation](../v2/FIVE.md), reproduced in $\,\mathrm{inputs}()$ of the replay. Include $W$ on the first four strands. Put

$$
D=[W,Z],\qquad k=15+30m,\qquad H=[D,\sigma_1^k].
$$

Let $P$ close outputs four and five back to inputs four and five, respectively, by nested arcs on the right. The remaining three strands enter at the top and leave at the bottom. Let $\Delta=\sigma_1\sigma_2\sigma_1$ and put

$$
\begin{aligned}
X_0&=\Delta, &Y_0&=\sigma_1\Delta^{-1}\sigma_1^{-1},\\
X&=P(X_0\,\sigma_1^{-1}H\sigma_1\,\sigma_3\sigma_4),&
Y&=P(Y_0\,\sigma_1H\sigma_1^{-1}\,\sigma_3\sigma_4).
\end{aligned}
$$

Take ordinary trace closures in the following order.

$$
K_m=\widehat{YXYYXX},\qquad L_m=\widehat{YXXYYX}.
$$

The replay checks $D$ is pure, so $H$ is pure. The two final stabilizations route the third output of each three-braid through both extra strands. Thus there are no internal circles. The endpoint permutations of $X,Y$ are $(1\,3),(2\,3)$, respectively, in one-based numbering. Both words induce a three-cycle. Every braid strand points down, including the two strands closed on the right. All return arcs are free of crossings. Consequently the writhe of each tangle is its braid exponent sum, and both closures have the same writhe.

If $H$ is erased, the two extra crossings in each box undo as curls. Then $Y_0^2=X_0^{-2}$ since $\Delta^2$ is central in $B_3$. Both products reduce to $Y_0X_0=\sigma_1\sigma_2^{-1}$, whose closure destabilizes to the unknot.

## Equality over the Laurent ring

Normalize the bracket with first circle one, loop factor $\delta=-A^2-A^{-2}$ and crossing $AI+A^{-1}e_i$. Multiply each tangle by its writhe correction $(-A^3)^{-w}$. In the three-strand Temperley–Lieb algebra, let $s,t$ be the respective coefficients of the identity diagram in $X,Y$. They multiply under stacking. Denote the two-dimensional matrices of $X,Y$ by $M,N$, using the convention

$$
e_1\mapsto\begin{pmatrix}\delta&1\\0&0\end{pmatrix},
\qquad e_2\mapsto\begin{pmatrix}0&0\\1&\delta\end{pmatrix}.
$$

For any element with scalar $u$ and matrix $B$, its closure evaluates to
$(\delta^2-2)u+\operatorname{tr}(B)$. This follows on $1,e_1,e_2,e_1e_2,e_2e_1$, whose closures are $\delta^2,\delta,\delta,1,1$.

Set $x=\operatorname{tr}M$, $y=\operatorname{tr}N$, $z=\operatorname{tr}(MN)$, $a=\det M$, $b=\det N$ and

$$
c=xyz-ay^2-bx^2+ab.
$$

Substitute $M^2=xM-aI$ and $N^2=yN-bI$ in the two traces. Cyclicity and $\operatorname{tr}((NM)^2)=z^2-2ab$ give

$$
\operatorname{tr}(NMN^2M^2)=\operatorname{tr}(NM^2N^2M)=zc.
$$

In particular both knots have exactly the same polynomial

$$
V_m(A^{-4})=(A^4+A^{-4})(st)^3+zc. \tag{1}
$$

The equality holds for arbitrary three-string tangles whenever these normalizations apply. In fact, reversing the order of any word in two such tangles preserves the matrix trace. For a generic pair over an algebraically closed field of characteristic zero, diagonalize the first matrix. A diagonal conjugation then transposes the second, since both its off-diagonal entries are nonzero, while preserving the first. Take the transpose of the whole product and use cyclicity. The resulting polynomial identity has integer coefficients and extends to all pairs. The two displayed words are reverses up to cyclic shift.

## Alexander module and the coefficient congruence

The replay verifies $Z$ is the identity under the unreduced Burau representation over $\mathbb Z[q^{\pm1}]$. Thus $D$ and $H$ act trivially there. To see the integral implication, take the Alexander presentation on arcs with each positive crossing replacing the incoming pair of generators $(u,v)$ by $((1-q)u+qv,u)$. Use the inverse rule for a negative crossing. On row vectors of formal arc generators this uses the transpose of the replay block $B_i$. For $S=\operatorname{diag}(1,q,q^2,q^3,q^4)$ we have $B_i^T=S B_i S^{-1}$, including the inverse letters. Consequently the entire word in the transposed blocks is also the identity in the same letter order. Inside each copy of $H$ all five strands point down and have the same variable. Eliminating successive outgoing generators uses only relations with coefficient one on the eliminated generator. The boundary relations are exactly those of five straight strands. The eliminations also preserve the map sending every arc to $1$, whose kernel in this arc module is the integral Alexander module by the Wirtinger chain complex. Erasing all copies of $H$ therefore gives the Alexander module of the unknot.

With the crossing scalar $A$ stripped, $W$ is the identity in the four-strand diagram algebra modulo 30. The replay checks this coefficientwise, retaining the full Laurent variable $A^{-2}$. This identity persists after adding a fifth strand and passing to the two commutators. Each $H$ has exponent sum zero, so replacing it by the identity preserves the writhe correction. The erased closures give $V_m\equiv1\bmod 30$ in the Laurent ring.

## A single evaluation excludes unity

At $A=2$ over $\mathbb F_{11}$ we have $A^{-2}=3$ and $\delta=4$. The stripped crossing $I+3e_1$ satisfies $(T-I)(T-2I)=0$ and hence $T^{10}=I$. The scalar stripped from $\sigma_1^k$ cancels against that from $\sigma_1^{-k}$ in $H$. Thus every $m$ gives the same evaluation as $k=15$. The replay computes the two five-strand diagram expansions, caps the last two strands and obtains

$$
(s,t,x,y,z,a,b,c)=(1,4,5,6,0,7,10,8)\pmod{11}.
$$

Equation (1) gives $3\cdot 4^3=5\bmod 11$.

There must be infinitely many different common polynomials. Over $\mathbb Q(A)$ put $E=e_1/\delta$, an idempotent. The stripped factor for $\sigma_1^k$ is $I-E+LE$ with $L=(-A^{-4})^k$, and its inverse uses $L^{-1}$. With $L$ independent, the closed expression is a Laurent polynomial in $L$ over $\mathbb Q(A)$. It takes the value one at $L=1$ by erasure and a different value at $L=(-A^{-4})^{15}$ by the calculation above. Clear denominators by a single Laurent polynomial in $A$. For large positive odd $k$ the finitely many nonzero coefficients of $L^j$ then occupy disjoint exponent intervals translated by $-4kj$. At least one of the extreme indices $j$ is nonzero. The corresponding extreme degree varies strictly with $k$. Dividing by the fixed denominator preserves distinctness.

## The coloring distinction

Use the conjugacy class $C$ of $(0\,1\,2\,3\,4)$ in $A_5$, ordered lexicographically on zero-based one-line permutations. Its twelve entries are numbered $0,\dots,11$. A positive crossing replaces $(u,v)$ by $(uvu^{-1},u)$, the inverse crossing by the inverse permutation. By the Wirtinger presentation, closed assignments are exactly representations with meridians in $C$. The replay verifies that the 30th power of a crossing acts trivially on $C^2$, so it suffices to evaluate $k=15$.

For each box start with all five colors, apply the word and retain the assignment when the last two outputs equal their respective inputs. Record the first three inputs and outputs with multiplicity, since distinct internal assignments count separately. Simultaneous conjugation commutes with the action. The replay evaluates one representative per orbit and restores all distinct five-tuples. Each box has 1,908 retained assignments.

Compose these relations in word order and close on the diagonal. Fix the first incoming color to index zero. The first word has only the constant assignment. The second has the constant assignment and one assignment for each starting triple

$$
(0,9,j),\qquad j\in\{1,2,5,7,8\}.
$$

The count with a prescribed first meridian is independent of that choice of meridian by conjugacy. Reversing orientation inverts meridians, and $C$ is inverse-closed. These counts therefore distinguish the knots even without choosing orientations.

## What an exact unit would require

For any variation retaining the same erased pair and the diagram congruence modulo 30, there is a further restriction when $st=1$. In that case (1) equals one exactly when

$$
z=1-A^4-A^{-4},\qquad c=1.
$$

Indeed the erased matrices have $x=y=0$, $ab=1$ and $st=1$, hence $c=1$ and $z=1-A^4-A^{-4}$. These values persist modulo 30. If the full value in (1) is one, then $zc=1-A^4-A^{-4}=-A^{-4}\Phi_{24}(A)$. Irreducibility forces one factor to be a signed Laurent monomial. Its reduction rules out $z$, and $c\equiv1\bmod 30$ forces $c=1$. The converse follows directly from (1). In particular the shorter closure $\widehat{YX}$ would already have Jones polynomial one. This condition assumes $st=1$, which fails for the family above by the displayed evaluation.

## Replay

From the project root, run with Python 3.10 or later. Only the standard library is used.

~~~sh
python3 -I -B exploration/v3/reversal.py
~~~
