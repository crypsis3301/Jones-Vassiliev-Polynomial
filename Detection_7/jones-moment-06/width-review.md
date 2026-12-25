# Exact widths of slopes and of the gluing summands

This is a local calculation for [the round target](target.md), based on [curves-review.md](curves-review.md) at SHA-256 `cc4e5d2ea8dbd84bb1a4e68ca2097213ba24fb1db4b80f68aef80638c5b4319c`. I use its curve classification, Euler and gluing formulas, and the cube model over \(\mathbb F_2\). The band application also uses [rational connectivity](unroll-review.md) and [the band formula](split.md). The deductions below are independent of the Jones-unit hypothesis.

## 1. Two entries at a single slope

Write \(v=(q,p)\) primitive up to sign and \(C(v)\) for the sum of the partial quotients of \(|p/q|\), with \(C=0\) on either axis. For a curve \(\gamma\) let \(\ell\) be its length and \(\sigma=0,1\) for rational, special respectively. Use the integer Euler column \(E_\gamma=F_\ell U_\gamma\) and \(H\) of the starting note. Ignore common signed monomials when computing widths. For a nonzero Laurent column let \(w\) denote the largest exponent in either entry minus the smallest in either entry. Then
\[
 w(U_\gamma)=2C(v)-1+2\sigma+\mathbf 1_{pq=0},
 \qquad w(E_\gamma)=2\ell+w(U_\gamma).
 \tag{1}
\]
The second equality follows by multiplying out the two extreme terms of \(F_\ell=(1-z^2)\sum_{a=0}^{\ell-1}(-z^2)^a\).

For the first equality put \(x=-z^2\) and write \(U=(A,-z^{-1}B)^t\). The horizontal columns have \((A,B)=(1,0),(1,1-x)\). The vertical columns follow by swapping the entries of \(U\) since \(LRL=z^6\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\). The twist formulas give
\[
\begin{array}{c|c|c}
 & (q,p)\text{ becomes} & (A,B)\text{ becomes}\\ \hline
 zL^{-1} & (q,p+q) & (A,A+x^{-1}B)\\
 z^{-1}R & (q+p,p) & (xA+B,B).
\end{array}
\]
For \(p,q>0\), start with the first move from \((1,0)\) to \((1,1)\), then follow the reversed subtractive Euclidean algorithm. There are \(C(v)\) moves including the first, since the final Euclidean division subtracts down to zero. The initial move yields \((1,1)\) for a rational curve and \((1,x^{-1})\) for a special. In both cases the two polynomials in \(x\) have nonnegative coefficients, \(A\) supplies the strict maximum in the \(z\)-column, and \(-z^{-1}B\) the strict minimum. These properties persist. In the first move of the table the new second entry is a sum with exponents from \(A\) shifted down by one and from the old second entry shifted down by two. This lowers the minimum by two and leaves the maximum fixed. The other move raises the maximum by two and leaves the minimum fixed. Thus the initial widths \(1,3\) increase by two per subsequent move. For a negative slope interchange \(z,z^{-1}\) since this inverts both \(L,R\) and fixes both horizontal columns up to shift. The extreme colors interchange as well.

## 2. Cost in a tangle diagram

Suppose the four-ended projection is connected with \(d\) crossings. Let \(s_i\) be the closed circle count in its all-\(i\) state, and set \(\delta=d-1-s_0-s_1\). Closing by the all-zero matching gives a connected diagram with extreme counts \(s_0+2\) and at least \(s_1+1\), so \(\delta\ge0\) by the spanning-tree bound in the starting note. All curve vertex degrees lie in an interval of width at most \(d+s_0+s_1+2=2d+1-\delta\), by the same note's augmentation of the delooped cube and its \(G\)-cone. Consequently
\[
 C(v)+\ell-1+\sigma
 \ \le\ d-\left\lceil\frac{\delta+\mathbf 1_{pq=0}}2\right\rceil .
 \tag{2}
\]
In particular every non-axis rational slope satisfies \(C+\ell-1\le d\) and every non-axis special satisfies \(C+\ell\le d\). Rational tangles built from the Euclidean word attain the first bound with \(\ell=1\) at every non-axis slope.

