# Independent check of the crossing threshold

I reconstructed the argument from [the manuscript, §§18–21](closures.tex) and the proposed even case, then compared with [the companion review](companion-review.md) and checked the cited formulas. The [project target](target.md) gives baseline `9886e08473f894aaa4a4941c458e15037a510631`. I found no gap in either case. The same estimates give a direct recovery algorithm.

For every integer $c\ge3$ choose $C_c=T(2,-c)$ for odd $c$ and the numerator closure of $[m,1,1,m]$ for even $c=2m+2$. For **every** knot pattern with an annular diagram of at most $D<c$ crossings, $V_{P(C_c)}$ determines the full normalized annular bracket. The converse follows by evaluation. No hypothesis about equality of writhes or winding parities between patterns is needed.

## Common input

Use $e_0=1$, $e_1=z$, $e_{j+1}=ze_j-e_{j-1}$, $\delta=-A^2-A^{-2}$ and $t=A^{-4}$. Write $\mathcal B_P=\sum p_j e_j$ after multiplication by $(-A^3)^{-w}$ for the ordinary writhe of the pattern diagram, valuing every contractible circle at $\delta$. The zero-framed evaluations $E_j=e_j(C_c)$ satisfy
$$
F=\delta V_{P(C_c)}=\sum p_j E_j,\qquad E_0=1,\qquad E_1=\delta V_{C_c}.
$$
The writhe correction is unchanged under insertion. The difference of linking numbers of two disjoint curves under the two solid-torus embeddings factors through their homology classes, since bounding chains inside the torus give identical intersection counts. On the two parallel longitudes it vanishes by the zero-framing convention. Apply this to a pattern and its push-off.

For $d\le D$ crossings write $L=-d-2s_B-3w$, $U=d+2s_A-3w$ for the two extreme planar state counts $s_B,s_A$. The bounds are
$$
\operatorname{supp}p_j\subset [L+2j,U-2j]\subset[a,b],
\quad U-L\le W=4D+4,\quad a=-6D-2,\quad b=6D+2.
$$
A state with $l$ B-choices has at most $\min(s_A+l,s_B+d-l)$ circles. A contribution at $j$ uses at least $j$ essential circles, leaving only the others available for powers of $\delta$ in addition to $A^{d-2l-3w}$. Capping the connected state cobordism gives $s_A+s_B-d\le2$, and $s_A,s_B\le d+1$. Each state has at most $d+1$ circles by starting with the single knot and smoothing one crossing at a time. Thus $j\le D+1$. The number of essential circles has the winding parity by mod-two homology, and expanding a power of $z$ preserves this parity. The same bounds and parity remain valid for any subset of the coefficients left after earlier steps.

For direct recovery, suppose $h=\deg_A E_j$, $u\le\min\operatorname{supp}p_j$ when present, and every term of lower index has degree strictly below $u+h$. After subtracting all higher products, the residual coefficients in degrees $\ge u+h$ suffice. Repeatedly divide the leading term by that of $E_j$ and subtract the resulting monomial times $E_j$, stopping below $u+h$ or at zero. This recovers exactly $p_j$ including the case $p_j=0$. The residual then contains just the lower indices. Only $F$ and the known companion evaluations are required.

## Odd $c$

