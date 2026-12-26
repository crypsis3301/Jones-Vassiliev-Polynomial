# Independent review of the finite Jones tests

I read [the target](target.md), [the proposal](count.md) and [its program](count.py) before checking the argument. My baseline is the Jones repository at `9886e08473f894aaa4a4941c458e15037a510631`. References below to Notes 03 and 04 are to that revision in `Detection_7`. I used the archived minimum-diagram coverage, projection and plane-tree correspondences and checked their use here. I did not reprove those correspondences.

**Verdict.** The strict decrease of the growth rate of ordered records on adjoining one Jones congruence holds, in both syntaxes. This is a gain at every fixed finite list of the indicated tests, with determinant one imposed separately. It does not imply ordinary Jones detection or finiteness of nontrivial prime units. The old type-count comparison needs a qualification. [Note 04, geometry](../../Detection_7/jones-moment-04/geometry.md) and [its review](../../Detection_7/jones-moment-04/geometry-review.md) already gave an exponential saving at the original Note 03 determinant-one comparison radius, even for actual determinant-one types. They used local minimality. The distinct new assertion here is an exponential reduction **between the two unrestricted record classes by a single arithmetic test**. Comparing only with Note 03's logarithmic saving misses that later baseline.

I also get the following refinements. Each statement concerns classical knots in the three-sphere. The counts are of oriented types by actual minimum crossing cost unless labeled as records.

