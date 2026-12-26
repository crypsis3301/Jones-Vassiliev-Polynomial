# A strict gap at every finite stage of the Jones tests

Starting point [target](target.md) and the local Jones archive at
`9886e08473f894aaa4a4941c458e15037a510631`, especially
[Note 03, §§16–23](../../Detection_7/jones-moment-03/transfer.tex)
and [Note 04, §§1–8](../../Detection_7/jones-moment-04/analytic.md).
This is a candidate proof. Its new ingredient is a tangle whose two bracket coordinates vanish at a fresh specialization while its insertion preserves the earlier tests.

## Statement

Use classical knots in the three-sphere with ordinary normalized Jones polynomial. Let $B_N$ count distinct oriented types with $V_K=1$ through minimum crossing number $N$, including the unknot. Let $P_N$ count nontrivial oriented prime types among them. All counts distinguish mirrors and reversals when different.

Let $S$ be any fixed finite list of tests $V_K(t)=1$ at roots of unity in characteristic zero or at units of finite commutative rings. In particular this includes any finite ring quotient of the Laurent polynomial ring, so one can use any fixed number of Taylor coefficients to any fixed modular precision. Require determinant one separately. Let $D_S(n)$ be the number of ordered rooted descriptions of cost $n$ satisfying these conditions as defined below. Write $D_S[ N ]=\sum_{n\le N}D_S(n)$.

**Claim.** The growth rate $\alpha_S=\lim_N D_S[N]^{1/N}$ exists and belongs to $(1,9.19]$. There is an explicit odd prime $m$ such that, adjoining the single test $V_K(-2)=1\pmod m$ to get $S'$, one has

