# A fixed group defeats target-dependent 2-adic precision

The question at [ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76) is whether only finitely many nontrivial prime classical knots in the three-sphere have normalized ordinary Jones polynomial one. The exact question remains open.

The [Trial 17 criterion](../jones-trial-17/RESULTS.md) and the [perfect target](perfect.md) and [double cover](double.md) arguments narrow the groups needed in an equivalent rank bound. The [simultaneous examples](simultaneous.md) show that one nonconstant fiber can pass many tests, with large rank as the target varies. They have bounded counts for each fixed target. The [Laurent congruence examples](skein.md) also initially allow the target to depend on the precision. Here one small target works at **every** precision, even for unbounded rank at that fixed target.

## Claim

Fix $G=A_5$ and write $a(K)=|\mathrm{Hom}(\pi_1Y_2(K),G)|$. For each $r\ge1$, on the nontrivial prime knots with
```math
 \Delta_K=1,\qquad V_K-1\in 2^r(t-1)^5\mathbb Z[t^{\pm1}],
```
the multiplicative rank of $a(K)$ is infinite, even deleting all primes in any fixed finite list. In particular allowing $r$ to depend on $G$ cannot yield the rank bound on this relaxation. The group itself is perfect, centerless and simple.

Take $K(n)=\mathrm{num}(B^n+1/2)$ from [the tangle proof](skein.md), where the power is horizontal and $n$ is any positive multiple of $2^{r-1}$. The proof of primeness and trivial Alexander polynomial there applies to every $n$. The bracket pair congruence for $B^{2^{r-1}}$ persists under taking further powers, and the fifth-order computation there gives coefficient $-96n$ at $(t-1)^5$. Thus all are nonunits. Allowing $n$ to grow sacrifices the fixed bridge bound.

## The count

In $\mathbb Z[x]/(x^5-1)$ put $Q=(41+5x)(41+5x^{-1})$. I obtain
```math
                        a(K(n))=1+24[x^2]Q^n,
```
where the coefficient is read after reducing exponents modulo five.

Indeed the [wreath formula](../jones-trial-17/explore.md) works in degree two as well. The meridian labels conjugate to the swap $s$ are exactly $(a,a^{-1})s$, indexed by $a\in G$. Conjugating the label of $a$ by the label of $b$ gives the label of $b a^{-1} b$. This update is involutory. Prescribe identity color on the top left of the first $T$.

For $T$ with left colors $(1,l)$ in top to bottom order all right pairs are $(z,lz)$ with $lz=zl$. The multiplicities for each fixed $l$ are

| order of $l$ | $z=1$ | $z=l^{-1}$ distinct from 1 | all other $z$ |
|---|---:|---:|---:|
| 1 | 1 | | 0 |
| 2 | 37 | 0 | 0 |
| 3 | 55 | 0 | 0 |
| 5 | 41 | 5 | 0 |

Here is my exhaustive check using the arc numbering of [the tangle proof](skein.md). Permutation index zero is identity. The free trials are colors $a,b,t$ of arcs $2,8,10$. The successive values $c,d,e,u,v,z,h,l$ are colors of $3,1,4,7,5,9,6,11$. Every update is reversible in its undercolor, so the two consistency tests account for all remaining crossings. The check returned 2760.

~~~python
from itertools import permutations
from collections import Counter
G=[p for p in permutations(range(5))
   if sum(a>b for i,a in enumerate(p) for b in p[i+1:])%2==0]
mul=[[G.index(tuple(a[j] for j in b)) for b in G] for a in G]
inv=[row.index(0) for row in mul]
def op(a,b):
    return mul[mul[b][inv[a]]][b]
out=Counter()
for a in range(60):
    c=op(a,0)
    d=op(0,c)
    e=op(c,a)
    for b in range(60):
        if a!=op(d,b):
            continue
        u=op(b,d)
        v=op(e,b)
        z=op(b,v)
        h=op(v,z)
        for t in range(60):
            if u==op(h,t):
                l=op(t,u)
                assert t==mul[l][z]==mul[z][l]
                out[l,z]+=1
for l in range(60):
    j=1
    w=l
    while w!=0:
        w=mul[l][w]
        j+=1
    expected=Counter({0:{1:1,2:37,3:55,5:41}[j]})
    if j==5:
        expected[inv[l]]=5
    assert Counter({z:n for (m,z),n in out.items() if m==l})==expected
print(sum(out.values()))
~~~

Right multiplying all colors by the same element preserves the update. Thus starting with $(h,lh)$ the new upper color is $zh$. Reflection $T'$ exchanges upper and lower, replacing the table by that for $l^{-1}$, since its input before reflection is $(lh,h)$ and all the listed $z$ commute with $l$. For order five the two consecutive steps give convolution by $Q$ with $x$ denoting $l$. In the other cases they leave the colors unchanged.

