# Independent check of homology in Jones gaps

At revision `dcdfcce1` the target is to decide whether every classical knot with normalized ordinary Jones polynomial one is the unknot. I reviewed the [proposed obstruction](strategy.md), its [cube script](strategy_check.py) and the [matching proof](hall.md). I accept the obstruction, including the strengthening to fixed normalized degree and fixed Jones coefficient norm. I use reduced Khovanov invariance and the connected sum tensor product over $\mathbb F_2$ as in the [plan](planner.md).

## Checking the two classes

Denote the positive braid closures by $D_m$ as in the proposal. The first-bit-one states form a subcomplex. In the quotient, states beginning with 01 form a subcomplex with remaining quotient the raw cube for $D_{m-1}$. Thus in each bidegree the successive exact sequences bound the dimension by the sum of contributions. An isolated quantum row of a single piece carries through unchanged when the other pieces are zero there.

For $m=3a+r$, $1\le r\le3$, I get the following data after deleting $a$ full twists next to the turnback. Each triple gives the number of remaining crossings, the number negative and the number of unlink components.

| $r$ | First bit 1 | First bits 01 |
|---|---|---|
| 1 | $(1,0,1)$ | $(0,0,2)$ |
| 2 | $(3,2,1)$ | $(2,1,1)$ |
| 3 | $(5,3,2)$ | $(4,3,1)$ |

The half twist starting with the cup's pair removes by a kink and a cancelling pair on the third strand. Twice this returns the cup to its starting position. The full twist crosses every pair twice, and exactly two pairs are oppositely directed. I checked the residual closures by $sts=tst$ and deleting crossings adjacent to the turnback, allowing cyclic rotation. The five-crossing remainder completes to a full twist by one removable kink. Swapping orientation signs at successive letters gives the negative counts above. Reinstating a full twist adds six crossings and four negatives. With $c$ crossings and $b$ negatives, the passage from normalized unlink homology to the raw piece adds $(b+1,3b-c+1)$, including the resolved 1. This reproduces the table. In particular the successive changes of raw Euler polynomial, divided by $q^{6a}$, are
$$
-2-q^2,\qquad q^2-q^4,\qquad q^4+2q^6.
$$
Starting at $(q+q^{-1})^2$ this gives equation (1), including the collisions at small $m$.

At $m=3k+2$, $k\ge1$, the top class in $(4k+3,6k+4)$ is isolated in its quantum row among all contributions. The sole possible immediate predecessor in cohomological grading is $(4k+2,6k+2)$. To force its survival in ordinary homology one needs the deformation. With $X^2=X$ the two idempotents split diagonally and mixed products vanish. The marked color is $X$. Decomposing by arc colors, any free crossing gives the cone of an identity. In every remaining coloring the color reverses along both passing strands at each crossing, determining the entire coloring from the mark on this knot. Alternating colors across braid positions gives a compatible coloring in degree zero. Thus the filtered complex has no top cohomology. Its spectral sequence starts from ordinary reduced homology after taking the quantum-preserving differential. Every later differential has cohomological degree one. With no possible outgoing target, the top class must be hit, so the predecessor already exists on that first homology page.

The only other contribution to raw row $6k+2$ is at $4k+1$, and Euler characteristic zero forces that class too. Every subsequent new piece is supported strictly higher in quantum grading. This proves the asserted persistence for all $m\ge3k+2$. I reran the supplied script through $m=5$ and separately invoked its check at $m=6$. In both $m=5,6$ the raw row 8 has one class each at 5 and 6. The script's equal-degree local test is valid because the only compatible label changes on the affected circles are precisely the nonzero multiplication and comultiplication terms.

## Simultaneous growth across a gap

At $m=3a+1$ the contribution at $(4a+1,6a+2)$ is isolated in quantum degree and has maximal cohomological degree. The other contributions at that top cohomological degree do not change the argument. As the outgoing target is zero, an incoming differential must kill this class. In degree $4a$ only $6a-2,6a$ occur, both from the $r=3$ step immediately before. At least one of those rows has a survivor in ordinary homology. Either has Euler characteristic zero for $a\ge1$ by (1), so a row containing such a survivor has dimension at least two. No later piece reaches either quantum degree. We may therefore choose a single $r_a\in\{-2,0\}$ that works for every subsequent $m$.

Take $m=24k+1$, $b=30k+1$, $k\ge1$. Both closures are knots. Use $D_m$ summed with the reverse mirror of $D_b$. Mirror duality follows by complementing resolution bits, pairing $1$ with $X$ on unmarked circles and pairing the two marked $X$ labels with each other. The latter pairing uses reduced degree zero. In particular the marked multiplication is adjoint to $\Delta(X)=X\otimes X$. Normalized bidegrees reverse.

For each even $|J|\le k$ we need raw degrees $x,y$ with $x-y=12k+J$. Take $3k\le a<4k$. When $6\mid J$, use $x=6a+2$ and $y=x-12k-J$. Otherwise put $z=6a+r_a$. The pair $x=z,y=z-12k-J$ works if $r_a-J\equiv2\bmod6$. In the other case put $x=z+12k+J,y=z$ since $r_a+J\equiv2\bmod6$. The complementary degree of residue two is always $6a'+2$ with $a'$ within $(k+4)/6<k$ of $a-2k$ or $a+2k$. Therefore $1\le a'<7k$, with $3a'+2\le m,b$. Both required rows are available. For $6\nmid J$ the coordinate with residue different from two identifies $z$ and hence $a$. When $6\mid J$ the first coordinate identifies $a$. Thus all $k$ pairs are distinct and each contributes four or more independent dimensions by graded Künneth.

The four groups in the product Euler polynomial are
$$
-12k+\{-4,0,4\},\quad -72k+\{-4,0\},\quad
36k+\{0,4\},\quad \{-24k\}.
$$
They are disjoint even at $k=1$, with distance at least $12k-4$ from zero. The coefficient at $-12k$ is two and every other coefficient has absolute value one. The norm is nine. Modulo $q^{12k}-1$ the factors become $1+q^4-q^4$ and $1+q^{-4}-q^{-4}$. Taking $k$ divisible by any finite list of orders gives all the prescribed root values. I reran the updated script verifying the arithmetic for $1\le k\le60$. The argument gives $H_J\ge4k$ simultaneously at every even degree in the interval, so a prescribed degree and window are covered by taking $k\ge |J|+W$.

## What the example rules out

The marked curl gives a connected graph at $J$. Its two parity populations are equal because the Euler coefficient is zero. The product matching lemma gives a perfect matching eventually in the Cartesian powers of this component. For $L$ generators its $n$th tensor power has rank $(L^n-H_J^n)/2$, hence matching excess exactly $H_J^n/2$. No other tuple of quantum rows can change that component's rank.

These examples defeat a bound using only a finite interval of vanishing coefficients and the stated local cube properties, even with uniformly bounded Jones coefficient norm. A window containing degree zero distinguishes these examples from a unit immediately. To compare directly with unit data one must use a window avoiding zero, for instance $J>W$. The first unproved global step is to force another nonzero Euler degree somewhere from the existence of homology in a zero-coefficient row. For a unit, any extra homology would require such a row, since a single quantum degree permits no positive-filtration deformation differential and the deformed reduced knot homology has rank one. The construction does not address that step.
