# One prescribed tuple tests the full Jones product law

This checks the stronger test suggested after [the single-orbit review](single-review.md). The only representation-theoretic input used below is the cap-move density lemma in [Note 10](composition.tex), with its specialization of matching tensors at $\mathrm i$. The interpolation, the extra tangle, the normalization and the consequences below can be checked independently of the geometric counting argument.

## Claim and quantifiers

Let $X_i$ be finitely many independent cuts, each with $k_i\ge1$ arcs. Each prescribed cap closure $H_i(X_i)$ is a knot. Fix the endpoint pairings and a marked exterior $F$ giving a knot. Input $i$ occurs $a_i$ times ordinarily and $b_i$ times reflected, with $m_i=a_i+b_i>0$ and $\sum_i m_i=m$. Every occurrence of one input uses the same changed cut, reflected **after** making the changes if indicated. All other changes of marking are fixed.

The test below uses a single tuple of new cuts with these pairings and the same capped knots. Its success, meaning that the assembled output is a Jones unit, is equivalent to both of the following assertions together.

1. Every $H_i(X_i)$ is a Jones unit.
2. For every tuple $Y_i$ with the prescribed pairings, the output obeys
   $$
   V_{F(Y)}(t)=
   \prod_i V_{H_i(Y_i)}(t)^{a_i} V_{H_i(Y_i)}(t^{-1})^{b_i}.
   \tag{1}
   $$

In particular success implies unity on every change of cut of the given capped knots. The test depends on an upper bound for the size of the fixed part of the diagram. It does not assume that the original inputs are units. No assertion here gives success on this prescribed tuple from a unit on some other tuple.

## An explicit five-crossing tangle

Use the raw bracket with circle value $d=-A^2-A^{-2}$, and write $f^*(A)=f(A^{-1})$. In the two-string bracket algebra let $I$ be the two vertical strands and $e$ the horizontal cup and cap, so $e^2=de$. Use $\sigma=AI+A^{-1}e$.

Put the two vertical braid boxes $\sigma^2$ and $\sigma^{-3}$ side by side. Join their facing upper ends by a short arc and their facing lower ends by another short arc. Call the result $S$. The first box is even and the second odd, so both strings go vertically through with the original pairing. Add an outside top cup and bottom cap. The two boxes now form the ordinary two-braid closure of $\sigma^2\sigma^{-3}$. Indeed, follow the second box on the return path by rotating its chart through $180^\circ$ in the projection plane. This exchanges both the rows and the columns, preserves each crossing sign and puts the strands in the required order. The closure of $\sigma^{-1}$ is an unknot.

Consequently after capping just the top, the remaining proper arc is trivial relative to its ends. A sphere cutting the closed unknot twice cuts off trivial arcs, as seen by removing circle intersections with a spanning disk. Thus $S$ and its mirror can be stacked in any order immediately under any chosen cap without changing the capped knot. They preserve the endpoint pairing.

