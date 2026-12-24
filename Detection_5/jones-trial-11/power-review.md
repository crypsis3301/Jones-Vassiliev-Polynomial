# Review of powers of mirror doubles

Baseline dcdfcce1. I used the connected sum and duality rules of Detection/17-mirror/JVP_mirror.tex, the Jones and reduced Bar–Natan matchings of output/Detection_4/03b-gradings.tex, and the nontrivial rank bound in output/Detection_4/05-colors.tex as inputs. The last invokes preprints which I did not reverify. All arguments concern arbitrary knots with normalized Jones polynomial one. Write F for the two-variable reduced mod-two rank polynomial in cohomological and half-quantum degrees, h=2m+1 for its mass, p=1−1/h, and B_n for the central rank on n copies of the mirror double.

## A stronger finite bound

Let X,Y independently have the law of |cos(u/2)| for u uniform on the circle. Then
\[
 B_n/h^{2n} \le E(1-p+pXY)^{2n}\sim 1/(\pi n p)
\]
where the asymptotic assumes fixed h>1. Indeed B_n is the constant term of F^n times its reciprocal power. Split F into its Jones singleton at j=0 and m Jones pairs of horizontal displacement (odd,0). Expand the 2n factors by these blocks and retain choices whose signed j sum is zero. For any such choice with r nonsingleton blocks, take absolute values in the remaining circle integral in i. Each pair contributes twice an absolute cosine of an integer multiple of u/2. Hölder with r equal exponents bounds the integral by 2^r E X^r, also valid at r=0. Summing gives the upper bound
\[
 E_X\int |1-X+X F(1,e^{iv})|^{2n}\,dv/(2\pi).
\]
Here the singleton has weight one and every other generator has weight X. By the Bar–Natan pairing the modulus is bounded by 1+2X times the sum of the m absolute cosines of b v/2, meaning explicitly
\(1+2X\sum_{k=1}^m |\cos(b_k v/2)|\), with each b_k positive. Jensen on this average, then integration and normalization, proves the claim. For h=1 the finite estimate is equality. On the centered square the unique maximum of the normalized integrand base for p>0 is at zero with expansion 1−p(u²+v²)/8+O(‖(u,v)‖⁴), giving the displayed equivalent by Gaussian scaling.

The proposed weaker upper bound also follows directly by bounding the first n modulus factors with Jones and the other n with Bar–Natan, Jensen separately, then integrating. Each pair of selected nonparallel displacements maps Haar measure onto the product torus by the integer matrix with those rows. Thus the bound is [E(1−p+pX)^n]^2, asymptotic to 2/(πnp).

## Exact equivalent and lower estimate

In a basis of the difference lattice, translate one generator to zero. For h>1 the two matchings give independent displacements, hence the covariance Σ is positive definite. The normalized Fourier modulus is one only at the identity because the differences generate the lattice. Its square expands as 1−θᵀΣθ+O(‖θ‖⁴). Off a small neighborhood the integral is exponentially small. Inside, scaling by √n and domination by a centered Gaussian give B_n/h^{2n} ∼ 1/(4πn√detΣ).

For a nontrivial unit select nine distinct generator labels, allowing repeated degrees. Two ordered words with equal label counts contribute to B_n. This proves the proposed lower bound by squared multinomials. In the analogous Fourier integral for nine equally likely points 0,e₁,…,e₈ the covariance has eigenvalues 1/9 seven times and 1/81 once. Thus the lower bound is asymptotic to 9^{9/2}81^n/(4πn)^4. These bounds leave compatible exponential growth and do not establish detection.
