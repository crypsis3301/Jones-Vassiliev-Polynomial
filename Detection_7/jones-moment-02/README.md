# Jones polynomials on almost minimal diagrams

[Full proof](shadows.pdf) · [TeX](shadows.tex) · [Coefficient tests](check_star.py) · [Geometry and thresholds](check_geometry.py) · [Run log](verification.txt)

Fix **any** labelled classical knot shadow of size n. Resolve the signs independently and fairly. For every prescribed ordinary Jones polynomial P, Theorem 1 bounds the probability of simultaneously getting P and needing at least n − n^(1/3) crossings by

    exp(−(log n)^(3/2) / 2000)    for n ≥ 2^2500.

The rate beats every fixed inverse power. The threshold is deliberately conservative and the result is asymptotic. The same bound holds when up to floor(n^(2/5)) arbitrary signs are fixed in advance, measuring the fraction among choices of the remaining signs.

## Consequences for detection

If a first nontrivial Jones unit exists at crossing number C, all nontrivial units on every shadow in the window C ≤ n ≤ C + C^(1/3) automatically meet the crossing test. For n in the theorem's range, Corollary 9 bounds their whole fraction, including prime and composite knots. At n = C the earlier [Theorem 10.4](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/1cef0bf04425265b9c0c4023190469d831350e9f/Detection_4/08b-layers.tex) gives O(C^(−1/2)) for the same denominator. The present result improves the asymptotic upper rate. The previous theorem allows some larger numbers of frozen crossings and some larger excesses. Section 9 gives a bound at exact switching distances from any assignment, and Section 10 allows independent perturbations whose probabilities tend slowly to zero.

The gain is uniform over shadows. The population consists of labelled assignments. It is essential to retain the joint event. The conditional analogue for all P fails on the two-strand braid shadow. Uniform decay for nontrivial units with all crossing conditions dropped would itself prove detection by the curl argument at the end of Section 9.

The estimate permits a sparse set of units on every shadow. It gives no improved count of distinct prime units and no bound on the unweighted phase moment. Detection and finiteness remain open.

## Proof

1. Repeated short contacts give overpass prescriptions saving crossings. After selecting disjoint sets of labels the savings add.
2. A packing lemma on any matching of the traversal visits forces many short contacts or many disjoint stars. A set of visits meeting all stars is enlarged by its mates. A shortest segment argument bounds how many visits survive if both packings are small.
3. The Jones skein relation gives the top multilinear coefficient as a sum over binary nullities. On opposite arm pairs all mixed-star contrasts vanish. The same-star contrasts in even degree d have magnitude 3 times 2^(d−2).
4. Repeated Cauchy–Schwarz bounds every nonzero Fourier character of the vector of even Taylor coefficients modulo a power of five. Independent coin mixtures cover biased signs. An affine switch-count phase keeps the estimate valid on a switching layer.
5. Theorem 2 fixes a small common set of sites before seeing any signs. The shortcut alternative or the coefficient alternative holds for every exterior assignment. Section 11 exhibits actual shadows on which the proof supplies the latter without imposing any crossing test.

## Reproduction and review

Use Python 3.10 or later with assertions enabled. The scripts use only the standard library. To rebuild the manuscript, use a LaTeX installation with mathpazo and TikZ.

    python3 -IB check_star.py
    python3 -IB check_geometry.py
    pdflatex -halt-on-error -interaction=nonstopmode shadows.tex
    pdflatex -halt-on-error -interaction=nonstopmode shadows.tex

Independent model reviewers reconstructed the overpass argument, the disjoint support packing, the diagonal symbols and the Fourier bound. Separate reviews covered the entire draft, the explicit thresholds and switch layers, and the equatorial example. The final statement includes the threshold and sample space qualifications from review. All finite checks passed. This is a research draft without formal verification or external peer review. No claim of literature priority is made.
