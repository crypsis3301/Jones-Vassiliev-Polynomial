# Embedded one-holed tori and a rational family

Developer calculation for [round 31](target.md), starting with [Note 15B, §§2–3](../../Detection_9/jones-moment-15/satellite15.tex). These are local proof candidates. I checked the degree inequalities and the small examples below. I have no general proof for arbitrary embeddings or for the implication from an ordinary unit to a third-color unit.

## The mixed link in the torus relation

Take the unreduced bracket with empty value 1, $q=A^{-4}$,
$δ=-A^2-A^{-2}$, $d=δ^2-1=[3]$. Let $E$ be the bracket after embedding a thickened genus-one Seifert surface $F$ in $S^3$. For the surface framed boundary $b$ of $F$, $E(b)=δV_K$.

Suppose $Δ_K=1$. A Seifert matrix $M$ then has determinant zero by the top coefficient of $\det(tM-M^T)$. Its rank is one since $M-M^T$ is unimodular. Primitive generators of the integral left and right kernels form a basis. Indeed $M=k u v^T$ with $u,v$ primitive integral, and $|k\det(u,v)|=1$. Rotate $u,v$ through a quarter-turn to obtain kernel generators. Represent the resulting basis by curves $x,y$ meeting once. They have framing zero and the off-diagonal entries of the form are zero and $\pm1$ in some order.

