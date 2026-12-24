# An isolated unknot with no two-change band hit

**The `hit_coverage` premise in [the planner](planner.md) is false.** A 25-crossing drawing of the unknot has no immediate Reidemeister I or II reduction, no unit single switch, no nonzero integral occupied unity line and no coherent untwisted parallel band with exactly two changes at opposite-sign visits giving $V_L=\delta$. This concerns the global premise including ordinary unknots. The drawing does admit type III moves. The test leaves open a statement restricted to minimal nontrivial units, as well as Jones detection itself.

The source convention is [Detection_4](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/dcdfcce1e3889396c889ecd871b7abbe9cff4740/Detection_4), revision dcdfcce1e3889396c889ecd871b7abbe9cff4740, especially 08a-reconnections.tex. Run the [standalone certificate](control.py) from the Detection_5 directory using Python 3.10 or later.

```sh
python3 -IB jones-trial-11/control.py
```

It uses only the standard library. No finiteness, detection or filling theorem enters the proof. All polynomial exclusions use $y=t^{1/2}=7$ modulo $1\,000\,000\,007$, where $y$ and $\delta=-y-y^{-1}$ are invertible. An inequality there certifies Laurent inequality. The proof of unknot type is geometric.

## Drawing and isotopy

Here is the signed visit sequence, positive for over and negative for under, followed by crossing signs in label order from 1 to 25.

```
 -7   6  -5  20  -2  11  14  -1 -20 -24 -21  -3  16  21  -4  -9  10
 13  12   2 -11 -12 -23 -16   3   4 -25   5  -6   7   8 -19 -18  15
  1 -14 -15  18  17 -10   9  22  19  -8 -22 -17 -13  23  24  25

  1   1  -1  -1   1   1   1  -1  -1  -1   1  -1  -1   1   1  -1   1
  1  -1   1  -1  -1  -1  -1   1
```

Use the [Trial 9 braid and bridge convention](../../Detection_4/check_no_hits.py). At a positive crossing take cyclic order outgoing over, outgoing under, incoming over, incoming under. Reverse at negative crossings. An arriving dart along direction $d=\pm1$ at visit $x$ therefore turns at the opposite visit $-x$ into direction $-d\,s_{|x|}\operatorname{sgn}(x)$. The face walk finds 27 faces, no monogons, eight bigons each lacking a common overpass, and seven legal triangles. The face count confirms genus zero of the supporting surface. The bigons offer no type II reduction.

Start with the 18-letter four-braid in `certify_unknot`. Number the top endpoints $0,1,2,3$ and bottom $4,5,6,7$ from left to right. Pair $01,24,35,67$ in the exterior without crossings. The traversal from slot 0 uses all four strands. Upward traversal reverses a sign once for each affected visit. The seed reduces to a circle by the following moves, checked one by one.

* Use the face triangle $5,6,4$. A legal triangle has distinct corners, six distinct visits and both an over-over and an under-under side. Its type III move swaps both ends of each side.
* Replace the all-over visit block $18,3,6$ by one overpass crossing residual edge 8 from its positive dart's face. This edge goes from $-15$ to $-16$. Call the new crossing 6.
* Apply the 18 listed triangle and cancelling bigon moves in the certificate, ending with no crossings.

For the new drawing instead start at the same seed before reduction and execute the 18 entries of `BRIDGES`. Each entry gives a zero-based cyclic start index, a visit length and a list of directed edges. The removed block is wholly over or wholly under. Erase both appearances of its labels and read the residual interval from the block's terminal end to its initial end. Its edges are numbered from 0, including both endpoint edges. Trace faces as before, reversing direction at endpoints. The path goes from the last edge's endpoint face to the first edge's endpoint face, crossing each specified edge from the face of the specified dart. Every step checks incidence and no face repeats. The new arc can thus be drawn simple. For bridge type $a=+1$ over or $-1$ under, a departing dart of direction $d$ gives crossing sign $-da$, by the face turn rule. Retained crossing labels are compressed in increasing order, then new crossings numbered in bridge order. Each replacement is an isotopy relative to the endpoints since the two simple bridges can be lifted over, or lowered under, the entire residual interval. The resulting visits and signs agree with the displayed data.

## No occupied line

