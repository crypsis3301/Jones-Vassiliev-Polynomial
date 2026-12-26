# No stack length gives a unit

Use [algebra.md](algebra.md) from its beginning through the reduction of the gap braids to $S_i=U^3L^{98n_i}U^{j_i}L^{k_i}$, and [cone.py](cone.py). We need neither a twist or writhe formula nor higher derivatives. Each $n_i$ is nonzero, of either sign. The integer gap braids were completely arbitrary before reduction. The three-through term vanishes. If the annular core coefficient is a signed monomial in $A$, evaluation at $q=-A^{-4}=1$ of the stripped trace must be $\pm1$. Such an integer Laurent trace must itself be a signed monomial in $q$ for a unit knot on the ordinary torus. The gap reduction, by multiplication by central braids, changes it only by signed monomials. The same is necessary on any companion since the Jones polynomial of that companion is a nonzero integral Laurent polynomial and a factor of a Laurent unit must itself be a Laurent unit.

For $q=2,1/2$ put $[n]_w=(w^n-1)/(w-1)$. By the exact transfer recurrence,
$$
 M_n=d_n(M_1+\lambda_n R),\qquad d_n=q^{2n-2}[n]_{q^2},\qquad
 \lambda_n=q^2(1/[n]_{q^2}-1).
$$
Here $R=M_0$ and $|\lambda_n|\le20$, using $[n]_w\ge1$ for $n>0$ and $|[n]_w|\ge1/w$ for $n<0$. Also $|d_n(2)d_n(1/2)|\ge1$ since the two geometric sums have reciprocal terms (in absolute value) and the monomials cancel.

Work with the real matrices at the two values of $q$. If $j_i=0$, combine the two lower powers, thus taking $h_i=0$ and renaming $k_i+98n_i$ as $k_i$. Otherwise $|h_i|=|98n_i|\ge98$. Divide each of the four braid powers $U^3,L^{h_i},U^{j_i},L^{k_i}$ by $\max(1,q^s)$ where $s$ is the corresponding exponent. This divides by a positive factor at least one. Write $P_i$ for the product of $M_1+\lambda_{n_i}R$ with these four normalized factors. All scalars have been accounted for.

For $q=2$ use the interval $I=[0.4291,0.4298]$ and $b=50000$. For $q=1/2$ take $I=[0.9096,0.9100]$, $b=500$. For $z\in I$ write
$$
 (X',Y')^t=P_i(1,z)^t .
$$
The finite certificate gives $|X'|>b$ with constant sign for each fixed matrix, and $Y'/X'$ in the middle 80 percent of $I$. To reproduce it, for $j,k$ take the partition into singletons $-5,\ldots,5$ and the tails through $-6$ or from 6. For $h$ take the singleton zero if $j=0$ and the two tails $|h|\ge98$ otherwise. This gives $13(1+12\cdot2)=325$ boxes at each $q$. On any cell the pair $(1,q^s)/\max(1,q^s)$ is in the segment of its endpoint values (including the limit). Normalized powers are linear in this pair. Each coordinate is separately affine in these three segments, in the slope $z$ and in $\lambda\in[-20,20]$. Thus a common sign and strict bounds at the corners pass to the box. The bounds on the output slope are two linear inequalities after fixing the sign. All corner calculations are exact fractions. The code uses the row normalization and $R=\left(\begin{smallmatrix}0&0\\q-1&1\end{smallmatrix}\right)$ from algebra.md.

Change basis to the two column vectors $(1,\min I)^t,(1,\max I)^t$. Choose each matrix's overall sign so it maps the cone positively into itself. Every column sum exceeds $b$, and both entries of the column are at least a tenth of that sum. A product of $r$ such matrices has the same tenth bound by positive combination, and its column sums exceed $b^r$. Therefore the absolute trace of the product of the $P_i$ is greater than $b^r/5$. Restoring the deleted factors and taking the two evaluations gives for the actual stripped trace $f$
$$
 |f(2)f(1/2)| > 25^{-1} (50\,000\cdot500)^r >1.
$$
A signed monomial gives exactly 1. This rules out every nonempty stack in the given family. The obstruction does not bound other arbitrary knot patterns.