**Only one copy can attain \(C+\ell-1+\sigma=d\).** Equality forces a non-axis slope, \(\delta=0\), and a nonzero Euler term at each endpoint of the cube interval. Here is a proof that the lower endpoint of the augmented cone has homology dimension at most one.

Close by the all-zero matching. The two closed extreme counts \(a,b\) sum to \(d+2\). Any subset of loops of the all-zero state graph can be changed first, followed by a spanning tree and then the remaining changes. Each tree edge must still merge circles, because just before adding it the two vertices are in distinct components of the subgraph already changed. These \(a-1\) merges account for all merges since \(a+b=d+2\). Hence every loop subset consists entirely of splits. Conversely any subset attaining only splits consists of loops, by ordering any one of its edges first. The lowest reduced quantum slice is therefore the full cube on those loops, every unmarked circle labeled \(X\). Every edge acts with coefficient one by the split coproduct, including a split on the marked circle. This slice is contractible if any loop exists and one-dimensional otherwise.

For precision about the open comparison, remove common grading shifts and use quantum degree \(i\) at cube height \(i\) before circle labels. At the open minimum \(-s_0\), a state has \(s_0+i\) circles and only split moves, so its matching stays the all-zero matching. At the closed minimum \(-s_0-1\) these are precisely the same states, since closure adds at most two circles and reduction removes one label. They have an extra unmarked label \(X\). As in [the closure functor calculation](unroll-review.md), the corresponding morphisms on the open matching specialize to scalars there. Indeed \(G\) vanishes, the remaining nonconstant endomorphism \(D\) kills \(X\), and the identity fixes it. This identifies the slice with the augmented open minimum. The cone of \(G\) after augmentation gives two copies shifted apart by two quantum degrees, only one reaching the lower endpoint. The curve differential vanishes on augmentation. Every component attaining equality thus uses at least one of at most one available generators, proving the claim.

## 3. Relative cost for an arbitrary knot cut

Fix any diagram \(D\) of a knot \(K\) with \(c\) crossings and \(a,b\) circles at its two extreme states. Write
\[
 g_D=(c+2-a-b)/2,\qquad N=c-g_D.
\]
The reduced cube has quantum width at most \(c+a+b-2=2N\) by the circle count at each height. Take any four-ended cut of the knot, with the first input already reflected as in the gluing theorem. **The cut need not be visible in \(D\).**

For a component pair \(\gamma,\eta\) with slopes \(v,w\), lengths \(\ell,m\) and special indicators \(\sigma,\tau\), write \(\Delta=|\det(v,w)|\). When \(\Delta>1\), simultaneously send \(v,w\) to
\[
 (1,0),\qquad (q,p),\qquad p=\Delta,\quad 0<q<p
\]
by an integral unimodular change of determinant one and choices of signs. This is possible by extending \(v\) to a basis, choosing the sign of \(w\) and reducing the new first coordinate modulo \(p\). The residue is unique. Put \(C_{\rm rel}=C((q,p))\) for this representative. Define \(b_{\gamma\eta}\) by the following table, omitting parallel mixed pairs.

| Pair | \(b_{\gamma\eta}\) |
|---|---:|
| \(\Delta>1\) | \(C_{\rm rel}+\sigma+\tau\) |
| \(\Delta=1\) and both rational | \(0\) |
| \(\Delta=1\) and at least one special | \(2\) |
| Parallel rational | \(1\) |
| Parallel special | \(3\) |

Then
\[
 \boxed{\quad \ell-1+m-1+b_{\gamma\eta}\le N.\quad}
 \tag{3}
\]
In particular one may take \(D\) crossing-minimal regardless of the choice of the cut.

To prove this, \(L^*HL=R^*HR=H\) makes the width of \(P=U_\gamma^*H U_\eta\) invariant under these simultaneous changes. The matrices generate the required slope changes and common signed shifts in each column affect only an overall unit in \(P\). For \(\Delta>1\) put \(W=w(U_\eta)=2C_{\rm rel}-1+2\tau\). The last move giving \(p>q\) is \(zL^{-1}\) from another positive slope, hence \(B=A+x^{-1}B_0\) for the final column and the preceding second polynomial \(B_0\).

