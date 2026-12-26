# Review of crossing exteriors and a two-factor improvement

I reviewed [cross.md](cross.md) at SHA-256
`6f60d58aae1bba6c6394304bdbf267bd2756155570950e8890f3208ddcdcced5`
against [the Note 19 target](target.md) and its stated Notes 08–18 baseline. The three-factor proof is valid as stated. Below is a separate proof that **two nonmonomial factors suffice**. It uses two standard Jones evaluations and no numerical bounds. I give my independent check of the draft's finite calculation afterwards.

## A second unit slope forces irreducibility

Let a two-string tangle have a unit $E$-closure and let $P=a/F$ be nonmonomial in the notation of [Note 18](../jones-moment-18/fillings18.tex), with $x=-t=-A^{-4}$. If a second rational slope gives a unit, then $P$ is irreducible in $\mathbb Z[x,x^{-1}]$. In particular, in a stack of tangles each with a unit $E$-closure, **at most one factor can have nonmonomial $P_i$ if a second rational unit slope exists**. Order and repetitions are immaterial. No minimality, primeness or growth hypothesis enters this assertion.

### Reduction to one Laurent polynomial

Here are my checks of the endpoint calculation in the draft. Write $\bar f(x)=f(x^{-1})$, $s=d^2=2-x-x^{-1}$, $\Phi=x^2-x+1$ and
$$
 T=(x-1)^2/x=x+x^{-1}-2.
$$
The cap $F=a+db$ is a signed monomial in $A$. The common grading of $a,A^2b$ gives integral Laurent entries after division by $F$. In particular $P(1)=1$ and
$$
 A^2 b/F=(1-P)/(x-1).
$$
A vertical half twist fixes $E$ and shifts $P$ by a power $x^{\pm1}$. Thus we may impose $P'(1)=0$. At $x=1$, $d=0$ and $b/F=0$, so the vertical trace vanishes. The $I$-closure has determinant zero and must consist of two components. Hence the strings of the tangle have actual pairing $I$. The orientation coming from the $E$-closure extends across the $I$-closure, giving the same writhe in both planar diagrams. At $A=1$ their bracket ratio is therefore $-2$ by the Jones evaluation at $t=1$. Since
$$
 d(da+b)/F=1+(s-1)P,
$$
this gives $P(-1)=1$.

At $x=1$ the determinant of any rational filling $W$ is $|b_W(1)|$, using $A^2=-i$. The coprime slope coordinates $(a_W,A^2b_W)$ up to phase at this point, and classification of rational tangles, identify all determinant-one fillings as quarter-turned braids. Their entries are $((x^j-1)/d,1)$ up to phase, with $j=0$ the original cap. Each gives a knot by parity. Substituting the entries into the trace, dividing by $F$ and removing phases including $x^j$, I get
$$
 R_h=1+(x^h-1)Y,\qquad h=-j,\qquad
 Y=(s-1)(1-P)/s \ \in\mathbb Z[x,x^{-1}].
$$
Here the double zero at $1$ ensures divisibility by $s$. The modulus of $R_h$ on the circle is that of the Jones polynomial of the corresponding knot. At a second unit slope, $R_h$ is a signed monomial, necessarily $x^U$ since $R_h(1)=1$. Invert $x$ if necessary so $h=m>0$. This yields
$$
 Y=\frac{1-x^U}{1-x^m},\qquad P=1-\frac{(x-1)^2}{\Phi}Y. \tag{1}
$$
Nonmonomiality implies $U\ne0$. Integrality gives $m\mid U$. At primitive sixth roots $Y=0$, so $6\mid U$ and $6\nmid m$. Also $Y(-1)=0$, hence $m$ is odd. In both root arguments, if the denominator vanishes then the removable value is $X=U/m\ne0$.

For the two-factor improvement we need $12\mid X$. This follows here without computing the longitude linking number. Use the [Jones root evaluations as stated in Note 16](../jones-moment-16/three-strands.md) for the determinant-one knot at $h=2$. Its Jones modulus is one at $t=\pm i$ and at the primitive sixth roots, the latter because first homology of the double cover is trivial. Thus $|R_2(x)|=1$ at $x=i$ and at a primitive cube root $\omega$. If $U\equiv2\bmod4$, then $Y(i)=1\pm i$ since $m$ is odd. This gives $|R_2(i)|^2=5$. If $3\mid m$, then $Y(\omega)=X$ and $|R_2(\omega)|^2=1+3X(X-1)>1$ since $X$ is even and nonzero. It follows that $12\mid U$ and $\gcd(m,6)=1$, proving $12\mid X$. These are the divisibilities of [Note 12, equation (2)](../jones-moment-12/transport.md).

