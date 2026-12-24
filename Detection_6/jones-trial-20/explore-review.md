# Independent review of the signed tensor identity

I checked [explore.md](explore.md) against the supplied baseline ab17fb76 and [Trial 19](../jones-trial-19/RESULTS.md), including its [first pattern](../jones-trial-19/exact.md) and [independent calculation](../jones-trial-19/exact-review.md). **The theorem and characteristic-zero implication are valid.** For infinitely many primes $p$, chosen before $d$, the tensor $1^{\otimes d}$ is in the rational span of $V_K^{\otimes d}$ for actual Alexander-trivial knots with $p\mid a(K)$ and $V_K$ nonconstant. The proof uses composite knots and signed coefficients. Finite support for $a(K)=|\mathrm{Hom}(\pi_1\Sigma_2(K),A_5)|$ on knots with $V_K=1$ remains open.

**Scope edit.** To dispense even with the ribbon twist formula in the evaluation of the fixed trefoil, use the direct bracket calculation below in place of the channel eigenvalue argument. The eigenvalues in the note agree up to inversion and a common scalar. No mathematical fix to the theorem is needed. One can also replace “containing all divisors” in the opening by “containing all prime divisors.” The argument needs none of Trial 19's changes of twist index, rank estimates or prime-satellite results.

## Reconstructing the first pattern

