# A crossing reduction from two short traversal intervals

Let a knot shadow be a generic immersion of a circle in the projection sphere. A visit is one preimage of a double point. Use independent fair crossing choices. An interval of the traversal has regular endpoints and length equal to its number of visits.

**Lemma.** Suppose either

1. one interval of length at most \(C\) contains both visits to some crossing, or
2. two disjoint intervals of length at most \(C\) each meet at two or more distinct crossings, meaning that each crossing has one visit in each interval.

There is a set of at most \(C\) distinct crossing labels, all visited in **one** of the given intervals, and a prescription of their signs which makes the diagram nonminimal for every completion. The diagram can be replaced by one for the same oriented knot with at least one fewer crossing. The probability of matching the prescription is at least \(2^{-C}\), even conditional on arbitrary choices off its set of labels.

## Moving an overpass

Suppose a subarc with regular endpoints projects injectively and passes over every strand it meets. Replace its projection by any simple arc with the same endpoints, transverse to the rest away from the endpoints and avoiding its double points. Make the new arc pass over everything it meets. This preserves the knot type.

Indeed the projection sphere divides \(S^3\) into two balls. Realize the rest of the knot in the lower ball, meeting the sphere only at the two endpoints. Realize the overpass just inside the upper ball. These heights respect every crossing. Both the old and new upper arcs are isotopic relative to the endpoints to the same pair of radii through the center of the upper ball. To see this in a round ball, cone each simple projected arc to the center. This gives an embedded disk with the arc and the two radii as boundary. Push the arc slightly in along this disk and slide it across to the radii, keeping its interior in the open ball. Corners can be rounded. The lower arc stays fixed throughout.

In particular no connectedness or emptiness condition on either side of a projected loop is needed. Only the original overpass signs are prescribed.

## Choosing the arc and counting crossings

If an interval contains a repeated label, choose two visits to a common crossing \(p\) whose intervening interval is shortest among such pairs. The intervening visits are all distinct. Take the arc from just before the first visit to just before the second, with the cuts in a tiny crossing neighborhood. It projects injectively and includes exactly one visit to \(p\). Prescribe overpasses at all its visits. The two cuts are on adjacent rays at \(p\), one on each branch. Join them through the quadrant between those rays, avoiding the remaining branch. This removes the crossing at \(p\) and all other crossings of the chosen arc without adding any.

Otherwise each of the two intervals in case 2 projects injectively. Take two mutual crossings \(p,q\) consecutive among the mutual crossings in the first interval. The subarcs between \(p,q\) in the two intervals are simple, and their interiors are disjoint by consecutiveness in the first interval alone. Call them \(A,B\), ordered so the numbers of visits strictly inside satisfy \(a\ge b\), respectively.

Extend \(A\) a tiny distance past \(p,q\) at both ends, still inside its interval. Prescribe overpasses at its \(a+2\) visits, which have distinct labels. Replace it by a close parallel of \(B\) as follows.

* In disjoint small crossing disks at \(p,q\), turn from the cut ends into the parallel through the adjacent quadrants, staying on the side of \(B\) given by each cut end. These turns avoid the continuing strand of \(B\).
* Between the disks take a thin strip along \(B\). Only the \(b\) transverse passages of the rest of the diagram across \(B\) need meet the parallel, once each. If the required sides at the ends disagree, switch sides once by crossing \(B\) in a free part of the strip.

The replacement is simple. The strip and crossing disks can be chosen this small because the diagram has finitely many transverse double points and \(B\) is embedded. The old arc accounted for \(a+2\) distinct crossings, the new one for at most \(b+1\). This saves at least one. The prescription uses at most \(C\) signs in both cases.

## Packing

For \(M\) such configurations with pairwise disjoint sets of prescribed labels, the fraction of minimal resolutions is at most
\[
 (1-2^{-C})^M\le \exp(-2^{-C}M).
\]
Only one successful prescription is needed. The replacement arcs need not be disjoint. If the traversal intervals used by distinct configurations are disjoint but the labels can overlap, choose one prescription per configuration. Its label set meets at most \(C\) other sets because a label has only two visits. Greedy selection retains at least \(M/(C+1)\) configurations with disjoint label sets.
