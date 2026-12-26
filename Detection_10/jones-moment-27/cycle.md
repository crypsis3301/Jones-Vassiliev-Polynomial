# A cyclic product of three-string tangles

Candidate proof. Fix a knot $K$. For some $b>0$ and every sufficiently large $N$, there are at least $\exp(bN)$ primes $J$ of minimum crossing number between $bN$ and $N$ with pairwise distinct ordinary Jones polynomials different from $V_K$, with the following simultaneous agreements.

* All finite type invariants through degree $bN$, even after applying any common zero-framed satellite pattern.
* All Jones evaluations at complex roots of order at most $b\sqrt N$, again after every satellite pattern.
* Ordinary Jones jets at $1,-1$ through degree $bN$. Ordinary Jones evaluation in every field at every nonzero parameter of order at most $b\sqrt N$.
* The same numbers of knot group representations into every finite group of exponent at most $b\sqrt N$. For $K=U$ only cyclic meridional images occur.

For the unknot these are simultaneous false positives for the finite tests, including all cuts in all diagrams at the indicated finite-field parameters. No claim of an actual Jones unit.

## A block

Draw tangles vertically with composition from bottom to top. Input three strands, add a new cup on the left so the old strands are now in positions 3,4,5. Perform $n$ negative full twists on positions 2,3,4, with $n$ positive. Finish by joining positions 4,5 by a cap. The three remaining top positions in order are the outputs. Write $T_n$ for this block, and allow $T_0$ as an erasure. On endpoints there is a pair 1,2 at the top, a pair 2,3 at the bottom and an arc joining bottom 1 to top 3. Consecutive blocks and the cyclic trace give one component. The three strands at a seam may be oriented up, down, up, so the middle triple is mixed and the writhe is $2n$, in the convention $\sigma_i=A I+A^{-1}e_i$, $t=A^{-4}$.

An input cup joining the first two strands passes through every block unchanged up to unframed isotopy. In the twisted triple it joins the last two strands. A full twist slides past a cup leaving a curl correction on a single strand and on that cup. This can also be seen by including the framing curls to get a ribbon twist and using naturality. The free strand then takes the detour around the right-hand cap and the untwisted part reduces to a cup and a straight strand. With $T_0$ anywhere in the cycle, cut there. The cup at its output propagates round the other blocks until it returns to the input where it closes to a single trivial circle.

Insert any two-string tangle $S$ alongside an idle third strand at one seam. Assume the matching on $S$ is through in order and the first strand oriented up, the second down. Its closure by joining the pair at each end is $K$. On feeding the cup into $S$ there remains a single arc whose closure by a boundary arc is $K$. It can be straightened except for a local copy of the long knot $K$ (shrink the arc relative to collars of its ends). Thus any nonempty set of erased blocks gives $K$. Choose the order and orientation in opening $K$ to match this convention.

## Bracket calculation

Put $d=-A^2-A^{-2}$, $h=d^2-1$, $u=d^2-2=t+t^{-1}$. In $TL_3$ the low block is the action on two link states $v_1,v_2$ with cups at $12,23$ respectively. Here $e_1,e_2$ are the matrices with rows $(d,1),(0,0)$ and $(0,0),(1,d)$ respectively. The high block is the scalar through coefficient. The normalized closure functional on a three-string element is the low trace plus $u$ times the high scalar, checked on the five basis diagrams.

Correct each block separately for writhe by $(-A^3)^{-2n}$. On the inner triple its braid becomes $1+(t^{3n}-1)f_3$, since one positive full twist has low scalar $A^{-6}$ and high scalar $A^6$. Here
$$
 f_3=1-(d/h)(e_1+e_2)+(e_1e_2+e_2e_1)/h.
$$
Under adding the left cup and right cap, the identity becomes $e_1e_2$, the two generators become $e_2,e_1$, and the two remaining diagrams become $e_2e_1,I$ in some order. The image of $f_3$ is therefore
$$
 M=e_1e_2-(d/h)(e_1+e_2)+(e_2e_1+1)/h .
$$
It has high scalar $1/h$, kills $v_1$ and acts by $-u/h$ modulo $v_1$. Thus $T_n$ has high scalar $p_n=(t^{3n}-1)/h=t(t-1)\sum_{j=0}^{n-1}t^{3j}$ and triangular low matrix with diagonal $1,-u p_n$. The normalized element for $S$ on 1,2 has high scalar $a_S$, the through coefficient, and low diagonal $V_K,a_S$. Consequently the whole knot has
$$
 V_J=V_K+a_S\big((-u)^k+u\big)\prod_{i=1}^k p_{n_i}.                 \tag{1}