Write $xy=Ac+A^{-1}z$ in the stacking convention of [Bullock and Przytycki, equations (2.1)–(2.2)](https://arxiv.org/pdf/math/9902117#page=3). Then
$$
 zc=A^2x^2+A^{-2}y^2+δ+b.
$$
Since $E(x^2)=1+dJ_3(x)$ and likewise for $y$, this gives
$$
 \boxed{E(zc)=δ V_K+d\big(A^2J_3(x)+A^{-2}J_3(y)\big).} \tag{1}
$$
The two smoothings represent $x+y,x-y$ up to signs and order. Their individual framings are $+1,-1$, and their stacked link has absolute linking number one by the Seifert form. The input $E(zc)$ is a framed two-component bracket. The unit condition is exactly that $E(zc)$ equal the right side with $V_K$ replaced by 1. Reversing the order in the resolution interchanges $A$ with $A^{-1}$ in the explicit coefficients while retaining the embedded knot values. Thus the difference $E(zc)-E(cz)$ eliminates the boundary entirely.

By [Bullock and Przytycki, Proposition 1.1](https://arxiv.org/pdf/math/9902117#page=2), this embedding gives a linear map. Multiplication depends on the product structure. For example $E(x^2)$ need not equal $E(x)^2$. Even if $E(b)=δ$, one cannot drop $b-δ$ inside products. In particular $E(b^2)=1+dJ_3(K)$, and, under $V_K=1$, the equality $E((b-δ)^2)=0$ is precisely the desired $J_3(K)=1$. The simple multicurve basis in that same proposition separates $1,b,b^2$ linearly. This shows only a limitation of abstract linearity, since an arbitrary linear functional need not come from an embedding.

## An embedded family where both kernel curves are unknots

Mark four consecutive attachment intervals on a disk. Extend these as four untwisted ribbons in the plane through a four-strand braid, then make flat U-turns joining upper ends 1–2 and 3–4. Read crossings in order away from the disk. Use the word
$$
             w(X,Y)\,σ_2,\qquad X=σ_1^2,\quad Y=σ_2^2,
$$
where $w$ belongs to the commutator subgroup of the abstract free group on $X,Y$. Use blackboard framing throughout. Fix the sign of $σ_i$ by the fundamental bracket $A I + A^{-1}e_i$.

**Claim.** For every nonempty freely reduced such $w$, the boundary $K_w$ has genus one, $Δ=1$ and $V\ne1$. Both kernel knots are unknots. For $w=1$ the boundary is the unknot. In particular, even the full sequences of colored Jones polynomials of the two kernel knots together with the Seifert form do not determine $V_K$.

The two bands join roots 1–3 and 2–4, giving an orientable genus-one surface with one boundary. On deleting either band the pure braid part becomes trivial on the remaining strands, since a homomorphism to the two-strand pure braid group kills commutators. No framing twists arise on deletion. The two core closures through the disk are unknots of framing zero. For the off-diagonal entries the pure braid part contributes zero by its zero signed pairwise crossing sums. One crossing outside and one intersection inside the disk give off-diagonal entries zero and $\pm1$ after the two choices of normal separation. This proves $Δ=1$. With $w=1$ the two strips can be put on opposite sides of the disk by lifting the overstrip and lowering the understrip. This is the trivial two-band example in Note 15B. Each ribbon crossing gives a group of four crossings of total writhe zero on the boundary because the edges run oppositely. The flat caps and disk add no crossings. Thus the unreduced bracket of this closure is $δV$.

### Reduction to three channels

At a ribbon leg split the two fundamental strands into $1\oplus W$, where $W$ has dimension three and is carried by the projector $P=I-e/δ$. This is the generic Temperley–Lieb calculation of Note 15B. In the terminal tangle $σ_2$ followed by the U-turns, legs 1 and 3 have the same label, as do 2 and 4. Except when all four are $W$, the invariant space in each such sector is one-dimensional. The pure generators preserve each sector, so a commutator word acts identically in those sectors. Hence the change in bracket comes entirely from
$$
             \operatorname{Hom}(1,W^{\otimes4}).
$$
Represent the two adjacent fusion bases (pair 12 or 23) by $e_i,f_i$, $0\le i\le2$. In the rectangular picture $e_i$ is the projector of $W\otimes W$ to the simple of dimension $2i+1$, divided by $\sqrt{D_i}$ for $D_i=[2i+1]$. Bend it into the disk with the two inputs at 1 and 2. The $f_i$ are its rotations by one leg. We use the bilinear gluing form, with positive square roots on the positive real $A$ axis. Orthogonality and norm one follow by taking the trace of a product of projectors. The decompositions here are the multiplicity-free ones in [Note 15B, “Growth on prime ribbon knots”](../../Detection_9/jones-moment-15/satellite15.tex).

Here are direct checks of the matrices, to avoid relying on normalization choices for quantum $6j$ symbols.

* A crossing of $W,W$ acts diagonally in its fusion basis with entries $λ=(A^{-8},-A^{-4},A^4)$. The square has entries given by the twist ratios $θ_{2i}/θ_2^2$, with $θ_j=(-1)^j A^{j(j+2)}$ for the $j$-strand projector. Indeed its full twist braid has $j(j-1)$ crossings which act by $A$ on the projector and its framing adds $j$ curls. The signs at $A=1$ follow from the flip on two copies of dimension three, whose antisymmetric summand has dimension three.
* Let $D$ be the disk matching projected by $P$ at all four legs. Its coefficient on the original matching is one, since every other term has a pair within a leg. The matching has one arc between each two cyclic neighbors. Thus $D$ is rotationally fixed, and its channel 2 vanishes in either basis because the four-strand projector kills a turnback. Its being nonzero follows also from the planar matching basis.
* Put $f=[5]=d^2-d-1$. The change matrix $F$ is orthogonal and symmetric since a half-turn fixes each projector. Its first column is $(1,\sqrt d,\sqrt f)^T/d$, as the rotated vacuum is the identity divided by $d$. Its $+1$ space contains the first coordinate vector plus that column, and also the coordinates of $D$, independent since the latter have last entry zero. So it is the reflection with negative line spanned by the first coordinate vector minus that column. Its lower block is
$$
 I_2-\frac1{d(d-1)}
 \begin{pmatrix}d&\sqrt{df}\\ \sqrt{df}&f\end{pmatrix}.
$$
Consequently after a common scaling $D$ has coordinates $(1,(d-1)/\sqrt d,0)$ in both bases. The matrix of degrees of $F$ as $A$ or $A^{-1}$ tends to $+\infty$ is
$$
 M=\begin{pmatrix}-4&-2&0\\-2&0&-2\\0&-2&-8\end{pmatrix}.
$$
Here degree means the power of the large variable in the leading asymptotic, and every entry has nonzero leading coefficient.

Write $R,S$ for the crossings on 12 and 23. The terminal vector up to a common scalar is $v=S e_0$. In the 23 basis its coordinates are $λ_i F_{i0}$. In the 12 basis they are $λ_i^{-1}F_{i0}$. To see the latter equality directly, a crossing on the pair 12 next to the 23 vacuum gives the opposite crossing on 23 next to the 12 vacuum by bending strands, i.e. $R f_0=S^{-1}e_0$. This is the usual isotopy sliding a single crossing along two neighboring caps, with the crossing inverted when viewed in the rotated rectangle. Alternatively insert the reflection matrix above into $F\operatorname{diag}(λ)F_{\cdot0}=\operatorname{diag}(λ^{-1})F_{\cdot0}$. In particular $Xv=R^2v=S^{-1}e_0=Y^{-1}v$, so $YXv=v$. The original bracket comparison is now exactly between $D^T w v$ and $D^T v$. All omitted scalar factors are common and nonzero.

### The extreme term

Cancel terminal occurrences of $X$ or $Y^{-1}$ by replacing them with $Y^{-1}$ or $X$ respectively **only when the last syllable is exactly that letter**. A syllable here means a maximal power of one generator. Combine with the preceding power, shortening the syllable length. These replacements multiply the word on the right by powers of $YX$. Throughout the two exponent sums are equal, so there can never be a single nonzero syllable. The word cannot become empty either, since the initial nonempty reduced word of exponent sums zero cannot be a power of $YX$. Thus the final word has at least two syllables, say of exponents $n_1,\ldots,n_k$, ending neither in the syllable $X^1$ nor in $Y^{-1}$.

Choose $s=\pm1$ so $s n_1<0$ and take $A^s\to+\infty$. Expand $D^T wv$ by choosing one index $i_j$ at each syllable. Its term degree is
$$
 L_{i_1}+\sum_{j=1}^k m_j a_{i_j}
 +\sum_{j=1}^{k-1} M_{i_j,i_{j+1}}+M_{i_k,0},
$$
where $L=(0,2,-\infty)$, $a=(-8,-4,4)$, $m_j=2s n_j$ except $m_k=s(2n_k+ε)$, with $ε=+1$ for $Y$ last and $-1$ for $X$ last. The terminal restrictions ensure $|m_k|\ge3$.

The unique maximizer uses 0 at every negative $m_j$, and 2 at every positive $m_j$. For a negative exponent, changing 1 to 0 gains at least 8 and loses at most 2 per neighboring matrix entry. Changing 2 to 0 gains at least 24 and loses at most 4 per neighbor. At the first position only 0 and 1 are allowed and the loss from $L$ is at most 2. For a positive exponent, changing 1 to 2 gains at least 16 and loses at most 6 per neighbor. Changing 0 to 2 gains at least 24 and loses at most 8 per neighbor. These strict improvements include the terminal entry with fixed index zero. The leading term therefore survives. Its degree is at least $16+8(k-2)+12-8(k-1)=12$, since the last exponent contributes at least 12 even after including $M_{i_k,0}$.

For $D^T v$ use the 23 basis if $s=1$ and the 12 basis if $s=-1$. Its only two contributing degrees are $-12$ and $-4$. The brackets differ, proving the claim. A nonunit boundary is nontrivial and hence has genus exactly one.

## Independent small check and scope

[torus_check.py](torus_check.py) uses the eight fundamental strands without any recoupling. With $w=[X^n,Y^m]$ in the order $X^nY^mX^{-n}Y^{-m}$ the coefficient of $h^3$ at $q=e^h$ is
$$
                    6nm(4+3(n-m)).
$$
Indeed both pure generators are identities at $A=1$, so the jet of order three of their integer powers has total parameter degree at most three by binomial expansion. The coefficient vanishes on both axes. Its three remaining coefficients are fixed by the jets for $(1,1),(1,-1),(-1,1)$, whose cubic coefficients in $A-1$ are $-1536,3840,-768$, with the lower nonconstant terms zero. Since $A=e^{-h/4}$ this gives the formula. For $(1,1)$ the exact value at $A=2$ is $-16423702298639/68719476736$.

The degree proof does not need a low-order Jones coefficient. It uses a specific rational tangle and a fixed pair of U-turns. For arbitrary embedded bands I do not know a decomposition into alternating powers with that terminal vector. Equation (1) holds without such a decomposition. The unresolved issue is how to constrain its mixed bracket for all embeddings. None of these calculations supplies a counterexample to unknot detection or shows that the third color is forced by the ordinary one on units.

## Local knots in arbitrary embedded bands

An additional divisibility obstruction works for any embedding. Cut the surface to a disk with two interlaced bands, along a basis chosen as in the first section. Let the closed untied cores have third colors $P_0,Q_0$. Write $V_0$ for the original boundary polynomial. Insert arbitrary zero-framed local knots of third colors $P,Q$ in disjoint subintervals of the two bands and write $V'$ for the new boundary polynomial.

The two-strand cable operators of the local knots act by 1 on the vacuum and by $P,Q$ on the adjoint. Decompose both bands using these projectors. In each sector having a vacuum edge, the vacuum can be erased by naturality, leaving only the other framed core if any. Its self-framing is zero. Therefore the constant, $P$, and $Q$ coefficients of the resulting bilinear expression are exactly the coefficients for the separated trivial two-band surface multiplied by $1,P_0,Q_0$ respectively. The attachment at the disk is the same in both pictures. In bracket convention the surface framing on the boundary is zero, since its surface push-off has linking number zero. By the Note 15B formula the three coefficients for the trivial surface are $1/(d+1),d/(d+1),d/(d+1)$. Setting $P=Q=1$ determines the fourth coefficient. Thus
$$
 (d+1)V'=1+d(P_0P+Q_0Q)+PQ\big((d+1)V_0-1-d(P_0+Q_0)\big).
$$
A unit therefore requires
$$
                 P\mid Q_0Q-1,\qquad Q\mid P_0P-1
$$
in the integral Laurent ring. Indeed $d=q^{-1}(q^2+q+1)$ is coprime to $P,Q$ by irreducibility and their value 1 at one. In particular a common nonunit factor of $P,Q$ precludes $V'=1$, independently of the rest of the embedding. This statement concerns *local* knots, without any claim that arbitrary band knotting can be localized.

For the rational family above $P_0=Q_0=1$, so
$$
 V'=1-\frac{d}{d+1}(P-1)(Q-1)+PQ(V_0-1).
$$
When $w$ is nonempty, this excludes units with either input of third color one, or with $P=Q$. The only Laurent units that can be third colors are 1 by their values and zero derivatives at one. More generally the proof excludes a common nonunit factor as above. For $w=[X^n,Y^m]$ and $nm\ne0$ it excludes **all** choices of local inputs, since $P-1,Q-1$ vanish to second order and the nonzero cubic coefficient survives unchanged.

As a normalization check, in the four-ribbon model the preceding three coefficients at trivial inputs sum to $(1+2d)/(d+1)$. The value of $D^Tv$ in the normalized coordinates used above is $-1/d$ by direct substitution. Hence the scalar on the all-adjoint sector in the normalized boundary polynomial is $d^2/(d+1)$, and $V_0=1+d(1+dD^Twv)/(d+1)$. The script compares this expression against the raw bracket at $A=2,3,1/2$ for the empty word, three simple commutators and a product of two commutators. Reproduce with `python3 -I jones-moment-31/torus_check.py`.