* For horizontal rational \(\gamma\), \(P=uA-z^{-1}B=z^{-1}(-xA-x^{-1}B_0)\). Its top is the top of \(A\) plus one, its bottom the bottom of the final second entry, by the strict extremes of §1. Its width is \(W+1\).
* For horizontal special \(\gamma\), \(P=(u^2-1)z^{-1}B\). The top of \(z^{-1}B\) is the top of \(A\) minus one, so the width is \(W-1+4=W+3\).

These give \(w(P)=2b_{\gamma\eta}\). For \(\Delta=1\) take horizontal and vertical columns, giving \(1\) or \(1-u^2\). For \(\Delta=0\) take both horizontal, giving \(u,\ u(u^2-1)\), or zero for mixed types. This checks the other rows.

By the Euler formula of [curves-review.md](curves-review.md), the pair has Euler polynomial, up to a signed monomial,
\[
 (z-z^{-1})J_\ell(z^{-1})J_m(z)P(z).
\]
Its width is \(2+2(\ell-1)+2(m-1)+2b_{\gamma\eta}\). Each nonzero Euler coefficient requires homology in that quantum degree. The pair homology is a graded direct summand of the gluing homology, whose width is at most \(2N+2\) by the two extra shifts in \(\widetilde{\mathrm{Kh}}(K)\otimes V\). This proves (3), allowing arbitrary cancellations in the total Euler sum.

### Bounds and finiteness

Use Fibonacci numbers \(f_0=0,f_1=1\). After \(C\) Euclidean moves, the larger and smaller absolute coordinates are bounded by \(f_{C+1},f_C\) by induction from \((1,0)\). Hence for each transverse pair
\[
 \Delta\le f_{N+1-(\ell-1)-(m-1)-\sigma-\tau}.
 \tag{4}
\]
For \(\Delta=1\) the index is at least one by the table. The coefficient of \(N\) in this estimate allows genuine exponential growth. Alternating the two Euclidean moves gives consecutive Fibonacci coordinates.

For a fixed knot there are only finitely many **ungraded** pairs of such multicurves up to simultaneous determinant-one coordinate changes among all cuts for which **each side has at least two slopes**. Indeed every component then meets a transverse partner, so (3) bounds each length by \(N+1\), and the positive rank sum bounds each copy count and each side's total number of copies by \(h(K)\). Put \(M=f_{N+1}\). Choose independent \(v_1,v_2\) on side A, and independent \(w_1,w_2\) on side B. The two-by-two determinant identity gives
\[
 |\det(v_1,v_2)\det(w_1,w_2)|\le 2M^2
\]
by expanding in cross determinants. Normalize \(v_1=(1,0)\) and \(v_2=(a',b')\), \(0\le a'<b'\le2M^2\). Each \(w=(q,p)\) on B has \(|p|\le M\), \(|a'p-b'q|\le M\), so \(|q|\le 2M\). Two independent such vectors in turn bound every vector on A by solving the two cross determinant equations. This gives finiteness for the classified rank-one curves, with no assertion about isotopy classes of cutting spheres.

Even for a one-slope side, every rational component has length at most \(N+1\). The rank of a knot is odd by its Euler value at one. The pairing formula then forces a rational component on both sides, since special lengths and parallel contributions are even. Every rational pair is transverse by [connectivity](unroll-review.md). The possibility of a special component invisible to all opposite components needs separate care for a one-slope side.

## 4. Sharp thresholds and crossing bounds for a band

Take the circle-free tangle \(T\) of horizontal connectivity and its band knots \(K_j=T(1/(2j))\) as in [split.md](split.md), with \(d\) crossings in the chosen exterior diagram. In the sum
\[
 h(K_j)=\sum_\gamma \ell_\gamma |q_\gamma-2jp_\gamma|,
 \qquad \nu=\sum_\gamma\ell_\gamma |p_\gamma|
\]
choose \(p>0\) on nonhorizontal slopes. Let \(H_0\) be the total length on horizontal slopes, **including specials**, and \(B_0=\sum_{p>0}\ell q\). For \(\epsilon=\pm1\) and integer \(n\ge\lfloor d/2\rfloor\),
\[
 \boxed{\quad h(K_{\epsilon n})=2n\nu+H_0-\epsilon B_0.\quad}
 \tag{5}
\]

