# Independent verification of the exact convex obstruction

**Verdict.** I verified the theorem in [exact.md](exact.md) against baseline ab17fb76 and [Trial 18](../jones-trial-18/RESULTS.md). No correction is needed to the theorem. In fact the four Jones polynomials for each $n$ are distinct and affinely independent. The identity $1$ is in the relative interior of their tetrahedron. This obstructs any convex restriction valid on the whole count fiber. Whether the actual values $|\mathrm{Hom}(\pi_1Y_2(K),A_5)|$ on prime classical knots satisfying $V_K=1$ individually have finite prime support remains open. In particular the examples provide no such individual knot.

I read the proposed proof and referenced notes, reran its code, and used separate computations for the two principal checks below. The second bypasses the trefoil peripheral formula entirely.

## Geometry and Jones calculation

The caps and cups form a single cycle when the two inverse words cancel. Numbering the endpoints from 1, the interface pairs originate at $(3,6)$ and $(1,2)$ respectively. Each is an opposite-parity pair on the alternatingly oriented strands. The small disk across the two strands therefore has zero algebraic intersection and geometric intersection two. Taking the boundary of this disk as the axis gives a zero-winding pattern in the exterior solid torus. The satellite Alexander formula gives $\Delta=1$ because the trivial companion gives the unknot. Equivalently one can tube an oriented spanning surface off the axis and its Seifert matrix is unchanged when the solid torus is reembedded with zero longitude framing.

