# Branching at a fixed root

The [target](target.md) is global Jones detection, and in particular whether the number of oriented nontrivial prime exceptions can be positive and finite. I started from 9886e084 plus local Notes 08–16, [selection](selection.md) and the reflected-double calculation in [free](free.md). This is a candidate argument for review.

## Result

For every even \(12\le k\le26\), put \(x=\exp(2\pi i/k)\). For every **arborescent knot** \(K\),
\[
 |V_K(-x)|\ge1,
 \qquad
 |V_K(-x)|=1\quad\Longleftrightarrow\quad
 K\text{ is equivalent to }U\text{ by }k\text{-moves}.
\]
A move inserts or deletes \(k\) consecutive half twists of either handedness on two arcs in a ball. In the equality case the proof constructs a simplification by moves on rational tangles and isotopies, allowing connected sums along the way. One can use a different simplification for each \(k\). In particular **every** ordinary unit has this move property on each arborescent summand, by multiplicativity and the Laurent unit test in [free](free.md).

There is also an obstruction without any rationality hypothesis. Choose \(|A|=1\), \(0<d=-A^2-A^{-2}<1\), \(s=d^2\), \(v=1-s\). Write \(P=H/d\) in the notation of [free](free.md). Suppose two sides of a four-point cut are each built by stacking arbitrary tangles with \(-P\ge C>0\), with arbitrary boundary changes before and after every stack. If
\[
 sC\ge v,\qquad sC^2>1 ,
\]
no such gluing gives a unit. One may also append rational factors with \(Y=|a|^2\ge1\) anywhere after a negative piece is present. No bound on branching or the number of insertions is involved. This works at one common point, which need not be a root of unity.

## Exact inequalities

The bracket vector is \(a I+b E\), \(I\) vertical, \(E\) the cup-cap, \(E^2=dE\). Then \(Y=|a|^2\) and \(Z=|a+db|^2\) are multiplicative and \(sP=Z-vY\). The Gram determinant of the two sides, using conjugation on the first vector, gives
\[
 |V_K(A^{-4})|^2=sP_1P_2+v|\det(\overline{T_1},T_2)|^2
\]
in compatible markings. These identities follow by expanding with the matrix having diagonal \(d\) and off-diagonal \(1\). Each boundary half twist preserves this Hermitian form by reflection and cancellation. In particular \(P=1\) on rational tangles.

When \(P_i=-u_i<0\), the stack has \(P=-u\) with
\[
 vu=Z_1Z_2+Z_1u_2+Z_2u_1+s u_1u_2 .
\]
Thus \(su/v\ge (su_1/v)(su_2/v)\). At \(sC\ge v\), both lower bounds \(u_i\ge C\) propagate, even if both \(Z_i\) vanish. Appending a rational factor of squared through-coordinate \(y\) gives \(u_{\rm new}=u(s+vy)+vY(y-1)\ge u\) for \(y\ge1\). This proves the arbitrary-tangle assertion.

## Rational inputs at an even root

Set \(d=2\sin(\pi/k)>0\) using \(A^{-4}=-x\). The following gap works for every even \(k\ge12\). Here \(B_j\) is the vertical two-braid with exponent \(j\). Every marked rational tangle \(R\) has exactly one of these alternatives.

1. \(Y=0\), and \(R\) is equivalent by \(k\)-moves to \(E\).
2. \(Y=1\), and \(R\) is equivalent by \(k\)-moves to some \(B_j\).
3. \(Y\ge a_*=4-s\). If \(R\) does not pair its ends like \(E\), then \(Y\ge b_*=(3-s)^2\).

