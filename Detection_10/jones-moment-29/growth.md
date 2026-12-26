# Which modular restrictions lower the exponential growth rate?

Take the [snapshot](target.md) and write $A_m(N)$ for the number of oriented nontrivial classical knot types with minimum crossing number at most $N$ and $V_K\equiv1\bmod m$ coefficientwise. Allow $m=1$ as a vacuous filter. Fix any of four populations, allowing all knots or requiring primeness, and independently imposing determinant one or leaving determinant free. We suppress this choice in the notation for the rate. Write $P_m$ when specifying the prime count.

**Theorem.** Suppose $m$ has no prime factors outside $2,3,5$.

1. The limit $\lambda_m=\lim_N A_m(N)^{1/N}$ exists, is finite and is greater than one. It depends on $m$ only through its set of prime divisors. With support fixed the same limit holds for a varying $m=m(N)=o(N)$.
2. For any prime $p\nmid m$, including primes above five, one can fix a monic irreducible $g$ over $\mathbb F_p$ with $g(0)g(1)\ne0$ and $\tau,b>0$ such that
$$
 \#\{K\text{ counted by } A_m(N):g^{\lceil\tau N\rceil}\nmid V_K\bmod p\}
 \ \le\ e^{-bN} A_m(N)
$$
for all sufficiently large $N$. The conclusion holds uniformly for $m(N)=o(N)$ of that same support with an eventual threshold depending on the sequence. Hence the limsup growth rate after adding the congruence at $p$ is strictly smaller. No existence assertion for $p$-trivial knots at primes above five is needed.

In particular for comparable fixed moduli in this semigroup, the rates are equal precisely when the supports are equal. There is a chain of strict drops at $1,2,6,30$ and the rate within $30$ still strictly exceeds the upper rate for exact Jones units by testing, for example, characteristic seven. This says nothing about the order of incomparable supports. The absolute number of possible prime exceptions and the detection question remain open.

**Dependencies.** We use the [transfers](transfers.md) and [marker](markers.md) with their stated hypotheses. The combinatorial and topological inputs below are [Paper IV, Section 2](../../Detection_9/jones-moment-22/ordered-products.tex), [Paper V, Theorem 4](../../Detection_9/jones-moment-23/exponential-gap.tex), [Paper VII, Propositions 7 and 10 and Sections 3–8](../../Detection_9/jones-moment-25/all-knots.tex), and the presentation of their joint use in [Paper VIII, Sections 5–7](../../Detection_9/jones-moment-26/integral-factors.tex). The changes of population and of marker are justified below. In particular we do not assume those papers' growth or gap conclusions for the present infinite collections of coefficient tests.

## Uniform end markers

Fix a squarefree support product $r$ and an auxiliary characteristic $p\nmid r$. For all $m$ with radical $r$ we can use markers of cost $O(1+\log m)$ for this same characteristic and the same $g$. Indeed choose an $\alpha$ as in the marker construction so that $u$, the ordinary factor $p_2$ of IX, and all individual $\lambda_i,\mu_i$ for primes in the support are nonzero. This is possible by the exact contents. Choose $u\ne-1$. Take two ordinary blocks of label 2, or three if necessary. The common factor $B$ at $\alpha$ cannot vanish for both choices since their two residual terms have different successive ratios, $-u$ and 1 after stripping $p_2$. Each modular block has bounded cost. The tangles giving the prescribed nonzero slot factors range over a fixed finite list in this field. Thus the cost bound holds. For fixed $m$ it is also enough to choose $\alpha$ after the cycle.

Paper IV supplies a nonperipheral site in a minimum diagram of any nontrivial prime. Its ordered row construction works for any list of at least three such letters, using the new end marker instead of the old one. It outputs a prime with a canonical end seam, preserving the product polynomial modulo the chosen modulus and the product of determinants. Reading the seam restores the sum and its connecting arc, recovering the word up to direction, by IV. At fixed marker the number of readings is $O(c(J)+1)$ by [the marker argument](markers.md). A row made from large parts of prepared diagrams can have residual summands attached, as in VII Proposition 7. On specifying their multiset, recover the marked prime row by prime cancellation. The estimate can use the crossing number of the whole output since the prime row's Jones span modulo $p$ is at most the span of the product. The estimate using the fixed tree size has the same additive constant.

