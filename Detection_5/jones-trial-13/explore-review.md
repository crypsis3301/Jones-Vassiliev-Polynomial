# Independent review of the connected-power estimates

I checked [explore.md](explore.md) against Jones-Vassiliev-Polynomial at `dcdfcce1e3889396c889ecd871b7abbe9cff4740`. The goal is to show that every classical knot in the three-sphere with ordinary normalized Jones polynomial one is the unknot. The estimates are valid necessary conditions on a putative counterexample under the stated inputs. Below I obtain a stronger bound on the limiting constants from the same matchings. None of these bounds proves detection.

## Inputs and support

I used the preprint hypotheses and planar split convention in `Detection_4/03b-gradings.tex` as inputs. I did not independently verify the Floer preprints. In the frozen argument the square-zero matrix over the fraction field has rank m. The coordinate span of m independent domain columns intersects the kernel trivially, so projecting the image away from those coordinates retains rank m. A nonzero determinant term from complementary rows therefore supplies m disjoint pairs. The displayed grading restrictions give odd i-increments at least three and positive j-increments. Applying the mirror version to the mirror of K supplies F on K. The same section states the Bar-Natan condition B. The matchings may be labeled independently within each bidegree because only their endpoint degrees and multiplicities enter.

Jones cancellation leaves one even occurrence at j = 0 unmatched by J. Every other matching also leaves one even occurrence, by parity counts. Rank one is excluded by the stated detection input, and at rank three the unique odd occurrence would need three distinct even partners. Thus m ≥ 2. With two occupied j-columns any alternating B,F cycle, oriented forward on F, increases i strictly after every two edges. The union has no cycles. With h vertices and h−1 edges it must be a single path. Along that path the two columns have opposite constant parities, incompatible with cancellation in the nonzero column. This also handles possible coincident singletons. B itself excludes one occupied column.

## Reconstruction of the determinant and local limit

Use the basis (d,0),(e,f) of the difference lattice from the candidate. J and B supply independent directions. The affine change of coordinates preserves all atom sizes and their collision probabilities for each convolution power. Let

    V = Var(Y),    R = min_b Var(X−bY),    p₀ = m/(2h).

Then det Σ = VR. Conditional on each J pair, X−bY has variance at least 1/4 for every b, giving R ≥ p₀. A B edge contributes at most one endpoint to a column, so every column count is at most m+1. Among at least three positive counts summing to h, the vector (m+1,m−1,1) majorizes all the others. Subtracting its squared norm from h² and dividing by two gives m²+2m−1 as a lower bound on unordered pairs in distinct columns. If the lowest column has size a, it forms at least a max(1,m−a) pairs at separation at least two. This is ≥ m−1 for every allowed a. Each such pair adds at least three beyond its initial unit contribution. Hence

    V ≥ (m²+5m−4)/h² > 1/4,
    det Σ ≥ m(m²+5m−4)/(2h³) > 1/16.

The last strict comparison reduces to 28m²−38m−1 > 0 for m ≥ 2.

After translating the support and using its difference lattice, equality in the characteristic-function triangle inequality forces every support difference to have phase one. Only the torus origin qualifies. Gaussian rescaling t = u/√n gives a factor n⁻¹ and the normalized integral of exp(−uᵀΣu/2) equals 1/(2π√det Σ). The modulus integral bounds every atom, while the nearest integer vector to the n-fold mean introduces a phase tending to one pointwise in u. Positive definiteness supplies the same Gaussian dominator for both calculations. The squared-mass integral uses exponent 2n and halves the limiting constant. These limits hold for each fixed K. The argument makes no claim of uniform convergence over K.

## A stronger determinant bound

The adjacent columns around the mean allow a joint bound on R and V. This uses the odd horizontal spacing forced by J.

Take r = floor E[Y] and let s count all occurrences at r and r+1 together. Put Z = Y−r and x = E[Z]. Since Z(Z−1) ≥ 2 outside those two columns and is zero inside,

    V = E[Z(Z−1)] + x(1−x) ≥ 2(1−s/h).

