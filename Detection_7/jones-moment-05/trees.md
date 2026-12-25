# Upper rank via plane spanning trees

Claim. For every connected plane multigraph G with m edges one has τ(G) ≤ [sqrt(27/8) exp(−1/81)]^m < 1.815^m (for m>0), hence the same bound on reduced Khovanov rank through crossing cost m of any classical knot, by its spanning tree bound. No unit hypothesis is needed. No claim of priority. Goal is multiplicity of torsion bars in general and for Jones units. Kenyon's conjectural constant is exp(2 Catalan/π).

Reduction. Loops, bridges, cut vertices reduce by factoring on blocks. For a 2-connected loopless bridgeless block with at least two edges its dual also has that property (duality of connected graphic matroids or elementary face cycles). Pure cycles and parallel bundles have τ=m and can be checked directly. On either side distinct oriented face boundaries viewed as cyclic edge paths including both senses of traversal per face are then distinct simple cycles. Two different faces have the same boundary only in a pure cycle. Distinguish parallel edges.

Exact formula. Root the graph at o. Write x_ij for a message on each directed edge e=ij, keeping its identity. Set x_oj=0. For i≠o iterate from zero
 x_ij=1/(d_i−sum_{f=ki, f≠bar e} x_ki).
The iterates increase to a solution in [0,1], with all x<1 by following a path to the root avoiding e in the bridgeless graph. Put s_i=d_i−sum x_ki, positive off the root since x_ij s_i=1−x_ij x_ji. Write p_ij=x_ij(1−x_ji)/(1−x_ij x_ji), so that p_oj=0, sum_{e outgoing i} p_ij=1 for i≠o and x_ij=p_ij/(1−p_ji). For an edge write p=p_ij, b=p_ji, r=1−p−b=(1−x_ij)(1−x_ji)/(1−x_ij x_ji)>0.
Let B_{ij,jk}=x_jk for nonbacktracking steps, zero otherwise. B is similar to a substochastic matrix by diagonal v_ij=1−p_ji, since x_jk v_jk=p_jk. There is positive escape from every row to a zero row (head at root, path avoiding arrival edge). Thus spectral radius is <1.
The elementary Bass determinant formula gives
 det(I−B)=prod_e (1−x_ij x_ji) τ(G)/prod_{i≠o} s_i.
Indeed factor the immediate reversal blocks I+JX where J is reversal and X is the diagonal of x, then use det(I−UV)=det(I−VU) for the remaining directed incidence product. The vertex matrix has diagonal 1+sum_j x_ij x_ji/(1−x_ij x_ji), off-diagonal −sum_e x_ij/(1−x_ij x_ji). Its root row is the coordinate row, minor is the reduced Laplacian scaled by 1/s_i. Matrix tree gives the formula.
Write g(p)=−p log p+(1−p)log(1−p) with continuity at endpoints. Then
 log τ = sum_e F(p,b) − sum_{j≥1} tr(B^j)/j,    F=g(p)+g(b)−r log r.
Indeed distribute each log s_i with weights p_ij and use p_ij s_i=1−x_ji off root, 1−p_ij=(1−x_ij)/(1−x_ij x_ji). The trace terms include at least 2 prod_{e in f} z_e per face f by AM-GM, with z_e=sqrt[p b/((1−p)(1−b))], from its two oriented cycles.

Tangent inequality. Write F0=F(1/4,1/4)=log(27/8)/2, c=2/81, a=(16/3)c=32/243,
 f(p)=g(1/4)+(g'(1/4)−a)(p−1/4)−g(p),
 D(r)=r log(2r)−r+1/2, A(p,b)=f(p)+f(b)+D(r).
Then A=F0+(log(8/3)−1−a)(p+b−1/2)−F(p,b). Applied on G and dual the linear terms cancel since ∑(p+b)=v−1 and v+v*=m+2 by Euler.
For a face of length l>=2,
 (1/2)sum A + 2 prod z ≥ c(1+(4−l)log 3).
Indeed if all incidences have p≥1/100, then A+2c log(3z) ≥0 per edge. To see this, f(p)+c log(3p/(1−p))≥0 on [1/100,9/10], by differentiating twice. Its second derivative is (1−2p)(p(1−p)−c)/(p²(1−p)²). On the middle convex interval derivative vanishes at 1/4; on [1/2,.9] and [.01,smaller root] concavity reduces to endpoints. For p>.9, D(r)≥D(.1)>.23, f(p)≥f(1)>−.213 by concavity on [1/2,1], and log term is positive. Apply exp(t)≥1+t about prod z=3^{-4}. In all cases A≥−.01 and if either p or b <.01 then A≥.19. For these estimates f≥−.005 on [0,.8] by convexity on [0,.5], tangent at .31 and concavity on [.5,.8]. For p in [.8,.9] use f(p)≥−.032 and D(r)≥D(.2)>.116, and for p>.9 use D(r)>.23 as above; f≥.204 on [0,.01]. Thus one small incidence gives (1/2)sum A≥.1−.005l which dominates the claim for l≥2 even without product term.
Sum over faces of both graphs (m+2 faces total, total length 4m), using each edge twice. Then 2 log τ ≤2m F0−c(m+2+8log 3), proving the claim.

Check decimal tangent precisely, and compare best known results. Clinical distinction between a global rank bound with no unity and an actual subexponential estimate on units.
