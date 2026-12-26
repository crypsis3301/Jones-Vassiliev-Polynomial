# Independent review of the six-ended construction

I reviewed [the target](target.md), [the proposed proof](local.md) and the two cited scripts, using the input revision `9886e08473f894aaa4a4941c458e15037a510631` specified in the target. I did not use the other research reports for this check. The question is whether every classical knot of ordinary Jones polynomial one is trivial. A minimal-counterexample descent must produce a smaller nontrivial unit from the hypothetical minimizing knot.

**Verdict.** Both propositions and both extensions to arbitrary knot types work for the stated knot conclusions. The unrestricted numerical determinant assertion needs one qualification. The examples deliberately have surplus crossings, including when the knot type itself minimizes crossing number among nontrivial units. They leave the descent problem and finiteness of prime units unresolved.

**Correction.** In the numerical test for *any* cheaper filling, require a tangle of three arcs **without closed components**, or restrict the conclusion to knot outputs. An extra tiny, split circle beside a crossingless filling still costs zero crossings. Its bracket has a loop factor and vanishes at the determinant specialization. This affects every version of the numerical assertion, including the extensions by tying in a unit. Such a filling always fails the knot requirement. For the knot outputs the exact minimum at each adjacent pair is actually
$$
36b^2-6b+1,\qquad b\in\mathbb Z,\quad b\ge2.
$$
The equality witnesses and an independent derivation appear below.

## 1. Reconstructing the separation argument

Set $n=r+1$, $r\ge2$, and $D=(LW^{-1})\otimes 1$. Use first-circle normalization for closure, so the empty collection of extra loops has scalar one. The specialization at $A=1$ is faithful. A cup has tensor $u=01-10$, and a cap is $-u^{\mathsf T}$. Direct contraction gives the two straightening identities, loop $-2$, and $e_i=P_{(i,i+1)}-I$. Bending takes a pairing to an all-output tensor. In its largest binary word in the order $0>1$, the zeros mark precisely the left endpoints. The stack rule recovers the planar pairing, proving independence. Consequently specializing a nonzero leading vector of planar coefficients gives a nonzero operator. The algebra at this point is exactly the linear span of the permutation operators since adjacent turnbacks generate the planar algebra and $P_s=I+e_s$ for adjacent $s$. Closing one tensor factor gives minus its partial trace, so normalized closure is $(-1)^{n-1}\operatorname{Tr}/2$.

Let $S$ be the span of phase conjugates of the permutation of $H=\sigma_1\cdots\sigma_{n-1}$. Conjugation by any permutation preserves $S$ by the angles $\pi/2$. Differentiation also gives closure under $[P_s,\cdot]$ for any transposition $s$. In particular all $n$-cycles lie in $S$. Induct on the number of cycles to see that two conjugate permutations have equal images modulo $S$. Indeed, once the smaller cycle counts are settled, a permutation $sg$ obtained by joining two cycles differs from its central class average by an element of $S$. Commuting with $P_s$ gives $P_g-P_{sgs}$ in $S$. To reach every conjugate, use the complete multipartite graph whose parts are the initial cycles of $g$. Its edge transpositions generate $S_n$ when there are at least two parts. If the current conjugator is $h$, appending an edge $s$ on the right implements $hsh^{-1}$ across distinct current cycles. This verifies the induction without assuming that $S$ is an ideal.

Now let $B=B_0\otimes I$ be orthogonal to $S$ under trace. Then $F(g)=\operatorname{Tr}(BP_g)$ depends only on cycle type. Summing over the last bit deletes the extra letter from its cycle and contributes a factor two exactly when the letter was a singleton. Assigning this letter to different nonsingleton cycles after insertion into a fixed permutation on $r$ letters allows transfer of one unit between lengths, keeping both lengths positive. Thus $F$ depends only on the cycle count. Comparing a singleton insertion with insertion into another cycle gives $F_{k+1}=2F_k$ for $1\le k<n$. Since $F_1=0$, all pairings vanish. Pairing with $B^*$ in the same permutation span proves $B=0$. This is where the proof uses the unused strand.

