# Simultaneous twists on three strands

Local check extending [the affine twist argument](../support/powers.md) and [its review](../support/powers-review.md) to the repeated-slot problem. The linking numbers with the knot here need not vanish. This proof uses no Jones hypothesis until the final application.

## Statement

Let $J$ be a knot in $S^3$ and let $C_1,\ldots,C_s$, $s\ge1$, bound pairwise disjoint disks $D_i$, each transverse to $J$ in exactly three points. Then $\ell_i=\operatorname{lk}(C_i,J)\in\{\pm1,\pm3\}$. Choose meridian and preferred longitude with coherent orientation at every component. For each $i$ take a fixed nonzero integer $a_i$, and fill along
$$
    \mu_i+n a_i\lambda_i .
$$
By the disk twist description (see [Purcell, §2](https://arxiv.org/pdf/0709.2919#page=4)) this yields knot exteriors in $S^3$, with $\pm n a_i$ full twists inserted according to diagram conventions. Suppose neither of the following occurs.

1. Some $C_i$ bounds a disk meeting $J$ once and missing the other $C_k$.
2. Two distinct $C_i,C_j$ cobound an annulus disjoint from $J$ and all other $C_k$.

Then no fixed knot type occurs along a sequence $|n|\to\infty$. In fact the multiplicity of a type is bounded uniformly over $n$ for this fixed presentation. The qualitative exclusion works equally for any sequence in which all the absolute counts diverge.

Under exclusion of (1), if any annulus in (2) exists then some pair has such an annulus with interior disjoint also from *all* the $D_i$. This pair may differ from the initially chosen pair. Capping by their disks gives a sphere disjoint from all remaining disks.

### Transfers and deletion

A disk as in (1) gives a twist homeomorphism on the knot exterior with the other circle neighborhoods removed, changing that surgery count by one and preserving the knot meridian. Equivalently a twist on a single strand is unframed trivial. It therefore permits deleting the circle for *arbitrary* settings of the other counts.

The framing of the annulus in (2) is the zero framing at both ends, because the circles are unlinked. An annular twist adds $+1,-1$ to the two surgery counts in coherent meridian-longitude coordinates and preserves the knot meridian. Indeed its boundary maps are opposite twists about parallel longitudes in the induced boundary orientations, and reversal of a longitude does not change a Dehn twist. Thus either count may be added to the other and the first circle deleted, again at arbitrary settings of other counts. Changing the convention from surgery count to exponents in reflected braid boxes may introduce signs.

After such a reduction use the original knot and original sublink of remaining circles. This is legitimate because meridional filling deletes a component and all other slopes after the transfer are expressed in the original markings. Delete any newly zero coefficient. Disjoint disks with their original three punctures are still available. In particular, if only finitely many types occur, any nonempty reduced list still having nonzero coefficients must admit (1) or (2), irrespective of the merging order. A claim about the *original* list's allowed transfers needs to be rechecked on the remaining sublink, where new disks or annuli could appear.

### Clearing the disks

Use the zero framing to give the annulus boundary collars disjoint from the interiors of the disks. Elsewhere arrange transverse intersection loops and minimize their number over such annuli for its fixed end circles. If a loop is inessential in the annulus, take such a loop innermost there. Its annulus disk has interior missing every $D_i$. The subdisk it cuts off on its corresponding $D_i$ has either zero or two punctures by parity, since adjoining the annulus disk gives a sphere. Two permits replacing that subdisk by the annulus disk to give (1). For zero punctures choose an innermost intersection on the empty subdisk. This loop is inessential on the annulus because essential loops have nonzero linking with $J$. Replacing its annulus disk by the empty innermost disk and pushing off contradicts minimality.

Each remaining loop is essential, hence has odd linking with $J$ and encloses one or three punctures. If any encloses one, take an innermost one on that crossing disk. Its subdisk has interior missing the annulus, so adjoining the subannulus to either end gives (1). Thus all enclose all three punctures. List labels along the annulus including its ends and choose consecutive different labels. Attach the two outer collars of the corresponding disks to the intervening subannulus, pushing each collar slightly off its disk on the side from which the subannulus approaches. The collars have no punctures, lie on two distinct disks, and the subannulus interior misses every disk. This gives the required pair and annulus with interior clear of all disks. In particular, if a path from near one face of one of the two disks to near its opposite face can be found along the knot arcs and the *other* disks, avoiding both selected disks except for the two endpoints, and the used arcs have no interior intersection with the two disks, this annulus is impossible. The capped sphere would separate the two face germs.

## Long fillings in the absence of these reductions

### Before filling

The augmented link $J\cup\bigcup C_i$ is nonsplit by nonzero linking with $J$. Its exterior is irreducible with incompressible boundary. The Hopf case when $s=1$ would give (1). Take the torus JSJ decomposition. It is a tree, since every such torus separates in $S^3$. Each piece is either hyperbolic in its interior or Seifert with planar orientable base and boundary count plus genuine cone count at least three. No solid torus or torus product occurs. Seifert fibrations are unique up to isotopy, and adjacent Seifert fibers are transverse on the shared torus.

For these facts and the next slope assertion, use [Budney, Propositions 2.4, 3.3, 3.7, 3.8 and Corollary 3.4](https://arxiv.org/pdf/math/0506523#page=6). Each piece is re-embedded as a link exterior preserving the external peripheral curves. At an actual link boundary, its preferred longitude also agrees. Indeed attach all complementary regions other than the region of that boundary. On first homology this quotients by their external slopes, since the homology of each complementary solid torus or knot exterior is generated by boundary images with exactly this kernel. The kernel from the selected boundary into the resulting homology gives the preferred longitude, hence is unchanged. In the non-keychain Seifert link list all fiber slopes are finite nonzero. In a keychain the fiber is a meridian on the central component and the preferred longitude on every key, by viewing the keys as parallel product cores in the complement of the central circle.

A Seifert piece having a crossing boundary with fiber $\lambda_i$ must therefore be a keychain. It has **no other actual link boundary**. To see this, a second crossing key gives (2) by a vertical annulus extended to the circles. A central knot boundary gives a vertical annulus to a meridian of $J$, which caps to (1). All remaining actual boundaries are excluded by homology of the full exterior. In its basis of actual meridians one has
$$
  [\lambda_i]=\ell_i[\mu_J],\qquad
  [\lambda_J]=\sum_k\ell_k[\mu_k].
$$
The first nonzero class is neither a crossing meridian nor the second class up to sign. This excludes a central crossing boundary and a key $J$. The argument works without change at linking number three.

### Fill and identify the pieces

Any hyperbolic piece with filled cusps has long slopes on every filled cusp. It remains hyperbolic with the filling cores the shortest geodesics for large counts by [Futer–Purcell–Schleimer, Theorem 7.28](https://arxiv.org/pdf/1907.13502#page=49). There are finitely many cusps and the original systole is positive. A Seifert piece with no longitudinal crossing fiber acquires cone orders
$$
  |q_i-p_i n a_i|\longrightarrow\infty
  \qquad(f_i=p_i\mu_i+q_i\lambda_i,\ p_i\ne0).
$$
At least one boundary remains, either a tree edge or the knot boundary, and boundary plus cone count is preserved. These pieces retain incompressible boundary and unique fibration. The new large cone orders exclude a disk with two order-two cone points.

On a keychain carrying a single crossing key as above, filling caps one boundary of the planar base without adding an exceptional fiber. Every remaining boundary is internal. In fixed product coordinates let $f$ be the fiber and $s_j$ coherent oriented section boundaries. With the filled boundary indexed by $0$, its relation is $s_0+(c+\epsilon n a_i) f=0$ with $\epsilon=\pm1$ and constant integral $c$. Thus
$$
   \sum_{j>0}s_j=(c+\epsilon n a_i) f .
$$
At least two boundaries remain. With three or more the piece survives. With two the result is a torus product and can be collapsed into the gluing map, changing it by the corresponding power of a twist about the fiber.

Collapse every maximal chain of the latter products. It has two surviving endpoints as no product includes the actual knot boundary. Transport the fiber lines to a common torus using the fixed parts of the gluings and product identifications. Consecutive lines, including any Seifert endpoint fiber lines, are transverse by the original JSJ condition. For a hyperbolic endpoint choose any primitive test line transverse to the neighboring product fiber in the fixed marking. With $v_0,v_{h+1}$ the endpoint vectors and $v_j$ the intervening fiber vectors, the determinant measuring the resulting intersection is, up to fixed signs and transports,
$$
 \det\big(v_0,\ (I+k_1N_1)\cdots(I+k_hN_h) v_{h+1}\big),\qquad
 N_j w=\det(v_j,w)v_j .
$$
Here $k_j=c_j\pm n a_{i_j}$ with fixed constants. The coefficient of $k_1\cdots k_h$ is $\prod_{j=0}^{h}\det(v_j,v_{j+1})\ne0$. Every lower monomial divided by the full product tends to zero whenever all absolute counts diverge, with no relative growth condition. Thus the intersection tends to infinity in absolute value. In particular two surviving Seifert pieces never merge across such a chain for large counts.

All surviving boundaries are incompressible and all surviving pieces are irreducible and nonproduct. The remaining gluings between Seifert pieces have distinct fiber slopes. Hence this is the JSJ splitting by the gluing criterion (compare [Lackenby, proof of Theorem 6.1](https://arxiv.org/pdf/1707.00457#page=11)). Both a single surviving piece and a contraction producing no collapsed chains are covered.

### Detecting the parameter

If any hyperbolic piece has a filled cusp, a fixed homeomorphism type imposes only boundedly many long slope tuples. In detail the labeled piece can be sent to one of finitely many JSJ vertices, and for distinct tuples on the same piece [Futer–Purcell–Schleimer, Theorem 7.29](https://arxiv.org/pdf/1907.13502#page=50) recovers the slopes up to its original finite isometry group. Hence only boundedly many $n$ occur. If some new cone order grows, the finite list of cone orders of the fixed output likewise leaves only boundedly many solutions of the nonconstant absolute linear formula. The list length is bounded by the fixed decomposition size, independent of the type.

Suppose all variation is on the crossing keys. For any collapsed chain, the determinant above is now a nonconstant polynomial in $n$ of degree $h$. Its absolute value is determined up to finitely many choices on a given homeomorphism type. Indeed a Seifert endpoint has unique fiber line, while an unfilled hyperbolic endpoint has only finitely many peripheral actions by rigidity. These finite choices are uniformly bounded by the graph size and the isometry groups of the fixed hyperbolic pieces. For each possible value there are at most $2h$ possible parameters. With arbitrary counts one needs only divergence of the determinant to exclude any one type recurring indefinitely.

Finally suppose no chain collapses. All gluing maps are fixed. On every internal boundary the peripheral comparison maps between two homeomorphic outputs have finitely many choices, uniformly after fixing a tree identification. At a hyperbolic end this follows by rigidity. On a Seifert–Seifert edge it follows because both fiber lines must be taken to their specified transverse image lines, and primitive vectors have just two sign choices per line. At a surviving piece with a crossing key all its remaining boundaries are internal, so pass to one class of the finite comparisons with a fixed representative. Between any two parameters in this class all its boundary actions are identity in the original markings. The displayed section relation then implies equal parameters since $f$ has infinite order in the piece. This also excludes divergence of an arbitrary individual count on this piece.

Thus every sufficiently long output has bounded multiplicity on the line. The omitted short parameters are a fixed finite set.

## Jones application

If all the outputs on this line are units, their bridge numbers are bounded by a fixed presentation with the twists in braid boxes. Therefore by [Schubert's formulas, recalled by Schultens](https://www.math.ucdavis.edu/~jcs/pubs/satelliteknots.pdf#page=9), the number of nontrivial prime factors is bounded and each has bounded bridge number. The factors all have Jones polynomial one by multiplicativity, value and first derivative at one. The long line consequently gives infinitely many prime units of bounded bridge number. If there are at most $t$ nontrivial prime factors in the chosen presentation, the order $N$ output types through $|n|\le N$ require $\gg N^{1/t}$ distinct prime factors among them. This last bound counts factors of the outputs and does not by itself bound crossing numbers of the factors.

## Independent counts and prime factor diagrams

The following upgrade uses the chain argument in [Detection 4, §2, Recovering a chain of products](../../Detection_4/02-filling.tex#L134). The long-tuple threshold and multiplicity constant throughout may depend on the entire fixed augmented link.

**Claim.** Under the same two exclusions, the map from independent integer tuples $m=(m_i)$ to knot types by slopes $\mu_i+m_i\lambda_i$ has bounded multiplicity on $\min_i|m_i|\ge L$ for some $L$. Every prime factor of such a knot has a diagram of crossing cost at most
$$
      c_0 +6\sum_i |m_i|.
$$
In fact all the diagrams together can be taken with that cost. This linear cost uses exactly three punctures per crossing disk.

**Proof.** Replace $n a_i$ above by $m_i$. All the piece and gluing descriptions still hold. In the contracted-edge test put all constant transports into the identifications between tori, making each variable part $T_{v_j}^{k_j}$, $k_j=\pm m_{i_j}$, a primitive twist in an integral slope chart. Write $W$ for their product in the previous order. Choose small closed intervals $I_j$ about the successive lines $v_j$ on $\mathbb{RP}^1$, including the endpoint lines. Require consecutive intervals disjoint and require $I_{j+1}$ to have width strictly less than one in a chart sending the primitive direction $v_j$ to infinity by a unimodular basis change. There the twist about $v_j$ acts by unit translation. These are finitely many open size conditions satisfied after shrinking. Only successive lines must differ. Large absolute powers of the twist about $v_j$ send $I_{j+1}$ into $I_j$, uniformly in both signs. Hence $Wv_{h+1}\in I_1$. Its orbit under the left endpoint twist meets $I_1$ just once. This point determines $k_1$ because distinct integral translates of $I_2$ by $T_{v_1}$ are disjoint. Apply the inverse and repeat to recover every $k_j$.

For a fixed output choose oriented homeomorphisms to a representative, partition first by their tree identifications, and compare within each class. On filled hyperbolic pieces use [Futer–Purcell–Schleimer, Theorems 7.28–29](https://arxiv.org/pdf/1907.13502#page=49) and rigidity as above. For precision, rigidity supplies an isometry inducing the same peripheral actions since a cusp subgroup is abelian and self-normalizing. The isometry preserves the set of shortest filling geodesics of the prescribed cardinality even if the two slope tuples coincide. Drilling gives an identification by a self-homeomorphism of the original hyperbolic piece, whose peripheral actions form a fixed finite list. Partition by these actions, also on untouched hyperbolic pieces. This fixes all hyperbolic counts and makes all remaining hyperbolic boundary actions trivial when comparing within a subclass. Partition also by which cone orders come from the nonlongitudinal Seifert fillings, and the at most two counts per assignment. These partitions have bounded total size independent of output.

A labeled Seifert endpoint comparison fixes its primitive fiber line, acts with determinant one and hence is projectively a power of the endpoint twist. The corresponding hyperbolic actions are trivial. Thus comparing two outputs in one subclass gives equality of $Wv_{h+1}$ up to the left endpoint twist, and recovers every contracted count. The surviving single-key counts are determined by their section relations, as in the line argument. More explicitly all gluing actions now coincide, and on an internal torus the comparison preserves both primitive transverse fiber lines, hence acts by $\pm I$, or is the identity if a neighbor is hyperbolic. At each surviving single-key product the signs agree because all boundary fibers map to the same infinite-order class there. The section equation then gives equal counts. This proves bounded multiplicity.

For the cost claim, the knot boundary belongs to a surviving root piece, and its meridian is the original one (surgeries are twists supported away from the knot boundary as a marked slope). By [Budney, Theorem 4.18 and Corollary 4.19](https://arxiv.org/pdf/math/0506523#page=20) the long output is composite exactly when this root is Seifert with meridional fiber. If so the original root is a keychain with the knot central. It carries no crossing key by (1). Follow the branch construction of [Detection 4](../../Detection_4/02-filling.tex#L298). Disjoint outer-to-outer arcs in the planar base cut off one annulus at each inner boundary. Their vertical annuli cap by meridian disks of the knot to spheres each meeting it twice. Each branch ball contains one knot arc whose trivial closure has as exterior that branch plus a torus collar, with meridian the transported root fiber. The remaining central arc system closes to the unknot since the leftover base disk gives a solid torus. In each long filling the first surviving branch vertex is hyperbolic or has its fiber transverse to this meridian, including across collapsed chains. Thus each closed branch gives one nontrivial prime by incompressibility and the same root criterion.

The original crossing circles are disjoint from these spheres. Clear the original disks of their intersection loops with the spheres. On any sphere with intersections some innermost cap has at most one knot puncture, since there are at least two such caps with disjoint interiors counting both sides of a single loop. Its interior misses all disks. Replace the corresponding crossing subdisk by this cap pushed slightly toward the retained collar. Puncture parity is the same by closing to a sphere. Hence punctures do not increase, disjointness persists and intersections decrease. By (1) every disk still has exactly three punctures at the end. It therefore lies in a branch and there specifies the same surgery framing. In fixed diagrams expose small product balls about these disks, routing their ends at fixed cost. Full twists of three strands cost $6|m_i|$ crossings. The same calculation applies without splitting if the output is prime. This proves the total estimate.

Consequently if the reduced family contains $s$ independent parameters with disjoint nonempty blocks of equal or opposite copies, take all parameters in $[R,2R]$ for $R$ large. This yields $\gg R^s$ distinct output types, with factor diagrams of cost $O(R)$, where constants can depend on $s$. If the whole construction has bridge bound $B$ independent of $s$, every output has at most $B-1$ nontrivial prime factors, each of bridge at most $B$. If all outputs are units, then for each fixed $s$ there are $\gg_s N^{s/(B-1)}$ prime units through crossing number $N$ with this bridge bound. This gives growth faster than every fixed power when $s$ is arbitrary. The bound on the number of maxima does hold for adding any number of braid layers in the same finite set of cylinders, by arranging each cylinder monotonically for height and using only the fixed connecting arcs outside.

## A fixed finite list of layer choices

This check refers to [the repeated-slot argument](transfer.md), especially the simultaneous genericity test. It suffices to use a finite list of conjugators independent of $s$. Keep the prescribed prefix and a buffer of $p+6$ layers following it, each with a distinct projection variable. Here $p$ is the number of relevant slots. The remaining arbitrarily long suffix alternates the physical triples
$$
    A=(q_1,q_2,r_1),\qquad B=(q_2,r_1,r_2)
$$
for fixed distinct pairs, beginning with $A$. The last buffer layer uses the physical triple $B$. Use just two additional projection variables for the suffix, one for each of $A,B$, and repeat their chosen conjugators. Every test below concerns a stage with only initial segments of the prescribed prefix removed.

* For single sites and transfers involving different projection variables, all fresh labels for spanning the uninvolved slots and for the additional layer on the killed slot can come from the buffer, avoiding the tested labels. For two sites in one slot with different variables the inner projection can annihilate the base component as before. Only the order, variables, signs and chosen auxiliary layers enter a witness. All other exponents are set to zero. There are finitely many such tests, independent of suffix length.
* At two occurrences of the same suffix variable in different slots an independent outer variable is always available from the buffer. Thus the two-slot differentiated identity with an extra outside operator excludes the transfer. For two equal nonsuffix labels the usual argument works with buffer variables, using the outer-layer test whenever either site is not outermost. The outermost case is necessarily in the retained prefix, as long as each slot still has one prefix layer.
* The new case is equal suffix variables at different positions of the *same* slot. Here the exclusion is only for annuli with interiors disjoint from all the disks. Take the earlier of these two sites. Its immediate neighbors in the slot have the opposite physical triple type and are still present, including the last buffer site if needed. Each neighbor meets both common tracks, and the two neighbors also join along the track used by them but omitted at the chosen site. Thus a path from one disk face to the other follows a common track to the first neighbor, moves across its connected disk to the omitted track, follows this track to the second neighbor, and returns by a common track. It avoids both selected disks except at its ends and avoids the annulus by cleanliness. This contradicts the separating sphere. The conjugating braids preserve all labels by purity after accounting for any fixed transports.

Accordingly no deletion can start in the suffix. Always use the clean pair supplied by the clearing lemma, then do the same prefix reduction. The usual argument prevents loss of an entire prefix before this invariant could fail. The finite-list conclusion is useful for cost accounting but gives no uniform lower bound exponential in crossings from this proof. In particular the hyperbolic length thresholds and peripheral actions belong to a different exterior when the suffix length grows. The size of the finite partition used for multiplicity also varies with the exterior. A finite alphabet of braid blocks alone bounds neither effect.
