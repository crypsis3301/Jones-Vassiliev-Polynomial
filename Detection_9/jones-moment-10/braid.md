# Cap stabilizers and correlated braid substitutions

Local research at the baseline in [target.md](target.md) and [Note 09](../jones-moment-09/STATE.json). This is a candidate proof for review. The hypotheses concern ordinary Jones polynomials as Laurent identities. No pointwise implication about knots at a single root of unity is intended.

## The vacuum module

Let $n=2b$, $b\ge3$, over an algebraic closure $F$ of $\mathbb C(A)$. Write $M$ for the Kauffman bracket module on $n$ marked boundary points with no free ends, with basis the noncrossing matchings. Take $\delta=-A^2-A^{-2}$ and $\sigma_i=A I+A^{-1} e_i$. Let $v$ be the adjacent-pairs cap vector, and $v^\flat$ the row obtained by closing with these caps, with each loop worth $\delta$. Write $L=\ker v^\flat$, so $M=Fv\oplus L$. Let $H$ be the **pure** braid subgroup preserving these caps up to unframed isotopy and $H'$ its commutator subgroup.

**Claim 1.** The Zariski closure of $H'$ on $M$ contains $\operatorname{SL}(L)$ acting trivially on $Fv$. In particular it suffices to use cap-preserving pure braids with all pairwise linking numbers zero. This applies to any braid transport of the system of caps, with the row transported contragrediently.

Here is a proof in detail.

### Obtaining infinitesimal operators

Use full twists on the individual pairs and the pure slide of a pair $i$ around either endpoint of another pair $j$. To make the slide, move the entire pair next to the chosen endpoint by a block braid, take the full twist on the three consecutive strands times the inverse full twist on the pair, then undo the move. A cup at the end of the moving pair can be pulled along its doubled path and across the stationary strand by naturality of the cup, so the slide preserves the caps. A pair twist only curls its own cup. For arbitrary positions, adjacent block exchanges of whole pairs and internal exchanges of the two endpoints give all the required conjugations. On $M$ these pure generators fix both the cap line and the kernel of the closing row. This also follows by reflecting diagrams and replacing $A$ by $A^{-1}$, which takes every braid matrix to its adjoint inverse with respect to the gluing form.

Full twists on two and three strands are diagonalizable with eigenvalues integral powers of $A$. On two strands the eigenvalues are $A^2,A^{-6}$. On three strands they are $A^6,A^{-6}$, by the quotient killing both turnbacks and the turnback identity that a full twist on a pair capped off among the three strands leaves a full twist on that pair. Equivalently multiply $(\sigma_1\sigma_2)^3$ by $e_1,e_2$ on the right to get $A^{-6}e_1,A^{-6}e_2$. The two full twists in the slide commute. Consequently each pure generator $g$ above has a decomposition
$$
\rho(g)=\sum_d A^d P_d
$$
with pairwise orthogonal spectral idempotents in the algebraic sense. Its integral powers are Zariski dense in the image of $z\mapsto\sum_d z^dP_d$, since $A$ is transcendental. Hence $D_g=\sum_d dP_d$ belongs to the Lie algebra of the closure of $H$.

At $A=1$ the generator matrices are the identity, including the slides. The operators $D_g$ are regular there and specialize to $\rho(g)'(1)$. Indeed $D_g=\log(\rho(g))/\log A$ in the Laurent series field at $1$, using the series logarithm at the identity. The spectral expression proves this by diagonalization, or one can expand each $\log(A^d)$ first and use that there are finitely many spectral projectors with bounded pole orders. This argument needs no smoothness assertion about a family of algebraic groups.

At $A=1$ identify $M$ with the $\mathrm{SU}(2)$-invariants in $(\mathbb C^2)^{\otimes n}$. Take cup $u\otimes w-w\otimes u$ for an orthonormal basis $u,w$ and cap its negative transpose. The zigzags are identities and a circle has value $-2$. Then $e_i$ acts as $-2$ times the singlet projector, and $I+e_i$ is the transposition. The noncrossing cup tensors are independent by their distinct leading words (give the left endpoint of every pair $u$), and the invariant dimension is the Catalan number by the elementary spin-$1/2$ tensor product rule. The cap row is the adjoint of the cap vector up to a common sign.

Write $\mathbf S_a$ for the triple of spin-$1/2$ matrices at endpoint $a$ (Pauli matrices divided by two), with the dot denoting a sum of products of corresponding components. The derivative of $\sigma_a^2$ at $1$ is
$$
2I-8P_{\rm singlet}=8\mathbf S_a\cdot\mathbf S_{a+1}.
$$
The derivative at $1$ on pure braids adds on multiplication and transforms by permutation under conjugation. In particular the derivative of a three-strand full twist is the sum of the three pair contributions, by factoring that twist into the three pure pair generators. Thus our controls, up to scalar factors, include the operators
$$
\mathbf S_{i+}\cdot\mathbf S_{i-},\qquad
\mathbf J_i\cdot\mathbf S_{j+},\qquad
\mathbf J_i\cdot\mathbf S_{j-},
\qquad \mathbf J_i=\mathbf S_{i+}+\mathbf S_{i-}.
$$

### From the controls to matrix units

