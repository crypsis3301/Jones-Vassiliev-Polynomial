# One exact index for repeated reflected pairs

Input ab17fb76 and [Trial 18](../jones-trial-18/RESULTS.md). Let **F** mean finite prime support for $a(K)=|\mathrm{Hom}(\pi_1Y_2(K),A_5)|$ on all nontrivial prime ordinary Jones units. By [transfer](transfer.md) this is equivalent to the same assertion on arbitrary units. I used the current transfer, matching, exact and explorer notes. The following is a conditional test from **one** successful index. It leaves **F** open.

## Statement

Take a two-string tangle $T$ of horizontal connectivity without circles. In horizontal composition write $I$ for straight wires, $E$ for a left and a right cap, $\delta=-A^2-A^{-2}$, and
```math
 [T]=fI+gE,\qquad h=f+\delta g.
```
Let $R$ be $T$ followed by reflection of $T$ in a vertical line with overpasses retained. Take any exterior diagram with $r\ge1$ marked two-wire slots, forming a knot $K_0$ on inserting straight wires. Use $K_n$ for the result of inserting $R^n$ in **every** slot. Write $s,d$ for the Laurent spans in $A$ of $f,h$. Both are nonzero polynomials. Indeed $h$ is the bracket of the closure by caps and $f(1)=\pm1$ by switching crossings to trivialize the horizontal tangle at $A=1$.

Form a polynomial in two formal variables by inserting $X(I-E/\delta)+YE/\delta$ in every slot, taking the closed bracket with unknot value one, multiplying by the writhe correction of $K_0$ and clearing denominators by $\delta^r$. Write it as
```math
                 \sum_{j=0}^r b_j X^jY^{r-j}.
```
Let $W$ be the width of the union of the $A$-exponent supports of all $b_j$ and $\delta^r$. This is computable solely from the exterior.

Suppose for **one** integer $m\ge1$ we have
```math
             V_{K_m}=1,\qquad m|s-d|>W .
```
Then the closure of $T$ by caps is a unit and **all** $K_n$ are units for $n\ge0$. Moreover under **F**
```math
                   a(K_n)=a(K_0)q^n\qquad(n\ge0)
```
for a positive integer $q$. Thus a violation, for example $a(K_0)a(K_2)\ne a(K_1)^2$, gives infinite prime support on exact prime units. The hypothesis does not require a second successful index or a cap-unit input.

## Leading degrees

The two displayed projectors are complementary. With star denoting $A\mapsto A^{-1}$ the eigenvalues of $R$ are $ff^*,hh^*$ of top degrees $s,d$. The writhe contribution of each reflected pair cancels for either relative orientation since both wires go through. Thus the exact hypothesis gives
```math
          \sum_j b_j (ff^*)^{mj}(hh^*)^{m(r-j)}=\delta^r .
```
The nonzero summands have strictly ordered top degrees in the order of $js+(r-j)d$ by the width bound. Any positive weight $js+(r-j)d$ is at least $|s-d|$ if the term uses the larger-span eigenvalue. Such a term would force the largest top degree to exceed that of $\delta^r$. Hence only the smaller-span eigenvalue occurs. But $b_0\ne0$, since it is a monomial times the all-cap link bracket, nonzero at $A=1$. Consequently $s>d$ and $b_j=0$ for every $j>0$. At $X=Y=1$ we get $b_0=\delta^r V_{K_0}$. Cancelling gives $V_{K_0}(hh^*)^{mr}=1$. Thus $h$ is a signed monomial, $hh^*=1$, and all the unit assertions follow. This uses the exact Laurent identity.

## Why no eigenvalue zero can hide the initial count

Here is a separate fact requiring only determinant one of the cap closure. The square coloring transfer matrix $M$ of $T$ on ordered pairs of $A_5$ colors is invertible over $\mathbb Q$. Use the notation of [transfer](transfer.md) with left pair $(1,l)$ and right pair $(z,lz)$, so $z\in C(l)$, the centralizer of $l$. Right translation decomposes $M$ into convolutions by $Q_l=\sum_z Q_l(z)z$ on the group, where $Q_l(z)$ counts extensions.

For $l\ne1$ put $p=\mathrm{ord}(l)$. Conjugation by $l$ preserves the prescribed boundary, since $C(l)$ is abelian. Modulo $p$ only extensions in $C(l)$ remain. This group is a vector space over $\mathbb F_p$ (cyclic of order three or five, or a four group). There is exactly one such extension for each fixed left input pair, with right outputs unspecified. Indeed in one scalar coordinate fixing the upper input zero leaves at least one dimension of solutions by counting arcs and crossing equations. The lower input map is injective since lower zero makes both right colors equal by the boundary product, giving a based coloring of the cap closure, trivial by determinant one. Hence it is bijective. Apply this coordinatewise. Thus $Q_l$ reduces to a single group element modulo $p$.

For $l=1$ all extensions close to based colorings of the cap closure. Every nonconstant one corresponds to a surjection by perfection and solvability of proper subgroups. Hence the automorphisms given by $S_5$ conjugation act freely on nonconstant extensions. For fixed $z$ the stabilizer has order $120,8,6,5$ at orders $1,2,3,5$ respectively. Thus modulo two $Q_1$ is either the identity or the identity plus the sum $C$ of all five-cycles, using transitivity under $S_5$. In $\mathbb F_2[A_5]$ we have $C^2=0$. This exact check gives the coefficients in the integral square at each order:

~~~python
from itertools import permutations
from collections import Counter
G = [p for p in permutations(range(5))
     if sum(a>b for i,a in enumerate(p) for b in p[i+1:])%2==0]
def fixed(p): return sum(i==j for i,j in enumerate(p))
C = [p for p in G if fixed(p)==0]
Z = Counter(tuple(x[j] for j in y) for x in C for y in C)
assert Counter((fixed(p),Z[p]) for p in G)=={
    (5,24):1, (1,8):15, (2,12):20, (0,8):24}
~~~

All blocks are therefore invertible over the rationals. The group calculation above was run by direct enumeration.

## Finite test and limitation

Reflection transposes $M$, so $R$ has a symmetric positive definite integral transfer matrix. Contracting the tensor product over slots against the fixed exterior coloring table, divided by 60 for basing, expresses $a(K_n)$ as a sum of at most $N=3600^r$ distinct positive algebraic bases to the $n$th power, including at $n=0$. Under **F** the [finite-rank equation argument](transfer.md) allows just one surviving base. It is rational by consecutive counts and integral because all counts are integers for arbitrarily large $n$. Comparison with $a(K_0)(a(K_1)/a(K_0))^n$ at $0\le n\le N$ suffices by Vandermonde invertibility on at most $N+1$ bases. In practice the first three counts can already witness failure.

For a check on the scope, if the exterior polynomial were independent of the through variables even when varied **separately**, each partial substitution leaves the complementary two-string tangle proportional to the cap matching by pairing with the two projectors. Its scalar is a signed monomial by the straight closure. Under the nonempty finite-support hypothesis [matching](matching.md) then factors the count at every slot, giving just $a(K_0)a(\mathrm{cap}(T))^{2rn}$. In particular the one-slot case supplies no new interaction. For two slots the separately variable polynomial after setting both cap eigenvalues to one can instead be $\delta^2+c(X_1-X_2)$ by multiaffinity and diagonal constancy. A useful search should require $c\ne0$ or the higher-slot analogue. No such exterior exhibiting a count discrepancy was obtained. A general unit need not be known to admit reflected repetitions with this degree gap, and the scalar on isolated units remains unrestricted.
