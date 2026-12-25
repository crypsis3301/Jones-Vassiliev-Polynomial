# Removing the factorial in the braid bound

This is a quantitative refinement of the [second proof](../02/forward.md), kept separate from the [frozen C2](../02/VERDICT.md). For width $n\ge2$, replace the outside multiplier $(d-1)!$ in $B_R$ by
$$
                    m=(d-1)(d-2).
$$
Here $d-1$ is the Catalan number of the width. This change applies to the entire propagation statement, including a fixed nonconstant target $F$.

Indeed the splitting curve $X$ still has degree $D$ over the $A$ line. But any ratio of two distinct eigenvalues is a function on an intermediate curve of degree at most $m$ over the line. Adjoin the first root of the characteristic polynomial of degree $d-1$, then the second root after dividing out the first linear factor. If one base is the extra $1$ only the first adjunction is needed. The ratio is nonconstant as in round 2. Taking the smooth projective model of the intermediate field, the pole degree there is at least one. Pullback of a divisor multiplies degree by the degree of the map, including ramification, giving
$$
              H_X(\lambda_i/\lambda_j)\ge D/m.
$$
Consequently the lower bound for $H(f_i)$ in the last step is $|s|D/m-4DC_R$. All upper estimates are unchanged and proportional to $D$. Cancel $D$ to get the claimed improvement.

**Check against the rank obstruction.** The [root-support argument](powers.md) also works with this smaller threshold. In its multiple-term case normalize by an eigenvalue term and use $|s|D/m-4DC_0$ as lower bound for another eigenvalue term. For $n\ge3$ there are $k\ge3$ terms including the target term. Off the two end fibers, the only zero or pole support comes from the $k-1$ coefficients, the Vandermonde determinant and the target. Count each of these once, giving
$$
              |S|\le D(2k C_0+1440+2)
                   \le D(8(k-1)C_0+2).
$$
The last inequality follows from $(6k-8)C_0\ge10\cdot180$. Thus the earlier upper estimate absorbs the extra roots at the original $R=0$. Independence of the eigenvalue terms used to justify minimality follows from the refined round-2 argument on these terms alone. Width two already has $(d-1)!=m=2$ and the original width-two argument applies. No condition on the multiplicity of a target root enters. Hence the stronger restriction also allows all the connected powers in this round.
