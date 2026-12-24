# Explorer, trial 13

## Independent start

I received the target and the locations of the prior work. At this point I have inspected neither archive. For all classical knots in the three-sphere the goal is to prove that a nonzero reduced mod-two Khovanov class at quantum degree other than zero forces a nonconstant normalized Jones polynomial.

My first route uses two simultaneous specializations of the same complex. The reduced equivariant Bar-Natan complex over the polynomial ring in H has a single free tower and elementary torsion summands over a field. Write x for q squared and use half quantum degrees. A torsion pair gives the difference of two powers of x, with homological parity giving its sign. Thus Jones equal to one makes the edges into a circulation after adding the edge from the survivor degree to zero with the appropriate orientation. Try to exclude such circulations by imposing the *integral* lift and the compatibility between integral and characteristic-two cancellations. A first test is to build an abstract integral model with these properties and decide what further structure a knot would have to supply.

A second route uses higher colors. The cyclotomic expansion removes the entire first nontrivial Habiro coefficient when the ordinary Jones polynomial equals one. The third color then agrees with the unknot to an explicit product of cyclotomic factors. I will test whether the other specializations, especially at small roots and under passage to the Alexander polynomial, force additional constraints beyond those directly implied by that product.

## Comparison with the frozen work

The comparison point is Jones-Vassiliev-Polynomial at dcdfcce1e3889396c889ecd871b7abbe9cff4740 and trial 12. Detection_4/05-colors.tex already goes well beyond the direct cyclotomic constraint and gives formal tests in higher colors. An integral lift of the Bar-Natan pairs alone is insufficient. For any nonzero integer a, take two formal free pairs over the integers adjoined H, each with differential H, at half quantum degrees a and a+1, with cohomological source degrees zero and one respectively. Adjoin a free origin. This gives Euler polynomial one and the same pairs at every prime. No knot realization is claimed.

I instead use the simultaneous pairings from Detection_4/03b-gradings.tex. The following strengthens the growth-rate statement following Section 6 of Detection_1/JVP_rank_nine.tex by giving the polynomial correction, a uniform constant and finite bounds. Trial 12's large-rank near-units do not satisfy all the coefficient cancellations used here.

## Theorem on connected powers

Let K be a nontrivial classical knot with normalized Jones polynomial one. Write β(i,j) for the dimension over the field of two elements of its reduced Khovanov homology at cohomological degree i and half quantum degree j. Let h = 2m+1 be the total rank and β_n the corresponding function for the n-fold connected sum. Then at least three distinct j occur. There is a positive real number c(K) such that

    lim n max β_n / h^n = c(K) < 2/π,
    lim n sum β_n² / h^(2n) = c(K)/2 < 1/π.

Both limits are as n tends to infinity. More precisely,

    c(K) ≤ (1/(2π)) sqrt(2h³ / [m(m²+5m−4)]).

The constants do not depend on crossing number, Seifert genus or the diameter of the gradings. The quantities c(K) themselves can depend on K. The finite bounds below give uniform control even before the limits apply.

### Inputs

Reduced connected sum over the field gives convolution, β_n = β to the nth convolution power. This follows by tensoring the marked reduced cubes, with the common marked label counted just once. The Euler identity gives a pairing J between opposite parities of i at equal j, leaving one even generator at j = 0. All occurrences below are counted separately. I use these two additional inputs from the frozen source.

* Reduced Bar-Natan gives a matching B leaving one generator and raising i by one and j strictly on each directed edge.
* The minus-cube argument in Detection_4/03b-gradings.tex gives a matching F leaving one generator, raising i by an odd number at least three and j strictly. Apply that argument to the mirror if needed. This second input depends on the Nahm preprint and the precise planar split convention explained in the frozen note. I have used this as a dependency, without independently verifying that preprint.

The rank bound h ≥ 9 of Detection_1/JVP_rank_nine.tex is available under the archived preprint inputs, but we only need m ≥ 2. Indeed rank one detects the unknot, and if m = 1 the single odd generator requires distinct partners in the three matchings. Each matching must cover that generator by the parity difference in the Euler characteristic.

### At least three columns

One column is excluded by B. Suppose there are two. All B and F edges go from the lower to the higher column. The union consists of alternating cycles and one path, counting an isolated common singleton as a path. In an alternating cycle, traverse the F edges forward and B edges backward. Every two steps increase i by at least two, a contradiction. Consequently the union is a single path. Along it both column and parity of i alternate at each step. Every column therefore has constant parity of i. A nonzero column cannot cancel, contradicting the Jones hypothesis.

### Lattice and variance

Use the uniform probability distribution on all h occurrences and let L be the integer lattice generated by differences of support points. A J pair gives a nonzero horizontal vector and a B pair has nonzero j-increment. Thus L has rank two. Choose a basis (d,0),(e,f) with d,f positive and use coordinates X,Y in this basis after translating by a support point. In particular Y is an affine rescaling of j. Differences of support points in the new coordinates generate the full integer lattice.

For the covariance matrix Σ of (X,Y), least squares gives

    det Σ = Var(Y) min_b Var(X−bY)
          ≥ Var(Y) E Var(X | Y).

Every J pair is at one Y and has distinct integer X coordinates. The conditional variance within a uniformly chosen pair is at least 1/4. Conditioning further on the pair or singleton and using the variance decomposition gives E Var(X | Y) ≥ m/(2h).

