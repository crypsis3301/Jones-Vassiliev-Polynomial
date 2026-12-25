# Testing a fixed construction on different cuts of one knot

A **unit** is a knot in $S^3$ with normalized ordinary Jones polynomial one. Let $q$ count the nontrivial oriented prime units. We test a possible way to force $q=\infty$ starting from any unit $K$. Cut $K$ to a two-string tangle and put several copies and mirrors into a fixed diagram. How much can one prove from the value of the one closure alone?

## Result

Let $D(T)$ close the two left ends and the two right ends of a rectangular tangle $T$. Let $\mathcal E$ be an exterior with $m=a+b\ge1$ four-ended slots. Use the same $T$ in $a$ and its crossing-switched mirror in $b$. Fixed changes of marking can be absorbed into the exterior. Write $\mathcal E(T)$ for the closed diagram. Fix a diagram $T_0$ such that $D(T_0)=K$ is a unit and $\mathcal E(T_0)$ is a knot. Write $C$ for the number of crossings in this last diagram before any simplification.

There is an explicit tangle $W$ with $8m+12$ crossings such that
$$
 T_r=T_0+W^r,\qquad D(T_r)=K\qquad (r\ge0).
$$
Here $+$ and powers mean horizontal concatenation. All the $T_r$ have the same endpoint pairing. If **one** $\mathcal E(T_r)$ is a unit with $r>3C+2m$, then the following hold.

1. For **every** two-string tangle $S$ with $D(S)$ a unit, $\mathcal E(S)$ is a unit. This includes all cuts of the actual unknot.
2. Either $\mathcal E$ splits by spheres meeting the strands twice into fixed local unit summands and one copy of the designated closure $D$ at each slot, or there are infinitely many prime units. In the latter case the proof obtains prime units whose double branched covers contain arbitrarily many disjoint nonparallel incompressible tori.

In particular, under $q<\infty$, a fixed construction working on all cuts of even one given unit must give just connected sums of that unit, its mirrors and fixed local units. It suffices to work on cuts of one pairing as above. The construction can depend on $K$. There is no hypothesis on higher colors.

The missing step for proliferation is to obtain a successful test for a nonsplitting exterior from the single initial equality $V_K=1$. That equality supplies no known reason why $\mathcal E(T_r)$ should have polynomial one. This result concerns fixed exteriors, leaving open constructions chosen using further information about the specific cut. It proves neither detection nor prime finiteness.

## The tangle and its two eigenvalues

Use the bracket with circle value one, additional loop factor $\delta=-A^2-A^{-2}$ and Jones normalization $(-A^3)^{-w}$ at $t=A^{-4}$. Write $I$ for the two horizontal strands, $E$ for the pair of vertical turnbacks. Thus $E^2=\delta E$. Write $[S]=x_S I+y_S E$ and $d_S=x_S+\delta y_S=\langle D(S)\rangle$. For horizontal composition the coefficient rule is
$$
 (x,y)(z,v)=(xz,xv+yz+\delta yv).
$$
In particular $x,d$ both multiply. Over $\mathbb Q(A)$ the orthogonal idempotents $P=E/\delta$, $Q=I-P$ give $[S]=d_S P+x_S Q$. A bar on a scalar means $A\mapsto A^{-1}$.

Let $H$ be the half twist with bracket $AI+A^{-1}E$. Let $\rho$ rotate a diagram a quarter turn, interchanging the two coefficients. Use
$$
 Y=\rho\big(\rho(H^2)+\rho(H^{-3})\big),\qquad
 c=8m+2,\qquad W=Y+\overline Y+H^c .
$$
The two inner powers have coefficients $(A^2,1-A^{-4})$ and $(A^{-3},-A^3+A^7+A^{-1})$. Swapping the entries, multiplying by the rule above and swapping again gives
$$
 \begin{aligned}
 x_Y&=-A^5+A^9-A^{-7},\\
 y_Y&=-2A^3+A^7+2A^{-1}-A^{-5},\\
 d_Y&=-A^{-3},\qquad u=x_Y/d_Y=A^8-A^{12}+A^{-4}.
 \end{aligned}
