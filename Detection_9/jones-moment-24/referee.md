# Independent check of Theorem 1

I read [the target](target.md) and [the proposed proof](jones-jets.tex)
first. The reviewed source has SHA-256
‘b8e8767f4268c74875f7b4beb56848733e42fffabd220200809f60b93b1a2ddc’.
This review covers the logarithmic range and its corollary. I checked
the applications of the companion papers against their local texts.
I take their underlying topological and counting results and Lackenby's
Theorem 1.1 as inputs.

**Verdict.** I find no gap in Theorem 1 with the target convention
immediately preceding it. In the determinant-one population the
target $P$ itself must have determinant one and pass every test in
$S$. I recommend repeating that qualification in the abstract and
statement. It matters for the suffix. In the unrestricted population
there is no condition on $P$ apart from its crossing budget.

For every fixed such population there is a single $\gamma>0$.
For each fixed $h=o(N)$, every eligible target with $c(P)\le h(N)$
and every integer $2\le k\le\gamma\log N$, the logarithm of the
largest count in the theorem divided by $N$ tends uniformly to
$\log\lambda$. The maximizing polynomial, minimum crossing number
and unoriented mutation class can all vary. This conclusion concerns
exact order $k$ of a nonzero difference. It supplies no lower bound
on the number of distinct prime Jones units forced by one example.

## Closing the row

The row and reading arguments in [IV, §2](../jones-moment-22/ordered-products.tex)
allow all oriented nontrivial prime letters, including repeated letters.
They require at least three letters. The later budget gives this even
before the suffix is added. I use a single fixed minimum diagram and
site per oriented prime, as in IV. The initial horizontal ball from
[III, Proposition 9 and §6.1](../jones-moment-21/fixed-fields.tex)
has the required pairing, cover, old evaluations and extra zero.
The eligibility condition in IV can always be met using a primitive
element of a sufficiently large field of characteristic two.

* The two crossings in $[-2]$ give
  $A^{-2}I+(1-A^4)e$. After turning, multiplication by $e$
  gives $eB=(1-A^4+A^{-2}\delta)e=-(t+t^{-1})e$.
  Thus $F(I)=I$, and the coefficient of $e$ in $F(e)$ is
  $(t+t^{-1})(t-1)$. At $A=1$ the two closure equations for the
  starting coefficients are $\alpha-2\beta=\epsilon$ and
  $-2\alpha+\beta=-2\epsilon$ with the same sign $\epsilon$.
  Therefore $\beta=0$ there. The final unwanted coefficient
  vanishes to order at least $k+1$. The two versions of the last
  twist differ on the cap term only by curls.
* The empty horizontal row closed with ordinary caps is the unknot.
  Comparing the empty and actual rows eliminates the entire surviving
  scalar series up to a writhe monomial. Its value at $A=1$ is one
  and its derivative is zero since $k\ge1$ and all three polynomials
  are knot polynomials. Thus the monomial is one. The simple change
  of variable proves equality of jets over the rationals, then monic
  division in $t$ after a Laurent shift gives the integral statement.
  Replacing the original marker by $I$ at the old tests is legitimate
  inside the completed knot. Each layer then cancels its own twists.
* With the coordinates of [I, §5.3](../prime-jones-distribution/prime-jones-distribution.tex),
  the old boundary surjects onto cyclic homology and kills $x_1$.
  After eliminating its generator the new relations give $x_0=x_2$
  and $f=-2x_2$. The kernel $(1,2)$ becomes $(0,1)$ under $U_2$,
  while the outer fiber becomes $(2,1)$. The last rotation and
  optional twist fix the resulting cap kernel up to sign and give
  distinct fiber slopes $(-1,2)$ and $(3,2)$. Boundary surjectivity
  persists. Mayer–Vietoris therefore gives precisely the homology
  of cap filling, also for the empty row. This handles the determinant
  and, when it is one, the exceptional complex test at $-1$ by I.
* Each new layer has a cover with base an annulus with one order-two
  cone, of orbifold Euler characteristic $-1/2$. Its group surjects
  onto $\mathbb Z*C_2$, excluding a product. The finite surface
  cover argument of IV gives irreducibility and boundary injection.
  Gluing to the open row gives an irreducible cover with a torus
  subgroup. The nontriviality and primeness argument of IV applies.
  At each inner seam compare distances to the same old kernel. The
  layer fiber has distance one, the previous fiber has distance two
  or the product of the original cone orders. The last seam has two
  choices against one possible row fiber. The exclusions for the
  adjacent row piece in IV use only injection, a connected invariant
  seam lift and odd determinant. All three persist here.
