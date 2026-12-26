# Explorer, round 19

## Independent record before archive comparison

Starting with the local target only, I looked for a universal way to turn a hypothetical ordinary Jones unit knot into new primes. The initial idea was to cut a two-string tangle from it and insert many copies, using just the linear equation on the bracket from the known closure. Cyclic rotor arrangements do not immediately help. A stator that just caps each sector does the same after turnover. I pursued a necessary condition on general arrangements instead.

Use the reduced Kauffman bracket with unknot 1, loop factor $d=-A^2-A^{-2}$, two-strand identity $I$, top and bottom caps $E$, and $P=E/d$. The known top-bottom cap closure takes $I,P$ to 1. A tangle normalized by that closure therefore has the form
$$T(x)=P+x(I-P).$$
Suppose a fixed exterior diagram with $n$ slots yields the unit bracket for all $x$ on inserting the **same** $T(x)$, up to a fixed framing monomial. Rotations of the slots are allowed. This is what a formal proof using only one normalized closure, with a fixed output framing correction, would imply. It does not follow just from the value for a particular knot.

At $x=0$ the all-cap link has bracket a monomial times $d^n$. At $A=1$ the absolute bracket of an $l$-component link is $2^{l-1}$ by crossing switches. Thus there are $n+1$ components. At $x=1$ there is just one. The graph joining the all-cap components by the $n$ marked bands is connected since the all-identity link is connected. Hence it is a tree. Any $k$ cap replacements in the identity link give exactly $k+1$ components.

There is a further obstruction even when all copies use one variable, with no independence at distinct slots. Substitute a uniformly handed full twist power $m$ in every slot and normalize each by the cap closure, a framing monomial. This is an instance of the same $T(x)$ at every slot. All these links have determinant one. In the double branched cover of the identity link, an integral homology sphere, the $n$ slots lift to an $n$-component framed link. The infinity or cap slopes have an integral symmetric linking and framing matrix $M$. Simultaneous twists have determinant $|\det(I+2m M)|$ with one global sign convention for $m$. Consequently $M$ is nilpotent and, being real symmetric, zero. Thus **all independent** twist powers preserve determinant one, and any $k$ cap slopes mixed with arbitrary independent twists on the other slots give branched first homology free of rank $k$. This is a stronger test than just checking the determinant of the diagonal twist family in concrete examples. I will check sign conventions and compare the argument against the archive.

## Comparison and change of objective

I found the same-sign determinant argument already in [Detection 4, §2a](../../Detection_4/02a-directions.tex) for strip presentations, via the symmetric Seifert form. The quadratic proposal and two-slot linking conditions occur in [Note 16](../jones-moment-16/operation.md). The universal exterior implication, with the geometric alternative in terms of prime counts, is already substantially covered by [Note 10](../jones-moment-10/composition.tex). Thus the initial proposal alone is not an advance toward excluding finite positive $q$.

I turned to a different use of the rank. The point is to **force full rank on arbitrary prescribed cuts** and to read that rank as a lower bound on crossing costs from the ordinary Jones polynomial. Unlike the probe construction of [Note 18](../jones-moment-18/fillings18.tex), this requires no specially prepared tangle, no added nonrational boxes and no restriction on the original cut. It concerns many twists on a prescribed cut. It gives no primality or exponential growth of coefficient norms.

The target remains whether $V_K=1$ for an oriented classical knot in $S^3$ forces $K=U$, or at least whether there cannot be a finite positive number $q$ of oriented nontrivial prime units. Neither question is resolved below. The comparison is with the supplied Jones repository revision 9886e08473f894aaa4a4941c458e15037a510631 and Notes 08–18, including the frozen comparison in [Note 14](../jones-moment-14/target.md).

## Arbitrary cuts and explicit cap choices

Let $K$ be a knot of determinant one. Mark disjoint balls each meeting $K$ in $k_i$ proper arcs, and put $g=\sum_i(k_i-1)>0$. On each boundary sphere choose disjoint capping arcs pairing the ends, such that

* each cap pairs oppositely directed ends,
* the input in that ball together with those caps is one knot.

Such caps exist. Cycle the arcs in the input, joining each outgoing end to the next incoming end. Any matching can be drawn by disjoint arcs on a sphere. Designate one omitted cap on each sphere. On each of the other $g$ caps, put a two-strand twist site in the collar. Thus a full twist is the square of the half twist along that cap. Use the same handed convention at all sites. The two strands are antiparallel. The result at independent full twist powers $\mathbf j$ is $K(\mathbf j)$, with $K(0)=K$. Write $K_j$ for the common power $j$ at every site. The cut, inputs and exterior at power zero stay fixed, even when we change the system of caps.

