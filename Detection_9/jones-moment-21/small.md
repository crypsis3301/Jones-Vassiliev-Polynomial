# Fourteen crossings for the determinant-only marker

Starting from I (prime-jones-distribution.tex, §§5–6) and the
empty-list construction in jones-moment-19/cost.md, allow an auxiliary
argument in an extension field. Here \(S=\varnothing\). The pair
below satisfies all three marker properties of I, Lemma 7, with
\(C=14\). In particular the cost for two sites is at most 28.
This claim concerns the construction and makes no optimality assertion.

## Common zero

Use \(F=\mathbb F_2[y]/(y^3+y^2+1)\), a field since the cubic has
no root in \(\mathbb F_2\). Write \(y\) also for the residue class.
Then \(y^7=1\), \(y^{-1}=y^2+y\), \(y^5=y+1\). Set \(t_*=-y=y\).
Taking \(A=y^5\) gives \(A^{-4}=t_*\) and
\(d^2=2-y-y^{-1}=y^2\notin\{0,1\}\).

Start with the two rational boxes
\[
                 T=(-1/3)+(3/5).
\]
Use the turn of \([3]\) for the first and \([-2]\) followed by
\(U_1,U_{-1},U_0\) for the second. Here \(U_j\) means turn and
append \([j]\), sending \((a,b)\) to \((ja-b,a)\). The second
fraction evolves as \(-2,3/2,-5/3,3/5\).

In I's basis \(I,e/d\), a turn sends \((a,g)\) to \((g,y^2a)\)
up to scalar and appending \([j]\) gives \((a,y^j(a+g)-a)\).
For the first box \([3]\) has coordinates \((1,y^2)\), hence
the turn has \((y^2,y^2)\). For the second the computation is
\[
 (1,y)\xrightarrow{1}(y,1+y)
       \xrightarrow{-1}(1+y,0)\xrightarrow{0}(0,1).
\]
The two multiplicative coordinates \(a,a+g\) therefore both
vanish on the row. Each subsequent boundary operation preserves zero.
As a check in the original \(I,e\) basis with \(A=y^5\) and \(d=y\),
multiplying the single crossings directly gives \(y^2 I+y e\)
and \(e\) for the two boxes. Their product is
\((y^2+yd)e=0\).

## Two endings at the same cost

In the notation of I, §5.3, the two relations are
\(3x_1=f,\ 5x_2=-3f\). The minors have absolute values \(15,9,5\)
with gcd one, so first homology is infinite cyclic. For a generator
\(z\) we have \(x_1=5z,\ x_2=-9z,\ f=15z,\ x_0=-4z\).
The boundary map is onto with kernel \((4,15)\) and fiber \((1,0)\).
The same disk fibration and involution as in I apply with coprime
cone orders 3 and 5 and \(1/3+1/5<1\).

Apply \(U_3,U_{-1}\) and choose one of the two endings in the table.
Operations are listed in chronological order.

| Operations from the row | Kernel | Regular fiber |
|---|---|---|
| \(U_3\) | \((-3,4)\) | \((3,1)\) |
| \(U_3,U_{-1}\) | \((-1,-3)\) | \((-4,3)\) |
| \(U_3,U_{-1},U_3\) | \((0,-1)\) | \((-15,-4)\) |
| \(U_3,U_{-1},U_2,U_{-1}\) | \((0,1)\) | \((15,-11)\) |

The last two rows give the required distinct slopes. Indeed
\(U_{-1}U_2=-\left(\begin{smallmatrix}1&0\\-1&1\end{smallmatrix}\right)U_3\)
as matrices, with the rightmost factor acting first. Thus the
extra cap twist is built into the second ending. The cost of each
tangle is \(3+4+3+1+3=14\). As in I, filling along \(e\) gives
trivial first homology, and filling along \(I\) gives \(\mathbb Z\).
The mod-two component formula forces no closed component and pairing
\(I\). These integer homology calculations do not use the field
of the bracket computation.

## Use in counting

For \(U_N\) every input has value one at \(t_*\), so the same
recognition and recovery in I, §6, and II (jones-all-genera.tex),
§ on counting insertions, give
\[
       \sum_{K\text{ counted by }U_N} d_k(K)
                 \le P_{N+14k}(\varnothing)
\]
for the systems used in II. This alone supplies no divergence
of the number of systems at fixed \(k\).

There is also a bounded-divisibility version. Put
\(R=\mathbb Z[X]/(X^3+X+1)\) and denote the class of \(X\) by \(A\).
It is a unit and \(R/2R=F\) under \(A\mapsto y+1=y^5\).
Use \(t_0=A^{-4}\) and count inputs with \(V_K(t_0)\notin 2^hR\).
For every qualifying ball, both bracket coefficients in the ordinary
basis \(I,e\) belong to \(2R\). Indeed reduction modulo 2 gives the
calculation above, and remarking preserves zero by the invertible
two-closure pairing of determinant \(\pm(d^2-1)\) over \(F\).
Simultaneous expansion of \(r\) disjoint balls gives divisibility by
\(2^r\) in \(R\), since writhe normalization is a unit. This works
directly with the lift of the bracket parameter. The multiplicity
bound of II therefore applies with loss \(\binom{k+h-1}{h-1}\)
for this ring and input condition. This changes the auxiliary test
from the rational specialization at \(-2\) used in II.