* As in IV, injection and absence of intervening products give
  essential, nonparallel cuts. Any omitted seam would remain essential
  in an enlarged piece and hence force that piece to be Seifert.
  All lifted cutting tori separate by mod-two homology. Cutting a
  lifted fibration vertically, with the boundary collar case included,
  would induce matching fiber slopes at the omitted seam. The same
  reasoning works even if several seams are omitted, by cutting
  first along the selected seam and then along the others. Keeping
  all seams leaves the old minimality question unchanged.
* The terminal piece and $k$ force the path across the successive
  two-boundary pieces. The boundary kernel of the **whole** recovered
  ball gives the cap extension of IV, restoring the oriented sum and
  its undirected arc. There are at most two readings per terminal
  piece. Distinct possible terminal pieces admit disjoint collars,
  and III applies to the terminal balls alone, even if candidate
  paths overlap. For $q$ candidates the reduction is divisible by
  $g^q$ and is nonzero at one. The span bound in IV gives
  $q\deg g\le c(J)$. Thus the reading loss is at most $2N$
  independently of $k$.

## Braids and their later coefficients

I expanded $(R_1R_2)^3$ using $E^2=\delta E$, $F_0^2=\delta F_0$
and the alternating length-three relations. In the order
$1,E,F_0,EF_0,F_0E$ the coefficients are
$$
(A^{-12},A^{-14}-A^{-22},A^{-14}-A^{-22},
  A^{-16}-A^{-20},A^{-16}-A^{-20}).
$$
This verifies the formula with $W$ and the quadratic relation follows
by $W^2=(t+1+t^{-1})W$. At $-1$ the roots are $-1,1$. At other
complex tests with $t^3\ne1$ they are distinct roots of unity, and
at one the operator is the identity. For primitive cube roots one
can take $A^2=t$ so $\delta=1$, $A^6=1$ and either crossing
normalizes to one in the closed state sum. For finite rings the
free extension is faithful and the invertible operator has finite
order. One even $M$ works for all required operator tests.

At $u=0$ the simple transpositions are $1+e_i$. Differentiating
the full twist gives $-4(6\,1-\sum P_{ab})$ on its triple.
I enumerated all ten pairs and triples. The weights sum to two
and their matrix multiplied by the triple-pair incidence matrix
is $6I_{10}$. Consequently the first term of $G_p^n-1$ is
$24Mn(P_p-2\,1)u$. The scalar drops out of every bracket.
The identity $\operatorname{ad}_x^3=4\operatorname{ad}_x$ gives
the powers of four in both parities. Directly multiplying the
six permutations with the closing five-cycle in the displayed
order gives cycle counts $1,3,2,4,2,2$. The closure values thus
give $1-4=-3$ and $2-8-2+2=-6$. In both parities the magnitude
is $3(2a)^j n^j/4$. The inverse negates the first nonzero term.
Purity ensures a knot, and conjugates, powers and commutators
preserve the tests as required. Word lengths satisfy a doubling
recurrence with an additive $O_S(n)$.

The complex bound needs a radius independent of depth. A uniformly
submultiplicative norm exists by the finite multiplication table
on a fixed small disk. For $\|G-1\|\le C|u|$, the binomial theorem
bounds $\|G^n-1\|$ by $e^{Cn|u|}-1$. On $|u|\le c/n$ choose
the initial radius small enough that $C_0\|X-1\|$ and
$C_0\|Z'-1\|$ are below one in the commutator estimate. Bounded
inverses follow from the geometric series there. The bounded
closure functional applied to the word or inverse stays within
$1/2$ of the unmodified value one. Cauchy's estimate for the log
therefore costs $(C n)^r$, with no factor depending on $j$.

For the integral bound, freeze the actual braid $T$ in the last
factor $T^{-1}$ of each linear map. Its constant term is one.
After removing one $u$ per map, each error costs another $u$.
Keeping the full multiplication in $\operatorname{ad}_{e_1}$
is crucial. The exact identity $\operatorname{ad}_{e_1}^3=
\delta^2\operatorname{ad}_{e_1}$ gives at least $l-2$ factors
of $\delta$ for a run of length $l$. With $t_0\le s$ errors
and disregarding the possible final $e_3$, the $m\ge j-2-t_0$
leading slots leave at most $t_0+1$ runs. At least
$$
m-2(t_0+1)-(s-t_0)\ \ge\ j-4-2t_0-s\ \ge\ j-4-3s
$$
factors can be taken at the constant value $-2$ when the lower
bound is positive. Together with $a^m$ this gives the asserted
powers of $D=2a$. Multiplication by integral series preserves
the decreasing bound. A log term of power $q\ge2$ requires
$s\ge j$ and $q\le1+s/j$, so its denominator loses at most
$s$ in any valuation. In this range the claimed lower bound
is at most $-s$. This also covers zero coefficients.

## Integral correction and uniform cost