The draft's reciprocal-root exclusion already works with the weaker conditions preceding this paragraph. The identity
$$
 1-\bar P=x^{m-U}(1-P)
$$
shows that a common nonzero root $z$ of $P,\bar P$ has $z^{U-m}=1$. This exponent is odd and nonzero, so $\Phi(z)\ne0$. If $z^m\ne1$, then $Y(z)=1$ and $P(z)=z/\Phi(z)\ne0$. Otherwise $Y(z)=X$ and $P(z)=0$ requires $s(z)=-1/(X-1)$. This is negative for $X\ge2$ and a rational noninteger for $X\le-2$, both impossible since $s(z)$ is a nonnegative algebraic integer. In particular $P$ has no nonconstant factor reciprocal up to a Laurent unit.

### Recovering a polynomial from its squared modulus

Set
$$
 n=|X-1|\ge11,\qquad L=mn,\qquad
 B=\frac{x^L-1}{x^m-1}.
$$
By (1), $(\Phi/x)P=1+T(1-Y)$. If $X>0$, then $1-Y=-x^m B$. If $X<0$, then $1-Y=\bar B$. Therefore after inversion in the second case we have a Laurent polynomial
$$
 G=1+B A_0,\qquad A_0=-x^m T\ \text{or}\ T. \tag{2}
$$
I claim that any integral Laurent polynomial $J$ with
$$
 J\bar J=G\bar G,\qquad J(1)=1
$$
is a monomial times $G$ or $\bar G$.

**Step 1.** The span of $G$ is at most $L+1$, by the supports $[0,L+1]$ and $[-1,L-m+1]$ in (2). The extreme exponents of $J\bar J$ recover the span of $J$, so multiply $J$ by a monomial to put its support in $[0,L+1]$. At every $L$th root of unity which is not an $m$th root, $B=0$ and $|J|=1$.

Reduce $J$ modulo $x^L-1$ and group its coefficients $c_{rj}$ by the exponents $r+mj$, $0\le r<m$ and $0\le j<n$. Subtracting the sum over $m$th roots from the sum over $L$th roots in the discrete Parseval identity, with both sums divided by $L$, gives
$$
 \frac{n-1}{n}
 =\sum_r\left(\sum_j c_{rj}^2-\frac1n\left(\sum_j c_{rj}\right)^2\right)
 =\frac1n\sum_r\sum_{i<j}(c_{ri}-c_{rj})^2.
$$
A nonconstant integer row costs at least $n-1$ in the last double sum before division. Indeed, separating the $a$ minimum entries from the rest gives at least $a(n-a)\ge n-1$ unequal pairs. Equality forces a constant row with a single entry altered by $1$ or $-1$. Thus exactly one row has one such alteration. Each constant row is a multiple of $x^rB$ and $B\mid x^L-1$. Hence
$$
 J=\epsilon x^k+B R,\qquad 0\le k<L,\quad R\in\mathbb Z[x],\quad
 \deg R\le m+1.
$$
Evaluation at one gives $\epsilon=1$ since $1=\epsilon+nR(1)$ and $\epsilon=\pm1$.

**Step 2.** Write $J=x^k(1+B A)$ with $A=x^{-k}R$. Put
$$
 D=A-A_0,\quad E=A\bar A-A_0\bar A_0,\quad
 W=(x^m-1)\bar D-E .
$$
Expanding $J\bar J=G\bar G$, dividing by $\bar B$ and using $B/\bar B=x^{L-m}$ gives
$$
 x^{L-m} D+\bar D+B E=0,
 \qquad W=x^L\bar W. \tag{3}
$$
The second equality follows on multiplying the first by $x^m-1$.

We show $W=0$, allowing a change of the representative $k$ modulo $L$ at one end. Initially $E$ and $C_0=(x^m-1)\bar A_0$ are supported in $[-m-1,m+1]$, while $C=(x^m-1)\bar A$ is supported in $[k-m-1,k+m]$. Since $W=C-C_0-E$, there are three cases.

