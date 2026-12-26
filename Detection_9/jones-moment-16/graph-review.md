# Review of the checkerboard constraint

**Verdict.** The proof and both numerical examples in [constraint.md](constraint.md) check out. The genus bound meets [selection item 1](selection.md) as a necessary restriction on **every diagram** of any classical Jones unit. It uses only determinant one and the second logarithmic derivative at $-1$. The mirror pair shows that the two tests $V(-1)=1$ and $V'(-1)=0$ together do not imply the bound. The same pair already fails [C0](../../Detection_7/jones-trial-25/BASELINE.md). There is no verified exclusion from the [frozen class](target.md), improvement in the minimum crossing or reduced mod-two Khovanov rank thresholds, or change in the number of oriented prime exceptions through $N$ crossings.

I read the target, selection criteria and the proposed proof before checking overlaps at the stated baseline `9886e08473f894aaa4a4941c458e15037a510631` plus Notes 08–15. The spectral argument below derives the bound independently. I also checked the transfer-current proof and tested the effect of adding removable crossings.

## Recovering the estimate

Use the notation of the proposal and let $W=Q-b^2$. Write
$$
 \kappa=\left.(t\partial_t)^2\log V_K(t)\right|_{t=-1}.
$$
The plane Euler count gives $1+u+v$ boundary components, including one for each isolated vertex. At $A^2=i e^h$ the relative weight is $i^{|S|}\prod_{e\in S}s_e$ times $e^{hm(S)}$, and each extra circle gives $-2i\sinh h$. Dividing out $i^{r(E)}$ yields exactly $F$ in the proposal since $|S|-r(E)=v-u$. The omitted monomials have zero second logarithmic derivative. Since $t=-e^{-2h}$, the two derivatives of $F$ give
$$
 4\kappa=[m^2]_0+4c+8e_2-(\mu+2b)^2
          =[m^2]_0-\mu^2+4W.
$$
This formula holds even when unity fails, provided $D\ne0$. Also $|D|=|V_K(-1)|$. Connectivity of the diagram makes the reduced incidence matrix full row rank. The all-$A$ and all-$B$ spanning subgraphs are precisely the two sign classes, so their boundary counts in $(2+|E|-s_A-s_B)/2$ give $g=r(E_+)+r(E_-)-r(E)$.

Let $U=BB^t$ and $C=U^{-1/2}B_-B_-^tU^{-1/2}$. Cauchy–Binet gives $\det U=\tau$. Both $C$ and $I-C$ are positive semidefinite. The number of eigenvalues $x$ of $C$ in $(0,1)$ counted with multiplicity is $\operatorname{rank}C+\operatorname{rank}(I-C)-r(E)=g$. The signed tree generating function is
$$
 T(h)=\det(e^h B_+B_+^t-e^{-h}B_-B_-^t)
     =\tau\prod_x((1-x)e^h-xe^{-h}).
$$
Thus $D=T(0)$ rules out $x=1/2$. Put $z_x=(1-2x)^{-2}$. Differentiating the factors gives
$$
 [m^2]_0-\mu^2=(\log T)''(0)=\sum_x(1-z_x),\qquad
 \prod_x z_x=\tau^2/D^2,\qquad
 W=\kappa+\frac14\sum_x(z_x-1).
$$
Only the $g$ interior eigenvalues contribute. At $|D|=1$, $\kappa=0$, arithmetic–geometric mean gives (1), with equality when the active $z_x$ agree. For $g=0$ the empty product forces $\tau=1$ and $W=0$. This covers zero crossings using empty matrices as well.

## Checks on the transfer-current proof

Jacobi differentiation of the same determinant at zero uses $L'=BB^t$ and $L''=L$, giving $r(E)-\operatorname{tr}H^2$ for the tree cumulant. As $H\Sigma H=H$ and $\operatorname{tr}H\Sigma=r(E)$, the difference $\operatorname{tr}H^2-\operatorname{tr}(H\Sigma H\Sigma)$ counts each opposite-sign pair with weight $4H_{ij}^2$. In particular
$$
 W=\kappa+\|X\|_F^2.
$$
The diagonal equation $p_i=\sum_j s_i s_j H_{ij}^2$ summed over $i$ gives (3) at $\kappa=0$. Differentiating the log determinant in a single weight and multiplying by that weight gives the signed tree fraction $p_i$. All entries are integral when $|D|=1$, so $p_i(p_i-1)\ge0$.

The kernel of $B_+^t L^{-1}$ in the ambient reduced vertex space is $L\ker B_+^t$. For $y\in\ker B_+^t$, $Ly=-B_-B_-^t y$ lies in $\operatorname{im} B_-$. Restricting the domain to this image retains the entire kernel. Thus $\operatorname{rank}X=g$. The determinant lemma applied to $U=L+2B_-B_-^t$ gives $\tau/D=\det(I+2H_{--})$. The negative block of $H\Sigma H=H$ gives $X^tX=H_{--}+H_{--}^2$. Squaring the determinant yields $\tau^2/D^2=\det(I+4X^tX)$.

