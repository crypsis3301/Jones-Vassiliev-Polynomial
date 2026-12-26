# Six-ended cuts and crossing descent

## Independent proposal before reading Note 11

Take a minimum-crossing diagram of a hypothetical nontrivial knot with ordinary Jones polynomial one. Cut out an overpass of length two, which exists by nonalternation. Its exterior is a genuine tangle with six ends and the evaluation against the two-crossing matching is a Laurent unit. A strict local decrease must use one of the five crossingless matchings or one of the twelve signed one-crossing matchings. The first test is whether a genuine exterior with a unit at this two-crossing matching necessarily gives determinant one somewhere on that list. In addition to embeddedness, test diagrammatic primeness and a shortest overpass in the complementary faces. Search for counterexamples to this inference among closed braid diagrams of unknots made complicated by conjugation and braid relations. This would attack the local inference only. A globally minimal nontrivial unit would still have many additional constraints.

## Result after comparison and further work

The question in [the assignment](target.md) concerns every classical knot with normalized ordinary Jones polynomial one. The minimum in a proposed contradiction runs over nontrivial units, without a primality assumption. I found no strict descent or global exclusion. The following local obstruction uses the full polynomial for arbitrary replacements of a long block. For two adjacent crossings the determinant alone already gives an obstruction.

**Proposition 1.** For each integer $m\ge 3$ there is an actual diagram of the unknot with $72m+181$ crossings containing the marked three-strand block
$$
W=(\sigma_1\sigma_2)^m.
$$
Simultaneously for every six-ended tangle replacing $W$ with fewer than $2m$ crossings, the result either has more than one component or has Jones polynomial different from one. The projection of the input is prime and has no one-move Reidemeister I or II decrease. Each consecutive pair of crossings in the word after omitting its first two and last two letters forms a maximal overpass or underpass realizing the shortest possible path between its ends through the residual projection. In particular, arbitrarily many overlapping two-crossing cuts can all fail to have a single cheaper unit replacement. The same holds for any simultaneous replacements inside the marked rectangle with strictly smaller total cost there.

The marked diagram is not globally minimal. A smaller diagram exists by the explicit braid identity below. This tests the inference from the exact unit equation, common exterior and specified geometric checks, without asserting that those checks provide all the information of minimality.

**Proposition 2.** Let $W$ be any braid on $r\ge 2$ strands. Let $\mathcal L$ be any finite family of tangle diagrams on the same $2r$ boundary points. There exists one exterior making $W$ the unknot and for which the following equivalence holds for every $L\in\mathcal L$. The replacement gives a knot of Jones polynomial one if and only if

1. $L$ consists of through arcs inducing exactly the permutation of $W$, with no extra circles, and
2. in the Temperley–Lieb algebra the two oriented bracket tensors coincide after writhe normalization, orienting every through arc from top to bottom.

One may take all diagrams through any fixed crossing budget, since closed components cannot participate in a knot filling and diagrams of bounded crossing count without closed components have finitely many planar types. The exterior uses an additional strand. For $r=3$ the marked cut itself has just six ends. This is an existence result for a chosen exterior. It puts no lower bound on the number of distinct successful fillings for a prescribed exterior.

### Linear algebra for the proof

