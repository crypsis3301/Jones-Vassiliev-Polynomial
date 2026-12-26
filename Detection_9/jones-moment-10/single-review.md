# Testing an orbit with one marked cut

Reviewed against [the cap-move argument](transfer.md) and the density lemma in [Note 10](composition.tex). The one-cut implication works. It uses the density lemma and the elementary fact that a monomial knot Jones polynomial is one. It is independent of the geometric part of the cap-move argument.

## Statement

Use the conventions of Note 10. Let $X$ have $k\ge3$ arcs and use $a$ ordinary and $b$ reflected copies, $m=a+b\ge1$. The fixed markings and exterior must give a knot. Set
$$
c=\operatorname{Cat}_k,\qquad q=c-1,\qquad d=-A^2-A^{-2}.
$$
There is a list of $r=q^2$ pure cap moves depending only on $k$, each conjugate to the same positive three-strand full twist. In every slot use the list in order with powers $n_1,\ldots,n_r$, reflecting the **whole changed cut** where prescribed. Use a diagram with disjoint power boxes and let $C$ bound the number of crossings outside those boxes, including the input copies, the exterior and all transports and conjugators even at zero powers. Put
$$
B=6C+30mr+2,\qquad
n_\ell=(\lfloor B/6\rfloor+1)(m+1)^{\ell-1}.
$$
If this one output has Jones polynomial one, **every** simultaneous pure cap move gives a unit. The converse follows since the prescribed word is a pure cap move. A larger integer upper bound for $C$ works as well.

This equivalence does not require $H(X)$ to be a unit. Add that hypothesis to invoke the small-orbit theorem of Note 10. The test is prescribed using a size bound. Success on an arbitrary single cut does not give the premise.

## The list and its symbolic construction

Choose a transcendental $A$ on the specified arc near $\mathrm i$. Write $M=\mathbb C u\oplus L$ as in Note 10, with $\dim L=q$. A fixed adjacent triple twist $T$ on a complete pair and one extra end is normalized on $u$ by
$$
A^6 T=I+(A^{12}-1)P.
$$
Here $P$ is orthogonal, kills $u$ and has rank $s=c-2\operatorname{Cat}_{k-1}$ with $0<s<q$. By the density lemma the conjugates of $P$ by the indicated finite generators and their inverses are dense in the rank-$s$ projections on $L$.

Such projections span the real space of Hermitian matrices. Coordinate projections give diagonal differences by swapping one selected index, and their sum gives a nonzero multiple of the identity. Rotating two coordinate lines by a real rotation and then introducing a relative phase $\mathrm i$ gives both Hermitian off-diagonal directions. Consequently $r=q^2$ actual conjugates $P_1,\ldots,P_r$ form a real basis.

The choice can be made over $\mathbb Q(A)$. In the planar matching basis use the rational matrix $(A^6T-I)/(A^{12}-1)$ and conjugate by the raw braid matrices. The matrices kill $u$ and preserve $L$, so independence may be tested on the full space. For Hermitian matrices real independence is equivalent to complex independence, by taking adjoints and separating real and imaginary parts of the coefficients. Transcendence preserves the rank of rational matrices under evaluation. Select the conjugates by Gaussian elimination on flattened matrices. No orthonormalization is needed for this test.

Even conjugating words of length at most $r-1$ suffice, counting the transported generators as letters. The span of conjugates by words of length at most $j$ starts in dimension one. Equality at two consecutive stages gives a subspace invariant under conjugation by every generator and consequently by its inverse, since each conjugation is invertible. By density the stable dimension is $r$. The same argument works using only positive letters for the search.

One may also use only transported triples as generators in the density proof. At the spin limit, if $Q_{ij,\pm}=\frac23(p_i+S_i\cdot s_{j,\pm})$ denotes a triple projection, then on singlets
$$
\sum_{j\ne i,\pm} Q_{ij,\pm}
=\tfrac23\big(2(k-1)p_i-S_i^2\big)
=\tfrac{4(k-2)}3p_i .
$$
This recovers the pair projections in the limiting Lie algebra. The finite-minor continuation in Note 10 then applies without pair generators. This simplification is optional.

## Separation of the Laurent coefficients