For varying $m$ add one extra letter of cost $O(1+\log m)$ in a fixed position. Use the annulus construction at the end of [the marker proof](markers.md) with one figure-eight companion, replacing the vertical pair by the full marker $H$. At identity the closure is the unknot. Both tangle covers are irreducible and inject at the seam, hence the result is a nontrivial prime of determinant one with polynomial one modulo $m$. Choose the new connector immediately on the companion side of the seam, in a planar collar so the marker is untouched. The two different adjacent meridians remain distinct in the order-two orbifold group by the seam injection and its four-point abelianization, as in VII Proposition 7. Hence the connector is nonperipheral. Its cap opening in the final row leaves a complete marker on the complementary side of that row's end seam.

In a minimal splitting tree on $v$ vertices, valid end seams all have marker sides of the same size $h$. If $2h<v$ these sides are disjoint. If $2h>v$ their complementary sides are disjoint instead. At equality only the two orientations of one edge are possible. In the second case each valid complementary side contains an intact marker by the extra letter, transported by isotopy when aligning the splitting. Thus in **either** case the number of readings is $O(1+c(J))$ with a uniform constant by disjoint divisibility. The same span argument applies with residual summands. This avoids any bound on the growth of the marker's splitting tree.

## Growth for fixed and varying powers

The upper bound is finite by the exponential plane-diagram count. Positive exponential growth at fixed $r$ already follows from the prime examples of [transfers](transfers.md) with target the unknot. Put $\ell=\limsup N^{-1}\log A_r(N)>0$. For varying $m(X)$ of radical $r$, $A_{m(X)}(X)\le A_r(X)$. We show the opposite lower rate.

For prime inputs fix a large $N$ on a subsequence for $\ell$. Take the $M=A_r(N)$ distinct primes through $N$ as letters, one per word position, at cost $b_N=N$ each. The following preparation provides the corresponding alphabet in the general case.

For all inputs through $N$ use VII's frames and conversions with the **fixed** marker for $r$. At most $c_0N/\sqrt L$ sites are converted in entire parts of size at least four. An insertion preserves the full congruence and determinant on the product. In each converted prime the marker sides can be recognized at the canonical seams in a tree of more than twice the marker size. The total number of candidates across prime factors to be considered when undoing these conversions is $O(N)$ by the field-degree bound and additivity of span over that field. Only large enough trees need be considered. Thus the binomial loss and redrawing proof of VII Section 3 apply unchanged. They cost $\exp(\beta(L)N+o_L(N))$ possible preimages, with $\beta(L)\to0$. The redrawing and frame estimates of VII are combinatorial, using the marker only at bounded cost with the same matching and recovery properties.

Take $H=\lfloor\sqrt{\log N}\rfloor$ and $L$ sufficiently large and fixed. As in VII Section 3.5, keep a most frequent multiset of small prime occurrences through $H$ and a fixed count $t$ of large prime occurrences. This costs $\exp(o_L(N))$ by the exponential diagram bound and the inequality $\sum c(P_i)\le152 c(K)$ for prime factors. We have
$$
 \log M\ge\log A_r(N)-\beta(L)N-o_L(N),\qquad
 b_N=\lceil N(1+D_0/\sqrt L + D_L/H)\rceil.
$$
In particular $t>0$ as the multiset of small occurrences is fixed and $M>1$. A letter is one entire converted image. It provides an ordered list of $t$ large occurrences with attached branches, as in VII Proposition 7, costing at most $b_N$ including all residual summands. The accessible connector lies in a seam collar. Only nonperipherality and the capped prime are needed for the open row. Again the separation into diagrams costs only the bounded cost per frame and per selected cut in VII. Distinct lists give different readings of the letters, since the small multiset is fixed. In fact even the multiset of large factors identifies each retained letter.

Fix this alphabet and take $X\to\infty$. Write $d=m(X)/r$. For every letter polynomial $V$, $V^d\equiv1\bmod m(X)$ since $1+pY$ raised to $p^{e-1}$ is one modulo $p^e$ by binomial induction. This uses the whole converted letter including its residual summands. No claim that its individual factors pass the tests is needed. Form words with equally many copies of every letter, with this multiplicity divisible by $d$. Take their total length $n$ the largest multiple of $Md$ with
$$
 n b_N+C(1+\log m(X))\le X ,
$$
where $C$ pays for the extra letter and final end marker. Then $n/X\to1/b_N$ since $N$ is fixed and $d=o(X)$. The multinomial coefficient for those words has logarithm $n\log M-o(n)$, for example by maximality of the balanced multinomial among at most $(n+1)^M$ terms.

