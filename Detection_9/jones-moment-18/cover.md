# Prime rational closures of a cut of any knot

This is a candidate for [Note 18](target.md), based on the stacking construction in [Note 10](../jones-moment-10/composition.tex#L357), the slope conventions of [Note 17](../jones-moment-17/curvature17.tex#L98) and the tangles $D_j$ in [sparse.md](sparse.md). The population here consists of cuts of one prescribed knot and their competing rational closures. The conclusions apply whether or not the prescribed knot has Jones polynomial one.

For a two-string tangle $A$ write $X_A$ for its double branched cover. Write $M_K=\Sigma_2(K)$ and $\mathcal V(M)=v_3\|M,\partial M\|$ as in [Note 17, §16](../jones-moment-17/curvature17.tex#L771). Thus volume counts the hyperbolic JSJ pieces with multiplicity, in curvature $-1$. All homology groups below use integral coefficients unless indicated. The cap $E$ joins the top two points and the bottom two points. The vertical trace uses $I$. We also use $E,I$ for their slopes on the covering torus. They have distance one. Rational fillings up to equivalence relative to the boundary correspond bijectively to slopes, with the slope given by the meridian of the rational tangle cover. See [Sikora, §§2.1–2.2](https://arxiv.org/pdf/2005.08162#page=4) for the conventions up to a change of basis.

## Statement

Fix a tangle $H$ of [Note 10, Lemma on the two-bridge construction](../jones-moment-10/composition.tex#L357), with unknot cap and hyperbolic cover of volume $v_H>0$. For **every** oriented classical knot $K$ there is a tangle $T$ with cap $K$. For $m\ge1$ use
$$
 S=T(D_3 H)^m L,
$$
where $L$ can be empty, one more tangle from that lemma, or such a tangle stacked with its diagrammatic mirror. We may also insert vertical braids and any $D_j$ with $j\in\mathbb Z$. Then the following hold.

* The cap of $S$ is $K$. The open cover $X_S$ is irreducible with incompressible boundary. **Every** other rational filling gives an irreducible double cover of volume
  $$
  \mathcal V(X_S)\ \ge\ \mathcal V(M_K)+m v_H .
  $$
  In particular every knot so obtained is a nontrivial prime different from $K$, even up to reflection.
* Take the additional tangle in $L$ from the exponential family of [Note 10](../jones-moment-10/composition.tex#L498). For each length $\ell\ge1$ it supplies at least $2^\ell/4$ choices with at most $10\ell+O(1)$ crossings apiece before doubling. Different choices give nonhomeomorphic **open** covers even forgetting the markings and allowing reflection. No noncap filling for one choice has cover homeomorphic to any noncap filling for another. This remains true if the inserted braids and $D_j$ depend on the choice.
* There is a strengthened choice of $T$ and of markings on the stacks giving the following additional property. For every integer $n$, the filling of slope $E+nI$ is a knot with the same determinant as $K$. Its double cover has the same first homology and torsion linking pairing as $M_K$. For $n=\pm2$ the knot is at Gordian distance exactly one from $K$. The total crossing cost for the normalized stack with the paired choice of $L$ and no extra variable insertions is $O(c(K)+m+\ell+|n|)$ with an absolute constant. We give first a cable construction for fixed $K$, then a version with this uniform cost.

Taking $\ell$ a small positive multiple of $m$ gives exponentially many examples at linear cost. In particular the *same* fixed $K$ has exponentially many distinct prime neighbors of the same determinant by a single crossing change. The proof below does not need a lower bound for the crossing number of any of those neighbors to count them.

## A crossing for each prime summand

Let $P$ be a nontrivial prime factor of $K$, taken with multiplicity. Its double cover $M_P$ is irreducible by [Hillman, §16.3](https://msp.org/gtm/2002/05/gtm-2002-05-003p.pdf#page=46). Its fundamental group is nontrivial by [the branched covering theorem](https://arxiv.org/pdf/2002.00564#page=29) and the Poincaré theorem. Consider
$$
 \Gamma=\pi_1(S^3\setminus P)/\langle\!\langle\mu^2\rangle\!\rangle,
$$
where $\mu$ is a meridian. The kernel of parity $\Gamma\to\mathbb Z/2$ identifies with $\pi_1(M_P)$. Indeed one first takes the even subgroup, then kills the lifted meridian $\mu^2$ by filling. Its normal closure in the even subgroup already contains all conjugates by odd elements, which can be written as an even element times $\mu$.

In any diagram some crossing has distinct over and incoming under Wirtinger images in $\Gamma$. Otherwise the crossing relations make the outgoing under image equal as well at every crossing, and all generators coincide. This would give $\Gamma=\mathbb Z/2$. The two meridians at the selected crossing can use a common path from above to the crossing ball, followed by paths inside it. Indeed the usual paths above the diagram can be moved freely in the upper half-space, taking the under meridian just short of the crossing. Their product is a nonidentity even element since the generators are involutions. It lifts, up to the common basing path, into the solid torus $V$ over the crossing ball. Consequently the core $C$ of $V$ represents a nontrivial element of $\pi_1(M_P)$.

Write $Y=M_P\setminus\operatorname{int}V$. Every sphere in $Y$ bounds a ball in $M_P$ which cannot contain $C$, so $Y$ is irreducible. If its torus boundary compresses, it is a solid torus, by compressing to a sphere and using irreducibility. In that case the distance between its meridian and the meridian of $V$ equals $|H_1(M_P)|=\det P$ by the genus-one gluing calculation. This distance exceeds one since distance one would give $S^3$. The determinant and homology identities used here, including the case of links of determinant zero, are given by [Lickorish and Millett, pp. 349–350](https://web.math.ucsb.edu/~millett/Papers/1986Millett6LickorishCommMathHelv.pdf#page=2).

Remove the selected crossing ball and absorb its one half twist into the marking of the complementary tangle $T_P$ so that its $E$-filling restores $P$. This costs $O(1)$ beyond a minimum diagram, by drawing the complementary disk on the projection sphere as the tangle disk. Stack the $T_P$ to make $T$, using $I$ for the unknot. Each intervening two-point disk completes to a connected-sum sphere after capping. Thus the cap is $K$, with no circles created inside the stack. One can arrange the orientations of the prime factors independently by interchanging the two leads at a cap if necessary, using a half twist preserving that cap. The cost bound follows from [Lackenby, Theorem 1.1](https://arxiv.org/pdf/0805.4706#page=1), which gives $\sum_P c(P)\le152c(K)$.

## The cover of a stack

For any $r$ factors the double cover consists of the $r$ tangle covers attached to
$$
 (\text{disk with }r\text{ open disks removed})\times S^1 .
$$
On every incident torus, including the outer one, the circle has slope $E$ in its own marking. Indeed the two-point joining disks lift to annuli with core the lift of an arc connecting the pair of leads, which gives the cap slope. Thicken the boundary tori together with these annuli. Transverse to the circles this joins $r$ annuli by $r-1$ bands in a chain, giving the displayed planar surface. Orient the circle factors successively along the chain. The circle bundle is trivial since the base has boundary. This is the [annulus description of Note 10](../jones-moment-10/composition.tex#L568).

For $D_j=S_{\rm rot}((S_{\rm rot}U^j)(S_{\rm rot}U^{1-j}))$ use this description **before** the outer quarter turn $S_{\rm rot}$. Each rotated braid covers a solid torus. The distance of its meridian from the inner cap slope is the absolute braid exponent, since after undoing the turn this filling is the two-braid trace, whose double cover has homology order the absolute exponent, infinite at exponent zero. Equivalently the braid meridian is obtained by that many Dehn twists from the $I$ slope about $E$. Thus for $j=3$ the connector fills to a Seifert space over the disk with cone orders $3,2$. It is irreducible with incompressible boundary. Its regular fiber becomes the $I$ slope after the outer turn, at distance one from the **new** $E$. The same proof gives orders $|j|,|1-j|$ whenever both exceed one. When one is one and the other two the result is a solid torus. For $j=0,1$ the inner stack is a cup-cap next to a single crossing, which reduces to the cup-cap by a curl, so the turned tangle is $I$. All the $D_j$ have unknot cap by [the two-braid calculation](sparse.md). Thus in every solid-torus case the outer cap distance is one, as it is for a vertical braid.

Apply the connector description to the whole stack, listing the $T_P$ separately. Absorb the solid-torus factors first. Each meridian has positive distance from the fiber, so the fibration extends with the corresponding cone order, omitting orders one. Any noncap outer filling does exactly the same with order $\Delta(E,W)$ for its slope $W$. At least $2m$ boundary components remain on the base for the $D_3$ and $H$ factors. This planar Seifert space is irreducible with incompressible boundary. These elementary Seifert facts also follow by taking a torsion-free finite cover of the base orbifold with boundary and passing to a product with the circle. A disk with two orders at least two lifts to a surface other than a disk. In the case of an annulus with no cone points the connector is just a torus product and can be suppressed.

All other factors attach along incompressible tori of irreducible pieces. The resulting manifold is irreducible, the seams are incompressible, and the outer torus in the unfilled case stays incompressible. These are the usual innermost-circle gluing arguments. The multiset of unoriented hyperbolic JSJ pieces of the resulting manifold, filled or open, is exactly
$$
 \bigsqcup_P\mathcal H(X_{T_P})
 \ \sqcup\ m\{X_H\}\ \sqcup\ \mathcal H_L ,
 \tag{1}
$$
where $\mathcal H$ denotes that multiset and $\mathcal H_L$ consists of zero, one or two copies of the additional hyperbolic exterior. To see this, refine each constituent by its JSJ family. In reducing the resulting torus decomposition one suppresses product collars and joins adjacent Seifert regions when their fibrations match. Hyperbolic pieces persist because they are atoroidal, non-Seifert and have incompressible boundary. Equivalently, split off the listed hyperbolic pieces, use minimal JSJ families on the intervening graph manifolds, collapse torus products, and apply the [JSJ criterion and uniqueness, Aschenbrenner–Friedl–Wilton, Proposition 1.9 and Theorem 1.14](https://arxiv.org/pdf/1205.0202#page=11). Here an intervening product between two hyperbolic pieces leaves a single seam. There is no assertion that every Seifert seam survives.

Formula (1) proves the count by multiset cancellation, even if an exterior repeats in the fixed part. Homeomorphisms of the unmarked tangles lift since meridians determine the branched double cover. It also gives the exact common volume
$$
 \sum_P\mathcal V(X_{T_P})+m v_H+\sum_{Z\in\mathcal H_L}\mathcal V(Z).
$$
Each $X_{T_P}$ fills to $M_P$, so [Dehn filling monotonicity](https://arxiv.org/pdf/1305.2612#page=5) and connected sum additivity give the asserted lower bound. An irreducible cover of positive volume cannot come from the unknot or a composite knot. A connected sum lifts to a connected sum, and each nontrivial knot has cover different from $S^3$. This proves the first two assertions, including the small case $m=1$.

## Preserving homology under one crossing change

For this refinement fix $K$. We replace the prime factor cuts when necessary so that each lifted core is **nullhomologous** and its exterior is irreducible with incompressible boundary. Put $D=|H_1(M_P)|$. When $D=1$ the selected crossing already works. Otherwise use the standard model of the lifted crossing solid torus
$$
 V=S^1\times D^2,\qquad \tau(z,w)=(\bar z,\bar w).
$$
Indeed its quotient is the trivial two-arc ball up to marking. One can see this by writing the disk as a rectangle with conjugation reflecting one coordinate. The quotient of the resulting annulus in the other two coordinates by the half turn is a disk branched at two points. Taking the product with the remaining interval gives the ball. A rational crossing changes only its marking.

Use longitude and meridian $\lambda,\mu$ of this product. At fixed $0<\rho<1$ take the invariant cable
$$
 C'(u)=(e^{iDu},\rho e^{ibu}),\qquad b\in\{1,-1\}.
$$
If $Y$ is a solid torus its meridian is $D\lambda+t\mu$ up to sign. Choose $b\ne t$ in that case. The cable represents $D[C]=0$ in $H_1(M_P)$. Its exterior inside $V$ fibers over an annulus with one cone of order $D$, by the circle action of weights $(D,b)$ with the cable a regular orbit. If $Y$ has incompressible boundary, gluing it to this cable space gives the required exterior. If $Y$ is a solid torus, its meridian has distance $D|t-b|\ge2$ from the regular fiber. Hence the exterior is Seifert over a disk with two cone orders at least two, again as required.

The involution acts by $u\mapsto-u$ on the new circle, with precisely two fixed points and transverse tangent to the fixed axis at both. Its image is an embedded arc ending on $P$, otherwise disjoint from $P$. Take a small regular neighborhood downstairs, consisting of two balls at the ends joined by a tube along the arc. It meets $P$ in two trivial caps. Its lift consists of the two end balls connected by two tubes, a tubular neighborhood of $C'$. Thus the complementary ball again gives a cut $T_P$ with cap $P$. We make no absolute linear estimate in $c(P)$ for this modification.

For the exterior $X$ of a nullhomologous core in $M_P$, a Seifert surface gives a longitude vanishing in $H_1(X)$, and intersection with the surface splits off the meridian. Filling kills precisely this meridian. Hence
$$
 H_1(X)=\mathbb Z\langle E\rangle\oplus H_1(M_P),
 \qquad \operatorname{im} H_1(\partial X)=\mathbb Z\langle E\rangle .
$$
Choose the $I$ slope to be the longitude by a vertical twist preserving $E$. This uses that all neighbors of $E$ differ by powers of the twist about $E$. To adjust the induced orientation of any one summand after this step, rotate its ball through a half turn about the vertical axis in space. This swaps both pairs of leads, reversing the direction on the top cap relative to the rest of the stack while preserving the outside connectivity, the two slopes and the ambient orientation.

Here is the bookkeeping for the rest of the stack. In the coordinates $(a,c)=(a,A^2 b)$ of [Note 17](../jones-moment-17/curvature17.tex#L98), with $x=-A^{-4}=1$, the signed ratio $\sigma=c/a$ is defined since the cap is a knot. It adds under stacking because $d=0$, and the absolute entries are the determinants of the $E$ and $I$ fillings respectively. Thus $\sigma=0$ on the new prime factors. A factor with unknot cap has integral $\sigma$, a vertical twist adds one, and a diagrammatic mirror negates $\sigma$ by conjugation at $A^2=-i$. Mark the fixed block $D_3 H$ by a fixed vertical correction making $\sigma=0$. This costs a constant per block, keeps the cap, and leaves its through modulus unchanged. Use the variable hyperbolic tangle with its mirror, so their total $\sigma$ vanishes at no further twist cost. If extra variable $D_j$ are desired, they too can be paired with mirrors for this assertion. The mirror covers have exactly the same properties in (1).

In this normalized stack $H_1(X_S)=\mathbb Z\langle E\rangle\oplus H_1(M_K)$. Indeed the joining annuli identify the meridians up to sign in Mayer–Vietoris, and every other factor has unknot cap, so its cover is a knot exterior in $S^3$ with meridian $E$. The image of $H_1(\partial X_S)$ lies in the meridian summand. This follows also from the connector description, whose first homology is generated by the circle and the inner boundary sections, each mapped into its corresponding meridian summand. Since $\sigma=0$, the $I$ filling has infinite first homology, forcing $I$ to map to zero. Therefore **every primitive slope** $qE+pI$ gives
$$
 H_1(X_S(qE+pI))\cong H_1(M_K)\oplus\mathbb Z/q\mathbb Z .
$$
The branch set is a knot exactly for odd $q$, by the mod-two dimension formula of Lickorish and Millett. For $q=1$ inclusion identifies the torsion of $H_1(X_S)$ with the entire homology of each filling in degree one. This identification preserves linking pairings. Represent the classes by disjoint cycles in the interior and bound a multiple of the first by a two-chain already in $X_S$. Its intersection with the second cycle computes the same rational linking number modulo one in both fillings.

Choose signs of the basis so that $E+nI$ is the quarter turn of an $n$-crossing vertical braid. It costs $|n|$ crossings. For $n=\pm2$, switching either crossing gives a canceling pair and restores $E$. The volume inequality rules out equality to $K$, proving distance one. Orient the resulting knot by this crossing change. Taking one of these two choices for every stack and using (1) proves the exponential count.

## A bounded local replacement

The following alternative to the cable makes the crossing estimate uniform. Use it on **every** selected crossing, including those for $D=1$. The point is to find a fixed knot pattern of winding zero in the lifted solid torus $V$, with incompressible exterior after attaching $Y$.

Use the Whitehead link $A\cup B$ in $S^3$. Its components are unknots of linking number zero. It is the two-bridge link of fraction $8/3$ up to conventions and reflection. See [Kauffman and Lambropoulou, §8](https://homepages.math.uic.edu/~kauffman/VegasAMS.pdf#page=31). In the $[2,1,2]$ four-plat $\sigma_2^2\sigma_1^{-1}\sigma_2^2$ the middle self-crossing swaps the two oppositely oriented strands of the first component, so the two intercomponent blocks contribute opposite linking numbers. Its exterior $Z$ is hyperbolic, as in [Agol's two-cusp theorem](https://arxiv.org/pdf/0804.0043#page=1).

We need a single involution reversing **both** components. In the [pillowcase description of Note 10](../jones-moment-10/composition.tex#L365), put the upper caps along a primitive direction $u$ and the lower ones along $v$, with $|\det(u,v)|=8$. The two parallel arcs in either pair pass through the four marked half-lattice classes. Since $u$ and $v$ are primitive and the determinant is even, $u\equiv v\bmod 2$. Thus translation by $u/2$ equals translation by $v/2$ on the torus. It descends to the pillowcase, preserving each of the four arcs and swapping its ends. Extend by cones to the balls and push the arcs in equivariantly. This gives the required orientation-preserving involution. In each ball its fixed set is a trivial arc, so the quotient is $S^3$ with branch unknot.

Drill out a neighborhood of the image arc of $A$ downstairs. The complementary tangle has no local knots, since it is cut from the branch unknot. Its cover $V_0=S^3\setminus\operatorname{int}N(A)$ is a solid torus. The tangle admits a separating disk by [Bleiler, Lemma 1.2](https://msp.org/pjm/1982/100-2/pjm-v100-n2-p02-s.pdf#page=3). Each separated arc is trivial by absence of local knots. Thus the tangle is rational, so $V_0$ admits an equivariant identification with the crossing solid torus $V$, by lifting a homeomorphism of unmarked trivial tangle pairs. The image of $B$ is a knot in $V$ of winding zero. It has a Seifert surface in $V$, and its quotient is an arc meeting the branch strands only at its ends.

If $Y$ has incompressible boundary then attaching it to $Z$ gives an irreducible exterior with incompressible boundary. If $Y$ is solid we must control the filling on the $A$ cusp of $Z$. Vary the identification by a meridional twist of $V$, which commutes with the involution in the earlier coordinates by the formula $(z,w)\mapsto(z,zw)$. The meridian of $Y$ has positive distance $D$ from that of $V$, so its pullbacks to the $A$ cusp are distinct for distinct powers of this twist. Only finitely many slopes there fail to give a hyperbolic manifold with the other cusp left open, by [Sakuma, Theorem 7.1 and Example 7.3(2)](https://arxiv.org/pdf/2002.00564#page=45). If there are $b_0$ exceptions, one of the powers $0,\ldots,b_0$ works. This list is absolute. In particular for **either** type of $Y$, the boundary of the new exterior is incident to a hyperbolic JSJ piece.

As in the cable construction, remove a small ball about the quotient arc of $B$. In its complement the original diagram outside the selected crossing is left intact. The part between the two spheres is one of finitely many fixed marked shells, including the correction that sets $I$ to the Seifert longitude. That longitude comes from the chosen surface inside $V_0$, independently of the outside diagram. Each shell can be drawn around the original complementary tangle disk at fixed cost. Indeed in a product of a sphere with an interval, choose a radial segment avoiding the finite strands, remove a small tube there and use the remaining disk times interval as a collar attached at a disk. Its diagram occupies a separate box with four leads to the previous diagram. Fixed endpoint placements cost only a bounded number of additional crossings. This costs $c(P)+O(1)$ per factor. Summing as before proves the uniform estimate.

## Many fillings of one stack

There is also an elementary count allowing the determinant to vary. For any normalized stack above, start at $(p,q)=(1,1)$ and take all $r$-letter words in the positive shears $(p,q)\mapsto(p+q,q),(p,p+q)$. These are realized by single boundary half twists on the rational tangle, in the two directions with appropriate signs. The $2^r$ primitive pairs are distinct, by undoing the larger coordinate first. Each coordinate is at most the Fibonacci number $F_{r+2}$, with $F_1=F_2=1$, by bounding the sorted pair inductively. Keep a largest parity class and apply at most two more common shears to get $(0,1)$ modulo two. The resulting slopes $qE+pI$ give prime knots of determinant $q\det K$. There are at least $2^r/(3F_{r+4})$ distinct determinants by bounding the number of choices of $p$ at fixed $q$. This is exponential in the added budget $r+O(1)$.

## Interaction with the Jones estimates

Use the fixed corrected block above in [isolation.md](isolation.md) and let $h$ be its integral there. The fixed correction has through modulus one. The hyperbolic pair costs at most $20\ell+O(1)$ crossings. Thus the uniform small-linear-budget conclusion of that argument, if used with $0<\eta<h$ and $\ell=\lfloor\delta m\rfloor$ for sufficiently small $\delta>0$, gives **simultaneously for every noncap rational knot filling** $\mathcal J\ge(h-\eta)m$. This includes the same-determinant prime neighbors. It implies crossing number at least $(h-\eta)m/\log4$ and reduced mod-two Khovanov rank at least $\exp((h-\eta)m)$ for those competing knots. The topological statements above are independent of this analytic estimate.

None of these conclusions exclude a unit at the prescribed slope, or increase the number of known prime units. The original [global detection and finiteness questions](target.md) remain open.
