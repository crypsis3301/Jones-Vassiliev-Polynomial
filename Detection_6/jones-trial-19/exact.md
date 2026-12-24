# An obstruction to separating the exact Jones identity by linear inequalities

The target at [ab17fb76](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/tree/ab17fb76) is finite support of the rational primes dividing $a(K)=|\mathrm{Hom}(\pi_1 Y_2(K),A_5)|$ over all nontrivial prime classical knots with ordinary normalized Jones polynomial identically one. It remains open. This note gives a precise limitation of linear arguments on that exact identity, including arguments conditioning on the exact integer $a(K)$.

**Theorem.** For every integer $n\ge1$ there are four (counting multiplicity) nontrivial prime knots $K_{n,j}$ with Alexander polynomial one such that
```math
 \sum_{j=1}^4 V_{K_{n,j}}(t)=4,\qquad
 a(K_{n,j})=a_n=1+24[z^2](26+5z+5z^{-1})^{2n}
                       \quad \text{in the coefficient convention }z^5=1.
```
Each individual Jones polynomial is nonconstant. On every infinite subsequence the $a_n$ have infinite prime support.

In particular for each $a_n$ the exact polynomial one belongs to the convex hull of the Jones polynomials on its prime, Alexander-trivial count fiber. No real linear functional of all coefficients, even depending arbitrarily on $a_n$, can be strictly positive on $V_K-1$ for that fiber. More generally any family of affine inequalities valid on all these knots with a fixed count is still valid at one. The same holds for any convex relaxation containing the polynomials on that fiber. With independent choices of the four knots at $r$ connected-sum positions the mean Jones polynomial is still one and the count is always $a_n^r$ by multiplicativity. This includes the mean of the full tensor of the $r$ individually chosen polynomials. It does **not** cover powers of the *same* polynomial, quadratic tests such as $\|V-1\|_2^2$, or other nonlinear restrictions on a single knot. The polynomial identity is exact as a positive average. It does not give a knot in the required fiber.

## Four patterns

Place six strands in a row with top caps $I=(12)(34)(56)$ and bottom cups $J=(16)(23)(45)$. Use the braid word $w$ from top to bottom, then its inverse. At their interface tie positions $k,k+1$ along a zero-framed parallel pair of a long knot $H$. Define two patterns by
```math
 (w,k)=((2,5,-1,-4,-1,-3,-3,2),3),\qquad
 ((-2,-2,3,-4,3,2,2),1).
```
A positive index interchanges the indicated strand with its right neighbor, left over right. The other two patterns negate every letter in each word. Apply all four to the same $H=H_n$, the connected sum of $n$ copies of the square knot $T\#\bar T$, where $T$ is a trefoil.