Restrict B and F to edges internal to these columns. Each matching loses at most h−s edges, so each retains at least s−m−1. Counting incidences, at least 4(s−m−1)−s = 3s−4m−4 vertices are incident to both internal edges. A negative lower bound here is harmless.

At any such vertex, its B and F neighbors lie in the same opposite column. Their i-coordinates differ by a nonzero even integer, since one edge raises i by one and the other by an odd integer at least three, with the same direction relative to the vertex. Also d is odd because it divides the odd horizontal gap of a J pair. Thus the X-coordinates of these two neighbors differ by a nonzero even integer. For every b their centered values of X−bY differ by at least two in absolute value, so their squares sum to at least two. Each occurrence can serve as a neighbor at most twice. Summing over all such vertices and minimizing over b yields

    R ≥ (3s−4m−4)/h,     R + 3V/2 ≥ 1−2/h.

Now (R−p₀)(V−2p₀/3) ≥ 0 by the previous bounds. Consequently

    det Σ ≥ (2p₀/3)(R + 3V/2 − p₀) ≥ m(3m−2)/(6h²).

This second lower bound tends to 1/8 as h grows. For m = 2,3,4 the original lower bounds are respectively 2/25, 30/343, 64/729. For m ≥ 5 the new bound is increasing, since both m/h and (3m−2)/h increase, and at m = 5 it is 65/726 > 64/729. Thus det Σ ≥ 2/25 for all m ≥ 2. If one uses the frozen rank-nine bound under its additional hypotheses, then det Σ ≥ 64/729, giving

    c(K) ≤ 27/(16π),     c(K)/2 ≤ 27/(32π).

## Finite anti-concentration and checks

For either n positive draws or n positive and n reflected draws, first condition on the set of active indices. The signs are fixed. Inactive draws give deterministic shifts. The active draws remain independent and uniform on the 2m paired occurrences. After revealing their J pairs, the j-sum is deterministic and the conditional i-sum is a sum of independent fair choices. Orient each reflected or unreflected choice by increasing i. Subsets yielding a fixed sum form an antichain. Counting initial segments of a uniformly random permutation bounds their probability by b_k. Therefore the conditional joint probability is at most b_k times the indicator of the specified j-sum. Averaging over the pairs gives the claimed product bound without requiring independence of the two coordinate sums.

After removing the singleton every column has even size, so the active j-law has atom cap p = floor((m+1)/2)/m. This is between 1/2 and 2/3. The extreme points of the capped simplex have at most one coordinate strictly between zero and p by perturbation, hence masses p and 1−p. For each mixture choice the k independent factors have identical Lᵏ norm A_k^(1/k) on the normalized circle, since each gap is a nonzero integer. Reflection preserves the norm. Hölder and inversion give A_k for k ≥ 1, with the empty case bounded by one. The squared-mass event is exactly that the signed sum is zero.

The Gaussian majorant for the modulus to power k is exp(−2kp(1−p)t²/π²) on [−π,π], giving the proposed A_k estimate. Combining it with the central binomial bound uses k+1 ≤ 2k for k ≥ 1. Integrating the binomial probability generating function on [0,1] gives the stated average of 1/(S_N+1), so the finite O(1/n) bound is uniform.

I reran `python3 -IB jones-trial-13/explore_check.py`. It reproduced 17,810 partitions and the two formal models through power 15. The test's substitution b_k ≤ A_k follows by Fourier inversion for the fair binomial atom and pointwise modulus comparison with the biased law. The rank-17 model matches the formal blocks of `Detection_4/05-colors.tex`. The listed rank-19 edges also have the required increments and leave the added origin alone. Both models generate the ambient lattice. I computed their determinants directly from the coordinates as 2880/4913 and 202140/6859 respectively, and checked the two uniform determinant comparisons by rational arithmetic for 2 ≤ m ≤ 999.

The strengthened estimate still permits growth of order hⁿ/n for maximal coefficients. The formal blocks satisfy the matching hypotheses and their tensor powers retain cancellation. The unresolved step is to exclude such cancellation for the homology of an actual nontrivial knot. The requested review stops at this gap.
