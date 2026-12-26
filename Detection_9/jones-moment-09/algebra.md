# Closing the five-strand construction with arbitrary braids

I used the [target](target.md), the [Note 08 pattern](../jones-moment-08/companions.tex) and its [internal-power calculation](../jones-moment-08/block_power.py) at baseline `9886e08`. This is a candidate obstruction for that construction. The global question remains whether an ordinary Jones unit in the three-sphere can be nontrivial, and whether there can be infinitely many prime exceptions.

## Family and conclusion

Use the words \(u,T\) from Note 08. The block \(D_n\) has three inputs and three outputs. Insert a cup at positions 4 and 5, run \(uT^nu^{-1}\) downwards, cap positions 1 and 2, and keep outputs 3 through 5. In the solid torus stack \(r\ge1\) blocks with arbitrary nonzero integer powers \(n_i\), allowing an **arbitrary three-braid** in each of the \(r\) gaps, including the closing gap.

**Claim.** Whenever this makes a knot, its wrapping is three and it has no local knot. Its annular bracket has only the core term. For \(1\le r\le3\) its ordinary Jones polynomial on the unknotted torus is never one. This includes opposite and unequal powers and arbitrarily long closing braids. At any length a necessary condition for unity is
\[
 70\mid \sum_i \epsilon_i n_i/\gcd_j |n_j|,
 \qquad \epsilon_i\in\{1,2\}
\]
with signs of the \(n_i\) retained and the choice of \(\epsilon_i\) determined below by the individual braids. Thus even 34 equal powers with unrelated braids cannot succeed. A zero power is excluded since a bare cup and cap at separate ends already allow a one-point cut between the extrema.

