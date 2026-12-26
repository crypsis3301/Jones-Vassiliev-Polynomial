# Review of the crossing ratio at W

I checked the coefficient table in `companions.tex` against `factor.py` and reconstructed the factorization and count independently. The underlying project baseline in `target.md` is `9886e08473f894aaa4a4941c458e15037a510631`. I take the realization of $W$ by the displayed 60-crossing diagram of $P(U)$ from the draft. No satellite primeness, recovery or genus assertion is required here.

## Irreducibility

Put $h=t^{19}W$. The 33 coefficients agree across the two files. I obtained $W(1)=1$, $W'(1)=0$, $W(-1)=293$. On $A=\mathbb F_{37}[t]/(h)$ the Frobenius map $F$ has rank 32 and $F-I$ has rank 31. Thus Frobenius is injective, so there is no nonzero nilpotent element (iterate Frobenius). This makes $h$ squarefree modulo 37. By the Chinese remainder theorem $A$ is a product of fields. On each field Frobenius fixes exactly the 37 elements of the base field, so the dimension of the fixed space counts the field factors. It is one. Equivalently, I checked that $F^{32}(t)=t$ and multiplication by $F^{16}(t)-t$ is invertible. Monicity implies irreducibility over the integers, and the constant coefficient 1 ensures irreducibility survives localization at $t$. Thus $W$ is irreducible in $\mathbb Z[t,t^{-1}]$.

Independent calculation from the source directory, using columns of a linear transformation over the prime field.

```python
import ast
import re
from pathlib import Path

tab = Path('companions.tex').read_text().split('First $j$')[1].split(r'\bottomrule')[0]
rows = [[int(a) for a in re.findall(r'-?\d+', line)]
        for line in tab.splitlines() if line.startswith('$')]
h = []
for row in rows:
    assert row[0] == len(h) - 19
    h.extend(row[1:])
script = ast.parse(Path('factor.py').read_text())
assert h == next(ast.literal_eval(node.value) for node in script.body
                 if isinstance(node, ast.Assign) and node.targets[0].id == 'w')
assert (sum(h), sum((i-19)*c for i,c in enumerate(h)),
        sum((-1)**(i+1)*c for i,c in enumerate(h))) == (1,0,293)
p, n = 37, len(h)-1
assert h[0] == h[-1] == 1 and n == 32

def step(a):
    return [(x-y*a[-1])%p for x,y in zip([0]+a[:-1], h)]

def columns(a, count):
    for i in range(count):
        yield a
        a = step(a)

def apply(M, v):
    return [sum(a*b for a,b in zip(row,v))%p for row in zip(*M)]

def rank(cols):
    basis = {}
    for a in cols:
        for i in range(n):
            if a[i]:
                if i not in basis:
                    basis[i] = [(v*pow(a[i],-1,p))%p for v in a]
                    break
                a = [(v-a[i]*b)%p for v,b in zip(a,basis[i])]
    return len(basis)

e = [1]+[0]*(n-1)
x = step(e)
F = list(columns(e,p*(n-1)+1))[::p]
assert rank(F) == 32
assert rank([[(v-int(i==j))%p for j,v in enumerate(a)]
             for i,a in enumerate(F)]) == 31
a = x
for i in range(1,33):
    a = apply(F,a)
    if i == 16:
        assert rank(columns([(v-w)%p for v,w in zip(a,x)],n)) == 32
assert a == x
```

## A bijection and the crossing bounds

All types are oriented in $S^3$, with mirrors and reversals distinguished when distinct. Jones multiplicativity and irreducibility force exactly one Laurent nonunit in the prime factorization of a knot with value $W$. Every other prime has value $\pm t^j$, and the normalized knot identities $V(1)=1$, $V'(1)=0$ make each of these values 1. The remaining prime consequently has value exactly $W$. By oriented prime decomposition, connected sum gives a bijection
$$
 \{P\text{ prime}:V_P=W\}\times\{K:V_K=1\}
   \longrightarrow \{R:V_R=W\}.
