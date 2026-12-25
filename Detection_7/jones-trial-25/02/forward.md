# One large pure braid power at an arbitrary cut

This develops the [first round](../01/forward.md) on the [frozen baseline](../BASELINE.md). The [unknot and finiteness questions](../CONJECTURE.md) remain open. No finiteness, rank or minimality hypothesis is used.

## Restriction on the double branched cover

In **every diagram of every oriented knot** isolate a rectangle containing $\beta^s$, where $\beta$ is a pure braid of width $n\ge1$ given by a word of length $\ell$. Allow any orientations and any exterior having $h$ crossings. Write $K_u$ for the result of inserting $\beta^u$ instead, $u\in\mathbb Z$. Purity preserves connectivity and the exterior orientations. Put
$$
 d=1+\frac1{n+1}\binom{2n}n,\quad q=\binom d2,\quad p=6\ell,\quad
 C_R=\max(6h,R)+qp,
$$
$$
 B_R=(d-1)!\left[4C_R+\binom{d-1}2
 \big(8(d-1)C_R+2+4qp\big)\right].
$$

**Claim.** If $V_{K_s}=1$ and $|s|>B_0$, take the double branched cover of the rectangle's ball and of its exterior ball. On the common boundary let $L_u$ and $L_E$ be the integral kernels of inclusion on first homology for the power $u$ and the exterior. Then
$$
 H_1(\partial;\mathbb Z)=L_E\oplus L_u\quad\text{for every }u\in\mathbb Z.
$$
In fact all the resulting closed covers are integral homology spheres. For $n=2g+1\equiv3\bmod4$, let $M$ be the action of the boundary-fixing lift of $\beta$ on first homology of the double cover of the disk branched at the $n$ strands. **An even exterior power of $M^2$ and an odd exterior power of $M^2$ must share an eigenvalue**, allowing degree zero. In particular at width three
$$
 |\operatorname{tr} M|=2.
$$
Thus in that width a hyperbolic action bounds the length of a run independently of how the strands close, except for the crossing budget $h$.

The polynomial input can be weakened. For any Laurent target $F(A)$ with exponents in $[-R,R]$, $R\ge0$, if $V_{K_s}(A^{-4})=F(A)$ and $|s|>B_R$, the same equality holds for **every integer** $u$ in place of $s$. All geometric conclusions follow whenever additionally $|F(e^{\pi i/4})|=1$. In particular they hold using only determinant one and a sufficiently small Laurent degree bound for the polynomial of the given knot.

## The braid matrix

Let $\delta=-A^2-A^{-2}$. Act by left multiplication on the Temperley–Lieb algebra of planar matchings with $n$ inputs and $n$ outputs. Its dimension is $d-1$. Use the bracket generators $A I+A^{-1}e_i$ with inverses $A^{-1}I+A e_i$, taking the corresponding handedness convention. Multiply the block matrix by $(-A^3)^{-w_\beta}$ for its writhe with the actual strand orientations. Writhe adds for pure repetitions and changes sign under inversion. Denote this normalized matrix by $P$. Entries of $P,P^{-1}$ are supported in $[-p,p]$ since $e_i$ makes at most one loop per multiplication and the writhe correction costs at most $3\ell$. At $A=1$, $(I+e_i)^2=I$ so the action factors through permutations. The pure word has even length and $P(1)=I$.

Applying $P^u$ to the identity matching, closing with the exterior, evaluating $a$ circles by $\delta^{a-1}$ and correcting exterior writhe recovers $V_{K_u}(A^{-4})$. This is a fixed linear functional of $P^u$. For $j\ge0$ its exponents lie in $[-6(h+j\ell),6(h+j\ell)]$ since smoothing each crossing adds at most one component.

