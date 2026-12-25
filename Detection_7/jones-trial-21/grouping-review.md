# Verification of the fixed-order covering bound

Baseline Jones revision `1cef0bf04425265b9c0c4023190469d831350e9f`. I reviewed the proposed test and [grouping_check.py](grouping_check.py) using the pentagonal bipyramid, edge order, activity signs $a_T$ and weights $w_T$ of [strategy.md](strategy.md). The lower bound holds.

## Necessary condition

For signings $s,u$ put $d_T=w_T\cdot s$, $e_T=w_T\cdot u$ and
$$
 F(x,y)=\sum_T a_T x^{d_T} y^{e_T},\qquad b=F(1,1).
$$
If a single pairing works for both signings, the two trees of each pair have the same two exponents and opposite coefficients. Only the unpaired tree contributes. In fact the converse holds by pairing opposite coefficients separately at each exponent pair whenever $F$ is a signed monomial.

For $F=b x^p y^q$ and $D=y\partial_y$ we have $b DF(2,1)=F(2,1) DF(1,1)$ since $DF=qF$. The difference between the sides is
$$
 R_s\cdot u,\qquad R_s=\sum_T a_T\big(b2^{d_T}-F(2,1)\big)w_T .
$$
This lies in $\mathbb Z[1/2]$, so every nonzero residue modulo $1000003$ certifies incompatibility. Testing only the direction from each earlier retained signing to a later candidate suffices. A zero residue gives no inference of compatibility.

## Independent enumeration

I ran `python3 -IB jones-trial-21/grouping_check.py` via Python's runpy and compared the full retained list with a separate enumeration. The following details specify the independent calculation.

1. Enumerate six-edge subsets of the ordered graph. Retain those reaching all seven vertices from vertex 0, and store each vertex's root path as an edge set. For each non-tree edge $i$, the symmetric difference of its two root paths gives the tree path $P$. Mark $i$ inactive if $\min P<i$, and mark every $j\in P$ with $j>i$ inactive. These exhaust exchanges by fundamental cycles. This gives 1805 trees and $b=-1$.
2. For every even mask from 0 through 32766, negate exactly the indexed bits set in the mask. Form the signed histogram of $d_T$ over $[-45,45]$ directly, without the determinant filter. Exactly 1455 histograms have absolute coefficient sum one.
3. In increasing mask order keep a monomial signing if every earlier retained row has nonzero dot product with it modulo $1000003$. Compute the new row over the integers using $h_T=a_T 2^{45+d_T}$ and $b\sum_T h_T w_T-(\sum_T h_T)\sum_T a_T w_T$. This equals $2^{45}R_s$. The 977 retained masks agree entry by entry with the candidate program. All 476776 unordered pairs passed the nonzero test.

The SHA-256 digest of the decimal masks joined by commas with no spaces or final newline is `63e9a26b5658df70d4dd27086085c2d75459ef48c7df4ad9d3a816975c019c26`.

## Repeated joins

For any positive integer $r$, join $r$ copies at a vertex, or successively by one-vertex joins, with a plane embedding. A spanning tree restricts to a spanning tree in every block since a simple path cannot leave and reenter through the same articulation. Conversely the union of block trees is a tree. Exchanges must occur in the same block since tree sizes in every block are fixed. Thus any interleaving preserving the prescribed order in each copy gives the same local activities. Tree signs multiply and exponents add. Both the single-signing and two-signing polynomials factor over the blocks.

Take the Cartesian power of the retained list. Each signing has a signed monomial bracket and hence admits a pairing. If two distinct tuples shared one, their bivariate product would be a signed monomial. In either variable the highest and lowest degrees of nonzero Laurent polynomials add under multiplication since the coefficient ring in the other variable is a domain. Hence each factor has zero width in both variables. Each factor evaluates to $-1$ at $(1,1)$, so each is a signed monomial. This contradicts the verified test in a block where the two tuples differ.

Consequently at least $977^r$ pairings are needed for these signings on $15r$ crossings. The odd tree count $1805^r$ gives a one-component medial shadow by the parity argument of [strategy.md](strategy.md). This is a bound for ordered diagrams. It establishes neither minimal crossing numbers nor distinct knot types, and does not settle [the conjecture](CONJECTURE.md). The argument does not cover changing the internal orders freely.
