# Independent review of the five-strand pattern

**Verdict.** The claims about $P$ in [fresh-wrap.md](fresh-wrap.md) check out. For every oriented knot $K$ the zero-framed satellite has $V_{P(K)}=W V_K$. The pattern has winding one, wrapping three and no local knot. The output is prime for $K\ne U$. All outputs have Jones span at least 32, so units map into a fixed **nonunit** fiber. Neither the existence nor the finiteness question in [target.md](target.md) is resolved.

The comparison revision is `9886e08473f894aaa4a4941c458e15037a510631`. I read the proposed proof and its computation before implementing a separate tensor calculation. My check imports no code or data from that computation. Run both from the workspace root.

```sh
python3 -IB jones-moment-08/fresh.py
python3 -IB jones-moment-08/pattern_check.py
```

## Diagram and independent checks

Write $d=-A^2-A^{-2}$ and $t=A^{-4}$. At the top use an arc at $(4,5)$, at the bottom one at $(1,2)$, and close the rest in order. The middle word $T$ is pure, so its conjugate $B$ is pure too. The signed visits, with downward strands positive, are $1,-2,-4,5,3$. This accounts for every strand. In the seam order the returns have signs $+,-,+$, hence winding one. There are 60 crossings and the braid exponent is 8. For the writhe the conjugating words cancel, and $T$ crosses one strand with all four others twice each. The strand at position 5 after $u$ is label 2, oriented upwards, giving $2(1-3)=-4$. The script checks the writhe using the actual labels at all crossings.

[pattern_check.py](pattern_check.py) uses the free rank-two module on $0,1$ over $\mathbb Z[A,A^{-1}]$. Create a pair by the tensor $U=10-A^{-2}01$ and remove one by $C(01)=1$, $C(10)=-A^2$, $C(00)=C(11)=0$. As two-by-two matrices of coefficients they are inverses, which proves both straightening identities. Also $CU=d$ as a complete contraction. Thus a crossingless planar tangle evaluates by ordinary tensor contraction and every closed loop costs $d$. For a crossing use $R_s=A^s I+A^{-s}UC$ with $s=\pm1$. The program expands the resulting two-bit matrices directly and keeps every Laurent power.

A matching on $m$ inputs and $m$ outputs other than the identity has an adjacent input pair, which kills the input $0^m$. This isolates the coefficient of $z^m$ because each of $m$ essential circles would need its own seam crossing and hence one through arc. The same test injects the top quotient for three inputs and five outputs. The four states have images obtained by inserting $U$ among three zeroes, linearly independent by successive comparison of the position of the single 1.

* Before the bottom contraction, the five-bit image equals $A^4$ times the initial state. This is $A^{-4}$ after division by $A^8$. The bottom contraction kills it. The parity of essential circles agrees with winding modulo two, leaving just $F(A)z$.
* For two parallels, create nested pairs at $(7,10),(8,9)$ and remove pairs at $(2,3),(1,4)$ in that order. Swapping the two blocks of two by moving the rightmost left strand first interchanges the two middle generators in the candidate formula. Those generators commute. The exact coefficient of $z^6$ before scalar removal has support $-152,-148,\ldots,120$ in $A$, with both end coefficients $-1$. After multiplication by $A^{-32}$ it gives $861674$ at $A=2$ modulo $1000003$.
* To check $W$, close in the plane by three nested additional pairs to the right, apply $(-A^3)^4$ and divide by $d$. This direct calculation reproduces every displayed coefficient, support $-19,\ldots,13$ in $t$, $W(1)=1$, $W'(1)=0$, and $W(-1)=293$. Also $A^{-20}W(A^{-4})$ gives $939087$ in the same modular test.

I checked the proposed trace computation separately. On the three-end one-cup module the two elementary generators have matrices
$$
E_1=\begin{pmatrix}d&1\\0&0\end{pmatrix},\qquad
E_2=\begin{pmatrix}0&0\\1&d\end{pmatrix}.
$$
The traces of $E_1,E_2,E_1E_2,E_2E_1$ are $d,d,1,1$ respectively, agreeing with their annular $z$ coefficients. The identity has trace 2 and $z$ coefficient zero. Its coefficient in this tangle is zero, so the stated trace shortcut and the combined scalar $A^{12+8}$ are valid. The partner-index recurrence is planar gluing with removal of a loop exactly when the two indices were paired. Losing two through strands is irreversible. The modular evaluation only certifies nonvanishing, and the claimed vanishing is established integrally.