$$
 \limsup_{N\to\infty} P_N^{1/N}
 \ \le\ \limsup_{N\to\infty} B_N^{1/N}
 \ \le\ \alpha_{S'} < \alpha_S .
$$

Either convention for mirroring the variable works after a corresponding convention choice for the signed twist used in the construction. In particular for some $b_S>0$,
$$
 \sum_{V_K=1}\alpha_S^{-c(K)}e^{b_S c(K)} < \infty.
$$
For the original **Note 03 grammar** the same conclusion holds with its own $\alpha_S$ and ceiling $9.4$. With $S$ empty this improves the factor $\exp(b\log^2(2+c))$ at that exact comparison radius to $\exp(b'c)$. The numerical ceiling $9.19$ in the sharpened grammar is inherited and the extra gap may be extremely small. This proof does not compute the true rate of knot types.

### Grammar and inherited inputs

Begin with the unpadded syntax in Note 03, §§16–17. Each record has one crossing for reclosure, its sign, the boundary checkerboard color and the rooted tangle. The tangle is a single crossing, a sum, or a rooted basic polyhedron with a tangle in each slot. In a horizontal sum take an ordered list of vertical sums or polyhedra, followed by an optional free horizontal twist. There are at least two summands counting the free crossings individually. A vertical sum follows the rotated rule. A pure twist or a nonempty free twist with just one designated rational child is designated rational. Use the canonical proper fractions for designated children, ending in a twist of length at least two. In a sum the free twist forces the sign of each designated rational child. At most one such denominator is even and at most one equals three. Apply the five-slot equator exclusion for designated diagonal children and the white triangle sign tests. Require one component and determinant one in the reclosure and impose $S$. For the older grammar the exposed slots are the single crossings and favorably oriented pure twists.

For the sharpened grammar apply Note 04, §§1–2. Count as exposed any sum with a nonempty free twist presenting white ends on its axis. At a sum with no free twist write its designated signed fractions as residues $r_i\in(0,1)$ or $r_i-1$. For a fixed number of negatives require their positions to maximize the combined black count and break ties by earliest positions. This selection chooses the largest individual gains with a fixed tie order. It is stable under deleting arbitrary positions from the eligible list if one keeps the remaining sign choices and their resulting negative count. Eligible here means a child is still designated rational.

Use three established inputs of those notes.

1. Every minimum drawing maximizing black regions can be split along diagrammatic connected sums. Each positive-cost piece is itself minimal, and for units is a unit. Every such piece has one of the described records of its minimum cost, by the hierarchy, flypes and sign selection. For the unit assertion one uses multiplicativity, $V(1)=1$ and $V'(1)=0$. This is where the comparison upper bound enters the counting of actual types.
2. The summed description weights at $x=1/9.19$ are finite by Note 04, §§3–8 and its [independent check](../../Detection_7/jones-moment-04/count-review.md). For $T=0$ its padded lists even omit the denominator-three test. The analogue at $1/9.4$ holds for the older grammar. Additional tests only decrease the masses.
3. An ordered horizontal sum of rational children may change two opposite signs by adding $1$ to a negative and subtracting $1$ from a positive. The paired flype operation is an isotopy relative to the whole row, preserving cost. See Note 04, §2. For a row of only rational children, it lets us apply the sign selection at will with no other data to change. In the argument below we only normalize the inserted rows themselves.

These are counts of descriptions with the stated syntactic conditions, without a global minimality test. Each record determines a knot up to orientation. No lower bound for the number of distinct types follows from having many records.

## 1. Choosing a specialization

Use the bracket algebra of two horizontal strands with horizontal identity $I$, vertical matching $e$, and $e^2=\delta e$ with $\delta=-A^2-A^{-2}$. Use the twist convention $[1]=AI+A^{-1}e$, $t=A^{-4}$. Choose the Fox sign and positive rational tangle convention consistently with this crossing. The two eigenvalues of $[1]$ are $A$ and $-A^{-3}$. Rotation exchanges the two coefficients.

At each old test extend the coefficient ring to include $A$ with $A^4=t^{-1}$. For a finite ring use the free rank-four monic extension, which remains finite and contains the original ring injectively. The crossing is a unit with inverse the opposite crossing and hence has finite order. For a complex root of unity $t\ne-1$ the two eigenvalues are distinct roots of unity, so the crossing again has finite order. The test at $-1$ follows from determinant one, since $V(-1)\equiv V(1)-2V'(1)=1\pmod4$. Choose an even common multiple $M$ of the crossing orders, also including each $\ell-1$ for the prime characteristics $\ell$ already used. At the empty list one may take $M=2$.

Take an odd prime $q\equiv1\pmod M$. For instance any prime divisor of $\Phi_M(M)$ works. Its characteristic does not divide $M$, since $M\ge2$ and $\Phi_M(0)=1$. The order of $M$ modulo such a divisor is $M$ by the square-free factorization of $X^M-1$ there. Now choose a prime
$$
 m\mid 3\cdot 2^{q-1}-1,\qquad m\not\equiv1\pmod q.
$$
Such a divisor exists since the integer is $2\bmod q$ by Fermat. It is odd and different from $3$ and $q$. Thus $q$ is coprime to $\operatorname{ord}_m(2)$ and to $M$. No old odd prime characteristic dividing the chosen period through $\ell-1$ can recur, because then the integer would be $2\bmod\ell$. Select $L\ge2$ with
$$
 p=q+Lq^2+1\equiv0\pmod{\operatorname{lcm}(M,\operatorname{ord}_m(2))},
 \qquad s=qL+1 .
$$
There are arbitrarily large such $L$ by invertibility of $q$. We have $p=qs+1$, $L\equiv-2\pmod M$, and $p,q,s$ are pairwise coprime with only $p$ even.

## 2. A marker with identity action at the old tests

In a horizontal sum of rational tangles use
$$
 T=(-1/p)+(1/q)+(-L/s),\qquad
 R=\operatorname{rot}(T),\qquad H=R+\bar R .
$$
A bar switches all crossings. Before any canonical sign choice the costs of $T,R$ are $\tau=p+2q+L$, because $L/s=1/(q+1/L)$. Each $T$ row has three designated children, no free twist, and legal denominator lists. It is syntactically undesignated. All rows can be put in the required canonical sign form for either boundary color by input 3. An isotopy of a row remains an isotopy after insertion. Thus the calculations can be done before these changes, including the normalization of the Jones polynomial.

**Fox colors and pairing.** In the notation of Note 03, §18, the horizontal difference $k$ adds on horizontal sums and the vertical difference $h$ agrees across the row. For a rational $a/b$, $(k,h)=(a,b)u$ with unique interior given the top left color and $u$. In $T$ write
$$
 h=p u=q v=s w,\qquad k=-u+v-Lw.
$$
The numerator $-qs+ps-Lpq=(p-q)s-Lpq$ equals $1$. Multiplication of the expression for $k$ by $qs,ps,pq$ respectively yields $u=qs k$, $v=ps k$, $w=pq k$. This uses no division and conversely gives all solutions. After rotation $R$ therefore acts on colors as an integer twist $-pqs$ with unique interior given the left colors. The mirror acts as $+pqs$. Consequently $H$ acts as the horizontal identity over every prime field. Applying this at two shows that $R$ and its mirror both have two horizontal through strands without closed components, since $pqs$ is even and mod-two Fox colors are arbitrary constants on the strands. The same holds for $H$.

**Old brackets.** Write $\mathrm{rot}$ for quarter-turn, acting as negative reciprocal on rational fractions. The three children of $T$ are
$$
 \mathrm{rot}([p]),\quad \mathrm{rot}([-q]),\quad
 \mathrm{rot}([q]+\mathrm{rot}([-L])) .
$$
At each old test the brackets agree respectively with those of $e,[1],[-2]$ up to signed monomials, by reducing the twists to $0,-1,1,2$ in their displayed positions. The last equality also follows by rational isotopy since $-1/(1-1/2)=-2$. Thus $T$ has the bracket of a signed monomial times $e$, using $e[1]=-A^{-3}e$. Mirroring gives the inverse monomial times $e$ by the same period reduction for opposite twists. Rotation makes these horizontal identities. Hence $H$ has bracket exactly $I$, including over the finite rings with zero divisors. The writhe contributions of $R$ and $\bar R$ in this row cancel for any external orientation, since neither permutes the strands. This proves insertion invariance of the normalized values.

**Fresh bracket.** Work over a finite extension of $\mathbb F_m$ with $A^{-4}=-2$ and put $y=-A^{-4}=2$. Then $\delta^2=2-y-y^{-1}=-1/2\ne0$. After dividing by $A^n$ the bracket of an integer twist $[n]$ is
$$
 I+\frac{y^n-1}{\delta} e .
$$
The first child of $T$ therefore has bracket proportional to $e$ as $y^p=1$. Multiplying by the second child gives zero, because
$$
 y^{-q}-1+\delta^2=0,
 \qquad y^{-q}=3/2
$$
by the choice of $m$. Both coordinates vanish, independently of the third child and exterior. The same holds for $R,H$ and every larger tangle containing this row. In particular any knot diagram containing it has $V_K(-2)=0\pmod m$. A rotation or a row normalization preserves this vanishing. No choice of orientation or bracket writhe correction can change zero to one.

**Syntactic wrappers.** Let $V$ be a quarter-turn of $H$, a vertical sum of two undesignated horizontal children with no free twist. Stack $V$ and $H$ vertically, flattening $V$ but retaining $H$ as a third horizontal child. The result $W_h$ is a vertical sum acting as a horizontal identity for Fox colors and the old Jones tests. Indeed $V$ acts as the vertical identity. Turn this construction to get a horizontal sum $W_v$ acting as a vertical identity. Both have cost $g=4\tau$, contain the fresh zero and have no polyhedral nodes. Use one fixed form per inherited coloring and direction. The grammar allows each as a perpendicular child in the indicated direction. All tests are preserved under these operations, since the rows of designated children occur only inside the fixed copies of $T$ or their turns and mirrors.

For the empty list the small choice $q=3,m=11,L=4,p=40,s=13$ gives a marker of cost $200$. No optimization is claimed.

## 3. Growth at a fixed stage

A horizontal sum accepts any $W_h$ at its beginning. Start with a length-two twist and a reclosure leaving just one crossing. Using two different values of $L$ from the same progression and prepending either marker repeatedly gives $2^j$ distinct records through cost $3+j\max(g_1,g_2)$. The two lengths distinguish the resulting children. Thus the cumulative upper growth rate is strictly greater than one.

For existence of the limit, split the list into fixed classes by root color and reclosure sign. In horizontal coordinates the old knot is the numerator closure (joining each row) of the tangle preceded by a signed crossing $[\epsilon]$. This is just moving the outside crossing into the row. Implement an effective shift $[\epsilon]$ by a vertical sum of a vertical identity $W_v$ followed by one free vertical crossing giving the required signed crossing. It is undesignated, contains no designated direct child and has cost $g+1$. This implementation has the pairing, Fox action, and normalized old values of the desired crossing in every exterior.

For two records in the same class prepend this shift to each input as a horizontal row. If an input is horizontal prepend to its existing child list and leave the free twist last. A single input becomes a free crossing. All other inputs are allowed children. Stack the two resulting undesignated horizontal rows vertically. Prepend the opposite shift horizontally to the stack and reclose by the original sign. Removing the invisible markers leaves two cancelling exterior crossings. The numerator closure of the vertical stack is an oriented connected sum up to reversal of either component knot, by a sphere through the two joints. Thus the output is a knot of determinant one and passes $S$. Boundary colors are inherited correctly by opposite sectors and can be set equal to the class color at the output. No old template test changes, no sign positions are added among designated children, and root classes are preserved.

From the ordered syntax one recovers the two input rows, removing their initial shifts and converting a sole free crossing to a single. Hence in each class $i$,
$$
 D_{S,i}(a+b+e_0)\ge D_{S,i}(a)D_{S,i}(b),\qquad e_0=3(g+1)-1 .
$$
Taking $k$ copies of records at a single cost $a$ gives a cumulative lower growth rate at least $D_{S,i}(a)^{1/(a+e_0)}$, since one may use $k=\lfloor(N+e_0)/(a+e_0)\rfloor$. A subsequence of exact costs in one of the finitely many classes realizes the cumulative upper growth rate, by bounding each partial sum by its number of terms times its largest term. This proves the limit, lying in $(1,9.19]$ by the inherited majorant.

## 4. Strict decrease

Call every sum node and every single polyhedral slot a site, expanding designated rational terms into their continued fraction trees. If $u,v,r$ are respectively the numbers of sums, single slots and polyhedral nodes, the total number of template slots lies between $5r$ and $r+u+v$. The description tree with free lengths compressed thus has $O(1+u+v)$ nodes and edges. As in Note 03, §21, for $u+v\le\eta n$ the number of records of cost $n$ is at most $\exp(o_\eta(1)n+o(n))$ where $o_\eta(1)\to0$ as $\eta\downarrow0$. Indeed ordered tree shapes, rooted templates, signs and labels have at most exponential cost in the node and slot count. The free lengths have at most $\binom{n+u}{u}$ choices. Fix $\eta>0$ small enough that this contribution has upper growth rate below $\alpha_S$.

On any remaining input from $S'$, choose $j=\lfloor\epsilon n\rfloor$ sites for a fixed $0<\epsilon<\eta$. At a horizontal or vertical sum prepend $W_h$ or $W_v$ respectively. At a single polyhedral slot replace the crossing by the horizontal sum of $W_h$ and that free crossing. The operations are simultaneous even at nested sites.

* All exterior pairings, determinant and old tests are preserved.
* A designated ancestor may become undesignated. Its removal from eligible lists only relaxes the denominator, sign and equator tests. The no-free-twist tie rule restricts correctly to every sublist by the gain ordering. No existing sum changes axis or free twist. At a replaced single the new sum can be exposed only with the original checkerboard sign, and in the older grammar it becomes unexposed. No new white constraint arises.
* Every added wrapper is a subtree of cost $g$. Conversely every occurrence of a prescribed wrapper in the output is an added subtree. An unchanged occurrence would contradict the fresh test in the input. A proper ancestor of an insertion has larger cost and a proper descendant smaller cost. Internal signs stay fixed. Thus all inserted roots can be located without any marks. Deleting them recovers the input and the selected sites, collapsing a residual lone free crossing to a single. A formerly designated ancestor recovers its original syntax.

Writing $A_n$ for the number of these many-site inputs,
$$
 A_n\binom{\lfloor\eta n\rfloor}{j}\le D_S(n+gj).
$$
Taking upper $n$th roots and using $\binom{a}{j}\ge(a/j)^j$ yields
$$
 \limsup A_n^{1/n}\le \alpha_S^{1+g\epsilon}(\epsilon/\eta)^\epsilon
 <\alpha_S
$$
upon choosing $\epsilon<\eta\alpha_S^{-g}$. Together with the few-site estimate this gives $\alpha_{S'}<\alpha_S$. In particular the fraction of passing **records** through each sufficiently large budget is exponentially small. Repeating gives a strictly decreasing sequence of rates with no asserted uniform gap. The same insertion argument works for a fixed stage and a prescribed target having nonzero value at the fresh specialization, on records already passing that stage.

## 5. Transfer to minimum crossing number and remaining gap

For $1<d$ with $\alpha_{S'}<d<\alpha_S$, the series $\sum_n D_{S'}(n)d^{-n}$ converges. Distinct oriented positive-cost pieces in the chosen splittings of unit diagrams have total weight at most twice this series. Their multiset product with factors $(1-d^{-c})^{-1}$ converges because $d^{-c}\le d^{-1}<1$. Every chosen splitting adds actual costs, and every multiset of oriented pieces determines one knot type. Thus $\sum_{V_K=1} d^{-c(K)}<\infty$, giving $B_N=o(d^N)$ and the claims by taking $d\downarrow\alpha_{S'}$. All nontrivial prime units are included. No general crossing additivity was used.

The construction needs no special cut, second unit, or extra hypothesis on a candidate. The principal gap is the denominator. Nothing bounds the overcount of knot types by the comparison descriptions, which can also be nonminimal. Strict decrease at every finite stage permits the rates to converge to a number strictly greater than one. The proof gives neither exponential rarity among knot **types** nor prime finiteness, detection, or a new bound on reduced Khovanov rank. It makes no claim of an individual exclusion against Trial 26 C2 plus the extra homological tests. Exact characteristic-zero Taylor coefficients are outside the period argument, even though finite modular Taylor data are allowed.


## 6. A uniform obstruction in the denominator

There is a concrete lower bound even for the records of a single knot, the unknot. Both grammars admit at least
$$
 \frac{4^a}{13a+1}\binom{14a}{a}
$$
such records of cost $3+14a$ for $a\ge1$. Consequently every $\alpha_S$ and any sequential limit of such rates is at least
$$
 \left(4\cdot\frac{14^{14}}{13^{13}}\right)^{1/14}>1.428.
$$

Take as white plane map a pentagonal bipyramid, the 5-cycle with both apices joined to every vertex. It is simple and three-connected (deleting two vertices leaves the cycle or a surviving apex joining all remaining cycle vertices). Its degrees are four and five. Thus the rooted basic medial template has no eligible white triangles. Label its crossings by the two sets of spokes $u_i,d_i$ and the cycle edges $b_i$ joining $i$ to $i+1$, indices modulo five. The straight-through tour consists of the five successive groups
$$
 (u_i,u_{i+1},b_{i+1},d_{i+2},d_{i+3},b_{i+3}),\qquad i=0,4,3,2,1.
$$
Indeed the opposite pairs at $u_i$ continue from $u_{i-1}$ to $b_i$ and from $u_{i+1}$ to $b_{i-1}$, with the analogous rule below. At $b_i$ one continues from $u_i$ to $d_{i+1}$ and from $u_{i+1}$ to $d_i$. The tour uses each crossing twice.

Delete the root $u_0$. One arc has the six distinct visits $u_1,b_1,d_2,d_3,b_3,u_4$, so the other arc crosses it six times and itself eight times. Their pairing is one of the two noncrossing matchings because the straight-through reclosure had a single component. Put the first arc wholly above or wholly below the second and choose either direction for the second, making its first visit to each self-crossing an overpass. These four sign choices are distinct. All four are the trivial matching relative to the four ends. To see this, place the two arcs on opposite sides of the projection disk with their endpoints fixed. A descending arc is boundary parallel on its side. One can realize its interior with strictly decreasing height except for the endpoint collars, which are chosen disjoint from all other projections. Sliding the initial collar along the arc in descending order straightens it, since the already traversed part lies above all remaining intersections. Equivalently use a ball with the two endpoints at the top and bottom of the side boundary, moving their collars in the crossing-free boundary strip, and straighten the single point of the arc in each horizontal disk. The two boundary-parallel arcs straighten independently to disjoint matching arcs. This leaves a syntactically polyhedral identity with 14 single slots.

Rotate the construction as necessary to fit any prescribed checkerboard coloring. In this orientation the matching is an identity along one of the two axes. At any single slot of the template one may therefore replace its crossing by the new polyhedron followed along that axis by the same free crossing. The new row is undesignated with no rational child. Its effect relative to the boundary is still the old crossing. No new template test occurs. Begin with one such polyhedron and a free twist of length two along the identity axis, choosing the outer color and crossing so the resulting knot is the unknot. Recurse at any of the 14 ordered slots, fixing one allowable frame for each inherited color. The syntax recovers each choice, since a replaced slot is a row containing the new polyhedron, and the original crossing is its last free crossing. Each polyhedron contributes 14 crossings to the cost above the initial three. The tree equation, including an empty tree, is $F=1+4zF^{14}$. Binomial expansion by Lagrange inversion gives the count above, and Stirling's formula gives the lower bound.

This also cautions against interpreting the new gap as a property intrinsic to minimum presentations. A nonempty trivial identity tangle may itself be excluded by minimality. What the fresh test proves here is a strict decrease between two fixed comparison series **before** imposing minimality.

## 7. Checks

Run `python3 -IB jones-moment-08/count.py`. The program multiplies the two-coordinate bracket in the free rank-four ring extension with $A^4=t^{-1}$, including composite base rings. It tests the fresh zero and Fox equations on 14 sample periods, the old identity and fresh zero for 79 old finite rings, and 54,120 restrictions of the canonical sign choice. It also traces the bipyramid tour. These checks test arithmetic and indexing. The diagrammatic transfer and the asymptotic argument depend on the proofs above.
