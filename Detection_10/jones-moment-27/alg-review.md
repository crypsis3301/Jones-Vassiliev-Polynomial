# Independent verification of the cyclic bracket and satellite tests

The [Round 27 target](target.md) specifies the supplied snapshot
`86ed3865ded031693776f7a9decb3c9e98f73b95` and the local notes through
26. I read [cycle.md](cycle.md) and [synth.md](synth.md) before checking
the argument. This review covers the block algebra, erasure, and tests.
The existence of exponentially many distinct prime types additionally
requires the separate arguments about the insertion and branched covers.

For every oriented classical knot $K$ in $S^3$, take a through-matched
two-string tangle $S$ with no closed components and with cap closure $K$.
Let $J$ be the cyclic construction with $k\ge 2$ and $n_i>0$. I obtain
formula (1) and, for the listed choices of labels, the asserted finite
test agreements. In particular,
**$V_J\ne V_K$ in every such example**. The question whether
$V_H=1$ implies $H=U$ for every oriented classical knot $H$ remains open
in this argument.

## Bending and orientation

Read operators from bottom to top with the rightmost factor applied first.
At a seam the directions are up, down, up. After adding the left cup
they are up, down, up, down, up. The braid is pure and the right cap
joins opposite directions. Each pair in a negative full twist crosses
twice. The middle triple therefore contributes $-2(-1+1-1)=2$ per
twist. The endpoint matching of a block has top pair $12$, bottom
pair $23$ and arc from bottom 1 to top 3. Concatenation yields the same
matching and no internal circles. The trace has one component.

Let $F$ add the outside cup and cap to a middle three-string diagram.
Tracing the endpoints gives the following table, with no closed loops.

| Middle diagram | Top pair after bending | Bottom pair after bending | Image |
| --- | --- | --- | --- |
| $I$ | $12$ | $23$ | $e_1e_2$ |
| $e_1$ | $23$ | $23$ | $e_2$ |
| $e_2$ | $12$ | $12$ | $e_1$ |
| $e_1e_2$ | $23$ | $12$ | $e_2e_1$ |
| $e_2e_1$ | none | none | $I$ |

For example the inner $e_2e_1$ joins positions $2,3$ at the bottom
of the five-strand picture and $3,4$ at the top. Position 4 below runs
to 2 above. The outside bends give exactly three vertical connections.

Write $t=A^{-4}$, $d=-A^2-A^{-2}$, $u=d^2-2$ and $h=d^2-1$.
Work first over $\mathbb Q(A)$. On cup states $12,23$ the matrices are
$$
 e_1=\begin{pmatrix}d&1\\0&0\end{pmatrix},\qquad
 e_2=\begin{pmatrix}0&0\\1&d\end{pmatrix}.
$$
Together with the through coefficient this determines an element of
$TL_3$. Indeed the four nonidentity diagrams act as outer products
using the two coordinate columns and the two rows $(d,1),(1,d)$
which are independent. The one-loop-reduced closures of
$I,e_1,e_2,e_1e_2,e_2e_1$ are $d^2,d,d,1,1$. Thus the closure is the
matrix trace plus $u$ times the through coefficient.

The matrix of $\sigma_1\sigma_2$ has trace $-A^{-2}$ and determinant
$A^{-4}$. Its cube is $A^{-6}I$ by Cayley–Hamilton, and the through
coefficient of this cube is $A^6$. After $n$ inverse powers and
writhe correction $A^{-6n}$ the two actions are $I$ and $t^{3n}$.
The unique element acting by zero and one respectively is
$f=I-(d/h)(e_1+e_2)+(e_1e_2+e_2e_1)/h$. Applying the table to
$I+(t^{3n}-1)f$ gives the matrix and through coefficient
$$
 \begin{pmatrix}1&d(1+u p_n)\\0&-u p_n\end{pmatrix},\qquad
 p_n=\frac{t^{3n}-1}{h}=t(t-1)\sum_{r=0}^{n-1}t^{3r}.
$$
The normalized insertion $aI+b e_1$ has upper triangular matrix with
diagonal $a+db=V_K,a$ and through coefficient $a$. Taking the trace
of the product now proves
$$
 V_J-V_K=a\big((-u)^k+u\big)\prod_i p_{n_i}.
$$
All denominators have disappeared. In particular this is a polynomial
identity including the exceptional specializations $h=0$ and $d=0$.
Even without a separate grading lemma, $a\in\mathbb Z[t^{\pm1}]$
follows by decomposing its integral Laurent expansion in $A$ into
residue classes modulo four. Its multiplier is a nonzero polynomial
in $t$ and the left side has only the zero residue class.

At $A=1$ the two crossing choices agree and switching a crossing does
not change the writhe phase. By switches one may make each arc
descending, with one arc always above the other, and straighten the
through tangle. Thus $a(1)=1$. Also $a(-1)=V_K(-1)$ in the $t$
variable since $d=0$ there. The latter is odd by reduction modulo two.
At $1$ the slope of $p_n$ is $n$. At $-1$ it has slope $3n$ for even
$n$ and value $2$ for odd $n$. The factors $(-2)^k+2$ and $2^k-2$
are nonzero for $k\ge2$. Hence the orders of the difference are
**exactly $k$ at $1$ and exactly the number of even labels at $-1$**.
The single-block case would cancel identically.

## Erasure and the framing of a satellite

