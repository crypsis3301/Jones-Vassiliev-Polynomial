# Review of the prime separation argument

I checked the proposed synthesis of [synth.md](synth.md) and [mah.md](mah.md) against the [round target](target.md), using the prototype through Note 29 and the stated sibling snapshot 86ed3865ded031693776f7a9decb3c9e98f73b95. This review assumes the separate calculation
$$
 [e_{r+2}]P(e_r)\ne 0\qquad (r\ge 2\text{ even})
$$
for the **63-crossing** pattern $P$ below. Only the initial transition through $e_4$ and its successors up to the chosen $j-1$ are needed. The ladder calculation itself is outside this review.

**Conclusion under that hypothesis.** For every fixed real $a>0$ there is $\delta_a>0$ such that for all sufficiently large $N$ there are at least $e^{\delta_a N}$ prime oriented knots $K$ with minimum crossing number at most $N$, determinant one, curvature at the determinant zero and pairwise distinct ordinary Jones polynomials, satisfying
$$
 M(J_3(K))>e^{\delta_a N}\|V_K\|_\infty^a.
$$
The colors are reduced, in zero framing, indexed by dimension. All logs below are natural. The proof allows both the threshold and the constant to depend on $a$.

## The pattern, its twists and its prime outputs

Use $B$ of [Note 08](../../Detection_9/jones-moment-08/companions.tex) with the positive three-braid gap $U^3$ before the five-braid, in the conventions of [Note 09](../../Detection_9/jones-moment-09/closures.tex), “Two matrices and one trace.” Purity of $B$ joins the first two inputs, the last two outputs and the third input to the first output. The gap swaps the first two inputs, preserving those three endpoint pairs. Closing gives one component of absolute winding one. The gap contributes no extrema to the three arcs.

The top coefficient on three through strands remains zero because the gap acts by a scalar there. The top coefficient on six through strands for the double stays nonzero by the same argument applied to the cabled gap. Indeed the Note 08 check on the double gives residue $861674$ in the stripped calculation at $A=2\bmod 1000003$, which I also obtained with the gap. This implies wrapping three, since a one-point cut would give at most two through strands for the double. At $q=-A^{-4}=1$ the stripped core coefficient is
$$
 \operatorname{tr}(M_1(1)U(1)^3)=(98,-293)(3,1)^t=1.
$$
The core coefficient gives $V_{P_m(C)}=W V_C$ with $W=V_{P(U)}$ for **every** integer disk twist $m$, by the core twist and normalization in Note 08. In particular $|W(-1)|=1$.

The local-knot argument of Note 08, “Why the output is prime,” uses the minimal three-point disk and that each arc of its cut is individually unknotted. A monotone arc and two arcs with a single extremum each suffice. Both facts hold with this gap. More explicitly, a local-knot sphere meeting the disk minimally admits surgery along an innermost subdisk with at most one puncture whenever there is an intersection. Such a subdisk exists by replacing the disk inside an innermost sphere circle with at most one puncture and invoking minimal wrapping. Surgery retains a local summand and reduces intersections, so a local knot would be on an individual cut arc. Disk twists preserve absence of local knots by homeomorphism. For a nontrivial companion the torus is incompressible on both sides. A decomposing sphere in minimal position has essential intersection curves on the torus, then an innermost sphere disk with at most one puncture contradicts exterior incompressibility or wrapping three. A sphere disjoint from the torus would exhibit a local knot. In our application every stage has positive Jones span since the companion already does. This proves primeness at every stage. The Note 08 diagram bound becomes
$$
 c(P_m(C))\le 63+6|m|+15c(C).
$$

## Independence of twist parameters with preferred framings

Write $T e_s=\theta_s e_s$ where $\theta_s=(-1)^s A^{s(s+2)}$, using the disk-twist convention of Note 08. Let $P$ act with its zero framing over the unknot. Embedding about any zero-framed companion preserves linking of disjoint curves in the solid torus, since the change factors through their homology classes and vanishes on parallel cores. The framing of the image of the pattern under one positive disk twist changes by winding squared, here one. This follows from the crossing change in linking between the two sets of signed passages of the pattern and a pushoff through the disk. Hence the preferred-framing action is
$$
 P_m(e_r)=\theta_r^{-m}T^m P(e_r).
$$
This input correction is useful when iterating.