The certificate runs with `python3 -B jones-moment-09/algebra_three.py` from the workspace root. It uses exact arithmetic and [Note 08's matching operations](../jones-moment-08/fresh.py). The [cross-check](algebra_cross.py) applies literal positive and negative internal powers on sample words, then compares the Laurent coefficients through second order at the four roots used below. The finite test truncates the number of blocks only and has no crossing bound or parameter cutoff.

## The two transfers

Use \(q=-A^{-4}\). Strip the scalar \(A^s\) from a crossing of sign \(s\), so the remaining operator is \(I+A^{-2s}e_i\). In the three-through quotient of five sites the original block braid sends the state with one last cup to \(A^{-4}\) times itself. Thus every integer power gives zero three-through transfer after the first-pair cap. Composition cannot increase through degree. On the one-through space of three sites use states with one cup at positions 1 or 2, in that order, acting on columns. Divide entry \((i,j)\) by \(A^{2(i-j)}\), a diagonal conjugation. The generators become
\[
 U=\begin{pmatrix}q&1\\0&1\end{pmatrix},\qquad
 L=\begin{pmatrix}1&0\\-q&q\end{pmatrix}.
\]
The trace on this space gives the coefficient of the annular core when the three-through term vanishes, by checking \(e_1,e_2,e_1e_2,e_2e_1\). In particular a product with cyclic trace \(\operatorname{tr}(M_{n_1}S_1\cdots M_{n_r}S_r)\) uses the stripped transfers \(M_n\) of the blocks and the braid matrices \(S_i\) just before each block. Products act right to left.

For the five-site space with one free end the stripped \(T\) satisfies \((T-q^2)(T-q^4)=0\), by checking its five basis states. Hence
\[
 M_n=q^{2n}\{R+(q^{2n}-1)D\},\qquad
 R=M_0=\begin{pmatrix}0&0\\q-1&1\end{pmatrix},\qquad
 D=\frac{q^{-2}M_1-R}{q^2-1}.
\]
This holds at all integer powers by interpolation of the two distinct nonzero eigenvalues over the rational function field. The [first calculation](algebra_test.py) computes \(M_1\) exactly and gives
\[
 M_1(1)=\begin{pmatrix}0&0\\98&-293\end{pmatrix},
 \qquad M'_1(1)=\begin{pmatrix}117600&-329280\\80984&-226729\end{pmatrix}.
\]

**Genuine wrapping.** On doubling, take the six-through quotient of ten sites at \(A=2\), using unstripped crossings. The initial state has nested pairs \((7,10),(8,9)\). Let \(v\) be its image under doubled \(u\), \(H\) the doubled \(T\) action and \(f\) the functional applying doubled \(u^{-1}\), then caps \((2,3),(1,4)\) in the original numbering. The same calculation checks
\[
 \prod_{a\in E}(H-2^a I)v=0,\qquad
 E=\{0,16,-8,-40\}.
\]
Applying \(f\) to the four Lagrange projections of \(v\) gives coefficients \(c_a\) with \(c_0=0\) and
\[
 10^{-30}(c_{16},c_{-8},c_{-40})\in(-19,-18)\times(19,20)\times(-2,-1).
\]
Consequently \(fH^nv=\sum_a c_a2^{an}<0\) for every nonzero integer \(n\). The first negative term dominates for positive powers and the last for negative powers. The six-through coefficient multiplies under composition and is nonzero for any doubled braid. Its nonvanishing on annular closure proves wrapping three as in Note 08.

Use all three-point meridian disks cutting between blocks. A local knot sphere minimizing total intersection circles misses them by the surgery proof of Note 08, Lemma on local knots. In that proof choose an innermost disk on the sphere over the union of all the cuts. Its interior misses every cut, and surgery uses a disk in just one cut, hence creates no intersections with any other cut. Once the sphere is disjoint, the ball lies between consecutive cuts, as each cut reaches the torus boundary. Each individual arc there has at most one extremum, including the extra braid. Thus no local knot occurs.

## The determinant and first derivative

Write \(e=(0,1)^t\) and \(h_i=98n_i\). The interpolation gives
\(M_{n_i}(1)=e(h_i,1-3h_i)\).
Thus the trace at \(q=1\) is the product of the integers
\((h_i,1-3h_i)S_i(1)e\). Unity requires all of them to be \(\pm1\). Since \((h_i,1-3h_i)U(1)^3L(1)^{h_i}=(0,1)\), the remaining unimodular matrix up to sign has bottom right entry 1, hence is \(U(1)^{j_i}L(1)^{k_i}\) for integers \(j_i,k_i\).

This lifts to the braid group modulo the central full twist. In the braid presentation put \(a=ULU\), \(b=UL\), so \(a^2=b^3\) is the full twist and the quotient is generated by \(a,b\) of orders dividing two and three. At \(q=1\) these act projectively as \(-1/x\) and \(1/(1-x)\). There are no further relations. A cyclically reduced word using both generators can be cyclically permuted to begin with \(b^{\pm1}\) and end with \(a\). The latter maps the positive half-line to the negative one, and \(b,b^{-1}\) map the negative half-line into \((0,1)\) and \((1,\infty)\), respectively. Thus the word sends the positive half-line into a proper subset. Powers of a single generator are immediate. Since \((UL)^3=-q^3 I\), the central powers change the trace only by signed monomials and preserve connectivity. We can use
\[
 S_i=U^3 L^{98n_i} U^{j_i}L^{k_i}
\]
throughout. Each determinant factor now has sign plus.

For unity the trace in this representative must equal \(q^{\sum_i \ell_i}\), with
\[
 \ell_i=3+j_i+k_i+\alpha_i n_i,\qquad
 \alpha_i=\begin{cases}100& j_i\text{ even},\\-44&j_i\text{ odd}.\end{cases}
\]
Here are the framing details. After removing the central twists a monomial trace still gives unity by the value and derivative of a knot Jones polynomial at one. The exponent of the stripped crossing factors is \(106n_i+3+j_i+k_i\). Follow the through strand of each block at label 3 downwards. Each preceding braid returns one free strand and one oppositely oriented pair. In physical order the letters are \(L^{k_i}, U^{j_i}, L^{98n_i}, U^3\). The first, second and fourth groups cross opposite orientations, since immediately after the first group the ordered signs are \((+,-,+)\). The third group crosses opposite signs for even \(j_i\), equal signs for odd \(j_i\). At the block input the sign of label 2 is positive for even \(j_i\), negative otherwise. Its conjugating word cancels in writhe and \(T^{n_i}\) crosses label 2 twice per turn with the other four, giving writhe zero or \(-4n_i\) respectively. These signs are consistent around the cycle since each braid sends the previous free input to position 1 or 2 and the other two to the remaining positions. Subtracting three times the total oriented writhe from the stripped exponent and dividing by four gives the stated \(\ell_i\). Evaluation at \(q=1\) fixes the sign.

For the any-length restriction set \(Q_n=M_nU^3L^{98n}\). At one it is \(ee^t\). Its derivative there is
\[
 Q_n'(1)=\begin{pmatrix}
 117600n-2304960n^2&23520n\\
 1+80640n-1622880n^2&3+16612n
 \end{pmatrix},
\]
using the value and derivative of \((q^{2n}-1)/(q^2-1)\), namely \(n,n(n-1)\). For \(r\ge2\) write \(a_i,b_i,c_i,d_i\) for these entries in order. Differentiating the cyclic trace gives
\[
 \sum_i(-a_i k_{i-1}j_i-b_i k_{i-1}+c_i j_i+d_i+k_i),
\]
with indices cyclic in the matrix product. For \(r=1\) add \(a_1\). Indeed the matrix after \(Q_{n_i}\) is \(U^{j_i}L^{k_i}\), with last column \((j_i,1)^t\), last row \((-k_i,1)\) at one, and bottom right entry \(q^{k_i}\). Equating to \(\sum_i\ell_i\) and reducing modulo \(3360\gcd_i|n_i|\) leaves only \(\sum_i (16612-\alpha_i)n_i\). The two coefficients reduce modulo 3360 to \(-288,-144\). Dividing out the common divisor gives the asserted divisibility by 70 with \(\epsilon_i=2,1\), respectively.

## The first three lengths

Normalize each matrix individually as
\[
 W_n(j,k)=q^{-3-j-k}q^{(2-\alpha)n}
 \{R+(q^{2n}-1)D\}U^3 L^{98n}U^jL^k.
\]
Unity requires \(\operatorname{tr}\prod_i W_{n_i}(j_i,k_i)=1\). Test at primitive eighth roots of unity. All denominators below are invertible there. The parameters reduce to \(n\bmod4\) and \(j,k\bmod8\) since \(2-\alpha\) and 98 are even. At the prime \(800057\) put \(b=128548\), so \(b^4=-1\). Testing at \(b,b^3\) in this field leaves **only all powers divisible by four** at lengths 1, 2 and 3. The [enumeration](algebra_three.py) takes a largest power residue first by cyclicity, testing both orders of the remaining residues. When all powers have residue zero, the product has trace one directly.

Now set \(q=\zeta\exp(x)\) over the cyclotomic field at a primitive eighth root \(\zeta\). For powers divisible by four we have
\[
 W_n=P_k(q)+nx A_{j,k}(q)+n^2x^2 C_{j,k}(q)+O(x^3).
\]
Here \(P_k=e v_k\), with \(v_k=( (q-1+q/(q-1))q^{-k}-q/(q-1),1 )\). To compute \(A,C\) take coefficients of \(y,y^2\) in
\[
 q^{-3-j-k}\exp((2-\alpha)y)
  [R+(\exp(2y)-1)D] U^3 [I+(\exp(98y)-1)E]U^j L^k,
 \qquad E=\begin{pmatrix}0&0\\-q/(q-1)&1\end{pmatrix}.
\]
This follows by the geometric series formula for the powers of \(L\). All dependence on \(j,k\) in these matrices is via \(q^{-j},q^{-k}\) and the parity of \(j\).

Since \(P_k P_l=P_l\) and \(A_{j,k}e\) is independent of \(k\), for \(r=2,3\) the first-order equation is
\[
 \sum_i n_i F_{j_i,k_{i-1}}(\zeta)=0,\qquad F_{j,k}=v_k A_{j,0}e.
\]
Every three distinct members of the 64 values indexed by residue pairs are linearly independent over the rationals. The check is given below. With at most three nonzero coefficients, grouping equal pairs therefore forces a single pair of residues \((j,k)\) and \(\sum_i n_i=0\). In particular **all** \(j_i\) agree modulo eight and all \(k_i\) agree modulo eight.

Write \(J,K\) for the two contributions to \(q\,dF/dq\) from differentiating just \(q^{-j}\) and \(q^{-k}\), respectively, with the integer factors \(j,k\) removed. In other words they are \(-s\partial_s F,-t\partial_t F\) at \(s=q^{-j},t=q^{-k}\) with parity fixed. After \(\sum n_i=0\), the term from differentiating explicit \(q\)'s cancels. With \(P,A,C\) at the common residues, define
\[
 G_2=2\operatorname{tr}(CP)-\operatorname{tr}(A^2),\qquad
 G_3=2\operatorname{tr}(CP)-\operatorname{tr}(A^2P).
\]
The quadratic coefficient must give
\[
 0=2J\sum_i n_i j_i+2K\sum_i n_i k_{i-1}+G_r\sum_i n_i^2 .
\]
Indeed the terms with two \(A\)'s give the common cyclic trace times \(\sum_{i<l}n_i n_l=-\sum_i n_i^2/2\). For each pair and each length the three values \(J,K,G_r\) are rationally independent. This contradicts the positive sum of squares.

**Rank certificates.** The [matrix computation](algebra_two.py) evaluates the formulas at \(b,b^3,b^5,b^7\), producing four-entry columns over the prime field. It checks a nonzero three-row minor for every one of the \(\binom{64}3=41664\) first-order triples and all 128 second-order triples. These checks imply the required rational independence. A rational dependence at \(\zeta\) could be cleared to primitive integral coefficients, hence would yield a nonzero dependence modulo the prime after substituting each root of \(X^4+1\). This is why it suffices to test the ranks in one prime field even for unbounded integral powers.

## Scope

The calculation rules out a fixed family of possible unit patterns. It supplies no exclusion of general unit knots and no construction of new primes at Jones value one. It does show that freeing all three return strands and allowing up to three genuine blocks cannot remove the multiplier from Note 08. At length four the grouped first-order relation could allow two distinct cancelling pairs, while the quadratic trace can depend on their cyclic order. Neither the rank check nor the divisibility argument settles that case.