Start with $W^{R_*}$. For $\nu=v_p(D)$ and $p\mid D$,
$v_p(b_r)\le(r+1)\nu$ and the initial log loses at most $r$.
The reserve $10(k+1)\nu$ covers both that loss and the requirement
$(10(k-r)+r+1)\nu$. Once all lower logs vanish, degree $j$ of the
log equals degree $j$ of the integral product. All primes in
$R_jb_j$ divide $D$, including three. Thus division yields an
integer. In degree $r=j+s>j$ a correction group exceeds the
sufficient valuation threshold by at least $(6s-5)\nu\ge\nu$.
This closes the induction, including the last step $R_k=1$.

The base-$2^j$ digits have sum of represented $j$th powers
$|q_j|$. The sum of their bases with multiplicity is at most
$2^{j+1}|q_j|^{1/j}$ by summing a geometric progression. For
$q_j=0$ both sums vanish. For later $r$, monotonicity of sequence
norms gives $\sum n_l^r\le H_j^r$. Hence
$$
H_{j+1}\le D^{10/(j+1)}(1+C)H_j.
$$
For the starting bound, sum the logs of at most $N$ fixed letters
and one closing knot. Its $O_S(k+1)$ crossings give an exponential
bound on the Laurent norm and linear bound on the exponents. A
derivative bound on $|u|\le1/2$ then supplies a zero-free disk of
radius at least $C_S^{-(k+1)}$ on which the log is bounded after
shrinking by a constant. Since $R_*/R_2=D^{30}$, taking $r$th
roots for $r\ge2$ bounds $H_2$ by $C_{\mathcal B}C_S^{O(k)}\sqrt N$.
Even the crude estimate $D^{10/(j+1)}\le D^{10}$ in the recursion
now suffices. Summing the costs $R_j C^j 2^{j+1}H_j$ gives
$C_{\mathcal B}L^k\sqrt N$ with $L$ independent of the alphabet.

## First disagreement, multiplicity and growth

The $R_*$ independent blocks have the same multiset. Their product
is $W_0^{R_*}$. The suffix contributes exactly $R_*-1$ further
closing knots, because the actual closure contributes the last
copy only in the jet calculation. Corrections for
$(W_0 V_{L_k})^{R_*}$ leave one through degree $k$. Appending $P$
and the signed braid gives leading difference $\pm b_k u^k$,
since $V_P(1)=1$. In $t-1$ this is $\pm b_k/(-4)^k$ with sign
chosen accordingly. Its absolute value is a nonzero integer.

Apply [Lackenby, Theorem 1.1](https://arxiv.org/pdf/0805.4706)
once to the entire prime decomposition of each appended knot.
The resulting factor of $152$ is independent of the number of
summands. Unknots have cost zero. The determinant-one condition
descends individually to factors by multiplicativity and positivity.
The $S$ tests are needed only for their product, as IV and the
closure lemma allow arbitrary determinant-one letters. This avoids
any assumption that a test passes to summands.

Fix $m$ first. The closing cost, copies, corrections and final
braid are bounded together by $C_m F^k\sqrt N$ including the
factor $152$. Enlarge $F$ in terms of $S$ alone to bound $R_*$
as well. The target contributes at most $152h(N)$ separately.
For $\gamma\log F<1/4$ these allowances are uniformly $o(N)$.
The floor in $l$ loses less than $mR_*=o(N)$. Thus $l\to\infty$,
$l\le N$, and $mlR_*/N\to1$ uniformly for fixed $m,h$.
The estimate was independent of the choice of block multiset.

There are at least $(A_m^l/(l+1)^{A_m})^{R_*}$ prefixes because
block boundaries are fixed. Even after concatenation, different
prefixes give distinct input words. Fix the more frequent last
twist. The box rotations and adjacent interchanges of
[V, Theorem 11](../jones-moment-23/exponential-gap.tex) apply with
the remaining ball and suffix held fixed up to individual turns.
They preserve the endpoint pairing and both bracket coordinates.
The value and derivative at one fix the writhe monomial, so the
**entire** polynomial is common. This step needs the mutations,
since the jet comparison alone would be insufficient.

The twist choice, reading bound and one common minimum crossing
number together lose at most $4N^2$. For fixed $m$ the logarithmic
multiset loss per crossing is at most
$A_m\log(l+1)/(ml)$, tending uniformly to zero. The lower limit
of the normalized log count is therefore at least $(\log A_m)/m$
for each fixed $m$. Taking the supremum only now and using IV, Theorem 1
gives the desired limit, with the matching upper bound from $A_N$.
Finally V, Theorem 1 bounds the small-norm numerator by
$e^{-b_0N}A_N$, while the theorem at $k=\lfloor\gamma\log N\rfloor$
gives $A_N/B_N=e^{o(N)}$. The corollary follows with $b=b_0/2$.
The terminal zero over a field excludes units from the constructed
family itself, leaving Jones detection open.