Each pair is a sum of its singlet $\mathbb C$ and its spin-one space $W$. Decompose the invariant space orthogonally by the support $S\subseteq [b]$ of pairs in $W$. The empty support is the cap line. Singletons contribute zero. Each two-element support $\{i,j\}$ gives a single unit vector denoted $|ij\rangle$, up to phase. Its two spin-one factors couple to spin zero. Let $h_j$ project onto the active (spin-one) part of pair $j$. It is the first control above plus $3I/4$, so its adjoint action is available. We have
$$
C_{ij}=\mathbf J_i\cdot\mathbf J_j,\qquad
B_{ij}=\mathbf J_i\cdot(\mathbf S_{j+}-\mathbf S_{j-}).
$$
The difference of endpoint spins is odd under exchange, hence switches the two summands of pair $j$. Extract the raising part
$$
T_{ij}=\tfrac12\big([h_j,[h_j,B_{ij}]]+[h_j,B_{ij}]\big).
$$
Its adjoint is available with the opposite sign on the last commutator. It adds $j$ to the support if $i$ is active and $j$ absent, and vanishes otherwise. In the allowed case it is the same nonzero scalar times the isometric antisymmetric embedding $W_i\to W_i\otimes W_j$ on those factors. Indeed on the singlet at $j$, the three components of the difference give a nonzero orthogonal triple of equal norm, and the spin-one matrices in Cartesian coordinates are the infinitesimal rotations times $\sqrt{-1}$. In particular $T_{ij}^*T_{ij}$ is a positive scalar on this domain. When $i,k$ are active and $j$ absent, $T_{ij}^*T_{kj}$ is a common nonzero scalar times $C_{ik}$.

For distinct $i,j,k$ start with
$$
X=[T_{ik},C_{ij}],\qquad Y=[T_{ij},C_{ik}].
$$
The first operator requires $i,j$ present and $k$ absent. The second requires $i,k$ present and $j$ absent. On the corresponding two-element support each gives a nonzero vector on $\{i,j,k\}$. In fact $C_{ij}$ has eigenvalue $-2$ on $|ij\rangle$, and $-1$ on the triple invariant, since the first two factors there couple to spin one. The same holds on exchanging $j,k$. There is just one triple invariant, so these two outputs have nonzero inner product.

If another index $\ell$ remains, replace $X,Y$ by $[T_{k\ell},X],[T_{j\ell},Y]$. On the two starting supports, the rightmost addition in the subtracted term vanishes because its control is absent. The two new outputs have nonzero inner product by $T_{k\ell}^*T_{j\ell}\propto C_{kj}$ and the eigenvalue $-1$ on the triple. For each further unused index $r$, bracket both operators on the left by $T_{\ell r}$, always using the same $\ell$. The rightmost addition again vanishes on each starting support, and the common embedding preserves nonorthogonality.

Both final operators have rank one. Indeed each addition requires the added index absent at the start, since no factor removes any index. The first operator requires $i,j$ active, neither of which is added. The same argument holds for $i,k$ in the second. Thus the operators are $|x\rangle\langle ij|,|y\rangle\langle ik|$ with nonorthogonal outputs on full support. The commutator of the adjoint of the first and the second yields a nonzero multiple of $|ij\rangle\langle ik|$. All adjoints used here are available since the original controls are self-adjoint. The graph on pairs joined by shared indices is connected. Matrix-unit commutators therefore give the entire special linear algebra on the sum of two-element supports, acting by zero elsewhere.

Extend this algebra by increasing support size. On a support of size $m\ge3$, the images from size $m-1$ by the maps $T_{ij}$ give every invariant antisymmetric in some specified pair, since the antisymmetric square of $W$ is $W$. The smallest subspace containing all these images and stable under the $C_{ij}$ within the support is the full invariant space there. Indeed its orthogonal complement would be stable by self-adjointness and lie in the totally symmetric tensors. On this complement all $C_{ij}$ would agree, by conjugating with permutations acting trivially on the complement. Their sum is $-mI$ by total spin zero. Thus their common value would be $-2/(m-1)$, whereas on a symmetric pair the only eigenvalues are $-2,1$. This is impossible for $m\ge3$.

To see the Lie-algebra implication explicitly, bracket a matrix unit $|z\rangle\langle R|$ with a raising map on the left, where $R$ is any minimal support different from the source of $z$ when $z$ is minimal. The right term vanishes since lowering kills every minimal support. Bracketing with $C_{ij}$ produces its left action up to a scalar multiple of the original matrix unit, since $R$ is an eigenvector. One can change the right index via the minimal matrix units once the left vector has larger support. The spanning argument of the previous paragraph now gives all such maps to larger supports. Adjoints and brackets supply all the remaining off-diagonal units and diagonal differences. This proves that the derived Lie algebra of the specialized controls contains $\mathfrak{sl}(L|_{A=1})$.

### Returning to generic $A$

Every commutator of the generic controls, and every bracket of such a commutator with another control, belongs to the Lie algebra of the closure of $H'$. Indeed group commutators on the closure of $H$ lie in the closure of $H'$ by density, and differentiation gives the Lie brackets. Independent specialized matrices remain independent generically by a nonvanishing minor. On the other hand $H'$ fixes $v$ and $v^\flat$ and has determinant one. Its closure is therefore contained in the copy of $\operatorname{SL}(L)$ fixing $v$. The dimension just proved gives equality in characteristic zero, by connectedness of $\operatorname{SL}(L)$. This proves Claim 1.

**Immediate consequence.** For any vector $u$ off the cap line, the orbit $H'u$ is Zariski dense in the affine hyperplane $v^\flat z=v^\flat u$, since $\dim L\ge2$. This applies to the bracket of any loop-free tangle with these ends closing to a knot by the specified caps. At $A=1$ all crossings act as transpositions, so the vector is the matching of the tangle up to sign. It cannot be proportional to the cap matching when their union is a single cycle and $b>1$. Distinct pairings give nonproportional tensors even for crossing pairings, as is seen by taking the reduced two-endpoint density matrix on a pair in one but not the other (pure singlet versus the scalar matrix $I/4$). Thus the orbit assertion applies before specialization as well.

