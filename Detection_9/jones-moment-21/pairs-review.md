# Review of the pair count

I reconstructed the argument in [pairs.md](pairs.md) against [the round target](target.md), [II](../jones-moment-20/jones-all-genera.tex) at SHA-256 `c2e00814b852681cd939cae7e185c50db6dd8c5e114b550b0839d065a53e7759` and the marker and recovery sections of [I](../prime-jones-distribution/prime-jones-distribution.tex). I read the candidate before reconstructing the proof. The separate tree estimate in [median.md](median.md) is an input to this review. I use the cited three-manifold classification and rigidity results as in I and II. I did not independently audit the external references.

**Verdict.** I find the pair count valid. For each diagram family of a nontrivial oriented prime knot in the oriented sphere, take the cut at the first foot of a directed nonperipheral generator. With $J$ pieces, $I=J!2^{J-1}$, $B=b_2$ and $R=IB$, the number of generator labels is at most
$$
3+4R^2\big(R(1+I)^B\big)^J .
$$
The resulting fixed shift is $2C$ under the stated tree bound. The argument does not give the equal-budget pointwise limit or a finiteness theorem for Jones units.

## Paths and the joining action

Fix one point $q_e$ on each internal torus. In each piece choose a basepoint $p_v$ and a connector $s_{v,e}$ from $p_v$ to each incident $q_e$. Take $p_{\rm root}$ at the cut on $T$, with constant connector for the two ends. Write $\iota_{v,e}(a)=s_{v,e} a s_{v,e}^{-1}$. These choices determine all path coordinates for the interior walk. A passage $e$ has one loop group $E_e=\pi_1(T_e,q_e)$, used by both neighboring pieces.

For a reduced walk, changing the representative of an $H$ double coset changes the two ends by $H$ and the adjacent letters at a passage $e$ by
$$
(g_i,g_{i+1})\longmapsto
(g_i\iota_{v_i,e}(a),\ \iota_{v_{i+1},e}(a)^{-1}g_{i+1}).
$$
These are all ambiguities. After aligning the initial $H$ factor, both reduced lifts have the same sequence of edges by uniqueness of the tree geodesic. At the first passage the two letters reach the same incident edge, so differ on the right by its stabilizer. Slide this factor through that passage and repeat. The final difference belongs to $H$. With zero passages the root $H$ double coset already specifies the answer, also for peripheral letters.

For a fixed walk and fixed local double cosets, act by $\prod_{i=1}^l E_{e_i}$, inserting one loop at each passage, say at the end of the preceding letter. Repeated occurrences have separate coordinates. Each insertion commutes with a slide at the same end because $E_e$ is abelian. At opposite ends of a letter the operations are left and right products, so commute even at a reversal. These changes cannot turn a reversing letter outside its edge subgroup into a member. The action is transitive on the ambient set of all labels with these data. Indeed, write every new letter as an incoming boundary multiple of the old letter followed by an outgoing multiple. The outer $H$ factors disappear. Slide each interior left factor across the preceding passage to combine the two factors there. This argument requires neither freeness nor invariance of the finite diagram family under the action.

Here is an explicit check of equivariance under a pure map $F$ straightened to preserve the splitting. Choose paths $\beta_v:p_v\to F(p_v)$ in the pieces and $\delta_e:q_e\to F(q_e)$ in the tori. Use the chosen path on $T$ for $\beta_{\rm root}$, carrying the basepoint along any straightening isotopy. Put
$$
f_v(g)=\beta_v F(g)\beta_v^{-1},\qquad
k_{v,e}=\beta_v F(s_{v,e})\delta_e^{-1}s_{v,e}^{-1}.
$$
Use $k=1$ at the two outer ends. The letter between $e$ and $e'$ transforms by
$$
g\longmapsto k_{v,e}^{-1} f_v(g) k_{v,e'}.
$$
Since $\delta_e F(a)\delta_e^{-1}=a$ on $E_e$ by the positive homology sign, $f_v(\iota_{v,e}(a))=k_{v,e}\iota_{v,e}(a)k_{v,e}^{-1}$. This proves commutation with every insertion and shows the induced map on local data depends only on those data. If one label is fixed, its data are preserved, and transitivity fixes the entire set.

## Based transport and the local counts

The pure index bound is II, Lemma 8. Its proof uses that two distinct incident edge groups intersect in rank at most one, so a rank-two edge group has its own edge as fixed set. Thus the action on the quotient tree and the torus signs survive the straightening choice. Restricting to pairs realized in the diagram still costs at most $I$ pure types per full type, by the subgroup cosets acting on all pairs in the knot pair.

Choose $x$ as above, possible since $P$ and the letters generate $G$ and $G$ is nonabelian. In a pure type of $(x,y)$ the walk of $y$ is fixed. With this cut the symmetry sends $x$ to $\mu^a x\mu^b$. After conjugation by $\mu^{-a}$ its tree map fixes $L_0$ and $xL_0$. There are two distinct fixed incident edges at the root lift even if $x$ belongs to the root group. By the two-incident-lifts and root arguments of II, Lemma 8, this fixes the root group pointwise. Primeness is used here to exclude a composing root. In the connector formula at the root we can use this same adjusted basing. Each $k_{{\rm root},e}$ then centralizes the corresponding edge subgroup and hence belongs to it by self-normalization in II. It drops out of the local cosets. This proves invariance at both endpoint visits and at every internal return to the root.

For a nonroot hyperbolic piece choose a directed nonperipheral letter $w$ visiting it by edge coverage in II, Section 5.1. A pure equivalence fixing $w$ can be lifted to fix its directed segment, so at this visit it fixes two incident planes. The corresponding lifted isometry fixes two cusp points and centralizes the first translation lattice, hence is the identity. The induced outer action is trivial. This suffices at every visit, since correcting a piece automorphism by an inner map leaves the turn action unchanged. Thus $(w,y)$ gives at most $R$ possibilities for the whole vector. For cable and torus knot pieces the base action is inner by the marked sphere argument of II, Lemma 8. The regular fiber belongs to both boundary groups, so the base turn recovers the whole turn.

At a composing piece the turn action on the free base group is $X_i h X_j\mapsto X_i w_i^{-1} f(h)w_j X_j$ as in II, Lemma 7. For arbitrary symmetries carrying the piece to itself, allow transported boundary indices and generators up to inversion. The substitution $Z_i\mapsto f(x_i)-1$ in Magnus series and the inverse substitution preserve degree truncations. The pure action fixes every homogeneous leading term because the substitution has identity linear part. The kernel $A_d$ of successive truncations is central and torsion-free by addition in degree $d$. The full series is faithful by the reduced-syllable coefficient argument in II.

Separation needs the following check when the boundaries coincide. Equality through each degree for $h,h'$ forces $a+b=s$ fixed by degree one in $h'=x_i^a h x_i^b$. Then $h'x_i^{-s}h^{-1}=[x_i^a,h]$ in the same quotient. If $[x_i,h]$ is nontrivial, at its first nonzero degree the right side is $[x_i,h]^a$ in a torsion-free central kernel. This determines $a$ for that and every higher truncation. If the commutator is trivial one may always use $a=0$. For distinct boundaries the independence of their two classes in abelianization fixes both powers already at degree one, including the outer boundary since $r\ge2$. Thus equality at every degree forces actual coset equality.

Over a fixed lower coset, align its two representatives by lifting their boundary powers. The remaining difference lies in $A_d$, which acts on the higher cosets by central multiplication. The product of these actions is transitive on each ambient vector fiber. Pure maps commute with it. For pairs $(y,z)$ within the initial part, any full equivalence to another such pair preserves each position of the common directed walk, hence the piece and the ordered visits, even if it permutes unused boundaries. First differing degree is invariant. Consequently the sets of full types counted by $B_d$ are disjoint. Fix $y$ in a lower vector class. For two different choices $z,z'$ splitting from $y$ at degree $d$, a pure equivalence of $(y,z)$ and $(y,z')$ fixes the refined vector of $y$. It therefore fixes the whole ambient fiber. There are at most $1+IB_d$ refinements, and multiplying gives at most $(1+I)^B$. There is no uniform degree requirement because the realized vectors are finite and separated.