In the conventions of [Kalfagianni and Lee, §3.2, Figure 5](https://users.math.msu.edu/users/kalfagia/diameter.pdf#page=7), use the negative crossing, taking the inverse of the displayed untwisting scalar. The eigenvalues on the $2i$ channels of $j\otimes j$ are $(-1)^{j-i}A^{j(j+2)-2i(i+1)}$, giving $-A^3,A^{-1}$ when $j=1$. The trace is $[2i+1]$, where $[k]=\sum_{r=0}^{k-1}A^{2k-2-4r}$. Correcting the $-c$ framing gives the additional factor $((-1)^j A^{j(j+2)})^c$. Consequently
$$
E_j=\sum_{i=0}^j(-1)^i[2i+1]A^{2c(j(j+2)-i(i+1))},
\qquad h_j=\deg_A E_j=2cj(j+2).
$$
The $i=0$ summand strictly dominates since $2ci(i+1)>4i$ for $i>0$.

Descend from $j=D+1$ to $3$. At each step $h_j-h_{j-1}\ge14c>b-a$, so the division above works with $u=a$. For the remaining nonzero sum, the following three spans are disjoint.

* With $p_0$ alone the span is at most $W\le4c$.
* With $p_1$ alone the span is in $[4c+4,4c+4+4D]\subseteq [4c+4,8c]$, since $E_1=A^{6c}-[3]A^{2c}$.
* With $p_2\ne0$ parity leaves $p_0+p_2E_2$. Set $r=\deg p_2$. Then $\deg p_0\le r+4D$ if present and $\min\operatorname{supp}p_2\ge r-4D+4$. In
  $E_2=A^{16c}-[3]A^{12c}+[5]A^{4c}$
  the top of the last product with $p_2$ is $r+4c+8$, above $p_0$ and below the entire middle product since $r-4D+12c>r+4c+8$. The first product starts higher still. This degree and $r+16c$ both survive, giving span at least $12c-8>8c$, including at $c=3$.

In the third case recover $p_2$ with $u=a$ because $h_2-h_0=16c>b-a$. What remains is $p_0$. The first two cases use exact division by $E_0$ or $E_1$. These arguments also show that a zero residual cannot conceal a nonzero sum. This verifies the mixed-parity step without knowing the pattern parity in advance.

## Even $c$

The fraction $p/q=(2m^2+2m+1)/(2m+1)$ has odd numerator and $q^2+1=2p$. Thus $p,q$ are coprime, and [Kauffman and Lambropoulou, Theorems 5 and 6](https://arxiv.org/pdf/math/0212011#page=38) give an amphichiral knot. Since $p>q>0$, the positive twist diagram is reduced alternating with crossing sum $2m+2$ by [§3.2](https://arxiv.org/pdf/math/0212011#page=31). To use the odd-length convention there, replace the final $m\ge2$ by $m-1,1$, or use $[1,1,2]$ for $m=1$.

[Kalfagianni, §2 and Theorem 3.2](https://arxiv.org/pdf/1601.03307#page=7) uses $n=j+1$ and $J_{C_c}(n)=(-1)^j E_j$ under $t=A^{-4}$. For the reduced alternating diagram, adequacy and $s_A+s_B=c+2$ give
$$
\operatorname{span}_A E_j
=4(d_+-d_-)=2cn^2+2(2-c)n-4=2cj(j+1)+4j.
$$
The preferred framing is carried to the preferred framing by mirroring. Amphichirality thus gives $E_j(A^{-1})=E_j(A)$, as orientation reversal has no effect here. The extremes are $\pm d_j$ with $d_j=cj(j+1)+2j$. This also checks $E_0$ and the unreduced span $4c+4$ at $j=1$.

Take the largest remaining index $j$. If $j\ge2$ then $d_j-d_{j-2}=2c(2j-1)+4>W$. All lower indices are at most $j-2$ by parity. Their products lie in $[L-d_{j-2},U+d_{j-2}]$, strictly inside the extremes of $p_j E_j$. For $j=0,1$ there are no lower terms. A nonempty residual is therefore nonzero, and its span belongs to
$$
[2d_j,2d_j+W-4j].
$$
The gap to the next interval is $4c(j+1)+4j-4D>0$. This determines $j$ and then $u=\min\operatorname{supp} F+d_j=\min\operatorname{supp}p_j$, using $F$ for the current residual. Every lower product has degree at most $u+W+d_{j-2}<u+d_j$ when present. The division step recovers $p_j$, and iteration terminates.

In particular, for equal residuals from two diagrams the same $u$ applies to both. Any nonzero difference of their leading coefficients would give a product of degree at least $u+d_j$. The preceding strict bound applies separately to every lower product from both diagrams. This is the key justification for subtraction with different writhes. A width bound $W$ on the union of two arbitrary coefficient ranges would be unjustified.

## Optimality and scope

Both choices are reduced alternating with $c$ crossings and ordinary Jones span $c$ in $t$, ensuring minimality by the general span bound. They are nontrivial two-bridge knots and hence prime by [Schubert's bridge sum formula, proved by Schultens](https://arxiv.org/pdf/math/0111032). For any companion admitting at most $D$ crossings, compare the core with the same companion tied entirely inside a ball. The two satellites agree while the annular brackets are $z$ and $\delta V_C$. This includes the unknot and gives the optimum $\max(3,D+1)$, since every knot of at most two crossings is trivial.

The direct division argument assumes exact Laurent polynomials and makes no efficiency claim for computing the companion evaluations. It gives no isotopy test from the bracket and does not settle detection of the unknot by the Jones polynomial or finiteness of prime units.