## Keeping every sector of an open braid

For $0\le s\le b$ write $M_s$ for the bracket module with $n$ marked endpoints and $2s$ through strands, modulo diagrams with fewer through strands. Here $M_0=M$. Put $L_s=M_s$ for $s>0$, $L_0=L$.

**Claim 2.** The simultaneous closure of $H'$ on these modules is the product
$$
\prod_{s=0}^b\operatorname{SL}(L_s),
$$
with the same fixed cap line in $M_0$.

For clarity, the half-diagram basis for $M_s$ consists of noncrossing matchings on $n+2s$ points with no pair internal to the last $2s$ consecutive points. The quotient simply kills matchings violating that condition. At $A=1$ project the last $2s$ tensor factors to symmetric tensors. This kills every excluded matching and is onto the invariants with a spin-$s$ factor there, since projection commutes with $\mathrm{SU}(2)$. The number of surviving half-diagrams is the number of nonnegative paths of $n$ steps $\pm1$ ending at $2s$, by taking left endpoints as up steps. This equals the multiplicity of spin $s$ by spin-$1/2$ tensoring, hence the map is an isomorphism. In particular
$$
d_s=\dim M_s=\binom{2b}{b-s}-\binom{2b}{b-s-1}.
$$
The simultaneous matrices of the modules determine all open-bracket coordinates of a braid over $F$. Indeed at $A=1$ the representation on the entire $n$-fold tensor power is faithful on the diagram algebra by bending to the independent noncrossing tensors with $2n$ ends. The multiplicity spaces just described see this action, since it commutes with $\mathrm{SU}(2)$. Injectivity persists by a nonzero minor. One can also count $\sum_s d_s^2$ by cutting a full matching into two half-diagrams.

We first work at $A=1$ with the same Lie controls, now on the spin-$s$ multiplicity spaces. Equivalently, couple to a spectator spin $s$ to obtain invariants. All preceding local operator formulas hold. For $s>0$ the minimal possible support has size $s$ and contributes one vector for each $s$-element subset $S$, since the maximal spin in $W^{\otimes s}$ occurs once. Denote this vector by $|S\rangle$. Every pair control $C_{ij}$ acts on it by a scalar. If $s=b$ the whole multiplicity space is one-dimensional, so assume $s<b$.

Fix $S$ and $i\in S,\ j\notin S$. Start with $X=T_{ij}$ and $Y=T_{ji}$. On $|S\rangle$ and $|S-i+j\rangle$ respectively these yield nonzero proportional vectors. Indeed on the pair of active factors $i,j$ in the output they are the same spin-one embedding into the antisymmetric square, with the roles of its factors exchanged. If there is another unused index $\ell\notin S\cup\{j\}$, extend as before by $[T_{j\ell},X]$ and $[T_{i\ell},Y]$. The resulting vectors have nonzero inner product, since the intervening $C_{ij}$ acts on the antisymmetric pair by $-1$. Extend both operators to all remaining indices $r$ outside $S\cup\{j,\ell\}$ by bracketing on the left with $T_{\ell r}$. Minimality of the initial support size implies the final operators have rank one on this sector. For $X$, all indices outside $S$ must initially be absent, forcing the initial support to equal $S$. Likewise for $Y$ and $S-i+j$. Adjoint brackets give the elementary units for adjacent $s$-element sets, and these generate the special linear algebra on the minimal supports since one-element exchanges connect all the sets.

The extension to higher supports uses the same proof as for $s=0$. For size $m>s$ the common hypothetical eigenvalue on a symmetric residual space is now
$$
\frac{s(s+1)-2m}{m(m-1)},
$$
strictly larger than $-2$ and strictly smaller than $1$ for $s\ge1$ and $m>s$. This contradicts the symmetric pair eigenvalues. Thus the Lie algebra projects onto the full special linear algebra on each multiplicity space after taking its derived algebra.

Here is why the factors vary independently. The Lie polynomial giving an elementary unit between adjacent minimal supports for $s>0$ vanishes on every sector with minimum support size $>s$, since it contains the bracket of operators adding $b-s$ indices. For $s=1$ it even vanishes on the nonempty part of the vacuum sector and it kills the empty state. The vacuum construction vanishes on sectors $s>2$. A subalgebra of a direct sum of simple Lie algebras projecting onto each is a sum of diagonal copies across isomorphic factors. To see this inductively, project away the last factor. The kernel is an ideal of the last simple algebra, either the whole algebra or zero. In the latter case the last projection is a surjection from the preceding subdirect sum, nonzero on just one of its simple factors by commutativity of distinct summands and simplicity. The vanishing tests exclude every such identification except possibly the vacuum and $s=2$. Those factors have different dimensions, since
$$
\frac{d_2}{d_0}=\frac{5b(b-1)}{(b+2)(b+3)}\ge1
\quad(b\ge3),\qquad \dim L_0=d_0-1.
$$
All arguments take place in the derived algebra, where the cap line is fixed and each trace vanishes. Specializing the Lie polynomials and lifting independence by minors as before proves Claim 2.

## A density theorem for a single plat fiber

