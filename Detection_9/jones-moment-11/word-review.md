# Rational companions and matching data

I reviewed these two sections of [family.md](family.md) as initially supplied against [target.md](target.md), using the adjacent checkout at `9886e08473f894aaa4a4941c458e15037a510631` and local Notes 08–10. I read the proposal before reconstructing the proof. This review concerns the companion $C$ and replacement of $U$ by $C$ in a fixed knot pattern. It does not settle detection or finiteness of prime Jones units.

**Verdict.** The initial signed continued fraction was wrong at its last entry. The final $L^{-a_1}$ fixes the starting slope and must be omitted. Fixing the prefix $LRRR$ and suffix $L^4$ repairs the count. With the crossing convention below, the reduced alternating diagram has writhe exactly $2$. The full conjugated diagram and its shorter braid representative both have writhe zero and can be cabled directly. The matching conclusions hold, with the order-two restriction in §5.

## 1. Markings and words

Put the four points in order, with top caps $(12)(34)$ and bottom caps $(14)(23)$. Keep point 4 stationary. In braid products the rightmost factor is next to the bottom. Use $R=\sigma_1$ and $L=\sigma_2^{-1}$, with $\sigma_i$ the positive braid crossing. The identity closes to the unknot. On the torus double covering the four-point sphere, the lifts of the arcs $12$ and $23$ are primitive curves meeting once. They give the separating slopes of the top and bottom cap pairs respectively. Indeed each cap projects to one such arc and the separating disk cuts off the cap, with boundary lifting to parallel copies of the arc lift. A half twist of the arc lifts to a Dehn twist of its lift, as one sees on the annular double cover of its two-point disk. Choose the signs of the two basis vectors so that $\sigma_1$ adds the first vector to the second. Then the same-handed $\sigma_2$ subtracts the second vector from the first. The matrices on column vectors are consequently
$$
 R=\begin{pmatrix}1&1\\0&1\end{pmatrix},
 \qquad L=\begin{pmatrix}1&0\\1&1\end{pmatrix}.
$$
Transport the bottom line $(0,1)$ to $(x,y)$ and compare with $(1,0)$ at the top. Thus the fraction is $x/y$ with the fixed slope $\infty$. Axis convention may reflect the knot. This is the marking used in [Note 10, review of the two-string family](../jones-moment-10/inversion-review.md), with both shears here of size one. I use Schubert's classification in the form cited there, Ohtsuki–Riley–Sakuma, §3, Theorem 3.1. Allowing reflection and forgetting orientation identifies at most the four residues $\pm x^{\pm1}\pmod y$ for fixed $y$. No new external source check was made in this local review.

Fix $h\ge2$, the power of two $k\in(h,2h]$, and commutator $[U,V]=UVU^{-1}V^{-1}$. Use the tree in [family.md](family.md), with each label $1,\ldots,k$ used once before expansion. A wrapped node of type $X$ and sign $a$ starts at $X^{4a}$ and ends at $X^{-ba}$, $b\ge4$. At height one its last two $X$ powers combine to give $b=8j+4$. At higher heights the three internal junctions between the children and their inverses combine with common signs $-a,a,-a$, respectively, and both wrappers are on the other generator. The root omits the wrappers, so its first and last runs are $R^4$. This proves that the runs in $W$ have magnitudes at least four and no cancellation occurs. We keep the two end runs separate in the linear word.

Write $w$ for the letter count of $W$ and $s$ for its number of sign changes **plus one**. Then
$$
 w=4k^2(k+1)+8(k^2-4)/3,\qquad s=(k^2-1)/3.
$$
Indeed each leaf occurs $k$ times. The wrappers at depth $d$ from the root cost $8\cdot4^d$ in total, $1\le d<\log_2 k$. A wrapped height-one node has one sign change, and higher wrapped nodes satisfy $S_d=4S_{d-1}+1$ since only the final wrapper adds a change. The root has $4S_{\log_2 k-1}$ changes.

## 2. An exact braid identity and both framings

Let $m\ge8$ and take $g=LRRR\,u\,LLLL$ with $u$ an arbitrary positive word of length $m-8$. Its runs are $L^{a_1}R^{a_2}\cdots L^{a_r}$, with $r\ge3$ odd, $a_1=1$, $a_2\ge3$ and $a_r\ge4$. Set $T=gWg^{-1}$. All node braids are pure. The root commutator has zero signed crossing count between each pair of labeled strands, since these counts add on pure braids. Conjugating by $g$ just permutes the pairs, as the crossings of $g,g^{-1}$ cancel. In particular $T$ is pure and the closure is a knot. Its oriented writhe vanishes because each pair count is multiplied by a fixed product of its two direction signs.

