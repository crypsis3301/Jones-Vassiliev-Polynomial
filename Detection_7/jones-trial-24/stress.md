# Why the scalar estimates leave room for one prime

This is a formal arithmetic check for [the third-color criterion](third.md). No knot, family of three-manifolds or full Khovanov complex is asserted. We test the specific inference from ordinary Euler polynomial one, the rank-sampling rule, multiplicativity of colors, and the earlier size estimates for the unmultiplied count to a subexponential bound on the new sum.

Use one formal generator of cost $a=100$ and its positive powers of cost $am$. Assign the generator half-quantum rows $-1,0,1$ with even and odd ranks $(1,1),(3,2),(1,1)$ respectively. Its Euler polynomial is one. Tensor powers and a reversed grading under mirroring define all weights. The probability distribution of the row is $(2,5,2)/9$, of variance $s=4/9$, with characteristic function $\psi(t)=(5+4\cos t)/9$. Thus the probability used in the weight of power $m$ is
$$
 p_n=\frac1{2\pi}\int_{-\pi}^{\pi}\psi(t)^{2mn}\,dt
     \sim \frac{1}{2\sqrt{\pi s m n}}.
$$
Indeed $0<\psi(t)<1$ away from zero on this interval and $\log\psi(t)=-s t^2/2+O(t^4)$. Rescaling by $\sqrt{mn}$ and bounding the integrand by a Gaussian gives the formula as $mn\to\infty$. Hence $w_N\sim 1/(4\pi s m)$ uniformly over $N<am\le2N$. The formal $Z_N$ tends to $9\log(2)/(16\pi)$. This is the finite positive count regime.

For colors use [the formal polynomials from Trial 23](../jones-trial-23/formal.md), taking the product with the reflected polynomial at $t^{-1}$ to respect mirror symmetry of the single generator. Both its first and ordinary colors are one. The third color is $g(t)=f(t)f(t^{-1})$, where
$$
 f(t)=1+(t^6-1)(t^5-1)(t-1)^2(Q_3-Q_1)(Q_3-Q_2),\qquad Q_i=t^i+t^{-i}.
$$
Use $g^m$ for the powers. The [arithmetic check](checks.py) gives $\|g\|_2^2=254859$. By the integral inequality of [the proof](third.md), $E_N$ in the model has lower exponential rate at least $254859^{2/100}$. Thus the scalar estimates and these multiplication laws can all hold together while the desired upper bound fails.

The rows and the higher colors were assigned separately. The example says nothing about a relation imposed by their common geometric origin. Any estimate using actual satellite complexes, extra topological constraints, or an identity special to genuine units would need its own test.
