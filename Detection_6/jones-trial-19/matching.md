# Boundary rigidity for exact matching tests of every size

At [ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76c90e6d98f90120aca6980a79e43abd7a), use the notation of [the two-string proof](transfer.md). The following theorem concerns the middle possibility for the global support question.
```math
 \text{The prime support on exact units is finite and nonempty.} \tag{M}
```
Equivalently **F** holds and some exact unit admits a nonconstant $A_5$ core coloring. A unit exhibiting this may be composite.

## Theorem

Under (M), let $T$ be a tangle with $k\ge1$ arcs, no circular component, and connectivity a crossing-free matching $H$. Suppose
```math
                         [T]=\pm A^j[H].
```
Then the function counting extensions of prescribed boundary colors to $T$ is a **positive integer multiple** of the function for $H$. This integer is $a(T\cup X)$ for every exterior tangle $X$ for which $H\cup X$ is an unknot. In fact in any knot diagram replacing $H$ by $T$ multiplies $a$ by exactly this integer. No Jones condition is needed on that surrounding knot in this last conclusion.

The bracket hypothesis itself is a simultaneous exact Jones test. It is equivalent to unity on the explicit Catalan list of knot closures in [Detection 4, Section 11](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/ab17fb76/Detection_4/09-tangles.tex). The equivalence follows by pairing with a basis of exterior diagrams that close $H$ to unknots. Common alternating boundary directions make the writhe comparison independent of the test. The theorem applies for arbitrary $k$, without a diagram genus or crossing bound. It concerns the simultaneous identities, which are stronger than one given unit closure when $k>1$.

### Marking convention

We may present the trivial matching as $k$ adjacent caps at the top of a box, in any desired order, or as $k$ straight vertical wires. For clarity, the change of marking is a homeomorphism of the tangle ball with freely moving endpoints. The arcs of $H$ have mutually disjoint disks to boundary arcs, so the disks can be carried to the prescribed disks by moving their disjoint boundary patches and straightening in a collar. Realize the endpoint motion by a boundary braid, followed by isotopy. Equivalently move along between the two trivial systems by shrinking to disjoint small boundary patches, moving patches, then expanding. Every boundary crossing is an invertible update on the colors and gives an invertible skein map. Isotopy preserves boundary counts and bracket up to framing monomials. Thus the comparison of the two functions, and membership in the stated bracket class, is unchanged. In a crossing-free system the admissible colors are exactly those equal on paired ends.

### Available connectors

For any two prescribed colors $u,v$ there is an exact unit with a coloring having those colors at two marked segments. By the connected sum construction in [the two-string proof](transfer.md), one can attain any difference $vu^{-1}$ and then right multiply all colors by $u$. Pull the segments side by side into a disk by leading them over other strands without changing their colors. The exterior of this disk is a two-string connector whose left two ends have color $u$ and right two ends have color $v$. Its closure by left and right vertical caps is the given unit. Its connectivity joins the two sides because this closure is a knot. Either horizontal or diagonal connectivity is allowed. Capping just its right side leaves a single long arc with the given unit as its knot type.

### No change on the paired ends

Suppose a coloring violates equality on a pair. Use the adjacent-cap marking, placing such a pair first. More explicitly, choose the marking first, transport a violating coloring, and then order the caps. Moving whole two-end patches past one another by a braid conjugates both involution labels in a moved patch by the same element, or leaves both unchanged, so a violation persists. The case $k=1$ is impossible by the boundary product relation.

Reflect $T$ across a horizontal line retaining the overpasses and place the reflected copy opposite $T$. Join corresponding ends by $2k$ vertical segments in the middle. The coloring extends by reflection. Remove a small rectangle cutting the first two segments, leaving four exposed ends. Work in the complementary disk on the sphere. For each $i=1,\ldots,k-1$ replace small parallel pieces on segments $2i,2i+1$ by an available connector with their two prescribed colors. Place these disjoint rectangles clear of the removed disk. Thus the coloring extends to this two-string diagram with unequal colors on the two ends facing the original copy.

Replace both copies of $T$ by their trivial matchings. This changes the bracket by only a signed monomial. With the matchings the last pair of segments forms a cap on the right of the final connector, which leaves a local unit tied in the preceding segment. Removing this local knot in the skein multiplies by a signed monomial. Continue from right to left. All pairs beyond the first disappear this way, leaving a crossing-free matching connecting the two ends on the original side and the two on the reflected side. On the level of connectivity this also proves there are precisely two arcs and no closed component before replacing the copies of $T$. Consequently the resulting two-string tangle satisfies the two-string theorem after marking these as the two horizontal arcs. Its coloring violates that theorem. This proves preservation for all $k$ under (M).