## Wrapping, framing and topology

Every meridian disk meeting $P$ in $r$ points can be met in $2r$ points by its blackboard two-parallel. Take a small parallel using the prescribed normal field, concentrating any twists away from the disk. The degree bound from resolving the cut-open diagram therefore gives $6\le 2r$. The displayed seam realizes equality.

To check framing, for two disjoint curves in the pattern torus the change of their linking number under two embeddings depends bilinearly on their homology classes. Indeed replacing one curve by a homologous curve changes each linking number by the same intersection with a bounding chain inside the torus. On two parallel cores the difference is the difference of longitude framings. Thus inserting a zero-framed companion preserves the framing $-4$ of the drawn pattern. Evaluating $Fz$ in that neighborhood gives $F d V_K$, and correcting by $A^{12}/d$ gives $WV_K$ as claimed. A minimal companion diagram of writhe $w$ costs $9c(K)$ crossings upon tripling, then $6|w|$ for framing corrections. The claimed upper bound $60+15c(K)$ follows.

For the local-knot argument fix the displayed minimizing disk $D$. Minimize the number of circles of intersection with $D$ among spheres bounding local knotted arcs. If circles remain, an innermost cap on the sphere has at most one puncture, using both sides of a lone circle if necessary. Its boundary bounds a subdisk of $D$ with at most one puncture by disk replacement and minimal wrapping. An innermost circle there bounds a disk $E\subset D$ missing the sphere in its interior and having at most one puncture.

Compress the sphere along $E$, pushing the two new caps off $D$. Each resulting sphere has strictly fewer circles. If $E$ is inside the original ball, it cuts it into two balls. A single puncture splits the old arc as a connected sum, and zero punctures retain the old arc in one ball. Thus some new ball carries a local knot. For the outside case thicken the old ball and $E$ together, keeping the old ball strictly in the interior. This amounts to adding a two-handle to a ball along an annulus on its boundary, giving $S^2\times I$. Its two boundary spheres separate, and exactly one faces the complementary region reaching the boundary of the solid torus. That sphere bounds a ball containing the old ball by irreducibility. It has at most three punctures, an even number, and cannot miss $P$ because $P$ enters the old ball but has nonzero winding. Its two-punctured arc retains the old local summand. This verifies the delicate outside case.

With no circles, $D$ misses the whole local ball since $\partial D$ lies outside it. Cutting along $D$ leaves one monotone arc and two arcs each with just one turning point. Ignoring the other strands, the latter two are boundary parallel by joining paired points in each horizontal disk with straight segments. A monotone arc is likewise boundary parallel by straightening level by level. A local knot would give a nontrivial summand of an unknot by closing the affected arc on the boundary.

For $K\ne U$, minimize intersections of a decomposing sphere with the companion torus. A circle inessential on the torus has an innermost torus disk. By parity one corresponding sphere cap is unpunctured. Their union bounds a ball on the side away from the knot and the rest of the sphere, so the cap may be pushed across, decreasing the intersection number. If only essential circles remain, an innermost cap with at most one puncture contradicts exterior incompressibility or wrapping three. Disjointness puts the sphere inside the torus, giving the excluded local knot. Nontriviality follows already from additivity of polynomial span under products. [Schubert's bridge inequality as stated by Schultens, Theorem 3](https://www.math.ucdavis.edu/~jcs/pubs/satelliteknots.pdf#page=9) also gives $b(P(K))\ge3b(K)$.

## Prior work

The three words $x,y,T$ occur in [Bigelow, p. 403](https://arxiv.org/pdf/math/9904100#page=7). [Ren, §§1–2](https://arxiv.org/pdf/2609.11084) already uses the one-cup Burau method for a six-strand construction of wrapping four and degree at most two. Ren's Remark 1.3 also records the two-parallel test. That knot has winding zero. The revision's [moment 03](../../Detection_7/jones-moment-03/amplify.md) distinguishes Ren's threshold from the degree-one condition. [Trial 16](../../Detection_6/jones-trial-16/satellite.md) supplies general satellite arguments. I found no matching winding-one construction in the baseline or the targeted literature search. This is a limited comparison and establishes no literature priority.
