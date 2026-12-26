# Experiment 12 | compatibility across cuts

Fixed baseline 9886e08473f894aaa4a4941c458e15037a510631 with Notes 08–11. The goal is to contradict a minimum crossing nontrivial classical knot with normalized Jones polynomial one. The desired output must be a single nontrivial unit of smaller crossing number.

## Independent route before consulting Notes 10 and 11

Use all smoothing cuts in a single signed plane Tait graph. At determinant one its reduced signed Laplacian is unimodular. Consequently every diagonal of the spanning tree projection is integral and the covariance of each pair of cuts is a signed square. Test if the exact Jones equations, expanded at determinant, force an edge with one zero minor, then whether this edge admits a smaller unit. A stronger goal is to force a global vanishing sum of nonnegative terms p(e)(p(e)-1), where p(e) is the signed proportion of spanning trees using e. The first issue to test is that the Jones derivatives also count forests and unicyclic subgraphs without weights for their cut or cycle lengths. The second is that determinant one can be far weaker than Jones unity even for real diagrams.

## Result after comparison

Note 08 [fresh](../jones-moment-08/fresh.md) already proposed a signed projection and its nonnegative diagonal sum. Note 10 [composition](../jones-moment-10/README.md) concerns fixed reconnections on varying cuts. Note 11 [approximation](../jones-moment-11/README.md) controls a fixed pair of complementary tangles. The following simultaneous obstruction concerns **all crossing sites on a single diagram**, with the entire outside retained. It works by changing the presentation of a fixed knot. It gives no exclusion of a knot type under the comparison in the target.

**Theorem.** Fix any classical knot $K$. There exist diagrams of $K$ with prime reduced projections and unbounded numbers $n$ of crossings having the following two properties.