Write $T=B L^{-1}$. The signed run list for $B$ is
$$
 a_1,\ldots,a_r,\quad\text{runs of }W,\quad -a_r,\ldots,-a_2.
$$
This is the continued fraction for $y/x$, since the final run is on $R$ and the omitted $L^{-1}$ fixes $(0,1)$. The list has $s$ transitions of sign, including the one after $W$. Neighbors of each transition both have magnitude at least four.

One can convert this list entirely in $B_3$. Put $D=\sigma_1\sigma_2\sigma_1$, $\epsilon_R=1$, $\epsilon_L=-1$. For distinct letters $X,Y$ the braid relation gives
$$
 XY^{-1}=Y D^{\epsilon_X}, \qquad D X D^{-1}=Y^{-1}.
$$
Read from left to right, carrying all powers of $D$ to the far right. Each original change of sign then appears as a positive run followed by a negative run. Apply the first identity at the boundary, leaving a singleton $Y$ and moving the new $D^{\pm1}$ through the remaining suffix. This interchanges its letters and flips all its signs. Each boundary consumes one letter on either side, so even two neighboring changes cannot erase an original run. The net cost is one fewer letter per transition in the word left of the accumulated $D$ power. The prefix $g$ is untouched.

In detail, just before a transition out of the original run $X^n$, the current positive letter is $X$ if $n>0$ and $Y$ otherwise. The factor contributed to the final power of $D$ has exponent $\operatorname{sgn}(n)\epsilon_X$. This signed weight is the same on either side of each original transition since both signs and letters switch. Hence inverting a word negates the sum of its transition weights. The three seams of the root commutator have no transitions. Its four parts therefore contribute total zero. The last change, $R^4$ to $L^{-a_r}$, contributes $+1$. Thus $B=QD$ with $Q$ positive and ending in $L^{a_2}$. Now $LD=RL^{-1}$, giving the exact identity
$$
 \boxed{T=P L^{-2}},\qquad P=(Q\text{ with its final }L\text{ replaced by }R).
$$
In particular $P$ starts with $g$ and ends in $R$, and
$$
 |P|=2m-1+w-s.
$$
Closing $L^{-2}=\sigma_2^2$ against the bottom cap $23$ gives two removable curls. Both crossings have oriented sign $-1$ because the directions on the cap are opposite. Oriented braid isotopies preserve writhe, so the diagram of $P$ has writhe $+2$. Mirroring reverses both signs. The original diagram of $T$ already has preferred blackboard framing. Its cost exceeds $|P|$ by precisely $s+1$. The braid representative $PL^{-2}$ is also zero-framed and costs only $|P|+2$. A two-parallel insertion thus costs at most $4|P|+8$ crossings in the variable region.

## 3. Exact minimum crossings and distinctness

The closure of $P$ is alternating. At the top of every crossing positions 1 and 3, whenever active, are over and position 2 is under, or all are reversed in the mirror convention. At the bottom of each crossing these roles reverse. Vertical segments therefore alternate the encounters. The cap pairs $12$ above and $23$ below join opposite roles. The stationary fourth strand joins top position 3 to bottom position 1, likewise opposite roles.

Here is an independent span proof of minimality that also checks the slope and determinant conventions. Write $\delta=-A^2-A^{-2}$, $t=A^{-4}$ and $q=-A^4$. The bracket convention is $\sigma_i=A I+A^{-1}e_i$ with each extra circle worth $\delta$. Use the two cap vectors
$$
 A^{-2}(12)(34),\qquad (14)(23)
$$
as a basis. Up to monomial scalars $A$ on $R$ and $A^{-1}$ on $L$, the matrices and closing vectors are
$$
 M_R=\begin{pmatrix}q^{-1}&1\\0&1\end{pmatrix},\qquad
 M_L=\begin{pmatrix}1&0\\1&q\end{pmatrix},\qquad
 \ell=(q^{-1}-1,1),\qquad v=(0,1)^t .
$$
These follow directly by joining the cap pairs. In particular $\ell M_L=(q^{-1},q)$ and $M_Rv=(1,1)^t$. Acting on the latter column by the interior word, all coefficients remain nonnegative. After any suffix its least exponent is minus the number of $R$ letters read and occurs in the first coordinate. Its largest exponent is the number of $L$ letters read and occurs in the second. This follows by the updates $(u,v)\mapsto(q^{-1}u+v,v)$ and $(u,v)\mapsto(u,u+qv)$. The top row extends each extreme by one. Writhe normalization only shifts exponents, hence $\operatorname{span}_t V_C=|P|$. Evaluating at $q=1$ gives the original shear matrices and row $(0,1)$, so $|V_C(-1)|=y$.

