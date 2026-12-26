# Farey neighbors at a minimum of \(H\)

I checked the proposed corollary against §§2 and 18–26 of [descent.tex](descent.tex), with the baseline in [target.md](target.md). It holds for **every minimum diagram of any prime minimizer from §26**. The sign of the marked crossing is a hypothesis.

Let the disk have rational slope \(\alpha\) of height \(r\ge0\), and let \(\beta\) be a Farey neighbor of height at most \(r\) whose closure is the unknot. The determinant-one closures at \(\alpha,\beta\) give \(\Delta(\alpha,\lambda)=\Delta(\beta,\lambda)=1\) by §2, where \(\lambda\) is the exterior homological longitude. Its closure has determinant zero and hence cannot be a knot. It has two components, since there are only two exterior arcs. Equivalently the three slopes give distinct nonzero classes modulo two, and \(\lambda\) gives the exterior pairing.

Choose lifts \(b,l\) of \(\beta,\lambda\) forming an oriented basis in the order of the local cup-cap and through axes. An orientation-preserving collar of endpoint half twists realizes this basis by §2. The central crossings map to \(b+l,b-l\) projectively. Exactly one is \(\alpha\) since it is adjacent to both basis slopes. Closing that crossing gives \(K\) by rational tangle classification relative to the ends. The two-component smoothing is necessarily oriented at a knot crossing, so the through smoothing gives \(\lambda\), and the cup-cap gives \(\beta\). In particular the central strands are coherently directed. Reversing both strands leaves the sign unchanged. Changing lifts with the intersection sign fixed only negates both together, so the marking cannot freely prescribe a negative crossing.

If this crossing is negative and the \(\lambda\) closure has linking number zero, it is eligible. The positive partner \(\gamma\) is the other of \(b\pm l\), hence \(2b-\alpha\) with a suitable lift of \(\alpha\). In the original chart this means one of \(\alpha\pm2\beta\) up to sign. Both candidates have height at most \(r+2\).

* At \(r=0\) the original slopes are the distinct axes, and each candidate has height two.
* At \(r>0\), §20 makes \(\beta\) a parent of \(\alpha\). Write \(\alpha=v+w\), \(\beta=v\) in the signed quadrant of \(\alpha\). Adding \(v\) twice follows the ray of successive mediants to height \(r+2\). The other candidate is \(w-v\). At \(r=1\) this has height one. At \(r>1\) the later parent was inserted between the earlier one and another older vector. Their difference up to sign is that older vector, of height at most \(r-2\).

Redraw \(\gamma\) inside the same disk, discarding the collar. The exterior uses \(c(K)-r\) crossings by §18. Hence \(c(K')\le c(K)+2\), contradicting §26, which applies to the marked crossing regardless of the size of its presentation. In particular one need not identify a crossing in the original diagram.

There is also a direct small marked drawing. For \(r>0\) the parent pair takes \(r-1\) successive replacements of one bounding vector by the sum of the pair, starting at the signed axes. Each is realized by one half twist, with the axis order chosen by a rotation if needed. The two possible longitudes are \(w,w+2v\). The latter takes two further twists fixing \(v\). Thus the collar plus the central crossing costs at most \(r+2\). At \(r=0\) the longitude is \(\alpha\pm\beta\), requiring just one twist fixing \(\beta\) before the central crossing.

## Crossing-free disk

For two coherent through strands the outside must pair opposite corners, since it joins outgoing ends to incoming ones and the original closure is a knot. Suppose the cup-cap gives the unknot and the mixed crossing signs of the two exterior arcs sum to \(-1\) in their original orientations. Insert a cancelling negative-positive braid pair. At the negative crossing the cup-cap smoothing leaves a removable curl on the reconnection. The oriented smoothing leaves the positive crossing and closes each outside arc separately. The surviving crossing is mixed, with sign still positive, so the linking number is \((-1+1)/2=0\). This is an eligible site at exactly \(c(K)+2\) crossings, impossible by §26.

The argument excludes these configurations conditionally. It gives no reason one must occur, leaving Jones detection and prime finiteness open.