* With the sharpened syntax, $\alpha_S\le 9.1847$ and hence $\limsup P_N^{1/N}\le\limsup B_N^{1/N}<9.1847$. The underlying estimate uses only the determinant-one restrictions. For all knot types $\sum_K 9.1864^{-c(K)}<\infty$. The numerical gains follow from the old budgets and an additional five-slot count, independently of the new Jones congruence.
* In either syntax, writing $g$ for the proposed marker cost, $\alpha_{S'}(1+\alpha_S^{-g})^{1/40}\le\alpha_S$. Every stage admits unknot records of exponential rate at least $(16\cdot15^{15}/14^{14})^{1/14}>1.5848$.
* Put $\alpha_*=\inf_S\alpha_S$ in either fixed syntax. Minimality gives $\limsup B_N^{1/N}\le\alpha_*(1+8\alpha_*^{-14})^{-1/40}<\alpha_*$. This demonstrates a loss from using records even after optimizing the finite list.

## The local modification

In the horizontal two-strand algebra take $[1]=AI+A^{-1}e$, $e^2=\delta e$, $\delta=-A^2-A^{-2}$ and $t=A^{-4}$. A quarter-turn interchanges the coordinates in the basis $I,e$. For finite commutative coefficient rings the monic extension adjoining $A$ with $A^4=t^{-1}$ is free and finite. The crossing is a unit there. At a complex root of unity other than $-1$ the crossing has distinct eigenvalues $A,-A^{-3}$ of finite order. The exceptional test follows from $|V(-1)|=1$ and $V(-1)\equiv V(1)-2V'(1)=1\bmod 4$ for a knot.

For clarity include $\ell-1$ in the even common period $M$ for **every prime divisor of each finite ring characteristic**, as in the sample program. This ensures that the new characteristic is outside the entire old list, including composite characteristics. For $q\mid\Phi_M(M)$ prime, $q\nmid M$ and $M$ has order $M$ modulo $q$ by separability of $X^M-1$. Thus $q\equiv1\bmod M$. Since $3\cdot2^{q-1}-1\equiv2\bmod q$, it has a prime divisor $m\not\equiv1\bmod q$, different from $2,3,q$. For any old odd $\ell$ that integer is also $2\bmod\ell$. Now $\gcd(q,\operatorname{lcm}(M,\operatorname{ord}_m(2)))=1$, so there are infinitely many choices of $L\ge2$ in the proposed congruence. Then $L\equiv-2\bmod M$, $s=qL+1$, $p=qs+1$ are as required. Among $p,q,s$ only $p$ is even and at most one is three. The costs $p,q,q+L$ include the full continued fractions.

For the three rational children with fractions $-1/p,1/q,-L/s$, write $h=pu=qv=sw$, $k=-u+v-Lw$. Direct substitution using $-qs+ps-Lpq=1$ gives
\[
 (u,v,w,h)=(qs,ps,pq,pqs)k.
\]
Conversely these values solve every equation. This works at every prime, including divisors of the denominators. The rational color propagation in [Note 03, §18](../../Detection_7/jones-moment-03/transfer.tex) gives uniqueness including the interiors. Rotation thus gives the action of $[-pqs]$. Modulo two each strand carries an arbitrary constant, so uniqueness with arbitrary left colors and unchanged right colors proves horizontal pairing and absence of closed components. Mirroring supplies the opposite action. In the horizontal product of the two, the orientations of both through strands in the mirrored factor match those in the first factor, so the writhe contributions cancel.

There is an exact check of the unsorted row bracket at the old specializations. Reducing the displayed twist powers gives $e$, $[1]$ and
\[
  \operatorname{rot}([1]\operatorname{rot}([2]))=-A^{-3}[-2].
\]
Indeed the coordinates of the left side are $(-A^{-5}, A-A^{-3})$. Since $e[1]=-A^{-3}e$, the row has bracket **exactly $e$**, also after simultaneous sign reversal, using the opposite twist reductions. These identities use no division by $\delta$. Rotating and concatenating gives $I$ with the normalization just checked.

At the new test $y=-A^{-4}=2$ one has $\delta^2=-1/2$ and $y^{-q}=3/2$. The coefficient in $e\,\operatorname{rot}([-q])$ is $A^{-q}(y^{-q}-1+\delta^2)/\delta=0$. The first rotated child is proportional to $e$ since $y^p=1$. Thus both coordinates vanish in the extension field, and vanishing survives any exterior and writhe correction. For the sign sorting of [Note 04, §§1–2](../../Detection_7/jones-moment-04/analytic.md) one needs ambient isotopy only for the whole three-child row. The redistribution is paired, keeps the continued-fraction costs, and has only rational intervening children here. It preserves normalized values in every knot exterior. One need not claim that the sorted diagram has the same unnormalized bracket at old specializations.

The turn of the horizontal product acts as the vertical identity. Stacking it with the horizontal product yields a vertical sum with three horizontal children, all undesignated. The resulting action is the horizontal identity at old tests and on colors, with vanishing at the new test. Rotate the construction for the other axis and normalize its inner rational rows in their own frames. This makes each wrapper an admissible perpendicular child of cost $g=4(p+2q+L)$.

## Syntax, growth and type counts

The definitions match [Note 03, §§16–17](../../Detection_7/jones-moment-03/transfer.tex) and the changes in Note 04. Prefixing an undesignated child never creates an eligible rational position. A rational chain meeting an insertion loses its designation up the chain. The remaining positions in each old list retain their order, fractions and inherited boundary colors. The first $k$ positions in decreasing gain order restrict to an initial segment on any retained sublist, with ties still broken by position. A wrapped single is either inert or has the original checkerboard sign. These observations handle nested insertions and the sharpened white tests as well as the older ones. A proper ancestor of an insertion has cost strictly above $g$, and a proper descendant strictly below $g$. A disjoint unmodified occurrence would contradict the new nonzero test. The prescribed wrappers therefore identify precisely the inserted roots. After deleting one, a residual sole free crossing signals an original single since an old sum had at least two summands. Recovery works across different input costs and different numbers of insertions.

The concatenation argument is valid. Each input with its effective outside crossing has knot numerator closure, so its top pair joined by a cap leaves one arc between its bottom ends, with no closed strand. Similarly a bottom cap leaves one arc between the top ends. Joining the two arcs at the two stack joints implements connected sum after the two outer effective shifts cancel. More precisely the markers may be deleted for the tests and connectivity calculation, without any assertion of a relative isotopy deleting them. Undoing the syntax by removing the fixed shifts is unique. The cost is $a+b-2+3(g+1)+1$. Opposite boundary sectors have the same color, so the two input rows and output can be in the same prescribed class. The supermultiplicative inequality in each class follows. Repeating any block of size $a$ and then letting $a$ follow a subsequence realizing the upper rate proves the cumulative limit. The lower bound below supplies growth above one.

For the transfer, a diagrammatic split of a minimum drawing has additive displayed costs and every piece is minimum. If the product of the Jones polynomials is one, every factor is a Laurent unit and its value and derivative at one force the factor to be one. The earlier coverage argument applies to a maximum-black drawing. Each record contributes at most two orientations. For any $d>1$ above the upper rate of the allowed piece records, the sum of $d^{-c}$ over positive-cost piece types converges. The multiset product converges since $d^{-c}\le d^{-1}$. Each multiset determines its oriented connected sum and the chosen pieces have additive costs. This gives convergence for all unit types, including the empty decomposition. No crossing additivity for arbitrary connected sums enters.

## Uniform lower bound and two explicit gaps

The proposed pentagonal bipyramid argument is correct. In its tour the segment between the two occurrences of $u_0$ has six distinct visits, each repeated on the other arc. The longer arc has eight self-crossings. The first arc can lie above or below and either direction gives descending data on the second. To straighten the arcs keep the two interior heights in disjoint intervals and strictly monotone along each arc. In a smaller convex projection disk move both projected paths to the corresponding chords, keeping the endpoint collars outside this disk. The ordered heights prevent collisions. The chords are disjoint since the pairing is adjacent. Flattening gives the required isotopy relative to the ends. The four sign choices and the recursion $1+4zF^{14}$ yield the claimed bound at costs $3+14a$.

For a stronger recursion use the eight choices **for each axis** from Note 04's geometry review. Deleting a rim edge pairs the two ports at each common face, and deleting a spoke pairs ports at each common vertex. These are the two axes at fixed boundary color. At the rim root both arcs have self-intersections and meet each other, as one can also read from the two explicit words in the archived trace. Their relative height order and the two independent descending directions give eight signs. At the spoke there are four signs and a half-turn gives a second rooted map, distinguished by interchanging the completed degrees four and five of the marked white sectors. All frames are fixed and ordered. There are no eligible white degree-three vertices.

Start with a full descending pentagonal bipyramid unknot, keeping its closing crossing and choosing a single slot to expand. An expansion of a specified crossing either leaves the crossing alone or prepends one of the 16 identities on its own axis. Independently expand all fourteen internal crossings and the original remaining crossing. When the remaining expansion begins on the same axis, flatten just those adjacent sums. An opposite-axis expansion is an undesignated perpendicular child. No rational child is created, and all polyhedral templates have no white tests. To decode, peel the first polyhedron from the row. Its fourteen slots determine the first fourteen expansions, and the rest of the row determines the last one, contracting a single residual child if necessary. The final free crossing of each expansion retains the crossing being expanded and recovers that sign. Thus $F=1+16zF^{15}$ counts distinct choices, where $z$ marks an additional fourteen crossings. At cost $15+14a$ this yields at least
\[
 \frac{16^a}{14a+1}\binom{15a}{a}
\]
unknot records. This proves the stated uniform growth lower bound.

For either insertion argument put $k=u+v$, the sum and single-slot count. The sparse estimate in Note 04's geometry review follows from at most $5k/4$ compressed nodes, $4^R16^R4^R$ choices of shapes, labels and templates for $R$ nodes, and at most $\binom{n+u}u$ choices of free lengths. Here the template estimate uses $Q(1/4)<1$ from Note 01. For $k<n/40$ the upper growth rate is at most
\[
 H_{40}=(41/40)(41\cdot1024)^{1/40}.
\]
Indeed $\binom{n+u}u\le(41/40)^n41^u$. Even $9^{1/40}H_{40}<1.428$.

On all other records passing $S'$, sum over **all subsets** of sites. The recovery above gives for $0<x<1/\alpha_S$
\[
 D_S(x)\ \ge\ \sum_{n}a_n\big[x(1+x^g)^{1/40}\big]^n,
\]
where $a_n$ counts these inputs. Taking radii and including the sparse part proves the quantitative rate inequality in the verdict. The exponential saving for a fixed list can be extremely small.

For minimum unit piece records, the eight identity choices of cost fourteen per axis give the same estimate with $1+8x^{14}$ in place of $1+x^g$. A prescribed all-single identity in an input would be a reducible disk forbidden by minimality. A changed ancestor cannot become such a polyhedron. Hence recovery still holds, and all the old tests are preserved by isotopy. The sparse estimate still suffices. Applying the multiset transfer and taking the infimum over $S$ gives the displayed type bound with $\alpha_*$. This last argument also works directly with the series of exact Jones-unit records and its upper rate. No identification of the rate of an intersection with the infimum of the rates is needed.

## A modest numerical improvement using the archived certificate

I reran Note 03's `enumerate.py`, Note 04's `count-review.py` and `geometry_check.py`, and this proposal's `count.py` with `python3 -IB`. The latter checks the 14 periods and 79 old ring cases as advertised. Its paired-sign test checks equality before rational simplification in the commutative bracket algebra. The relative isotopy used for the simplification comes from Note 04. The 54,120 sublist checks agree with the simple order proof.

Keep the old padded template weight $w=.28207$ and the old exposure probabilities at $x_0=100/919$. The archived [interval certificate](../../Detection_7/jones-moment-04/count-review.py) gives the improved cap $P_0=.001569471$ on its polyhedral total. I checked the tightened inequality directly by running the following from the workspace root. Only the final comparison cap is changed in memory.

```python
from fractions import Fraction
from runpy import run_path
a = run_path('../Jones-Vassiliev-Polynomial/Detection_7/jones-moment-04/count-review.py')
a['polyhedra'].__globals__['P'] = Fraction('.001569471')
a['tensor']()
a['polyhedra']()
```

Use $R,E,O$ of [Note 04, §7](../../Detection_7/jones-moment-04/analytic.md), with subscript zero for the old parameters. Each of $E,O$ is a series of nonnegative weights and increases with $x$. At the new values $x>x_0$, pad the actual lists of undesignated sums by class and sign up to $X-H,H/2,H/2$ on each axis, and the polyhedral list to $P$. The full designated rational lists can be used throughout. The new total slot weight fits in $w$, and the new exposed mass $2x+2R+H$ is at least $p_0=2x_0+2R_0+.00073$, balanced per sign. Keep the old single and rational masses with their actual exposure labels, and fill the remaining old exposed positions per sign from the surplus, forgetting any extra designations there. The remaining mass can be treated as inert, padded to $w$. This is a decomposition of positive weights, so fractions of a weight may be assigned different weaker labels. Every ignored exposure or designation only weakens the template restrictions. This preserves the old operator certificate and all old five-slot labels. The first two rows checked below use only this observation and the cap $.00157$.

There is a further saving in the unique five-slot template. Use the white tetrahedron with root $01$, center $23$, equator $02,12,03,13$. Record $D$ for opposite ports, $W$ for keeping the white vertex and $B$ for keeping the black face. Use only the **old single and designated rational weights** retained above. Their total and exposed masses are
\[
\begin{array}{c|cc}
 &t&e\\ \hline
 D&2x_0+2O_0&2x_0+O_0\\
 W&O_0+2E_0&O_0\\
 B&O_0+2E_0&2E_0 .
\end{array}
\]
Indeed for a vertical sum in a horizontal frame its proper fraction $a/b$ has Fox differences $(a,b)$ modulo two. If $b$ is even the matching holds the two left and the two right ports together. When the ends of the vertical sum are white, these side sectors are black. For $b$ odd, half the weight has $a$ odd and is diagonal, while the other half holds the opposite color. With a perpendicular frame the exposed direction is exchanged, giving the table. The computation checks both possible naming conventions for the two smoothings. Every exposed class splits equally by sign.

For a determined pairing at each slot, represent a flag by $(a,b,c)$ at endpoint $a$ of edge $ab$ in face $abc$, with fourth vertex $d$. The next flag after passing through that slot is $(b,d,a)$ for $D$, $(a,d,b)$ for $W$, and $(b,c,a)$ for $B$. This follows by changing both endpoint and face, only face, or only endpoint, then following the shared corner. Stop at the deleted edge. A cycle gives a closed component internal to the tangle, impossible in any record of a knot. The all-diagonal equator is already excluded. For each additional excluded state the mass surviving the two white tests is
\[
 (t_c-e_c)t_i t_j t_k t_l+
 e_c(t_i t_j-3e_i e_j/4)(t_k t_l-3e_k e_l/4)
\]
in center and equatorial order $c,i,j,k,l$. This uses the two independent pairs given the center sign. The sum over these disjoint old classes exceeds $.000020$, so the cap $P=.0015495$ is valid. The other template bounds are untouched.

Here is the exact check. The parameter $r=1$ limits the denominator-three class to one per row. The case $r=0$ drops that condition for all knots. The variable $J$ is $F'(1)$ in the notation of Note 04. The four margins are the slot, exposure, no-free-twist and free-twist inequalities, in that order.

```python
from fractions import Fraction as Q
from itertools import product,permutations
def weights(x):
    R=x*x/(1-2*x)
    E=x*x*(1-x)/(1-x-2*x*x)
    return R,E,R-E
x0=Q(100,919)
R0,E0,O0=weights(x0)
p0=2*x0+2*R0+Q('.00073')
def closed(s):
    next_flag={}
    for a,b,c,d in permutations(range(4)):
        if {a,b}=={0,1}: continue
        i=([23,2,12,3,13]).index(10*min(a,b)+max(a,b))
        next_flag[a,b,c]={'D':(b,d,a),'W':(a,d,b),'B':(b,c,a)}[s[i]]
    while next_flag:
        y=z=next(iter(next_flag))
        while z in next_flag:
            z=next_flag.pop(z)
            if z==y: return True
    return False
for A,B in [(O0,2*E0),(2*E0,O0)]:
    t={'D':2*x0+2*O0,'W':A+B,'B':A+B}
    e={'D':2*x0+O0,'W':A,'B':B}
    delta=0
    for c,i,j,k,l in product('DWB',repeat=5):
        if i==j==k==l=='D' or not closed((c,i,j,k,l)): continue
        def pair(u,v): return t[u]*t[v]-3*e[u]*e[v]/4
        delta+=(t[c]-e[c])*t[i]*t[j]*t[k]*t[l]+e[c]*pair(i,j)*pair(k,l)
    print(float(delta))
    assert delta>Q('.000020')
w=Q('.28207')
for base,X,H,P,r in [
    ('9.1875','.001119','.000700','.00157',0),
    ('9.1856','.0010827','.0006882','.00157',1),
    ('9.1864','.001108','.0006915','.0015495',0),
    ('9.1847','.001075','.0006817','.0015495',1)]:
    x,X,H,P=1/Q(base),Q(X),Q(H),Q(P)
    R,E,O=weights(x)
    T=2*r*x**3
    Y,C=X+P,O-T
    d=1-Y-C
    F=(Y+C)**2/d+(E+T)*(1/d**2-1)+2*E*T/d**3
    J=R*(1/d**2-1)+2*(E+T)*C/d**3+4*E*T/d**3+6*E*T*C/d**4
    slacks=[w-2*x-4*R-2*X-P,2*x+2*R+H-p0,X-H-F-J,H-2*x*(Y+F)/(1-x)]
    print(base,*map(float,slacks))
    assert min(d,C,H,*slacks)>0
```

The two final rows have all four margins greater than $5\cdot10^{-7}$. Positive margins permit the same induction on finite syntax depth as in Note 04. Since the changed five-slot bound uses only the absence of closed components, it applies to both cases. With $r=1$ this proves convergence of every sharpened $D_S$ at $1/9.1847$. With $r=0$ the minimum-piece argument gives the asserted all-type convergence at $1/9.1864$. These computations concern the sharpened grammar. The original Note 03 grammar retains its own $9.4$ majorant.

The remaining obstruction is a bound on distinct unit types relative to a population of types. The estimates do not give a lower count for any nontrivial units, control the final short interval as a fraction of $B_N$, restrict the total reduced Khovanov rank further, or establish an individual exclusion beyond the stated baseline. No claim of priority outside this local archive is intended.