For any connected $n$-crossing projection, if $a,b$ are the all-$A$ and all-$B$ state circle counts, then $a+b\le n+2$. Indeed the surface between the states with one saddle per crossing, capped at both ends, is connected with Euler characteristic $a+b-n$. A change of smoothing gains at most one circle, giving bracket breadth at most $2n+2(a+b-2)\le4n$ in $A$. Thus no diagram of the knot beats $|P|$, and the alternating one is reduced since a nugatory crossing would be removable. We obtain
$$
 c(C)=2m-1+w-s,\qquad c_+=c(C)/2+1,\qquad c_-=c(C)/2-1
$$
for this reduced alternating diagram.

The shear action gives $0<x<y$, and purity gives $y$ odd since $P$ acts trivially modulo two. A general positive word with these end letters need not give a knot. For example $LR$ gives $y=2$ and its closure has two components. Recover each positive letter from the current vector by subtracting the smaller coordinate from the larger, choosing $L$ when $y>x$ and $R$ when $x>y$. Equality occurs at $(1,1)$, and the terminal $R$ then recovers the initial $(0,1)$. The condition that the word ends in $R$ excludes any invisible tail of $L$ letters. Thus the first $m$ letters recover $g$ and give $2^{m-8}$ distinct fractions. By the classification in §1 there are at least $2^{m-8}/4$ companion types even up to reflection.

## 4. The group and finite-type tests

Deleting every expanded occurrence of any one labeled leaf and its inverse makes $W$ freely trivial, by induction up the commutator tree. Fix a group $G$ and $1\le j\le k$. In geometric disk meridians a half twist acts by the Hurwitz map $(a,b)\mapsto(aba^{-1},a)$ or its inverse. Its square is simultaneous conjugation by $ab$ or its inverse and preserves $ab$. Thus the leaf with label $j$, of power $\pm8j$, acts trivially if $\exp(G)\mid4j$. The condition holds in particular for every finite group of order $j$. On a particular tuple one only needs $(ab)^{4j}=1$ at every passage through this same leaf and its inverse. Deleting those occurrences leaves exactly the same succession of tuples elsewhere.

Consequently when the group condition holds the entire braid $T$ acts as the identity on $G^4$. The cap relations are $a_1a_2=a_3a_4=1$ above and $a_2a_3=a_1a_2a_3a_4=1$ below. For the nested caps these are the inner pair and total boundary relations. They force $(a,a^{-1},a,a^{-1})$. Every such choice extends uniquely through the braid by the Hurwitz maps and remains in $\langle a\rangle$. Equivalently every representation factors uniquely through abelianization, with preferred longitude sent to one. The same result applies to the outer satellite gluing along this torus by the universal property of the amalgamated product, whenever the replacement map restricts to companion abelianization and is the identity on the pattern exterior.

Now cut an oriented pattern transversely at a meridian disk to write it as a fixed exterior tangle joined to $b$ parallels of the long knot. Allow arbitrary $b$ and mixed directions. Cable the braid by $b$ blackboard copies on each strand, a braid homomorphism obtained by crossing whole bundles with no internal twists. Use the full diagram $T$ and the identity braid for the two companions. Both carry preferred framing by §2. Their cabled writhe contributions agree because every pair of original strands has total signed crossing count zero and each pair of copies has a fixed direction product. The pattern tangle is identical in both closures.

In the integral group ring of the pure braid group on the cabled moving strands, write $I$ for the augmentation ideal. Each cabled leaf minus one belongs to $I$. For $u-1\in I^p,v-1\in I^q$ the identity
$$
 [u,v]-1=((u-1)(v-1)-(v-1)(u-1))u^{-1}v^{-1}
$$
puts the commutator difference in $I^{p+q}$. Conjugation by a braid preserves these powers by normality. Thus the cabled $T$ minus one belongs to $I^k$. Each pure braid minus one is a sum of single crossing differences with the same endpoint permutation. Indeed imposing $\sigma_i=\sigma_i^{-1}$ gives the symmetric group, so a pure braid can be made trivial by crossing changes and braid isotopy. Products of $k$ such differences give alternating resolutions of $k$ singular crossings in disjoint braid boxes. Gluing the fixed exterior yields the same relation on knots since the permutations never change. This proves equality of all finite-type invariants of degree $<k$ with values in **any abelian group**, by extending the invariant additively over integer formal sums. No division or correction of the intermediate framings is involved. The case $b=0$ is immediate.

## 5. Arbitrary cable widths at roots