Fix $d=(j-3)/2$ and compose $d$ actions, numbered in the order applied to $e_2$. Along a path with $s_0=2$ the signed factors are positive since all indices are even. The exponent of $A$ contributed by twists is
$$
 \sum_{i=1}^d m_i\big(g(s_i)-g(s_{i-1})\big),\qquad g(s)=s(s+2).
$$
The vector of differences recovers every $s_i$ recursively. There are finitely many paths since $s_i\le 3s_{i-1}$. Choose an integer $B_0>2g(2\cdot3^d)+1$. The dot products against $(1,B_0,\ldots,B_0^{d-1})$ separate distinct vectors by reduction modulo $B_0$ and induction. Multiply this twist vector by a sufficiently large positive integer to separate the Laurent supports of all nonzero path products. Thus the ladder path survives to $e_{j-1}$. The constant path survives at $e_2$ since at $A=-1$ crossing changes and curls preserve the skein and two parallels of the pattern can be freely homotoped to two parallel cores. All choices are now fixed independently of the growth parameter. Write $Q$ for the resulting composite pattern. Its ordinary multiplier is $W^d$.

## Two colors and the integral limit

Choose odd $j\ge19$ so large that
$$
 b_j=\tfrac14\log(j/18)-\tfrac38-\log 2>a\log3,
 \quad n=6j+1,\quad H=T(3,n).
$$
In particular $j$ can be taken $9\bmod 12$. The torus formulas used in [mah.md](mah.md) follow by inserting the signed quantum dimension for the unknot in the general cabling formula cited in [Note 15C](../../Detection_9/jones-moment-15/products15.tex), Kalfagianni–Tran (3). Here $V_H\doteq 1+t^2-t^{n+1}$, where monomials and inversion do not affect the norms, curvature or determinant. Thus $\|V_H\|_\infty\le3$ and $|V_H(-1)|=1$.

I checked the moment bound as follows. The numerator $F_j$ of [mah.md](mah.md) has exponents
$$
 E_u=-n(u^2-1)/12+(u-1)/2,\qquad
 u=\pm(6k+1),\quad |k|\le(j-1)/2.
$$
An equality of two pair sums forces equality of the index sums modulo $2n$, and the difference is at most $4(3j-2)<2n$. The sums of squares then agree, determining the unordered pair. Thus for $X=|F_j|^2$ the first two moments are $2j$ and $8j^2-2j$. For $0<u<2j$, Cauchy–Schwarz yields $\mu(X>u)\ge (1-u/(2j))^2/2$. Since the denominators have modulus at most two and $|F_3|\le6$, the maximum of the two colored moduli dominates $(|F_3|/2)\max(1,|F_j|/6)$. Jensen's formula on the integer numerator $F_3$ and integration of the tail from $36$ to $2j$ with weight $du/(2u)$ give the lower bound $b_j$ on the integral of the log maximum.

For **every** odd color $r$ occurring in the composite action, even if $r>j$, the same exponent formula has unique maximum at $1$ and unique minimum at $-(3r-2)$ by the location of the vertex $3/n$ of the quadratic. Subtracting the denominator span $r$ gives
$$
 \operatorname{span}J_r(H)=n(3r-1)(r-1)/4+(r-1)/2.
$$
These widths strictly increase from $r=1$. Consequently the squared moduli have distinct Laurent widths and ties occur only at finitely many points.