**Theorem 1.** For every such marked cut there are $g+1$ explicit choices of caps retaining the original endpoint pairs, at least one of which has all of the following properties.

1. As $\min_i |j_i|\to\infty$,
   $$
   \operatorname{span} V_{K(\mathbf j)}=2\sum_i|j_i|+O(1),
   \qquad c(K(\mathbf j))=2\sum_i|j_i|+O(1).
   $$
   The error is uniform over signs and relative sizes and can depend on the fixed marked geometry. The span error is eventually constant in each orthant.
2. The common power determinant grows as a degree-$g$ polynomial in absolute value, with leading coefficient of absolute value at least $2^g$. Apart from at most $g-1$ nonzero integers $j$, the knot $K_j$ has determinant greater than one.
3. If $V_K=1$, then $c(K_j)\ge2|j|$ except possibly at those $g-1$ indices. In fact for **every** choice of the caps as above, $c(K_j)<2|j|$ for nonzero $j$ implies $V_{K_j}=1$.

One can choose caps from a larger finite list depending just on the widths so that assertions 1 and 2 hold simultaneously for every nonempty subset of the sites, replacing $g$ by the subset size and putting all other powers equal to zero. Assertion 3 then applies to each of those tests for an ordinary unit.

Here and below span uses the ordinary Jones variable $t=A^{-4}$. Rank in the next sections refers to an integral linking matrix over $\mathbb Q$, not a Khovanov rank.

### Topological calculation

Write $S$ for the union of the interface surfaces upstairs in the branched double cover, $X$ for the union of the ball covers, $Y$ for the exterior cover. Each component of $S$ above a $k_i$-arc ball has genus $k_i-1$ by the double cover Euler characteristic formula. Each ball cover and the exterior cover are connected separately, since a branch meridian exchanges sheets. Put $H=H_1(S;\mathbb Z)$ with its unimodular intersection pairing $\omega$ oriented from the ball sides. Let $L_X,L_Y$ be the respective kernels of its maps to the first homologies of the pieces. Since $\Sigma_2(K)$ is an integral homology sphere, Mayer–Vietoris gives an isomorphism
$$H\longrightarrow H_1(X)\oplus H_1(Y).$$
Thus $H=L_X\oplus L_Y$. Each kernel is isotropic since boundary intersections of bounding cycles sum to zero, so both have rank $g$ and are primitive Lagrangians.

Denote by $a_h$ the lifts of the nonomitted cap arcs, each a simple closed curve. They span a primitive Lagrangian $A$. To see this in each ball with $k$ arcs, place caps in order joining $(1,2),(3,4),\dots,(2k-1,2k)$ along a path, omitting the last cap. This uses an orientation-preserving change of coordinates. The arcs $(2,3),(4,5),\dots,(2k-2,2k-1)$ lift to disjoint curves $b_h$ intersecting the first system by a triangular matrix with diagonal entries $\pm1$. Indeed a shared endpoint gives one transverse intersection upstairs. Hence these $2k-2$ curves form a homology basis and the $b_h$ span a complementary Lagrangian $B$. The cap cover, a handlebody given by the trivial tangle, has boundary kernel $A$. The cap curves bound disks in it by lifting the cap parallelism disks. By Mayer–Vietoris on each capped input, $A\cap L_X=0$ over $\mathbb Q$, since a knot has nonzero determinant.

Put a surface framing on the curves $a_h$ in $\Sigma_2(K)$. Their integral symmetric linking matrix $M$ includes the self-linkings in this framing. The convention for the common twist sign can be chosen so that
$$
 |H_1(\Sigma_2(K(\mathbf j)))|=
 \left|\det(I+2\operatorname{diag}(\mathbf j) M)\right|. \tag{1}
$$
Indeed a half twist on the sphere lifts to a Dehn twist in the annulus covering its twice-punctured support, hence a full twist gives two twists in a consistent surface orientation. Cutting and regluing by a Dehn twist on a surface is filling the removed curve neighborhood with the meridian sheared by one framed longitude. In annular coordinates the twisting map winds the surface coordinate once on crossing the annulus, so the meridian acquires one copy of that longitude. The orientation convention is common to all ball collars. In the complement of the curves the meridians freely generate first homology, by the integral sphere hypothesis, and the surface longitudes have coordinate rows $M$. This gives (1), including zero powers. It also proves the free homology statement in the independent record when $M=0$, since cap filling then imposes the zero longitude relation.

Write a vector $u\in H$ as $u_X+u_Y$ in the kernel splitting. Up to overall sign, $M$ on $A$ represents
$$
                (u,v)\longmapsto \omega(u_X,v_Y).
