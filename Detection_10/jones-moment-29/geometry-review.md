# Review of the two crossing sign obstructions

I checked [geometry.md](geometry.md) and [adverse.md](adverse.md) against the
[Round 29 target](target.md) and [Note 28](../jones-moment-28/README.md),
with the cited Detection 7 construction at `86ed3865ded031693776f7a9decb3c9e98f73b95`.
I read the proposed arguments before independently reconstructing the
crossing calculations. Both propositions hold with the stated dependencies.

The quantifiers matter. The satellite diagrams have crossing excess at
most 401 and positive limiting average, even with genuine coefficientwise
agreement modulo two. The braid diagrams realize every sum on one fixed
prime knot of determinant one and zero curvature under the stated local restrictions.
These are separate examples. The second knot has primitive Jones difference.
Neither construction rules out a strictly negative sum on minimum diagrams,
or the existence of a nonzero individual crossing score there.

## Twisted satellites

Take the capped unknot, through pairing and multiplication rule for the
114-crossing tangle from [Detection 7](../../Detection_7/jones-distribution/jones-arithmetic.tex#L569).
The crossing count is $20+38+56$. In the band, “positive” means a positive
braid generator. The opposite directions make its oriented writhe $-1$,
so its corrected value is $-A^4I-A^2E$. Its eigenvalues on $P=E/d$ and
$R=I-P$ are $1$ and $-t^{-1}$. A blackboard parallel of the positive
companion drawing already contributes 118 full framing turns. Its
four-crossing blocks have zero total oriented writhe with opposite
directions. The extra $2(n-118)$ braid crossings therefore give the
stated framing and $114+472+2(n-118)=2n+350$ crossings altogether.

The quarter turn changes the first tangle to $gI+(1-dg)E$. Its eigenvalues
are $d+(1-d^2)g$ and $g$. By the [parallel calculation](../../Detection_9/jones-moment-15/satellite15.tex#L230),
the other tangle has eigenvalues $1$ and $t^{-2n}J$. Taking the reduced
trace with weights $1/d,(d^2-1)/d$ gives $V=1+HC(t^{-2n}J-1)$.

For an independent calculation in $t$, let $Q_0,G_0$ be the two printed
lists in ascending powers starting at degree zero. Then
$$
 C=t^{16} Q_0(t^{-1})G_0(t^{-1})(1-t^{-38})/(1+t)^2 .
$$
This yields support endpoints $(-49,14)$, content two and vanishing
order two at $-1$. Each odd torus factor in the note has endpoints
$m-1,4m-1$ with unit coefficients and value one at $-1$. I obtain
$J$ on $[116,470]$, $B$ on $[-49,16]$ and $L$ on $[67,486]$.
For all $n\ge268$, $486-2n\le-50$ and $470-2n<0$. Thus the two
blocks are disjoint, the factor $t^{-2n}J-1$ is primitive, and the
span is $2n-51$. Gauss's lemma gives the claimed content and the
vanishing of $t^{-2n}J-1$ at $-1$ supplies the third zero.

The prime argument works also for this composite companion. At zero
twist the unknot companion gives the unknot, excluding any knotted
local arc. Wrapping zero would allow the entire pattern to lie in a
ball and would contradict the companion dependence $HC(J-1)\ne0$.
The two intersections have opposite signs, so wrapping is two. A disk
twist preserves both properties inside the solid torus. To spell out
the sphere argument, an innermost inessential circle on the torus
bounds a disk there disjoint from the knot and from the rest of the
sphere in its interior. Capping either sphere disk gives even
intersection with the knot, hence one sphere disk has no punctures.
Its union with the torus disk bounds a ball on the side away from the
knot. The other sphere disk meets the knot, so its interior lies
outside that ball. Pushing across removes the circle, contradicting
minimality. With only essential circles left there is an innermost disk
on the sphere having at most one puncture. Outside the torus this
would compress a nontrivial knot exterior. Inside it would be a
meridional disk contradicting wrapping two. A disjoint decomposing
sphere must lie in the solid torus, where it bounds a ball and would
exhibit a knotted local arc.

For a marked braid crossing the reduced trace of the exterior $aI+bE$
against $-A^4I-A^2E$ is $A^6a+b$. The exterior eigenvalue on $R$ gives
$a=gJ(-t^{-1})^{2n-1}$, so
$$
 x=t^{-2n}(1+t)CJ,\qquad y=-B-t^{2-2n}CJ .
$$
The two contributions to $y$ are disjoint for all $n\ge268$. Computing
the moments directly in $t$ gives $(s,q,r)=(1,-2063169,75731684280613)$
and $D_e=12089864089782$. I obtained the same value for $n=268,269,281,1024$.
As a boundary check the value at $267$ differs, as allowed.

**A small strengthening.** Every fixed crossing score is eventually
constant. Put $m=n-118$. After aligning the two coefficient lists to
give $x-y=V$ exactly, each of $x,y$ has the form
$$
 F A^{8m}+G A^2(A^4-1)\sum_{j=0}^{m-1}A^{8j}
$$
with fixed Laurent polynomials $F,G$ depending on the cut and the list.
Indeed the two displayed multipliers are precisely the through and
cup-cap coefficients of the corrected twist region. For any fixed
integer $k$, the coefficients at $A^k$ and at $A^{8m+k}$ are eventually
constant, by reading the finite sum from either end. All nonzero entries
of $x-y=B+A^{8m+944}L$ occur at finitely many such offsets. In the
quadratic and cubic differences only these offsets contribute. Taking
a common threshold for the 586 cuts proves
$$
 S(D_n)=(2n-236)\,12089864089782+C_*
$$
for all sufficiently large $n$, with a fixed integer $C_*$. No sign of
$C_*$ or minimum-diagram claim is needed.

## Identity braid on a fixed diagram

I used [row 491 of the 18-crossing file](../../Detection_9/jones-moment-26/census.tsv#L3).
Among all $2^{18}$ choices of cyclic orders, exactly the masks $88681$
and $173462$ give 20 faces, by counting cycles of edge reversal followed
by one cyclic step. They are complements. The prime identification relies
on the published table as in the [Note 26 audit](../../Detection_9/jones-moment-26/census-audit.md).
I did not reclassify that knot. The two face cycles in the note have
the first marked half-edge and the mate of the second in one face, then
the second and the mate of the third in the other. This lets a transverse
arc cross all three edges in compatible order for the braid.

The central full twist $Z$ makes $B$ the identity relative to endpoints.
The word $W$ is therefore the identity for every $a,b\ge1$. The cut
argument survives arbitrary counts because each old edge has a route
between its original ends and these routes are edge-disjoint. A cut
separating only new vertices crosses the two incoming edges at the
earliest separated vertex and two outgoing edges at the latest.
This preserves the lower bound four on nonempty proper cuts and excludes
monogons. A decreasing interior bigon would require adjacent inverse
letters. An intervening crossing cannot avoid both sides with just
three strands. The displayed words have no such inverse adjacency,
including across repeated copies. The first and last two letters touch
all three strands at each end and are fixed, so the old and mixed bigons
are covered by the two $a=b=1$ face checks.

For an independent arithmetic check I used ordinary integer coefficients
and enumerated $2^{17}$ smoothings per old cut, obtaining
$$
 (-3,8,-7,-11,-16,-3,0,0,9,-57,0,-3,-11,-16,19,-7,-11,-25).
$$
I also smoothed all $2^{18}$ states of the exterior of the three strands
once. Label the open ends $0,\ldots,5$ in the order $(26,56,37,17,18,53)$.
Use weights $1,z$ for the PD pairings $(01)(23),(03)(12)$ in each
cyclic row and $-z-z^{-1}$ per closed circle. The four nonzero exterior
entries are given below, in degree steps of two.

| Pairs | First degree | Coefficients |
|---|---:|---|
| 03 12 45 | $-4$ | 1, −1, −1, 3, −3, −2, 7, −9, 5, 2, −5, 4, −1 |
| 01 23 45 | $-3$ | 1, −2, 0, 5, −10, 11, −6, −2, 7, −6, 3 |
| 05 12 34 | $-3$ | 1, −2, 0, 4, −6, 1, 9, −16, 14, −3, −7, 9, −5, 1 |
| 01 25 34 | $-2$ | 1, −3, 2, 5, −15, 21, −17, 4, 9, −13, 9, −3 |

For a positive letter apply $E_i+zI$, and for a negative letter
$I+zE_i$. To mark a letter, apply the prefix from the top and the
reversed suffix from the bottom, then join the unused strand. The two
remaining matchings give the two lists up to the sign convention in
Note 28. Each deleted $B$ acts by a common monomial, preserving $D_e$.
Thus the outside braid scores use $X^rX^{-r}$, the first block uses
$XBX^{-1}$ and the second uses $X^rBX^{-r}$. Keeping the indicated
marked crossings even when adjacent inverse letters appear in the
shortened words gives these sums.

| $r$ | Outside, including the old sum $-134$ | First block | Second block |
|---:|---:|---:|---:|
| 4 | $-6196954$ | $-117268$ | $166698355$ |
| 6 | $10527028109$ | $-117268$ | $2497804777064$ |

The first block maximum is $-479$. At $r=6$ the second block minimum is
$960160774$. With one block count fixed the other can therefore drive
the corresponding proportion to one. For $r=4$ the slopes have gcd one
and the positive kernel vector $(166698355,117268)$ moves any integral
solution to positive counts. The stated zero example checks. The old
values persist, so even zero sum leaves nonzero individual witnesses.

## Replay and scope

Both supplied scripts passed from the Detection_10 directory with assertions enabled.

~~~sh
python3 -IB jones-moment-29/geometry.py
python3 -IB jones-moment-29/adverse.py
~~~

The independent computations above used the printed lists and direct
smoothing in memory. The arguments for unbounded parameters are algebraic
and topological. No bound on prime Jones units or deduction of global
unknot detection follows from these counterexamples.
