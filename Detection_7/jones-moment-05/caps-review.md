# Independent review of bounded odd shifts and exact pairing

I reviewed [target](target.md), [algebra](algebra.md), [distance](distance.md), [caps](caps.md) and the added [exact](exact.md), against the supplied baseline 1cef0bf. The bounded odd shift rate, finite saturation, cutoff consequences and exact mirror-double equivalence hold. Two qualifications matter for the last note. Compute the critical cap using **vertices**. The exact equivalence does not in general extend to one prescribed odd distance greater than one. The verification follows.

## Word matching

Use labelled letters of a nonempty finite multiset $A\subset\mathbb Z^2$, with $P(x,z)=\sum_A x^iz^j$. Write $a_n(s)$ for the word multiplicities, $M_n(D)$ for the minimum unmatched count and $L$ for the lattice of differences. A substitution from $F$ has source letters on $F$ and arbitrary target letters, preserves word length and $j$ sum, and changes the $i$ sum by an odd amount of absolute value at most the fixed integer $D\ge1$. Use all nonempty faces, including the whole convex hull. The rate is
\[
 R=\max\left(\max_{|z|=1}|P(-1,z)|,\ \max_{F\ {\rm trapped}} |A_F|\right)
\]
with empty maximum zero. Evaluation cancels each pair. All words on any one trapped face survive. These prove the lower bounds, including the full trapped case. Full accessibility is equivalent to the presence of an allowed vector in $L$, by writing a lattice combination as a sum of differences of letters. Then $\{r:(r,0)\in L\}=d_0\mathbb Z$ with $d_0$ positive, odd and at most $D$. All sites of a given row occupy one residue modulo $d_0$. In dimension one the support is horizontal.

### Interior and endpoint estimates

For clarity, take coordinates on the difference lattice after translating one letter to zero. In the relative interior, tilt the labelled probabilities proportionally to $\exp(\theta\cdot a)$ to get mean $s/n$. On compact interior sets the minimizing parameters of $\log\sum_a e^{\theta\cdot a}-\theta\cdot s/n$ are bounded, since the objective grows at least as the distance from the mean to the relative boundary times $|\theta|$. Positive covariance gives uniqueness. In these coordinates the only point of modulus one for the characteristic function on the torus is zero, by generation of the lattice. Compactness gives a uniform gap away from zero.

For fixed lattice $u$, Fourier inversion at $s+u$ after tilting has a common positive leading factor times
\[
 e^{-\theta\cdot u}
 \left(1+\frac{C_\theta+B_\theta\cdot u-u^T\Sigma_\theta^{-1}u/2}{n}
 +o(n^{-1})\right).
\]
Indeed at Fourier variable $y/\sqrt n$ the exponent beyond the Gaussian has first term an imaginary odd cubic minus $iy\cdot u$, divided by $\sqrt n$, then a quartic divided by $n$. The first term integrates to zero. Squaring contributes the displayed quadratic after Gaussian integration, plus constant and linear terms. On $|y|\le n^{1/25}$ the integrated remainder is $O(n^{-3/2})$ by uniform Taylor bounds times a polynomial against a Gaussian. Outside, use the uniform covariance bound near zero and the gap elsewhere. Thus all compact interior lattice sites are occupied for large $n$, and the ratio $a_n(s+u)a_n(s-u)/a_n(s)^2$ is $1-u^T\Sigma_\theta^{-1}u/n+o(1/n)$, strictly below one for $u\ne0$. This applies in particular to $u=(d_0,0)$ and separately in the lattice of any positive-dimensional face.

Take rows whose scaled heights converge inside the projection, or the unique row for a horizontal segment. The two limiting endpoints are distinct. Their minimal faces are vertices or nonhorizontal edges. Each fiber approaching such an endpoint has uniformly $o(n)$ letters outside its face, by exposing the face with a linear functional. For a trapped face this gives an upper bound $|A_F|^n\exp(o(n))$.

Otherwise fix one substitution of length $k$ there. Its displacement points inward by the supporting line, or by extremality for a vertex. Its target uses at least one outside letter. In the donor fiber choose uniformly a word and ordered distinct slots. With probability $1-o(1)$ all $k$ slots are on the face. Condition on the outside letters and their locations. The remaining mean tends uniformly to a relative interior point of the face. The probability of the specified source word in these slots is bounded below uniformly. Under a tilt to this mean it is the product of the specified probabilities times the ratio of the local probabilities for the remaining sum and original sum. This ratio tends to one by the same Fourier estimate with a bounded centered offset, and the vertex case is immediate. Tilting preserves the conditional law given the sum. In the recipient fiber the reverse event has probability $o(1)$ since the chosen slots must include an outside letter. Replacement bijects the successful word-slot choices. The recipient to donor count ratio therefore tends to infinity.