### All multiplicities coincide

Use the vertical-wire marking. Write $D(x_1,\ldots,x_k)$ for the count with the indicated input colors. Outputs are equal to inputs by what we just proved. Write $d=D(1,\ldots,1)>0$ by the constant coloring. Right translation gives $D(x,\ldots,x)=d$.

We argue by induction. For one wire use right translation, and for two use [the two-string theorem](transfer.md). For $k\ge3$ join the first $k-1$ adjacent wires into a single path by connecting successive neighbors at alternating top and bottom ends. Leave the last wire alone. Replacing $T$ by the straight matching gives two simple arcs, so this is another tangle in the two-string theorem. No color can change along the joined wires, even where the path traverses a wire backwards. Its multiplicity is therefore
```math
                         D(x,\ldots,x,y)=d\qquad(x,y\in G).
```

Now fix any unit $U$ with two marked segments. Cut it at a third base point to form a long knot. For precision choose the cut just before the first mark along the same arc, with no crossing between them. The long knot has equal end colors by the boundary product. Let $w_x(y)$ count its colorings based at $x$ having color $y$ at the second mark. We have $\sum_y w_x(y)=a(U)$. Put this long knot in the last of $k-1$ straight wires. Place its two marked segments beside the other $k-2$ wires, as the last two positions in an otherwise empty box. This can be done with the long knot confined to its own region by bringing two fingers forward over its diagram to the side adjacent to the other wires. The isotopy to position them transports all original colors on the overpassing segments. In the original coloring parametrization the first marked color is still $x$. No orientation of the inserted wires is required.

Substitute $n=1$ or $2$ consecutive copies of $T$ into that box. After straight substitution the ambient tangle consists of the $k-1$ wires with one local unit, so by exact bracket substitution the new tangle satisfies the induction hypothesis on $k-1$ wires. Its count is constant over the inputs $(\mathbf v,x)$, and by preservation of colors equals
```math
                    \sum_{y}w_x(y)D(\mathbf v,x,y)^n .
```
Indeed every coloring restricts after replacing the boxes by straight wires, and each of the $n$ extension choices is independent. At $\mathbf v=(x,\ldots,x)$ the answer is $a(U)d^n$. Subtract twice $d$ times the first identity from the second and add $a(U)d^2$ to get
```math
                    \sum_y w_x(y)\big(D(\mathbf v,x,y)-d\big)^2=0.
```
For any desired $x,y$ choose $U$ as in the connector construction so $w_x(y)>0$. This proves the full equality, including positivity on every tuple. Gluing along the boundary with a base segment on the exterior proves the stated multiplication rule.

## Consequences and limits

* If a braid has generic Temperley–Lieb image a scalar identity, the scalar and its inverse are integral Laurent polynomials by expansion of braid and inverse. Thus the scalar is a signed monomial. Its permutation is trivial, for example by specialization at $A=1$ to the swap action on tensor powers of a two-dimensional space (use $E_i=\mathrm{swap}_i-I$ at $\delta=-2$). Under (M) it fixes every tuple in $A_5^k$ under the coloring action, since braid extensions are unique. So (M) forces this finite action to factor through the projective generic braid image. A failure of this inclusion **and** one nontrivially colored unit would disprove **F**.
* Under (M) a crossing-minimal unit among all units whose count is divisible by a specified prime $p$ cannot have a proper disk with the matching hypothesis and a complementary crossing-free unknot closure **of lower crossing cost for the inside**. Precisely, let the disk contain $0<r<c$ crossings in a $c$-crossing minimum witness. Suppose $H$ has an exterior crossing-free matching $X$ for which $H\cup X$ is an unknot. Gluing the actual exterior to $H$ and gluing $X$ to $T$ give units with $c-r$ and $r$ displayed crossings. Their counts multiply to the original count. One must still carry $p$, a contradiction. Such $X$ always exists as explained below.

For the last assertion choose any exterior planar matching, for example a copy of $H$. If several circles result, two consecutive endpoints around the disk belong to distinct circles. In a small exterior collar reconnect the two neighboring leads without crossings by a cup and a cap. This joins the two circles, reducing their number by one and preserving a planar exterior matching. Iterate to one circle.

Thus even under (M) we have not bounded the scalar on isolated unit knots. Every local knot with $V=1$ passes the matching tests on a single arc. Neither existence of a nonconstant coloring of a unit nor a violation of the boundary conclusion has been proved.