A wrong boundary matching of $D$ is detected separately. At $A=1$ switching crossings changes nothing. One can assign successive arcs disjoint height intervals, descending on each away from boundary collars. In that position each projected arc can be deformed independently with the assigned heights fixed. Curls only change the framed sign at one. Thus only the matching and an irrelevant sign matter for the magnitude. A displaced through edge can be closed by prescribing one arrow of the return cycle. A differing top and bottom pair can be closed by prescribing two arrows, either disjoint or a directed path of length two. In both cases an $n$-cycle extending that prescription leaves a further component. Its normalized magnitude is at least two. The only remaining wrong case has a common pair $i,j$ and all other strands straight. The operator is $\pm(P_{(ij)}-I)$. Using $s=(jk)$ with $k$ distinct, the traces for the identity and permutation conjugations are both 2 up to that sign. The commutator trace is $\pm(8-2)$ because the two three-cycle reconnections of a full cycle produce three cycles and one cycle respectively. The angle $\pi/4$ gives magnitude $\sqrt{13}/2$ after normalization. This also handles $r=2$.

For a correct matching orient all through arcs downward from their top endpoints. Switching to the trivial pure tangle shows $J(D)(1)=I$ since switches change writhe by two. If $J(D)-I\ne0$, its first nonzero planar coefficient at $A=1$ gives $B=B_0\otimes I\ne0$. Pairing against any fixed phase return and taking the same coefficient in the normalized closed difference gives $\operatorname{Tr}(BU P_cU^{-1})/2$. The writhe sign of the return cancels the closure sign. Some choice is nonzero by the preceding argument. Conversely $J(D)=I$ gives equality for every braid return under discussion, and the full cycle guarantees one component. Invertibility gives $J(D)=I$ exactly when $J(L)=J(W)$.

## 2. One actual common exterior

I checked the constructive version directly. A finite sequence of adjacent indices can realize a spanning set of the phase probes for the correct matching and a witness for each wrong matching. Concatenate their sequences and use zero angles outside each desired subsequence. This choice depends only on $r$. For $\delta=-A^2-A^{-2}$ the two eigenspaces of a braid generator have eigenvalues $A,-A^{-3}$. Consequently its power $2b_j$ is
$$
A^{2b_j}\bigl(I+(A^{-8b_j}-1)e_j/\delta\bigr)
$$
with the generator index understood. In conjugation the scalar cancels. At one the two projections are symmetric and antisymmetric, so independent unit-circle variables $x_j$ in place of $A^{-8b_j}$ realize the phase probes. This also verifies the limiting version by rounding $4b_j\epsilon$ to the desired angles modulo $2\pi$ as $\epsilon$ tends to zero.

Let $k$ be the sequence length and $N$ bound $|L|+|W|+n-1$ in the reduced return. For a competitor without circles the initial closed diagram has at most $n$ components since each meets the return braid. Resolve $N+2k$ sites, treating each variable position as a single site. Each resolution increases the count by at most one. After multiplying by $\delta^{2k}$, the $A$-degree in absolute value is at most
$$
N+4k+2(n+N+2k-1)<D_*=3N+2n+8k.
$$
Each variable has exponents only $-1,0,1$. Substituting $x_j=A^{-8b3^{j-1}}$ separates the exponent intervals of distinct monomials by more than $8k$ if $8b>2D_*+8k$. Here uniqueness follows by reducing successive balanced ternary digits modulo three. A unit knot has cleared framed bracket of span $8k$, hence exactly one nonzero variable monomial could have occurred. Its coefficient is a signed power of $A$ times $\delta^{2k}$. This contradicts the wrong-matching witness at one. For a correct matching the value at one is nonzero and independent of every phase by trace cyclicity, so the monomial is constant in all variables. Writhe is fixed at $w(L)-w(W)+n-1$ in that case. Therefore the normalized polynomial would be one identically in the independent variables, contradicting the leading coefficient test unless $J(L)=J(W)$. This gives the required simultaneous quantifier and a cost $O_r(|W|+\max |L|+1)$.

