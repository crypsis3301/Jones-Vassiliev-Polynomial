# Trial 21. How many crossing signs does a cancellation determine?

Strategist at baseline `1cef0bf04425265b9c0c4023190469d831350e9f`. The goal is $Z_N=O(N^D)$ with some fixed finite $D$ along an unbounded sequence, equivalently finiteness of the oriented nontrivial prime Jones units. The following self-checked argument is a global test for exact unity. It uses only the signing under investigation.

## Rank of every cancellation

Take the connected plane checkerboard graph $G$ of any knot diagram with $m$ crossings. Choose any total order on its edges. For each spanning tree $T$ write $x_T$ for its incidence vector. Call an edge active for $T$ if no smaller edge can be exchanged with it to obtain another tree. Put
$$
 a_T=(-1)^{\#\text{ active edges}},\qquad
 w_{Te}=(2x_{Te}-1)(1-4\mathbf1_{e\text{ active for }T}).
$$
Write $s_e=\pm1$ for the sign for which the joining smoothing has bracket factor $A^{s_e}$. Then
$$
 \langle D\rangle=\sum_T a_T A^{w_T\cdot s}.
$$
Indeed, process the edges largest first, deleting or contracting, with forced deletion of loops and forced contraction of bridges. In the branch of a given tree a non-tree edge is forced exactly when its tree path consists of larger edges, and a tree edge is forced exactly when all other edges in its fundamental cut are larger. These are the two activity tests. A nonforced step uses its ordinary smoothing factor. With $\delta=-A^2-A^{-2}$ the forced steps sum the two choices, giving $A^{-s_e}+\delta A^{s_e}=-A^{3s_e}$ on loops and $A^{s_e}+\delta A^{-s_e}=-A^{-3s_e}$ on bridges. The extra circle follows from the planar state circle count $2k(S)+|S|-|V(G)|$ for joining set $S$ having $k(S)$ components. The final single vertex gives one circle.

Exact unity therefore requires a pairing $M$ of all trees except one, pairing opposite $a_T$ at equal exponent. For **every** such pairing the integer rows
$$
 (w_T-w_U)/2,\qquad (T,U)\in M
$$
annihilate $s$ and have rational rank at least $\frac12\operatorname{rank}_{\mathbb F_2} C$, where
$$
 b=\sum_T x_T,\qquad C=\sum_T x_T x_T^t+bb^t
 \quad\text{over }\mathbb F_2 .
$$
Indeed those rows reduce to $x_T+x_U$ modulo two. In the common binary nullspace $L$, every linear evaluation $x_T^tu$ is constant on pairs. Thus for $u,v\in L$ the product sum reduces to the survivor contribution, equal to $(b^tu)(b^tv)$. This proves $C|_{L\times L}=0$. In a basis starting with $L$ the matrix has rank at most twice its codimension. A nonzero binary minor lifts to a nonzero integer minor. This proves the claim.

## A linear cost in the size of any polyhedral minor

In particular, for a fixed pairing, **at most $2^{m-\lceil k/6\rceil}$ crossing signings** can satisfy its equations if $G$ contains any simple 3-connected plane minor with $k$ edges. More precisely the exponent saving is at least
$$
 \left\lceil\frac{r_G(E_0)+r_{G^*}(E_1)}2\right\rceil,
 \qquad E_i=\{e:b_e=i\},
$$
where $r$ denotes graphic rank and $G^*$ is the plane dual. Specifying the signs on all nonpivot columns of the integer equations determines the others uniquely over the rationals.

To prove this, let $B$ be reduced incidence over $\mathbb F_2$. There are an odd number of trees by the pairing. Thus $BB^t$ is invertible by Cauchy–Binet. Put $P=B^t(BB^t)^{-1}B$. The coefficient of $z_e$ in $\det(B(I+\operatorname{diag}z)B^t)$ is $b_e=P_{ee}$, and for distinct $e,f$ the coefficient of $z_ez_f$ is $\sum_T x_{Te}x_{Tf}=P_{ee}P_{ff}+P_{ef}^2$. These follow by Cauchy–Binet and the determinant lemma. Consequently $C=P+\operatorname{diag} b$. The projection $P$ has image the cut space and kernel the cycle space. Hence $x=x_0+x_1$, split by $E_0,E_1$, belongs to $\ker C$ exactly when $x_0$ is a cycle vector and $x_1$ is a cut vector. The latter are dual cycles, proving the rank formula by nullity. This also identifies $C$ with binary interlacement under the identification in Detection_5/jones-trial-11/allrank.md, which is unnecessary for the proof.

Restrict each edge set to surviving edges of the minor. Graphic rank cannot increase on taking a minor on retained edges, and the dual minor has the same property. Both minor graphs are simple planar, so each retained edge set has rank at least one third its size, by the planar edge bound on each nontrivial component. This proves the stated saving. The estimate applies to an entire diagram even if the polyhedron is only a minor. No activity order, matching, or choice of pivot signs is assumed universal.

## Test of a local cancellation rule

A possible way to count pairings cheaply would be to insist that every cancellation use one tree exchange. This is false for a prescribed order, even on a simple 3-connected plane graph of minimum degree four, used here as the white graph. Take the pentagonal bipyramid, with edges numbered from zero in this order
$$
 01,12,23,34,40,50,60,51,61,52,62,53,63,54,64 .
$$
Take negative signs precisely at indices $4,8,9,12$. There are 1805 trees, an odd number, so the medial link is a knot. Indeed the bracket at $A=1$ modulo two counts trees and equals the corresponding unlink value by crossing changes. The signed histogram of exponents vanishes except at $-3$, where it is $-1$. Thus the normalized polynomial is one by its value and first derivative at one. At exponent $-7$ there are 115 trees of each sign. The negative tree with indices $0,1,2,7,10,13$ has only two neighbors at that exponent and both are negative. It must be paired nonlocally. This makes no claim about a specially adapted order or about crossing-minimal diagrams.

Run `python3 -IB strategy_check.py` with Python 3.10 or later. The program tests all $2^{14}$ signings with the first sign positive. Of 1945 passing absolute determinant one, 1455 give a monomial and 755 of these already have an isolated term in a balanced degree as above. Pairing lexicographically sorted trees within each degree and sign gives 1205 distinct pairings. The binary covariance rank is 12. The actual binary row ranks are 13 for 500 of the signings and 14 for the other 955. High rank alone therefore coexists with many distinct cancellation patterns on this small shadow. These are diagram counts only.

## Assessment and next test

The visibility estimates in [positive.md](positive.md) cannot remove more than polynomial factors in the unit count. The reciprocal estimate in the baseline interval argument already bounds each unit weight below by a constant times $N^{-2}$. The exponential improvement in [growth.md](growth.md) still allows all positive signings on exponentially many templates in its description class. The unequal-span test in [explore.md](explore.md) gives no forced bits at the borderline $d=n-1$. The obstruction in [precision.md](precision.md) reaches simultaneous linear precision. These are reasons to move from fixed local, modular and Taylor tests to exact cancellation across the whole diagram.

Even a bound of one successful signing per shadow would leave the number of shadows uncontrolled. Every one-component shadow supports a descending unknot assignment. One needs a link to minimality or a count after identifying diagrams of the same knot. The rank argument supplies a uniform loss conditional on a pairing, with no bound on how many such pairings are needed. Summing that estimate over all pairings is useless. I would retire the single-exchange rule and test the following stronger use of the rank result before pursuing any numerical optimization. For each projection, minimize the number of pairings needed to cover the signings surviving explicit crossing-reducing moves, allowing a separate edge order per pairing. This is a finite set-cover test. One can test whether several signings admit a common pairing without enumerating pairings by grouping trees by the **tuple** of exponents for those signings. A common pairing exists exactly when the sum of absolute signed multiplicities in these groups is one, by matching opposite signs inside each group. This comparison of possible certificates presupposes no further successful filling of an actual knot. Even a favorable result needs a uniform argument over projections and a bound on the number of surviving projections or types. I see no current route from these estimates to the polynomial bound. The conjecture remains open.
