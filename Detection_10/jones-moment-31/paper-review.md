# Independent review of the two-band manuscript

I checked the initial 434-line [manuscript](two-bands.tex) against [the target](target.md), starting with the statement and paper before comparing the local derivations in [explore](explore.md), [torus](torus.md) and [interaction](interaction.md). The comparison baseline is the prototype through round 30 and checkout `86ed3865ded031693776f7a9decb3c9e98f73b95`. I find the stated structural theorems and example sound. This does not resolve either universal detection step or establish a strict exclusion beyond the earlier filters.

## Geometry, signs and normalization

The degree-two and constant coefficients of the normalized determinant of the genus-one Seifert form vanish. Taking a primitive right kernel vector first, the change of second vector by minus the product of its self-pairing and the nonzero mixed entry kills its self-pairing and makes it a left kernel generator. Swapping the generators while reversing one preserves orientation and exchanges the position of the zero mixed entry, so the reference exchange can be chosen positive. Relative to that reference the two changes in mixed entries come from precisely the same signed mixed crossings. They vanish, as do the two framing changes. Reversing one leg in the plat then leaves zero total writhe.

Orient the curves so the first smoothing of $xy$ has slope $c=x+y$, and orient $z=x-y$. The determinant of $z,c$ is twice that of $x,y$, so the two first smoothings of $zc$ give two copies of $x$. The opposite pair gives two copies of $y$. The remaining faces yield the puncture boundary and one contractible circle. The constant terms cancel against the latter. The variance identity follows from $E(b^2)=1+dJ_3(K)$ and $E(b)=\delta$, with no multiplicativity hypothesis.

For the disk evaluation the trivial pair has normalized weight $1/\delta^2$, and erasing just one strand leaves weight one before subtracting that pair. The double-adjoint projector before exchange has weight $d^2/\delta^2$. The nested cup minus the adjacent cup divided by $\delta$ has squared norm $d$, and contracting the middle positions gives $\delta-1/\delta$. The two surviving weights before exchange are therefore $d/\delta^2$ and $d(d-1)/\delta^2$. The twist ratios give eigenvalues $q^2,-q$ with signs from symmetry and antisymmetry at one. Since $q(d-1)=1+q^2$, the table and total agree. Stacking raises each scalar to the stated power by purity and multiplicity one, including the vacuum scalar from the plat.

## Example and references

Deleting either pair of legs sends the pure commutator to a commutator in the abelian two-strand group. Every mixed crossing sum also vanishes before the terminal exchange. I separately propagated integer Laurent coefficients on noncrossing matchings from the disk to the two caps, with ribbon letters $1,1,2,2,-1,-1,-2$. For each fundamental letter of sign $s$, shift the unchanged matching by $s$ in $u$ degree and the reconnected one by $-s$, multiplying the latter by $\delta$ if its two ends were already paired. Closing with one fewer loop factor yields the signed coefficients in ascending $q$ degrees

    (-2,-1) (-1,1) (0,1) (2,1) (3,-1) (4,1) (5,-1) (8,-1) (9,1).

The first four power sums of the exponents weighted by these coefficients are $1,0,0,144$. Thus the cubic term is $24h^3$. The value at $u=2$ multiplied by $2^{36}$ is $-16423702298639$, matching the manuscript.

The linked PDF for Note 15B exists at the pinned revision. Its [local source](../../Detection_9/jones-moment-15/satellite15.tex) gives the topology in Lemma 1, product in Theorem 2, and square-knot coefficient in section 4. The required coefficient is twice $-(3^2-1)$. The two external citations were checked through the local formulas and independent resolutions, without reopening the external articles. The Habiro convention also agrees with [round 30](../jones-moment-30/third-color.tex).

## Arithmetic and scope

Let $N=(1+q^2)T-q^2C$. The disk identity gives $N=A+B-1-(d+1)(V-1)/d$, integral because $d\mid V-1$. Thus reduction modulo the inserted colors is legitimate even if $T$ has denominators. The relation $RXY=X+Y-1$ with $R=P/Q$ gives $ (Q-P)XY=Q(X-1)(Y-1)$. Both $X,Y$ are one modulo $D$, hence $D^2\mid Q-P$. For the example $1-R$ has order three, excluding all local insertions.

The factorization into $Q(Q-P)$ is reversible since $P(1)=1$. After taking signed divisors, the only remaining ambiguity is one exponent. A root off the unit circle bounds that exponent by exact modulus comparison, and a repeated root fixes it by logarithmic differentiation. For Laurent $R\ne1$, order four agreement at one excludes a monomial and excludes all roots lying on the unit circle by the positive second logarithmic derivative. In the rational case the resultant stays primitive even at primes dividing the leading coefficient, because the monic modulus $x^n-y$ makes the determinant argument valid after reduction. Its leading coefficient fixes at most one positive $n$ for each sign in the nonmonic case. The monic squarefree case gives a finite period, including period one for units. Coprimality to $D$ makes the two remaining tests independent of the exponent. These tests concern formal color pairs only.

For the transfer step I recommended spelling out the direct Habiro consequence. With $X_j=q^j+q^{-j}$, the hypothesis $V_K=1$ forces $H_1(K)=0$ and gives
$$
J_3(K)-1=(X_3-X_1)(X_3-X_2)H_2(K).
$$
Proving $H_2(K)=0$ is still required. The genus-one argument also leaves the single mixed equality open, even though the separated subclass suffices for the third-color detection reduction. The review covers the claims in the supplied draft, independent of stronger assertions in the working notes.
