# Independent review of the cut argument

**Verdict.** The square-root bound in [cut-target.md](cut-target.md) holds for the usual classical link complex over every field and for the marked quotient. I reviewed the supplied target and the characteristic-two version of [separator.md](separator.md), which stated $68\sqrt n$. The conventions checked were the [local marked reduction](../../Detection_1/JVP_escape.tex) and [local half-quantum rows](../../Detection_6/jones-intervals.tex). The project baseline is specified in [target.md](target.md). My review covers the torsion bound and its interpretation by graded pairs. It leaves the probabilistic estimates to the separate review.

For a classical $n$-crossing diagram, let $b$ be the maximum exponent of $H$-primary homology torsion in either the unreduced or the once-marked reduced Bar–Natan complex over $F[H]$, with $b=0$ if there is none. The proof below yields
$$
 b\le 32\sqrt n \quad\text{by Lipton–Tarjan},\qquad
 b\le 24\sqrt n \quad\text{by Alon–Seymour–Thomas}.
$$
The second estimate uses only a stronger published separator constant. Neither estimate depends on the field, the number of link components, the marking or any Jones polynomial assumption.

## The complex and the potentially problematic saddles

Take $A=F[H][X]/(X^2-HX)$ with trace $\epsilon(1)=0$, $\epsilon(X)=1$. The basis trace-dual to $1,X$ is $X-H,1$. Thus
$$
 \Delta 1=1\otimes X+X\otimes1-H\,1\otimes1,\qquad
 \Delta X=X\otimes X .