For the proposed short sequence $(3,2)$, I reran [loc12check.py](loc12check.py) and also used $16\times16$ bit-permutation matrices directly. With the row and column order of the proposal, rows $1,2,3,6,8$ and columns $1,\ldots,5$ have determinant $5184$. This suffices since the planar dimension on three strands is five. Evaluating the conjugations $M$, $P_sMP_s$, and $(I+iP_s)M(I-iP_s)/2$ with at most one occurrence of the last choice gives the fourteen maxima of $4|\operatorname{Tr}|^2$
$$
100,100,256,400,100,\quad52,64,208,\quad52,64,208,\quad52,64,100.
$$
The nine non-through matchings correspond independently to three top pairs and three bottom pairs. The five other wrong matchings are the nonidentity permutations. Thus every wrong case exceeds the threshold 16 for at least one probe.

Finally, differentiating the oriented skein relation at one gives the switch difference $-8I-4J(D_0)(1)$ on a pure tangle. A mutual smoothing interchanges two endpoints and has value $-P_{(ij)}$ there. A self smoothing adds a circle and has value $-2I$. The differences therefore agree with those of $2\sum k_{ij}(P_{(ij)}-2I)$ and both derivatives vanish on a trivial tangle. The off-diagonal entry from the word with one 1 at position $i$ to the word with one 1 at $j$ recovers $2k_{ij}$. Applying this to $LW^{-1}$ subtracts the signed pair counts of $W$ with identical labels. For a positive $W$ their absolute sum is $|W|$. This proves the cost lower bound even for competitors with self crossings, cups and caps.

## 3. Direct determinant calculation and equality

Removing a two-letter subword and using cyclic closure gives precisely the return $P_{j+2}^{-1}\gamma H\gamma^{-1}P_j$. Since $P_{a+3}=P_a\Delta$, changing $j$ by three conjugates the return by the half twist on the first three strands. Cyclicity transfers this to the competitors and swaps indices 1 and 2. Without circles a one-crossing self intersection is a removable curl. For a crossing between arcs the third arc joins adjacent boundary points, as both of the crossing arcs must lie on the same side of it. The six choices and two signs account for the twelve tests in addition to the five planar pairings.

I reran [loc12det.py](loc12det.py). Its loop test follows one alternating cycle of the matching and the return identity. Four steps before first return means exactly one circle. The dropped turnback terms have a contractible loop with $\delta=0$. I checked the values independently using the following matrix rule, which avoids enumerating planar states.

Use the cup with coefficient matrix $U=\left(\begin{smallmatrix}0&1\\-i&0\end{smallmatrix}\right)$ and cap with coefficient matrix $U^{-1}$. Their two straightening contractions are identities and their loop is zero. In bit order $01,10$, the operator $X=-i e$ has matrix $\left(\begin{smallmatrix}1&-i\\-i&-1\end{smallmatrix}\right)$ and kills $00,11$. Conjugating by the diagonal change of basis $i^{\operatorname{inv}(\text{word})}$, where an inversion is a 1 before a 0, gives
$$
X=\begin{pmatrix}1&1\\-1&-1\end{pmatrix}
$$
in the same order. Right closure of each of the last three bits weights its diagonal entries by $i,-i$, respectively, by contracting $U$ with $U^{-1}$. Keep the first bit fixed to zero. The remaining one-strand tangle is scalar, so this partial closure computes the first-circle normalized bracket even when $\delta=0$. Up to $i^3$ the result is the sum of the diagonal entries weighted by $(-1)^{\text{number of ones}}$ over first-bit-zero words. All dropped generator factors are phases.

There is a smaller determinant implementation of the same computation. In the one-occupied-bit basis indexed in order by the four positions, use a $4\times4$ identity with the following replacement on indices $a,a+1$
$$
R_a(h)_{a:a+1,a:a+1}=
\begin{pmatrix}1-h&-h\\ h&1+h\end{pmatrix}.
$$
The bit operator $I+hX_a$ acts on each weight space as the corresponding exterior power of $R_a(h)$. Indeed the single occupied positions occur in bit order $10,01$ and the two-occupied block is its determinant one. Adjacent positions introduce no additional sign. For a word with matrix product $M$, the signed sum above is consequently
$$
Q(M)=\det\bigl((I-M)_{\{2,3,4\},\{2,3,4\}}\bigr)
$$
by expansion in principal minors. A lone $X_a$ means the difference of *evaluations* with $R_a(1)$ and with that letter deleted.

For reproducibility, the following is the arithmetic I used for each $j=0,1,2$.

