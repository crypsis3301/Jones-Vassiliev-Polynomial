# Counting at exact ordinary genus via white triangles

Trial 17, developer for route 1. Starting points are [the three routes](../jones-trial-16/FINITENESS-ROUTES.md) (SHA-256 prefix `9b028b86`), [the counting argument](../jones-trial-16/cost.md) and the [Jones project at ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76c90e6d98f90120aca6980a79e43abd7a). This is a proposed proof with a reproducible arithmetic check.

## Statement and consequence

Write $c(K)$ for minimum crossing number and $g(K)$ for ordinary Seifert genus. Over **all oriented classical knot types in the three-sphere**, distinguishing distinct mirrors, the following series converges for each pair shown.

```math
\sum_K d^{-c(K)} u^{c(K)-2g(K)} < \infty ,
\qquad
(d,u)\in\{(9.95,1),(9.90,3/4),(9.85,1/2),(9.80,1/4)\}.
```

In particular the count through $N$ crossings is $o(9.95^N)$, below the base-10 obstruction for the independent assignments of [Trial 16, Section 6](../jones-trial-16/cost.md#6-a-numerical-obstruction). The new restriction couples assignments on arbitrarily large polyhedral templates. No claim of priority in the literature is intended.

If $P$ is any hypothetical oriented nontrivial prime Jones unit, let $a=c(P)$, $h=g(P)$ and $N=na+\lceil\sqrt n\rceil$. For the number $F_P(n)$ of oriented units with $c(K)\le N$ and $g(K)=nh$ this gives

```math
 F_P(n)=o\left(\min_{(d,u)} d^N u^{-(N-2nh)}\right).
```

Indeed divide each count by the indicated bound for one pair and apply dominated convergence, using $(u/d)^{N-c(K)}\le1$ on that slice. The same argument without the genus condition applies at $u=1$. For instance the second pair improves the leading base over the first if $(a-2h)/a<\log(9.95/9.90)/\log(4/3)$. We have no such hypothesis on $P$.

All these bounds remain exponential. The polynomial subsequence bound equivalent to finiteness of the number $q$ of prime units is **open**. Even infinitely many formal prime directions with linearly increasing costs and genera satisfy such convergence. For example one generator of cost $3j$ and genus $j$ for each $j\ge1$, with both quantities additive, gives convergent Euler products for every pair. A use of the Jones condition controlling the remaining descriptions is missing.

## 1. Choosing representatives

Choose a minimum-crossing diagram and checkerboard coloring maximizing the number of black faces among all such choices for the knot. This maximum exists by Euler's formula. A triangular white region bounded by three distinct crossings cannot admit a Reidemeister III move. Inside a move disk the six boundary sectors remain separate in both diagrams and the single interior triangle changes color. A move from white to black therefore raises the number of black faces by one. For three single crossings surrounding this triangle, precisely six of the eight assignments admit the move. They give the six linear orders of the heights of the three local strands. The two cyclic orders of pairwise comparisons survive.

Split the chosen diagram at diagrammatic connected sums into diagrammatically prime minimum diagrams as in [Trial 16, Section 5](../jones-trial-16/cost.md#5-from-diagrams-to-all-types-and-the-visibility-exponent). Every positive-cost piece is nontrivial, since replacing any piece by a cheaper drawing would reduce the total. Each piece separately admits the same maximization property with its inherited coloring. Indeed gluing diagrams along arcs with compatible colors merges exactly one pair of black faces and one pair of white faces. A better drawing of a piece can be used to form the whole oriented sum with the original black count increased. The arc for an oriented gluing can always be chosen with either color to its left, since this color switches on passing through any crossing. Thus the triangle test applies even if it uses a former gluing arc.

Delete one crossing of such a prime diagram. Use the hierarchy of [Sundberg and Thistlethwaite, pp. 335–339](https://msp.org/pjm/1998/182-2/pjm-v182-n2-p06-p.pdf#page=7) and the collections of free twists and designated rational children proved in [Trial 16, Sections 1–2](../jones-trial-16/cost.md#1-tangle-descriptions). We impose the white triangle test on each basic polyhedral template at triangles that avoid the deleted vertex and use only single-crossing slots. Such a triangle is an actual region of the original diagram. In fact a triangle wholly within the template is unchanged by any substitution elsewhere. Flyping a free crossing at a sum can turn a whole child over about the horizontal or vertical axis. This preserves the coloring on boundary sectors, since opposite sectors have equal color, and turns a move disk within that child into a move disk with the same feasibility. The signs can be restored after such turns. Thus one may apply the test before the collection, or track the same interior triangles through the turns. Rational replacements occur in disjoint slots. There is no extra factor of two per template for colors. The colors on the child disks are determined by the parent coloring, since the four sectors at each child alternate. We allow two choices at the root.

## 2. Weight of a polyhedral template

Write $x=1/d$. Budget $w=257/1000$ for the weight of all choices per slot, including weight $x$ for each of the two single crossings. The bookkeeping to achieve this budget is given below. Any unused budget can be filled by dummy nonsingle choices for an upper bound. At a template of $k$ slots with $t$ white triangular faces avoiding the deleted vertex, the sum of the allowed assignment weights is at most

```math
 w^k\left(1-\tfrac34(2x/w)^3\right)^{t/2}\le w^k z^t,\qquad z=805/1000 .
```

To see this, give the choices at distinct slots independent probability equal to weight divided by $w$. The indicator of passing any one triangle test has expectation $1-\tfrac34(2x/w)^3$. Each variable occurs in at most two tests, since a crossing has two white sectors. Apply Cauchy–Schwarz in one variable at a time to the product of indicators, inserting a constant one where necessary. Each affected factor $f$ is replaced by $(\mathbb E_i f^2)^{1/2}$ and at most two factors depend on any remaining variable. At the end each indicator contributes the square root of its expectation.

To bound the generating series above $w=1/4$ we need a supply of triangles in the templates. [Sundberg and Thistlethwaite, Figure 7 and equation (3)](https://msp.org/pjm/1998/182-2/pjm-v182-n2-p06-p.pdf#page=8) identify templates with rooted 3-connected maps on $k+1$ edges. With the other prescribed boundary coloring use a quarter-turn of the disk. In the angular quadrangulation of such a map, vertices correspond to the two colors of regions of the completed template, and quadrangular faces to its crossings, including the distinguished deleted vertex. A degree-three vertex corresponds to a triangular region. These triangles have distinct crossings because the map and its dual are simple and 3-connected.

Use [Fusy, Poulalhon and Schaeffer, Theorems 3.1, 4.7, 4.8 and Lemma 5.1](https://igm.univ-mlv.fr/~fusy/Articles/FuPoScArticle.pdf). Removing the root edge of the angular quadrangulation opens the root face and its neighbor into an outer hexagon and injects the maps into rooted irreducible dissections with $m=k-3$ inner vertices. Inner vertices keep their degrees. Every white inner vertex of degree three therefore supplies an eligible triangle. The dissections correspond to plane binary trees with $m$ trivalent nodes and $m+2$ stems. With colors fixed by the root of the dissection, marking a stem gives a rooted bicolored binary tree with at most three preimages. In the reverse construction the root of the outer hexagon has three placements of the required color. We sum over both choices of the color of the tree's root node. We can enlarge the dissection class by forgetting the undecomposability requirement.

## 3. A local certificate in the tree

Read a rooted tree in the counterclockwise contour order of [the closure algorithm, Section 4.1](https://igm.univ-mlv.fr/~fusy/Articles/FuPoScArticle.pdf#page=9), calling the first child left and the second right. An empty child is a stem. In the contour write $S$ for a stem and $E$ for the traversal of an entire edge. Local closure replaces $SEEE$ by $E$ and attaches a new half-edge at the terminal corner of the third step. Completion attaches the remaining stems to the outer hexagon.

A corner immediately after $S$, $SE$ or $SEE$ in the initial contour receives no new half-edge. Indeed the indicated stem cannot close up to or before the corner. A closure swallowing that stem must pass the corner and puts it strictly inside the consumed contour segment. Equivalently, the first replacement touching the indicated suffix must start at that stem and consume a third step beyond the corner. All other replacements leave the suffix intact. Thus a node with this protection at all three corners stays of degree three.

Count one mark at a white node if

* it is a right child, and its left sibling is empty or has empty right child,
* each of its own children is empty, has empty right child, or has a nonempty right child whose right child is empty.

For the entry corner the two possibilities give $SE$ and $SEE$. For the two successive child returns they give $S$, $SE$ and $SEE$. Each mark thus certifies a different white triangle, independently of the choice of the root stem. The set of marked nodes may change with that choice. For each rooting $z^t$ is bounded above by $z$ raised to the number of marks. Summing over all $m+2$ markings of the root stem gives the bound

```math
 \sum_{\text{templates of size }k} z^t\le
 \frac{3}{m+2}[s^m]\,A(s)
```

where $A$ counts both colors of nonempty rooted trees by nodes and weights each mark by $z$.

For clarity, split nonempty black-rooted trees into $b$ and $c$, according as their right child is empty or has empty right child ($b$), or neither ($c$). Put

```math
 H=1+s(1+b+c),\qquad U=1+s(1+b+c)^2 .
```

These count white children including the empty choice, with the left-sibling test for $H$ and unrestricted for $U$. A white root itself has no mark until attached. In an eligible white right child both black children are empty or in $b$. This gives

```math
 b=s H\big[U-(1-z)s(1+b)\big],\qquad
 c=s\big[U(U-H)-(1-z)Hs(1+b)b\big],\qquad
 A=U-1+b+c.
```

Indeed in $b$ a marked white right child must have empty right child, while in $c$ its right child must be in $b$. Both recursions have nonnegative expanded coefficients in $s,b,c$ for fixed $0\le z\le1$ by the selection of these subsets. Iteration from zero at $s=w$ is bounded by $b_*=0.72,\ c_*=0.21$ as checked below. With $U_*=1+w(1+b_*+c_*)^2$ we have $A(w)\le U_*-1+b_*+c_*$.

For $k\le M=100$ use the exact unweighted counts $Q_k$ from [Trial 16](../jones-trial-16/cost.md#1-tangle-descriptions). For larger $k$ use the tree bound with $m+2=k-1\ge M$. To bound the tail of $A$ subtract a lower bound for its initial terms. There are $2C_m$ rooted trees with colors, $C_m=\binom{2m}m/(m+1)$, and at most $m-1$ marks. Hence the polyhedral weight before the five-slot exclusion is bounded by

```math
 L=\sum_{k=5}^M Q_k w^k+
 \frac{3w^3}{M}\left(U_*-1+b_*+c_*
 -2\sum_{m=1}^{M-3}C_m w^m z^{m-1}\right).
```

## 4. Using ordinary genus

Only at **direct slots of a polyhedral template** group some choices of designated rational children together. Within each group the choices have identical endpoint pairings. This preserves the one-component test and, for a knot, determines the same orientation on the boundary arcs up to simultaneous reversal. Each group consists entirely of nonsingle choices, so the triangle tests are unchanged.

* Group the horizontal and vertical pure three-crossing twists with both signs. They all give the diagonal pairing. For oriented diagonal strands, the two incoming ends are adjacent. Exactly one axis has antiparallel strands in the twist, producing two internal Seifert circles. The total weight $4x^3$ can be replaced by $2x^3(1+u^2)$.
* Group a vertical pure two-crossing twist with the same tangle followed on its right by one horizontal crossing of the continued fraction sign. These are the designated fractions of magnitudes $1/2$ and $3/2$. Include both signs. Each pairs the two left ends and the two right ends. The extra crossing switches the two right ends, reversing the orientation along the right strand of the vertical block for fixed boundary orientations. Thus either the shorter or the longer choice has an antiparallel double twist, giving one internal Seifert circle. The weight $2x^2+2x^3$ is at most $2x^2+2ux^3$ **after weighting by those circles**, since $x\le1$. Use the rotated group for the other nondiagonal pairing.

In an antiparallel twist of length $\ell$, the oriented smoothings close each of the $\ell-1$ bigons into separate circles. These circles in distinct counted slots are disjoint. The chosen diagrams after the relative rational replacements have the original minimum cost $c$. If there are $s_D$ Seifert circles, then $c-2g(K)\ge s_D-1$ by Seifert's algorithm, since its surface need not be minimal. A circle through the deleted crossing after restoration lies outside the collection of counted circles. Thus $u^{c-2g(K)}$ is bounded above by the product of the indicated circle weights.

More explicitly, first fix a description with the grouped slots left unresolved. If it closes to a knot, all resolutions have the same boundary orientations in each group, up to reversing all arrows, by tracing the single component. Summing the circle weights over resolutions is bounded by the product of the stated group budgets. If it fails to close to a knot, its contribution is zero. This allows us to use the orientation-independent budgets in the recursion without imposing orientation choices on each slot. All tests we retain are invariant within the groups. No discount is applied to rational children at sums.

## 5. Closing the recursion and the type count

Use the rational weights $R=x^2/(1-2x)$, $E=x^2(1-x)/(1-x-2x^2)$ and $O=R-E$ from [Trial 16, Section 2](../jones-trial-16/cost.md#2-rational-children-and-their-costs). The total discount at a polyhedral slot and the remaining diagonal single or designated rational weight are respectively

```math
 J=4x^3(1-u)+2x^3(1-u^2),\qquad D=2x+2O-2x^3(1-u^2).
```

At the unique five-slot template the four equatorial slots cannot all have diagonal pairings because this would close a component. At the padded slot weight $w$ forbid just the choices of total weight $D^4 w$, as in [Trial 16, Section 3](../jones-trial-16/cost.md#3-three-local-exclusions). This subtraction applies to the unweighted five-slot term $w^5$ in $L$. It does not overlap a triangle discount.

For the polyhedral and one-axis non-designated sum budgets respectively take

```math
 P_*=L-D^4w,\qquad X_*=(w-2x-4R+J-P_*)/2 .
```

The identity $2x+4R-J+2X_*+P_*=w$ supplies the required slot budget. At sums we keep the exclusion of two even-denominator children from Trial 16. With $a_j=X_*+P_*+jO,\ t_j=jE$, put

```math
 S_j=\frac{a_j^2}{1-a_j}+t_j\big((1-a_j)^{-2}-1\big).
```

These are ordered sequences of length at least two with at most one even-denominator child. With a free twist only one sign of rational children is possible. A single remaining child must then be outside the designated rational class. The required inequality is exactly

```math
 X_*\ge S_2+\frac{2x}{1-x}(X_*+P_*+S_1).
```

Induct on hierarchy depth, allowing all designated rationals at the outset. Add dummy nonsingle choices at each polyhedral slot to fill the budget $w$ and keep the indicated exclusions. The two budgets bound every depth, hence all finite descriptions. The outer tangle at the deleted crossing has weight at most $w+J$ because a root rational tangle receives no discount. Allowing two closing crossings, two orientations and two colors gives weight at most $8x(w+J)$ for the sum over oriented piece types. Each type can be represented by one of the counted descriptions and its weight is dominated as in Section 4.

Finally every knot admits a multiset of those pieces with additive cost by diagrammatic splitting. Ordinary genus is additive under connected sum, so the weights multiply. A multiset determines a unique oriented type. Each piece has weight at most $x<1$, hence the Euler product over pieces is at most $\exp(8x(w+J)/(1-x))$. This proves the series estimate without assuming crossing number additivity for arbitrary connected sums.

## 6. Reproducible arithmetic check

This uses the coefficient recursion obtained by multiplying the first fraction in [the formula for $Q$](../jones-trial-16/cost.md#1-tangle-descriptions) by $2(s+2)^3$. Its other terms contribute $-2(-1)^i$ for $i\ge5$. The exact rational checks give gaps greater than $0.00060$ and $0.00182$ for the tree recursions and greater than $0.00011$ for every sum recursion.

```python
from fractions import Fraction as F
from math import comb
w,z,b,c=map(F,("0.257","0.805","0.72","0.21"))
H=1+w*(1+b+c)
U=1+w*(1+b+c)**2
print('supersoln gaps',float(b-w*H*(U-(1-z)*w*(1+b))),float(c-w*(U*(U-H)-(1-z)*H*w*(1+b)*b)))
assert b>w*H*(U-(1-z)*w*(1+b))
assert c>w*(U*(U-H)-(1-z)*H*w*(1+b)*b)
N=100
q={-3:0,-2:0,-1:0}
r=F(1)
L=0
for i in range(N+1):
    q[i]=(r+{0:-1,1:-10,2:2}.get(i,0)-24*q[i-1]-12*q[i-2]-2*q[i-3])/16
    r*=F(4*i-6,i+1)
    if i>=5: L+=(q[i]-2*(-1)**i)*w**i
T=U-1+b+c-2*sum(F(comb(2*i,i),i+1)*w**i*z**(i-1) for i in range(1,N-2))
L+=3*w**3*T/N
print('poly',float(L))
for d,u in [(F("9.95"),F(1)),(F("9.9"),F("0.75")),(F("9.85"),F("0.5")),(F("9.8"),F("0.25"))]:
    x=1/d
    assert z**2 >= 1-F(3,4)*(2*x/w)**3
    R=x*x/(1-2*x)
    E=x*x*(1-x)/(1-x-2*x*x)
    O=R-E
    D=2*x+2*O-2*x**3*(1-u*u)
    J=4*x**3*(1-u)+2*x**3*(1-u*u)
    P=L-D**4*w
    X=(w-2*x-4*R+J-P)/2
    Y=X+P
    assert min(X,P)>0 and Y+2*O<1
    def S(j):
        a,t=Y+j*O,j*E
        return a*a/(1-a)+t*((1-a)**-2-1)
    gap=X-S(2)-2*x/(1-x)*(Y+S(1))
    print(float(d),float(u),float(P),float(X),float(gap))
    assert gap > F(11,100000)
```