We verify the bound for any list of $r$ transported full twists on pairs or triples. Write $s_\ell=8$ or $12$ respectively. In a power box let $T$ denote the local positive twist and $M_T=A^6 T$. The two eigenvalues of $M_T$ are $1,A^{s_\ell}$. Over $\mathbb Q(A)$, for every signed integer $n$,
$$
T^n=A^{-6n}
\frac{(A^{s_\ell}I-M_T)+(M_T-I)A^{s_\ell n}}{A^{s_\ell}-1}.
$$
This follows on both eigenspaces, or by using the two complementary idempotents. A reflected box uses a negative physical power in the corresponding local chart. Its transports are reflected too.

Fix the oriented output traversal. Every box has trivial permutation, so the directions in the diagram outside each box are independent of all powers. Write $\epsilon_i=1$ for ordinary slots and $-1$ for reflected slots. Let $w_{i\ell}$ be the writhe of one physical positive full twist in that box. It is $\pm2$ on two strands and $-2$ or $6$ on three, since every pair crosses twice with sign the product of the two direction signs. Thus the fixed writhe $w_0$ satisfies $|w_0|\le C$ and the total is $w_0+\sum_{i,\ell}\epsilon_iw_{i\ell}n_\ell$. Every variable writhe is even.

For the normalized Jones polynomial $V_{\mathbf n}=V_{\mathbf n}(A^{-4})$ put
$$
Q=d\prod_{\ell=1}^r(A^{s_\ell}-1)^m,\qquad
E_\ell=\sum_i\epsilon_i(-6-3w_{i\ell}).
$$
The exact expansion is
$$
Q V_{\mathbf n}=\sum_{\mathbf j\in\{-b,\ldots,a\}^r}
H_{\mathbf j}(A)\,
A^{\sum_\ell (E_\ell+s_\ell j_\ell)n_\ell}.
\tag{1}
$$
In each layer, $j_\ell$ counts the ordinary choices of the second numerator summand minus the reflected ones. The Laurent coefficients are independent of the powers.

Both $Q$ and every $H_{\mathbf j}$ have support in $[-B,B]$. Indeed, expanding each numerator into terms involving $I$ or $T$ costs at most $12$ in absolute scalar exponent per box. The resulting raw bracket is that of a knot with at most $C+6mr$ crossings, as both replacements preserve the permutation. For a knot diagram with $h$ crossings any state has at most $h+1$ circles. Starting with the single traversing component, each smoothing increases the component count by at most one. Thus all raw bracket exponents have magnitude at most $h+2(h+1)=3h+2$. The fixed writhe correction costs at most $3C$. The bound is
$$
12mr+3(C+6mr)+2+3C=B.
$$
For $Q$ the bound $12mr+2$ suffices. This argument avoids estimating entries of projection or Gram matrices.

For the triple list put $e_\ell=E_\ell/12\in\mathbb Z$ and $R=m+1$. At the prescribed powers the centers of the coefficient intervals in (1) are
$$
12(\lfloor B/6\rfloor+1)
\sum_\ell(e_\ell+j_\ell)R^{\ell-1}.
$$
Two distinct vectors $\mathbf j$ have distinct centers. In a difference, each digit has magnitude at most $m<R$, so reducing modulo $R$ and repeating proves uniqueness. Every nonzero center has distance greater than $2B$ from zero and from every other center. Hence if the left side equals $Q$, exactly one coefficient survives, its center is zero and its coefficient equals $Q$.

The surviving digits themselves might have carries against the target zero. This causes no problem. Substituting the surviving coefficient back into (1) shows that **for all signed powers** the normalized output is a single Laurent monomial. Every knot with monomial Jones polynomial is a unit by the value and first derivative at one. Equivalently, its modulus on the unit circle suffices for the next step. If one prefers to exclude carries directly, use $R=2m+1$ since $|e_\ell+j_\ell|\le2m$.

## From the list to all cap moves

At the fixed transcendental point take real orthonormal coordinates for the gluing form. Write $x$ for the input vector, $F$ for the raw exterior functional with markings absorbed, and $\widehat U=1\oplus U$ for $U\in U(L)$. Define
$$
f(U)=\frac{|F((\widehat Ux)^{\otimes a},\overline{\widehat Ux}^{\,\otimes b})|^2}{|d|^2}
$$
with arguments placed in their actual slots. The writhe factors have modulus one. A pure cap move acts unitarily and preserves the cap line, so division by its cap eigenvalue also changes no modulus. Thus $f(U)$ equals the squared modulus of the normalized Jones evaluation for any move whose cap-normalized action is $\widehat U$.