The nonconstant-polynomial check below rules out wrapping zero since a disjoint meridian disk would put the pattern in a ball. Parity rules out wrapping one. A local knot in the pattern would survive with the trivial companion. Thus [the primality argument](../jones-trial-16/satellite.md#1-a-bounded-number-of-companions-for-a-fixed-pattern) applies even to the composite companions here. In detail, minimize intersections of a decomposing sphere with the companion torus. An innermost inessential curve on the torus cuts off a disk missing the sphere in its interior. Each sphere cap has even puncture parity by closing with that disk, so one cap is empty. The ball on the knot-free side permits removing that curve. With only essential curves remaining, an innermost sphere disk with at most one puncture contradicts exterior incompressibility or wrapping two, according to side. A disjoint sphere meeting the satellite lies inside the solid torus and would exhibit a local summand.

In the framed bracket the inserted two-parallel acts by the identity on the cup channel since the doubled strand joined at one end bounds the framing strip. On the complementary projector its closed trace divided by projector trace is the reduced third color. A zero-writhe long diagram gives a zero-framed parallel, with zero net oriented writhe. The exterior inverse words cancel both scalar and writhe factors. At $t=e^h$, the coefficient of $h^2$ in color $m$ for $H_n$ is $-2n(m^2-1)$. Indeed [Garoufalidis–Lê, equations (11)–(12)](https://arxiv.org/pdf/math/0508100#page=9) show only the first nonconstant cyclotomic term can enter, with factor $m^2-1$. Its leading coefficient is $[h^2](e^h+e^{-h}-1)^{-2n}=-2n$ by [Theorem 1.2](https://arxiv.org/pdf/math/0508100#page=3). In particular $J_3(H_n)-1$ is nonzero for every $n\ge1$.

I checked the polynomial cancellation by contracting two-dimensional tensors. Take cup $C_{01}=1$, $C_{10}=-u$, diagonal zero, and cap $C^{-1}$. This gives the two straightening identities and loop $\delta=-u-u^{-1}$. The positive crossing up to scalar fixes equal bits and sends $01\mapsto u\,10$, $10\mapsto u\,01+(1-u^2)10$. The inverse interchanges the bit roles and replaces $u$ by its reciprocal. The code below contracts $\delta^2-\delta E_k$ at the interface. Before division by the closing $\delta$, each result has exponents in $[-21,21]$ because the word and inverse together have at most eight letters of each sign, the interface costs at most two degrees each way, and the initial cups and final caps cost at most three in their respective directions. Thus 45 exact nonzero rational inputs suffice to certify the Laurent identities by polynomial interpolation. At $u=2$ the four values of $\delta^2c$ in order first, reflected first, second, reflected second are
```math
 57710835/4096,\quad -54369315/16384,\quad
 -2714985/256,\quad -2714985/16384.
```
This already shows distinct nonzero coefficients. Moreover the original coefficient calculation gives, on rows $t^7,t^{-7},t^6$ for the first three columns,
```math
\begin{pmatrix}
1&0&-1\\
0&1&0\\
-1&-1&2
\end{pmatrix}
```
of determinant one. Multiplication by $(J_3(H_n)-1)/\delta^2$ is injective. The sole dependence among the four $V-1$ vectors is therefore the common sum, up to scaling. In particular all four weights must be $1/4$ in a convex expression for one using these four polynomials.

## Independent direct coloring of the parallel

The orbifold knot group with meridian square killed splits as $\pi_1Y_2(K)\rtimes C_2$ by the chosen meridian, from the double cover and filling of its lifted meridian. With that meridian mapped to the swap, the two coordinates on the kernel are a homomorphism $\rho$ and its precomposition by the involution. This is a bijection with the desired homomorphisms, without quotienting by conjugation. All meridians are conjugate, giving colors $(x,x^{-1})s$ and the crossing rule in [Trial 18](../jones-trial-18/strategy.md#the-count).

Represent the trefoil as the closure of $\sigma_1^3$ and cut the left closing arc. Doubled, each crossing becomes $(2,1,3,2)$, with right positions 3 and 4 closed individually. The two copies have blackboard linking three, corrected by six negative crossings on the open pair. Reflect all crossings for the mirror. For incoming $(x,y)$ put $h=xy^{-1}$. Simultaneous right multiplication of all colors by $y^{-1}$ reduces to input $(h,1)$. The following are the full output histograms in powers of the common left shift $h^j$ after testing both free right colors for every $h\in A_5$.

| order | trefoil | mirror |
|---|---|---|
| 1 | 1 | 1 |
| 2 | 25 | 25 |
| 3 | 49 | 49 |
| 5 | $1+10z^{-1}+25z^{-2}$ | $1+10z+25z^2$ |

The output ratio is always $h$, so repeated insertions convolve. For order five the product of the last two entries is $Q^2$ modulo $z^5-1$, where $Q=26+5(z+z^{-1})$. The exterior tests return the one constant coloring for order one, none for orders two and three, and 24 solutions at exactly one shift for order five. The shifts are $3,2,2,3$ in the same pattern order as above. This proves the proposed count formula directly, including the normalization at the trivial coloring. For example $a_1=601$.

## Prime support

The complex Fourier expression for $a_n$ has coefficients $1,24/5,(24/5)(\zeta^2+\zeta^{-2}),(24/5)(\zeta+\zeta^{-1})$ and corresponding bases $1,1296,Q(\zeta)^2,Q(\zeta^2)^2$. All coefficients are nonzero and the bases are distinct positive numbers. For a finite set $S$ of rational primes, the tuple of bases raised to $n$ and divided componentwise by $a_n$ lies, when $a_n$ is supported on $S$, in the group generated by the base tuple and the diagonal prime tuples for $S$. The second-to-first ratio determines $n$ and each nonempty subsum is eventually nonzero by dominance. [Evertse–Schlickewei–Schmidt, Theorem 1.1](https://arxiv.org/pdf/math/0409604#page=2) gives only finitely many such $n$.

I also checked the elementary avoidance proof. A missing pair of fifth roots in characteristic $p>5$ requires $p\mid26^2-26\cdot5-25=521$, and the sum of inverse squares of this pair is $-1-X=21/5$. Hence $25a_n\equiv25-24\cdot21=-479$ at that prime, which cannot vanish. The direct congruences at $2,3,5$ and the regular Fourier cases give $a_n\equiv1$. Iterating avoidance selects an infinite pairwise coprime subsequence. The stronger claim about every infinite subsequence uses the finite-rank theorem above.

## Reproduction

The two standalone Python 3 blocks below use the standard library. The first verifies the reciprocal sum and full cancellation, the second computes both histograms and all four exterior tests.

```python
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
words=[([2,5,-1,-4,-1,-3,-3,2],3),([-2,-2,3,-4,3,2,2],1)]
I=[(0,1),(2,3),(4,5)]
J=[(0,5),(1,2),(3,4)]
def flip(W,s):return [s*a for a in W]
def act(v,i):
 out=defaultdict(F)
 a=abs(i)-1
 for b,n in v.items():
    x,y=b[a:a+2]
    if x==y:out[b]+=n
    else:
        out[b[:a]+(y,x)+b[a+2:]]+=n*u**(1 if i>0 else -1)
        if (i>0 and x==1) or (i<0 and x==0):
           out[b]+=n*(1-u**(2 if i>0 else -2))
 return out
def braid(v,W):
 for i in W:v=act(v,i)
 return v
def cup(M):
 out={}
 for bits in product((0,1),repeat=len(M)):
    b=[0]*(2*len(M))
    for (i,j),z in zip(M,bits):b[i],b[j]=z,1-z
    out[tuple(b)]=(-u)**sum(bits)
 return out
def cap(M,v):return sum(x*v.get(b,0) for b,x in cup(M).items())*(-1/u)**len(M)
def project(v,i):
 # delta^2 times (1-E/delta)
 w=act(v,i)
 return {b:(d*d+d/u)*v.get(b,0)-d/u*w.get(b,0) for b in set(v)|set(w)}
def coeff(W,i):
 return cap(J,braid(project(braid(cup(I),W),i),flip(W[::-1],-1)))/d
for r in range(1,46):
 u=F(r);d=-u-1/u
 assert cap(J,cup(I))==d
 vals=[coeff(flip(W,s),k) for W,k in words for s in (1,-1)]
 assert not sum(vals)
 assert vals[0]+vals[1]==4+sum(a*(u**(2*i)+u**(-2*i)) for i,a in enumerate([-4,2,0,-2,3,-2,1],1))
 if r==2:
    print('delta^2 c at u=2', vals)
print("All 45 inputs verified")
```

```python
from itertools import permutations,product
from collections import Counter
G=[p for p in permutations(range(5)) if sum(x>y for i,x in enumerate(p) for y in p[i+1:])%2==0]
def prod(a,b):return tuple(a[x] for x in b)
m=[[G.index(prod(a,b)) for b in G] for a in G]
inv=[l.index(0) for l in m]
def power(x,k):
 a=0
 for _ in range(k):a=m[x][a]
 return a
def order(x):return next(d for d in (1,2,3,5) if power(x,d)==0)
R=[[m[m[x][inv[y]]][x] for y in range(60)] for x in range(60)]
def braid(v,w):
 v=list(v)
 for i in w:
    a=abs(i)-1
    x,y=v[a:a+2]
    if i>0:v[a],v[a+1]=R[x][y],x
    else:v[a],v[a+1]=y,R[y][x]
 return v
def change(w,s):return [s*i for i in w]
for s in (1,-1):
 W=change([2,1,3,2]*3+[-1]*6,s)
 table={}
 for h in range(60):
    d=order(h)
    outputs=Counter()
    for a,b in product(range(60),repeat=2):
        x,y,c,e=braid([h,0,a,b],W)
        if (a,b)==(c,e):
            assert m[x][inv[y]]==h
            j=next(t for t in range(d) if power(h,t)==y)
            outputs[j]+=1
    assert table.setdefault(d,outputs)==outputs
 print(s,table)
 for W,k in (([2,5,-1,-4,-1,-3,-3,2],2),([-2,-2,3,-4,3,2,2],0)):
    W=change(W,s)
    match=Counter()
    for a,b in product(range(60),repeat=2):
        v=braid([0,0,a,a,b,b],W)
        h=m[v[k]][inv[v[k+1]]]
        d=order(h)
        for i in range(d):
            t=v[:]
            for j in (k,k+1):t[j]=m[power(h,i)][t[j]]
            x,y,z,r,l,f=braid(t,change(W[::-1],-1))
            if x==f and y==z and r==l:match[d,i]+=1
    print(s,k+1,match)
```