1. Read the positive prefix $P_{j+2}$ backwards, replacing each index $a$ by $R_a(-1)$. Append
$$
R_3(2b)R_2(6b)R_1(1)R_2(1)R_3(1)R_2(-6b)R_3(-2b)
$$
and the positive prefix of length $j$. Append each test in the proposal and use the difference rule for lone turnbacks.
2. Compute $Q$ at $b=2,\ldots,6$, fixing the overall sign of each test to give a positive value at two. Each new right multiplication by $R_a(h)$ adds $h(v_{a+1}-v_a)$ to both entries $v_a,v_{a+1}$ of every row.
3. Take successive differences. The full bit calculation is affine in each of the four variable powers, so the degree is at most four even in the smaller determinant implementation.

The componentwise minima of the Newton coefficients from this calculation are $(132,174,72,0,0)$, $(133,174,72,0,0)$, $(132,174,72,0,0)$. Independently multiplying the bit matrices as polynomials gave the ordinary coefficient minima in ascending powers of $b-2$ as $(132,138,36,0,0)$, $(133,138,36,0,0)$, $(132,138,36,0,0)$. Thus the proposed lower bound holds throughout the qualified range.

A knot has odd determinant since $V(-1)\equiv V(1)=1\bmod 2$ for its integer Laurent polynomial. The even bound $36b^2-6b$ therefore improves by one on knots. The following three rows all give Newton coefficients $(133,174,72,0,0)$, in both implementations. The return is listed as the images of top ranks in order, following the braid from top to bottom.

| $j$ | Return permutation | Filling | Top pair | Bottom pair |
|---|---|---|---|---|
| 0 | $1,2,4,3$ | $X_1(I+X_2)$ | $1,2$ | $1,3$ |
| 1 | $1,2,4,3$ | $X_1X_2$ | $1,2$ | $2,3$ |
| 2 | $3,4,1,2$ | $(I+X_1)X_2$ | $1,3$ | $2,3$ |

In every filling the fourth strand runs straight through, and the remaining unpaired endpoints among the first three are joined. Tracing the return with these pairs gives a single circle. For later positions swap the two generator labels once per shift by three. This proves sharpness among knot outputs. It also provides a check on the link cases. In residues 0 and 2, $I+X_2$ and $I+X_1$, respectively, attain the even bound.

## 4. Geometry and the two extensions

Write $Z_n=(\sigma_1\cdots\sigma_{n-1})^n$ for the central full twist. Factoring off the $m$ copies of the first two letters uses centrality at every repetition. In four strands the reduced test has $N=4m+2$, $D_*=12m+30$, $8b=24m+80>2D_*+16$. The expanded word has $12d+12d-3+16b=72m+181$ crossings at $d=m+1$. Cancelling full twists outside the marked block gives exactly the test return. Closing with the original block gives a conjugate of $H$, hence the unknot.

For the projection argument keep the fixed radial ranks when following edges through each contact. A separating circle transverse in two points can split at most one rank. All other ranks on either side of that rank form connected chains by their mutual contacts. If the split rank were extreme, or its two neighbors on the same side, every vertex would be on the same side. Otherwise the contacts on that rank with its two neighbors would have to be two cyclic intervals. Two complete positive rows make them alternate, excluding this. More than two vertices on every rank exclude a loop and a bigon wholly on the same rank. A bigon using two ranks must have the same generator at both ends and no intervening contact on either rank along the same angular interval. Opposite intervals would leave no place for a third occurrence of the generator. Such a bigon allows an immediate cancellation only for opposite signs. In the four-strand word the last positive 1 and 3 have a later positive 2, and the first negative 2 has an earlier negative 3. At the other transition the last negative 1 and 2 have later negative 2 and 3 respectively, and the first positive 3 has an earlier positive 2. These checks cover both transitions.

A marked pair after the two-letter trims passes from rank 1 to 3 or from rank 3 to 1. Following its strand in either extension encounters the opposite crossing type. Close the removed pass to a directed path of angular degree one using ranks 1 through 3 only, switching at 2 then 1 or 1 then 2 in the reserved rows. Removing this whole path deletes one edge per generic angular slice. Connect the survivors in radial order at each contact. The first two survivor circles both separate the endpoints since the removed rank changes between 1 and 3. A proposed generic shortcut can be kept away from the finitely many smoothing disks by making the disks small. It must cross both circles and hence the remaining projection at least twice. This proof works even when higher ranks are open or a shortcut leaves the inserted disk. The first two survivor circles use only the closed first three ranks.