If the projection is disconnected, the two open strands project disjointly and their matching horizontal filling is split. Indeed one can close each in a separate region of the projection sphere by a separating arc between the projected strands. Equivalently use the split-tangle description in [curves-review.md](curves-review.md), with the crossingless matching determined by the planar separation. Thus all slopes are horizontal and (5) is automatic. Assume henceforth the projection connected and \(\nu>0\).

For a rational slope with \(p>0\), connectivity gives \(p\) even, \(q\) odd. In particular \(p\ge2\) and \(|q|/p\) is nonintegral. Its continued fraction after the integer part costs at least two, and cost two forces fractional part \(1/2\). If it costs at least three the fractional part is less than one. Since taking the reciprocal preserves cost,
\[
 |q|/p\le C-3/2\le d-3/2 .
\]
For a special non-axis slope, \(|q|/p\le C\le d-2\) by (2) and \(\ell\ge2\). This last bound holds also for \(q=0\), when (2) forces \(d\ge3\). Thus \(d\ge2\) and all the signs in (5) have stabilized because \(2\lfloor d/2\rfloor>d-3/2\).

**Crossing numbers.** If \(\nu>0\), then for \(n\ge\lceil d/2\rceil\) the minimum crossing numbers satisfy
\[
 c(K_{\epsilon n})\ge 2n-d+3,\qquad
 c(K_n)+c(K_{-n})\ge4n+3.
 \tag{6}
\]
In fact one can use \(N\) from any diagrams of these knots on the left. Fix a single nonhorizontal component. The filling rational curve is length one and has vector \((2\epsilon n,1)\). The matrix \(\left(\begin{smallmatrix}0&1\\-1&2\epsilon n\end{smallmatrix}\right)\) sends it to \((1,0)\) and the other slope to \((p,2\epsilon np-q)\). The determinant magnitude \(D_\epsilon=2np-\epsilon q\) exceeds \(p\). For the negative sign normalize the second vector by reversing it and reducing modulo \(D_\epsilon\). Either sign therefore gives the relative cost \(C(D_\epsilon/p)\), writing \(C\) also for the cost of a fraction. Here we used \(C(D/(D-p))=C(D/p)\) for \(0<p<D\), since subtracting once leaves the same unordered pair \(\{p,D-p\}\).

When \(p\ge2\), write \(\epsilon q=a_\epsilon p+r_\epsilon\), \(0<r_\epsilon<p\). We have
\[
 C(D_\epsilon/p)
   =2n-a_\epsilon-1+C(p/(p-r_\epsilon))
   \ \ge\ 2n-a_\epsilon+1 .
\]
Indeed the last fraction exceeds one and has cost at least two. Now \(a_\epsilon\le d-2\) and \(a_++a_-=-1\). Applying (3) to this same component for the two signs proves (6). If \(p=1\) the component must be special and (3) gives \(N\ge2n-\epsilon q+\ell\), stronger on both counts since \(|q|\le d-2\) and \(\ell\ge2\).

**Sharpness.** For each \(d\ge2\) use the \(d\)-crossing rational tangle of slope \(2/(2d-3)\), of cost \(d\) and horizontal connectivity. Its single length-one rational component gives
\[
 h(K_j)=|2d-3-4j|.
\]
The positive tail first agrees with its asymptotic affine function at \(\lceil(2d-3)/4\rceil=\lfloor d/2\rfloor\), and mirroring reverses the signs. For (6) the normalized relative rational slopes have costs \(2n-d+3\) and \(2n+d\), respectively. Applying the coordinate change to the two rational balls gives a crossingless horizontal filling and a rational tangle drawn with exactly that cost by the Euclidean word. These upper bounds give equality in the first positive bound and in the sum.

## 5. Verification and scope