The matrix is diagonalizable over the splitting field. Indeed for $|A|=1$ near $i$ the matching form with entries $\delta^{\#\text{glued circles}}$ is positive definite. At $\delta=2$ it is the Gram matrix of indicator vectors on binary words constant along each arc. Flip bits at even positions. Each matched pair then has opposite bits because noncrossing pairs join opposite parities. The least word of each vector is its parenthesis word, distinct for distinct matchings, proving independence by triangularity. Positivity persists nearby. The $e_i$ are self-adjoint by gluing, so both crossing matrices are unitary, as is the scalar normalization. The squarefree part of the characteristic polynomial over $\mathbb C(A)$ specializes outside finitely many points to a polynomial containing all specialized eigenvalues. Hence it annihilates $P$ on an infinite arc and identically.

## Degree and ramification estimates

On the smooth projective splitting curve $X$ write $D$ for the degree over the $A$-line, $D\le(d-1)!$. Let $\lambda_1,\dots,\lambda_r$ list the distinct eigenvalues together with $1$, without duplication, $r\le d$. For a point $v$ over $0$ or $\infty$ with ramification index $e_v$, each $\lambda_i$ and its inverse have pole order at most $pe_v$. In fact at either end, scaling $P$ or $P^{-1}$ by the $p$-th power of a local base parameter gives an integral matrix, hence integral eigenvalues. Elsewhere both are already integral. Every $\lambda_i$ therefore takes value $1$ everywhere over $A=1$, and ratios of distinct bases are nonconstant.

The discriminant $\prod_{i<j}(\lambda_i-\lambda_j)^2$ is a nonzero Laurent polynomial by Galois symmetry and integrality on $\mathbb C^\times$. Its exponents lie in $[-2qp,2qp]$. Outside its zeros and the two ends, distinct roots of the monic product $\prod_i(z-\lambda_i)$ are locally analytic, so the splitting cover is unramified. Thus the genus $G$ satisfies
$$
 2G-2\le -2D+D(4qp+2)=4Dqp
$$
by Riemann–Hurwitz.

Write $V_{K_u}(A^{-4})-F(A)=\sum_i c_i\lambda_i^u$ by diagonalizability, grouping the target into the constant base. Multiply by the Vandermonde determinant for the indices $j=0,\ldots,r-1$, obtaining coefficients $a_i$ in place of $c_i$. Cramer's rule expresses each $a_i$ as a determinant with one column replaced by the first $r$ differences. A term uses each $j$ once. The replacing entry costs at most $\max(6h,R)+jp$ in base pole order at either end and each other entry costs at most $jp$. Hence every $a_i$ is regular off the two fibers and has total pole degree at most $2DC_R$.

## A single successful index

Use total pole degree as height $H$ on $X$. Discard zero coefficients. If any remain, vanishing at $s$ gives a minimal constant-linear dependence among $k\ge2$ terms. Divide by the last, writing $f_i=(a_i/a_k)(\lambda_i/\lambda_k)^s$, $f_k=1$. The union $S$ of zeros and poles has
$$
 |S|\le 8D(k-1)C_R+2D,
$$
since each coefficient ratio has height at most $4DC_R$ and the bases are units off the two fibers. For $i\ne k$, $H(f_i)\ge |s|-4DC_R$ by nonconstancy of the base ratio.

Set $b=\binom{k-1}2$. Wronskians of any $k-1$ functions, using derivative orders $0,\ldots,k-2$ in a local parameter $z$ and multiplying by $(dz)^b$, are proportional nonzero meromorphic $b$-differentials. The chain rule is triangular, the constant relation gives proportionality, and a constant basis with distinct vanishing orders at a regular point gives a nonzero leading Vandermonde. At every $v$ omit a function of least order. The differential's order is at least
$$
 \sum_i\operatorname{ord}_v f_i-\min_i\operatorname{ord}_v f_i-b\mathbf1_{v\in S},
$$
as differentiation preserves regularity outside $S$. Summing and using $f_k=1$ gives
$$
 |s|-4DC_R\le H(f_i)\le\sum_v-\min_j\operatorname{ord}_v f_j
 \le b(|S|+2G-2)\qquad(i\ne k).
$$
This implies $|s|\le B_R$. Beyond that threshold all grouped coefficients vanish identically, proving propagation in both directions.

## Geometry of the cut

Use the standard knot determinant formula $|V_K(-1)|=|H_1(\Sigma_2(K);\mathbb Z)|$. Under the geometric hypotheses the propagated identity gives trivial first homology for every glued cover. Its second homology vanishes by duality, so Mayer–Vietoris identifies integral boundary homology with the direct sum of the homologies of the two pieces. This proves the kernel decomposition. The kernels are isotropic for the surface intersection form by duality, equivalently by intersecting bounding surfaces in each piece.

For odd width the branched disk cover $S$ has genus $g$ and one boundary. The ball cover is a product $S\times I$ marked by the lifted braid at one end, so boundary homology is $H_1(S)\oplus H_1(S)$ with form $-J\oplus J$. Its kernel is the graph of $M^u$ after changing sign on one summand, choosing the end convention accordingly. The lift is the one obtained by following the braid, fixed on the vertical boundary. Each half twist lifts to a Dehn twist along the lifted joining arc (the local double cover of a two-point disk is an annulus). Its square acts trivially modulo two by the transvection formula. Thus $M\equiv I\bmod2$ by purity and $M^2\equiv I\bmod4$.

Complementarity to the diagonal at $u=0$ makes the difference map an integral isomorphism on $L_E$. Write $L_E=\{(Tx,(T+I)x)\}$ for an integral matrix $T$. Isotropy gives $T^tJ+JT=-J$, hence $\operatorname{tr}T=-g$. Complementarity for every even power now gives
$$
 E(u)=\det(I+T-M^{2u}T)=\pm1,\qquad E(u)\equiv1\bmod4,
$$
so $E(u)=1$. Expand by the number $j$ of columns taken from $-M^{2u}T$. Each group is a fixed linear combination of entries of $(\bigwedge^j M^2)^u$ by minor expansion. If even and odd spectra were disjoint then the odd sum would vanish identically. Indeed the odd sum and one minus the even sum are the same sequence annihilated by coprime products of characteristic polynomials in the shift, including degree zero in the even part. Reversing all odd signs therefore preserves $E(0)$, giving $\det(I+2T)=1$. Yet this determinant is $1+2\operatorname{tr}T=1-2g\bmod4$, impossible for odd $g$. For $g=1$ both even powers have eigenvalue $1$ alone, so $M^2$ has eigenvalue $1$, forcing $\operatorname{tr}M=\pm2$ since $\det M=1$.

## Scope

[Trial 19](../../../Detection_6/jones-trial-19/RESULTS.md) treats two-channel twists and degree separation for repeated reflected pairs. [Trial 16](../../../Detection_6/jones-trial-16/prime.md) and [round 1](../01/forward.md) use companion powers. Here the block can involve noncommuting braid letters, its eigenvalues can be algebraic functions and no degree separation is assumed. At width three the bound is $120(2424h+39960\ell+20)$ for $F=1$. The proof gives no bound on total fourth-cover rank and imposes no requirement that any knot admit a presentation crossing this threshold. The separate C1 witness and independent review are needed for promotion.
