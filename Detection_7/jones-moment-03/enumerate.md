# Distinct types and a determinant-one comparison series

> Preliminary working note. Use transfer.tex for the final statements and proofs. Sections 20 and 21 there supersede the rotations in Section 5 below.

Developer B, baseline Jones–Vassiliev archive `1cef0bf`, [moment](../jones-moment-01/moment.tex) §§5–9 and [shadows](../jones-moment-02/shadows.tex) §§5–7. Proof proposal, self-checked. The computation is [enumerate.py](enumerate.py). All knots here are oriented classical types, distinguishing distinct mirrors and reversals.

## Results

Use the exact description class in §2 below and let $\rho$ be the convergence radius of its series. For some absolute $b>0$ the proposed conclusions are
$$
 1/9.4\le\rho<1,\qquad
 \sum_{K:V_K=1}\rho^{c(K)}\exp\{b\log^2(2+c(K))\}<\infty .
$$
Hence the number of distinct units through $N$ is $o(9.4^N\exp(-b\log^2(2+N)))$ after decreasing $b$ if needed. Indeed the weights eventually decrease to zero, so normalize by the terminal weight and apply dominated convergence. The two improvements have different sources. The numerical change from 9.456 to 9.4 comes from counting triangles more carefully. At the **exact radius of the comparison series already requiring determinant one** the extra factor comes from the even Taylor coefficients. Within the determinant-one comparison class the coefficient estimate is uniform in the prescribed Jones target on the diagrammatically prime pieces. There is no claim that the exact radius of the unit series equals this reference radius. Neither an exponential rate separation between two classes of knot types nor finiteness of prime units follows.

## 1. Extra protected corners

Use the contour and closure of moment §8. In addition to the suffixes $S,SE,SEE$, a corner immediately following $SSEEEE$ receives no new half-edge. Indeed the first closure touching this suffix has to start at its second stem and consume the next three traversals. Neither the first stem nor anything before it can cross that second stem. The terminal corner of this closure is strictly before our corner. The suffix remaining there is $SEE$, already protected. Completion itself adds no half-edge at an inner corner.

Encode the past by states $0,1,2,3$ for the original capped count, and $4,5,6,7$ for the special suffixes $SS,SSE,SSEE,SSEEE$. Reading $S$ sends $0,4$ to $4$ and all others to $0$. Reading $E$ acts in order of the eight states by
$$
        (1,2,3,3,5,6,7,2).
$$
The last transition implements the new rule. State 2 there is used only to certify the current corner, followed on an $E$ by state 3. Thus the certified states are exactly all except 3 and 7, with possible undercount from initialization. Start the chosen stem at state 1 as in moment. Before the first further stem this overestimates the traversal count. Any special suffix detected thereafter is genuine.

Use the same ordered two-child recursion as moment, with these changes. The input and output indices range over $1,2,3,5,6,7$. For a child after state $a$, the empty option acts by the $S$ transition, and a nonempty subtree takes the $E$ transition on $a$ as its input and returns its output. After both children the output of the node is the $E$ transition on the last result. Weight a white node by $z$ if its input and both child results are certified. The cap now has 72 entries. Sum both colors at entry 1 as before. No change to the proof of the factor $3/(k-1)$ is needed.

Run `python3 -IB jones-moment-03/enumerate.py` from the project root. It reuses only the small template counts and duality bound from the earlier tree program, checks the sign operator by principal minors, rounds upward to a tree supersolution with denominator $10^{13}$, verifies it by direct substitution, computes the tree coefficients by integer convolution and closes the rational inequalities. With $d=9.4,w=.27395,z=.6168,M=130$, it gives tree cap $1.419470052782$, $P=0.00152133426358\ldots$, $X=0.00107919773307\ldots$, slack $9.73764\cdot10^{-7}$ and slack without the Fox-3 sum test $-2.56579\cdot10^{-5}$. Thus the same convergent majorant covers the descriptions below at $x=1/9.4$. This part needs none of §§3–6.