Use one final row with marker for $m(X)$, keeping all residual summands and the specified extra letter. Each output is counted in the chosen population. Read the word after cancellation of the known residual multiset, removal of the extra position, and division into consecutive groups of $t$ letters in the all-knots case. In the prime-only case there are no residual summands and the row is itself prime. We lose at most $O(X+1)$ readings per type. Thus $\liminf_X X^{-1}\log A_{m(X)}(X)\ge(\log M)/b_N$. Take $N$ to infinity along the subsequence and then $L$ to infinity when using frames. This proves the first assertion, including fixed $m$.

## Why a new prime is different

First work at fixed $r$ with a fixed marker for $r$ killing $g$ modulo the desired $p$. Write $\ell=\log\lambda_r$. We give the transfer of the counting proof in VIII Section 7 to this marker. Let $m_H(K)$ count the maximum number of disjoint copies. For primes take the original minimum diagram as the prepared object $B$. In the all-knots case prepare at fixed $L,H_0$ as in VII Sections 3–7. The conversion, row, and small-multiset loss were justified above. Use three fixed extra letters of the volume required by VII Lemma 8, using the replacement in [markers.md](markers.md). This application of VII Proposition 10 rests on the volume of the marked prime row, the finite list of small summands and its projection estimate, all independent of the form of the marker once its seam and volume properties hold.

For prepared drawings of length $l_B$, the resulting estimates are
$$
 l_B\le(1+\epsilon)N+O_{L,H_0}(1),\qquad
 \epsilon=D_0/\sqrt L+D_L/H_0,\qquad
 \#\{K\text{ per } B\}\le\exp(\beta(L)N+o_{L,H_0}(N)),
$$
$$
 m_H(B)\le m_H(K)+C' N/\sqrt L+O_{L,H_0}(1).
$$
The last bound uses [packing](markers.md) first at conversions with at least four insertions apiece, then at one row marker and the three extra letters, using additivity on the remaining sums. Here $C'$ is fixed before $L,H_0$. For primes one may set all loss terms to zero.

Use the two record properties in VIII Section 7, supplied by V Theorem 4 and VII Proposition 10, with weight $x=(2e^\ell)^{-C}/2$ where $C$ bounds the fixed insertion cost. These count inequivalent systems of tethers in one indecomposable part. They depend on the restored diagram and the projection to the marked prime, independently of what fills the sites. The sum $W_B(x)$ has a contribution $O(1+l_B^2)$ at sizes below three. For $\eta=\ell/4$ there is a $\delta>0$ independent of $H_0$ so that at most $e^{\eta l}$ types of length $l$ have $\log W_B(x)\le\delta l$ for large $l$. Keep one drawing and choice per prepared type. For the sum $W_B^*$ with sizes below three omitted and $(2e^\ell)^{-1}\le y<e^{-\ell}$ we have
$$
 \sum_B y^{l_B}2^{-m_H(B)}W_B^*(x)
       \le\sum_J y^{c(J)}<\infty ,
$$
where $J$ ranges through the chosen population at modulus $r$. Indeed each record of size $j\ge3$ gives a type $J$ by canonical insertion in its one part. Count the $q$ disjoint marker sides in prime occurrences with more than twice the marker size. A valid subset of $j$ recovers the record and $B$, leaving $q-j$ copies. Its weight is at most $y^{l_B+Cj}2^{-m_H(B)-j}\le y^{c(J)}2^{-q}$. Sum over subsets as in VIII. Finite convergence follows from the growth limit.

Take $\delta\le\min(1,\ell/4)$, $s=\delta/32$, $\tau=s/\log2$, $y=e^{-\ell-s}$. Choose $L$ then $H_0$ with $\beta(L)<s$, $C'\log(2)/\sqrt L<s$, $\epsilon\ell<s$. If $m_H(K)<\tau N$, the prepared object has $m_H(B)\log2\le2sN+O_{L,H_0}(1)$. The short objects of length at most $N/2$ cost at most $\exp(\ell N/2+o(N))$ types. Those with small record weight cost at most $\exp((1+\epsilon)\eta N+o(N))$. Every other term in the left sum is at least $\exp((-\ell+11s)N-O_{L,H_0}(1))$ since $W_B^*(x)\ge e^{\delta N/2}/2$. Allowing the losses gives an upper count $\exp((\ell-b_0)N)$ for some $b_0>0$. This proves the gap for $r$ since $g^{m_H(K)}$ divides the reduction.

The exceptional numerator for $m(N)$ is bounded by that for $r$ while its denominator is $\exp(\ell N+o(N))$ by part 1. Decrease $b$ once. A knot with $V_K\equiv1\bmod p$ cannot have even one such factor, proving the strict decrease.
