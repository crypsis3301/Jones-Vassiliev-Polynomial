# Independent check of the band formula and powers

**Verdict.** I verify (1) of [explore.md](explore.md) for every tame oriented genus-one Seifert surface in the stated Alexander-one class, after the indicated choice of bands. I also verify the three-power equivalence and the two-power corollary. These concern powers of a *fixed* framed string link. The hypothesis on one knot in [target.md](target.md) gives no second power by this argument. Neither unknot detection nor the implication to the third color of the boundary follows here.

I reviewed the supplied round 31 notes against the baseline in the target. The reviewed explorer file has SHA-256 `ea60b5cd200cdb020d4bffba7ff81fb48ad9e34824bbb20f989144a2a4733133`. I saw the candidate proof before reconstructing the argument. I derive the middle exchange scalar directly below, without using the value of the reference knot or numerical tests.

## Coverage and framing

The determinant of $tM-M^\mathsf T$ for a genus-one surface is reciprocal about degree one and equals one at $t=1$. If the Alexander polynomial is a unit, this determinant is $t$. Hence $\det M=0$, and the unimodular alternating form forces rank one. Complete a primitive right-kernel vector to an oriented basis. The matrix is then
\[
 \begin{pmatrix}0&k\\0&n\end{pmatrix},\qquad k=\pm1 .
\]
Subtracting $kn$ times the first vector from the second kills $n$. Passing from $(v,w)$ to $(w,-v)$ switches the nonzero entry to the other side with reversed sign. This covers exactly the two possible placements with the prescribed alternating form. Both are attainable on the embedded surface by changing its parametrization, since standard twists act by generating elementary matrices. No ambient symmetry of the surface is required.

In the reference disk and exchange each core is untwisted. For the mixed pairing the disk chords intersect once, and there is a single exchange crossing outside. The two push-offs at the disk give opposite local crossing signs there and unchanged signs outside. Thus the two linking numbers are zero and a signed one. Fix the same ordered orientations in the reference and the chosen parametrization. A small regular neighborhood of the vertex disk, including short attachment collars, is a ball with complementary ball in $S^3$. Straighten this pair with the four attachment intervals in cyclic order. The exterior ribbons have the exchange permutation. Their endpoint framings match those of the reference by orientability, so factoring off the fixed framed exchange leaves a pure framed string link $S$. In particular, one need not braid the interior of either arc.

Relative to the reference, the diagonal differences are the changes of ribbon framings in the box, read by planar individual closures. Each mixed difference is half the same signed sum of mixed crossings in the box, up to the choice of core directions. Parallel displacement for a push-off does not alter these mixed crossings in a generic projection. The matched matrix therefore gives zero framings and zero linking. These three integers add under stacking. A planar plat cap and cup add no framing, and the reversal on one string negates the mixed sum, still zero. Thus all three knot colors used for $A,B,C$ are zero-framed. The boundary cable uses the surface framing, which is zero by the spanning surface. Equivalently every crossing of the ribbon diagram doubles into four crossings whose oriented signs cancel, and the disk arcs have no extra crossings. The normalization is division by $d$ alone. For the identity box the two middle curls at top and bottom and then the two outer curls remove the four crossings.

## Generic bracket computation

Use $d=-u^2-u^{-2}$, $D=d^2-1$, $q=u^{-4}$ and $Q=q^2$. Denote by $L$ the external disk contraction divided by $d$, joining positions $2,3$ at each end and the two outer positions straight down. Put
\[
 R_i=uI+u^{-1}e_i,\quad X=R_2R_1R_3R_2,\quad
 l=e_1/d,\quad r=e_3/d,\quad P=(I-l)(I-r).
\]
The doubled framed core is colored by the tensor square of the fundamental object. Its two idempotents are self-dual, so a projector placed at one endpoint slides along the entire ribbon, including bends (through a bend it becomes its dual). Orthogonality then forces matching colors at the two endpoints of that core. Purity gives diagonal blocks for the box before the exchange. A trivial-colored strand deletes, and closing the remaining simple strand divides its trace by $D$ to obtain its scalar. These give $1,A,B$. The generic decomposition $P=f_0\oplus f_2\oplus f_4$ has multiplicity one. Its first scalar is the plat value $C$ by evaluation and coevaluation with squared norm $D$. Its middle scalar is $T$. Stacking takes powers in each block, even for a tangle with local extrema.

Sliding the unit through $X$ gives $L(Xlr)=d^{-2}$ and $L(Xl)=L(Xr)=1$ by one and two loops, respectively, including the projector denominators. Thus each single-adjoint coefficient is $D/d^2$. The $f_4$ coefficient vanishes by the middle turnback. The following checks determine both remaining coefficients.