I reran `example_counts`, `polynomial`, `tensor` and `double` in [Trial 19's checks](../jones-trial-19/check.py) and the code of both pattern notes relevant to this calculation. In the six-strand diagram the word $(2,5,-1,-4,-1,-3,-3,2)$ sends the inputs into zero-based order $(0,1,2,5,3,4)$. The pair at positions 3 and 4 in one-based numbering thus has opposite orientations. With the trivial companion, inverse words cancel and the caps and cups form one circle. Zero winding and the satellite Alexander formula give $\Delta=1$ for every companion used here.

Put $u=A^{-2}$, $t=u^2$, $\delta=-u-u^{-1}$. With cap matching $I=(12)(34)(56)$, cup matching $J=(16)(23)(45)$ and word action $W$ by $1+u^{\pm1}E_i$, I recovered
```math
 \delta^2c=\langle J|W^{-1}(\delta^2-\delta E_3)W|I\rangle
```
with coefficient list $(-1,1,-1,0,1,-2,2,-2,1,0,-1,2,-1,1)$ from $t^{-6}$ through $t^7$. The closing evaluation divides the ordinary loop trace by $\delta$. In the two-strand bracket the cap projector $E/\delta$ is unchanged by the zero-framed parallel, since joining its strands gives the boundary of a strip. On $1-E/\delta$ the scalar is the projected closure divided by $\delta^2-1=[3]$. These are orthogonal idempotents in the two-dimensional algebra. Stacking long knots multiplies the scalars. The framing of a square knot made of the two mirror blackboard diagrams is zero, so $F_n=1+c(f^n-1)$.

For the group count, the orbifold group obtained by killing meridian squares is $\pi_1\Sigma_2(K)\rtimes C_2$ with section the chosen meridian. A homomorphism of the kernel to $A_5$ and its conjugate by that meridian give the two coordinates of a unique map to $(A_5\times A_5)\rtimes C_2$ taking the section to the swap. Conjugates of the swap are $(x,x^{-1})s$, so based colorings count homomorphisms exactly. The positive crossing update on colors is $(x,y)\mapsto(xy^{-1}x,x)$.

I also ran the last block of [exact-review.md](../jones-trial-19/exact-review.md) with the word replaced by `W=change([2,1,3,2]*3,s)`. This uses the two uncorrected mirror diagrams together. The right pair is closed individually. Simultaneous right multiplication reduces the other input to $(h,1)$, $h=xy^{-1}$. For each $h$ and all $60^2$ right inputs, the successful outputs are common left shifts by $h^j$. For orders 1, 2, 3 the shift is zero with multiplicities $1,25,49$. At order five the two generating functions are
```math
 z+10+25z^{-1},\qquad z^{-1}+10+25z.
```
The output ratio remains $h$ and their product is $(26+5z+5z^{-1})^2$. In the first exterior there is exactly one solution at order one, 24 at order five with shift 3, and no others. Symmetry between shifts 2 and 3 in the product gives precisely the stated $a_n$.

## Independent bracket evaluation of the fixed companion

For the same doubled diagram, drop the scalar $A^{12}$ of the crossings, which cancels with its mirror. Close the doubled braid with $1-E_1/\delta$ on the first pair. The projected trace is $t^9B(t^{-1})$ by the following integer calculation. The mirror trace is obtained by inverting $t$. Dividing each by $[3]$ gives the asserted product $f$. The code records a pairing, a power of $u$ and a power of $\delta$. Top endpoints are $0,\ldots,3$, bottom endpoints $4,\ldots,7$. Closing joins each top endpoint to its corresponding bottom endpoint. The initial extra factor $\delta$ is removed after closing.

~~~python
from collections import defaultdict
from math import comb

def join(p,i):
    j=i+1
    a,b=p[i],p[j]
    if a==j:
        return p,1
    q=list(p)
    q[i],q[j],q[a],q[b]=j,i,b,a
    return tuple(q),0

def loops(p):
    seen=set()
    count=0
    for a in range(8):
        if a in seen:
            continue
        count+=1
        while a not in seen:
            seen.update((a,p[a]))
            a=(p[a]+4)%8
    return count

I=(4,5,6,7,0,1,2,3)
X={(I,0,1):1,(join(I,4)[0],0,0):-1}
for i in [2,1,3,2]*3:
    Y=defaultdict(int,X)
    for (p,k,l),v in X.items():
        q,m=join(p,3+i)
        Y[q,k+1,l+m]+=v
    X=Y
trace=defaultdict(int)
for (p,k,l),v in X.items():
    h=l+loops(p)-1
    for i in range(h+1):
        trace[k+h-2*i]+=v*(-1)**h*comb(h,i)
assert {k:v for k,v in trace.items() if v} == {
    -4:1,-2:1,0:1,2:1,4:1,10:-1,12:-1,14:-1,18:1}
~~~

## Root avoidance and arithmetic

Direct division gives $B/(1+t+t^2)=1-t-t^2+t^3-t^4+t^6+t^9$. Thus $f$ is Laurent with extreme exponents $\pm9$ and both extreme coefficients one. The asymptotics of $c$ are $t^6$ at infinity and $-t^{-5}$ at zero. Hence $F_n$ has extreme exponents $9n+6,-9n-5$, so even after products with mirrors the spans are strictly positive. At $-1$ the determinant gives $|F_n(-1)|=1$. The coefficient list of $t^6(Dc-D)$ reduces modulo two to precisely the bit mask in the note. I reran both binary gcd checks. Monicity makes this sufficient by Gauss's lemma, including at any possible cancelled zeros of $B$. No root of $F_n$ has $f=0$ or $c=0$.

For $g=1-1/c$, the valuation at infinity of $f^a g^b$ is $-9a$, and $g$ is nonconstant. This rules out every nontrivial constant monomial relation. A rational polynomial relation $W(f,g)=0$ exists because $\mathbb Q(t)$ has transcendence degree one. At a simultaneous torsion value of order $N$, all conjugates indexed by $(\mathbb Z/N)^\times$ vanish. Reduction onto $(\mathbb Z/m)^\times$ for each $m\mid N$ is surjective by prime-power decomposition. Averaging the absolute square therefore gives the diagonal sum $D_0=\sum w_i^2$ and the off-diagonal terms in the note. At least one pair satisfies
```math
 \varphi(m)\le \sum_{i\ne j}|w_iw_j|/D_0,
```
since otherwise the off-diagonal sum has magnitude less than $D_0$. This bounds $m$ and leaves only finitely many nonconstant rational equations with finite fibers. Take $L=1$ if the torsion list is empty, otherwise use the lcm of the $f$ orders. At a root of $F_n$ with $L\mid n$, the equality $g=f^n$ precludes torsion of $f$ since it would give $F_n=1$. Two such indices sharing a root would force torsion by division.

For the count, the integer coefficient is positive and $a_n\equiv1\bmod 2,3,5$ since $Q\equiv1\bmod5$. For $q>5$, fifth roots are distinct in $\mathbb F_{q^4}$ and $Q(1)=36$. At a missing pair, $25(X^2+X-1)=676-130-25=521$ after substituting $X=-26/5$. The inverse-square sum of that pair is $X^2-2=-1-X=21/5$. Thus $25a_n=25-24\cdot21=-479$ in the exceptional field, nonzero modulo 521. All other fields in the avoidance list give $a_n=1$. The simultaneous positive multiple $n_0$ therefore supplies a prime $p>5$ outside any prescribed finite set. Progression by $L(p^4-1)$ retains all five evaluations including zeros, so retains divisibility by $p$. Each chosen $F_n$ excludes only finitely many further indices through its roots and their inverses. This proves the needed selection for arbitrarily large $d$ at the same $p$.

## Elimination and scope

The reciprocal polynomials $G_i$ descend to $P_i$ by the recurrence for $t^k+t^{-k}$ in $t+t^{-1}$. Every complex argument lifts via $t^2-xt+1=0$, preserving disjointness of root sets. The sign $(-1)^{dr_i}$ in $H_i$ changes every $\alpha-x_j$ into $x_j-\alpha$, so specialization is exact. Rationality follows from symmetry in roots with multiplicities.

Here is an elementary check of the homogeneous ideal step with an explicit bound. Take $M=1+\sum_i(r_i-1)$. In a degree-$M$ monomial, expand one coordinate factor in the basis of linear forms $R_y(\alpha_i)$, choosing the first unused root in each of the $d+1$ lists. These forms are independent by the Vandermonde determinant because different lists share no roots. In each branch consume the factor chosen in that branch, keeping separate indices for repeated roots. Repeat with the next coordinate until one list is exhausted. By $M$ steps some list must be exhausted, hence each term contains a whole $H_i$ up to a nonzero scalar. This proves membership with homogeneous multipliers over $\mathbb C$. The coefficient equations are rational linear equations, so elimination gives rational solutions.

Multiplying each degree-$(M-r_i)$ multiplier by $y_0^{r_i}$ preserves it on $y_0=1$ and makes it a constant row applied to $v$. The row for $y_0^M$ ensures $v$ has a unit entry there. Multiplication by the adjugate now gives the determinant identity as a polynomial on that affine chart. As a formal polynomial in variables replacing the $H_i$, the determinant has constant term one. All other terms specialize to nonempty products. Each product is a single diagonal tensor by taking the same connected sum in every variable. Branched covers of connected sums give free products on fundamental groups, mirror preserves the count, and Alexander polynomials multiply. Positive spans add, so none of these knots is a Jones unit.

Setting all variables to one gives $\sum b_i=1$. Setting just some to one yields every lower tensor degree for the same coefficients. Consequently any characteristic-zero coefficient polynomial vanishing throughout this divisibility class vanishes at one, even if each equation has its own finite degree. This does not rule out a prime-knot-only restriction, an exact-count restriction, inequalities or a characteristic-$p$ test. No implication from the signed equality to a single unit has been established.