## 2. The exact reference class

Take the rooted tangle grammar of moment §§5–9, equivalently archive Detection_6/jones-trial-16/cost.md §§1–4 with the exposed white triangle test of moment. Use the actual allowed descriptions before padding slots or replacing counts by upper bounds. Keep both possible boundary colors, a signed single crossing for reclosure, and require that reclosure gives one component and absolute determinant one. We can ignore orientation and multiply by two at the end. A cost $n$ includes the closing crossing. Let $D_n$ be the number of these descriptions and $D(x)=\sum D_nx^n$. We impose no further minimality test.

For precision, a sum is an ordered list of children, each a perpendicular sum or polyhedral substitution, followed by a free twist of optional nonzero signed length. Count the free twist in the length requirement of at least two summands by its number of crossings. A pure twist or a free twist with a single recursively rational child is designated rational. Expand these rational classes in their usual unique positive continued-fraction form for each sign and axis, ending in a twist of length at least two. This is equivalent to the proper fractions used in the majorant. Keep the free-sign constraint on designated rational children, the even- and three-denominator exclusions, and the five-slot exclusion for designated diagonal equatorial slots. In the polyhedral triangle test use just single crossings and favorable pure twists as exposed. Descriptions are rooted ordered data with no quotient by tangle isotopies. In particular, a nonrational sum in this syntax stays undesignated even if its boundary invariants agree with a rational tangle.

The retained determinant requirement concerns the *whole closure*. The following elementary boundary calculation explains how to keep it during insertions. Use Fox colors over $\mathbb F_p$ for every prime, with overpass color doubled equaling the sum on the underpass. The determinant test here is equivalently that all these colorings are constant, by the usual reduced Fox matrix determinant formula for a knot. For four ends write top row $a,b$ and bottom row $c,d$. Then
$$
 h=a-c=b-d,\qquad k=b-a=d-c .
$$
The boundary relation follows by the alternating sum around the boundary, or checkerboard cancellation of the crossing relations. A horizontal concatenation keeps $h$ and adds $k$. Choose the convention in which the integer twist $+1$ gives $k=h$. A quarter-turn exchanges $(k,h)$ up to one sign, and a rational tangle of fraction $r/s$ has $(k,h)=(r,s)t$, with a unique coloring given $a,t$. This follows from the zero tangle by integer twists and rotations, both reversible. The same calculations work over any residue ring.

## 3. An arm preserving every Fox coloring

Use $A_{pq}$ for a quarter-turn of the horizontal sum of $+a/p$ and $-b/q$, with $aq-bp=1$. Here the letters $a,b$ are numerators. Its unturned boundary obeys $h=pu=qv$ and $k=au-bv$. With $t=au-bv$ one gets $u=qt,v=pt$ and $h=pqt$. Thus the turned sum acts as the integer twist $-pq$, with unique interior given left colors. This is a vertical, syntactically nonrational sum. Use
$$
 A_{21}:(1/3,-2/7),\qquad A_{63}:(4/7,-5/9),\qquad
 B=A_{21}+A_{21}+A_{21}+\overline{A_{63}},
$$
where the bar switches every crossing and plus means horizontal concatenation. Costs are $8,11,35$ respectively. The two choices $B,\bar B$ both act as the horizontal identity, with unique interior over every modulus. Their strands pair horizontally and there is no closed component, by the odd denominators and the diagonal pairings of the turned sums. The only denominator-three test inside an $A$ sees at most one such child.

For a tangle with two through strands orient both left to right. Let $H$ be the signed sum of crossings **between** the two strands, choosing overall writhe convention $H(+1)=1$. It adds for horizontal compositions of through tangles. On a proper positive rational with odd denominator use
$$
 H(p/q)=H(q/p)\quad(p\text{ odd}),\qquad
 H(p/q)=1-H((q-p)/q)\quad(p\text{ even}).
