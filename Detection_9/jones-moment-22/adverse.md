# Equal-budget comparison and two obstructions

I worked from the [target](target.md), [III](../jones-moment-21/fixed-fields.tex), [Note 12](../jones-moment-12/descent.tex) and the stated frozen revision 9886e084. The arguments below are self-checked candidates. Neither gives a counterexample on knot types. I have no proof of the equal-budget limit, detection, or finiteness.

## What compression would suffice

Take $\mathfrak m=(2,t^3+t^2+1)$ and $B_N(h)$ as in III for the empty list. For every fixed $h$, III gives
\[
 B_{N-28}(h)=O(h^2 P_N/\sqrt{\log\log N}).
\]
Thus one may ignore $o(P_N)$ inputs, then relate the remaining prime units at cost at most $N$ to any prime determinant-one types counted by $B_{N-28}(h)$ with a ratio of maximum backward to minimum forward degree $o(\sqrt{\log\log N}/h^2)$. This suffices by counting incidences. The relation need only cover units in the last 28 levels. Lacking a geometric requirement on the relation, even bare existence of bounded multiplicity on all except $o(P_N)$ would already imply the desired conclusion. The converse is vacuous if one can discard all the units.

## An obstruction with a bounded additive drawing excess

**Claim.** Every determinant-one knot $K$ has a drawing with at most $c(K)+204$ crossings containing a specified rational block of 100 crossings. No four-ended tangle replacing this block with at most 72 crossings gives a determinant-one knot, even allowing arbitrary pairing. This includes any simultaneous changes inside the block with that total remaining cost.

Take any ordinary planar site displaying the matching $I$, e.g. two short strands incident to one face. For the unknot two such strands can be displayed in a crossingless drawing. The two-string exterior has a primitive longitude $\lambda$ in the boundary slope lattice. In fact the double cover of the whole knot is an integral homology sphere and Mayer–Vietoris gives infinite cyclic homology on the exterior side with boundary onto and $\Delta(\lambda,I)=1$, as in Note 12, §2. Choose signs once, writing $\lambda=dI+e$ with $e$ the other planar axis.

Use $F_0=0,F_1=1$ and set
\[
 \alpha=(F_{101},F_{100}),\qquad \beta=(F_{100},F_{99}).
\]
There is a marking $h$ sending $I$ to $\alpha$ and $e$ to $\pm\beta$, costing 100 crossings. Indeed the matrix with columns $\alpha,\beta$ is the hundredth power of the Fibonacci matrix with rows $(1,1),(1,0)$, hence the fiftieth power of the product of upper and lower positive unit shears in that order. A quarter-turn of the original chart and signs of slope representatives are free. Precompose with a shear fixing $I$ and adding $\pm4I$ to $e$. Choose the sign so that, up to overall sign, the new longitude is
\[
 \lambda'=a\alpha+\beta,\qquad a\ge2\quad\text{or}\quad a\le-3 .
\]
The two options for $a$ differ by eight. Denote the adjusted map by $g$. Use $g(I)$ inside the site and undo the marking by the inverse collar outside. The inside can use just the 100 crossings of $h(I)$ since the extra shear fixes the rational tangle. The exterior longitude in this inside chart is $g(\lambda)$ by transport of the gluing. The combined cost is at most $100+104=204$. The resulting drawing is of the original knot.