### The splice between the ends and middle

Fix $B>R$. In fixed sufficiently small disjoint end strips along this row sequence, for all large $n$, each trapped end has counts at most $B^n$ throughout. At each untrapped end the fixed inward step $m d_0$ gives amplification at least $C=10^D$ at every occupied donor. Otherwise failures in shrinking strips along a subsequence contradict the endpoint estimates. The strips have fixed positive width in scaled coordinates.

Discard the trapped strips. At an untrapped end process the outer half of the strip in order inward. The recipient has yet to donate and has only one possible donor, so each remaining donor can be exhausted. Only the first $m$ surviving lattice sites at this end can lose any mass, each losing at most $1/C$ of its original count. These sites and their next $m$ inward steps are in a compact interior part of the same strip for large $n$. Before losses the $m$ successive inward ratios starting at each such site are decreasing by strict log-concavity and have product at least $C$. Hence the first ratio is at least $C^{1/m}\ge10$. After losses each such first ratio is at least $10(1-1/C)>1$. This controls every surviving edge incident to a changed site, including the edge to the untouched middle. The middle itself is positive and log-concave, so the entire remaining interval is unimodal. No assertion of log-concavity after the changes is needed.

Match greedily inward on both sides up to the immediate neighbors of a mode. They have the same parity, and matching their combined demand against the mode leaves exactly the absolute alternating sum, also valid for a mode at an end. Since $d_0$ is odd this is the absolute signed row sum after deletions. Matching preserved the sum. The original sum has absolute value at most $\max_{|z|=1}|P(-1,z)|^n$ by coefficient extraction. Discards cost at most twice their number in the final bound, hence $O(n)B^n$ per such row. **With no trapped ends the matching realizes the exact absolute signed row sum.**

At heights tending after scaling to an extreme in dimension two, fix the positions and values of the $o(n)$ letters outside the extreme face. There are $\exp(o(n))$ choices. If trapped, count directly. Otherwise apply the horizontal result to its remaining letters. The face spectral value is bounded by the full one by coefficient extraction in $z$, and substitutions from its subfaces necessarily stay on the extreme face. Thus the residual has upper exponential rate at most $R$. Taking a subsequence of rows of maximum residual with converging scaled heights, and using only $O(n)$ rows, proves $\lim M_n(D)^{1/n}=R$ even for $R=0$.

A stress test has horizontal multiplicities $10,9,1$ at $0,3,5$. At $D=3$ the left endpoint alone contributes $10^n$ words with no unit-step neighbor. Its three-step recipient has $9n10^{n-1}$ words. Only the right endpoint is trapped, giving rate one. The larger inward step is essential here.

## Finite cap and powers of knots

For coordinate spans $c,J$, partition paired letter differences of a substitution into minimal zero-sum blocks in $j$. Reorder each block by choosing the next sign opposite the running sum after its first entry. Minimality excludes early return or repeated partial sums. The initial zero and all preterminal partial sums lie in $[-J,J]$, so a block has length at most $2J+1$, including $J=0$. Some block has odd displacement, of size at most $c(2J+1)$. Hence at cap $\max(1,c(2J+1))$ every trapped face survives unrestricted matching. Unrestricted matching leaves precisely the sum of absolute signed row coefficients, at most $(nJ+1)\max |P(-1,z)|^n$. This proves saturation of the rate.

The order $cJ$ can be necessary for general multisets. Take $(0,0),(c,1),(0,J)$ with $c,J$ odd positive and $J\ge3$. The horizontal generator is $cJ$, while $\max |1-z+z^J|<3$ since equality would require $z=-1$ and $z^J=1$. Below $cJ$ every word survives. At $cJ$ all proper face masses are at most two and the spectral value exceeds two by taking a $J$th root nearest $-1$.

Using the reduced connected-sum tensor rule as in algebra.md, each cutoff multiset on a power is $F_t^n$ in additive bidegrees. The two-bar basis change there is homogeneous and splits off two bars of the minimum length, shifted by the endpoints of the other factor. Pairing bars pairs both endpoints whenever retained. Conversely, fixing the first minimum bar, match the entire left word first, then the entire right word for each unmatched left word. Thus
\[
 M_n(F_t,D)\le1+2U_n,\qquad
 U_n\le\sum_b m_b\sum_{k=0}^{n-1}
 M_k(F_b,D) M_{n-1-k}(F_{b-1},D)
\]
with $M_0=1$. The last free cutoff gives rate one. There are only finitely many distinct cutoffs, so a uniform constant times $B^k$ bounds each word residual for any $B$ above their maximum rate. This proves the claimed limit of $\max(1,U_n)^{1/n}$ and saturation at the stated cap using the cube span.

