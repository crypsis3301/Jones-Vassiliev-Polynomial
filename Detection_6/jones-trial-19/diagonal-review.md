# Verification of simultaneous substitutions

**Verdict.** I verified [diagonal.md](diagonal.md), including the conditional factorization at index one and the reduction for reflected repetitions. I used baseline ab17fb76 and the assigned notes [strategy](strategy.md), [transfer](transfer.md), [global](global.md) and [exact-review](exact-review.md). The original question asks whether finitely many rational primes divide the numbers $a(P)=|\mathrm{Hom}(\pi_1Y_2(P),A_5)|$ collectively for all nontrivial prime classical knots with normalized ordinary $V_P=1$. The theorem restricts potential counterexamples but leaves this question open.

## Exact units and the rank test

Let $p=I-E/\delta$ and $q=E/\delta$. Since $E^2=\delta E$, these are complementary orthogonal idempotents. The bracket of $T$ is $fp+hq$ with $h=f+\delta g$ its cap bracket. Consequently the closed bracket of $J(T)$ is $h^k$ times the bracket of $K_0$ by the diagonal hypothesis alone. Connectivity gives a knot, and the normalized Jones monomial is one by its value and derivative at one. Identical products in the slots work by multiplying both eigenvalues. In particular each cap closure of a product is a connected sum by the twice-punctured separating sphere.