Here and below a rational tangle means a boundary image of a matching. We give the disk calculation to specify which triangle group and which geometric conjugate are used. Compare [Funar–Kohno, §§3.2–3.4](https://arxiv.org/pdf/0907.0568#page=13) on Burau images at roots of unity and the triangle reflection presentation.

On positive lines the Poincaré disk coordinate is \(z=\sqrt v\,a/(a+db)\), by the formula for \(sP\). The vertical twist \(U\) multiplies \(a+db\) by \(x\) while preserving \(a\), up to common phase. A quarter-turn \(S\) interchanges \(a,b\). Their disk actions are
\[
 z\mapsto x^{-1} z,\qquad z\mapsto \frac{\sqrt v-z}{1-\sqrt v z}.
\]
The first rotates around the vertex \(E=0\) by one step, the second is the half turn exchanging \(E,I=\sqrt v\). Their distance \(D\) satisfies \(\cosh(D/2)=1/d\). The equilateral triangle of side \(D\) has angle \(2\pi/k\) since \(\cosh D/(1+\cosh D)=1-s/2\). Subdivision at edge midpoints and the center gives the reflection triangle of angles \(\pi/2,\pi/3,\pi/k\). Thus these actions generate its orientation-preserving group, with presentation
\[
 \langle S,U\mid S^2=(SU)^3=U^k=1\rangle .
\]
Indeed \(S,U\) are the rotations given by successive pairs of reflections along the sides through the edge midpoint and through \(E\), using the shared side. Reversing the rotation convention at \(E\) gives the same presentation. The orbit of \(E\) consists of the vertices in the equilateral tiling, with stabilizer \(\langle U\rangle\).

Equality of orbit vertices implies equivalence of the corresponding rational tangles by \(k\)-moves. In fact \(S^2\) and \((SU)^3\) act trivially on rational tangles up to isotopy ignoring framing. At \(x=1\) they act trivially projectively on the slope pair \((a,A^2 b)\), since \(S\) is \((p,r)\mapsto(-r,p)\) and \(U\) is \((p,r)\mapsto(p,r+p)\) up to phase. Apply [Sikora, §2.1 and Corollary 19](https://arxiv.org/pdf/2005.08162#page=15) for rational classification. A letter block \(U^{\pm k}\) can be removed by a move, also inside a word, since outer operations transport its supporting ball. The residual stabilizer fixes the initial \(E\) up to curls. Every rational tangle is represented by such a word by the continued fraction construction. Evenness of \(k\) makes the endpoint pairing constant on each vertex.

At distance \(L\) from \(E\) the rational vector satisfies \(\sinh(L/2)=\sqrt{vY}/d\). In particular the origin has \(Y=0\) and its neighbors \(U^j I\) have \(Y=1\). The vertices reached by one more edge from \(I\), making angle \(2m\pi/k\) with the direction back to \(E\), have
\[
 \sqrt Y=\frac{|\sin(m\pi/k)|}{\sin(\pi/k)}
\]
by the hyperbolic cosine law. They are \(S U^{\pm m} I\). Up to rotation around \(E\), the \(m=\pm2\) vertices therefore pair like \(E\), since the rotated even braid does.

To see that no closer values were missed, every vertex other than \(E\) has a strictly closer neighbor. Choose an edge making angle at most \(\pi/k\) with the direction to \(E\). For \(L\ge D\), the cosine law gives strict decrease because \(\cos(\pi/k)>\tanh(D/2)\coth D=1-s/2\). No vertex lies strictly between distances \(0\) and \(D\), as follows also from the midpoint bisectors of the reflection tiles incident to \(E\). More explicitly, the unions of small reflection triangles at each equilateral vertex contain the open disk of radius \(D/2\) about it, and their interiors are disjoint. A closest vertex beyond the first neighbors thus has to be adjacent to a first neighbor, with minimum \(Y=a_*\). At each \(m=\pm2\) vertex, two consecutive neighbors are first neighbors of \(E\), and the direction to \(E\) bisects their angle by the symmetry of the two equilateral triangles sharing their common edge. The next two directions, at \(3\pi/k\) from that bisector, give \(m=\pm3\) relative to a first neighbor, and all other directions go at least as far by the cosine law. Hence a closest vertex outside the origin, first neighbors and \(m=\pm2\) vertices has \(Y\ge b_*\). Minima exist by local finiteness. This proves the gap.

## Closing the tree

Use a trivalent tree with rational leaves. A vertex joins three two-tangles by cyclically stacking them and closing by the vertical trace. Edge collars permit arbitrary boundary identifications. Equivalently one can cut at any internal edge, perform binary stacks towards that edge and glue the two outputs. This describes arborescent knots since the two operations of tangle sum and stacking differ by rotation, a rational closure gives a leaf, and gluing two pieces joins their trees. A tree with just two leaves is a pair of rational tangles glued directly. At every vertex at most one incident piece pairs its ends like \(E\). Two such pairings would form a closed component along their shared two strands, leaving the third piece outside that component. For any incident piece the closure by \(E\) is a knot precisely when its pairing differs from \(E\), since the piece consists of two arcs.

Every move preserves the Jones modulus at this point by the formula for \(U\), as well as preserving the fact of being a knot. For two leaves, re-mark to use \(E\) on one side. The modulus squared is \(Z=s+vY\) of the other rational side, and the two sides cannot both pair like \(E\). This gives modulus at least one. Equality gives a braid on the other side by the gap, whose closure by \(E\) untwists to the unknot.

At three or more leaves, replace any leaf of the first two alternatives by its indicated representative. A braid leaf can be absorbed into an adjoining boundary map, deleting the vertex and joining the two remaining branches. An \(E\) leaf separates a connected sum of the \(E\)-closures of the other two incident pieces. Indeed the other pieces are joined by just two arcs at their common seam, and each is capped at its opposite end. Cutting the two joining arcs and capping the cuts gives precisely the stated closures. Both are knots, and both have fewer leaves, counting the new closure as one leaf. Induct and multiply the two moduli. If both factors can be unknotted by moves, so can their connected sum, by carrying the sum arc away from each move ball along its knot. We are left with trees with only the third alternative at the leaves.

With three leaves, put \(y_i=Y_i\). Up to permutation the bounds on the three \(y_i\) are \(a_*,b_*,b_*\). The reduced trace of the stack is
\[
 d^{-1}\left(\prod_i(a_i+db_i)-v\prod_i a_i\right)
\]
by evaluating the two basis elements. Consequently the reverse triangle inequality gives
\[
 |V|\ge \frac{\sqrt{\prod_i y_i}}{d}
 \left(v-\prod_i\sqrt{v+s/y_i}\right)
 \ \ge\ \frac{\sqrt{a_*}\,b_*}{d}
 \left(v-\sqrt{v+s/a_*}\,(v+s/b_*)\right)>1 .
\]
The last positive bound is checked below, making the monotonicity used in the second comparison valid.

With at least four leaves, cut at an internal edge. A pair of leaf children gives
\[
 -P=v(y_1-1)(y_2-1)-1\ge C=v(a_*-1)(b_*-1)-1 .
\]
Indeed at least one child differs from the \(E\) pairing. Each stack further towards the cut now satisfies one of the two propagation rules. The inequalities \(sC\ge v\), \(sC^2>1\) prove strictness by the arbitrary-tangle assertion. This completes the induction.

Here are rigorous lower bounds rounded down, in order of increasing even \(k\) from 12 through 26. For reproducibility bound \(s\) between \(l=4(t-t^3/6)^2\) and \(h=4(T-T^3/6+T^5/120)^2\), where \(t=3.1415926/k\), \(T=3.1415927/k\). In the three-leaf bound use \(a=4-h,\ b=(3-h)^2\) and evaluate \([1-h-\sqrt{1-l+h/a}(1-l+h/b)]\,b/\sqrt{h/a}\), rounding each square root up to the next multiple of \(10^{-9}\) by integer squaring. In the other two use \(C_0=(1-h)(a-1)(b-1)-1\), \(l C_0/(1-l)\) and \(l C_0^2\).

| Bound | 12 | 14 | 16 | 18 | 20 | 22 | 24 | 26 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Three leaves | 1.211 | 1.290 | 1.284 | 1.241 | 1.183 | 1.122 | 1.061 | 1.003 |
| \(sC/v\) | 4.365 | 3.554 | 2.902 | 2.394 | 1.999 | 1.690 | 1.444 | 1.247 |
| \(sC^2\) | 38 | 41 | 39 | 36 | 33 | 29 | 26 | 23 |

## What survives for larger orders

For any even \(k\ge12\) the same simplification and rational gap still work. At a branch with two negative children, at least one child, say the first, has a knot as its \(E\)-closure. Its \(Z_1\) is exactly the squared Jones modulus of that knot. In a proof by strong induction on the number of leaves this is a **smaller** arborescent knot, since at least two leaves are in the other child, and the closure adds only one. Thus if the modulus theorem is available for all smaller trees at that \(k\), \(Z_1\ge1\) and \(u\ge u_2/v\), with no loss of the common lower bound even at very small \(s\). This is a conditional induction step. The three-leaf lower estimate tends to zero as \(k\to\infty\), as does \(sC^2\). The argument alone does not supply the remaining cases.

[Stoimenow, §4.2 and Example 4.1](https://stoimenov.net/stoimeno/homepage/progs/ntrivodd.pdf#page=17) treats ordinary nontriviality for Montesinos links and discusses failure of the same coefficient test on more general arborescent examples. The present argument uses the modulus at a specified root, including its equality case, and does not require semiadequacy. I do not claim priority. The finite set of orders cannot by itself detect every nontrivial knot, even among two-bridge knots. For instance the closure of the two-braid with \(1+\operatorname{lcm}(12,14,\ldots,26)\) crossings passes all these move tests and has determinant equal to that exponent. I have no strict object exclusion against the [frozen comparison](target.md), and no change in attainable crossing numbers, reduced mod-two Khovanov ranks or the bound for the count of oriented prime exceptions through \(N\) crossings. Detection and the possibility of finitely many positive exceptions remain unresolved.