Let $Q(e_2)=\sum_{r\in I} b_r e_{r-1}$, dropping zero coefficients. For $K=Q(H^{\# k}\#L)$ the colored closure identity is
$$
 [3]J_3(K)=\sum_{r\in I} b_r[r]J_r(H)^kJ_r(L).
$$
The substitution $t=A^{-4}$ preserves Haar measure and quantum integers have log measure zero. For fixed color $r$, $\|\log|J_r(L)|\|_2=O_r(c(L)+1)$. Indeed the expansion of the unreduced color into fixed parallels and the bracket state sum bound the span and log coefficient mass by $O_r(c(L)+1)$. Integrality bounds the mean below by zero. Each centered root log has $L^2$ norm at most $\pi/\sqrt{12}$ by the Fourier expansion after inversion of exterior roots, and the fixed quantum integer may be subtracted separately.

For $c(L)=o(k)$ the auxiliary logs divided by $k$ therefore tend to zero in $L^2$. Every subsequence has a further subsequence with almost everywhere convergence for all these perturbations. Off the ties and coefficient zeros the unique dominant term then wins exponentially. The normalized log of the whole sum converges in measure to $\log\max_{r\in I}|J_r(H)|$. Its uniform $L^2$ bound follows from the same state sum estimate on $K$, since $c(K)=O(k)$ for the fixed twists. Uniform integrability gives convergence of means. This limit is at least $b_j$ as $3,j\in I$. Also $\log\|V_K\|_\infty\le k\log3+o(k)$ by the ordinary state sum estimate on $L$. For any $0<\gamma<b_j-a\log3$ there is therefore $\epsilon>0$ such that
$$
 \log M(J_3(K))-a\log\|V_K\|_\infty>\gamma k
$$
for all large $k$ and every $c(L)\le\epsilon k$. Otherwise violations with increasing $k$ and $c(L)/k\to0$ contradict the sequence argument.

## Curvature checks and the count

The correction in [synth.md](synth.md) works unchanged after replacing the required curvature by $-dC(W)-kC(H)$. Here are direct checks and a restricted choice of $j$ simplifying the remainder. Using [fresh.py](../../Detection_9/jones-moment-08/fresh.py) I evaluated

~~~python
v = exact_trace(B, [1]*3)
W = {-(k+20)//4: -c for k,c in v.items()}
moments = [sum(c*k**i*(-1 if k%2 else 1) for k,c in W.items())
           for i in range(3)]
~~~

The braid sum is $11$, the oriented writhe is $-3$ and the multiplier correction is $-A^{20}$. The output has span $37$, $W(1)=1$, $W'(1)=0$ and moments $(1,134112,1085664)$. Thus $C(W)=134112^2-1085664=17984942880$. Likewise $C(H)=2(n+1)(n-1)=24j(3j+1)$. For $j\equiv9\bmod12$, $3\mid d$ and the total curvature is $288h_k$ for a positive integer $h_k=O_j(k)$.

I reran [curvcheck.py](../../Detection_9/jones-moment-17/curvcheck.py) and computed the individual slope data of the sides $A,D$ of [curvcheck.md](../../Detection_9/jones-moment-17/curvcheck.md). In that note's variable $z=A_{\rm bracket}^{-2}$ put $\Delta=z\,d/dz$, $\lambda=-z-z^{-1}$ and write a side as $uI+vE$. For $A$ and $D$ respectively I obtained
$$
 (u(i),v(i),\Delta v(i),u+\lambda v)
 =(-1,0,-24i,-z^{-12}),\quad(i,0,24,-z^{11}).
$$
Since $\Delta\lambda(i)=-2i$, the invariants $-\lim v/(\lambda u)$ are $12,-12$. Stacking multiplies the transverse brackets and adds these invariants by $E^2=\lambda E$. Gluing $s$ stacked $A$ sides to $s$ stacked $D$ sides after a quarter turn of the latter gives determinant one, hence a knot by determinant parity. Both transverse brackets remain monomials. The [Note 17 splitting formula](../../Detection_9/jones-moment-17/curvature17.tex) gives curvature $-288s^2$, with the negative sign also checked directly for $1\le s\le5$. For $s=\lfloor\sqrt{h_k}\rfloor$ add $h_k-s^2\le 2s$ copies of the $s=1$ example. The correction knot $B_k$ costs $O_j(\sqrt k)$ crossings. For general $j$, the two signs from $A,A$ and $A,D$ and the fixed remainder generators in Note 17 likewise prove the correction in [synth.md](synth.md).

Take $L=B_k\#L'$ where $L'$ ranges over [Paper X, Theorem 3](../jones-moment-29/modular-growth.tex) at the unknot with $R=\lfloor\epsilon k/2\rfloor$, for instance with content one. The Taylor agreement at $-1$ gives determinant one and curvature zero for $L'$. Its cost at most $R$ leaves room for $B_k$ for all large $k$. Pairwise distinct ordinary polynomials persist under the common nonzero multiplier $W^d V_H^k V_{B_k}$. All final crossings are bounded above by $A_0+A_1k$ with fixed $A_0,A_1>0$ by the diagram bound. Taking $k=\lfloor(N-A_0)/A_1\rfloor$ and decreasing $\delta_a$ gives both exponential conclusions for every large $N$.

No knot in this family is a Jones unit since $V_H$ has positive span. This conditional implication addresses universal growth comparisons of the third color with ordinary Jones data. It leaves detection, the exceptional-prime questions and all restrictions on units in the round target unchanged.
