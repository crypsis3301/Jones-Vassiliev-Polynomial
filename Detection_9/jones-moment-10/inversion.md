# Exponentially many tangles with a prescribed unknot cap

Independent construction check for [the round target](target.md). The rotation is a strong inversion of a two-bridge knot. The estimate uses a four-strand braid in the **quotient tangle**. A short diagram upstairs alone would not supply the estimate.

**Claim.** Fix a two-pair cap on the boundary of a marked ball and either endpoint matching making one cycle against it. There are constants $c>0$, $B$ and $N_0$ such that for each $N\ge N_0$ at least $c\exp(\gamma N)$ two-string tangles with that matching have all of the following properties.

* The prescribed cap closure is an unknot.
* They are essential, with no local knot, and their branched double covers are pairwise nonhomeomorphic hyperbolic knot exteriors in $S^3$. Orientation-reversing homeomorphisms are also excluded.
* They have diagrams of at most $N$ crossings made of a fixed pair of end pieces and a single four-strand braid cylinder. In particular the number of local extrema for height can be bounded by $B$ independently of $N$.

Here $\gamma=-\log r=0.4035259282\ldots$ and $r\in(0,1)$ is the unique root of
$$
 r^5(1+r)(1+r^4)=(1-r)(1-r^4).
$$
This is a lower bound only.

## Four marked points and an involution

Take the sphere $P=(\mathbb R^2/\mathbb Z^2)/\{\pm1\}$ with four marks the half-lattice classes. The torus here is only a coordinate device for the pillowcase. Inside the top ball push in the two horizontal cap segments between marks at $y=0,1/2$. Inside the bottom ball push in the two vertical caps at $x=0,1/2$. Between them insert mapping cylinders, transporting the bottom markings to the top by a product of the integral shears
$$
 U=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
 L=\begin{pmatrix}1&0\\2&1\end{pmatrix}.
$$
Thus a column vector for the bottom slope is multiplied by the product when measured on the top side. Every letter permutes the marks. Each cylinder has the four product strands with the indicated transport in the boundary parametrization.

Translation by $(1/2,0)$ descends to an orientation-preserving involution $R$ of $P$. It has the two fixed classes $(1/4,0),(1/4,1/2)$. Indeed $z+(1/2,0)=-z$ on the torus gives exactly these solutions modulo sign. This involution commutes with both shears, since each preserves $(1/2,0)$ modulo the lattice. Extend it by products in the cylinders and by cones on the two balls. Push the caps equivariantly, using the same inward displacement on points exchanged by $R$. Each upper cap is preserved and reversed, meeting the fixed set once. The lower caps are exchanged. The fixed set in each ball is the cone on two points, a trivial proper arc, and the quotient is again a ball (its boundary quotient is the pillowcase in the next paragraph). Thus the quotient of the assembled three-sphere is a three-sphere. The image of the fixed set is an unknot: across any intermediate level it is a union of two trivial one-arc tangles, since all the incident product cylinders can be absorbed into a boundary collar of either ball. This remains true for arbitrary gluing of the two marked poles.

On the quotient sphere use the torus coordinates $X=2x$, $Y=y$ modulo the lattice and sign. The two knot tracks and two fixed-set tracks have level positions
$$
 Q_j=(0,j/2),\qquad F_j=(1/2,j/2),\quad j=0,1.