The phase products
$$
\Phi(\theta)=\prod_{\ell=1}^r\exp(\mathrm i\theta_\ell P_\ell)|_L
$$
in the physical order are limits of the normalized products of integer powers, since $A^{12}$ has infinite order and each exponent is free. By (1) and continuity $f=1$ on their image. The derivative at zero sends the coordinate vectors to $\mathrm i P_\ell|_L$, a real basis of $\mathfrak u(L)$. The inverse function theorem gives a neighborhood of the identity in the image. For each Hermitian $H$, $t\mapsto f(\exp(\mathrm i tH))$ is real analytic and equals one near zero, hence everywhere. Every unitary is of this form.

For an arbitrary cap move, write $J(A)=V(A^{-4})$ for its output polynomial. The modulus assertion gives $J(A)J(A^{-1})=1$ at a transcendental point, hence as a Laurent identity over the integers. Thus $J$ is a Laurent unit, and the knot normalization forces $J=1$. This proves the claimed equivalence.

## Check of the finite-word alternative

The original larger test also works. Let $G$ be the finite transported pair and triple generator list in the density lemma. Work over $\mathbb Q(A)$ with the planar matching space $M$ and its mirror $M^\vee$ obtained by the field involution $A\mapsto A^{-1}$ on entries. Here the superscript denotes this change of coefficients only. Put
$$
W=\operatorname{Sym}^a M\otimes\operatorname{Sym}^b M^\vee,\qquad
D=\dim W=\binom{c+a-1}a\binom{c+b-1}b.
$$
Under a synchronized letter the repeated input tensor evolves by the two symmetric powers of its raw matrices, times one common writhe scalar. The scalar is multiplicative along words because pure letters leave the directions on all ends unchanged. It can be taken outside the symmetric powers even when slot directions differ. The fixed exterior, with the fixed writhe and circle correction, restricts to a linear functional on $W$ using the symmetric tensor realization in characteristic zero.

Adjoin one constant coordinate and subtract it in the output functional. The spans of states reached by signed words of length at most $j$ start in dimension one and stabilize by $j=D$ in dimension at most $D+1$. A stable span is invariant under all letters. Therefore unity through length $D$ implies unity for all words. The modulus argument above, now using density directly, extends the conclusion to all cap moves.

Use $D$ repetitions of $G$ as the list, $r=D|G|$. Every word of length at most $D$ is obtained by choosing one signed letter per block and setting unused exponents to zero. In (1) each digit $E_\ell+s_\ell j_\ell$ has magnitude at most $24m$. The powers $(2B+1)(48m+1)^{\ell-1}$ separate these digits and the zero target since all differences have magnitude at most $48m$. Thus one successful output implies unity for every signed exponent vector in this larger list as well. This checks the proposed finite-word bound and its constants.

## Optional shorter lists

Only the orbit of $v=\operatorname{proj}_L x$ matters. If $v=0$ the modulus is already constant. Otherwise the orbit is the sphere of radius $\|v\|$ in $L$. For a fixed $X$ one can select $2q-1$ conjugates whose vectors $\mathrm iP_\ell v$ span its real tangent space, since all conjugates span the Hermitian matrices. The derivative of $\Phi(\theta)v$ then gives a neighborhood of $v$ on that sphere. The preceding analytic argument along unitary paths applies unchanged.

A list independent of $X$ of length $4q-4$ also suffices. In the projective space of complex $q$ by $q$ matrices the rank-at-most-two locus has dimension $4q-5$. Indeed the rank-two stratum consists of products of full-rank $q$ by $2$ and $2$ by $q$ matrices modulo a change of middle basis, followed by projectivization. At each step choose a conjugate $P_\ell$ so that $\operatorname{tr}(P_\ell Z)=0$ contains no component of the remaining projective locus. For each component fix one point $Z$. The trace functional there is nonzero on some rank-$s$ projection by complex spanning. Its nonzero set is open dense on the connected real-analytic projection orbit. A finite intersection of these open dense sets contains an actual conjugate by density. Each section lowers dimension by at least one, giving the empty set after at most $4q-4$ choices.

For every $v\ne0$, any $w$ real-orthogonal to all $\mathrm iP_\ell v$ gives
$$
Z=(vw^*-wv^*)/(2\mathrm i),\qquad \operatorname{tr}(P_\ell Z)=0 .
$$
As $\operatorname{rank}Z\le2$, this forces $Z=0$, so $w$ is a real multiple of $v$. The tangent span is therefore full at every $v$. The submersion theorem gives the required neighborhood. The universal $q^2$ list proved above avoids this projective dimension argument.