For a unit, $H=(h+1)/2$ bounds the cutoff spectral term by the two counts $h_t$ and $1+h-h_t$. A horizontal row takes at most one endpoint per bar plus the free term. A nonhorizontal face takes a single parity per row, whose maximum possible total in $F_0$ is $H$ by exact unity. Every cutoff larger than $H$ therefore contains an opposite-parity same-row pair, forcing the positive generator of $\{r:(r,0)\in L_t\}$ to be odd and at most $c(K)$. The generators divide their successors by nesting. Only full trapped cutoffs can raise the rate above $H$, exactly as stated in caps.md.

## Exact mirror-double result

For $A$ of $K\#\bar K$, use reduced mirror duality, the tensor rule and $h(K)>1$. Symmetry and positive $j$ span follow, the latter from a positive-length bar. A power with one leftover forces the corresponding Euler Laurent polynomial to be a monomial. Laurent spans add under multiplication, so $V_K$ itself is a monomial, and $V_K(1)=1$, $V_K'(1)=0$ force unity. A trapped face of mass at least two is impossible. A trapped singleton is a vertex and its distinct opposite is trapped as well, also impossible.

Conversely, with unity and no trapped faces, the interior proof above has zero discards. At either extreme the horizontal face has zero signed sum because the extreme height is nonzero. All its faces are accessible internally. The horizontal proof therefore gives perfect matchings for all sufficiently large lengths there. Conditioning on outside positions and values leaves lengths $n-o(n)$ uniformly, so these extreme sequences admit perfect matching too. A subsequence of failing rows with converging scaled heights would contradict one of the two arguments. This proves eventual exactness. The same reasoning applies to symmetric signed-unit data and to signed-zero data with perfect matching, requiring no symmetry in the latter case.

For the critical cap, it suffices to test vertices, since any substitution from a vertex works on every containing face. At a vertex, every zero-$j$ block starts at copies of that vertex. Its displacement has the same weak sign as the whole substitution, by extremality on the horizontal slice. Thus an odd block has absolute displacement at most the original one. This justifies the short search for the critical cap. For a general individual face the minimum need not occur at short length, as the full horizontal support $\{0,3,5\}$ has generator one but no unit gap between letters. For a knot unit a full signed pairing on $K$ lifts to the product by matching the first coordinate and then the second, leaving only the origin. All vertices are noncentral, giving the bound $c(K)$.

For a single prescribed distance three the analogous exact theorem fails on formal data. Use $(0,0)$ together with the row $j=1$ at $i=0,1,4,5$ and its negation. The signed polynomial is one. At each vertex three copies can move by three via unit gaps. Yet at $w=e^{i\pi/3}$ the top row evaluates to $((1+w)(1+w^4))^n\ne0$, precluding perfect matching there. The signed row at zero already requires a leftover. The bounded odd cap theorem avoids this residue obstruction.

These checks concern unmatched counts and existence of matchings. The total torsion multiplicity, including matched bars, remains uncontrolled at the subexponential scale required by target.md.

### Corrected criterion for one prescribed odd distance

For a mirror double with $h(K)>1$, the three-way equivalence for a single odd $d$ holds on replacing (c) by absence of $d$-trapped faces **and**
\[
 P(w,z)=1\qquad (w^d=-1,\ |z|=1).
\]
Indeed, if $Q$ counts the bigraded indices of $K$, then $P(w,z)=|Q(w,z)|^2$ on the torus. Matching all but one in a power gives $|P(w,z)|^n=1$ by cancellation, so $P=1$ there at the specified $w$. The trapped-face argument is unchanged. Conversely reduce $P(x,z)^n$ modulo $x^d+1$. The remainder is one by interpolation at these $d$ roots, so the signed alternating sums along step $d$ in each residue are zero except for one unit at residue zero and height zero. Full accessibility gives $(d,0)\in L$. Apply the interior and untrapped strip proof separately in each occupied residue modulo $d$, using step $d$ throughout. Every central lattice site in that residue is feasible for large $n$ by the same tilting argument. The extreme rows of $A$ evaluate to zero at each specified $w$ by extraction of their nonzero $z$ degrees. Their horizontal powers therefore pair perfectly in all residues for large lengths, giving the same conditioning argument. This proves eventual exactness and implies Jones unity by $w=-1$.