Write $TL_n$ in the planar pairing basis, loop $-A^2-A^{-2}$, braid generator $A I+A^{-1} e_i$. At $A=1$ use $V=\mathbb C^2$ and let $P_g$ permute the factors of $V^{\otimes n}$ for $g\in S_n$. The generator $e_i$ acts by $P_{(i,i+1)}-I$. The cap is the negative transpose of the cup $v_+\otimes v_- -v_-\otimes v_+$, so both straightening identities hold and the loop is $-2$. This action is faithful. Bend all inputs to outputs by cups, an invertible operation. The resulting tensor for a planar matching has lexicographically largest word, with $+>-$, given by $+$ at left endpoints and $-$ at right endpoints. That word identifies a noncrossing matching by the stack rule. Thus the tensors are independent. The algebra is spanned by permutation matrices since the $e_i$ generate it. The normalized closure functional at $A=1$ is $(-1)^{n-1}\operatorname{Tr}/2$, by closing each strand with a cap and cup and dividing by the loop. In particular $\operatorname{Tr}(P_g)=2^{\#\text{cycles}(g)}$.

Fix an $n$-cycle $c$. Let $S$ be the complex span of all
$$
U P_c U^{-1},\qquad U=\prod_\ell \exp(i\theta_\ell P_{s_\ell}),
$$
where the $s_\ell$ are adjacent transpositions and the angles are real. Angles $\pi/2$ realize permutations up to scalar, so arbitrary transpositions work too. Conjugation preserves $S$. Differentiating shows that $[P_s,S]\subseteq S$ for every transposition $s$.

Every permutation matrix differs from a central element by a member of $S$. Prove this by induction on its number of cycles, starting with the $n$-cycles. Suppose $s$ exchanges two points in different cycles of $g$. Then $sg$ has one fewer cycle, so
$$
P_g-P_{sgs}=[P_s,P_{sg}]\in S.
$$
These exchanges connect the whole conjugacy class. Indeed the transpositions across distinct cycles of the starting permutation generate the symmetric group, as their graph is connected. Build a conjugating permutation by right multiplication by these generators. At each stage the conjugated generator exchanges points in distinct current cycles. Averaging over the class completes the induction.

**Separation with an extra strand.** Suppose $n=r+1$ and $B=B_0\otimes I_V$ with $B_0\in TL_r(1)$, and $\operatorname{Tr}(BS)=0$. Then $F(g)=\operatorname{Tr}(BP_g)$ is constant on conjugacy classes. Removing the extra label from a cycle of length at least two leaves $F$ equal to the trace for $B_0$ against the resulting permutation. Removing it as a singleton introduces an additional factor two. This is the ordinary partial trace of a permutation operator. Consequently $F$ is unchanged on moving one unit of length from any cycle of size at least two to any other cycle. Assign the extra label to that cycle, remove it and reinsert it in the other. These transfers connect all cycle types with a given number of cycles. For each number of cycles at least two, choose a type with a singleton and assign the extra label there. Inserting it in another cycle instead shows that the value is twice the value with one fewer cycle. The initial value on $n$-cycles is zero. Thus $F$ vanishes everywhere. Trace pairing is nondegenerate on the span of permutations, which is closed under adjoint, so $B=0$.

### Realizing the separating functionals by actual braids

Take $n=r+1$, $H=\sigma_1\cdots\sigma_{n-1}$, $c$ its permutation. Extend $W$ and each competitor $L$ by one unused strand. The proposed exterior is
$$
T=W^{-1}\gamma H\gamma^{-1},
$$
with ordinary braid closure at the outside. The closure with $W$ is the unknot by conjugation and successive destabilizations. Choose $\gamma$ as a product of positive powers $\sigma_j^{2b}$ with $b$ a positive integer, so that its permutation is trivial.

For $A=e^{i\epsilon}$ tending to $1$ with $\epsilon>0$ and $4b\epsilon\to\theta$, each power converges up to a unit complex scalar to $\exp(i\theta P_{(j,j+1)})$. In fact the two idempotents are $I-e_j/\delta$ and $e_j/\delta$, with $\delta=-A^2-A^{-2}$, converging to the symmetric and antisymmetric projections. The eigenvalues of the positive generator are $A$ and $-A^{-3}$. Their even powers are $e^{-2ib\epsilon}e^{\pm 4ib\epsilon}$. One can first add multiples of $2\pi$ to make each desired angle positive, then round $b$ to a positive integer. The convergence holds coefficientwise in the fixed planar bases. Products and closure near $A=1$ are continuous there. Thus $\gamma H\gamma^{-1}$ can converge to any of the generators $U P_c U^{-1}$ of $S$.

First treat $L$ whose boundary matching differs from $W$, omitting closed components, which would already disqualify the replacement. Put $D=LW^{-1}$ including the extra strand and use the framed bracket. At $A=1$ the matching of $D$ determines this bracket up to sign. Indeed crossing switches then have identical values, so choose a descending representative and straighten the arcs, allowing framing factors. To see the straightening, order and orient the arcs and put earlier visits over later ones. Use disjoint height intervals for the arcs with height strictly decreasing off endpoint collars. A homotopy of each projected path to a chosen path with the same ends lifts to an isotopy by the height parameter, keeping the collars apart at the boundary.

There is an $n$-cycle whose closure of $D$ has at least two components, except possibly if $D$ pairs $i,j$ at both top and bottom and joins every other point straight through. A nonidentity through edge can be closed by prescribing a single arrow of an $n$-cycle. If a top pair and a bottom pair are different as sets, prescribe two arrows joining these pairs, avoiding a cycle. For disjoint pairs this gives two disjoint directed edges, and for one common label use a directed path of length two. Either prescription extends to a full cycle. The closed pair leaves other boundary points since $n\ge3$. If neither argument applies, the exceptional matching is the only one besides the identity. A closure with at least two components has absolute bracket at $1$ at least two. Every such cycle is a conjugate available among the indicated $U$.

For the exceptional matching, the operator is up to sign $P_{(ij)}-I$. Take $k$ distinct from $i,j$, $s=(jk)$ and conjugate $P_c$ by $\exp(i\theta P_s)$. Pairing with this exceptional operator by ordinary trace gives, up to sign,
$$
2+i\sin\theta\cos\theta\left[
\operatorname{Tr}(P_{(ij)}P_sP_c)-\operatorname{Tr}(P_sP_{(ij)}P_c)
\right].
$$
The bracketed difference is $\pm6$. The two orders multiply the full cycle by opposite three-cycles on the same triple. Cutting the full cycle at those points, one reconnection creates three cycles and the other leaves one. The normalized magnitude is therefore greater than one at $\theta=\pi/4$. This argument uses no choice of writhe for the changed closure.

Next suppose $D$ has the identity matching. Use the writhe-normalized tangle tensor $J(D)=(-A^3)^{-w(D)}\langle D\rangle$. Its value at $1$ is $I$ by switching to a trivial pure tangle. Suppose $J(D)-I\ne0$ and take its first nonzero coefficient in powers of $A-1$, of degree $a$. This is $B=B_0\otimes I_V\ne0$ after specialization. The difference of the two normalized closed polynomials, divided by $(A-1)^a$, tends along the indicated sequence to
$$
(-1)^{n-1}\,\frac{(-1)^{n-1}}2\operatorname{Tr}(B U P_c U^{-1}).
$$
Here the first sign comes from the writhe $n-1$ of the conjugate of $H$. The extra strand separation proves that this limit is nonzero for some $U$. If $J(D)=I$ the two closures agree for every $\gamma$ and the permutation ensures that both are knots. Invertibility of the braid tensor makes $J(D)=I$ equivalent to $J(L)=J(W)$.

Finally concatenate the finite lists of adjacent generators required by all these witnesses, setting other angles to zero to recover any individual witness. For wrong matchings use the squared limiting magnitude minus one and for the others the squared magnitude of the displayed limiting difference. Each is a nonzero trigonometric polynomial in a common list of angles. Their product is nonzero as a polynomial and hence somewhere nonzero on the real torus. Fix those angles. For sufficiently small common $\epsilon$ all the conclusions persist after rounding, since the list is finite. In the first case a unit knot would have absolute framed bracket one at every such $A$. In the second case its normalized difference would be zero. This proves Proposition 2 with one actual exterior, even allowing any fixed extra positive even powers at the beginning and end of $\gamma$, which tend to the identity.

### A linear bound and a concrete choice of exterior

One can choose the exterior with cost linear in the crossing budget for fixed strand count. Choose a finite list of adjacent indices $j_1,\ldots,j_k$ allowing phases that span the whole space $S$ and witness all wrong matchings. This uses finite dimension, finitely many matchings and concatenation with zero angles. The list is independent of the crossing budget. More generally it suffices to separate every $B_0$ and all wrong matchings as above. With this choice set
$$
\gamma=\prod_{\ell=1}^k\sigma_{j_\ell}^{2b_\ell},\qquad b_\ell=b\,3^{\ell-1}.
$$
In the conjugation replace a power by $I+(x_\ell-1)e_{j_\ell}/\delta$ and its inverse by $I+(x_\ell^{-1}-1)e_{j_\ell}/\delta$. The omitted scalars cancel, and $x_\ell=A^{-8b_\ell}$ restores the original expression. At $A=1$ the variable on the unit circle realizes every desired phase up to scalar.

Let $N$ bound the total number of fixed crossings in $LW^{-1} \gamma H\gamma^{-1}$, excluding these $2k$ variable blocks. After multiplying the framed closed bracket by $\delta^{2k}$ its Laurent expansion involves each $x_\ell$ to powers $-1,0,1$ and $A$ to exponents of absolute value at most
$$
D=3N+2n+8k.
$$
Indeed the fixed crossing weights cost at most $N$ in exponent, and each of the $2k$ variable factors costs at most two after clearing its denominator. A state has at most $n+N+2k$ circles. For this last bound, glue the tangle, regard each factor at a variable position as a single crossing before resolving, and start with at most $n$ components since the original pieces have no closed components and the return is a braid. Each resolution increases the count by at most one.

Choose $8b>2D+8k$. By uniqueness of balanced ternary digits, the substitution $x_\ell=A^{-8b_\ell}$ sends distinct $x$-monomials to bands of $A$-exponents separated by gaps greater than $8k$. If the resulting knot is a unit, its cleared framed bracket is a signed monomial times $\delta^{2k}$, of span $8k$. Hence exactly one $x$-monomial was present. Its coefficient is a signed monomial in $A$ times $\delta^{2k}$. This would force normalized absolute value one at $A=1$ for all phase choices, excluding wrong matchings. For the identity matching at $A=1$ the framed value is independent of the phases and nonzero by cyclic trace. Thus the surviving $x$-monomial is constant. The writhe of the changed closure is $w(L)-w(W)+n-1$ for the matching case. After this fixed normalization the polynomial is therefore identically one for all $x$. Taking the leading coefficient at $A=1$ of the normalized difference, with phases fixed, gives the same trace test as before and forces $J(L)=J(W)$. This establishes the linear bound without a limit of varying diagrams.

For three active strands, the list $(3,2)$ suffices. Here are small exact calculations, reproduced by [loc12check.py](loc12check.py). Use permutations of tensor factors, compose rightmost first, and order the columns by the six permutations of the first three labels in lexicographic one-line order. Start at $P_{(1234)}$. For $s=(23)$ then $s=(34)$ replace a list of matrices $M$ by the concatenation of the three lists
$$
M,\qquad P_s M P_s,\qquad P_s M-MP_s.
$$
This spans the same space as allowing arbitrary phases, by expanding the exponential and using angles $0,\pi/2,\pi/4$. The rows of traces against the six columns are

    2  4  4  2   8   4
    2  4  4  8   2   4
    0  0 -6  0   0   6
    2  4  4  2   8   4
    2  4  4  2   8   4
    0 -6 -6  0 -12   0
    0 -6  0  0 -12  -6
    0  6  0  0   0  -6
    0  0  0 -6  -6 -12

These have rank five, the full dimension of $TL_3$. For wrong matchings, take the five nonidentity permutations and then $(P_s-I)P_t$ for $s=(12),(23),(13)$ in turn and $t=1,(123),(132)$ in each group. These represent all fourteen up to sign. The maximum of four times the squared absolute trace over the three stated angles in each position, using $\pi/4$ at most once, is respectively

    100 100 256 400 100   52 64 208   52 64 208   52 64 100.

These numbers follow from $\operatorname{Tr}(P_g)=2^{\#\text{cycles}(g)}$. At the nontrivial angle use half the sum of the first two matrices plus $i/2$ times the commutator. Each number exceeds sixteen, giving the required witness.

### Cost of a replacement

For any pure through tangle $D$ without circles put $k_{ij}$ equal to the signed sum of crossings of the two arcs with labels $i,j$. Then
$$
J'(D)(1)=2\sum_{i<j}k_{ij}(P_{(ij)}-2I).
$$
Indeed the oriented skein relation is
$$
A^4J(D_+)-A^{-4}J(D_-)=(A^{-2}-A^2)J(D_0).
$$
Differentiation at one gives the derivative difference $-8I-4J(D_0)(1)$. A mutual smoothing gives the transposition and a self smoothing gives the identity and a circle. By crossing changes and straightening, $J(D_0)(1)$ equals $-P_{(ij)}$ and $-2I$, respectively. The mutual switch from negative to positive changes $k_{ij}$ by two. Both sides vanish on the trivial pure tangle, reachable by crossing changes and isotopy, proving the formula.

The off-diagonal entries on the word basis with exactly one minus label recover the individual $2k_{ij}$. Thus $J(L)=J(W)$ with matching through arcs requires equality of each mutual signed sum, by using $D=LW^{-1}$. For any braid in which every given pair crosses only with a consistent sign, the sum of absolute values of the signed counts is exactly its length. Every competing diagram meeting the required equality costs at least that many crossings. In particular this holds for the positive braid of Proposition 1. This cost bound permits arbitrary self crossings, maxima and minima in the competitor.

### Geometry of the marked example

Use $n=4$, $H=\sigma_1\sigma_2\sigma_3$ and the central full twist $Z=H^4$. The latter identity can be seen by arranging the points on a circle, rotating by one step for $H$ and repeating four times. A complete rotation commutes by sliding the rotating levels through a braid. Put $d=m+1$. Then $Z^d=W C$ with $C=(\sigma_3 H^3)^m Z$ since $(\sigma_1\sigma_2)^{-1} Z=\sigma_3 H^3$ and $Z$ is central.

Take $k=2$, $N=(2m-1)+2m+3=4m+2$, $D=12m+30$ and $b=3m+10$, so $8b>2D+16$. Use $\gamma=\sigma_3^{2b}\sigma_2^{6b}$. Draw the closed four-braid
$$
W C\,\gamma\,H^{1-4d}\gamma^{-1}
$$
with negative powers written in inverse order. The exterior of $W$ represents exactly $W^{-1}\gamma H\gamma^{-1}$ by centrality. It therefore has all the simultaneous conclusions already proved. Its complete diagram costs $24d-3+16b=72m+181$ crossings.

For projection primeness draw the annular projection and follow the four circles of fixed radial rank, switching branches at each crossing to keep rank fixed. They partition the projection edges, and consecutive ranks meet at the corresponding generators. A circle meeting the projection twice away from vertices with vertices on both sides would split only one rank circle, since each split circle requires at least two intersections. A split extreme rank is impossible since its vertices are also on the neighboring rank. For an internal rank the two neighboring ranks must lie on different sides. Their contacts on the split rank would have to be in two contiguous cyclic groups. Two complete ascending rows give four alternating contacts, a contradiction.

Every rank circle contains more than two vertices, so there are no loops and no bigons formed by complementary portions of the same rank circle. Any bigon must therefore join occurrences of the same generator index $j$ consecutive along both rank circles. The directed intervals with no intervening contacts on the two circles have to agree. Otherwise the two intervals cover the annulus in angular coordinate and there is no third occurrence of $j$. An immediate second move needs opposite signs. Across the positive to negative transition a positive $2$ follows the last positive $1$ and the last positive $3$, while a negative $3$ precedes the first negative $2$. At the reverse transition a negative $2$ follows the last negative $1$ and a negative $3$ follows the last negative $2$. For $j=3$ the positive word starts with $1,2$ before any $3$. These checks exclude all immediate cancellations.

Inside $W$, the subword $1,2$ is an overpass from rank one to rank three, and $2,1$ is an underpass from rank three to rank one. Once two letters are omitted at each end of the marked word, each such pass has an encounter of the opposite kind on both extensions, so is maximal. Take endpoints in the gaps immediately before and after its two letters. In the remainder of the projection there is a directed path from the outgoing endpoint to the incoming one, following constant rank except at two switches. For the overpass use contacts $2,1$ in that order, available in the two reserved complete rows, and for the underpass use $1,2$. Remove that path too. In each angular slice exactly one rank of edge has been removed. Smooth the remaining projection respecting rank order. At a contact on the removed path simply keep the other available edge connection. This gives three disjoint nested circles each covering the angular coordinate once. The two marked endpoints have respectively zero and two circles on the lower-rank side. Thus two of these circles separate them. Any generic shortcut between them through the residual projection must cross at least twice. The smoothing neighborhoods can be taken small enough to avoid that shortcut since it misses the vertices. The original pass realizes this bound.

This completes the local construction. For $m\ge3$ the chosen block contains a chain of $2m-5$ indicated overlapping disks. A disk replacement saving a crossing saves one in the marked block itself. The same reasoning applies to any number of simultaneous changes within the block if their final diagram there has cost less than $2m$.

### The determinant test at every adjacent pair

For the diagram just constructed there is also an exact lower bound
$$
|\langle\text{changed closure}\rangle_{A=\exp(i\pi/4)}|\ \ge\ 36b^2-6b
$$
for every cheaper three-arc replacement without additional circles at **any** consecutive pair of letters in $W$. The closure bracket uses the usual first-circle normalization. For knot outputs its magnitude is the determinant. Here one can take any integer $b\ge2$ in the construction if only this two-crossing conclusion is wanted.

Write $P_j$ for the prefix of length $j$ in the infinite alternating sequence of indices $1,2,1,2,\dots$ with positive generators. A replacement $F$ at positions $j+1,j+2$ gives the closure of
$$
P_{j+2}^{-1}\,\gamma H\gamma^{-1} P_j F
$$
after cancellations and cyclic rotation. Increasing $j$ by three has the effect of conjugating the part before $F$ by $\Delta=\sigma_1\sigma_2\sigma_1$, since $P_{a+3}=P_a\Delta$ for either parity by the braid relation. Conjugation by $\Delta$ swaps the two generators and also swaps the turnbacks, so it permutes the list of cheaper fillings. Only $j=0,1,2$ need be tested.

At this specialization the loop vanishes. Ignore phases and represent $\sigma_i^{h}$ by $I+h X_i$ with $X_i=-\mathrm{i} e_i$, because $X_i^2=0$ and $A^{-2}=-\mathrm{i}$. The five zero-crossing tests are $I,X_i,X_iX_\ell$ for $i,\ell$ distinct in $\{1,2\}$. The twelve one-crossing tests are
$$
I\pm X_i,\quad (I\pm X_i)X_\ell,\quad X_i(I\pm X_\ell).
$$
To see completeness, a non-self crossing requires two interlaced arcs whose four endpoints alternate. The remaining arc must join adjacent points of the six in cyclic order, giving six choices with two signs each. The six displayed underlying matchings are distinct. A self crossing with no other crossing is a curl on a crossingless matching.

The coefficients of each tested bracket in $1,\sqrt{-1}$ are integer polynomials in $b$ of degree at most four since the conjugator and its inverse have only four powers altogether. [loc12det.py](loc12det.py) computes them at $2,\dots,6$ by multiplying right turnbacks and retaining only one-circle states. At every test one coordinate vanishes on all five inputs, hence identically. Choose the sign of the other coordinate to make it positive at two. The componentwise minima of its five successive forward differences starting with order zero at two, over the seventeen tests, are

| $j$ | order 0 | order 1 | order 2 | order 3 | order 4 |
|---|---:|---:|---:|---:|---:|
| 0 | 132 | 174 | 72 | 0 | 0 |
| 1 | 133 | 174 | 72 | 0 | 0 |
| 2 | 132 | 174 | 72 | 0 | 0 |

The Newton expansion with nonnegative weights $\binom{b-2}{a}$ gives $132+174(b-2)+72\binom{b-2}{2}=36b^2-6b$, as claimed. This part of the proof is a finite exact calculation with the degree bound supplying all larger parameters.

### The same obstruction on diagrams of every knot

**Corollary.** Fix any oriented knot $K$. For every $m\ge3$ there is a diagram of $K$ of cost $O_K(m)$ with the prime projection, absence of immediate cancellations, marked block and shortest passes of Proposition 1. No replacement of the block with fewer than $2m$ crossings produces a knot with Jones polynomial $V_K$. In particular if a nontrivial unit exists, every such unit has these diagrams. For a unit the adjacent-pair determinant bound also carries over.

Choose a braid $\beta$ on $s$ strands with closure $K$, by Alexander's theorem as used in the [frozen archive](../../Detection/06-log-average/JVP_log_average.tex#L119). Use $n=s+3$ strands. Keep $W,\gamma,H$ supported on the first four strands as before. Write $\widetilde\beta$ for $\beta$ on strands $4,\ldots,n$. Change the return from $\gamma H\gamma^{-1}$ to $\gamma H\widetilde\beta\gamma^{-1}$. Closing the last $s-1$ strands of $\widetilde\beta$ leaves a one-strand tangle representing $K$ cut open. No other crossings use those extra strands, so this partial closure can be done first, including after an arbitrary replacement of $W$. The result ties $K$ in one strand of the old closure. The old input was the unknot, so the new input is $K$. Knot outputs are exactly the previous knot outputs with $K$ summed in, allowing reversal of the tied factor if that strand reverses. Thus their Jones polynomials are $V_K$ times the old ones. Reversal has no effect on the single-knot Jones polynomial. Since $V_K(1)=1$, cancellation in the Laurent ring proves the obstruction. For link outputs as well, tying in a unit preserves the absolute determinant since the one-strand bracket is a scalar and its magnitude at $t=-1$ is one.

For the geometry take $Z_n=(\sigma_1\cdots\sigma_{n-1})^n$ and $d=\max(m+1,5+|\beta|)$, with $|\beta|$ the chosen word length. Factor $Z_n^d=W C_n$ positively, taking $C_n=((\sigma_1\sigma_2)^{-1} Z_n)^m Z_n^{d-m}$ and cancelling each indicated prefix. It ends with a full positive twist. Write $Z_n^{-d}H\widetilde\beta$ as a negative word starting and ending with a spare negative full twist. Indeed each positive generator in $H\widetilde\beta$ can absorb one central negative full twist, since a positive expression for $Z_n$ can start with any given generator by cyclic rotation. Use the spare negative twists in the form $(\sigma_1^{-1}\cdots\sigma_{n-1}^{-1})^n$, obtained from the inverse standard full twist by reversing the ranks. Draw
$$
W C_n\ \gamma\ (Z_n^{-d}H\widetilde\beta)\ \gamma^{-1}
$$
using these words. Centrality identifies this exterior with the one just proved to work. Its diagram costs $2n(n-1)d-3-w(\beta)+16b$ by counting the positive and negative letters.

All rank circles have more than two vertices, and the reserved positive rows work for primeness and the path argument with $n-1$ residual circles. At the transition to the negative word every $j\ge2$ has an earlier negative $j-1$, and a positive $2$ follows the last positive $1$. At the transition to the positive word every $j\ge2$ has an earlier positive $j-1$, and a negative $2$ follows the last negative $1$. These rule out the two immediate cancellation types as before. This establishes the geometric assertions for the new diagram.

### Additive cost from a minimum diagram

The dependence on $K$ can be removed from the cost of the insertion if the original projection is retained elsewhere. For every nontrivial knot $K$ and $m\ge3$ there is a diagram with at most
$$
c(K)+88m+277
$$
crossings and the same protected block, adjacent-pair conclusion for units, shortest passes and absence of immediate cancellations. If a minimum diagram used as input has prime projection, the output also has prime projection. In particular this applies to prime knots. A decomposing projection circle in a minimum diagram of a prime knot would cut off an unknot summand containing crossings, removable by replacing it with a simple arc.

Take a crossing of a minimum diagram and replace its disk with a partially closed five-braid. Close the first three ranks by the usual annular arcs on the inner side and leave ranks four and five open. Identify those four ends with the crossing ends. Choose $\varepsilon=\pm1$ so that the lone braid $\sigma_4^\varepsilon$ would give the prescribed over-under data. Set $d=m+3$, take $Z_5,C_5$ with this $d$ as above, and insert
$$
W C_5\ \gamma\ [Z_5^{-4}H]\ \gamma^{-1}
   [Z_5^{\,4-d}\sigma_4^\varepsilon].
$$
Both brackets are drawn as negative words. The first can start with a spare negative full twist with ascending indices, by absorbing three twists in $H$. The second can end with a spare negative full twist since $d-4\ge2$. For this last twist take five repetitions of negative letters with index order $1,2,4,3$. This is obtained by cyclic rotation of the ascending negative full twist and commuting $4$ through $1,2$.

Centrality reduces the inserted braid to $\gamma H\gamma^{-1}\sigma_4^\varepsilon$. After a replacement $L$ in the marked block, the corresponding expression has the extra initial factor $LW^{-1}$. Closing the first three ranks turns the part before $\sigma_4^\varepsilon$ into exactly the old test closure cut on its fourth strand, with rank five untouched. In the unchanged case that arc is boundary parallel because its ordinary closure is the unknot. Indeed the sphere of a one-strand cut meets a spanning disk in an arc after removing circles by innermost disk surgery, giving a boundary-parallelism disk. More generally the changed knot, when connected, is the sum of $K$ with the old changed closure, up to orientation of that factor. This proves the required Jones and determinant assertions. The insertion has $40d+16b-3-\varepsilon$ crossings by word lengths, and replaces one crossing, giving the stated bound.

For the geometric checks the two ends at the top touch distinct crossings, first $3$ and first $4$, because $C_5$ begins with $3,4$. The two ends at the bottom touch last $3$ and last $4$, distinct by the chosen final order. These four crossing vertices are all different. No loop or bigon can be added across the boundary. In the interior the same rank-circle argument applies, completing the outside ranks by a temporary extra crossing at the opening if needed. At the sign change the initial ascending negative row protects every $j\ge2$ via an earlier $j-1$, and a positive $2$ follows the last positive $1$. At the closure seam the final negative $1$ has a later negative $2$, and every $j\ge2$ meets a preceding positive $j-1$ in the positive portion. There is no immediate cancellation. The shortest-pass proof requires one additional detail since the two outer ranks are open. The removed return path can use only ranks one to three. The two separating smoothed circles come entirely from those ranks, which are closed on the inner side. Crossings with rank four simply continue rank three in the rank smoothing. Hence these two circles survive in the inserted disk and separate the marked endpoints even for shortcuts through the old diagram.

For primeness add the temporary crossing on ranks four and five, so the auxiliary projection is a closed five-braid. Its projection is prime by the two reserved complete rows. A connected four-regular spherical projection has no two-edge cut precisely when there is no separating circle meeting it twice with vertices on both sides. Indeed a cut of size two has connected sides by evenness of all cuts, and the relevant boundary of a regular neighborhood of one side gives the circle. Joining two such projections after deleting one vertex of each preserves this property. If a putative partition splits the surviving vertices on both sides of the join, each side contributes at least two internal cut edges. To see this, at most two of its four dangling ends lie in the smaller group by number of incident ends. That group originally had at least four edges leaving it. If just one side splits, contract the unsplit side to recover the original cut lower bound on the split side. If neither splits, all four joining edges are cut. Thus the new projection is prime whenever the input projection is prime.

In particular the diagram of a nontrivial unit minimizing crossing number among all such units has prime projection, regardless of whether the knot is prime. Otherwise a two-point splitting with crossings on both sides gives two unit factors, at least one nontrivial, both of smaller diagram cost. Here a Laurent unit factor is a signed monomial, hence the polynomial one by the value and first derivative at one. The additive construction therefore applies to this hypothetical input with the prime projection conclusion.

The additive statement still leaves deliberate crossing excess. For any fixed number of overlapping cuts it costs a bounded additive amount independent of the knot, but this does not give the zero excess needed at a minimum diagram. Conditionally on a nontrivial unit $K$, the connected powers $K^{\#a}$ are distinct by prime decomposition, and their minimum crossing numbers $c_a$ tend to infinity by finiteness through every crossing bound. Using $m=\lfloor\sqrt{c_a}\rfloor$ for large $a$ shows that a relative crossing excess tending to zero permits an unbounded protected chain even on nontrivial units. This sequence makes no projection primeness assertion.

### Relation to the target and checks

[Note 11](../jones-moment-11/README.md) suggests retaining the exterior across overlapping cuts. Here the exterior is fixed for the whole family of competitors and the initial polynomial equality holds exactly. [Note 09](../jones-moment-09/explore.md) treats six-end matrix restrictions and braid returns in a different direction. The present result gives a local obstruction on genuine diagrams even after imposing prime projection, maximal shortest passes and no direct cancellations. The corollary applies even on a nontrivial unit of minimum crossing number, conditionally on its existence, **when drawn nonminimally**. A global argument could use a different cut, a decrease outside the block, or a consequence of diagrammatic crossing minimality absent from this construction. No theorem here supplies such an argument or rules it out. There is no claimed exclusion relative to the comparison class, no smaller nontrivial unit and no finiteness conclusion.