Feed a cup into strands 1 and 2. In the inner triple it is on strands
2 and 3. A ribbon twist of this triple slides through the cup by
naturality, leaving a ribbon twist of the other strand. Removing the
single-strand curls is allowed for unframed isotopy. The remaining
cup-cap detour straightens. With an erased block the top cup therefore
propagates around the cycle. Passing through $S$ leaves a long copy of
$K$ on this cup, since its boundary closure is the cap closure of $S$.
It can be confined to a subarc away from the ends throughout propagation.
The last detour joins the remaining strand to the same component.
Any nonempty set of erasures gives $K$.

Use a fixed writhe correction outside the variable boxes for $S$.
Inside each box put $-2n$ signed curls on a single strand together with
its $n$ negative full twists. Erase this whole change at once. All
choices have zero total companion writhe. Cut any knot pattern $Q$ at
a meridian disk, put its remaining tangle on a fixed arc, and denote
the number of disk intersections by $r$ and their orientation signs
by $\epsilon_i$. If $r=0$ there is no dependence on the companion.
Otherwise each original crossing of sign $s$, including a correcting
curl, contributes $s(\sum_i\epsilon_i)^2$ to the satellite writhe.
Indeed its parallel crossings have signs $s\epsilon_i\epsilon_j$ for
all ordered pairs. Thus all the satellite writhe phases agree.

For finite type invariants one can remove individual curls on the
parallel strands. The cabled box then differs from the identity by
a pure braid on $3r$ strands, including the internal full twists of
a bundle arising from the framing correction. Crossing switches
trivialize a pure braid up to braid isotopy because adjoining
$\sigma_i^2=1$ gives the symmetric group. Telescope each box difference
into single crossing differences. Multilinearity in the $k$ boxes
then expresses the full alternating sum as sums on $k$ marked
crossings in disjoint boxes. Every term closes to a knot because
switches preserve the endpoint permutation. For every invariant of
degree $<k$ with values in an abelian group the sum vanishes. Since all
nonempty erasures give $Q(K)$ with the same preferred framing, the sum
is exactly the value on $Q(J)$ minus that on $Q(K)$.

For complex order $j\ge3$, the [Note 11 projector argument](../../Detection_9/jones-moment-11/approximation.tex#L488)
applies with any lift $A^{-4}=t$. The first zero of the loop dimensions
is at $j-1$, so the negligible quotient admits the splitting into
projectors of labels $0,\dots,j-2$ by successive tensoring. The last
projector of label $j-1$ vanishes by its zero trace and the turnback
relations. On label $\ell$ the ribbon twist has scalar
$(-1)^\ell A^{\ell(\ell+2)}$, whose $4j$-th power is one. As $d\ne0$,
the quotient preserves one-loop-reduced evaluations. For the cabled
negative full twist the operator is
$$
 \Theta_{3r}^{-1}(\Theta_r\otimes\Theta_r\otimes\Theta_r).
$$
The two factors commute. Raising to $n=4j$ and including the
$\Theta_r^{-2n}$ from the additional curls gives the identity there.
This time the curls must be retained until their contribution has
been accounted for. Equal writhe phases give the same normalized Jones
value after erasing this box.

At $t=1$ every knot has value one. At $t=-1$ use the standard
zero-framed satellite identity
$\Delta_{Q(H)}(x)\doteq\Delta_{Q(U)}(x)\Delta_H(x^{\sum_i\epsilon_i})$
and $|\Delta_H(-1)|=|V_H(-1)|$. Equal companion determinants give
equal satellite determinants for either winding parity. Every knot
has $V(-1)\equiv1\bmod 4$ by $V(1)=1$ and $V'(1)=0$, fixing the sign.
Thus the stated list of labels gives agreement at every complex root
of order at most $L$. In fact for each $j\le L$ the difference for
**each satellite** is divisible by $t^j-1$ over $\mathbb Z[t^{\pm1}]$,
by considering all complex $j$-th roots and dividing by a monic
polynomial. This proves the same order bound over arbitrary fields
even for satellites.

The representation test is consistent with the mixed orientations.
Use disk-oriented meridians inside the three-braid. A full twist
conjugates the three entries by their product or its inverse. An
exponent dividing $n$ makes the boundary action trivial. The lower
tuple determines the full internal assignment, with every intermediate
label a word in that tuple. Erasing the box therefore preserves the
image subgroup as well as the count, including the cyclic-image
conclusion for $K=U$.

## Reproduction and limits

Run `python3 -IB jones-moment-27/cycle_check.py` from the prototype
root. The [script](cycle_check.py) constructs cups, caps, and individual
crossings. It follows physical strands to determine orientation and
writhe, then smooths each crossing with Laurent integer coefficients.
It obtains $V_K$ and the through coefficient independently from the
insertion. It uses formula (1) only for comparison.

I ran the check successfully. The five bent basis diagrams, six
cup-cap closures, and 24 ordinary cycles agreed, including erasures
and trefoil insertions. The zero-framed $(2,1)$ cable with labels
$(2,4j)$ had reduced Jones polynomial one modulo $A^{4j}-1$ for
$j=3,4,5$. With four labels equal to two its moments
$[(t\,d/dt)^i V(t)]_{t=1}$ for $0\le i\le4$ were $1,0,0,0,73728$.
These are finite checks. The uniform width and degree claims rely on
the arguments above.

The construction tests the limitations of truncation. It leaves
unresolved how to distinguish a nontrivial knot in the exact Jones
fiber of the unknot, or how to bound the number of prime types in
that fiber.