$$
Indeed bound $u_X$ in $X$ and $u_Y$ in $Y$, and push $v$ slightly into $X$. Intersections with the resulting bounding chain occur in the collar and give $\omega(u_X,v)=\omega(u_X,v_Y)$ up to sign. Surface and normal push-offs give the same framing. Projection $A\to L_Y$ is an isomorphism over $\mathbb Q$ by $A\cap L_X=0$. Thus
$$
        r=\operatorname{rank} M=g-\dim_{\mathbb Q}(A\cap L_Y). \tag{2}
$$

In particular the diagonal determinant is the absolute value of a degree-$r$ polynomial $D(j)=\det(I+2jM)$ by real symmetry. Its diagonal entries $M_{hh}$ are even. In fact the surface-longitude surgery at a single site replaces the two strands by the oriented turnback. This gives a two-component link since the strands are antiparallel, and its determinant is $|M_{hh}|$, including zero for infinite first homology. Link determinants are even for two or more components, as follows also by reducing the bracket at $t=-1$ modulo a prime above two, where crossing switches have no effect. Consequently $D(j)\equiv1\pmod4$ at integers. Equality $|D(j)|=1$ means $D(j)=1$, so if $r>0$ at most $r-1$ nonzero indices qualify. The leading coefficient is a nonzero integer times $2^r$.

### Getting full rank with a short list

Change all caps by the same power $m$ of the product of the full twists along the complementary arcs lifting to $b_h$. This is a pure motion, retaining the original pairing and its two hypotheses. In dual coordinates for $A$ and $B$, the new Lagrangian over $\mathbb R$ is a graph
$$
      A_m=\{(x,m R x)\},
$$
where $R$ is definite. Indeed the transvections add because the $b_h$ are mutually orthogonal, giving $R=\pm2\sum_h b_h b_h^t$ in coordinates for $B$. The graphs at distinct bad values $m$ with $A_m\cap L_Y\ne0$ yield nonzero vectors $x_m$ such that $x_m^t R x_n=0$ whenever $m\ne n$, by isotropy of $L_Y$. There can be at most $g$ such values. Take $m=0,\ldots,g$. This proves the promised full rank by (2).

### Jones span and small crossings

Each normalized full twist at an antiparallel site is $P+t^{\pm2}(I-P)$ with $P=E/d$ as in the independent record. Indeed $AI+A^{-1}E$ acts by $-A^{-3}$ on $P$ and $A$ on $I-P$, and the writhe sign is reversed by the antiparallel orientation. Use a common sign $\epsilon$ for the $t$ exponent. Consequently
$$V_{K(\mathbf j)}=\sum_{S\subseteq [g]} f_S(t)t^{2\epsilon\sum_{i\in S}j_i}.$$
The coefficients have poles of order at most $g$ at $-1$, by expanding the projectors, with $d$ a simple zero there. One may work on a local branch of $A$ there. Globally the coefficients are rational functions of $t$ by interpolation at powers zero and one at each site.

For the diagonal, put $t=-e^z$ and take the constant Laurent coefficient at $z=0$. It is polynomial in $j$ of degree at most $g$, with absolute value $|D(j)|$ by the Jones determinant identity. Its square therefore equals $D^2$ identically, so its degree is $r$. In fact at least $r+1$ distinct diagonal frequencies are necessary. If there are $s$ nonzero grouped coefficients, the sequence in $j$ is annihilated by the product of the $s$ shift differences with multipliers $t^{2\epsilon |S|}$. This specializes on the actual Jones polynomials at $-1$ to the ordinary $s$th difference. Thus the diagonal span grows at least as $2r|j|-O(1)$ by clearing fixed denominators and comparing the extreme occupied frequencies.

When $r=g$, some $f_S$ has a pole of order $g$. Each such leading term comes only from selecting the $E/d$ part everywhere, and these contributions are identical up to $(-1)^{|S|}$. Thus **every** $f_S$ is nonzero. Clear fixed denominators. The largest and smallest shifts are unique in any open orthant and are separated from all competitors by at least $2\min |j_i|$. For large minimum this exceeds all fixed support offsets. The extreme exponents survive, and subtracting the denominator span proves assertion 1 for span. Crossing number bounds span from above and a fixed diagram with the indicated twist sites costs $2\sum |j_i|+O(1)$.