As an arithmetic check I formed Laurent columns by direct multiplication by \(L^{-1},R\) over the integers starting from both horizontal columns. I included both axes and both signs of every non-axis slope through \(C=6\), yielding 256 columns with types. For all 65,536 ordered pairs I computed the support of \(U_\gamma^*HU_\eta\) directly. For the table prediction, choose \(i,j\) with \(iq+jp=1\) for \(v=(q,p)\), and reduce \(\operatorname{sgn}(\det(v,w))(i w_1+j w_2)\) modulo \(\Delta\) when \(\Delta>1\). Every computed width and every mixed parallel zero agreed with §3.

Equations (1)–(6) constrain individual slopes and summands without requiring a favorable cut of a Jones unit. The finiteness assertion uses the rank itself to control copy counts. These arguments alone do not bound those counts subexponentially, remove exponential determinant growth, or settle the global Jones questions.

## 6. Two arbitrary twist parameters

Here is my check of the coordinator's two-parameter inequality, with a maximum bound and equality analysis. Write \(W_j\) for half the quantum support span of \(\widetilde{\mathrm{Kh}}(K_j;\mathbb F_2)\). It is an integer by the parity of the reduced cube. In (3) one can replace \(N\) by \(W(K)\) throughout the argument up to the last cube comparison.

Let \(K_j\) be obtained by the rational filling \((2j,1)\) of a circle-free tangle. For distinct integers \(n,m\) put \(k=|n-m|\). Assume these are knot fillings. The opposite-orientation case has horizontal tangle connectivity, and we assume the tangle is **not horizontally split** in that case. The coherent case has the third connectivity, so a rational component has \(p,q\) both odd. These are the two possibilities since the filling has vertical connectivity. Then
\[
\begin{array}{c|c|c}
 & W_n+W_m\ \text{at least} & \max(W_n,W_m)\ \text{at least}\\ \hline
 \text{opposite} & 2k+1 & k+2\\
 \text{coherent},\ k\ge2 & 2k-1 & 2\lceil(k-1)/2\rceil+1\\
 \text{coherent},\ k=1 &0&0 .
\end{array}
\tag{7}
\]
All entries are sharp. Equality in a **sum** bound forces a rational tangle.

For any nonhorizontal slope orient \(p>0\) and put \(\delta_j=|2jp-q|\). Thus \(\delta_n+\delta_m\ge2kp\). If \(\delta_j>1\), the relative cost is
\[
 C_j=C(\delta_j/(p\bmod\delta_j)),\qquad
 W_j\ge C_j+\ell-1+\sigma .
\]
Here \(p\bmod\delta_j\) denotes the least positive residue. This follows from the matrix in §4, allowing for reversal of the normalized slope. The complementary residue has the same cost.

* If \(p\ge2\), all \(\delta_j\) are coprime to \(p\). For \(1<\delta_j<p\) we have \(C_j\ge2>1+\delta_j/p\). For \(\delta_j>p\), the continued fraction estimate of §4 gives \(C_j\ge3/2+\delta_j/p\). The larger \(\delta\) is strictly greater than \(kp\), proving the opposite maximum bound. If both determinants exceed one, the sum exceeds \(2k+2\). If one is one, the other is at least \(2kp-1>p\), giving \(W_n+W_m\ge 2k+3/2-1/p\ge 2k+1\). Equality in this last bound requires \(p=2\), \(\ell=1,\sigma=0\), the other determinant \(4k-1\), and width zero at the determinant-one member.
* For \(p=1\) special, every \(\delta_j>0\) gives \(W_j\ge\delta_j+\ell\), including \(\delta_j=1\) by the distance-one special case of §3. If one determinant is zero the other is \(2k\). Hence the sum is at least \(2k+2\) and the maximum at least \(k+2\).
* For \(p=1\) rational, connectivity forces the coherent case and \(q\) odd. At \(\delta_j>1\), \(W_j\ge\delta_j+\ell-1\), and at \(\delta_j=1\), \(W_j\ge\ell-1\). If \(k\ge2\), at most one determinant can be one, which proves the sum estimate. The larger determinant is odd and at least \(k\), proving the maximum estimate. For equality in the sum one must have \(\ell=1\) and determinants \(1,2k-1\), with zero width at the first. For \(k=1\) equality in the zero sum requires both determinants one and again \(\ell=1\).