The two raw braid matrices are
$$
\sigma^2=A^2I+(1-A^{-4})e,\qquad
\sigma^{-3}=A^{-3}I+(A^{-1}-A^3+A^7)e.
$$
Horizontal joining sends $I,I$ to $dI$, either mixed pair to $I$, and $e,e$ to $e$. Therefore
$$
S=\lambda I+\mu e,\qquad
\lambda=A^9-A^5-A^{-7},\qquad
\mu=(1-A^{-4})(A^{-1}-A^3+A^7).
$$
Its cap eigenvalue is $\lambda+d\mu=-A^{-3}$. Put
$$
p=e/d,\quad Q=I-p,\quad
\rho=\lambda/(-A^{-3})=A^{-4}+A^8-A^{12}.
$$
After removing the cap eigenvalues, a stack of $c$ copies of $S$ and $c'$ copies of its mirror acts by
$$
p+\rho^c(\rho^*)^{c'}Q.
\tag{2}
$$
The reflected occurrence interchanges $\rho,\rho^*$. Their highest Laurent exponents are $12,4$ respectively, with nonzero leading coefficients. In particular $\rho\rho^*\ne1$.

## Fixed lists of twists

Work for a moment at a transcendental point of the unit circle sufficiently close to $\mathrm i$. The planar matching space is $\mathbb C u_i\oplus L_i$, where $u_i$ is the cap vector and $q_i=\dim L_i=\operatorname{Cat}_{k_i}-1$. Use the real orthonormal coordinates of the positive gluing form, so that reflection acts by complex conjugation.

For $k_i\ge3$ take $r_i=q_i^2$ pure cap-preserving conjugates of a full twist on a fixed triple consisting of a cap pair and a further point. After division by the cap eigenvalue the twist has form $I+(A^{12}-1)P$, with $P$ an orthogonal projection killing $u_i$ of rank strictly between $0$ and $q_i$. Choose the conjugates so that their projections on $L_i$ form a real basis of the Hermitian matrices.

Here is why this list exists and can be fixed before seeing the cuts. By the density lemma the available projections are dense in all projections of that rank. The coordinate projections of that rank span the real diagonal matrices by swaps and summation. Rotating two coordinate axes, then introducing a relative phase $\mathrm i$, gives both off-diagonal directions. Hence the span is full. A basis of actual conjugates can be found in planar coordinates by testing independence over $\mathbb Q(A)$ of the matrices conjugate to $(A^6T-I)/(A^{12}-1)$ for the triple twist $T$. Indeed transcendence preserves matrix rank, real independence for Hermitian matrices implies complex independence by taking adjoints, and the full matrices vanish on the cap line. Words of length at most $q_i^2-1$ in the transported generators suffice as conjugators. The spans of conjugates of length at most $j$ start in dimension one and any equality of successive spans implies invariance under all generators and their inverses.

For $k_i=2$ take $r_i=1$ and one full pair twist, whose normalized projection is $Q$ on this pair and is the identity on the one-dimensional $L_i$. The phase is $A^8$. For $k_i=1$ take $r_i=0$ and make no change.

For every $k_i\ge2$, first act on $X_i$ by the stack (2) at a single designated cap. Apply the chosen twist list outside this stack, with independent powers $n_{ij}$ for $1\le j\le r_i$. All changes preserve the caps up to unframed isotopy. All copies of one input use the same list and parameters.

## Size and prescribed powers

Let $M=\sum_i m_i r_i$ be the number of physical twist boxes and $U=\sum_{k_i\ge2}m_i$ the number of physical stack locations. Use disjoint projection boxes and let $C$ bound the total number of crossings outside them, including all diagrams of the cuts, the fixed exterior, the transports and the conjugators with their inverses even at zero power. The number of independent integer parameters is
$$
J=\sum_{k_i\ge2}(2+r_i).
$$
Choose any fixed order on the parameters $c_i,c'_i,n_{ij}$. The proposed choices
$$
D=20(C+10(m+M)+1),\qquad
N_\ell=(2D+1)(40m+1)^{\ell-1},\quad 1\le\ell\le J
\tag{3}
$$
work. A smaller sufficient choice is
$$
D=6C+48M+4U+4,\qquad
N_\ell=(\lfloor D/2\rfloor+1)(6m+1)^{\ell-1}.
\tag{4}
$$
Use $N_\ell$ for the parameter in position $\ell$. For either choice the displayed diagram of the complete test has at most
$$
C+\sum_{k_i\ge2}m_i\left(5(c_i+c'_i)+h_i\sum_j n_{ij}\right)
\ \le\ C+6m\sum_{\ell=1}^J N_\ell
$$
crossings, with $h_i=2$ for $k_i=2$ and $6$ otherwise. For (4) this last bound is $C+(\lfloor D/2\rfloor+1)((6m+1)^J-1)$. It is linear in the fixed crossing bound for fixed multiplicities and arc counts.

## Clearing the raw bracket

Return to formal $A$. Write $H$ for the raw bracket of the output after dividing each stack and full twist by its cap eigenvalue. All discarded factors are signed monomials, including in reflected slots. Thus $HH^*$ is unchanged by this division or by the writhe correction. The required norm equality is $HH^*=d^2$.

For a physical positive twist $T$ on a pair or triple write $s=8$ or $12$. The normalized $n$th power is
$$
A^{6n}T^n=
\frac{(A^sI-A^6T)+(A^6T-I)A^{sn}}{A^s-1}.
\tag{5}
$$
Indeed $A^6T$ has eigenvalues $1,A^s$. A reflected box uses the starred formula, including the reflected twist diagram and inverse scalar powers. Conjugators remain part of the fixed diagram.

Clear $H$ by multiplying by $\Delta$, the product of one $d$ per physical stack and one $A^s-1$ or $A^{-s}-1$ per physical twist according to reflection. Formula (2) requires only one $d$ even for a stack containing both types. Consider
$$
\mathcal E=(\Delta H)(\Delta H)^*-d^2\Delta\Delta^* .
$$
After gathering equal labels, each summand is a parameter-independent Laurent coefficient times
$$
\prod_{k_i\ge2}
\rho^{\,\alpha_i c_i+\beta_i c'_i}
(\rho^*)^{\,\beta_i c_i+\alpha_i c'_i}
\ \prod_{i,j} A^{\,g_{ij}n_{ij}},
\quad
0\le\alpha_i,\beta_i\le m_i,\qquad |g_{ij}|\le12m_i .
\tag{6}
$$
The subtracted term is included at the zero label. For each physical stack, one occurrence in the product of the two brackets offers the first scale in (2) and the other offers its star. Reflection interchanges the two. The choices in the two occurrences are independent. For each physical twist the exponents offered are $0,s$ on one side and $0,-s$ on the other. Thus $g_{ij}$ is a multiple of $s$ with the stated bound, including mirrored occurrences.

The coefficients in (6) have support in $[-D,D]$ for the smaller $D$ of (4). To see this, expand $\Delta H$ into diagram terms. A stack numerator gives $e$ or a term of $dI-e$. If $v$ stacks use $e$, the number of components before smoothing crossings is at most $1+v$. Indeed at zero powers the diagram is a knot, each $e$ changes one reconnection, and the twist replacements $I,T$ preserve the strand permutation. If $t$ twist boxes use $T$ or its mirror, the number of crossings is at most $C+6t$. A state of an $h$-crossing diagram on at most $1+v$ components has at most $h+1+v$ circles, so its absolute Laurent degree is at most $3h+2(1+v)$. The remaining scalar exponents cost at most $2(U-v)+6t+12(M-t)$. Altogether the bound for a coefficient in $\Delta H$ is
$$
3(C+6t)+2(1+v)+2(U-v)+6t+12(M-t)
\le 3C+24M+2U+2.
$$
Doubling gives (4). The term $d^2\Delta\Delta^*$ costs at most $4+4U+24M$.

## Why one specialization suffices

The highest degree of (6), before the Laurent coefficient, is the dot product of the parameters with the integer digits
$$
(12\alpha_i+4\beta_i,\ 4\alpha_i+12\beta_i)
\quad\text{and}\quad g_{ij}.
$$
These digits determine the labels because the two-by-two matrix has determinant $128$. Differences of stack digits have magnitude at most $16m$ and differences of twist digits at most $24m$. Thus with (3) distinct labels have highest degrees separated by more than $2D$. In fact all digits are divisible by four. After dividing the digits by four the differences have magnitude at most $6m$, so (4) gives the same strict separation. In either case reduce a putative zero weighted difference modulo the radix repeatedly to get equality of all digits.

Every nonzero Laurent coefficient shifts the highest degree by a number in $[-D,D]$. Hence among nonzero summands there would be a unique largest highest degree. Lower terms of other summands cannot cancel it. The successful test gives $\mathcal E=0$, so **every gathered coefficient vanishes**. This uses only highest degrees. The expanding supports of $\rho^c$ and $(\rho^*)^{c'}$ need not be disjoint.

## From the coefficient identity to the full affine spaces

At the chosen transcendental point write $x_i$ for the input vector and $B_i(y)=u_i^*y$ for the cap row. Its value on $x_i$ is nonzero since the closure is a knot. Set
$$
x_i=z_i+v_i,\qquad z_i=\operatorname{proj}_{\mathbb C u_i}x_i,\qquad v_i\in L_i .
$$
The operator $p_i=e/d$ on the chosen pair is an orthogonal projection fixing $u_i$. For $k_i\ge2$, $Q_ix_i\ne0$. Otherwise the rational identity $p_i x_i=x_i$ specializes at $\mathrm i$, where the matching tensor of $X_i$ is a phase times a product of singlets. Its chosen pair cannot be matched together since the union with all caps is one cycle. Such a tensor does not lie in the singlet subspace of that pair. For example assign equal spins at the two chosen ends and opposite spins across every actual matched pair. The tensor has nonzero coefficient there and any tensor in the image of $p_i$ has zero coefficient.

Let $G$ be the raw exterior evaluated on repeated arguments $y_i$ and their conjugates in their respective slots. It is a polynomial in real and imaginary coordinates. The coefficient identity implies that $|G|^2=|d|^2$ for arbitrary nonnegative stack counts and arbitrary independent phase choices in the twist list. Indeed substitute the scales in (2) and their conjugates into (6) and replace $A^{sn_{ij}}$ by an arbitrary unit phase, pairing it with its inverse in starred factors. All denominators are nonzero. Equivalently the integer phases are dense and the evaluation is continuous.

The product of phase rotations on $L_i$ has derivative at zero with columns $\mathrm iP_{ij}$ spanning its skew-Hermitian matrices. The inverse function theorem gives a neighborhood of the identity in the unitary group, independently for each input. For fixed stack counts the modulus identity extends to all these unitary groups by real analyticity along paths $\exp(\mathrm itH_i)$ for arbitrary Hermitian $H_i$. Thus in particular it holds for every cap move. With $c'_i=0$, the allowed vectors fill the spheres centered at $z_i$ of squared radii
$$
\|p_i v_i\|^2+|\rho|^{2c_i}\|Q_i x_i\|^2 .
$$
There are infinitely many distinct radii, since $\rho$ is nonzero and $\rho\rho^*\ne1$ at a transcendental point. The counts vary independently across inputs. On each product of fixed rays in the $L_i$, the real polynomial $|G|^2-|d|^2$ therefore vanishes on a product of infinite sets of radii. Repeated univariate interpolation makes it identically zero there. Varying the rays covers the product of the affine spaces $B_i(y_i)=B_i(x_i)$. For $k_i=1$ the affine space is a point and needs no test.

There is a shorter equivalent argument. The coefficient identity permits replacing the two starred stack scales by the same arbitrary real number $\tau_i$. At $\tau_i=1$ and zero phases the phase derivatives span the tangent sphere of $v_i$, and the stack derivative $Q_ix_i$ has positive real inner product $\|Q_ix_i\|^2$ with $v_i$. The submersion theorem gives an open subset of the affine space, sufficient for the real polynomial identity.

## Removing all scalar ambiguities

A complex polynomial in real coordinates that has fixed modulus on an entire affine space is constant there, by restricting to real lines. Thus $G$ itself is constant on the above product. By separate homogeneity in ordinary copies and conjugate homogeneity in reflected copies, for arbitrary diagram vectors $y_i$ with nonzero cap evaluations,
$$
G(y)=G(x)\prod_i
\left(\frac{B_i(y_i)}{B_i(x_i)}\right)^{a_i}
\overline{\left(\frac{B_i(y_i)}{B_i(x_i)}\right)}^{\,b_i}.
\tag{7}
$$
This is an identity of rational functions for diagram vectors. In planar coordinates all raw bracket evaluations lie in $\mathbb Q(A)$, conjugation is the involution $*$ at the chosen point, and that point is transcendental. Equation (7) concerns synchronized repetitions. It does not require arbitrary independent changes within a repeated group.

Choose cuts $Y_i^0$ of the prescribed pairings whose cap closures are unknots. Draw the paired arcs in general position with the caps outside, and assign crossings so the single closure cycle is descending from a chosen regular base point. This gives an unknot. Write $J_0=F(Y^0)$, a knot by the fixed pairings. Divide (7) for $Y$ by the corresponding identity for $Y^0$. Passing from each raw closure to its Jones polynomial only introduces the factors $d(-A^3)^w$. The circles cancel in the ratios, leaving
$$
V_{F(Y)}(A^{-4})
=\eta A^h V_{J_0}(A^{-4})
\prod_i V_{H_i(Y_i)}(A^{-4})^{a_i}
V_{H_i(Y_i)}(A^4)^{b_i}
$$
for some sign $\eta$ and integer $h$ possibly depending on the diagrams. Every knot polynomial has value one and derivative zero at one. Evaluating and then differentiating at $A=1$ forces $\eta=1$ and $h=0$.

Now apply this exact formula to the prescribed successful tuple. Its capped inputs are the original knots. The right hand side is a product of knot polynomials equal to one. Laurent spans add, so every factor has span zero and is one by the same normalization. Hence $V_{J_0}=1$ and all the original capped inputs are units. This proves (1). The converse is immediate by substituting the test tuple in (1).

The proof also covers the case $J=0$ of single-arc inputs only. Then the unmodified tuple is the entire test. The result reduces the hypothesis of the arbitrary-cut consequence in Note 10 to this single prescribed success, while retaining the separate need to produce such a success for a nonsplitting exterior.