Fix a root of $t$ of exact order $3\le j\le k$, and any $A$ with $A^{-4}=t$. The twist calculation in [Trial 25, third forward review](../../Detection_7/jones-trial-25/03/forward-review.md) can be used at unrestricted width as follows. Work over $\mathbb C$ in the bracket category with every circle worth $\delta$. Discard morphisms vanishing in every closed pairing. This is a tensor ideal, since all surrounding diagrams can be absorbed into the pairing. Here $\delta\ne0$, so the normalized closed bracket is also preserved.

To check that widths above the first vanishing quantum integer cause no issue, set $d_0=1,d_1=\delta,d_{r+1}=\delta d_r-d_{r-1}$. With $z=-A^2$ one has $d_r=(z^{r+1}-z^{-r-1})/(z-z^{-1})$. The first zero is $d_{j-1}$ since $z^2$ has order $j$. The turnback-killing projectors $f_0,f_1$ are the identities on zero and one strand. For $1\le r\le j-2$, set $H=f_r\otimes1$ and
$$
 f_{r+1}=H-\frac{d_{r-1}}{d_r}H e_r H.
$$
Here $e_r$ is the cup-cap on the last two positions. For completeness, inductively $f_r$ absorbs $f_{r-1}$ on the first $r-1$ strands and closing its last strand gives $(d_r/d_{r-1})f_{r-1}$. Hence $H e_r H=VU$ with
$$
 V=H(f_{r-1}\otimes{\rm cup}),\qquad U=(f_{r-1}\otimes{\rm cap})H,
 \qquad UV=(d_r/d_{r-1})f_{r-1}.
$$
This proves the subtracted term is a projector isomorphic to $f_{r-1}$ inside $H$. The complementary projector absorbs $H$ and kills the last turnback by the same formula, and the earlier ones by $H$. Closing its final strand gives $(\delta-d_{r-1}/d_r)f_r$, proving the induction from $r=1$. In particular $\operatorname{tr}f_{j-1}=0$. Any nonidentity planar endomorphism has a turnback, so every closed pairing of $f_{j-1}$ is zero. Inductively every width therefore splits, modulo the discarded ideal, into copies of $f_r$ for $0\le r\le j-2$, by tensoring one strand at a time.

The ribbon twist $\Theta_b$ on $b$ strands includes both the full braid twist and a curl on every strand. It commutes through any framed tangle by isotopy, so on each projector summand it acts by the corresponding twist. On $f_r$ its scalar is
$$
 (-A^3)^r A^{r(r-1)}=(-1)^r A^{r(r+2)}
$$
because every turnback term dies. Thus $\Theta_b^{4j}=1$ in the quotient at every width, using $A^{4j}=1$. The positive double crossing of two bundles of widths $b,c$ is exactly $\Theta_{b+c}(\Theta_b^{-1}\otimes\Theta_c^{-1})$, with the internal twists removed. These factors commute, so $4j$ double crossings act as the identity. In particular the cabled leaf $\pm8j$ disappears, and the commutator and its conjugate act trivially. Closing the fixed pattern and using the writhe agreement in §4 proves the Jones equality. Neither the width nor the complexity of the pattern is bounded by $j$.

At $t=1$ every knot has value one. At $t=-1$ the Jones skein relation with $t^{1/2}=i$ is the Conway relation with parameter $-2i$, giving $V_J(-1)=\Delta_J(-1)$ for the symmetric Alexander polynomial normalized at one. Indeed the split unlink values and unknot normalization agree, and the Conway polynomial of a knot is even. Thus the Alexander satellite formula gives equality for $P(C),P(U)$ whenever the winding of $P$ is even, in particular zero. For winding zero one can see equality of Alexander polynomials directly from a Seifert surface in the solid torus, whose linking matrix is unchanged under zero-framed embedding. An arbitrary further knot satellite preserves the winding-zero condition on the composite pattern. For the bare companion an arbitrary odd-winding test at $-1$ is false, already for the core since $y>1$.

## Computational check

Run `python3 -IB jones-moment-11/word11_check.py` from the prototype root. The [standalone script](word11_check.py) expands the original commutator, checks every single-label deletion, computes the slope by integer shears, and reconstructs the positive word by Euclidean subtraction independently of the braid identity. It checks the entire shear matrix after restoring $L^{-2}$, both writhes by tracking labeled strands, the exact lengths and the fraction counts. It passed 416 choices, with $(k,m_{\max})=(4,15),(8,14),(16,12),(32,9)$ and all $8\le m\le m_{\max}$ in each case. These are consistency checks. The braid equality and arbitrary-width claims use the proofs above.