$$
The first identity uses that a quarter-turn of a diagonal pairing reverses the orientation of just one strand on restoring the left-to-right convention, and taking a mirror changes the sign again. The second is addition of one after mirroring. Strip integer parts by addition, with $H(0)=0$. These identities compute $H(1/3)-H(2/7)=5$ and $H(4/7)-H(5/9)=-1$. Each unturned sum is diagonal, so the turn negates its value. Consequently $H(B)=-16$. The checker verifies this arithmetic. In any chosen orientation of the two strands the magnitude remains 16.

## 4. An identity tangle with a star

Use the five-slot octahedral tangle of moment §7. Its equator in cyclic order is top $T$, right $R$, bottom $F$, left $L$, with center $C$. Each equatorial slot has one exterior end, a pair of opposite ends going to neighbors, and a fourth end going to $C$. For $s\ge1$ put $t=2s-1$.

* In each of $L,R$ use a local frame in which the desired pairing is horizontal. In order NW, NE, SE, SW the end labels are $(\text{exterior},T,C,F)$ at $L$ and $(C,T,\text{exterior},F)$ at $R$, using the same cyclic convention throughout. Take a vertical row of $t$ quarter-turned independent copies of $B$ or $\bar B$, with a vertical free crossing giving effective fraction $+1$. Append a horizontal free crossing $-1$ on the right. This has horizontal identity action. The vertical row is a nonrational sum, so the opposite free signs are allowed. Internally the row consists of rotated $A$ children and a free twist.
* At $T$ use one independent $B$ or $\bar B$ followed by one free crossing. Orient the frame so this is a through composition. Its effective action is that single crossing. Take $F$ a single crossing.
* Temporarily replace the two side tangles by their identity pairings and the $B$ at $T$ by its identity pairing. Between the outer pairs there is a two-strand twist row $T,C,F$. Indeed $T$ has its two exterior leads directly and via $L$, and its two leads to $C$ directly and via $R$. The lower pair uses $F$ directly and via $R$ to the exterior, directly and via $L$ to $C$. At $C$ the incoming pair is adjacent. Choose $T,F$ as like half-twists in this row and $C$ as the opposite double twist. The result acts as zero twists, with unique interior for any input colors, and has the same connectivity as the identity. Rotate the whole output to use the desired identity axis.

Call this tangle $G_s$. Its cost is $g=2(35t+2)+36+1+2=140s-27$. Every white test of this tetrahedron contains one of $L,R$, both unexposed. There are no polyhedral descendants. All bit choices are allowed by the grammar. For later use a fixed polyhedral tangle acting as $+1$ or $-1$ can be obtained instead by taking $C$ an opposite single twist and choosing the sign and frame. These modified tangles also have no internal closed component.

**Reading the star.** Take the first interval along the upper pass from the left exterior through $L,T,R$ to just before $C$. Take the second along the lower pass from just after $C$ through $L,F,R$ to the right exterior. These are disjoint arcs, regardless of their final orientations. The vertical rows in $L$ are traversed from top to bottom by both indicated passes. Indeed the upper goes from exterior to $T$ and the lower from $C$ to $F$, with a right-end half twist interchanging the right ports. In $R$ the upper goes from $T$ to $C$ and the lower from $F$ to exterior, so both traverse the vertical row bottom to top. Thus the order of the $2t$ arm blocks is identical along the indicated passes, or reversed overall if a pass is read backwards. The $B$ at $T$ has one strand on the first pass between the two blocks of $t$ arms and one outside both passes. Use this as the center. All the required arcs for different copies of $G_s$ are disjoint, since the copies occupy disjoint disks.