When $H=U$ the diagram reduces to the single unknotted circle $I\cup J$. The input directions alternate, and the lists of input positions at the interface (zero-based) are $(0,1,2,5,3,4)$ and $(0,1,4,3,2,5)$. In each case the two positions run oppositely. Thus each satellite has winding zero and Alexander polynomial one by the satellite formula. The geometric wrapping is at most two. The nonzero calculation below rules out wrap zero, and parity rules out wrap one. There is no local knotted summand since applying the pattern to $U$ would preserve it. The [proper satellite argument](../jones-trial-16/satellite.md#1-a-bounded-number-of-companions-for-a-fixed-pattern) therefore gives primeness for these nontrivial companions.

## Exact Jones cancellation

Put $u=A^{-2}$, $t=u^2$, $\delta=-u-u^{-1}$. In the space of the five noncrossing pairings, let $E_i$ connect $i,i+1$ and their former partners, multiplying by $\delta$ instead if they were already paired. Up to scalar a positive braid letter acts by $1+uE_i$ and the negative by $1+u^{-1}E_i$. Any global mirror convention exchanges the two. The scalars cancel against those of the inverse braid. Closing against $J$ evaluates a matching with $\ell$ resulting loops to $\delta^{\ell-1}$. Write $B$ for the action of the word. The coefficient of the third reduced Jones color is
```math
 c=\langle J|B^{-1}(1-E_k/\delta)B|I\rangle,\qquad
 V_{P(H)}=1+c(J_3(H)-1).
```
Indeed the cap channel $E_k/\delta$ slides along the zero-framed parallel with scalar one, and the complementary two-strand Jones–Wenzl projector has scalar $J_3(H)$ by closing and normalizing. Equivalently use the [two-color companion expansion](../jones-trial-16/satellite.md#3-a-test-at-every-unknotted-axis-of-wrap-at-least-two). The writhe of the two inverse words cancels, and the parallel has zero framing.

For the first pattern the calculation below gives
```math
 \delta^2(c(t)+c(t^{-1}))=4-4s_1+2s_2-2s_4+3s_5-2s_6+s_7,\qquad s_i=t^i+t^{-i}.
```
For the second the result is its negative. Negating letters replaces $c(t)$ by $c(t^{-1})$, leaving the companion fixed. This proves the displayed sum of polynomials for **every** $H$. All four coefficients are nonzero. For $H_n$ the coefficient of $h^2$ in $J_3(H_n;e^h)-1$ is $-16n$, by the [Melvin–Morton coefficient in the baseline](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/ab17fb76/Detection_1/JVP_unity_extensions.tex#L110-L139). Indeed the polynomial in the color $m$ is even of degree at most two, vanishes at $m=1$, and its quadratic coefficient is $[h^2](e^h+e^{-h}-1)^{-2n}=-2n$. Thus all four satellites are nonunits.

## Computing the group count

Use the [based coloring correspondence](../jones-trial-18/strategy.md#the-count) with meridian labels $L(x)=(x,x^{-1})s$ in $A_5^2\rtimes\langle s\rangle$ where $s$ swaps factors. One chosen top color is identity. The positive crossing of colors $(x,y)$ gives $(xy^{-1}x,x)$, with inverse $(y,yx^{-1}y)$. Each assignment counts once, with no quotient by conjugation.

For clarity, in the ball containing a parallel pair of a long knot, the complementary space is obtained from the long knot exterior by attaching a twice-punctured disk times an interval along the annulus around the long strand. The long knot group equals the ordinary group by adjoining the trivial closing arc exterior along a meridional annulus. The annulus around the long strand identifies its meridian with the product
```math
 L(x)L(y)=(p,q)=(xy^{-1},x^{-1}y)
```
of the incoming puncture labels. This describes the group by van Kampen. Transporting the two puncture loops to the other end simultaneously conjugates them by the image of the preferred longitude (or its inverse according to the direction of the basing path), since the path along the annulus closed along the boundary of the ball is the zero-framing push-off. This gives a bijection with choices of a companion representation with the specified meridian, once the two input labels are fixed. Its image lies in $A_5^2$ by normal generation. The two coordinates are independent.

In one coordinate let the fixed meridian be $x$. In the three-crossing two-braid for the trefoil, put $b=xyx^{-1}$. The successive pairs are $(x,y),(b,x),(y,b),(x,y)$, with closure equivalent to $xyx=yxy$. Following the first strand around the knot, the overlabels at its underpasses are $b,x,y$ in order. Thus the transporting conjugator is $yxb=yx^2yx^{-1}=(xy)^3x^{-3}$. Correcting the three positive crossings gives the preferred longitude $(xy)^3x^{-6}$ up to inversion. The finite verification below gives one cyclic assignment $y=x$ and respectively $0,4,6,5$ other assignments at orders $1,2,3,5$. On every other assignment $(xy)^3=1$. Therefore at orders below five the longitude is trivial. At order five the longitude exponents have generating function $1+5z^{-1}$, up to inversion. The mirror inverts the exponents, so one square knot gives $Q(z)=26+5(z+z^{-1})$ modulo $z^5-1$. Connected sum identifies meridians and multiplies longitudes, giving $Q^n$.

For the two coordinates the orders coincide. If below five, transport is trivial and only the constant coloring survives on closing the straight-pair unknot. Its meridian product is identity so the companion extension is unique. At order five the two longitude components are $p^v,q^w$. Since $pu=u q^{-1}$ for $u=x,y$, transport left multiplies both colors by $p^{v+w}$. The multiplicity for shift $j$ is $[z^j]Q^{2n}$, invariant under negating $j$. The bottom-cup test enumerated below gives exactly 24 top triples at shift 3 for the first pattern and 24 at shift 2 for the second, and none at any other shift. Negated patterns give the same counts by mirroring the satellites, since the square knot is amphichiral. This proves the formula.

Finally Fourier inversion at fifth roots gives $a_n$ as a sum of four nonzero algebraic multiples of distinct positive bases to the power $n$. The bases are $1,36^2,Q(\zeta)^2,Q(\zeta^2)^2$ for a primitive fifth root $\zeta$. The two inverse pairs give nonzero coefficients since $\zeta^j+\zeta^{-j}\ne0$. If infinitely many counts were supported on a finite prime set then dividing by those counts gives solutions of a fixed linear equation summing to one in a finitely generated multiplicative group. They are distinct by taking a coordinate ratio, and every nonempty subsum is eventually nonzero by dominance of its largest base. This contradicts the [finite-rank equation theorem](https://arxiv.org/pdf/math/0409604#page=2) as in [Trial 18](../jones-trial-18/high-color.md#4-rank-and-precision).

There is also an elementary proof of infinite support giving pairwise coprime counts. Given a finite set of primes take $n$ a positive multiple of all $p^4-1$ for the listed $p>5$. Modulo $2,3,5$ one has $a_n=1$ directly. For any listed $p>5$, all fifth roots lie in $\mathbb F_{p^4}$, and $Q^{2n}$ is one on them except at zeros of $Q$. The root one survives since $Q(1)=36$. If no root is lost then $a_n=1\bmod p$. A lost pair $z,z^{-1}$ has $X=z+z^{-1}=-26/5$ with $X^2+X-1=0$, forcing $p\mid521$. This is the only possible lost pair since $X$ determines it. Fourier inversion now gives $5a_n=5-24(X^2-2)=5-24\cdot21/5$ in the residue field. Thus $25a_n=-479\neq0$ as $\gcd(479,521)=1$. Adjoin the prime divisors of each chosen count to the list before repeating. Every $a_n$ is greater than one since the product contributing two $z$ terms and otherwise constants has positive coefficient. This selects pairwise coprime counts avoiding any initial list, without the finite-rank equation theorem.

## Exact reproducible checks

Python 3, standard library. The first check verifies trefoil assignments. The second computes $\delta^2c$ and its sum with its reciprocal in powers of $u$. The last checks the cap assignments for all $60^2$ free inputs and the two orientation permutations.

```python
from itertools import permutations
from collections import Counter
G=[p for p in permutations(range(5)) if sum(a>b for i,a in enumerate(p) for b in p[i+1:])%2==0]
mul=[[G.index(tuple(a[j] for j in b)) for b in G] for a in G]
def power(x,n):
 y=0
 for _ in range(n): y=mul[y][x]
 return y
t=set()
for x in range(60):
 d=next(i for i in range(1,6) if power(x,i)==0)
 sol=[y for y in range(60) if mul[mul[x][y]][x]==mul[mul[y][x]][y]]
 assert all(power(mul[x][y],3)==0 for y in sol if y!=x)
 t.add((d,len(sol)))
print(t)
M=[(1,0,3,2,5,4),(1,0,5,4,3,2),(3,2,1,0,5,4),(5,2,1,4,3,0),(5,4,3,2,1,0)]
def plus(*terms):
 z=Counter()
 for d,m,r in terms:
    for a,v in d.items():z[a+r]+=v*m
 return {a:v for a,v in z.items() if v}
def delta(p):return plus((p,-1,1),(p,-1,-1))
def E(X,i):
 Y=[{} for _ in X]
 for p,v in zip(M,X):
    q=list(p)
    if p[i]==i+1:v=delta(v)
    else:q[p[i]]=p[i+1];q[p[i+1]]=p[i];q[i]=i+1;q[i+1]=i
    j=M.index(tuple(q))
    Y[j]=plus((Y[j],1,0),(v,1,0))
 return Y
def braid(X,W):
 for a in W:
    X=[plus((p,1,0),(q,1,1 if a>0 else -1)) for p,q in zip(X,E(X,abs(a)-1))]
 return X
for w,k in [([2,5,-1,-4,-1,-3,-3,2],3),([-2,-2,3,-4,3,2,2],1)]:
 X=braid([{0:1},{},{},{},{}],w)
 X=[plus((delta(delta(p)),1,0),(delta(q),-1,0)) for p,q in zip(X,E(X,k-1))]
 p,q,r,s,v=braid(X,[-a for a in w[::-1]])
 ans=plus((p,1,0),(delta(q),1,0),(delta(r),1,0),(delta(delta(s)),1,0),(delta(v),1,0))
 print(ans,plus((ans,1,0),({-k:v for k,v in ans.items()},1,0)))
inv=[row.index(0) for row in mul]
def cross(x,y):return mul[mul[x][inv[y]]][x]
def go(v,w):
 v=list(v)
 for a in w:
    i=abs(a)-1;x,y=v[i:i+2]
    v[i:i+2]=[cross(x,y),x] if a>0 else [y,cross(y,x)]
 return v
for w,k in [([2,5,-1,-4,-1,-3,-3,2],3),([-2,-2,3,-4,3,2,2],1)]:
 H=Counter()
 for x in range(60):
    for y in range(60):
        v=go([0,0,x,x,y,y],w)
        h=mul[v[k-1]][inv[v[k]]]
        if not h or power(h,5):continue
        for u in range(5):
            t=v[:]
            t[k-1:k+1]=[mul[power(h,u)][v[i]] for i in (k-1,k)]
            a,b,c,d,e,f=go(t,[-a for a in w[::-1]])
            if a==f and b==c and d==e:H[u]+=1
 print(H)

for w,k in [([2,5,-1,-4,-1,-3,-3,2],3),([-2,-2,3,-4,3,2,2],1)]:
 o=list(range(6))
 for x in w:i=abs(x)-1;o[i],o[i+1]=o[i+1],o[i]
 print(o)

```