For $s\ge2$ distinct positive bases with nonzero coefficients, division by the count gives distinct tuples at distinct indices by the ratio of the first two coordinates. Every nonempty subsum is eventually nonzero by dominance. For the first $N$ indices the tuple group has rank at most the rank of the counts plus one. Thus [Evertse, Schlickewei and Schmidt, Theorem 1.1](https://arxiv.org/pdf/math/0409604#page=2) gives a lower bound $(6s)^{-3s}\log(N-O(1))-2$ on that count rank. Every prime knot summand is an exact unit by Jones span and normalization. Its crossing number is $O(N)$ by [Lackenby, Theorem 1.1](https://arxiv.org/pdf/0805.4706#page=1) for diagrams costing $O(n+1)$. Multiplicativity and taking $N$ proportional to $X$ therefore contradict **L**, the vanishing lower limit of $r(X)/\log X$. The argument applies to either parity, and uses no uniform bound on $s$ over different exteriors.

## Independent probe calculation

I ran the enumeration in [diagonal.md](diagonal.md) and separately used the following block action. A doubled positive crossing takes $X=(x,y)$ over $Y=(a,b)$ to
```math
  ((L a R,L b R),X),\qquad L=xy^{-1},\quad R=y^{-1}x.
```
Indeed each undercolor $u$ first passes under $y$ and then $x$, becoming $x(yu^{-1}y)^{-1}x$. The compensating braid acts trivially on colors. One ordinary positive crossing on $(x,y)$ simultaneously left multiplies by $xy^{-1}$ and preserves that ratio, and $A_5$ has exponent 30. The fifteen blackboard turns require minus thirty half twists, as claimed. Closing the second doubled strand strandwise cuts the two-braid knot open on its first strand. The remaining two parallel arcs with end caps bound the embedded strip over that interval, even with the framing twists.

Right translation and conjugation by $S_5$ reduce the input to one $(h,1)$ for each order. The order of $h$ agrees with that of the inverse ratio used in the statement. This independent code gave $1,169,169,121$ in order and every accepted output equaled its input.

~~~python
from itertools import permutations, product
e = tuple(range(5))
G = [p for p in permutations(e)
     if sum(x>y for i,x in enumerate(p) for y in p[i+1:])%2==0]
def mul(a,b): return tuple(a[j] for j in b)
def inv(a): return tuple(a.index(j) for j in e)
def cross(X,Y):
    x,y = X
    l,r = mul(x,inv(y)),mul(inv(y),x)
    return tuple(mul(l,mul(a,r)) for a in Y),X
for h in [e,(1,0,3,2,4),(1,2,0,3,4),(1,2,3,4,0)]:
    count = 0
    for v in product(G,repeat=2):
        X,Y = (h,e),v
        for _ in range(15): X,Y = cross(X,Y)
        if Y==v:
            assert X==(h,e)
            count += 1
    print(h,count)
~~~

Removing probes therefore maps based colorings onto those of the unprobed knot, with fiber sizes exactly the products of powers asserted there. The constant coloring forces base one. An unequal pair forces a larger base without cancellation. Under **L** this proves input equality for every coloring, including on straight insertion. Boundary meridian products agree on the two sides, so equal inputs force equal outputs. Right translation allows any exterior base choice.

## Both parities and index zero

For equal input the output is an equal pair. Based colorings across caps give the row sum $D=a(C_0(T))$. Every nonconstant such coloring gives a surjection since the kernel group of the branched covering description is perfect and all proper subgroups of $A_5$ are solvable. Equivariance of the based correspondence implies that $S_5$ acts freely on these colorings, as the centralizer of $A_5$ is trivial. At fixed output $z$ the stabilizer orders are $120,8,6,5$ in increasing element order. Adding the constant coloring shows that $Q_1$ modulo two is $1$ or $1+C$ with $C$ the sum of five-cycles. I reran the [strategy](strategy.md) calculation of the coefficients of $C^2$, obtaining $24,8,12,8$, all even. Thus the equal-pair matrix is invertible over the rationals. This particular block suffices.

The support either is trivial, giving $D$ times the identity, or generates $A_5$ by normality. In the latter case the matrix is symmetric by inversion symmetry under $S_5$, irreducible, and has positive diagonal. If $M$ is this matrix, the count is the contraction of $(M^n)^{\otimes k}$ against the same exterior table for all $n\ge0$. The probe on the straight tangle justifies this at zero. The simple dominant eigenvalue $D$ has projection with entries $1/60$, so the leading term is $cD^{kn}$ with $c>0$. Every other eigenvalue product has strictly smaller absolute value. All products are nonzero, which prevents a term supported only at zero. At $n=2j$ and $n=2j+1$ the dominant coefficients in $j$ are respectively $c$ and $cD^k$ on base $D^{2k}$. Grouping equal squared bases and applying the rank test leaves exactly these terms. Setting $j=0$ identifies $c=a(K_0)$ and proves the desired factorization.

## Descent and a further consequence

The leading-degree comparison in [strategy](strategy.md) kills every term using the larger-span eigenvalue. The all-cap coefficient is nonzero at $A=1$, so the smaller span is the cap span. The surviving product equals one after normalization, forcing both the straight unit and the signed monomial cap bracket. This gives precisely diagonal constancy. Reflection preserves the cap count, hence the factor $a(C_0(T))^{2mk}$.

For the strict crossing test one can mark only the initial $T$ of each $(T\bar T)^m$, absorbing the common suffix $S$ into the exterior. This covers even one slot with no exterior crossings. Writing $[S]=f_Sp+h_Sq$, the new substitution into the old slots is $h_S((Xf_S/h_S)p+q)$. Diagonal constancy persists after normalization at $X=1$. The new straight closure saves $k$ copies of $T$, and the individual cap closure costs only one copy out of at least two. Both are strictly cheaper when $T$ has a crossing. Thus under **L** either available reduction carries every prime divisor to a cheaper unit. Combined with the disk reduction of [global.md](global.md), induction proves the claimed equivalence. The unresolved conditions are **L** itself and finite support for units admitting diagrams with neither reduction.

There is also a check on the exterior alone. Setting $X=0$ and then $A=1$ shows that the all-cap link has $k+1$ components, since the absolute bracket of an $h$-component link at one is $2^{h-1}$. Under **L**, if any exact unit has a nonconstant coloring, the all-cap link has exactly $60^k a(K_0)$ colorings based at a fixed exterior arc. Indeed choose two short segments of distinct colors on that unit. By pulling overpassing fingers they can be placed side by side with opposite orientations, retaining their colors. Regard these two arcs as side caps and their complement as a horizontal tangle, choosing the boundary parametrization to put the two connecting strands straight across. Its cap closure is the given unit and $Q_1$ has nonidentity support after basing at the first cap. For this tangle the coefficient $c$ above is exactly the sum of the restricted exterior table divided by $60^k$. That sum counts the based all-cap colorings, and $c=a(K_0)$.