$$
These agree in characteristic two with [Alishahi, §2](https://arxiv.org/pdf/1710.07874#page=3). For all characteristics, choose a field extension $k/F$ with $\iota^2=-1$ and put $R=k[u]$, $H=u^2$. One can take $\iota=1$ in characteristic two. This is a faithfully flat extension since $R$ is free over $F[H]$, using a field basis and $1,u$. An elementary summand $F[H]/(H^a)$ therefore contributes $R/(u^{2a})$ in homology.

Invert $u$ and set
$$
 e_0=1-X/H,\quad e_1=X/H,\quad
 d_0=\iota u,\quad d_1=u,\quad v_i=d_i e_i .
$$
Evaluation at $X=iH$ selects $e_i$. Orthogonality and $\Delta e_i=d_i^2 e_i\otimes e_i$ give
$$
 m(v_i\otimes v_j)=[i=j]d_i v_i,\qquad \Delta v_i=d_i v_i\otimes v_i .
$$
In particular the factor for color zero in odd characteristic requires the sign in $d_0^2=-H$.

I used the following auxiliary free complex for any planar piece obtained by cuts. Fix colors at all old ends. At a smoothing use one copy of $A\otimes R$ for each circle, with tensor products over $R$ after extension. Each interval has a scalar factor if its ends agree and gives zero otherwise. This rule **defines** the modules. Imposing incompatible endpoint eigenvalues as quotient relations instead could introduce torsion.

After localization, a state amounts to a smoothing and an assignment of colors to all strand segments, including standalone components, constant through each smoothing. A cube edge preserves this assignment and acts with coefficient $d_i$ times the usual cube sign when all four local ends have color $i$, and is zero otherwise. A fixed assignment allows zero, one or both choices at each crossing independently. The two smoothing matchings together connect all four ends, so both choices occur exactly at monochromatic crossings. Every nonempty block is a signed cube of scalar isomorphisms. The differential squares to zero and every block with a free choice is contractible. Localized homology is therefore free. All torsion of the integral $R$ complex, once defined, is $u$-primary.

To check integrality in the original basis, remove a crossing disk and trace the four ports outside it in the other resolved strands. The following list is exhaustive.

* If the ports are paired by two paths, their matching is noncrossing on the sphere. It equals one of the two smoothings. The operation is $m$ or $\Delta$ on closed circles. A closed one-circle to one-circle transition is impossible in this situation.
* If the outside has one port pair and two paths to endpoints, an adjacent port pair gives an interval and a circle on one side and an interval on the other. A merge evaluates the circle at $X=iH$. A split inserts $d_i^2e_i$, which equals $X-H$ for $i=0$ and $X$ for $i=1$. An opposite port pair gives one interval on each side, with coefficient $d_i$ on compatible states. This last case matters when endpoints can lie in different faces.
* If all four paths reach endpoints, two intervals are reconnected. Compatibility on both sides requires a single common color and the coefficient is $d_i$.

In these formulas all uninvolved components are unchanged. Incompatible states or edges contribute zero. The integral maps have square-zero differential by injectivity into the localization. With no endpoints the first case gives exactly the usual signed cube. The auxiliary construction needs no invariance theorem for tangles.

Cutting at one marked point and prescribing color zero at both ends gives precisely the quotient by $X$ at the mark. Every smoothing then has one interval. The quotient of the split of $1$ is $X-H$ on the new circle, and a merge evaluates its other input at zero. This also identifies the quotient with the ideal $(X-H)$ by multiplication, up to an overall grading shift. In characteristic two, $X\mapsto X+H$ interchanges the two marked colors and preserves both saddle maps. In odd characteristic, the color swap $X\mapsto H-X$ commutes with $m$ and anticommutes with $\Delta$. To compare the two reductions one can correct it at a closed smoothing of cube height $j$ and circle count $c$ by the sign $(-1)^{(j+c-c_0)/2}$, with $c_0$ the count at height zero. The exponent increases by one on splits and remains fixed on merges. Alternatively the same cut proof works directly with either prescribed color.

## Why the denominator loss is uniform

Make $m$ more cuts. Let $D$ sum the resulting complexes over all new colors matched at the two ends of each cut. Write $C$ for the parent and $r$ for an upper bound, over all smoothings, on the number of **closed parent circles opened**. Gluing gives a bijection of localized colored bases. The coefficient on a cube edge is the same $d_i$ on both sides even if the operation changes from a split to a reconnection. With identical crossing orders this gives a chain isomorphism $P:C[u^{-1}]\to D[u^{-1}]$.

A previously open interval carries its color throughout, so cutting it costs no basis change. An untouched circle is the identical free factor on both sides. Each opened circle, regardless of the number of cuts on it, incurs just one change in either direction, described by
$$
 1=v_0/d_0+v_1/d_1,\qquad X=u v_1,\qquad
 v_0=\iota u-\iota X/u,\quad v_1=X/u .
$$
Consequently $u^rP$ and $u^rP^{-1}$ are integral chain maps and both composites are exactly multiplication by $u^{2r}$. Varying the power at individual cube vertices could spoil the chain map. The common bound $r$ avoids this problem.

Let $t$ be the maximum $u$-torsion exponent. Applying these maps to torsion gives $t(C)\le 2r+t(D)$. For fixed endpoint colors, disjoint pieces give a tensor product over $R$. One may order crossings by piece before starting the construction, using cube height for the cochain degrees and applying the global shift afterwards. Equivalently, reordering crossings multiplies each state by the sign of the induced permutation of its 1-resolved crossings. This supplies the Koszul signs also in odd characteristic.

The tensor bound follows by splitting each bounded finite free complex over the PID into one-term pieces and pairs with arrows $u^a$ up to units. Indeed Smith reduction on the earliest nonzero differential splits its nonzero pairs because the next map to a free module kills each target. Repeat on the remainder. Any tensor summand containing such a pair is killed on homology by $u^a$ via the reverse-arrow homotopy on that factor, with the usual tensor signs. A tensor of one-term pieces is free. Taking the maximum over direct sums now gives
$$
 \frac{t(C)}2\ \le\ r+\max_{\text{pieces and colors}}\frac{t(C_{\rm piece})}2 .
$$
This argument avoids any need to control extensions between the tensor and Tor terms of a Künneth sequence.

## Graph recursion and constants

For arbitrary cuts $r\le m$. For cuts only **between distinct vertex groups**, one may take $r=\lfloor m/2\rfloor$. Indeed the sequence of vertex groups on a resolved circle is cyclic. If it changes at all it changes at least twice, and different circles use disjoint cut points. For three or more groups the number of changes can be odd. A cut on a loop within one group would invalidate this improvement.

Omit crossingless free or zero factors. For $n=0$ there is no torsion. At $n=1$ cut the at most two loop edges, using the general cost $r\le 2$. The remaining crossing with four fixed ends has at most two scalar terms, with a unit multiple of $u$ between them if both occur. Thus $t/2\le 5/2$ even with the loops.

For $n\ge2$ apply the planar separator theorem to the simple graph of remaining crossings, forgetting multiplicities and loops only for finding the partition. Take groups $A,B$ with no adjacency between them, each of size at most $2n/3$, and one group per separator vertex. Cut every intergroup edge, counting parallel edges and leaving all loops intact. Previously prescribed endpoints remain on their pieces. The number $m$ of cuts is at most four times the number of separator vertices. Each group, including each singleton, has size at most $2n/3$.

* [Lipton–Tarjan](https://doi.org/10.1137/0136016) give at most $2\sqrt{2n}$ separator vertices, hence $r\le4\sqrt{2n}$. Induction on $t/2$ works since $4\sqrt2+32\sqrt{2/3}<32$.
* [Alon–Seymour–Thomas](https://doi.org/10.1137/S0895480191198768) give at most $\tfrac32\sqrt{2n}$ separator vertices, hence $r\le3\sqrt{2n}$. The same induction works since $3\sqrt2+24\sqrt{2/3}<24$.

The induction bounds $t/2$ as a real number over **all** endpoint colorings, including pieces with odd $u$-exponents. At the original link or marked quotient an $H$-exponent $a$ gives $2a\le t$, as required. The target's original method, cutting even the separator loops and using $r\le m$, also works if applied at every positive size including one. Its bound is $\frac12+8\sqrt{2n}/(1-\sqrt{2/3})<63\sqrt n$ for $n\ge1$. The earlier two-group argument in [separator.md](separator.md) likewise suffices for its stated constant.

## Lee variables and the row consequence

Suppose $\operatorname{char}F\ne 2$. In the homogeneous Lee complex over $F[T]$ use $Y^2=T$ with $\epsilon(Y)=1$, $\epsilon(1)=0$. Under the free base change $T=H^2/4$, set $Y=X-H/2$. Then $\Delta 1=1\otimes Y+Y\otimes1$ and $\Delta Y=Y\otimes Y+T\,1\otimes1$. Thus the unreduced complexes agree after extension. A $T^a$ torsion summand gives $H^{2a}$, so the $24\sqrt n$ estimate gives $a\le12\sqrt n$.

For a mark, distinguish the polynomial variable $Y_p$ acting on the marked circle, where $Y_p^2=T$. The Lee complex is free termwise over $F[Y_p]$. Base change along $Y_p\mapsto-H/2$ is a ring isomorphism to $F[H]$ and implements the reduced quotient $X_p=0$. Hence the $Y_p$-exponents are preserved and bounded by $24\sqrt n$. Setting $Y_p=0$ over the original polynomial ring would force $T=0$. The doubling statement concerns the unreduced $T$-variable. Compare [Schütz, §§2–3](https://arxiv.org/pdf/2412.05156), which uses a different scaling.

For a marked knot the unique localized survivor can also be seen by following the original strand and changing color at each crossing passage. This makes the two opposite ports differ on both strands, exactly the condition for a single smoothing choice. There are $2n$ passages, so a marked starting color gives one consistent assignment. For the integral graded decomposition see [Lewark–Zibrowius, Theorem 3.16](https://arxiv.org/pdf/2208.13612#page=18). A homogeneous arrow $H^a$ with $a>0$ becomes a pair at $H=0$ in adjacent cohomological degrees and quantum degrees differing by $2a$. A unit arrow contributes nothing. Thus the $(h-1)/2$ pairs in reduced mod-two homology of rank $h$ have positive half-quantum jumps at most $24\sqrt n$. For nontrivial knots $h\ge3$ by [Kronheimer–Mrowka](https://arxiv.org/abs/1005.4346), universal coefficients and the odd rank. Pigeonholing gives at least $h/(72\sqrt n)$ disjoint pairs of a common jump.

I found related bounds from [unknotting number](https://arxiv.org/abs/1710.07874) and [Turaev genus](https://arxiv.org/abs/2002.05247) and the preceding graded and Lee comparisons. The targeted search did not establish priority for the crossing-number estimate. The result constrains homological cancellations even for a hypothetical Jones unit. It does not by itself prove finiteness of prime units or ordinary Jones detection.