$$
The second factor includes the unknot. Its nonempty decompositions use only prime units, by the same argument. This is an application of [Schubert's oriented prime decomposition theorem](https://www.mathi.uni-heidelberg.de/~jquintanilha/KTSS25/04_Connected_sum.pdf).

For a knot $J$, let $a(J)$ and $m(J)$ be respectively the sum with multiplicity and maximum of the minimum crossing numbers of its prime factors, both zero on the unknot. By [Lackenby, Theorem 1.2](https://arxiv.org/pdf/1106.3095),
$$
 m(J)\le a(J),\qquad c(J)\le a(J)\le152c(J).
$$
Write $B_L,B_L^{\rm add}$ for nontrivial unit counts through $c\le L,a\le L$, respectively. Let $D_N$ count the whole $W$ fiber subject to $c(R)\le2N$, $m(R)\le N$, and let $S_N$ count the primes in it. These are precisely all primes at $W$ through $N$ crossings. Applying the bijection to $P(U)$ gives such a prime through $152\cdot60=9120$ crossings. In particular $S_N>0$ for every $N\ge9120$.

For every integer $N$ with $S_N>0$,
$$
 1+B_{\lfloor N/152\rfloor}
 \le 1+B_N^{\rm add}
 \le \frac{D_N}{S_N}
 \le 1+B_{304N-32}^{\rm add}
 \le 1+B_{304N-32}.
$$
Indeed pair every counted prime $P$ with every unit $K$ satisfying $a(K)\le N$. Then $a(P\#K)\le2N$ and each prime summand costs at most $N$. In reverse, $R=P\#K$ in the count has $c(P)\le N$ and $a(K)\le304N-c(P)$. The standard Jones span bound gives $c(P)\ge32$, also obtained by the two extreme state estimates of the draft for a plane diagram, using one factor of $\delta$ for normalization. Dropping the subtraction of 32 gives the proposed revised upper bounds. No crossing additivity is used.

The initial lower bound $1+B_N$ requires care. Subadditivity gives $c(P\#K)\le2N$ when $c(K)\le N$, but does not ensure $m(K)\le N$. A valid sharper lower bound counts all units with both $c(K)\le N$ and $m(K)\le N$. This gives $1+B_N$ eventually if the prime units are finite. Alternatively, impose $c(P)\le N$ only for the unique prime with value $W$ in the definition of $D_N$. This variant gives $1+B_N$ as a lower bound uniformly whenever $S_N>0$, with the same upper bound.

## Exponent and an exact series

For $0<q<\infty$ oriented prime units of crossing costs $d_1,\dots,d_q$, the simplex count including the origin is
$$
 1+B_L^{\rm add}=\frac{L^q}{q!\prod_i d_i}+O(L^{q-1}).
$$
Indeed the unit cubes based at the lattice points cover the simplex of budget $L$ and lie within that of budget $L+\sum d_i$. Thus the ratio has order $N^q$. For $q=0$ the ratio is exactly one. For $q=\infty$ use any fixed finite list of $k$ prime units to obtain a lower bound of order $N^k$, for every $k$. Consequently $\lim_{N\to\infty}\log(D_N/S_N)/\log N=q$ in the extended sense.

An exact alternative with additive weights follows immediately from the bijection,
$$
 \sum_{V_R=W} z^{a(R)}
 =\left(\sum_{P\ {\rm prime},\,V_P=W} z^{c(P)}\right)
   \prod_{J\ {\rm prime},\,V_J=1}\frac1{1-z^{c(J)}}.
$$
Every coefficient is finite since $c\le a$ and only finitely many oriented types occur at bounded crossing number. Cancel the common initial power of $z$ and divide over $\mathbb Q[[z]]$. Removing factors through degree $n-1$ then exposes the number of prime units at crossing number $n$ as the coefficient at $n$. One may also mark genus since it is additive. No genus finiteness assumption is needed.

For optional smaller constants, [Qiu and Wang, Theorem 1.1, v2](https://arxiv.org/pdf/2407.10467v2) states $a(J)<16c(J)$ for nontrivial $J$. Using that result gives lower index $\lfloor(N+1)/16\rfloor$, upper index $32N-33$, and positivity for $N\ge959$. I checked the stated theorem, without independently reviewing its proof. The argument above uses only Lackenby's bound.

This verifies the revised ratio theorem. It gives no independent estimate of that ratio capable of determining $q$, so detection and finiteness remain open here.

## Audit of revised Sections 21–23

**Crossing ratio.** The printed bounds and limit follow from the estimates above. Section 16 is the correct reference for the growth of $B_N$. I ran the revised `factor.py` with `python3 -IB factor.py`. Its Euclidean and powering checks returned gcd degree zero and remainder $[0,1]$, in agreement with the independent matrix test. The script stores its own copy of the table. The test above verifies that copy against the TeX source.

**Bivariate product.** For fixed additive crossing cost $n$, the ordinary crossing number is at most $n$, so only finitely many genus terms occur. The nonzero prime series is invertible in $\mathbb Q(z)((x))$. The quotient lies in $\mathbb Z[z][[x]]$ by the bijection. Once all factors of cost less than $n$ are removed, only a single prime can contribute positive total cost $n$. This justifies extraction by both crossing number and genus.

**Rank weights.** In the reduced complexes identify the two marked labels by the basis map $X\otimes X\mapsto X$. This differs from multiplication, which would kill that tensor. Edges involving the marked component agree because $X\cdot1=X$, $X^2=0$ and $\Delta X=X\otimes X$. All other edges act on only one side. Over $\mathbb F_2$ there are no signs, so Künneth gives multiplicativity of total dimension. [Kronheimer and Mrowka, Corollary 1.3 and Proposition 1.4](https://arxiv.org/pdf/1005.4346) give rank greater than one over $\mathbb Q$ for nontrivial knots. Universal coefficients then give $h(p)\ge2$ over $\mathbb F_2$.

At fixed $N$ the denominator allows arbitrarily many summands. It equals the finite positive prime numerator times the product of the finitely many convergent geometric series for eligible prime units. This requires dropping the total crossing bound, as Section 23 does. For fixed $s>0$, $y\le-\log(1-y)\le y/(1-2^{-s})$ on $[0,2^{-s}]$. Exhaustion of all prime units proves the claimed equivalence, including the empty product. The argument leaves convergence open.