* For $2m+2<k<L-2m-1$, neither $C$ nor $x^L\bar C$ meets $[-m-1,m+1]$. The translates $x^L\bar C_0,x^L\bar E$ also miss that interval. Thus (3) forces $C_0=-E$, impossible since $\bar E=E$ and $C_0$ is either $(x^{-m}-1)T$ or $(x^m-1)T$, neither symmetric.
* For $k\le2m+2$, the upper exponent of $W$ is at most $3m+2$. Since $L\ge11m>2(3m+2)$ for every $m\ge1$, (3) gives $W=0$.
* For $k\ge L-2m-1$, replace $k$ by $k'=k-L$ and $A$ by
  $A'=x^{-k'}R+(x^m-1)$. This still represents $J=x^{k'}(1+B A')$ since $1+B(x^m-1)=x^L$. Now $A'$ is supported in $[0,3m+2]$, so the new $E$ and $W$ have upper exponent at most $3m+2$. Again (3) gives $W=0$.

**Step 3.** Use the representation just obtained. Symmetry of $E=(x^m-1)\bar D$ gives $D=-x^m\bar D$. Expanding $E$ in terms of $D$ now gives
$$
 \bar D\big((x^m-1)-A_0+x^m\bar A_0-D\big)=0.
$$
Consequently $A=A_0$ or $A=x^m-1+x^m\bar A_0$. The first choice gives $1+B A=G$, and the second gives $1+B A=x^L\bar G$. This proves the claim.

### Applying the claim

Write $P=fg$ in the integral Laurent ring. We have $f(1)g(1)=1$, excluding nonunit constant factors. Replace $f$ by $\bar f$ in $(\Phi/x)fg$, using the same inversion as in (2) if needed. The resulting $J$ satisfies both hypotheses of the claim. Since $\Phi/x$ is symmetric, cancellation shows that either $\bar f$ is associated to $f$ or $g$ is associated to $\bar g$. The reciprocal-root exclusion forces one factor to be a Laurent unit. This proves irreducibility.

Stacking multiplies $P_i$, and the longitude adjustment only changes the product by a Laurent unit. Thus two nonmonomial factors already exclude a second rational unit slope. A single factor with two unit slopes must have the special irreducible polynomial (1). No realization of this last possibility is asserted.
## Independent check of the draft's three-factor proof

This section uses the weaker divisibilities $m$ odd, $X\ne0$ even, $6\mid mX$. The above reduction through (1) and reciprocal-root test are sufficient. No use of (2) or (3) is needed.

* The lower bound $\log M(f)\ge\eta$ applies to every nonmonomial factor after a monomial shift, since it cannot be reciprocal up to sign. For an extreme coefficient of magnitude at least two, apply Jensen in the appropriate direction. Otherwise normalize the constant terms of $f$ and its reversal to $1$ by independent signs. Replacing the interior roots of $f$ as in the draft gives a denominator with no interior roots, constant term $M(f)$ up to phase and modulus $|f|$ on the circle. Its boundary zeros cancel with those of each numerator, since $f$ has real coefficients. The two quotients are disk maps with the same constant $a=1/M(f)$. Their coefficients at the first differing order $r$ differ by at least $a$. Averaging over the $r$ rotations and applying Schwarz to the resulting function of $z^r$ gives the bound $1-a^2$ on each. Hence $a\le2(1-a^2)$, as required.
* The numerator $H$ of the draft is precisely $(x^m-1)\Phi P$, so $M(H)=M(P)$. For $m=1$ the coefficient square and adjacent sums are $8,-5$. For $m\ge3$ they are $10,-6$, apart from the extra $-1$ adjacency when $U=m+3$. Thus the four-factor estimate is valid independently of the interpolation. For three factors Hermite interpolation of $\log y$ at seven double nodes is a majorant, because the fourteenth derivative is negative on $(0,\infty)$. One may omit the finitely many zeros of $H$ in integration, since $\log |H|$ has only integrable singularities there.
* In the draft's code the reduced logarithm and $\log2$ each have tail bounded by $2\cdot 3^{-61}/(1-1/9)$. The powers of two at the nodes range from $-1$ to $5$, so $10^{-25}$ covers the combined error per node. The added uncertainty uses the absolute value of each multiplier before taking the rational ceiling at scale $10^{35}$. All powers of $y$ are nonnegative. The sums of squares for each $H^j$ are exact by Parseval.
* In powers through 13, exponent collisions require $a+m(b+Xc)=0$ with $|a|\le26$ and $|b|,|c|\le13$. If $m>26$ then $a=0$ is necessary, so replacing $m$ by $27$ preserves all collisions and divisibility by six of $mX$. If $|X|>39$ the inequality $|Xc|\le39$ forces $c=0$, so $42$ suffices for either tail. Replacing parameters with representatives may add cases to the set of required checks, which is harmless.
* The draft's script printed `336 27 2 1474894`. I independently expanded the powers first in three variables, grouped equal exponents only after specialization, and solved the linear system for integration weights by exact elimination. This gave 119 distinct moment vectors for the 336 pairs. The unique maximizing representative was $(27,2)$ with upper bound between $1.47489493151937491847$ and $1.47489493151937491849$. Finally
$$
 1.476<12\left(\frac7{57}+\frac{(7/57)^3}{3}\right)
 <6\log(1.28)<6\eta.
