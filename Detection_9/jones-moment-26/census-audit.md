# Independent check of the crossing cuts

I reviewed the initial [calculation](README.md) and [census](census.md) against the [Round 26 target](target.md). The initial README and checker match the two hashes in the target. The reviewed SHA-256 prefixes are `da3d593a91ef` for census.md, `b1dada49fe39` for census.py, `f3bf4f131e71` for census.cpp and `ba5b26b8322e` for census.tsv.

## What the test proves

The question is whether $V_K=1$ forces the unknot for every oriented classical knot in $S^3$. In a crossing exterior, each nonzero coefficient is a Laurent monomial in $z$ times a polynomial in $t=z^2=A^{-4}$. If both coefficients vanish at a common nonzero $t$ over a finite field, take a finite extension containing a corresponding $A$. The reduced bracket gluing formula

$$
 d(ac+be)+ae+bc,\qquad d=-z-z^{-1},
$$

vanishes for every complementary pair $(c,e)$. The writhe multiplier is invertible. Thus every **knot** filling has a Jones zero there. A single such cut in a single diagram suffices to exclude the knot. A miss does not certify a unit filling.

This applies to an orientation-preserving copy of the specified tangle. Mirroring changes a witness $t$ to $t^{-1}$ and preserves existence of a witness. In particular the fixed value $30$ in the initial calculation changes to $55$ modulo $97$ for a reflected copy. The distinction matters, as the reduced coefficient list for the displayed $E$-closure evaluates to $82$ at $55$ modulo $97$.

Using the explicit fourth-crossing complement from [Note 17](../jones-moment-17/curvature17.tex#L1041), I obtained $R(2,1)=(37z,1)$, $R(3,1)=(57z,1)$, $D=(93z,-1)$ and $B=(69,12z)$ modulo $97$ with $z^2=30$. Here $z^{-1}=55z$, $d=41z$. The stack of $12zE$ and $dI-E$ vanishes by $E^2=dE$. The following twist preserves zero. For the $E$-closure I reproduced determinant one, curvature zero and span 18. The two 14-crossing PD rows agree with the source file and have curvatures $-96,96$. The original checker reproduces 11 and 7 successes respectively, including the first-position witnesses $(31,2)$ and $(163,64)$.

## Data and independent checks

I used local copies of all seven inputs listed in [the replay instructions](census.md#replay). Each SHA-256 matches the stated digest. The temporary determinant-one PD list used for this review had SHA-256 `cbc884cfdf6ab3112c9f37d0ebe7292e951ec743658a8507babc16262190bffb`. I ran both Python checkers with assertions enabled, including the PD mode of the census checker. I did not rerun the full C++ screens.

* The KnotInfo archive has 1,701,935 rows with 26,840,654 crossing positions. I matched all 4,069 distinct retained rows to this archive. For every retained row the Python check of a filled cut verifies determinant one and the recorded nonzero curvature. I recovered the twelve names and curvatures in the census, and at least one successful cut in each of the remaining 4,057 rows.
* In the Dartmouth files I matched every retained DT code and Jones string to its one-based row. I also separately evaluated all 29, 86 and 245 satellite entries at 17, 18 and 19 crossings. Respectively 2, 3 and 5 had determinant one, all with nonzero curvature.
* The 52 retained diagrams passed the sphere and component checks. Filling every cut reproduces the stored Jones list up to a signed monomial and possible inversion. For an additional check using the same exterior polynomials, I trial-divided their absolute resultants and computed polynomial gcds directly modulo prime divisors, discarding powers of $t$. Every reported hit gave a positive-degree gcd after this removal. For every miss I ran extended Euclidean division over $\mathbb Q[t]$ and verified integral coefficients after normalizing the identity to 1. I repeated the latter check at all 169 cuts of the twelve lower-crossing diagrams with no hit.

| Retained diagrams | Total cuts | Common nonzero root | Integral Bézout identity |
| --- | ---: | ---: | ---: |
| 2 at 17 | 34 | 31 | 3 |
| 9 at 18 | 162 | 155 | 7 |
| 41 in the 19 prefix | 779 | 726 | 53 |

Each of the 52 DT diagrams has at least one hit. At 17 crossings the only misses are positions 7, 8 and 15 in row 936. Thus the every-crossing assertion fails even with zero curvature, subject to the prime and minimality labels of the table. The lower-crossing rows disprove the every-minimum-diagram assertion **with curvature omitted** under the same table assumptions.

## Code review and limits

For the endpoint test, any remaining prime after removing factors of the two endpoint gcds divides the homogeneous resultant. A common projective root in that characteristic cannot lie at either endpoint. This gives the required finite extension. Resultant 1 yields an integral identity by the adjugate. Other inputs can remain undecided. The Python checker requires decisions for all 975 retained DT cuts and every cut of a lower-crossing diagram reported as having no hit.

The smoothing weights in both implementations are $1,z$ in the order of the PD pairings of Note 17. The C++ comment labelling the weights $x,1$ for $x=A^2$ is potentially confusing. The actual shift by the second index implements $1,z$ for $z=A^{-2}$, equivalent to $x,1$ up to a monomial when $x=z^{-1}$. The loop factors, packed width, exact division by one loop and moment formula agree. The coefficient mass bound follows by completing any partial state to a smoothing of the connected projection, with at most $n+1$ circles. For the rational coprimality screen, $10^9+7$ is prime by trial division. The two degrees are preserved by the asserted coefficient bounds, and the modular pseudo-remainder products and their differences fit signed 64-bit arithmetic. A degree-zero modular gcd then excludes a nonconstant rational gcd.

The 20,682,230 primitive pairs and their coprimality, the completeness of the 4,069-row PD selection, and the full hyperbolic filter counts remain **reported screen results** in this review. I checked their algorithm and the retained data. I did not independently verify all rejected rows or the external classification. Assuming those screens, the published prime tables, the DT and minimum-crossing identifications and the tabulated Jones values, the evidence gives the **some-minimum-diagram** assertion through 18. Alternating nontrivial knots have determinant greater than one by the spanning-tree formula. The torus crossing formula $(p-1)q$ for coprime $2\le p<q$ leaves only alternating possibilities at 17 through 19. The 19 hyperbolic prefix has no completeness or random-sampling interpretation.

The universal assertion about every minimum diagram at 17 and 18 remains untested beyond the chosen representatives. Reflection and reversal preserve the test, but these row counts are not counts of all oriented types. A global theorem giving a hit on some diagram of every nontrivial prime with determinant one and curvature zero would imply detection. Each prime factor of a Jones unit has unit Jones polynomial by multiplicativity, normalized to 1 by the value and derivative at 1. The computations give no such global theorem, finiteness conclusion or asymptotic rate.
