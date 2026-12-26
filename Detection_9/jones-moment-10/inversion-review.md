# Review of the marked two-string family

**Verdict.** The construction in [inversion.md](inversion.md) supplies the probes in [universal.md](universal.md). The marked cap slope is meridional. The claimed rate for individual probes, $\gamma=0.4035259282\ldots$, also follows. It is a lower bound per crossing in a diagram of one probe. Passing to stacks or repeated slots requires a separate scaling of the crossing budget.

I used the baseline of [target.md](target.md), revision 9886e08473f894aaa4a4941c458e15037a510631 and the local notes. I was given the half-period translation, the two shears and the proposed quotient tracks. I reconstructed the end balls, the braid box and a binary family before reading the signed-word proof. The sections below distinguish the existence argument from the sharper enumeration.

## A subfamily sufficient for the geometric assertion

Write $U(x,y)=(x+y,y)$ and $L(x,y)=(x,y+2x)$. Transport bottom to top by
$$
 M=L U^{b_1} L U^{b_2}\cdots L U^{b_n},\qquad b_j\in\{2,3\}.
$$
The top cap disks have horizontal separating slope and the bottom ones vertical. In top coordinates the latter slope has primitive vector $(q,p)=M(0,1)$. Interchanging coordinates takes the top slope to $\infty$ and the other one to $q/p$ in [Ohtsuki–Riley–Sakuma, §3](https://arxiv.org/pdf/0904.1856#page=7), whose integer lattice is obtained by rescaling our half-lattice. Interchanging coordinates can reflect the knot, which is immaterial for the count.

Acting on $y/x$ by one pair $LU^b$ gives $2+1/(b+x/y)$. Hence
$$
 \frac pq=2+\cfrac1{b_1+\cfrac1{2+\cfrac1{b_2+\cdots}}}
$$
with the final entries $2,b_n$. This regular continued fraction has a unique expansion ending in an entry at least two. The lower coordinate stays odd under $U,L$, so the link is a knot. Since $p/q>2$ is nonintegral, $1<q<p/2$. Thus $q\not\equiv \pm1\bmod p$, the exact [hyperbolicity criterion of Akiyoshi et al., p. 3](https://arxiv.org/pdf/2001.09564#page=3). By [Schubert's classification in Ohtsuki–Riley–Sakuma, Theorem 3.1](https://arxiv.org/pdf/0904.1856#page=9), an unoriented knot type allowing reflections has fixed $p$ and at most the four classes $\pm q^{\pm1}\bmod p$. By [Gordon–Luecke, Knots are determined by their complements](https://doi.org/10.2307/1990979), homeomorphic exteriors imply equivalence by a homeomorphism of pairs. Thus we get at least $2^n/4$ different exterior types, even allowing orientation reversal.

## The branch set and the cap slope

On the pillowcase $(\mathbb R^2/\mathbb Z^2)/\{\pm1\}$ the half-translation $R$ by $(1/2,0)$ has fixed points $(1/4,j/2)$, $j=0,1$, taken modulo sign. It commutes with both shears, fixes each horizontal cap setwise reversing it, and exchanges the vertical caps. Use the conical extension on the end balls and push in the caps with symmetric depths. At the midpoint of each horizontal cap the fixed arc is transverse to the cap. These are the only two points of the knot on the axis. In each end ball the quotient fixed arc is an unknotted diameter, since it is the cone on two distinct boundary points on the quotient sphere. The middle pieces are products with boundary transport. After forgetting the knot they are collars of the two-point sphere, so the quotient fixed circle is a union of two trivial proper arcs across a sphere. This is an unknot, independently of the permutation of its two tracks.

The map $(x,y)\mapsto(2x,y)=(X,Y)$ modulo the lattice and sign realizes the quotient by $R$. The topological sphere downstairs has the two knot points $Q_j=(0,j/2)$ and branch points $F_j=(1/2,j/2)$. The induced maps
$$
     \bar U(X,Y)=(X+2Y,Y),\qquad \bar L(X,Y)=(X,Y+X)
$$
fix each $Q_j$, and preserve $\{F_0,F_1\}$. The knot projects to an arc $A$ whose two upper ends lie on the branch circle. The two upper segments are disjoint stubs starting at the $Q_j$ on the top sphere. A single boundary-parallel arc joins the two vertical legs below. Indeed the bottom caps have disjoint equivariant parallelism disks exchanged by $R$, and one of these disks maps homeomorphically to the required disk.

Take a thin regular neighborhood $D$ of $A$, with two small terminal balls each containing one short straight branch segment. The two branch segments in $D$ are disjoint trivial caps supported in the two terminal patches of $\partial D$. The preimage of $D$ consists of two tubes along the interior of $A$, joined by a ball over each terminal ball. Locally the double cover near an endpoint is a half-turn quotient about an axis normal to the lifted knot. In particular the lift is a tubular neighborhood with the original knot as core. **A transverse disk across the middle of $D$ misses the branch set and separates the two short caps.** Each of its two lifts cuts a tube in a meridian disk. Thus the boundary of this separating disk gives precisely the meridional filling slope, with no appeal to uniqueness of $S^3$ surgery.

The complementary ball contains the two remaining arcs of the branch unknot. They run between the two patches, and the two possible matchings are exchanged by a half twist in one patch. This twist extends over the cap and preserves its disk slope. Unknot closure already excludes local knots by connected sum. A disk separating the two strands would lift to compressing disks on the torus boundary of the hyperbolic exterior.

## Cost after drilling

To obtain linear cost without a precise constant, isotope each quotient generator from the identity keeping the $Q_j$ fixed. This is possible because an orientation-preserving homeomorphism of a sphere fixing two points can be isotoped to fix a connecting arc pointwise, then cut open and isotoped by the disk Alexander trick. Track the unordered pair of $F$ points. Each generator gives a fixed two-strand annular braid. The coordinate change $(z,t)\mapsto(h_t(z),t)$ from the identity to the gluing map gives exactly the product cylinder with this moving pair and stationary legs. Concatenation stacks the same blocks since every endpoint map preserves the unordered $F$ pair. For finitely many choices the leg tubes can be chosen uniformly thin. The argument concerns the quotient before deletion of the tubes. Their sides have no prescribed framing.

Here is the check that the annular braid gives an ordinary fixed braid box in the marked ball.

* In the bottom ball straighten the quotient cup to the core of $D^2\times I$. After drilling, a radial section is a rectangle. Its three sides inherited from the original sphere form one boundary interval. Reparametrize the rectangle by a disk homeomorphism taking this interval to the upper edge. Rotating around the core, one gets an annulus times an interval with the incident annulus as its top. An arbitrary fixed identification on that top extends by product. The branch arc in this piece stays fixed.
* The top ball with its two stubs drilled is still a ball. Each stub gives a boundary indentation, and the two remaining patches in its boundary complementary to the attaching annulus are disks, each containing two branch marks. Use a solid cylinder with the attaching annulus concentric in the lower face. One patch is the central disk and the other the rest of the boundary. The specified identification extends over the ball. Put the variable annular cylinder underneath, then the fixed bottom annular piece.
* The missing central cylinder now meets the ball along the union of its upper disk and its side annulus. This union is a disk. Adding the cylinder along it with two vertical continuations of the central marks is a collar enlargement. For an explicit product structure, fix a smaller concentric cylinder enclosing both continuations. In the surrounding radial rectangle, reparametrize the top and outer side together as the top, leaving the inner side unchanged and subdividing the bottom edge to provide the new outer side and bottom. The product stays literal by the marks. This carries the old cap to the patch of the two new endpoints, up to isotopy. In particular filling this geometric hole does not undo the drilling of the quotient arc.

The moving pair now shares a four-strand braid box with two straight strands. Only the fixed end pieces and a possible fixed correction of the marking need height extrema. Arbitrary fixed re-markings can be realized outside the box. The same diagrams consequently work in finitely many slots with a uniform height bound.

For the exact costs in [inversion.md](inversion.md), the horizontal cylinder $0<Y<1/2$ exhibits $\bar U$ as a single full twist, since its angular displacement increases from zero to one turn. The vertical cylinder $0<X<1/2$ exhibits $\bar L$ as a half twist, since it has zero displacement at the $Q$ seam and half a turn at the $F$ seam. After making the displacement constant near each seam its square is a single twist about the two-$F$ disk, whose relative mapping class group is the two-strand braid group. The circles $Y=1/4$ and $X=1/4$ meet twice in the pillowcase and cut off four singly marked complementary disks. This last fact permits a **simultaneous** chart with $Q_0$ central, $Q_1$ at infinity, and $F_0,F_1$ on one ray at increasing radii. Match the two-circle graphs and extend across the four marked disks. The first motion rotates $F_0$ once around the central bore and stays inside the radius of $F_1$. The second exchanges the two outer marks in a disk disjoint from the bore. Project onto the ray and height, with distinct central real coordinates. The first motion crosses each stationary strand twice and the second has one outer crossing. Inverse motions have the same costs. This proves the $4,1$ weights and the bound $13n+O(1)$ for the binary family.

## Signed enumeration

I also checked the stronger family $L^{a_1}U^{b_1}\cdots L^{a_s}U^{b_s}$ with the restrictions in [inversion.md](inversion.md). For $t_s=2a_s+1/b_s$ and the earlier tails $t_j=2a_j+1/w_j$, $w_j=b_j+1/t_{j+1}$, put $w_s=b_s$. The sign rules exactly handle the two cases which could prevent strict rounding. If $|b_j|=1$ then $1/t_{j+1}$ reinforces $b_j$, so $|w_j|>1$. If $|a_j|=1$ then $1/w_j$ reinforces $2a_j$, so $|t_j|>2$. For larger absolute coefficients the same strict bounds follow by the triangle inequality. The inverse operations are rounding $t_j$ to the nearest even integer, inverting the remainder, then rounding $w_j$ to the nearest integer. Only the final $w_j$ is integral. There are no ties. This gives injectivity for signed fractions, and the interval $-p/2<q<p/2$ still meets each residue class at most once.

The sign of the first coefficient contributes two choices. Each nonfinal coefficient of magnitude one permits one next sign, and larger magnitudes permit two. With $A=z(1+z)/(1-z)$ and $B=z^4(1+z^4)/(1-z^4)$ this gives
$$
 \sum_{s\ge1} 2(AB)^{s-1}A\frac{z^8}{1-z^4}.
$$
The unique positive root $r<1$ of $AB=1$ is simple and dominant. Equality in the triangle inequality on $|z|=r$ forces terms of degrees five and six to agree in argument, hence $z=r$. The numerator at $r$ is positive. The coefficient of cost $w$ is therefore asymptotic to a positive constant times $r^{-w}$. The fixed end cost and multiplicity at most four preserve the exponential rate. Running the supplied `python3 -IB jones-moment-10/ex10_inversion.py` gave 19,942 words and 9,817 unoriented classes through cost 30, $r=0.6679607074962346$, and $-\log r=0.4035259282889421$.

This verifies the geometric input only. Neither this family nor the count imposes a Jones-polynomial condition on the output of a general exterior.