* Write $x=(14)(23)$ and $y=(12)(34)$. Then $w=Px=x-y/d$ has norm $D$. On these two cup diagrams $e_2x=dx$, $e_2y=x$, and $e_1,e_3$ each send $x$ to $y$ and $y$ to $dy$. Hence $R_2w=(u^{-5}x-u y)/d$, $R_1R_3R_2w=(u^{-3}x-u^{-9}y)/d$ and $Xw=Qw$. The middle caps applied to $ww^*/D$ give $L(ww^*/D)=(d-1/d)^2/D=D/d^2$.
* For the middle summand use maps from $f_2$ to four strands with a single top cup at $12,23,34$, denoted $a_1,a_2,a_3$. The two remaining top strands run straight in order to the input projector. Here $e_i a_i=d a_i$, $e_i a_{i\pm1}=a_i$ and $e_i a_j=0$ at distance two by the input turnback. Thus $Xa_2=-u^{-4}a_2-u^{-2}(a_1+a_3)$. Since $X$ commutes with $P$ by naturality, $Pa_2=a_2-(a_1+a_3)/d\ne0$ has eigenvalue $-q$. Before exchange, loop counting gives $L(P)=d^2-2+d^{-2}=D^2/d^2$. Subtract the vacuum contribution $D/d^2$ and multiply by $-q$. This gives $-qD(D-1)/d^2=-(1+Q)D/d^2$.

The result is
\[
 V_{K(S^m)}=\frac{1+D(A^m+B^m+QC^m-(1+Q)T^m)}{d^2},
\]
equivalent to (1). The identity gives one. For two local knots $C=T=AB$ and the product coefficient agrees with [Note 15B](../../Detection_9/jones-moment-15/satellite15.tex).

## Distinct powers

Put $h=u-1$. The zero-framed reduced knot colors used here are $1+O(h^2)$. Indeed each local normalized crossing difference is divisible by $h$ by the bracket formula, also for a fixed cable by telescoping. Writhe factors can be assigned locally, with identical values for opposite crossings at $u=1$. Two changes at distinct crossing sites give a mixed difference divisible by $h^2$. Thus the linear coefficient's first difference is unchanged by crossing changes off that one site. Outside a ball around the site, arcs of fixed connectivity can be related by crossing changes and isotopies (a generic homotopy of the arcs in a ball). For a knot one can therefore reduce to a kink, whose difference is zero. The constant follows by unknotting and the normalizations are regular. Solving (1) at $m=1$ now gives $T=1+O(h^2)$ since $D$ and $1+Q$ are units there.

Use $a=A-1,b=B-1,t=T-1,z=T-C,s=a+b,p=ab$. The power equations have columns
\[
 M_j=a^j+b^j+Q(t-z)^j-(1+Q)t^j
\]
with coefficients $\binom mj$. For three distinct positive exponents the first three columns have determinant $\prod_i m_i\prod_{i<j}(m_j-m_i)/12$. Row reduction gives $R_i=M_i+\sum_{j\ge4}r_{ij}M_j=0$ for $i=1,2,3$ with finite sums. Over $\mathbb Q[[h]]$ the first two have Jacobian $\mathrm{diag}(1,-2)$ in $(s,p)$ at the origin. Treat $t,z$ as independent. The unique formal solution has $p$ of degree at least two. Newton's recurrence for $a^j+b^j$ then makes every $M_j$ of degree at least $j$ in $t,z$. Consequently
\[
 s=t+Qz+O_4,\qquad p=\tfrac12Q(1+Q)z^2+O_4.
\]
Here $O_k$ measures degree in $(t,z)$. Modulo $z^2$ the pair $(t+Qz,0)$ kills all columns, so uniqueness makes the errors divisible by $z^2$ and $R_3$ divisible by $z^2$ as well. The cubic term from $s^3-3sp$ gives
\[
 R_3/z^2=\tfrac12 Q(1+Q)(3t-(Q+2)z)+O_2 .
\]
Specialization is legitimate since $t,z\in h^2\mathbb Q[[h]]$ and uniqueness also holds in the $h$-adic ring. If the actual $z$ is nonzero, the quotient vanishes, with unit derivative in $t$, so $t=(Q+2)z/3+O(z^2)$. Then
\[
 \frac{(a-b)^2}{z^2}=-\frac{2(Q+2)(Q-1)}9+O(z)
 =\frac{16}{3}h+O(h^2).
\]
The odd valuation contradicts squareness. Thus $z=0$, whence $s=t,p=0$. These formal equalities are identities of rational functions by injectivity of expansion. This proves $C=T,\ \{A,B\}=\{1,T\}$, which conversely suffices for every positive power by substitution.

For two exponents the same reduction starts its errors at $M_3$. The same Jacobian and modulo-$z^2$ argument give $p=z^2(Q(1+Q)/2+O_1)$. The specialized unit has constant one and hence a rational formal square root. If $p=0$ then $z=0$ and again $s=t$. This verifies the stated corollary.

The first missing inference for detection would be a new restriction from the single relation $A+B-1+QC=(1+Q)T$ on realizable tangles. The three-exponent determinant cannot be applied to that one relation. The disk contraction kills the $f_4$ channel, whereas coloring the boundary by $f_2$ already allows $f_4$ on each individual band. The displayed formula gives no evaluation of the third color of the boundary.