For a unit input and $j\ne0$, let $N=2|j|$. Evaluation at every $N$th root except $-1$ gives one by the normalized twist formula. Therefore $V_{K_j}\equiv 1$ modulo $(t^N-1)/(t+1)$. Suppose $c(K_j)<N$. The exponents lie in an interval $[b,b+N-1]$. Folding modulo $t^N-1$ and lifting to this interval gives
$$V_{K_j}=t^{kN}+a t^b\sum_{h=0}^{N-1}(-t)^h,$$
where $kN$ is the unique multiple in that interval and $a$ is an integer. The derivative at one gives $a=2k$. If $a\ne0$, both endpoints survive and at least one extreme coefficient has modulus at least two. Then span equals $N-1$ and equals crossing number. Equality forces a reduced alternating diagram and hence both extreme coefficients have modulus one. Here one can use the usual bracket span bound $\operatorname{span}V\le c(D)-g_T(D)$ and the genus-zero characterization of alternating diagrams, with nugatory crossings excluded by minimality. This contradiction proves assertion 3.

### Simultaneous full rank on all subsets

First shear $B$ by the cap directions $A$ so that $B$ is transverse to $L_X$, using the same definite-graph argument and at most $g+1$ choices. Use dual bases for $A,B$ after this change. Then $L_X$ is the graph of a symmetric block diagonal matrix $T_X$ over $A$, with blocks by balls. Vary $A$ to the graph of any real symmetric block diagonal matrix $T$ with the natural graph basis. Each principal minor of the linking form in that basis is polynomial in $T$. None vanishes identically. At $T=T_X+u I$, a graph vector is $w=(x,T_Xx)+(0,ux)$. Its $L_X$ projection is $(x,T_Xx)+O(u)$, its $L_Y$ projection the $L_Y$ projection of $(0,ux)$. The linking form is therefore $\pm u I+O(u^2)$ by isotropy of $L_X$.

All symmetric matrices in a single block are spanned by the rank-one matrices from the $b_h$ and $b_h\pm b_l$ there, one choice of sign for each pair. The latter directions occur by encircling two of the corresponding disjoint twice-punctured patches with a band joining them away from the other patches. Each lift of this encircling curve has homology $\pm b_h\pm b_l$ by lifting the intervening pair of pants, whose cover is trivial since every cuff surrounds an even number of points. Its twist downstairs lifts to two parallel homological twists. Thus powers of pure motions realize graph matrices given by sums of twice these rank-one generators with arbitrary integer multipliers. The actions add on homology. The product of all nonempty principal minors has degree at most $\sum_{s=1}^g 2s\binom gs=g2^g$. A nonzero polynomial of that total degree cannot vanish on the whole Cartesian grid with each multiplier from zero through $g2^g$, by repeated univariate interpolation. This proves the larger-list claim, since deleting sites restricts the same linking matrix to the corresponding principal submatrix.

### The zero rank case and the gap

If $r=0$ then $A=L_Y$ integrally by primitivity and (2). For every independent replacement of the ball tangles, the resulting branched first homology is the direct sum of those for the individually capped replacements. Indeed the exterior is homologically equivalent for this computation to the separate cap handlebodies. The boundary surjects onto $H_1(Y)$ with kernel $A$, and the incidence graph of pieces is a tree. Mayer–Vietoris gives precisely the quotient of the new input homologies by the images of $A$. The torsion linking forms also agree, since cycles can be represented in the input interiors. For a multiple bounding modulo $A$, first bound in the inputs up to boundary curves representing classes in $A$, then complete the chain in the exterior. That completion misses the cycles used for intersections. The same computation works with the cap handlebodies.

This homological conclusion does not imply an actual disk splitting. For example take the exterior to be two zero-framed parallels of a long trefoil, with the complementary input joining them by caps at the two ends of the ribbon. The resulting knot is the boundary of a disk, hence trivial. The other matching joins the two parallels into the zero-framed two-component parallel link. Its annular Seifert form is zero, so its determinant is zero and $M=(0)$. The parallel link is nonsplit since a splitting sphere would cut its annulus in an essential circle, a trefoil lying on a sphere. The marked exterior therefore cannot split into the two prescribed caps with local knots. In this example choose the omitted and selected cap arcs joining the same ends as the two parallel strands in the exterior, so the input closed by these arcs is one knot.

For $V_K=1$, at least $g$ nonzero small-crossing hits on one diagonal would force the entire diagonal to be units by interpolation in $t^{2\epsilon j}$, including the known hit at zero. This is the old affine-family mechanism in [Detection 4](../../Detection_4/02a-directions.tex). The new full-rank choice forces the opposite behavior. It supplies no reason that a hypothetical nontrivial unit has a different choice giving the hits or an infinite family of changing unit types. Hence there is no improvement to the crossing or reduced mod-two Khovanov rank threshold for the original exception, no count improvement for prime exceptions, and no certified exclusion surviving the frozen comparison or Note 18. This is a candidate proof by self-review. The concrete checks were the full-rank pole and endpoint argument, the finite list construction, and the zero-rank example.