## Removing the anchor in the last comparison

Fix a realized $y$ with all the prescribed data. For $z,z'$ in this class with the same two bits and pure types of $(y,z),(y,z')$, let $u\in[0,1)$ be the first foot of $y$ in the original cut. Lift the oriented knot map to the increasing $f$ with $f(u)=u$. It fixes $u\pm1$ and the actual coordinate of the other foot of $y$ since that foot is fixed modulo one. A foot $t$ of $z$ below $u$ maps into $(u-1,u)$. Its target coordinate is in $[0,u)$ by the bit, so is the unique representative there. For $t\ge u$ use $[u,u+1)$ and target $[u,1)$. This also covers $u=0$, feet at the cut and repeated letters.

Take the path on $T$ from the original basepoint to its image with lifted displacement $f(0)$. The transported basing of each foot then has displacement $f(0)+f(t)-f(0)=f(t)$, the actual coordinate of its target. Any difference from the prescribed basing is meridional, by the normal circle bundle description of II, Section 2.2. Thus the same based map fixes $HyH$ and carries $HzH$ to $Hz'H$. The joining action forces equality. This costs at most $4R$ per choice of data. Multiplying by the initial $R$ parts and the per-piece bounds, then adjoining the three labels of II, equation (4), gives the claimed formula.

## Consequences

Assume $J\le\exp(O((1+D_2)^2))$. For $D_2\le M$, $M\ge2$, use $B\le1+32M$ and $\log I=O(J\log(J+1))$. The logarithm of the label bound is $O(1+(J+1)\log R+JB\log(1+I))\le\exp(O(M^2))$. Imposing $\mu^3=1$ gives at most nine elements per label. II, Proposition 9 uses the label estimate only to bound the number $A$ of letters after identifying equal elements. The longitude bound three and reduction of meridian powers give uniformly bounded relator length. Subsets of all words cost $\exp(A^{O(1)})$, and the commutator group recovers the threefold cover, giving at most eight oriented prime types per presentation by II. Thus the number $E_M$ of prime types admitting any such diagram is at most $\exp(\exp(\exp(bM^2)))$ for absolute $b$.

For fixed tests and markers as in II, Proposition 11, choose one minimum diagram per type. Summing for $k=1,2$ and using monotonicity gives
$$
B_N(m,h;t_0)\le E_M+
\frac{h+\binom{h+1}2}{M}P_{N+2C}
$$
for every integer $h\ge1$. The admissibility extension in II uses exactly the trivial-ball exclusion at the irreducibility step of I, Section 6.1. The terminal balls of I, Sections 6.3–6.4 restore the simultaneous system once the inserted subset is specified. II, Lemma 10 bounds the other eligible balls by $h-1$. For $M=\lfloor c\sqrt{\log\log N}\rfloor$, $bc^2<1$, $\log E_M\le\exp((\log N)^{bc^2})=o(N)$, so II, Lemma 12 makes the first term exponentially negligible after division. The second is $O(h^2/\sqrt{\log\log N})$ uniformly in $h$. In particular $U_N$ is covered by $h=1,t_0=-2$. I, Lemma 7 provides $m=11,C=18$ for empty tests. This yields shift $36$ there. The denominator is through the enlarged minimum crossing budget throughout.