$$
The induced shears are $(X,Y)\mapsto(X+2Y,Y)$ and $(X,Y)\mapsto(X,Y+X)$. They both fix the $Q_j$ individually. The quotient of the original knot consists of two legs on the $Q_j$ through the cylinders, joined by one lower cap and terminating on the fixed set in the top ball. Thus it is a single arc, and upstairs the knot is a single circle. A regular neighborhood of the quotient arc is a ball meeting the fixed-set unknot in two shallow caps at its ends. Its lift is a regular neighborhood of the original knot. For the latter assertion, over the middle of the arc one has two ordinary tubes, and over each terminal ball containing one unknotted branch segment one has a ball joining the two tubes. This is exactly an invariant tubular neighborhood. Removing its interior downstairs leaves the desired tangle, with its original unknot closure by those end caps, and branched double cover the original knot exterior. This is the local model of the [strong inversion quotient](https://msp.org/obs/2022/5-1/obs-v5-n1-p10-s.pdf#page=2).

## Fixed cylinder model after removing the arc

The first quotient shear is one Dehn twist about the circle separating $Q_0,F_0$ from $Q_1,F_1$. Indeed $0<Y<1/2$ gives the cylinder with circle coordinate $X$, and the horizontal displacement runs from zero to one. Replace $2Y$ by a function constant near the ends, with these same end values, by interpolation on this cylinder. Its endpoints induce the original fixed maps at the two folded seams. Similarly $0<X<1/2$ with circle coordinate $Y$ shows that the second quotient shear is a half twist of $F_0,F_1$ in the disk separated from $Q_0,Q_1$. It fixes the first seam, exchanges the two marks on the opposite seam, and its square is one twist about this disk. More explicitly, make the displacement constant at $0$ near $X=0$ and at $1/2$ near $X=1/2$ by interpolation, so the map is supported on the disk containing the latter seam. Its square has one full turn in the annular transition region, and the two-point disk braid group is infinite cyclic generated by a half twist. The signs needed depend on the orientation of the chosen planar chart and do not affect crossing counts.

These two twisting circles can simultaneously be drawn around $Q_0,F_0$ and $F_0,F_1$ in that order on a line in the plane, with $Q_1$ at infinity. The original circles $Y=1/4$ and $X=1/4$ on the pillowcase intersect transversely twice and cut it into four disks each with one mark. The same labeled decomposition by two round circles gives the required homeomorphism by extending over the disks. Choose $Q_0$ at the origin, $F_0,F_1$ on the positive real ray at radii $1<r_0<r_1<2$. The first twist circle can be centered at $Q_0$ with radius between $r_0,r_1$, and the second at the midpoint of $F_0,F_1$, carrying a small round disk in $1<|z|<2$. Use small enough neighborhoods of the circle boundaries in each construction.

View these maps via isotopies fixing the two $Q$ points. For $U$, rotate the inner disk by a full turn, tapering to zero before reaching $F_1$. This moves $F_0$ once around the origin on its circle of radius $r_0$, leaving $F_1$ fixed. For $L$, exchange $F_0,F_1$ by a half turn in their disk. The inverse letters use reverse motions. These motions realize the quotient mapping cylinders because a levelwise coordinate change $(z,t)\mapsto(h_t(z),t)$ from the identity to a prescribed gluing representative replaces the product tracks by their traces. Adjusting a representative by isotopy relative to the marked set simply changes a boundary collar. Everything here occurs **after** forming the quotient, so there is no choice of lifts. The two leg points stay vertical, and round neighborhoods of them stay invariant as sets. The annulus left after deleting their neighborhoods has the product coordinates $1\le |z|\le2$ through all letters. A full rotation of a small leg neighborhood during the motion does not add any gluing requirement, since its tube wall becomes unmarked boundary of the drilled ball.

For clarity, the remainder of the drilled ball can be realized without any diagram cost depending on the number of letters. Write $\rho=|z|$ and use height $h$.

1. Model the drilled part of the variable cylinders by $1\le\rho\le2$, $-1\le h\le0$. The lower quotient cap is a trivial boundary-parallel arc. Its ball minus the cap neighborhood is an annulus times an interval, with the incident annulus as one end. To see this, straighten the cap to the axis of a solid cylinder. Removing a narrower coaxial cylinder gives the product. Its incident annulus runs over the outer wall and the two remaining end annuli, an arc of the boundary of a rectangular cross section times a circle. Reparametrize this arc to one side of the rectangle. Any prescribed identification on this end annulus extends by product. Use $1\le\rho\le2$, $-2\le h\le-1$ for this fixed piece.
2. Above the variable cylinder one removed two thin stubs, each with a free interior end on the branch arc. The remaining upper ball is still a ball. Indeed each removed neighborhood is a boundary indentation along a single disk, and one can shorten the disjoint stubs and smooth the two indentations. Its boundary is the incident annulus and two disks carrying two branch marks each from the ends of the stubs. Model it by $\rho\le2$, $0\le h\le1$, using the annulus $1\le\rho\le2$ at $h=0$ for the gluing. Use the remaining disk at $h=0$ for two marks, and the side plus the upper face for the other two, putting both latter marks on $h=1$. A boundary identification extends over this ball. Both end pieces and their remaining branch arcs are fixed.
3. Fill the unused bore $\rho\le1$, $-2\le h\le0$ and extend the two marks on its ceiling straight down as two parallel strands. This attaches a ball along its top plus its annular side, which together form a disk. It is a trivial marked collar enlargement: the two straight strands are the product traces of the marks, and the two-point patch at the top transfers to the lower end by disjoint parallel paths. More explicitly the outer part of the bore away from a smaller concentric cylinder containing the strands provides an unmarked collar, so the side annulus can be absorbed into the attaching face without changing the product on the marked inner disk. The prescribed cap still joins the two lower ends to each other, and the two upper ends to each other.

Thus we have an ordinary cylindrical tangle ball. Place the two new vertical strands at distinct real coordinates strictly inside $(-1,1)$ and project to the real-coordinate and height plane. The moving $F_0$ in a $U$ block crosses each central strand twice and never crosses $F_1$. Each $L$ block gives a single crossing between the outer tracks, clear of the two central ones. The fixed attachments can be chosen piecewise linear with generic projection and finitely many extrema. Consequently a word of cost
$$
       w=4\#(U^{\pm1})+\#(L^{\pm1})
$$
has a diagram with at most $w+C$ crossings, for a fixed $C$, and uniformly bounded height complexity. The tangle closure by the two indicated cap patches is the original unknot. A half twist in either cap pair can exchange the two possible input endpoint matchings while preserving this closure and the underlying branched cover. Fixed changes of marking and this bounded correction have constant cost.

## Distinct covers and the exponent

Take
$$
 M=L^{a_1}U^{b_1}\cdots L^{a_s}U^{b_s},\qquad s\ge1,
$$
with all coefficients nonzero. Require $|b_s|\ge2$. If $|a_j|=1$ require $b_j$ of its sign, and if $|b_j|=1$ require $a_{j+1}$ of its sign. Write $(x,y)^t=M(0,1)^t$, reversing both signs if necessary to make $y>0$. The pair is primitive with $y$ odd. With the plus convention for continued fractions,
$$
  y/x=[2a_1;b_1,2a_2,b_2,\ldots,2a_s,b_s].
$$
Indeed $U^b$ adds $b$ to $x/y$ and $L^a$ adds $2a$ to $y/x$. For every tail starting at $2a_j$ its value $t_j$ has sign $a_j$ and magnitude strictly greater than two. Induct from the end. The following tail $w_j=b_j+1/t_{j+1}$ (last $w_s=b_s$) has sign $b_j$ and magnitude greater than one, by the sign rule for $|b_j|=1$. Thus $t_j=2a_j+1/w_j$ has the asserted size by the rule for $|a_j|=1$. Nearest even integer recovers $2a_j$ uniquely from $t_j$. Taking the reciprocal of its nonzero remainder recovers $w_j$, whose nearest integer is $b_j$. An integral $w_j$ terminates the expansion. Hence the rational number determines the entire word. In particular $1<|x|<y/2$, since $y/x$ is nonintegral.

The upstairs construction is the [pillowcase presentation](https://arxiv.org/pdf/1110.3019#page=29) of a two-bridge knot with parameter $x/y$ up to reflection, after interchanging the axes to make the fixed caps vertical. The only torus parameters have numerator $\pm1$ modulo the denominator in this convention, so these are [hyperbolic](https://arxiv.org/pdf/1509.03277#page=4). If an odd numerator is required for that reference one can replace an even $|x|$ by $y-|x|$ using reflection. By [Schubert classification, Theorem 2.1](https://arxiv.org/pdf/1606.04677#page=2) and [Gordon–Luecke](https://users.monash.edu/~jpurcell/book/HypKnotTheory.pdf#page=14), each unoriented homeomorphism type of exterior accounts for at most four such pairs. Indeed $y$ is fixed and $x$ is among the classes $\pm x_0^{\pm1}$ modulo $y$, each with at most one representative of absolute value less than $y/2$. Finally a separating disk of the tangle would lift to compressing disks on the boundary of this exterior. A local knot would give a reducing sphere upstairs, since the double branched cover of a nontrivial knot is not $S^3$ by the Smith theorem. Both are impossible for a hyperbolic knot exterior.

The sign of the first coefficient has two choices. Each nonfinal coefficient allows one choice for the next sign at absolute value one and two choices at larger magnitude. Thus with
$$
 A(z)=z(1+z)/(1-z),\qquad B(z)=z^4(1+z^4)/(1-z^4)
$$
the generating function by cost is
$$
      \frac{2 A(z) z^8}{(1-z^4)(1-A(z)B(z))}.
$$
Its first positive pole $r$ is simple since $A B$ is strictly increasing with positive derivative. There is no competing pole of that modulus by strictness in the triangle inequality unless the argument is zero, since $A B$ has consecutive exponents five and six. Partial fractions give a positive constant times $r^{-w}$ asymptotically for the number at cost $w$. The constant correction to the diagram cost and multiplicity four preserve the stated growth.

**Finite check.** Running `python3 -IB ex10_inversion.py` in this directory checks every word through cost 30. There are 19,942 distinct signed slopes and 9,817 classes allowing reflection and inversion. It checks the nearest-integer reconstruction and the generating coefficients. This check concerns slope arithmetic only. The geometric proof above gives the cover and diagram bounds.