$$
Thus the strict contradiction $2\log M(P)<6\eta$ for three factors is valid.

### Independent computation

The rational code below inverts the matrix of evaluations and first derivatives to integrate the Hermite polynomial directly. Keeping odd powers through $79$ gives total error below $10^{-35}$ per node by the same geometric bound with $81$ in place of $61$.

```python
from fractions import Fraction as F
from collections import defaultdict

nodes=[F(i,10) for i in (9,48,149,277,407,528,611)]
N=14
def bounds(x):
    k=0
    while x>2: x=x/2; k+=1
    while x<1: x*=2; k-=1
    def atanh2(q):
        z=(q-1)/(q+1)
        return sum(2*z**j/j for j in range(1,80,2))
    b=atanh2(x)+k*atanh2(F(2))
    return b-F(1,10**35),b+F(1,10**35)
B=[bounds(t) for t in nodes]
A=[]
for i,t in enumerate(nodes):
    for v in ([t**j for j in range(N)], [j*t**(j-1) for j in range(N)]):
        A.append(v+[F(j==len(A)) for j in range(N)])
for j in range(N):
    p=next(i for i in range(j,N) if A[i][j])
    A[p],A[j]=A[j],A[p]
    A[j]=[v/A[j][j] for v in A[j]]
    for i in range(N):
        if i!=j: A[i]=[u-A[i][j]*v for u,v in zip(A[i],A[j])]
def upper(mom):
    weights=[sum(mom[j]*A[j][N+i] for j in range(N)) for i in range(N)]
    return sum(max(weights[2*i]*b for b in B[i])+weights[2*i+1]/t
               for i,t in enumerate(nodes))
terms={(0,1,0):1,(1,1,0):-1,(2,1,0):1,(1,0,0):-1,
       (0,0,1):-1,(1,0,1):2,(2,0,1):-1}
powers=[{(0,0,0):1}]
for k in range(1,N):
    val=defaultdict(int)
    for (i,j,l),b in terms.items():
        for (a,r,c),u in powers[-1].items():
            val[a+i,r+j,c+l]+=b*u
    powers.append(val)
def moments(m,X):
    mom=[]
    for power in powers:
        coeff=defaultdict(int)
        for (a,b,c),v in power.items(): coeff[a+m*(b+X*c)]+=v
        mom.append(sum(v*v for v in coeff.values()))
    return tuple(mom)
data={(m,X):moments(m,X) for m in range(1,28,2)
      for X in range(-42,43,2) if X and m*X%6==0}
d={mom:upper(mom) for mom in set(data.values())}
u,mx=max((d[mom],key) for key,mom in data.items())
print(len(data),len(d),mx,10**30*u//1,data[mx])
assert u<F(1476,1000)
print("maximum cases", [key for key,mom in data.items() if d[mom]==u])
z=F(7,57)
assert F(1476,1000)<12*(z+z**3/3)
```

## Other consequences checked

I used the results cited in the local Notes as inputs, including rational tangle classification, the knot and link determinant formulas, the two special Jones evaluations above, the prime tangle criterion, the hyperbolic family of [Note 10](../jones-moment-10/composition.tex), and the degree-two volume estimate of [Note 17](../jones-moment-17/curvature17.tex). This is a check of their application here. I did not audit all of the earlier Notes or their external sources.

**Minimum diagrams and (G).** The original chart gives a single-string closure at cost $\le n-1$ after discarding one string. If a local knot occurs, it is the whole prime $K$ up to reversal. For a rational stripped remainder its corresponding arc is boundary parallel, so that particular single-string closure is $K$ itself. This is precisely the case ruled out by minimality. For a nonrational remainder there could be additional summands in the shorter closure. The draft correctly preserves this possibility and works thereafter with stripped tangles. Without a local knot, a rational tangle would give a genus-one double cover of determinant one, hence $S^3$, impossible for nontrivial $K$. A stripped nonrational remainder has no separating disk since both separated arcs would be trivial. The [prime tangle argument](../jones-moment-12/joint-review.md) then applies. At least one site's lifted core is homotopically nontrivial by the [Wirtinger argument](../jones-moment-18/fillings18.tex), so its exterior is irreducible and does not contain any local summand.