A bit switches the whole corresponding $B$. In a degree-$d$ multilinear coefficient on $d$ distinct bits, the top-symbol calculation of shadows §5 chooses exactly one crossing per block with the appropriate writhe sign. A self-crossing gives an isolated chord since the part of the strand between its visits is inside that block and contains no other selected visit. An isolated chord gives zero by pairing its two options in the nullity formula. Every interstrand choice realizes the same selected chord order. Thus each block multiplies the symbol by $\pm16$. Relabel each fair bit to make the signs of these factors agree. The arm-pair contrast of shadows §6, including its mixed-star zeros, now holds with its nonzero value multiplied by $16^d$. For a modulus $m$ a power of five this is a unit, so the same Fourier bias bound $\exp(-2^{3-6s}J/m^2)$ holds for $J$ independent copies, by exactly the differencing proof there.

## 5. Endpoint control and many insertion sites

First $D(\rho)<\infty$. To see this, two descriptions can be combined into one with fixed overhead and bounded ambiguity. For either input remove its closing crossing. In a horizontal frame the original closure requires $k=\epsilon h$, $\epsilon=\pm1$, by the chosen sign of the exterior crossing. Prepend a fixed polyhedral shift $-\epsilon$ from §4 to make $k'=k-\epsilon h$. If the input is a horizontal sum prepend to its list, keeping any free twist last. A single input becomes a free twist next to the shift. The result is a horizontal nonrational sum. The rule respects all tests because the shift is polyhedral. Uniform translation of the input colors allows prepending in place of appending.

For any prime, the new tangle has only constant colorings with $k'=0$, by the input determinant test. With $a$ and $k'$ prescribed the coloring is unique and exists. Indeed with $n$ crossings the two strands cut at undercrossings have $n+2$ arcs and $n$ relations, and grounding $a,k'$ makes a square system with zero kernel. Rotate to turn this into uniqueness for the left pair. Combine the two resulting vertical sums horizontally, preserving uniqueness for the left pair, then rotate back. The result has only constant colorings for $k=0$. Add a fixed polyhedral horizontal shift $+1$ and the external crossing imposing $k=h$ on the shifted tangle. All colorings are constant over every prime, including two, where separate components would permit separate constants. This output therefore belongs to the reference class. Throughout these operations the exterior coloring of a subtree is the checkerboard coloring required by its location. If two input checkerboard choices cannot both be used, apply this construction **to pairs in one fixed boundary-color and closing-sign class**. Both inputs undergo the identical rotations, occupy parallel positions in a sum and inherit the same color, which one can set by choosing the output color. Rooted lists recover the two inputs by removing the fixed shifts and undoing rotations. In particular a former pure twist and a single are distinguished by length. This gives $x^eD_i(x)^2\le C D(x)$ for each of finitely many classes, some fixed overhead $e$ and constant $C$ (enlarge $e$ for $0<x\le1$). Summing bounds $D(x)$ uniformly as $x\uparrow\rho\le1$.

The radius is strictly less than one. For example start with a single crossing tangle and choose a closure after changing its pairing to horizontal by an opposite shift as above. Equivalently start with a pure horizontal twist of length two and use the closing sign for which the net twist is one. Prepend any number of $G_1$ identity tangles to the sum, each with independent bit choices. All closures still have one component and determinant one, and this gives exponential growth.

For insertions expand the rational trees as in §2. Use every sum node as a site, and every single polyhedral slot as a site. At a sum prepend $G_s$ in the sum direction. At a single slot replace it by a sum of $G_s$ and that free crossing. These operations can be performed simultaneously. They preserve closure and every Fox coloring. They may turn a designated rational into a nonrational sum, or an exposed child into an unexposed one, both relaxations of the tests. The original free twists stay last and every inserted polyhedral child is allowed.