For the extension to a fixed $K$, take an $s$-braid $\beta$ with closure $K$, using the standard braid representation theorem as in the proposal. After cancelling the full twists, strands $5,\ldots,s+3$ occur only in the shifted $\beta$. Closing these first leaves a one-strand tangle because its closure is a knot. Thus the operation ties $K$ on just one arc, for every competitor. Component count is unchanged. A knot output has Jones polynomial $V_K$ times the previous one, even if the orientation of the tied knot reverses. Cancellation holds since $V_K(1)=1$. For link determinants the one-strand bracket still multiplies the result and has modulus one at the determinant point for a unit. To check the word lengths, $|\beta|+3$ bounds the number of positive letters absorbed by negative full twists, leaving two spare twists at $d\ge5+|\beta|$. A cyclic rotation starts a positive full twist at any chosen generator because it is central. The inverse can therefore absorb that generator. Writhe of the resulting all-negative word gives length $n(n-1)d-3-w(\beta)$. The total $2n(n-1)d-3-w(\beta)+16b$ is linear for fixed $K$. At both sign changes the incoming ascending row separates each first index $j\ge2$ from its opposite by $j-1$, while a 2 follows the last 1 on the outgoing side.

For the crossing insertion, $d=m+3\ge6$ leaves at least one spare negative full twist in each bracketed word. The cyclic rotation beginning with 4 followed by commuting it past 1 and 2 produces the final order $1,2,4,3$. This gives distinct bottom neighbors on ranks 4 and 5. The initial $3,4$ of $C_5$ gives distinct top neighbors there. All four are distinct, preventing a new bigon across the join. The sign-transition check still works since the final 1 precedes a 2. The shorter rank argument above proves the required distance. Centrality gives $(LW^{-1})\gamma H\gamma^{-1}\sigma_4^\varepsilon$ with $L=W$ in the unchanged case. Partial closure on the first three ranks cuts the old test on rank 4 and leaves rank 5 free. The unchanged cut is boundary parallel by intersecting an unknot spanning disk with the cutting sphere and deleting innermost circles. Changed outputs have precisely the connected-sum behavior claimed. Replacing a crossing adds
$$
40(m+3)+16(3m+10)-3-\varepsilon-1
=88m+276-\varepsilon\le88m+277.
$$

For primeness of the join, a connected spherical four-regular projection with no two-point splitting has at least four edges leaving every nonempty proper vertex set. Indeed all cuts have even size, and in a two-edge cut each side is connected by evenness. A boundary component of a regular neighborhood then separates the sides through those two edges. The temporary crossing completes the inserted projection to one with this property by the rank argument. A partition splitting the remaining vertices of both original projections incurs at least two internal edges on each side of the join. In each projection the part incident to at most two dangling ends originally had at least four edges leaving it. If only one projection splits, contracting the unsplit one restores the original cut estimate. If neither splits all four joining edges cross. This establishes primeness under the input hypothesis.

A minimum diagram of a globally crossing-minimal nontrivial unit necessarily has prime projection. A splitting with crossings on both sides gives two factors whose Jones polynomials are Laurent units. Each is one by the value and vanishing derivative at one. At least one is nontrivial and has a cheaper diagram, a contradiction. This observation does not require knot primeness or crossing-number additivity. The conditional connected-power sequence uses only uniqueness of prime decomposition and finiteness of knot types of bounded crossing number.

## 5. Remaining inference

The protected region excludes cheaper changes supported **inside** it, including changes using several overlapping cuts whose final cost there is lower. None of the constructions shows that a minimum diagram has this region or that every available cut would have this obstruction. In the crossing insertion the diagram explicitly returns to the chosen input by removing the surplus. Even the conditional sequence with relative excess going to zero has positive additive excess. A descent still needs a move or argument on a genuinely minimal diagram giving unity, nontriviality and strict decrease for one output. This review supplies no strict global exclusion or conclusion about finiteness.
