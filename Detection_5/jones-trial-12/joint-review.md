# Independent check of the two supplements

At baseline `dcdfcce1e3889396c889ecd871b7abbe9cff4740` the target is whether every classical knot in $S^3$ with normalized ordinary Jones polynomial one is the unknot. I checked the arguments supplied in [rational.md](rational.md) and [overlap-review.md](overlap-review.md) against [overlap.md](overlap.md). Both supplementary claims hold. The shorter exterior also works at $L=m$ by the separate refinement below. Global detection remains open.

## Rational models

I used the two-filling and rational slope inputs as inherited in Detection_4, 03-primes.tex and 05-colors.tex. In a least-crossing nontrivial unit, the two distinct distance-one fillings give descent when each cap costs strictly less than the removed exterior. Exchanging the disks also requires strict savings in the model being substituted. One successful filling below the crossing minimum alone gives no such deduction.

With $q=-A^4$, the Gram pairing of $(A^2a,b)$ and $(x,A^2y)$ equals
$$
((q-1)a+b)x-(qa-(q-1)b)y.
$$
The two updates of $(F,H)$ in the note both have determinant $q$, and each preserves $H(0)=1$. This proves coprimality from $(q,1)$. Induction gives $F$ monic of degree $r$ and $\deg H\le r$. In a connected four-ended projection, capping to match the all-$A$ pairing adds two circles in that state and at least one in the all-$B$ state. The cap leaves the projection connected. The internal extreme circle counts thus sum to at most $n-1$, giving width at most $4n-2$. In the exterior normalization the minimum relative exponent is either zero or two, so $4\deg x\le4n$ and $2+4\deg y\le4n$. For fixed right side $q^d$, the difference of solutions is a polynomial multiple of $(H,F)$. It vanishes when both second coordinates have degree below $r$. The simultaneous updates with the stated exterior twists multiply the pairing by $q$ directly.

For the proposed example $H=1+q^2$, $F=q^4+(1+q)H$, whence
$$
 F-H(q+q^2)=q^4+H(1-q^2)=1.
$$
The coordinates at $q=1$ are $(1,2)$, whose rational vector is $(1,1+q)$ by applying the three exterior twists to $(1,0)$. Its ratio differs from the proposed ratio. The proposed pair in $A$ is $(1,A^{10}-A^6)$, of width ten. Both entries are nonzero, so a realizing two-arc projection would be connected. At three crossings the upper exponent is bounded by $3+2(3-1)=7$, giving $J\le-3$. The second cap gives $\pm A^J(1+q^3-q)$ with absolute value one at $A=1$, hence a knot. Since $q'(1)=-4$, its logarithmic derivative there is $J-8\le-11$, outside the possible writhe range $[-9,9]$ for three times the writhe. This refutes the inference from width and pairing to rationality only. It gives no geometric counterexample.

## Exterior length

Use $m=4r$, $r\ge1$, and the notation of the overlap review. The determinant-one matrix $B$ has unique extremal entries at exponents $8,-8$ in positions $11,22$. Thus $W=B^r$ and $W^{-1}$ have support in $[-2m,2m]$, and the respective extremes of $W$ persist uniquely by staying on the corresponding diagonal. For $Z=W^{-1}Y=(a,b)$, a unit replacement forces
$$
 \delta u=\delta a+b+A^{4L}(\delta^2-1)b
$$
for even $L$, with $u$ a signed monomial. Suppose $b\ne0$, of extremes $d,e$, and let $l,H$ be the joint extremes of $Y$.

* If $\min\deg a<d+2$, the lowest term forces $\deg u<d+2$. Thus the shifted top forces $\max\deg a=e+4L+2$. It follows that $H\ge e+4L+2+2m$ from the first coordinate of $WZ$, while $l\le d+2m$ from $W^{-1}Y$. The resulting width exceeds $4m-4$ for all $L\ge m$.
* Otherwise $l=d-2m$ uniquely from $W_{22}b$ in the second coordinate, including when $a=0$. Therefore $H\le d+2m-4$ and $\delta a+b$ ends at or below $d+4m-2$. At $L=m+2$ the shifted product starts at $d+4m+4$. Its entire span $e-d+8$ survives, impossible on the left.

This checks the proposed improvement. For **$L=m$** refine the second case. If the projection of $Y$ were disconnected, its two arcs would project disjointly, giving a scalar planar pairing. Its nonzero second coordinate forces $Y=yQ$. Then $b=W_{11}y$ has minimum $l+4-2m$ by the first-column recurrence, contradicting $d=l+2m$ since $m\ge4$. Thus $Y$ is connected. The sharper width bound above gives $H\le d+2m-6$. Hence $b$ ends at or below $d+4m-6$. The first row of $W^{-1}$ is $(W_{22},-W_{12})$, with both upper exponents at most $2m-2$ since only $W_{11}$ reaches $2m$ and all exponents are even. Consequently $\delta a+b$ also ends at or below $d+4m-6$. The shift now starts at $d+4m-4$, still strictly above this bound. Again the surviving span is impossible.

In each case $b=0$ yields $Y=uWP$. Its $Q$ closure has absolute bracket one at $A=1$ and span $4m$, impossible below $m$ crossings. The final block remains even and has length at least four, so the alternating edges within the layers and the six protected interfaces are unchanged. At $L=m$ the construction has $3m+192$ crossings and $3m+194$ faces. The connected fraction $(m-2)/(3m+194)$ still tends to $1/3$.

I reran `python3 -IB jones-trial-12/overlap_check.py` successfully for the auxiliary unknot, its edge and moves, and the first 40 span recurrences. The symbolic exclusions concern cheaper replacements supported inside the designated disk. The examples are unknots with a simplification across that boundary. Neither supplement rules out a globally minimal nontrivial unit.