If the upper output after all blocks is $w$, the final vertical two crossings carry top colors $(w,1)$ to $(w^3,w^2)$ by the update. The bottom colors must be $(lw,l)$, so $w^2=l$. Only $l=1$ and the 24 elements of order five can contribute. The first gives one coloring and the others require $w=l^3$. Inversion symmetry of $Q$ identifies the coefficients of $x^3$ and $x^2$. Mirroring the twist convention gives the inverse power and the same count.

## Infinitely many primes at every precision

The coefficient $[x^2]Q^n$ tends to infinity since the $x$ term twice and the constant term $n-2$ times already suffice. Given any finite set of primes, take $n$ through multiples of $2^{r-1}$ and of $p^4-1$ for each listed $p>5$. For $p=2,3$ the count is one modulo $p$, and $Q=1$ modulo five.

For $p>5$ all fifth roots lie in $\mathbb F_{p^4}$. On them $Q^n$ equals one except at zeros of $Q$, where it equals zero. Fourier inversion gives
```math
                 a(K(n))=1-\frac{24}{5}\sum_{u^5=1,\ Q(u)=0}u^{-2}
                 \pmod p .
```
If $u=1$ is a zero then $p=23$ and it is the only zero, giving $-19/5\ne0$. Otherwise a nonempty zero set consists of one inverse pair, forcing $p\mid 41^5+5^5$. Their inverse squares sum to a root of $X^2+X-1$. Vanishing of the count would require this root to be $5/24$, hence $p\mid431$. But $41^5+5^5\equiv61\bmod431$ and $\gcd(61,431)=1$. Thus the count avoids every listed prime. Starting with the primes to strip and adding the prime divisors of each chosen count in turn gives infinitely many pairwise coprime counts greater than one.

## Even logarithmically growing precision

If pairwise coprimality is relaxed to infinite rank, take only $n=2^m$. Then the precision $m+1$ is at least $\lfloor\log_2 c(K(n))\rfloor-3$, since the displayed diagram has $20n+2$ crossings. Here is a separate argument that the counts on this subsequence still have infinite prime support.

Fix any finite list of primes $p>5$. In $\mathbb Z[\zeta_5]$ choose a maximal ideal over each $p$, writing it as $\mathfrak p$. For each such ideal let $U$ be the complex fifth roots $u$ with $Q(u)$ nonzero modulo $\mathfrak p$, and put
```math
 D_{\mathfrak p}(n)=5+24\sum_{u\in U}u^{-2}Q(u)^n .
```
For all sufficiently large $n$ this algebraic integer is nonzero. Indeed at most two roots are lost, $U$ is invariant under inversion, and the real numbers $Q(u)=1706+205(u+u^{-1})$ exceed one and distinguish the inversion orbits. The coefficient from the largest surviving orbit is nonzero, since the inverse squares of a pair cannot sum to zero.

Choose one $m_0$ large enough for every $D_{\mathfrak p}(2^{m_0})$ to be nonzero and for $2^{m_0}$ to clear the 2-parts of the orders of all the surviving $Q(u)$ in the residue fields. Choose $a$ with all these algebraic integers still nonzero modulo the respective $\mathfrak p^a$. Lifting a residue unit to this finite quotient increases its order by a power of the odd prime $p$ at most, by filtering the kernel by successive ideal powers. Thus every surviving order modulo $\mathfrak p^a$ has 2-part dividing $2^{m_0}$. Taking $m-m_0$ divisible by the multiplicative orders of two modulo all the odd parts greater than one gives
```math
      5a(K(2^m))\equiv D_{\mathfrak p}(2^{m_0})\pmod{\mathfrak p^a}
```
for all sufficiently large such $m$. Indeed the omitted terms vanish at that precision and the surviving powers agree. Therefore all listed prime valuations stay bounded on this unbounded progression, and $2,3,5$ never divide the counts. The counts grow without bound, so their prime support cannot be finite. Finite multiplicative rank would imply finite support, by taking the union of the supports of a rational basis of valuation vectors. This proves the stronger rank obstruction after any fixed stripping.

## Strategic consequence

This rules out obtaining even finite rank at $A_5$ from any fixed coefficientwise 2-adic neighborhood of the full identity. It leaves open using higher precision, other characteristics, or exact complex evaluations. A concrete next test is finite prime support of the $A_5$ double-cover counts under $\Delta_K(-1)=1$ and coefficientwise precision $\lceil(1+\epsilon)\log_2(c(K)+2)\rceil$ for some fixed $\epsilon>0$, with no restriction on diagram type. For $n=2^m$ the Taylor coefficient $-96n$ caps the precision at $m+5$. The logarithmic countertest shows why small precision is a serious obstacle. For exact units, finite prime support for each target separately is necessary, since connected sums introduce no new primes. It still gives no common dimension bound. The remaining uniform step is exactly where one must use extra information from the Jones identity.