**All slopes horizontal.** Odd knot rank forces a rational component, so only the opposite case is possible. There is a special component as well. Indeed [KLMWZ, Theorem 3.1, Remark 3.2 and proof of Theorem 5.3](https://arxiv.org/pdf/2109.14049#page=9) identify an all-rational horizontal system with a horizontally split tangle. Equivalently the absence of white vertices gives their condition (4b). I checked this in the local preprint.

Use the filling in the reflected first slot. Its column is, up to a common signed monomial,
\[
 U_j=(-z[2j]_x,1)^t,\quad x=-z^2,\quad [r]_x=(1-x^r)/(1-x),
\]
by applying \((z^{-1}R)^{2j}\) to the vertical rational column. This holds for negative integers too. With horizontal rational and special columns \(e=(1,0)^t\) and \(s=(1,-u)^t\),
\[
 U_j^*He=x^{-2j},\qquad U_j^*Hs=1-u^2 .
\]
Keep one fixed graded copy of each type from the exterior tangle. The orientations on the exterior can be held fixed for all full twists. After stripping the common factor \(z-z^{-1}\) and common shift, the two Euler support intervals have widths at least \(0,6\), respectively, by their \(J_\ell\) factors and even special length. Their centers differ by \(4j+c_0\) for a fixed constant \(c_0\), up to choice of subtraction order. The full gluing homology contains the extremes of both unstripped polynomials. Thus \(2W_j\ge |4j+c_0|+3\), since the smallest interval containing two intervals has width at least their center distance plus half the sum of their widths. Addition gives \(W_n+W_m\ge2k+3\).

**Rigidity of the sum.** If the sum bound is attained then the preceding cases give a member with \(W=0\), and exclude every special that could be invisible there. A knot with \(W=0\) has reduced rank one. To see this directly, deform the reduced cube over \(\mathbb F_2\) by \(X^2=X\), with coproduct \(1\mapsto1\otimes X+X\otimes1+1\otimes1,\ X\mapsto X\otimes X\), retaining the marked ideal \((X)\). The added terms increase quantum degree by two, so the spectral sequence with reduced Khovanov first page collapses when that page lies at one quantum degree. The deformed homology has rank one. In the basis \(X,1+X\) the differential preserves the colors of all between-crossing segments. A compatible coloring with a monochromatic crossing gives a contractible cube, since both smoothings there are allowed and the edge acts by one. Otherwise a compatible smoothing is unique at every crossing, with colors changing along each passing strand. On a knot the marked color fixes this coloring uniquely, since traversing the knot visits \(2c\) crossing ports at which to switch. This gives the one generator, also directly for a crossingless knot.

Every component contributes positively to the rank-one filling. Therefore there is exactly one component, a length-one rational, and the tangle itself is rational by [KWZ, Theorem 3.17](https://arxiv.org/pdf/2602.23442#page=18) or [KLMWZ, Theorem 2.6](https://arxiv.org/pdf/2109.14049#page=8).

**Examples.** Take \(n=0,m=k\). A single rational component gives \(W_j=C_j\) when \(\delta_j>1\) and \(W_j=0\) when \(\delta_j=1\) by §3 and the matching rational diagram upper bound. For the opposite sum take \((q,p)=(1,2)\), for the maximum \((2k+1,2)\). For the coherent sum take \((1,1)\), and for the maximum take \(p=1\) with \(q\) an odd integer nearest \(k\). These realize the claimed values, with the sum and maximum examples allowed to differ.


**Arithmetic check of (7).** I checked the pair lower bounds from §3 at indices (0,k), (1le kle12), for all coprime (1le ple25, |q|le200), both orientations and allowed types at minimum length. The 199,584 cases satisfy the sum and maximum inequalities and the restrictions on nonhorizontal components in the sum equality case. At distance one, the length-two special contribution to the half-span bound is (1+2=3), including the length term. This arithmetic check does not assume that each formal component is realized in a tangle.