Write $\Gamma(B)$ for the tuple of all bracket matrices of a **pure** braid $B$, together with the torus coordinates
$$
t_{ij}(B)=A^{2\lambda_{ij}(B)}\qquad(i<j),
$$
where $\lambda$ is the vector of pairwise linking numbers, half the signed pure crossing counts. Take two systems of trivial caps $P,Q$, allowing arbitrary braid transports. Assume their endpoint pairings together give a single cycle. Write $K(B)$ for the plat with $P$ above $B$ and $Q$ below. Orient the cycle and take $\epsilon_i\in\{1,-1\}$ for the strand directions on the pure part, so the two ends of each matched pair have opposite signs.

**Claim 3.** Suppose $V_{K(B_0)}=V_{K(B_1)}$. Then
$$
\Gamma(B_1)\ \in\
\overline{\Gamma(H_P B_0 H_Q)}^{\,\mathrm{Zar}},
$$
where the left and right groups consist of the pure braids preserving the respective caps. In particular the closure is the same for either input. The statement includes nonpure braids of any fixed common permutation, by removing a fixed braid with that permutation and absorbing it into one system of caps.

**Proof.** Write $p,q$ for the cap columns, with rows $p^*,q^*$ normalized by $\delta^{-b}$ so $p^*p=q^*q=1$. Here the unscaled dual to a transported column is the opposite cap system, using the inverse transport. In a noncrossing basis, $^*$ on a column means transpose with $A$ replaced by $A^{-1}$, followed by the gluing matrix divided by $\delta^b$. The crossing relation gives the corresponding adjoint inverse on braid matrices. On $M_0$ put
$$
f(B)=p^*\rho(B)q,\qquad g(B)=q^*\rho(B)^{-1}p.
$$
Then $g(B)=f(B)|_{A\mapsto A^{-1}}$. For $t=(t_{ij})$ put
$$
\chi(t)=\prod_{i<j}t_{ij}^{3\epsilon_i\epsilon_j}.
$$
The writhe difference between two such plats is $2\sum_{i<j}\epsilon_i\epsilon_j(\lambda_{ij}(B_1)-\lambda_{ij}(B_0))$. The equality of normalized polynomials therefore gives
$$
f(B_1)=\chi(t(B_1)/t(B_0)) f(B_0),\qquad
g(B_1)=\chi(t(B_1)/t(B_0))^{-1} g(B_0).
$$
On either cap stabilizer the corresponding column and row are eigenvectors with eigenvalue $\chi(t)$. Indeed cap preservation gives the scalar by the writhe of the pure braid on the paired orientations, and the inverse adjoint gives the row assertion. The same formulas hold throughout the algebraic closures.