If a replacement gives determinant one, the same Mayer–Vietoris argument gives a primitive kernel vector $v$ on the replacement side with $\Delta(v,\lambda')=1$. Consequently
\[
 v=\pm(\alpha+j\lambda'),\qquad j\in\mathbb Z,\qquad
 \|v\|_1\ge\|\alpha\|_1=F_{102}.
\]
For $a\ge2$, the coordinates of $\lambda'$ are at least twice those of $\alpha$. For $a\le-3$ the coordinates of $-\lambda'$ have this property. This proves the norm bound including opposite signs of $j$.

Closing the replacement alone by either sign of a single crossing gives determinants $|v_1\pm v_2|$ by the filling formula, so one realizes $\|v\|_1$. A diagram with at most 73 crossings has determinant at most $\binom{73}{36}$ by the signed Tait tree sum in Note 12, §28. All spanning trees use the same number of edges, and a disconnected projection would have zero determinant. But
\[
 \binom{73}{36}=873065282167813104916
 < 927372692193078999176=F_{102}.
\]
This proves the claim. The check uses only the Fibonacci recurrence and the integer binomial coefficient.

A qualification matters. The construction protects one chosen region of a nonminimum drawing. It does not exclude changing a different region, tightening the resulting diagram globally, or using minimum drawings from the outset. The barrier does apply on the specified region even if the original knot is a hypothetical prime Jones unit.

## An abstract model with strong regularity of the counts

The following numerical obstruction retains the insertion inequalities, including large simultaneous systems, all prescribed lists, and actual Laurent polynomial labels. It also permits a common exponential growth rate, supermultiplicativity and convergence at that rate. The objects are words. Their costs and site systems are artificial. In particular no word is asserted to represent a prime knot with that minimum crossing number.

**Labels.** Choose a countable set of colors $i$ of integral costs $C_i\ge14$, with
\[
 \varepsilon=\sum_i 2^{-C_i}<1/100.
\]
For each marker needed by I–III include a color with label $L_i$ the ordinary Jones polynomial of its closure by the crossingless complementary cap $e$. The kernel and pairing give a knot of determinant one. The correction preserves the old tests because $I$ closed by $e$ is an unknot, and the vanishing of both coefficients forces the specified extra zero. Thus $L_i(-1)=1$, $L_i\ne1$. Using marker polynomials makes every relation between the actual evaluations of these polynomials automatic. In particular products cannot be one if they contain any marker, by its extra zero.

Here one can index the choices by the common even period $D$ and the desired maximal ideal, since the correction works for every list admitting that period. Include both mirror choices if desired. Keep the explicit costs 14 and 17 of III for the empty list (the latter also suffices for 18 in I and II), and $22D+9$ for the linear construction of I. For the general III construction increase the costs, if necessary, to at least $30+D+Q$ for residue field size $Q$. There are at most $Q$ maximal ideals of size $Q$, by counting monic irreducibles of the corresponding degree. This enlargement retains III's $\exp(O_D((\log Q)^\alpha))$ bound, with $\alpha\ge1$ as in III. Other existential fixed constants, including the two colors in II's exponential growth proof, may be increased to $40+j$ or above in an enumeration $j\ge1$. These choices give the displayed bound on $\varepsilon$ even with mirror copies. Only the numerical costs asserted by the comparison theorems are intended here, with a choice of their unspecified constants.

**Objects.** Fix any $0<u<v<1$. For each sufficiently large dyadic $r$ introduce
\[
 b_r=\lfloor8^r e^{-r^v}\rfloor
\]
different bare atoms of cost $r$, polynomial one. Also include one padding atom of cost one, polynomial one. An atom of initial cost $r$ can be decorated up to cost $m=r+\sum_i C_i k_i$ by placing the colors in ordered strings in $q(m)=\lceil m^u\rceil$ ordered slots, where $k_i$ counts occurrences. Empty strings are allowed. Its label is the product of the color labels. Allow all such arrays, including ones not obtained by previous insertions. Take nonempty finite words of decorated or undecorated atoms, forbidding trailing bare padding. Word cost is additive and the label multiplicative. Define $P_N(S), U_N, B_N$ by the actual tests of these labels, with the meanings of I–III.

Exact counts for $U$ and $P(S)$ at prescribed costs are supermultiplicative by concatenation, with the cut recoverable from its specified cost. So are the cumulative counts $P_N(S)$ and $U_N$. Pad each of two words to the indicated budgets by bare padding, concatenate, then strip trailing bare padding. The inverse pads back to the sum of the budgets and cuts at the first budget. All words and their labels remain valid. For every $S$, $P_N(S)\ge U_N$, and
\[
 \liminf_{N\to\infty}U_N^{1/N}\ge8
\]
by repeating words made from one fixed large dyadic size $r$ and then letting $r\to\infty$. Thus also every failing population $B_N$ for $h\ge1$ has at least this lower growth.

**Insertions.** A word of cost $n$ has $s=\sum q(m)\ge n^u$ distinct slots. Set $d_k=\binom{s}{k}$. Append any specified color at the chosen slots. For repeated sites append repeatedly. Pad each affected atom's array at its right by empty slots to the new prescribed length. The resulting label is the old one times $L_i^k$, so all old tests served by the marker are retained. If the input label lies outside $\mathfrak m^h$, fewer than $h$ of its occurrences could have been of this color. In the output choose the $k$ new occurrences in at most $\binom{k+h-1}{k}$ ways. Deleting them determines the former costs, hence the previous array lengths and all chosen slots with repetitions. Invalid deletions can be ignored. This proves III's inequality and II's rational version, using the same argument for valuations. For $h=1$ the recovery is injective across all $k$ together and repeated sites are allowed, exactly the multiset inequality of I. The same proof allows words of two colors subject to the same zero at a chosen slot. No geometric estimate for bounded $D_2$ is needed in this model. The count with $D_2\le M$ is at most exponential in $O(M^{1/u})$, by the cost bound below. The slots eventually dominate the genus site requirement of I even if the assigned genus grows linearly in $n$.

**Convergence and spikes.** Choose $2^{v-1}<c<1$, $\eta=\log 2$. The sum over single decorated atoms of
\[
 8^{-m}\exp(c r^v+\eta(m-r))
\]
is less than $1/2$ when the starting dyadic size is sufficiently large. To check this, set $j=m-r$. For fixed $r,j$ and a fixed bare atom the number of arrays is at most
\[
 2^j(1-\varepsilon)^{-q(r+j)}
\]
by summing weights $2^{-C_i}$ over all slot strings. Thus the $j$-sum after factoring out $8^{-r}e^{c r^v}$ is bounded by
\[
 \sum_{j\ge0}2^{-j}(1-\varepsilon)^{-\lceil(r+j)^u\rceil}
 \le O(1)\exp(O(r^u))
\]
by subadditivity of $x^u$. The large dyadic tail is summable by $u<v$ and the factor $e^{-(1-c)r^v}$. For $r=1$ use the exact empty count and $j\ge14$ otherwise. Its contribution is at most
\[
 \frac e8\left(1+\sum_{j\ge14}2^{-j}(1-\varepsilon)^{-1-j}\right)<0.35.
\]
Consequently even summing over all nonempty words before the trailing restriction gives total product weight less than one by the geometric series. In particular $\sum_K8^{-c(K)}<1$ with $c(K)$ here the assigned cost, and all the growth limits above equal eight.

Take $N$ dyadic. Every word counted through $N$ except a single bare atom of size $N$ has all base sizes $r_i\le N/2$. For total base size $R=\sum r_i$ and cost $n\le N$, its product weight is at least
\[
 8^{-N}\exp\big(c (N/2)^{v-1}R+\eta(N-R)\big)
 \ge 8^{-N}\exp(c\,2^{1-v}N^v)
\]
for large $N$, since $\log8\ge\eta$ and $\eta\ge c(N/2)^{v-1}$. The total count of these other words is $o(b_N)$ by $c\,2^{1-v}>1$. Hence $U_N/P_N(S)\to1$ on dyadic budgets simultaneously for all lists. In particular the cheaper population in the proposed compression has insufficient cardinality there.

**Extension to recoverable ordered products.** After seeing [the stack proposal](stack.md), I checked that the regular model can also imitate the new product map on types, even if one demands injective recovery of the whole word. Start the dyadic alphabet late enough that the ordinary single-atom weighted sum is below $0.36$. Add a second kind of atom recursively. For each color $i$ and each ordered list of $\ell\ge3$ valid nonempty words, introduce a stack with these words as its children. Attach a local cost $C_i$ and local label $L_i$ to the stack itself, adding the child costs and multiplying the child labels. The stack may also carry its own slot decorations like an ordinary atom, using $q(C_i+j)$ slots when the local additional cost is $j$. Children can be decorated independently, and words may mix both kinds of atom. Apply the trailing padding rule separately in every word. Truncate at finite tree depth and then take the union.

In particular the one-atom word consisting of an undecorated stack encodes the whole input list at one marker cost regardless of length, preserves every common old test served by that color, and has the required extra zero. Stack inputs and outputs use the same population. This imitates the product map with one chosen turn per type. It does not attempt a geometric description of the homotopy classes of the distinct insertion sites. The slot count on each word is still at least $n^u$ by summing over all nodes, using the local costs. The earlier insertion and recovery proof works verbatim on this whole collection, with mandatory stack markers distinguished from optional slot strings.

Charge the factor $8^{-m}\exp(c r^v+\eta(m-r))$ on ordinary atoms as before, multiplying over the tree, but charge $8^{-m}\exp(\eta m)$ on a stack of local cost $m=C_i+j$. The sum over all locally decorated stack heads, ignoring children for now, is bounded by
\[
 \sum_i 4^{-C_i}\sum_{j\ge0}2^{-j}(1-\varepsilon)^{-(C_i+j)}
 \le 3\sum_i [4(1-\varepsilon)]^{-C_i}<0.01.
\]
The last inequality uses $C_i\ge14$ and $\sum_i2^{-C_i}<0.01$. If the previous depth gives total word weight at most $2/3$, the new single-atom sum is bounded by
\[
 0.36+0.01\sum_{\ell\ge3}(2/3)^\ell <0.4.
\]
All nonempty words then have total weight at most $2/3$ by the geometric series, including the base depth. Pass to the limit by monotonicity. In the spike calculation take $R$ to be the sum of ordinary base sizes throughout the tree. All stack costs are charged the full factor $e^\eta$ per unit of cost in excess of $R$, so the proof goes through unchanged. Thus the common exponential rate, convergence at the critical radius, exact and cumulative supermultiplicativity for $U$ and $P(S)$, insertion maps and ordered product maps on types can coexist with the spikes.

**A variant with linearly many slots.** If one drops the common growth limit and supermultiplicativity, use only single dyadic atoms with $8^r$ choices, no padding and $q(m)=3m$. All insertion assertions continue to hold with $d_k=\binom{3m}{k}$. At dyadic $N$, old atoms through $N$ contribute at most
\[
 O(N^2)\,8^{N/2}2^N(1-\varepsilon)^{-3N}=o(8^N),
\]
again by the string weight bound. There are uniform exponential upper and lower bounds, and the same equal-budget spikes.

These two variants distinguish strengthening the geometry to many sites from proving regularity of growth. Neither step in isolation settles the comparison. The remaining problem is an estimate excluding concentration of actual prime units at the top of a crossing budget. No result here changes the historical comparison restrictions.