$$
The first inner rotated power pairs by columns and the second pairs diagonally. Their sum pairs by columns with no closed component. Thus $Y$ pairs by rows. The closure $D(Y)$ is the numerator of a sum of two rational tangles, hence two-bridge by [Wu, §0.6](https://arxiv.org/pdf/math/9704221#page=3). It has determinant one by $d_Y$, so is the unknot by the rational knot classification, also used in [Sikora, Lemma 14](https://arxiv.org/pdf/2005.08162#page=9). The closure $D(H^c)$ consists of curls on the unknot. The denominator closure of a sum of two tangles whose denominator closures are knots is their connected sum, as seen by cutting between the boxes. Consequently $D(W)=U$ and $D(T_r)=K$. We have
$$
 d_W=A^{-3c},\qquad Z=x_W/d_W=A^{4c}u\bar u,\qquad
 \deg_{\max} Z=4c+16,\qquad \deg_{\max}\bar Z=-4c+16.
$$

## Exact recurrence and the one-index test

Insert a space for $W^r$ just after $T_0$ in each ordinary slot and its mirror analogue in each mirrored slot. Define $G_{ij}$ by inserting $\delta I-E$ at $i$ ordinary and $j$ mirrored spaces and $E$ at the rest, summing the brackets over these choices and multiplying by $(-A^3)^{-w_0}$ for the original writhe $w_0$ of $\mathcal E(T_0)$. The two inserted basis elements are fixed by mirroring. This prescription uses the same outside crossing diagram in every term.

The orientations on all original crossings can be kept for every $r$ since $W$ pairs by rows. In the orientation closing $W$ by $D$, its writhe is $-c$ by $d_W$ and $V_{D(W)}=1$. Its signed mixed crossing count between the two arcs is $\pm c$. Indeed the contributions of $Y,\overline Y$ cancel and the two strands of the final braid have all $c$ crossings of the same sign. Reversing one arc changes the writhe by twice the negative mixed count, and reversing both keeps it unchanged. Thus for a fixed integer $k$ the Jones normalization of the inserted boxes, times the product of their $d$ factors, is $A^{6ckr}$. This accounts also for slots used with parallel orientations or mirrored. The sign from the writhe change is positive because the change is even.

The two idempotents give
$$
 \delta^m V_{\mathcal E(T_r)}(A^{-4})
    =\sum_{i=0}^{a}\sum_{j=0}^{b}
       G_{ij}\left(A^{6ck} Z^i\bar Z^j\right)^r.                     \tag{1}
$$
Equivalently the shift $L_r f(r)=f(r+1)$ satisfies the recurrence with operator $\prod_{i,j}(L_r-A^{6ck}Z^i\bar Z^j)$ on this sequence.

Every $G_{ij}$ is supported in $[-B,B]$ with $B=6C+4m$. In fact each of the $m$ pairing changes increases the component count by at most one, and resolving each crossing adds at most one more. At most $1+m+C$ circles give bracket exponents of absolute value at most $C+2(m+C)$. The explicit factors from $\delta I-E$ add at most $2m$, and the writhe shift adds at most $3C$.

The largest exponents of the bases in (1) are
$$
 d_{ij}=16(i+j)+c\big(4(i-j)+6k\big).
$$
They differ pairwise by at least four. Indeed a nonzero difference of coefficients of $c$ has size at least four, and $16(i+j)$ varies over a range of length at most $16m$. If the coefficients coincide, two distinct pairs have different sums. Also $|d_{ij}|\ge4$ except when $i=j=k=0$, because a nonzero coefficient of $c$ has size at least two and $2c-16m=4$. In that exception the base is exactly one.

Subtract $\delta^m$ from (1), combining it with the constant base if present. The leading exponent of each nonzero term lies within $B$ of $rd_{ij}$, with zero used for the extra constant base. If $r>B/2$ the intervals are disjoint. A nonempty sum would have a unique leading term. Hence one unit value at such $r$ implies $k=0$, $G_{00}=\delta^m$ and $G_{ij}=0$ for all other pairs.

## Removing the initial cut

For each $(i,j)$ let $F_{ij}$ be the sum of exterior brackets obtained by putting $Q$ in $i$ ordinary and $j$ mirrored **whole slots** and $P$ in the other whole slots. From $[T_0]P=d_{T_0}P$ and $[T_0]Q=x_{T_0}Q$,
$$
 G_{ij}=\delta^m(-A^3)^{-w_0}
  d_{T_0}^{a-i} x_{T_0}^i
  \bar d_{T_0}^{b-j}\bar x_{T_0}^{j}F_{ij}.
$$
Here $d_{T_0}$ is a signed monomial. At $A=\exp(\pi i/4)$ we have $\delta=0$, so $x_{T_0}$ is nonzero there. Therefore the vanishing just proved gives $F_{ij}=0$ except at $(0,0)$, and $F_{00}$ is a signed monomial. For every $S$ we get the identity
$$
 \langle\mathcal E(S)\rangle=F_{00}\,d_S^a\bar d_S^b .             \tag{2}
$$
This is an identity on repeated inputs. It does not assert vanishing separately for each choice of the slots carrying $Q$. If $D(S)$ is a unit, the right side is a signed monomial. At $A=1$ the absolute bracket of a link with $\ell$ components is $2^{\ell-1}$ by crossing changes. The output is therefore a knot. Its normalized monomial is one by the value and first derivative of the Jones polynomial at one. This proves assertion 1 and allows the topological test to use the unknot alone.

## What the exterior can be

Apply the sphere argument in [Trial 22, part C](../jones-trial-22/c.md#descending-the-sphere-and-iterating) to the double branched cover of the exterior, without filling its slots. For clarity, if the cover is reducible, [Dunwoody's equivariant sphere theorem](https://www.math.unl.edu/~mbrittenham2/classwk/990s18/public/3-manifolds/dunwoody.1985.blms.-.an.equivariant.sphere.theorem.pdf#page=1) supplies an essential sphere invariant or disjoint from its translate. The latter would project to a sphere missing the strands. All slots are on the knot side after one knot filling, so the other side is an empty ball, impossible. An invariant sphere cannot act freely since that would embed a projective plane in $S^3$. Reflection would require a fixed circle in the exterior branch arcs. The remaining action gives a quotient sphere meeting the strands twice. Each side can be capped by a trivial arc, giving a connected sum for every knot filling. If one side contains no slot it is a fixed nontrivial local summand, by essentiality of the lifted sphere. Otherwise the slots divide into smaller groups. Iterate, using the number of slots and then the number of prime factors of one fixed test filling to ensure termination. All fixed summands are units by multiplication, span additivity and the value and derivative at one.

Consider a resulting piece with at least one slot. Its cover $M$ is irreducible. The boundary consists of one torus per slot. If one torus compresses, compressing it to a sphere and using irreducibility shows $M$ is a solid torus with just that one boundary. Its exterior tangle is rational by the solid-torus criterion, as in [Sikora, proof of Lemma 14](https://arxiv.org/pdf/2005.08162#page=9). To identify the cap, use (2) on $S=H^{2n}$ for all $n$. Each piece of the connected sum has determinant one. In the slot marking the lifted disk slopes of these fillings are $\beta\pm 2n\alpha$, where $\alpha$ is the disk slope of the column pairing defining $D$ and $\beta$ that of $I$. They form the standard pair of distance one at $n=0$. This follows by lifting the half twist to a Dehn twist about $\alpha$ in the double cover of the four-pointed sphere, with the opposite sign for mirrors. For the cap disk slope $\gamma$, gluing two solid tori gives first homology of order
$$
  |\gamma\cdot\beta\pm 2n(\gamma\cdot\alpha)|.
$$
This being one for every $n$ forces $\gamma=\pm\alpha$. The [classification of rational tangles by slope](https://arxiv.org/pdf/2005.08162#page=5) gives exactly the designated cap, as an unframed tangle.

Suppose instead some such $M$ has incompressible boundary. Fill every slot of the whole exterior by $S=Y^n$ or its prescribed mirror, with $n\ge3$. Equation (2) gives units, and the summand belonging to $M$ is a unit. We check its cover.

* The double branched cover $X$ of $Y$ is the union of two solid tori along an annulus. Indeed the separating disk of the inner sum has two branch points. The two rational summands have covers which are solid tori. On each side the annulus core has winding of absolute value $2$ or $3$, respectively. To compute it, the core is the lift of the column cap slope before the outer rotation. Filling that slope gives the cover of $D(\rho(H^j))=N(H^j)$ for $j=2,-3$, with homology order $|j|$ by the two-strand braid determinant. This order is the absolute winding in the solid torus. The gluing annulus is thus incompressible on both sides. The union is irreducible and its group has presentation $\langle g,h\mid g^2=h^3\rangle$ after signs are chosen. It surjects onto the nonabelian group $S_3$. Consequently $X$ is not a solid torus and has incompressible boundary.
* In the cover of a horizontal sum the pieces glue along annuli. Their core on either side is the slope for the denominator closure since the gluing disk contains a column of two ends. For $Y$ this is a meridian of a knot exterior in $S^3$ since $D(Y)=U$. For $n$ copies the union can be written using a central piece $F_n\times S^1$, where $F_n$ is a disk with $n$ open disks deleted. The inner tori attach to $n$ copies of $X$ with circle factor meridional, and the outer torus is the boundary of the sum. One can see this directly by keeping a collar on each $\partial X$. Each collar is an annulus times the meridian circle. Successive gluings join these annuli along intervals on the outer boundaries, times that circle. Parametrize each gluing annulus as a product up to isotopy, absorbing the choice of the transverse coordinate in the neighboring collar. The chain has no cycles. The resulting base is $F_n$. This is the usual connected sum description by meridional annuli, cf. [Sakuma, §2.4](https://arxiv.org/pdf/2002.00564#page=11). The same argument applies in the mirrored slots.
* All pieces now glue along incompressible tori. The product piece is irreducible with incompressible boundary. Thus the closed cover is irreducible by the innermost circle argument, and all gluing tori are incompressible by the normal form for amalgamated products. In any one inserted sum the $n$ inner tori are pairwise nonparallel. The region between two of them contains a third copy of $X$ with injective nonabelian fundamental group. It cannot be $T^2\times I$. Here the region is unambiguous since each of the two tori separately cuts off its own copy of $X$.

The summand knot is nontrivial since its cover contains an incompressible torus. It is prime since a composite knot has reducible double branched cover by the connected sum formula and the [branched covering theorem, Sakuma, Theorem 4.8](https://arxiv.org/pdf/2002.00564#page=29). As $n$ increases, [Kneser–Haken finiteness](https://arxiv.org/abs/math/0210215) rules out a fixed finite list of such covers. This gives assertion 2.

## Scope and checks

The alternative using $Y^n$ can be checked without the counting or higher-color hypotheses of earlier trials. The new algebraic input is that the explicit $W$ separates every leading degree in the repeated-input bracket, including the writhe correction and the constant test term. The topological argument uses the sphere descent from Trial 22, but the successful inputs need not form a cube of independent slot choices.

For a check on the hypothesis, the single exterior $D$ has $k=0$, $G_{00}=\delta$ and all other coefficients zero for any unit cut. It succeeds at every $r$ and produces no new knot. On the other hand setting $T_0=I$ and closing by the numerator after one extra half twist gives the unknot at $r=0$. At $A=\exp(\pi i/4)$ the ratio $y/x$ is additive, the two mirror contributions in $W$ cancel, and $H$ contributes $-i$. Thus the determinant at $r$ is $|1+cr|$, ruling out every $r>0$. This exhibits the specific failure of an inference from success only at the original cut.

The starting project revision was `1cef0bf`, with local notes through Trial 26 and the first moment study. This is a draft proof with a direct coefficient calculation and self-checks.