The product of the torus projections of the two cap groups is Zariski dense in the full linking torus, and their algebraic closures project jointly onto it. To see this, for each pair $i,i'$ of $P$ take the internal full twist and the slide about any other endpoint $k$. Their linking vectors are $e_{ii'}$ and $e_{ik}+e_{i'k}$, where $e_{ab}=e_{ba}$ denotes a coordinate vector. Transport conjugation merely permutes the indices. Do the same for $Q$. A symmetric matrix with zero diagonal annihilating all those vectors has opposite rows at each matched pair. The matching graph is connected, hence all rows are equal up to sign and the zero diagonal forces every entry to vanish. These integer vectors thus span over the rationals. The corresponding one-parameter tori lift to the closures by the full-twist and slide argument above, now including their torus coordinates. Products of the lifted tori project onto the full torus, since a full-rank integer exponent matrix gives a surjective torus map over an algebraically closed field.

Choose lifts $h_P,h_Q$ in the closures so that $D=h_P\Gamma(B_0)h_Q$ has exactly the torus coordinates of $\Gamma(B_1)$. Its vacuum matrix has the same $f,g$ as the target, using the same formulas for invertible matrices. In every sector the determinants also coincide. In fact all Artin generators have identical determinant in a fixed sector by conjugacy, and that determinant is a sign times a power $A^{a_s}$ by the two eigenvalues $A,-A^{-3}$ of a generator. The determinant of any pure braid is therefore $(\prod_{i<j} t_{ij})^{a_s}$, which extends to closures.

By Claim 2 we may multiply on both sides independently by all the indicated special linear groups with trivial torus coordinates. This matches every sector $s>0$ by its determinant. In the vacuum sector work between the splittings $Fq\oplus L_Q$ and $Fp\oplus L_P$. The scalars $f,g$ are nonzero and $fg\ne1$, since at $A=1$ their product is $4^{1-b}$ by a one-component closing. In a matrix
$$
\begin{pmatrix}f&r\\ c&E\end{pmatrix}
$$
the block $E$ has determinant $g$ times the determinant of the whole matrix, hence is invertible. Match this block using a determinant-one left multiplication. Then $rE^{-1}c=f-1/g\ne0$. The stabilizer of the matched block acts on $E^{-1}c,r$ as a vector and covector under $\operatorname{SL}(L_Q)$. It is transitive for the prescribed nonzero pairing, by mapping the vectors and choosing bases of the covector kernels with the requisite determinant. Here $\dim L_Q\ge2$. This finishes the matching and proves Claim 3.

**Transfer.** For a fixed permutation and fixed plat caps, the same polynomial and regular identities in the open braid brackets and linking torus hold on the presentations of *any one* knot in a Jones fiber as on the entire fiber. This includes arbitrary prescribed repetitions, inverses and mirrors of the same input braid in a fixed exterior diagram, and stabilization operations given by adjoining straight strands and fixed diagrams. Indeed the inverse is regular on the product of general linear groups. Mirroring the braid equals applying top-bottom reflection in the diagram algebra to its inverse, and reflection is a linear operation there. All open bracket coordinates are recovered by a fixed linear map from the sector matrices. For normalizing any output with fixed orientation, the input contributions to writhe are fixed signed sums of the pairwise crossing counts, so their factors are Laurent monomials in the torus coordinates. In the nonpure case there is in addition a fixed contribution from the removed permutation braid. Endpoint permutations, hence the output component counts, are constant. These operations give regular expressions over $F$ and the vanishing of an identity passes to the closure in Claim 3. Several independently presented inputs can be handled one at a time.

The unknot has a plat of every prescribed permutation for which the closing is a knot. For the pure presentation with transported caps, choose a braid taking the bottom caps to a system with the same prescribed pairing that closes unknotted against the upper caps. To see existence, straighten the upper caps by an inverse transport. The stabilizer of these adjacent pairs acts by the entire permutation group of pairs with independent endpoint exchanges. It is transitive on lower pairings making a single cycle with the upper pairing, by labeling the pairs in order around the cycle. Start with the shifted noncrossing lower matching, whose closing is crossing-free. This gives an unknotted lower system with the desired pairing. It is a braid transport of the original lower system, and the transport can be made pure by precomposing with a lower stabilizer element correcting the permutation. Restoring the upper transport preserves the conclusion.

In particular a fixed open-braid formula gives a Jones unit on **every presentation** of one unit at this size and permutation if and only if it does so on all unknotted presentations there. This conclusion permits genuinely correlated braid copies. It does not assert that the output knot type transfers, and imposes no such transfer for a diagram chosen separately for each input. No increase in genus relative to bridge number, nor a proof of infinitude of prime units, follows yet.

## Low degree with copies of the same handedness

**Claim 4.** Let a fixed exterior use $m$ ordinary copies of the same open braid, with any fixed markings and orientation-preserving spatial rotations. Suppose
$$
1\le m<\min(d_0-1,2b-1).
$$
Assume its output is a knot and its normalized Jones polynomial is constant over all presentations of a single knot at this size and permutation. Then the strand directions in every copy are $\epsilon$ or $-\epsilon$. The unnormalized output bracket on **every** open skein element $X$, including singular matrices and nonbraid tangles, is a scalar times $(p^*Xq)^m$. On actual braids the normalized output is a fixed multiple of $V_{K(B)}^m$. In particular if the input and output constants are both $1$, this multiple is $1$. Replacing every copy by its mirror gives the corresponding mirrored statement.

**Proof.** Again absorb a fixed permutation braid, so the varying part is pure. The raw output bracket is a homogeneous degree-$m$ polynomial $P$ in the open matrices by multilinearity. Write $y$ for the scalar on $M_b$, which on pure braids is $\prod_{i<j}t_{ij}$. If $\eta^{(\ell)}$ is the vector of strand signs in the $\ell$th copy, the constant-output hypothesis means
$$
P=C\prod_{i<j}t_{ij}^{3\sum_\ell\eta^{(\ell)}_i\eta^{(\ell)}_j}
$$
on presentations of the chosen knot, with $C\ne0$. No assumption on its Jones value is needed since all knot polynomials are nonzero. The proof of Claim 3 realizes in this closure **every** tuple with arbitrary $t$, the prescribed determinants, and $f=c\chi(t),\ g=c'/\chi(t)$ for fixed nonzero $c,c'$ with $cc'\ne1$. In fact it first chooses lifts giving any $t$, then uses just those scalar conditions to match the remaining matrices.

Fix $t$. On each nonvacuum nonscalar sector we impose a determinant equal to a nonzero constant. Its size $d_s$ is at least $2b-1$ for $1\le s<b$. Indeed the ratios $d_{s+1}/d_s=(2s+3)(b-s)/((2s+1)(b+s+2))$ decrease, so the minimum is at an endpoint, and $d_1=3b d_0/(b+2)\ge 2b-1$ while $d_{b-1}=2b-1$. On the vacuum sector fix $f$ as a coordinate and write the rest as $r,c_1,E$ in the previous block display. The only remaining conditions are
$$
\det E=D,\qquad r\,\operatorname{adj}(E)c_1=D',
$$
where $D\ne0$ and $D'=D(f-1/g)\ne0$. The vanishing ideal is generated by these two equations. Indeed one may invert $\det E$ in their quotient, and the substitution $c_1=Ez$ identifies it with the product of a fixed nonzero determinant variety and $rz=D'/D$. These varieties are smooth by their gradients, so the quotient is reduced. The same reasoning applies to the single determinant in each other sector.

Every nonzero member of this vacuum ideal has degree at least $d_0-1$. The two leading forms $\det E$ and $r\,\operatorname{adj}(E)c_1$ are coprime by irreducibility of the generic determinant and the smaller $E$-degree in the second form. If leading terms cancel in an expression $UA+VB$ in the two generators, the leading parts of $U,V$ are a common homogeneous multiplier times the leading parts of $B,-A$. Subtract that multiplier times $(B,-A)$ from the coefficient pair to decrease the maximal degree. Iteration gives the asserted bound. For a single determinant the analogous bound is its size. Therefore the constant-value identity for $P$ extends to every matrix with the same two coordinates $f,y$, regardless of determinants or inverse entries. To see this one sector at a time, hold every other sector fixed at any allowed point, drop that sector's equations by the degree bound, and proceed to the next with the freed coordinates arbitrary.

The two torus characters $\chi(t),\prod t_{ij}$ are independent since there are both like and unlike strand directions. Thus $f,y$ range over the entire two-dimensional torus. Polynomiality gives $P$ as a polynomial solely in $f,y$ on **all matrices**. Its homogeneity and the single character on the right of the displayed formula imply $P=C_0 f^a y^{m-a}$ for some integer $0\le a\le m$. Comparing exponents and restoring the diagonal entries of the sign Gram matrix yields
$$
\sum_{\ell=1}^m\eta^{(\ell)}(\eta^{(\ell)})^{\mathsf T}
= a\epsilon\epsilon^{\mathsf T}
+\frac{m-a}{3}\mathbf 1\mathbf 1^{\mathsf T}
+\frac{2(m-a)}3 I_n.
$$
If $a<m$ the right side has full rank $n$, whereas the left side has rank at most $m<n$. Hence $a=m$, and every sign vector is in the span of $\epsilon$. The normalized statement follows by the identical writhe factors, evaluating the constant multiple at the original braid. Fixed permutation braids can be restored since multiplication by such a braid is a linear automorphism of the whole skein algebra.

## Mixed copies and presentation invariance

Let $m,r$ count copies of the open braid and its mirror. An inverse can also be written as a reflected mirror, so any prescribed diagram reflection can be treated by recording its net handedness. Use $\eta^{(\ell)}$ as before, with the original strand indices pulled back through each fixed operation. Write
$$
S=\sum_{\rm ordinary}\eta^{(\ell)}(\eta^{(\ell)})^{\mathsf T}
-\sum_{\rm mirror}\eta^{(\ell)}(\eta^{(\ell)})^{\mathsf T},
\qquad \psi(t)=\prod_{i<j}t_{ij}^{3S_{ij}}.
$$
The unnormalized output $P$ is now polynomial of bidegree $(m,r)$ in $X,X^{-1}$, since the mirror is a fixed linear reflection of the inverse. Its normalized value is a nonzero fixed scalar times $P/\psi(t)$. The two vacuum entries on actual braids are $f=c\chi(t)v$ and $g=c'\chi(t)^{-1}w$, where $v=V_{K(B)}$ and $w=V_{K(B)}(t_{\rm Jones}^{-1})$ denotes Jones-variable inversion, unrelated to the linking torus. The constants satisfy $\kappa=cc'=\delta^{2-2b}$.

**Claim 5.** Suppose the output is a knot whose normalized polynomial is constant on presentations of *each* input knot separately, at this size and permutation. There are an integer $d$ and a polynomial $Q$ over the bracket field such that
$$
V_{\rm out}=v^{\max(d,0)}w^{\max(-d,0)}Q(vw),\qquad
|d|+2\deg Q\le m+r.
$$
Moreover $\psi=\chi^d y^z$ for some integer $z$, where $y=\prod t_{ij}$. If $\max(m,r)<\min(d_0-1,2b-1)$, then $d=m-r$ and $\deg Q\le\min(m,r)$.

**Proof.** Choose bases in the two splittings of the vacuum sector. Its prescribed determinant in these bases is some fixed nonzero scalar times $y^{a_0}$, denoted by $\Delta$. For each input knot the proof of Claim 3 permits evaluating $P$ at
$$
X_0=\operatorname{diag}\left(
\begin{pmatrix}f&h\\ h&g\end{pmatrix},\,\Delta,1,\ldots,1\right),
\qquad h^2=fg-1.
$$
Use $\operatorname{diag}(y^{a_s},1,\ldots,1)$ on other sectors. Both choices of $h$ give the prescribed normalized constant on this knot, for every $t$ in the linking torus. Average the choices, replacing each $h^{2j}$ by $(fg-1)^j$. Both the two-by-two matrix and its inverse have linear entries in $f,g,h$. Thus the result is a finite sum of terms $C_{abk}f^a g^b y^k$ with $a,b\ge0$ and $a+b\le m+r$, independent of the input knot except for the values of $f,g$. Compare Laurent characters of $t$ with the prescribed constant times $\psi(t)$. At least one term has character $\psi$, since the prescribed value is nonzero. The independence of $\chi,y$ shows every such term has the same $a-b=d$ and $k=z$. Taking that coefficient proves the unrestricted formula.

For the sharper bound one can avoid averaging over any group. Scale the vacuum block above by an arbitrary $(d_0-1)$st root of unity on the $L_P$ rows, leaving the first row fixed, and similarly on the $L_Q$ columns. Also scale each nonscalar nonvacuum sector by an arbitrary $d_s$th root of unity. These transformations preserve $f,g$ and the determinants. Average independently over the finite sets of roots before substituting the special matrices. For each nonscalar nonvacuum sector, surviving monomials involve equally many matrix and inverse entries, since their difference is divisible by $d_s$ and lies between $-r$ and $m$. At the vacuum rows in $L_P$ and columns in $L_Q$ the same equality holds, treating each inverse index as belonging to the corresponding opposite side. In a surviving monomial, let $u$ be the number of vacuum matrix entries minus inverse entries. Then the number of ordinary entries using the first output row minus inverse entries using the first input column of the inverse is $u$, and analogously at the other side.

To remove the determinants from the special-matrix evaluation, distribute the prescribed determinant by a **common** factor $\Delta^{1/(d_0-1)}$ on all rows of $L_P$ after starting with the displayed block and all remaining diagonals equal to one. On nonscalar nonvacuum sectors take scalar matrices $y^{a_s/d_s}I$. The equal counts just proved cancel all these factors. The scalar sector therefore contributes exactly $y^{m-r-u}$.

Scale the first row by $\lambda$ and compensate the determinant by a common factor $\lambda^{-1/(d_0-1)}$ on $L_P$. This changes $f,g$ to $\lambda f,\lambda^{-1}g$, and every surviving monomial acquires exactly $\lambda^u$. Consequently one may evaluate initially at $f=cv,g=c'w$ and apply this operation with $\lambda=\chi(t)$. The only surviving torus characters are $\chi^u y^{m-r-u}$. Thus the coefficient needed has $u=d$ and $z=m-r-d$.

Comparing off-diagonal characters and restoring the diagonal entries gives
$$
S=d\epsilon\epsilon^{\mathsf T}
+\frac{m-r-d}{3}\mathbf 1\mathbf 1^{\mathsf T}
+\frac{2(m-r-d)}3 I_n.
$$
If $m-r-d\ne0$, the form on $\epsilon^\perp$ is definite of that sign. But $S$ has at most $m$ positive and at most $r$ negative eigenvalues, both less than $n-1$. Hence $d=m-r$ and the degree bound follows.

### A single ordinary copy and a single mirror

**Claim 6.** Let $m=r=1$. Constancy of the normalized output over presentations of just one input knot already implies
$$
V_{\rm out}=a+b_1vw
$$
on all braids with the same permutation. In particular if the starting input and output are units, the formula is $1+b_1(vw-1)$.

The finite root averaging and row scaling in Claim 5 apply to any one chosen input, so $\psi=1$ and its raw output is constant in that orbit. Hold $y$ and all other sectors fixed, with their prescribed determinants. Since $\chi$ varies freely at fixed $y$, the vacuum sector fills in the closure all matrices satisfying
$$
\det X_0=\Delta,\qquad f\,\operatorname{cof}_{11}(X_0)=\kappa_0\Delta,
$$
where $\kappa_0=\kappa v_0 w_0$ is the value $fg$ on the chosen input and $\kappa_0\ne0,1$. This is again the vanishing ideal. Indeed the lower-right block $E$ is invertible, $f=\kappa_0\Delta/\det E$, and with $c_1=Ez$ the remaining relation is $rz=(\kappa_0-1)\Delta/\det E$. Rescaling $z$ gives a product of a general linear group and a smooth nonzero pairing variety. The two generators have coprime leading forms of degree $D=d_0$.

Subtract the fixed raw output and multiply the difference by $\Delta$. Replace each vacuum inverse entry by its cofactor divided by $\Delta$. This gives a polynomial of degree at most $D$ in $X_0$, with top part independent of all other sectors and of $\Delta$ because only a vacuum entry times a vacuum inverse entry contributes at degree $D$. By the leading-form argument of Claim 4 it is a linear combination of the two displayed generators with scalar coefficients. Those scalars are fixed uniquely by the degree-$D$ part, hence do not depend on the other data. On any vacuum matrix of the prescribed determinant the raw difference is therefore a fixed multiple of $fg-\kappa_0$. Since $\psi=1$ and $fg=\kappa vw$, the conclusion follows.

**Endpoint test.** The coefficient $b_1$ is regular at $A=1$ and $b_1(1)$ belongs to $\{0,1\}$. In fact the identity just proved holds for all matrices with the prescribed determinants and scalar sector $y$, with $vw$ interpreted as $fg/\kappa$. The sector map and its inverse are regular at $1$ by the independence check in Claim 2. The bases of the vacuum splittings can be chosen regular and invertible there. At $y=1$ take all nonvacuum matrices to be identities and use $\operatorname{diag}(1,\Delta,1,\ldots,1)$ in the vacuum splittings. Then $fg=1$ differs from $\kappa_0$ at $1$, so evaluation proves regularity of the coefficient. Also $a(1)=1-b_1(1)$ from evaluating any actual input knot.

At $A=1$ all even permutations of the varying strands are allowed matrices with $y=1$, since the action factors through the symmetric group and each determinant on an even permutation is one. For any such permutation let $l,L$ be the component counts of the input and output diagrams with that permutation. The formula at $1$ gives
$$
1+b_1(1)(4^{l-1}-1)=\pm 2^{L-1}
$$
by the circle evaluation, since $fg/\kappa=4^{l-1}$ and the fixed output normalization has absolute value $1/2$. Every $1\le l\le b$ occurs, by selecting a matching of the desired cycle count and correcting the sign of the transporting permutation by an exchange within a matched pair. Put $x=1+3b_1(1)$. The cases $l=2,3$ give $x=\pm2^u,5x-4=\pm2^v$ with $u,v\ge0$. For $u\ge3$ the latter number has exact two-adic valuation two and absolute value greater than four. Testing $u=0,1,2$ leaves $x=1,4$, as asserted. Thus either $L=1$ for every even permutation or $L=2l-1$ for every such permutation.

### Further endpoint classification for Claim 6 (candidate for audit)

Identify the exterior as a map $W$ from the ordinary box's $2n$ ends to the mirrored box's $2n$ ends, with corresponding positions at the two boxes identified. At $A=1$ use the Hilbert space
$$
\operatorname{Inv}((\mathbb C^2)^{\otimes 2n})
\simeq \bigoplus_{j=0}^b \operatorname{End}(M_j),
$$
by bending, with inner product $\sum_j(2j+1)\operatorname{tr}(X_j^*Y_j)$. The exterior is, up to a fixed sign, a matching at this specialization. If $2s$ arcs run between the boxes, its rank is $\operatorname{Cat}_s$ and its nonzero singular values all equal $2^{n-s}$. Indeed the map inserts $n-s$ singlets on one side, permutes the through endpoints and contracts the same number of singlets on the other side. Each singlet has norm $\sqrt 2$. No closed exterior components occur since the output is a knot.

For all unitary tuples $X_j$ of determinant one, the raw bracket is the quadratic form of $W$ up to sign, since the linear reflection of the inverse is the conjugate open tensor under the bending identification. This can be checked first on diagrams, where horizontal reflection is the adjoint in the real tensor model. Claim 6 gives the identity for these tuples by taking $y=1$. It extends to **all** unitary tuples. Indeed independent central roots of unity in the nonscalar sectors separate each off-diagonal block in the quadratic form, since the dimensions there are at least five. The scalar sector is fixed at one. The right side has no such characters, so every off-diagonal block vanishes by linear spanning of the special unitary matrices in each matrix space (diagonal phases and determinant-corrected permutation matrices suffice). Each diagonal term is unchanged by arbitrary scalar phases.

Consequently $W$ is block diagonal, and up to a common sign it has the form
$$
W_j(X)=A_jX+XB_j+
\mathbf1_{j=0}\,2^{n-1}b_1(1)\,P_p X P_q ,
$$
where $P_p,P_q$ are rank-one orthogonal projections onto the two cap lines in $M_0$. Indeed the last term has quadratic form $2^{n-1}b_1(1)|f|^2$, with $2^{n-1}=2/\kappa(1)$ because normalization divides the raw bracket by a circle. After subtracting it the quadratic form is constant in each independent unitary matrix. For a linear map $T$ on one matrix space this means $\operatorname{tr}(X^{-1}T(X))$ is constant on all invertible matrices by Zariski density of unitaries (their real Lie algebra complexifies to all matrices). Clearing determinants and taking rank-one-deficient matrices gives $u^tT(X)v=0$ whenever $u^tX=0,Xv=0$, first at corank one and then by density for fixed nonzero $u,v$. Thus $T(ab^t)$ belongs to the sum of the row and column spaces $a\otimes M_j^*+M_j\otimes b^t$. Applying this to $E_{ij}$ and then to $E_{ij}+E_{ik}$ shows that the coefficients outside row $i$ in column $j$ depend only on $i$. The transposed argument controls the other entries. Subtracting left and right multiplication leaves $T(E_{ij})=c_{ij}E_{ij}$. Testing $(e_i+e_k)(e_j+e_\ell)^t$ gives $c_{ij}+c_{k\ell}=c_{i\ell}+c_{kj}$, so the remainder is also of the asserted form.

If $b_1(1)=1$, test the vacuum quadratic form on the four unit tensors from a normalized $p$, an arbitrary perpendicular unit $p'$, a normalized $q$ and an arbitrary perpendicular unit $q'$. The alternating difference is $2^{n-1}$ since the single-factor terms cancel. Hence $2^{n-s}\ge2^{n-3}$. Equality would require every such product test vector to attain the operator norm in its quadratic form, making all those vectors nonzero eigenvectors. They span the vacuum block of dimension $d_0^2>5=\operatorname{Cat}_3$. Thus $s\le2$ and the rank is at most two. A nonzero map $X\mapsto AX+XB$ on $D$-square matrices has rank at least $D$. For nonscalar $A$, choose $u$ with $Au,u$ independent and use $X=uv^t$ for arbitrary $v$. For scalar $A$ this is just right multiplication. Thus the single-factor terms on the vacuum block vanish, since their rank is at most three and $d_0\ge5$. Its rank-one term has norm $2^{n-1}$, forcing $s=1$. The image and adjoint image give exactly the prescribed cap matchings, with the pair of through endpoints on each side counted as one additional pair. Distinct matchings give distinct tensor lines as above. This is the endpoint matching of a connected sum using one cap from each side.

If $b_1(1)=0$, one whole row of endpoints is joined across the boxes by the identity matching. To see this, a same-box arc joining top to bottom would close a separate component on some even permutation, contradicting $L=1$. Suppose a same-box arc joins two top endpoints. On that side $W$ factors through the projection to their singlet. In the matrix splitting this projection acts on the top factor alone, and in every sector it has nonzero kernel. Otherwise all pairs would be singlets by permutation symmetry, impossible on three or more tensor factors. The formula $A_jX+XB_j$ now forces $B_j$ scalar by restricting to the kernel on the input side, or taking adjoints on the output side. Hence each block acts on the top factor alone. No bottom cap can then occur, since the same reasoning on the other factor would force every block to vanish. In particular $W$ intertwines simultaneous permutation of the bottom rows. Delete the top singlets on the two sides, using their normalized isometric insertions. The remaining permutation on the through endpoints intertwines those same bottom permutations on the invariant space. There are at least $n\ge6$ through endpoints. Permutations act faithfully even projectively there, since a projectively trivial permutation fixes all perfect matchings and each pair is the intersection of the matchings containing it. Therefore the through permutation commutes with all bottom permutations under the identification of the two bottom rows, forcing it to identify that row pointwise. A bottom cap gives the same result with the roles reversed.

Finally, if there are no same-box arcs, $W$ is a permutation. It preserves the top-bottom partition up to exchange. Indeed a within-row transposition preserves every sector, and so does its conjugate by $W$. A mixed transposition does not preserve the vacuum sector, as swapping endpoints from two distinct row singlets produces two mixed singlets, with the reduced state on each row no longer supported on spin zero. Hence $W$ preserves the partition or exchanges its rows. On the vacuum block it is a product of two invertible factors, possibly followed by exchange. Exchange violates the row-column condition on $T(ab^t)$ above for generic $a,b$. Without exchange, the same condition forces one factor scalar, since otherwise one can choose each vector independent of its image. Faithfulness up to scalars for the $n$ endpoints on that row shows its permutation is the identity. This completes the endpoint classification. These are constraints on connectivity, with no isotopy conclusion.