With $u$ sum nodes and $v$ singleton slots there are $O(1+u+v)$ total nodes and edges in the description with free twists compressed. Indeed if $p$ is the number of polyhedral nodes, their total number of slots is at least $5p$ and at most $p+u+v$. Each sum child is a distinct sum or polyhedral node. The number of descriptions with $u+v\le\delta n$ is bounded by $\exp(o_\delta(1)n+o(n))$, where $o_\delta(1)$ tends to zero with $\delta$. Ordered tree shapes and node labels cost at most a constant to the number of nodes, template choices cost at most a constant to the total slot count by the generating function $Q$, and the nonnegative free lengths of total at most $n$ cost at most $\binom{n+u}{u}$. Choose a fixed $\delta>0$ small enough that this part is exponentially summable at $\rho<1$.

## 6. From the comparison series to knot types

For cost $n$ use
$$
 s=\lfloor10^{-5}\log n\rfloor,\qquad r=\lfloor\sqrt n\rfloor,
 \qquad m=5^{\lfloor(\log_5 n)/10\rfloor}
$$
for sufficiently large $n$. Count occurrences of $G_s$ as rooted subtrees with all variable bits free, allowing the prescribed rotations. They are disjoint since no such subtree has a polyhedral descendant. Fix the frame deterministically if needed.

For inputs with at least $\delta n$ sites and fewer than $r$ occurrences make $r$ insertions with fixed bits. There are at least $\binom{\lfloor\delta n\rfloor}r$ choices. The output has at most $2r$ occurrences because no ancestor of an inserted polyhedron can newly be one. Marking the inserted occurrences recovers the input and sites by deletion and collapsing a remaining free twist of length one to a single. Allow a constant $C$ per mark for frame choices. Hence the total input mass at $\rho$ for this $n$ is bounded by
$$
 D(\rho)\rho^{-rg}C^r
 \binom{2r}{r}/\binom{\lfloor\delta n\rfloor}{r}
 \le \exp(-\Omega(\sqrt n\log n)).
$$
Indeed $g\le140s$ and $\rho^{-1}\le9.4$. These inputs are negligible even with the extra logarithmic weight.

On the other inputs group descriptions by freezing everything except the variable bits in all occurrences. Membership and the list of occurrences are unchanged under the switches. Use a fixed orientation of the common shadow. Apply §4 with $J\ge r$ and invert the characters. For any fixed target polynomial the proportion is at most
$$
 m^{-s}+\exp(-2^{3-6s}r/m^2)\le \exp(-b_0\log^2 n)
$$
for some absolute $b_0>0$ and all sufficiently large $n$. Thus the target-restricted description series converges with the extra factor $\exp(b\log^2(2+n))$ for $0<b<b_0$.

Finally take a maximum-black minimum diagram and split it as in moment §5. Each positive-cost piece is minimum, diagrammatically prime, nontrivial and itself a unit. The earlier tangle argument supplies a description in our class for each such piece. Choose orientations at a cost of at most two per piece. Thus the series over distinct piece types converges with the preceding weight. To multiply the weights put $L(n)=\log^2(2+n)$. Then $L(n)/n$ decreases for $n\ge1$, since $\log(2+n)\ge2n/(2+n)$ (the difference has minimum at $n=2$). Hence $L$ is subadditive on positive integers. Decrease $b$ so $\rho^n e^{bL(n)}$ is uniformly below one for $n\ge1$. The multiset Euler product now converges. Its weights dominate the required weights because the chosen diagrammatic splitting adds costs, and every multiset determines one oriented connected sum. The unknot adds one finite term. This proves the claimed transfer without assuming crossing-number additivity.

**Scope.** The new numerical bound needs only §1 and the inherited grammar. The endpoint comparison of §§2–6 requires the additional geometric and sign arguments. The denominator is a series of connected, determinant-one descriptions with the local tests, without a signature or low-order Taylor filter. This is a counting estimate and offers no individual exclusion beyond those hypotheses. The high-order argument preserves determinant, and the target includes the first two nonconstant coefficients. No step shows that a particular unit has many descriptions. Even one prime at each of an infinite sparse set of costs is compatible with the result. This leaves both detection and finiteness open.