Local units leave $P$ unchanged. A monomial $P$ on a stripped tangle becomes $1$ after twists and forces $b=0$. This gives the scalar identity with $I$ up to a signed monomial. In the [Note 12 scalar argument](../jones-moment-12/joint-review.md), transporting the unknot cap to $I$ changes costs by a fixed amount. Gluing to the stripped tangle then yields knots by the absolute Jones evaluation at one, and units by the knot value and derivative there. The incompressible gluing retains the variable hyperbolic piece with the other pieces fixed, so the prime knots stay distinguishable. The exponential family at linear cost and bounded bridge number gives (G). Hence under failure of (G) every site has nonmonomial $P_i$, exactly the required input to the two-factor result.

**Quantitative estimates.** For $J(P)$ in the draft, the analytic damping factor has boundary modulus $e^{-\log^+|P|}$, so the same coefficient estimate gives $J(P_i)\ge\eta$ without a reciprocity restriction. Thus $J(Q_i)=2J(P_i)\ge2\eta$. The small-diameter argument works because every translate by $-u_n$ is strictly below the largest infimum in a norming direction. For fewer than $k$ nonempty sets one can decrease $k$ first. The Pascal recursion for the sum of the $k$ largest coefficients includes padding by zeros. For each block, the fourth moment gives the stated $1/\sqrt3$ scalar lower bound, and Cauchy–Schwarz gives the $1/12$ success probability. A successful block's common sign changes half the signed sum by the entire block sum. Its norm exceeds $2R$ since $10/(2\sqrt3)>2$. Thus conditioning and rescaling indeed give $O((1+R)/\sqrt n)$ with an absolute constant. The logarithms of $Q_i$ are in $L^1$, and their nonnegative means imply the factor $1/4$ in the draft's (3).

In (4) the integral shears are correct. In $(a,c)=(a,A^2 b)$ coordinates the quarter turn is $(c,-x^{-1}a)$ up to phase, so conjugating the inverse vertical shear gives $(x^{-1}a+c,c)$. Reflection changes a slope sign at $1$ and preserves moduli. The nonnegative Laurent representatives thus give $|b|\le D$. The swapped reflected identity gives $|da|\le D+\sqrt{D^2+4}\le4D$, yielding the draft's $|dv aP|\le8D+4|V_L|$. Jensen controls $\int\log^-|a|$ by $\log(4D)+\int\log^-|d|$. For the second estimate use $D\le\|V_L\|_1$ before taking logarithms of the right side. This proves uniformity in slope. The lower bound for the coefficient mass transfers to crossing number and reduced mod-two rank by the bracket sum and graded Euler characteristic. The exceptional set is determined by the $Q_i$, since all relevant products have modulus fixed by them.

**Reflected and stripped stacks.** A reflected product has symmetric nonconstant $P$, already contradicting the reciprocal-root test for any second unit. Its derivative at one vanishes, so the actual marking has determinant-one competitors $j=\pm2$. Switching one crossing restores the distinguished filling, and the Jones values differ. The cost $2n|S|+2$ counts the full original exteriors and the two half twists. For $k\ge2$ the product region in the [Note 18 stacking construction](../jones-moment-18/fillings18.tex) becomes a circle fibration over a sphere with $k$ holes and at most one cone. The cyclic cover in the draft removes the cone and leaves at least two boundaries. This includes the ordinary annulus when $k=2$ and the slope has distance one from the fiber. Incompressibility and irreducibility survive the gluing. The resulting closed cover contains an incompressible torus, and the stripped knot is nontrivial and prime. Restoring local knots multiplies Jones polynomials by one. Their volume contribution belongs to the full knot and need not occur in the stripped prime, precisely as claimed.

## Scope for the original questions

Under failure of (G), **every stack with at least two actual sites, repetitions allowed, has only its distinguished rational unit slope**. A second slope on one such stack would imply (G). This strengthens the three-site conclusion and leaves the draft's other estimates intact. A second slope on a single nonmonomial exterior would force (1) with $P$ irreducible, but this does not exclude that possibility. No argument here supplies a competing unit slope from a single prime exception. The global detection question and the possibility of positive finite $q$ remain open. These results give no new bound on crossing number or reduced mod-two rank of an exception itself, and no unconditional count of prime exceptions.