1. For **every crossing**, both planar smoothings and the crossing change have determinant at least $c_K\lambda^{n/20}$, where $c_K>0$ is independent of the diagram in the sequence and $\lambda=(3+\sqrt5)/2$. Determinant of a link here means the absolute bracket at $a=\exp(\pi i/4)$.
2. At **any crossing**, substitute any ordinary two-string tangle displayed with $m\le n/30$ crossings in place of that crossing. If this gives a knot with Jones polynomial one, then $V_K=1$ and the bracket of the inserted tangle equals that of the original crossing times the framing correction $(-A^3)^{w'-w}$, with $w,w'$ the diagram writhes. In particular **no smoothing at a single site works**. Any successful substitution on these diagrams would preserve normalized Jones polynomials on arbitrary compatible exteriors.

Statements hold after discarding finitely many initial diagrams. In the last sentence, the pairing at the site is unchanged, so orientations along the exterior can be kept. For a two-component exterior with a different relative orientation of the two strands, equality of raw brackets up to the stated monomial is automatic. The normalized conclusion is asserted for exteriors inducing the same orientations at the site.

This includes $K=U$. It applies also to any hypothetical nontrivial unit without assuming a special knot family or an additional filling. It therefore obstructs selecting some crossing to smooth on an **arbitrary** presentation on the basis of Jones unity and nontriviality, even with all overlapping bracket data. The diagrams here can be simplified substantially. A procedure using crossing minimality or choosing its own presentation avoids this obstruction.

### 1. A determinant calculation with a common exterior

Present $K$ as the closure of a braid on an odd number $b$ of strands, by the braid presentation theorem and one stabilization if necessary. For now let the number of strands be any odd integer $N$. In dimension $d=N-1$ let $S$ have superdiagonal 1 and subdiagonal $-1$, all other entries zero. Write $e_i$ for coordinate columns and set
\[
 R_i=I+e_i e_i^t S,\qquad R(w)=\prod R_i^{\epsilon_i},\qquad D(w)=\det(I-R(w)).
\]
Here the product uses the successive letters $\sigma_i^{\epsilon_i}$ of the word, with repetitions of indices allowed. These maps preserve $S$, satisfy the braid relations and have $R_i^{-1}=I-e_i e_i^tS$.

For clarity we prove the exact formula at the needed root. Take the convention $\langle\sigma_i^{\epsilon}\rangle=A^{\epsilon}I+ A^{-\epsilon}E_i$ in two strands, where $E_i$ is the cup-cap, $I$ the through smoothing, and the circle factor is $-A^2-A^{-2}$. Normalize a diagram of writhe $w_0$ by $(-A^3)^{-w_0}$. At $a=\exp(\pi i/4)$, for any braid word $w$ of exponent sum $s$,
\[
 a^{-s}\langle\widehat w\rangle(a)=(-i)^{N-1}D(w). \tag{1}
\]
Both functions obey the relation that the two crossing signs add to twice the deletion. This follows from the bracket expansion on the left and affine dependence of determinant on a rank-one change on the right.

To check the base values, Fox color transport on $N$ coordinates uses the adjacent block $\left(\begin{smallmatrix}0&1\\-1&2\end{smallmatrix}\right)$ or its inverse. One may read braids as maps composed right to left. The alternating coordinate sum is preserved. Its kernel has basis $f_j+f_{j+1}$ for the standard coordinate columns $f_j$, and the displayed block restricts in this basis to $R_i$. The opposite overpass convention mirrors all crossings and leaves the unlink test unchanged. The constant vectors give a complementary line as $N$ is odd. Thus a nonconstant Fox coloring over a prime field is equivalent to $D=0$ in that field. The rule for the underpass is $x\mapsto 2y-x$ with overpass color $y$. It extends uniquely across Reidemeister moves by idempotence, involutivity and right self-distributivity. For an unlink this gives $|D|=1$ for one component and $D=0$ for several, by testing every prime. For any link with more than one component, $D$ is even by testing modulo two.

For a knot braid, $D\equiv(-i)^{s-(N-1)}\pmod4$. Indeed switching a crossing flips this congruence on both sides, since deletion splits the permutation cycle into two, giving even $D$ there. Conjugation preserves both quantities. All such braids are related to $\sigma_1\cdots\sigma_{N-1}$ by these operations and braid equivalences. Their permutations are conjugate, and imposing $\sigma_i^2=1$ gives the symmetric group, with each square insertable by inserting an inverse pair and switching. The reference product sends $e_i\mapsto-e_{i+1}$ for $i<d$, $e_d\mapsto\sum e_i$, giving $D=1$ in even dimension, also true for $d=0$.

A descending assignment in any chosen component order and traversal gives an unlink, by separating heights of successive components and making each traversal descend away from its basepoint. On the knot unlink the left side of (1) is $(-i)^s$, giving the required sign by the congruence. On multiple-component unlinks both sides vanish. Switching successively from descending signs to the given word now proves (1) by induction on word length using deletion.

Let the full word be $H^{-1}W H$ in the braid group, $M=R(W)$, with knot closure. Its determinant is nonzero as it is odd. For the letter $\sigma_i^\epsilon$ immediately after prefix $P$ of the displayed word, put
\[
 v=R(HP)e_i,\qquad q(v)=v^t S(M-I)^{-1}v.
\]
Deleting the letter changes the matrix, after conjugation, to $(I-\epsilon v v^t S)M$. Rank-one determinant expansion gives signed determinant $D(W)(1-\epsilon q(v))$, since $v^tSv=0$. A switch gives $D(W)(1-2\epsilon q(v))$. By (1) and the two-strand bracket, the determinant of the cup-cap smoothing is the absolute difference between the signed determinants of the original and the deletion, namely $|D(W)q(v)|$. In particular all sites use the **same** quadratic form, with labels transported by actual prefixes.

### 2. A definite block for every input

Add six strands on the left. Shift the old braid by six to get $\beta$, whose indices are at least seven. Put
\[
 \delta=\sigma_1\cdots\sigma_6,\quad W=\delta\beta,\quad M=R(W).
\]
This is six successive positive stabilizations on the left, so closure gives $K$. Split the coordinates into $x$ on the first six and $y$ in the old space. Then
\[
 q(x,y)=Q(x)-x_6 y_1 + q_{\rm old}(y),\qquad
 Q(x)=\sum_{i=1}^6 x_i^2-\sum_{i=1}^5x_i x_{i+1}. \tag{2}
\]
Omit the last two terms if the old space is zero. To see the formula let $L$ be the six-by-six matrix with 1 on and above the diagonal and 0 below. The matrix $(R(\delta)-I)S^{-1}$ is $L$ on the first block, zero elsewhere, by telescoping the product. Here $S$ is invertible in even dimension by expansion at the first row. Likewise $(R(\beta)-I)S^{-1}$ has just the old block $C$, by the same product expansion. Multiplying gives
\[
 (M-I)S^{-1}=\begin{pmatrix} L & \mathbf1 e_1^t C\\0&C\end{pmatrix}.
\]
Indeed $R(\delta)e_7=e_7+\sum_{i=1}^6e_i$ when present. Inverting and using $L^{-1}\mathbf 1=e_6$ gives (2). The form $Q$ is positive definite, since twice $Q$ is the sum of the squares of the two endpoints and all first differences. Also $q(Mv)=q(v)$ by preservation of $S$.

### 3. Word construction

Use
\[
 X=\sigma_1\sigma_2^{-1},\quad Y=\sigma_4\sigma_5^{-1},\quad
 X'=\sigma_2\sigma_3^{-1},\quad Y'=\sigma_5\sigma_6^{-1},\quad
 H=X^kY^k .
\]
Conjugation by $\delta$ moves $X,Y$ to $X',Y'$. The pairs $(X,Y),(X,Y'),(X',Y')$ commute within each pair. Since $H$ commutes with $\beta$, a word for $H^{-1}WH$ is
\[
 Y^{-k}\ (Y')^k\ X^{-k}\ (X')^k\ \delta\ \beta. \tag{3}
\]

Before drawing the braid, expand each letter of the four powers and the old braid. For an index $i$ in one of these blocks use $r=3,3,4,4,6$, respectively, excluding $\delta$ which is untouched. Set $s=\operatorname{sign}(i-r)$, $j=i-s$, and $g=\sigma_r\sigma_{r+s}\cdots\sigma_{j-s}$, empty if $r=j$. Replace a letter by
\[
 \sigma_i^\epsilon
 =g\left(\sigma_j^{-\epsilon}\sigma_i^\epsilon\sigma_j^\epsilon
       \sigma_i^\epsilon\sigma_j^{-\epsilon}\right)g^{-1}. \tag{4}
\]
This is the braid relation and $g$ commutes with $\sigma_i$.

For every internal letter of (4), let $u$ be its coordinate vector transported only by the internal prefix of (4). Then $u$ is supported between $r$ and $i$, and $u_r\ne0$. For the five central letters the $j$ coordinates before applying $g$ are $1,-\epsilon s,2,\epsilon s,1$. Indeed $S_{ji}=s$, and direct application of the two transvections gives absolute values $1,1,2,1,1$. The chain $g$ sends $e_j$ to a vector with $r$-coordinate of absolute value one, fixing $e_i$. Along $g$ itself the prefix propagates the coordinate back to $r$ with absolute value one. In the inverse chain one obtains the same labels acted on by $R_i^\epsilon$ using the full product in (4), which does not change coordinate $r$.

For $Z=\sigma_t\sigma_{t+1}^{-1}$, the map on
\[
 p_t(v)=(v_t-v_{t+2},v_{t+1}-v_{t-1})^t
\]
is multiplication by $\left(\begin{smallmatrix}2&1\\1&1\end{smallmatrix}\right)$, using zeros beyond the coordinate range. Its expanding eigenvalue is $\lambda=(3+\sqrt5)/2$, and the contracting line contains no nonzero rational vector. Thus on each fixed finite set of nonzero integral pairs the norm after $k$ iterations is bounded below by a positive constant times $\lambda^k$.

* In the first two blocks of (3), at the start of a letter expansion $HP$ has the form $X^k Y^l$ or $X^k (Y')^l$, in each case possibly followed by the first letter of the next two-letter factor. The portion after $X^k$ changes no coordinate used by $p_1$. All internal $u$'s have $u_3\ne0$ and vanish below 3. Thus $p_1(v)$ grows at least as $\lambda^k$.
* In the next two blocks use $(Y')^k X^l$ or $(Y')^k (X')^l$ and $p_5$, again allowing the first letter of the next two-letter factor. Here $u_4\ne0$, coordinates above 4 vanish, and the other power changes none of coordinates 4 through 7.
* The $i$-th letter of $\delta$ has internal label $e_1+\cdots+e_i$. Since $HP=\delta H\delta^{-1}$ at the start of this block, its full label is $R(\delta H)(e_i+\cdots+e_6)$. Each suffix has nonzero $p_1$ for $i\le3$ or nonzero $p_4$ for $i\ge4$. The two powers in $H$ preserve the other pair of coordinates under these maps. The fixed invertible $R(\delta)$ retains the exponential lower bound on norm.
* For a letter of $\beta$ following old prefix $P_0$, use $q(v)=q(M^{-1}v)$. The latter vector is $R(H)z$ for $z=R(\beta^{-1}P_0)u$, in a fixed finite set. Its first five coordinates before $H$ are zero and $z_6\ne0$, so $p_4(z)\ne0$. Its old coordinates and sixth coordinate are fixed during application of $H$.

The first three cases have zero old part, so (2) gives $q(v)\ge c\lambda^{2k}$ uniformly. In the last case the two other terms in (2) stay bounded, giving the same conclusion for all sufficiently large $k$.

### 4. Crossing cost

Without cancellations the length is $56k+O_K(1)$. In the four powers use free cancellations as follows. The two alternating indices of a power are consecutive with opposite exponents. Their chains in (4) are $g_0$ at the nearer index and $g_0\sigma_j$ at the farther one, where $j$ is the companion of the nearer index in (4) and $g_0$ has length at most one. Cancel the common parts of successive chains. This leaves $10k$ central letters, $2k-1$ single intervening letters, and at most three letters in the two end chains. A nearer-to-farther transition has intervening letter $\sigma_j$, which cancels the adjacent end letter of the nearer word if its original exponent was positive. A farther-to-nearer transition likewise cancels against the start of the nearer word if the nearer exponent was negative. At least $k-1$ such disjoint pairs cancel. Thus the length per power is at most $10k+4$. Every remaining transported label is unchanged by these cancellations. We may also freely commute disjoint letters and cancel inverse pairs, since such a commutation leaves the two labels unchanged up to their order.

The resulting cost $n\le40k+O_K(1)$ tends to infinity, since even one smoothing determinant grows without bound while a bounded-crossing diagram has bounded smoothing determinants. For this last argument one can retain $\delta$ unchanged and make cancellations only within the four powers. The bounds in Section 1 prove property 1.

For **prime reduced projections** make the following choices. Before expanding the old braid append one canceling pair $\sigma_i\sigma_i^{-1}$ for each old index, using all indices $7,\ldots,b+5$ after shifting. Keep the full resulting expansions in the old block. This adds only a constant depending on the chosen starting presentation. Make just the chain and end-letter cancellations specified within each of the four powers. Every central triple of (4) survives. For each pair of consecutive generator indices $l,l+1$, the cyclic sequence of their occurrences ignoring signs alternates at least four times, for $k\ge2$. Indeed for $l=1,2$ the expanded letters $i=l$ in the last two powers respectively still supply $k$ triples $l,l+1,l$. For $l=3,4,5$ the expanded letters $i=l+1$ in the first two powers supply $k$ triples $l+1,l,l+1$. For $l\ge6$ the appended pair at $i=l+1$ supplies two such triples.

Here is the projection argument also used in [the companion check](adverse.md). The crossings touching each fixed position in the braid form a cycle when one follows that position straight down and then up its closing arc. These cycles partition all edges and neighboring cycles share vertices. Every cycle has more than one vertex, excluding loops. If a nonconstant binary coloring of vertices cut only two edges, at most one cycle could have both colors, since a mixed cycle contributes at least two cut edges. A mixed cycle cannot be outermost because then all its vertices also lie on its one neighbor. Its two neighboring cycles would have to be monochrome in opposite colors. The number of transitions on the mixed cycle would then be the number of alternations of its two neighboring generator indices, at least four. This rules out a two-edge cut. Hence the projection is prime. A nugatory crossing would give a loop or a two-edge cut, so it is reduced. This does not assert that the diagram is free of Reidemeister II moves.

### 5. From a large smoothing determinant to exact local equality

Fix a crossing of sign $\epsilon$ in such a braid diagram. Let the bracket of a proposed replacement tangle $T$ be $\alpha I+\beta_0 E$. Let $O$ denote the closed bracket after inserting $E$ alone and $N$ the original closed bracket. Pairing with the same exterior gives
\[
 N'=A^{-\epsilon}\alpha N+\gamma O,\qquad
 \gamma=\beta_0-A^{-2\epsilon}\alpha . \tag{5}
\]
Assume that the new closure is a knot with $V=1$. Write $F=V_K(A^{-4})$, so $N=(-A^3)^w F$ and $N'=(-A^3)^{w'}$. At $a$ every bracket coefficient of $T$ lies in $a^m\mathbb Z[i]$, since the circle factor vanishes and each state with $b$ second smoothings has weight $a^m(-i)^b$. In particular $|\alpha(a)|\le2^m$ and either $\gamma(a)=0$ or $|\gamma(a)|\ge1$. The latter would imply
\[
 c_K\lambda^{n/20}\le |O(a)|\le 1+2^m |F(a)|,
\]
impossible for large $n$ when $m\le n/30$. Thus $\gamma(a)=0$ and $|\alpha(a)|=|F(a)|=1$, using that $|F(a)|$ is a positive integer.

The pairing of the two strings of $T$ must equal that of the old crossing. Indeed, reduce its bracket at $a$ modulo the homomorphism $\mathbb Z[a]\to\mathbb F_2$ with $a\mapsto1$, valid by $a^4+1=0$. In this reduction crossing signs agree, and Reidemeister moves preserve the value, including curls. Any two strings with no closed strands become trivial arcs of their prescribed pairing by crossing changes, by placing the first above the second and making both descend in their interiors. The three pairings therefore give $I,E,I+E$, respectively. Here no closed strands are possible since the output is a knot. As $\alpha(a)$ is $a^m$ times a Gaussian unit and $\beta_0(a)=a^{-2\epsilon}\alpha(a)$, the reduction is $I+E$. Thus the exterior can keep its orientation, so $|w'-w|\le m+1$.

Multiply (5) by $A^\epsilon(-A^3)^{-w}$ and rearrange to get
\[
 h-\alpha F=A^\epsilon(-A^3)^{-w}\gamma O,\qquad
 h=A^\epsilon(-A^3)^{w'-w}. \tag{6}
\]
Suppose $\gamma\ne0$ as a Laurent polynomial. We estimate the first nonzero Taylor coefficient of the left side at $a$ in the variable $X=A^4$, where $X=-1$. In each of the two basis coefficients of a bracket all exponents lie in a single class modulo four, and the classes differ by two. To see this, changing a smoothing changes the weight exponent by two. If the matching stays the same, the number of circles changes by one. If the matching changes, the number of circles stays the same. The circle factor has both exponents equal to two modulo four. These two alternatives follow by tracing the four loose ends at the changed crossing, or by closing the tangle by each of the two planar matchings. Thus $\gamma$ also has exponents in a single class. Since $h(a)=\alpha(a) F(a)\ne0$ and coefficients are real, the exponent of $h$ is in the same class modulo four as those of $\alpha$. A common power of $A$ shifts $h-\alpha F$ to a polynomial in $X$. Dividing $\gamma$ by a possibly different power gives an integral polynomial in $X$ whose first nonzero Taylor coefficient at $-1$ has absolute value at least 1. The omitted powers all have modulus one at $a$. Using the analytic local inverse of $X=A^4$ there, (6) implies that the first nonzero coefficient of the shifted left side has absolute value at least $|O(a)|$.

Here is an upper bound uniform in $T$. Let $B$ be the largest absolute $A$-exponent of the fixed $F$, and $L$ its coefficient one-norm. Shift the left side by $A^{-p}$, with $p$ the lowest exponent among $h$ and all individual state terms of $\alpha F$, before collecting terms. Each smoothing can increase the count of closed components by at most one, so the number $\ell$ of circles in a state is at most $m$. Hence $p\ge-3m-4-B$. The term from $h$ has $X$-degree at most $(6m+8+B)/4$, contributing at most $2^{(6m+8+B)/4}$ to any Taylor coefficient. A state with $b$ second smoothings and $\ell$ circles, paired with an exponent $f$ of $F$, contributes up to sign and the coefficient of $F$ a term
\[
 X^r(X+1)^\ell,\qquad
 r=(m-2b-2\ell+f-p)/4,\qquad 0\le r\le m+1+B/2 .
\]
Each Taylor coefficient has absolute value at most $2^r$. There are at most $2^m$ states, so the total bound is $C_K 2^{2m}$ for a fixed constant $C_K$. This contradicts $|O(a)|\ge c_K\lambda^{n/20}$ for all sufficiently large $n$ since $\lambda^3>16$ and $2m\le n/15$.

Consequently $\gamma=0$ and $\alpha F=h$. A Laurent polynomial over $\mathbb Z$ dividing a monomial with unit coefficient is itself a signed monomial. The Jones polynomial of a knot has value one and derivative zero at one, hence $F=1$. For completeness the value follows by crossing changes and the skein relation at one, with two-component links taking value $-2$. Differentiating $t^{-1}V_+-tV_-=(t^{1/2}-t^{-1/2})V_0$ at one on a knot shows the derivative agrees under a crossing change and therefore vanishes. We obtain $\alpha=h$, $\beta_0=A^{-2\epsilon}h$, giving exactly property 2.

### 6. Scope of the obstruction

At $K=U$ both smoothing determinants grow at every site. In the signed plane graph language of the initial proposal this means all the integral signed tree proportions $p(e)$ and their complements $1-p(e)$ have large absolute value. Indeed the circle factor at $a$ is zero, so only states with one circle survive. These are the spanning trees, since the number of boundary components of a plane subgraph thickening is its component count plus its cycle rank. The weights of these trees differ by their edge signs up to a common unit phase. Specifying either smoothing restricts to trees containing or omitting that edge, up to that crossing's unit phase. Thus even on the unknot the proposed nonnegative sum can grow exponentially with presentation cost.

Conversely, there is an explicit short reduction if the operation may act on a larger block of the **unreduced** word. In (4), apply a braid relation to the central three crossings to expose canceling pairs on both sides, leaving the original letter and the conjugating chains. The operation preserves the knot exactly, including all its global Jones data. It illustrates why simultaneous facts about each one-site exterior cannot simply be applied after one modifies another site. Nor does any such reduction decrease the crossing number of the knot type.

No implication for a minimum diagram has been obtained. For descent one still needs some presentation of each hypothetical least nontrivial unit and some new knot on which unity, nontriviality and strict crossing decrease all hold together. The obstruction above only shows that a rule selecting a one-site smoothing on every presentation cannot achieve this. It says nothing by itself about other selections of presentations, about multi-site operations, or about finiteness of prime units.

### 7. Geometric alternatives and the minimum cost of changing a unit

For the diagrams in the theorem, consider every replacement of cost $m\le n/30$ yielding a unit. Use the original exterior traversal to orient the new knot, or compare types without orientation. The following consequence uses [Note 10, Corollary 2](../jones-moment-10/composition.tex).

* Either there are exponentially many prime units through every sufficiently large crossing budget at a fixed bridge bound,
* or every such replacement on the indicated diagrams of each knot amounts to inserting local knots, all units, on the original crossing strands. In particular for nontrivial $K$ it cannot give the unknot or a different prime knot.

Indeed property 2 makes $K$ itself a unit. View the replacement $T$ as the one-ball exterior of a two-arc input in Note 10. The original single crossing, being a rational tangle, supplies a physical cap system on the sphere. Use the pairing of the actual outside cut. The scalar bracket identity works on every input of this pairing, and in particular produces units on all cuts of the unknot, since a monomial normalized knot polynomial must be one. Unknot cuts with the required pairing exist by a descending assignment, or by taking a suitable matching after straightening the caps. If this exterior does not split, Note 10 gives the first alternative. For a split exterior with one input ball, spheres cutting off the fixed factors separate local knots on the cap strings. All such local knots are units by multiplicativity and the monomial criterion. The output is therefore the connected sum of $K$ with these local units. This establishes the disjunction, with no assertion that the two possibilities are exclusive.

There is a conditional interpretation using the least crossing number. Assume a nontrivial unit exists, and write $c_*$ for the minimum crossing number among all such units. Fix **any** unit $K$, possibly the unknot. On all sufficiently large diagrams in the sequence for $K$, for **each** crossing let $\mu$ be the least number of crossings in a replacing tangle that gives a unit of a different unoriented knot type. Then
\[
 \mu\in\{c_*,c_*+1\}.
\]
If there are only finitely many prime units, then $\mu=c_*+1$. More generally, the lower value forces exponential counts of prime units at bounded bridge number using [Note 10, Corollary 2](../jones-moment-10/composition.tex). These bounds concern the **inserted tangle**. They do not assert an increase or decrease for the crossing number of the resulting knot.

For the upper bound tie a unit of crossing number $c_*$ into one of the two strings of the original crossing, using $c_*+1$ crossings. The connected sum is a unit and is distinct by prime decomposition. For the lower bound take $n$ large enough that $c_*+1\le n/30$ and property 2 holds. The two planar caps on the replacing tangle $T$ each yield a knot by the diagonal endpoint pairing. Each gives a unit, since the bracket is a signed monomial from the corresponding one-crossing unknot closure. Each costs at most $m$ crossings. If $m<c_*$ both are unknots. The two different $S^3$ fillings in the double branched cover force $T$ to be rational by [Sikora, proof of Lemma 14](https://arxiv.org/pdf/2005.08162#page=9), as used in the baseline [Detection 4](../../Detection_4/05-colors.tex). Its meridian has distance one from both cap meridians by first homology of the two fillings. The cap meridians form a basis. Thus the two possible slopes are $(1,\pm1)$ in that basis, the two single crossings by rational tangle classification. Their bracket ratios $A^{\pm2}$ are different, so $T$ is the original crossing up to boundary-fixed isotopy. This cannot give a different knot.

Finally suppose $m=c_*$ changes the knot and the exterior splits. Close each individual string of $T$ alone by an outside arc with no crossings. Each closure is a connected sum of the local knots on that string, since the original cap strings are individually trivial. Both closures are units, each with at most $m-1$ crossings. Indeed the diagonal pairing requires at least one crossing between the strings, which disappears on deleting either string. Hence both closures are unknots, so every local factor is trivial. Splitting would give the original knot, with the same traversal as the pairing is unchanged. Thus an exterior realizing the lower cost cannot split, and the cited corollary gives exponential counts at bounded bridge number.

The upper construction uses an assumed existing nontrivial unit. The lower-value alternative does not force existence of a tangle realizing that value. Consequently the cost calculation neither supplies a reduction on minimum diagrams nor decides finiteness.

### Reproduction

Run `python3 -IB joint12check.py` in this directory. The script compares (1) with separate Temperley–Lieb products on 5,120 short braids and 89 closures from the seven-strand construction, checks the internal labels in (4), then recomputes deletion and switch determinants at every site. It also checks the quadratic form formula, including the old-strand term. At $K=U$ the freely shortened $k=12$ example has 488 crossings. The minima for the through smoothing, cup-cap and switch were respectively 627337152, 627337153 and 1254674305. Further samples have nonzero old blocks and initial signed determinants $3,-5,361$. The last three runs check the specified cancellations and alternations for prime projections on seven, nine and eleven strands. These computations check conventions and instances. The asymptotic assertions use the proofs.