$$
Here $k\ge2$ is the number of blocks. In particular taking $S$ straight yields a nonunit. At $t=1$ the factor in parentheses is $(-2)^k+2\ne0$, and $a_S(1)=1$ by the swap rule or the trace of the tangle at 1. The first difference is in degree exactly $k$. Each even $n_i$ contributes a zero at $-1$.

## Primality and multiplicity

Consider the complement $W$ of the two-string insertion, with the remaining arc at the seam joined straight. It has no closed components since inserting $I$ gives a knot. Closing with the cup-cap $e_1$ gives the two-component unlink by the same propagation of the cup, with the final cup capped and the free strand closed independently. Thus $W$ has no local knots. It cannot be rational, since the double cover of the unlink is $S^1\times S^2$, and an infinite-homology filling of a solid torus is its meridional filling. The transverse $I$-filling would have to give the unknot, contradicting (1).

Take $S$ by opening the prime factors of $K$ as in [Note 11 ``11–13](../../Detection_9/jones-moment-11/approximation.tex#L574), then stacking at least three copies of its five-crossing $S$ and finally a variable two-string ball with unknot cap closure and through matching. Each opening has no local knot. Each five-crossing ball is prime, and the capped stack gives $K$. The same double-cover argument as in that note shows the stack has irreducible double branched cover with incompressible boundary. Rational slots fill the circle bundle transversely since their cap closures are knots. Gluing the two covers implies the whole knot is prime by the Smith conjecture. No prime decomposition assumption on $K$.

For the last ball take $B_h$ of [synth.md](synth.md). Only the construction through the four linear measurements is needed. Take $h_0=[X,Y]$ and conjugate by $Y^{5}$ and then every positive word of length $m$ ending in $X$, followed by the four fixed measuring conjugators. This costs $O(m)$ and yields at least $2^{(m-1)/4}$ different through coefficients. They are multiplied by fixed nonzero through coefficients when stacked. Thus (1) gives as many distinct polynomials, even with the same list of twists. The lower bound on crossings follows directly by the order of disagreement and the span bound, or by discarding exponentially fewer types at low cost.

## Tests

Choose $1\le j\le L$ once each with $n_j=4j$ and add $m$ more blocks with $n_i=2$. Take $L=\lfloor\sqrt m\rfloor$. The crossing cost including the two-string insertion is $O_K(m)$. Formula (1) proves the assertion about $1,-1$. For an ordinary finite-field or complex parameter of order $j\le L$, if $t^3\ne1$ we have $p_{4j}=0$. For primitive cube roots $u=-1$, giving $(-u)^k+u=0$. At one use $p_n(1)=0$.

For a satellite with any number of parallel strands, each twist replacement is a pure braid change in a separate ball. To retain preferred framing, incorporate inverse curls cancelling its writhe on one of its strands before taking parallels. In the parallel diagram these give internal full twists and framing curls. A nonempty set of erasures again produces the same satellite of $K$. Each difference in a box is a sum of crossing differences by trivializing a pure braid with crossing switches and Reidemeister moves, as in Note 11 `8. The product of the $k$ differences gives agreement through degree $k-1$ for every finite type invariant, over arbitrary coefficient groups. No crossing number of the satellite enters.

At a complex root of exact order $3\le j\le L$, the ribbon twist to the power $4j$ on any width is identity in the negligible quotient, by [Note 11](../../Detection_9/jones-moment-11/approximation.tex#L488). The full twist on three bundles is the twist of their union times the inverses of the internal twists, with commuting factors. The extra framing correction is also a multiple of $4j$ curls. Hence the block with $n_j=4j$ can be erased there. This proves equality, since normalized writhe phases agree after framing compensation. At one the conclusion is immediate. At $-1$ use the satellite determinant formula with equal companion determinants and the fact every knot has $V(-1)\equiv1\bmod4$.

For a group of exponent $e\le L$, use the block with $n_e=4e$. The Hurwitz action of one full twist conjugates the tuple of three meridians by their product or its inverse, hence this whole block acts trivially. The Wirtinger assignments before and after erasure correspond bijectively. This proves the representation claim.

Finally if two ordinary polynomials, one from a knot of crossing number at most $N$ and one from fixed $K$, agree at all roots through order $L$, their difference vanishes at $\sum_{j\le L}\varphi(j)$ distinct points. Its span is $O(N+c(K))$ by the elementary state sum degree bounds. Thus $L=C\sqrt N$ with sufficiently large constant forces identity. Linear degree finite type agreement also forces Jones identity by Taylor coefficients. Neither implication detects knot type in an exact fiber.