For $|D|=1$ the coefficient of $4^j$ in this minor expansion is a sum of squares $M_j$ of integral minors. A fixed independent set of $g$ rows gives at least one nonzero minor for each of its $\binom gj$ subsets of size $j$. Summing these bounds for $j\ge2$ proves the upper bound when $\kappa=0$. Including $j=1$ gives $\tau^2\ge5^g$ at determinant one. All calculations allow loops, bridges, parallel edges and either coloring.

**The congruence is automatic at determinant one.** For any knot, $V(1)=1$ and $V'(1)=0$, so $V(-1)\equiv1\pmod4$. Hence determinant one gives $V(-1)=1$ and $V-1=(t-1)^2(t+1)R(t)$ with $R$ integral Laurent. Substitution gives
$$
 \kappa=-12R(-1)+8R'(-1)-16R(-1)^2\equiv0\pmod4.
$$
The determinant expansion therefore gives $W\equiv(\tau^2-1)/4\pmod4$ even if $\kappa\ne0$.

## Numerical reproduction

Run `python3 -IB jones-moment-16/graphcheck.py` at the project root. [The checker](graphcheck.py) enumerates subsets of labelled edges and computes their ranks by merging vertex classes. It enumerates all $2^{12}$ states on the triangle. For the larger graphs only $u+v\le2$ is needed, which forces $|S|\le |V|+1$. The odd tree count suffices for a knot because at $A=1$ modulo two a switch leaves the bracket unchanged, and among unlinks only the one-component unlink gives one.

| Diagram | $D$ | $\mu$ | $[m^2]_0$ | $b$ | $c$ | $e_2$ | $Q$ | $g$ | $\tau$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Triangle | 1 | 42 | 84 | −4 | 140 | −44 | 220 | 1 | 41 |
| Joined to mirror | 1 | 0 | −3360 | 0 | 616 | −104 | 408 | 2 | 1681 |
| Mirror pair with three removable crossings | 1 | 3 | −3359 | −2 | 618 | −105 | 414 | 3 | 5043 |

The first two lower bounds for $Q$ are $436$ and $840$. Under mirroring the sign change in $a(S)$ is $(-1)^{|S|}=(-1)^{u+v}$ on this rank-two graph, confirming the proposed join arithmetic. Summing the full triangle bracket after removing its common separating monomial gives
$$
 P(A)=A^{-8}+1-A^{16}+A^{20}-A^{24}.
$$
For the mirror pair the writhe and common monomials cancel, leaving $V(t)=P(A)P(A^{-1})$ at $t=A^{-4}$. Its value, first derivative and second derivative at $-1$ are $1,0,-432$. At $1$ they are $1,0,-144$. The latter second derivative already violates C0. The sum of coefficients in degrees divisible by ten is $5$, also incompatible with unity at every tenth root.

## A limitation from removable crossings

**Every determinant-one knot has diagrams passing both bounds and the congruence.** In a one-vertex join, deleting the shared vertex makes the two reduced Laplacians block diagonal. Thus $g$ adds, $\tau$ multiplies and $\|X\|_F^2$ adds. Connected sum multiplies Jones polynomials, so $\kappa$ and hence $W$ add as well.

Use two vertices with $2m+1$ parallel edges, $m\ge1$, alternating checkerboard signs beginning and ending positive. Adjacent opposite pairs cancel by Reidemeister II and the remaining curl is removable. This unknot diagram has $g=1$, $D=1$, $\tau=2m+1$, $W=m(m+1)$. Join it to any fixed determinant-one diagram with $g>0$. Then $\tau^2\ge5^g$ ensures $\tau\ge3$. The new lower bound for $W$ grows as $O(m^{2/(g+1)})$, the new $W$ is $m^2+O(m)$ and the upper bound is $\tau^2m^2+O(m)$. Both inequalities hold strictly for all sufficiently large $m$. If the starting genus is zero, first add the $m=1$ summand. For the mirror pair above, just one $m=1$ addition already gives $W=410$ and passes both tests. Consequently the same knot can fail or pass depending on the diagram. A single violating diagram suffices to obstruct unity.

## Comparison and stopping point

[Detection 4](../../Detection_4/jones-face-tests.tex) uses signed checkerboard determinants and separating two-forests. [Trial 11](../../Detection_5/jones-trial-11/explorer.md) develops the first derivative and exhibits large diagonal currents on the unknot. [Trial 13](../../Detection_5/jones-trial-13/extreme.md) already identifies the dimension of the intersection of the two incidence spans with $g$ in its binary boundary argument. [Trial 21](../../Detection_7/jones-trial-21/strategy.md) uses binary tree covariance to constrain cancellation pairings. [Note 08](../jones-moment-08/fresh.md) asks for the second-order control of integral currents, and [Note 12](../jones-moment-12/joint.md) shows how large they can be on every crossing. The step beyond these arguments is the explicit estimate of the two- and three-circle statistic using $g$ and $\tau$ through the mixed real current spectrum. This is a project comparison only.

The proof uses no Jones information beyond the stated derivatives and determinant. In particular any knot matching that data satisfies all the displayed tests on every diagram. To advance detection via this approach one would need, for example, a reason a hypothetical minimum nontrivial unit must have a diagram violating a bound. The removable-crossing construction excludes an argument requiring failure on arbitrary presentations. The review leaves ordinary Jones detection and finiteness of prime exceptions open.