Write a_r for the number of occurrences at Y = r. The B pairing implies a_r ≤ m+1. Since at least three columns occur, convexity gives sum a_r² ≤ (m+1)² + (m−1)² + 1. This is the most concentrated distribution of h integral occurrences with the cap and three positive parts. Consequently the sum of a_r a_s over r < s is at least m²+2m−1. The sub-sum for s−r ≥ 2 is at least m−1. Indeed, if the lowest column has size a ≤ m−1, the next integer location holds at most m+1, so the lowest column contributes at least a(m−a) ≥ m−1 to that sub-sum. If a ≥ m, its product with the third occupied column suffices. It follows that

    h² Var(Y) = sum_{r<s} (s−r)² a_r a_s ≥ m²+5m−4,
    det Σ ≥ m(m²+5m−4)/(2h³) > 1/16.

The strict inequality is equivalent to 28m²−38m−1 > 0.

### Local limit, including periodicity

Let φ be the characteristic function in the integer basis. On the torus of period 2π its modulus is one only at the origin, since all differences generate the lattice. Near zero the centered characteristic function is 1−tᵀΣt/2+O(|t|³). Fourier inversion gives a uniform upper bound on every point probability of the nth sum by the integral of |φ|^n with normalized torus measure. After multiplication by n the integral tends to c(K) = 1/(2π sqrt(det Σ)). Indeed outside a fixed small ball the contribution is exponentially small, and inside it rescale by sqrt(n), with domination by an integrable Gaussian from the positive definite quadratic term. At an integer vector nearest the n-fold mean the centered phase tends to one under this rescaling. Inverting φ^n gives the same limit there. For the sum of squared probabilities use the integral of |φ|^(2n), giving half the constant. This proves both claims without assuming that the original bidegrees span the full ambient integer lattice.

### A finite bound independent of the grading diameter

Define b_k = 2^(−k) binom(k,floor(k/2)) and

    p = 1/2                    if m is even,
        (m+1)/(2m)            if m is odd,
    A_k = mean over 0 ≤ t ≤ 2π of |p+(1−p)exp(it)|^k.

If S_N is binomial with parameters N and 2m/h, then for every n ≥ 1

    max β_n / h^n ≤ E[b_(S_n) A_(S_n)],
    sum β_n² / h^(2n) ≤ E[b_(S_(2n)) A_(S_(2n))].

To see this, draw n independent occurrences, or n draws and n independent reflected draws for the collision probability. Record which draws avoid the J singleton. Conditional on this choice there are k active draws, each uniform among 2m occurrences, possibly reflected. Conditional also on their J pairs, the i-sum is a sum of k independent fair two-point variables with distinct values. Orient every choice from smaller to larger. Subsets giving a fixed i form an antichain, with probability at most b_k by counting permutations having a member of the antichain as an initial segment. Meanwhile the j-sum is already fixed by the pairs.

Among the 2m active occurrences each column has even size and is bounded by m+1, giving the cap p on every atom of the j distribution. A probability vector with this cap is a convex combination of vectors with entries p,1−p at distinct locations. Indeed any two entries strictly between zero and p allow a two-sided mass perturbation, so an extreme point has at most one such entry. Conditional on these mixtures, Fourier inversion and Hölder with k equal exponents bound any j-sum atom by A_k, because multiplication of a uniform circle angle by a nonzero integer preserves its law. At k = 0 use A_0 = b_0 = 1. Multiplying the conditional antichain estimate by the j-sum bound and averaging proves the formulas.

For example the two finite upper bounds are O(1/n) uniformly over the knots. Explicitly b_k ≤ sqrt(2/(k+1)) by the central binomial recurrence. For k ≥ 1 use sin(|t|/2) ≥ |t|/π on [−π,π] and 1−u ≤ exp(−u) in |p+(1−p)exp(it)|². Extending the Gaussian integral gives A_k ≤ sqrt(π/(8kp(1−p))). Thus b_k A_k ≤ sqrt(π/(2p(1−p))) /(k+1), also at k = 0. The binomial average of 1/(S_N+1) is (1−h^(−N−1))h/(2m(N+1)).

### Limit of the method

The bounds quantify how the homology must spread if a counterexample exists. They do not bound h from above or prove detection. In particular even a uniform 1/n loss in the maximum normalized coefficient is compatible with exponential growth h^n. The first inference still needed is a global incompatibility between an actual knot's homology and the coefficient-by-coefficient Jones cancellation. The frozen formal model in Detection_4/05-colors.tex, under “Genuine Floer groups with formal cancellation”, already supports the three pairings, so the pairing assumptions alone cannot give that incompatibility.

### Finite self-check

Run `python3 -IB jones-trial-13/explore_check.py` from the Detection_5 directory. The run tested 17,810 integral partitions for m from 2 to 15 in the variance calculation, then both bounds through the fifteenth power on the formal rank-17 model from the frozen source and a formal rank-19 model. In the second model take three copies of each of (0,0),(6,3),(4,7),(3,0),(1,3),(7,7) and one extra origin. Number the six positions in that order. B pairs 1→5, 2→6, 4→3 and F pairs 1→6, 4→2, 5→3. Both tests replace A_k by the smaller b_k, justified by Fourier inversion of the fair binomial probability and pointwise comparison of characteristic-function moduli. These finite tests concern formal examples and do not verify the external Floer input.