Collapse runs of reversed consecutive adjacent labels into maximal antiparallel strips. These are the bigons traversed in opposite orders, read on the two passes. The code verifies common sign within each strip, retaining every singleton. The signed totals in increasing order of the smallest label per strip are
$$
 (2,1,-2,-1,3,-2,-2,1,-1,-1,2,1,1,-1,-1,-1,-1,1).
$$
There are $r=18$ variables. Use the [Trial 10 strip convention](../../Detection_4/check_heights.py). In antiparallel coordinates the oriented turnback $e$ satisfies $e^2=\delta e$. At a single crossing the normalized operator is $-y^s e-t^s I$. Its eigenvalues on $e/\delta$ and $I-e/\delta$ are $1$ and $-t^s$. Thus a strip of total $x_i$ has operator
$$
 z_i I + (1-z_i)e/\delta,\qquad z_i=(-t)^{x_i}u_i
$$
with $u_i=1$ for the given drawing and $u_i=t^{2n v_i}$ for a proposed line.

In `core`, the bit set $B$ selects $I$ and remaining bits select $e$. Trace the smoothings on arcs between visits of the compressed word. At an $e$ join each incoming edge to the other outgoing edge. At $I$ preserve the traversal for even totals and join incoming to incoming and outgoing to outgoing for odd totals, since the underlying traversal then crosses the two positions. If $k$ circles result, the contribution to $\delta^r V$ is
$$
 \delta^{k-1+|B|}\prod_{i\in B}z_i\prod_{i\notin B}(1-z_i).
$$
The two-entry transform of values $a,b$ for bit zero and one gives $a\pm(-t)^{x_i}(b-a)$. Applying it at every bit evaluates all $2^{18}=262144$ choices $u_i=\pm1$. Exactly one agrees with $\delta^r$, the all-plus choice.

If a nonzero integral unity line existed, substitution $u_i=Z^{v_i}$ would give a Laurent polynomial identity in $Z$ over $\mathbb Q(y)$, by evaluating at infinitely many distinct $Z=t^{2n}$. Dividing $v$ by the gcd preserves the identity because it preserves the partition by equal exponents. At $Z=-1$ the primitive vector would supply a sign pattern containing a minus. Its cleared value would equal $\delta^r$ even in the modular test, a contradiction.

## Every band on both sides

The uncompressed single-switch test reverses each crossing sign separately on the fixed traversal and compares $\delta V$ to $\delta$. None agrees. For the band test, start at each of 50 cyclic visit positions. Extend one visit at a time up to the first repeated label, considering every length. Every simple projected interval is represented this way up to moving its endpoints along open edges. Reversing traversal gives the same intervals with sides exchanged. The 251 intervals containing opposite signs give 3769 choices of interval and unordered pair, hence 7538 surgeries on counting both sides.

For interval $P$ and complement $Q$, the first circular word is $P$ followed by its reverse with labels increased by 25. The second begins with $P$ in forward order with labels increased by 50, followed by $Q$ modified at each barrier. At an old barrier visit $x\in Q$, $i=|x|$ in $P$, take the triple $i,i+25,i+50$ in order or in reverse according as $-b\,s_i\operatorname{sgn}(x)$ is positive or negative, where $b=\pm1$ denotes the side. This is the order across the original track, returning cap and forward cap, read in the barrier direction by the rotation rule. Other labels in $Q$ are unchanged. The two new signs are $-s_i,s_i$ because of the reversed returning track. Negate both precisely at the two switches. The mixed signs add to zero since the changes have opposite original signs.

The function `layer` starts with matched ends along each edge of these words. It processes crossings in a greedy order. Each choice at sign $s$ joins ends by the oriented or other smoothing with weights $-y^s,-y^{2s}$ respectively. Joining already matched ends gives one factor $\delta$, otherwise pair the two surviving partners. Adding weights for identical partial matchings gives $\delta V$ upon exhausting the crossings. The test first checks $\delta^2$ at every unchanged pair of tracks. Among all 7538 actual two-change evaluations there are 148 distinct residues and **none equals $\delta^2$**. Neither the switched knot nor an arithmetic test on that knot is being used to infer the two-component answer.

The [search](control_search.py) used the previous trial's signed interlacement and determinant filters to rank simple bridge replacements. The certificate above does not depend on either filter or on the search being exhaustive. No minimality of 25 crossings is claimed.
