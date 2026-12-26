# Simultaneous bounds for the crossing exteriors

Working draft for [Note 19](target.md), based on Jones-Vassiliev-Polynomial `9886e08473f894aaa4a4941c458e15037a510631` and Notes 08–18. The questions are whether ordinary normalized $V_K=1$ detects the unknot of the three-sphere and whether the number $q$ of oriented nontrivial prime exceptions can be positive and finite. Both remain open here.

## A dichotomy on actual minimum diagrams

Write $p_b(N)$ for the number of oriented prime units of bridge number at most $b$ and crossing number at most $N$. Here a unit is a knot with $V=1$. Consider the alternative
$$
       \liminf_{N\to\infty}N^{-1}\log p_b(N)>0
       \quad\text{for some fixed }b. \tag{G}
$$
Suppose (G) fails. Take **any nontrivial prime unit** $K$ and **any minimum diagram**, with $n=c(K)$ crossings. In particular one could take a least-crossing nontrivial prime unit if there is one. We never assume its crossing number is least among composite units too.

At each site $i$ remove the crossing ball. Mark its exterior tangle $T_i$ so that the old filling is the horizontal cap $E$. This costs at most one boundary half twist and a rotation, so the resulting picture costs at most $n$ crossings. Write $Q_i$ for the reflected polynomial of [Note 18, Theorem 4](../jones-moment-18/fillings18.tex). Let
$$
  J(P)=\int_{|x|=1}\log^+|P(x)|\,d\mu,\qquad
  \eta=\log((1+\sqrt{17})/4),
$$
using uniform probability measure. Then all the following hold.

1. **Every site** has $J(Q_i)\ge2\eta$. After removing any local knots from $T_i$, its double branched cover is irreducible with incompressible torus boundary. At least one site needs no such removal.
2. For $S\subseteq\{1,\ldots,n\}$ stack just the $T_i$ with $i\in S$, once each. Any ordering works. The $E$-cap recovers $\#^{|S|}K$ up to orientations. **For every $|S|\ge3$, no other rational filling can give a unit.** This remains true with repetitions. For each real $r\ge0$, all but a fraction at most $C(1+r)/\sqrt n$ of the subsets have size at least two and satisfy (1) simultaneously for every rational slope other than $E$ giving a knot $L$. Write $L_0$ for the knot obtained by removing any local knots originally in the selected exteriors.
$$
 \begin{aligned}
 &L_0\text{ is prime},\quad V_L=V_{L_0},\quad
 \mathcal V(\Sigma_2(L))\ge |S|\mathcal V(\Sigma_2(K)),\\
 &\min\{c(L)\log 4,\ \log\operatorname{rk}\widetilde{Kh}(L;\mathbb F_2)\}
     \ \ge\ \log\|V_L\|_1\ >r .
 \end{aligned} \tag{1}
$$
Here and below $C$ denotes an absolute constant. The crossing number and rank bounds also hold for $L_0$. The exceptional set can be chosen from the $Q_i$ alone and is independent of order and slope.
3. Stack also the reflected copy of each selected $T_i$, in any order. For **every nonempty** $S$, all competing rational knot fillings now give **nonunits** with the same Jones polynomial as the prime remaining after the same removal, with volume at least $2|S|\mathcal V(\Sigma_2(K))$. The same exceptional-fraction bound as in (1) controls the stronger threshold $r$. Here one can select a competitor with determinant one, at crossing change distance one from $\#^{|S|}(K\#\bar K)$ up to orientations and with a diagram of at most $2n|S|+2$ crossings. In this paragraph $\bar K$ denotes the mirror.

For example $r=n^{1/3}$ costs an exceptional fraction $O(n^{-1/6})$. These are proportions of subsets of labelled sites, with no knot-type multiplicity claim. The upper bound on the exception fraction can of course exceed one. The point is uniformity over diagram and knot, without first inserting a fixed auxiliary tangle into the diagram. The second assertion uses no reflected copies or repetitions. These consequences restrict attempts to get unit fillings by combining actual crossing exteriors. They give no direct bound for $c(K)$ or the rank of $K$ itself.

## The role of minimality and the exponential alternative

Use the tangle conventions of [Note 18, §§2–3](../jones-moment-18/fillings18.tex), with $x=-t$, $s=d^2=2-x-x^{-1}$, $v=1-s$. In the basis $I,E$ write the bracket $aI+bE$, $F=a+db$. The $E$-cap reads $F$ and the vertical trace reads $d a+b$. For our tangles $F$ is a signed monomial in $A$, since the cap is a unit. Thus $P=a/F\in\mathbb Z[x^{\pm1}]$ by the common exponent classes of $a,A^2b$. It satisfies $P(1)=1$. The reflected identity gives $Q=P\bar P$, where the bar on polynomials sends $x$ to $x^{-1}$. The entries $P$ multiply under stacking. A vertical boundary half twist preserves the $E$ slope and multiplies $P$ by $x$ or $x^{-1}$ according to hand.

A nontrivial local knot on a string would be a connected summand of $K$ and therefore, by primeness, have the whole type of $K$ up to reversal. Keep only the exterior arc containing it and close its two ends by a boundary arc inside the empty crossing disk, ignoring the other string. In this argument use the original crossing chart. The new knot has a diagram with at most $n-1$ crossings. A priori the single-arc closure can have additional summands, so this observation alone would not suffice. We next justify the exact use of this shorter diagram.

Suppose there is a local $K$. Removing its ball and replacing that portion by a trivial arc gives a two-string tangle $T_0$ whose old crossing closure is the unknot. If $T_0$ is rational, each individual arc of $T_0$ is trivial as a one-string tangle. This follows by forgetting the other arc in the rational boundary homeomorphism. Thus the earlier single-arc closure is exactly $K$, a contradiction. If $T_0$ is nonrational, its cover is irreducible and boundary incompressible since the unknot closure rules out any local knots. In this case the original cover does have a closed summand. We must therefore account for the possibility of such a hidden local knot separately.


Accordingly write $T_i^0$ for the result after removing any local knot. There can be at most one nontrivial local factor. The $E$-closure is $K$ or the unknot. There are no local knots left, and $T_i^0$ cannot be rational. Indeed the case with removal was just proved. Without removal, a rational tangle would give a union of two solid tori upstairs, and determinant one forces $S^3$, impossible for nontrivial $K$. We use the prime tangle criterion as in [Note 12, review §4](../jones-moment-12/joint-review.md) and [Note 10](../jones-moment-10/composition.tex) for the irreducible, boundary-incompressible cover. At least one original exterior has irreducible cover by the Wirtinger argument of [Note 18, §7](../jones-moment-18/fillings18.tex). There the overpass and incoming underpass give distinct involutions modulo meridian squares at some crossing, so the lifted core in $\Sigma_2(K)$ cannot lie in a ball. This exterior has no nontrivial local knot. We use [Note 17, §§15–16](../jones-moment-17/curvature17.tex) for $\mathcal V(\Sigma_2(K))\ge0.9427$.

A local unit multiplies the whole bracket by a signed monomial, leaving $P$ unchanged. If $P$ were a monomial it would be $x^j$ by $P(1)=1$. Shift by boundary half twists to make $P=1$, hence $b=0$. The stripped prime tangle then has the same bracket as the identity tangle up to a signed monomial. This implies (G) by the scalar tangle argument of [Note 12, review §4](../jones-moment-12/joint-review.md). Concretely glue it in place of the identity cap to the exponential family of unknot closures with mutually distinct hyperbolic exterior covers of [Note 10, §§8–10](../jones-moment-10/composition.tex). The Jones brackets remain signed monomials, giving knots by absolute bracket at one and units by the normalized value and derivative there. Incompressibility on both sides gives irreducibility and preserves the hyperbolic marker, so the knots are prime and distinct. Each substitution has fixed cost and bounded extra bridge number. This contradicts the assumed failure of (G).

This shows what minimality contributes. It rules out the combination of a rational remainder with a local copy of $K$. A curl of an arbitrary diagram can have exactly that form. We do not assume the crossing-number monotonicity of connected summands to rule out a nonrational remainder with a local copy. If one assumes $c(K\#H)\ge c(K)$ for all $H$, the shorter single-arc closure argument removes this caveat and $L=L_0$ throughout.

## An absolute integral bound and subset concentration

Every integral Laurent polynomial $P$ with at least two nonzero coefficients satisfies $J(P)\ge\eta$. Shift to an ordinary polynomial with nonzero constant. A constant term of modulus at least two suffices by Jensen. Otherwise arrange $P(0)=1$. Put $u=\log^+|P|$ on the unit circle and
$$
  g(z)=\exp\left(-\int\frac{\zeta+z}{\zeta-z}u(\zeta)\,d\mu(\zeta)\right)
  \qquad (|z|<1).
$$
Both $g$ and $gP$ are bounded by one. Indeed the Poisson integral of the continuous $u$ has boundary values $u$ uniformly, so apply the maximum principle on concentric disks. Both functions take $a=e^{-J(P)}$ at zero. Their coefficients at the first nonconstant degree $k$ of $P$ differ by at least $a$ in modulus. For an analytic function bounded by one with constant term $a$, each positive-order coefficient has modulus at most $1-a^2$. Average over the $k$ rotations to obtain a function of $z^k$ and use Schwarz's lemma after moving $a$ to zero. Thus $a\le2(1-a^2)$, which proves the claim. In particular $J(Q_i)=2J(P_i)\ge2\eta$.

Here is the concentration estimate used for genuinely different sites, with no independence assumption on their polynomials. In a real $L^1$ space, if $\|u_i\|\ge1$ for $1\le i\le n$, a uniform random subset satisfies
$$
 \sup_b\Pr\left(\left\|\sum_{i\in S}u_i-b\right\|\le R\right)
          \le C(1+R)/\sqrt n . \tag{2}
$$
The argument for small sets works in any real normed space. For sets of diameter strictly less than one, use the following form of the Kleitman counting argument. The number of subset sums, counted with multiplicity, in any $k$ disjoint such sets is at most the sum $B(n,k)$ of the $k$ largest binomial coefficients of order $n$, padded with zeros. Take a norming functional of $u_n$. Of the $k$ sets choose one with greatest infimum for this functional, ignoring empty sets. It misses every translate of every set by $-u_n$, since each has functional range of length less than one. Thus the counts on the first $n-1$ vectors are bounded by $B(n-1,k+1)$ for the $k$ translates and the chosen set, plus $B(n-1,k-1)$ for the remaining sets. Their sum is $B(n,k)$ by Pascal's rule, and the cases $n=0$ and $k=0$ start the induction. In particular one such set has probability at most $C/\sqrt n$.

For an $L^1$ block of $m$ vectors let $Z=\|\sum\epsilon_i u_i\|_1$ for independent fair signs and $A=\int(\sum |u_i|^2)^{1/2}$. Then $A\ge\sqrt m$ by the pointwise comparison with $\sum|u_i|/\sqrt m$, $\mathbb E Z\ge A/\sqrt3$ by the scalar fourth moment bound and interpolation, and $\mathbb E Z^2\le A^2$ by Cauchy–Schwarz inside the double integral. Indeed at each point the scalar signed sum has fourth moment at most three times the square of its second moment. Consequently $\Pr(Z\ge A/(2\sqrt3))\ge1/12$ by Cauchy–Schwarz.

Write the subset sum as half the total plus half a signed sum. Divide into blocks of $m=\lceil100(1+R)^2\rceil$ sites and expose independent signs inside them. Give each block an extra independent common sign, which keeps all site signs independent and fair. Except with probability $O(1/h)$, at least $h/24$ of the $h=\lfloor n/m\rfloor$ full blocks have signed sum of norm $>2R$, by independence and Chebyshev. We may assume $h\ge 2$, as otherwise (2) is trivial after increasing $C$. Condition on the internal signs and on all unused common signs. Each successful block now gives a subset choice with difference vector of norm $>2R$. Scaling by the smallest such norm reduces the desired ball to a set of diameter less than one. The preceding count gives $O(1/\sqrt h)$, proving (2).

Apply (2) to $u_i=(2\eta)^{-1}\log Q_i$ on the circle. Values at the finite zero sets can be changed arbitrarily. Jensen gives $\int\log Q_i\ge0$, so
$$
 J\left(\prod_{i\in S}P_i\right)
       \ \ge\ \tfrac14\left\|\sum_{i\in S}\log Q_i\right\|_1 . \tag{3}
$$
For the reflected stack the left hand side doubles. Thus for any fixed absolute $C_0$ the fraction with left hand side at most $2r+C_0$ is $O((1+r)/\sqrt n)$. The same bound accommodates the $n+1$ subsets of size below two.

## A uniform estimate for arbitrary slopes

The following bound uses no repetition. Let $T$ be any two-string tangle with a unit $E$-cap and $P=a_T/F_T$. If $W\ne E$ is rational and the vertical trace of $TW$ is a knot $L$ of determinant $D$, then for an absolute constant $C_0$,
$$
 J(P)\le J(V_L)+2\log D+C_0,\qquad
 J(P)\le \log\|V_L\|_1+\log D+C_0
              \le 2\log\|V_L\|_1+C_0 . \tag{4}
$$
Choose the marking fixing the cap in which the homological longitude of $T$ is $I$. This costs some number of boundary half twists, which do not change $J(P)$. The slope exists because at $x=1$ the normalized coordinates $(a_T,A^2 b_T)/F_T$ are $(1,j)$ with $j$ integral, by the bracket grading. A half twist adds one to $j$. After adjustment the vertical trace formula gives $D=|b_W(1)|$, with absolute values interpreted using $A^2=-i$ there. The through entry $a_W$ is nonzero as a polynomial, since $W\ne E$.

Write $a,b$ for the entries of $W$. We have $|b|\le D$ everywhere on the circle. To see this use $(a,c)=(a,A^2 b)$ up to phase. The positive shears
$$
       (a,c)\longmapsto(a,a+xc),\qquad
       (a,c)\longmapsto(x^{-1}a+c,c)
$$
are a half twist and the conjugate inverse by a quarter turn. At $x=1$ these generate every coprime nonnegative pair from the axes by the Euclidean algorithm. They preserve nonnegative Laurent coefficients. Reflection changes the sign of the slope and does not change the bound. By the classification of rational tangles these cover every slope. This proves the claim on $|b|$ and also shows that only $E$ has $a=0$.

Rationality gives the swapped reflected identity
$$
       |b+d a|^2=v|b|^2+s\le D^2+4 .
$$
Thus $|d a|\le4D$. The trace equation is
$$
       |a+db-vPa|=|d|\,|V_L|.
$$
Multiply by $|d|$ to obtain $|d v a P|\le8D+4|V_L|$. Now $\int\log^-|d v|=O(1)$, while
$$
  \int\log^-|a|\le \int\log^+|a|
      \le\log(4D)+\int\log^-|d|
$$
by integrality up to phase and Jensen. Taking positive logarithms after division proves (4), using $D\le\|V_L\|_1$. This estimate is weaker than [Note 18, Theorem 2](../jones-moment-18/fillings18.tex) for the limiting rate of $J(V_L)$ at unbounded $D$. It is uniform without an asymptotic error even when all tangle factors differ. Equations (3) and (4) prove the exceptional-fraction assertion of (1), since the graded Euler characteristic bounds $\|V_L\|_1$ by reduced mod-two rank and the bracket state sum bounds it by $4^{c(L)}$.

## Four factors exclude every other rational unit filling

The following is independent of the probability estimate. Let $T_1,\ldots,T_k$ be **any** two-string tangles with unit $E$-caps and nonmonomial $P_i=a_i/F_i$. If $k\ge4$, the $E$ slope is the **only** rational unit filling of their stack. No primeness, minimality or failure of (G) enters this algebraic assertion. More generally, having any further rational unit filling forces all $P_i$ to have no nonconstant reciprocal factor. The direct estimate leaves three factors open. The exact refinement immediately below resolves that case.

First adjust the longitude of the stack to $I$ as in (4), so the new $P$ is a monomial times $\prod_iP_i$ and $P(1)=1,\ P'(1)=0$. We also have $P(-1)=1$. In fact the $I$-closure has determinant zero, so it consists of two components. Orient the $E$-cap knot and use the same string orientations for the $I$-closure, which is possible since the actual pairing is $I$. Both planar closures have the same writhe. At $A=1$ their bracket ratio $(d a_T+b_T)/F_T$ therefore equals $-2$, the two-component link Jones value there. Equivalently $d(d a_T+b_T)/F_T=1+(s-1)P=4$ at $x=-1$.

Any other unit slope has determinant one, hence gives $W=((x^j-1)/d,1)$ up to phase, $j\ne0$, by the rational calculation above. Dividing the trace expression by $x^j$, we obtain a signed monomial
$$
      1+(x^{-j}-1)Y,\qquad Y=(s-1)(1-P)/s .
$$
Here $Y$ is integral Laurent because $1-P$ vanishes to second order at one. The displayed Laurent monomial is $x^U$ for some integer $U$, since it takes the value one at one. Set $m=-j$ and replace $x$ by its inverse if necessary so $m>0$. Thus
$$
      Y=\frac{1-x^U}{1-x^m},\qquad
      P=1-\frac{(x-1)^2}{x^2-x+1}\frac{1-x^U}{1-x^m}. \tag{5}
$$
This recovers the part of [Note 12's endpoint calculation](../jones-moment-12/transport.md) needed here. We have $U\ne0$ since $P$ has positive span, and $m\mid U$ by Laurent integrality of $Y$. The factor $s-1$ makes $Y$ vanish at primitive sixth roots, so $6\mid U$ and $6\nmid m$. Also $Y(-1)=0$, so $m$ is odd. Consequently $X=U/m$ is a nonzero even integer.

**No reciprocal factor.** Put $k'=U-m$, which is odd and nonzero. Formula (5) gives
$$
      1-P(x^{-1})=x^{-k'}(1-P(x)).
$$
Thus if $z$ and $z^{-1}$ are both roots of $P$, then $z^{k'}=1$, excluding primitive sixth roots. If $z^m\ne1$ then $Y(z)=1$ and $P(z)=z/(z^2-z+1)\ne0$. If $z^m=1$ then $Y(z)=X$ and $P(z)=0$ would imply $s(z)=-1/(X-1)$. This is negative for $X\ge2$. For $X\le-2$ it is a rational noninteger, whereas $s(z)$ is an algebraic integer. Both cases are impossible.

**Lower bound on Mahler measure.** Write $M(f)=\exp\int\log|f|\,d\mu$. If a real integral polynomial $f$ with nonzero constant is nonreciprocal up to sign, then $\log M(f)\ge\eta$. If either extreme coefficient has absolute value at least two, use Jensen on $f$ or its reversal. Otherwise choose signs for $f$ and its reversal $f^*$ giving both constant term one. Form an analytic function $g$ with constant $1/M(f)$ and boundary modulus $1/|f|$, such that both $gf$ and $gf^*$ are bounded by one. Explicitly construct $1/g$ by factoring $f$ and replacing every factor $z-\alpha$ with $|\alpha|<1$ by $1-\bar\alpha z$, then choose a constant phase making its value at zero positive. The boundary moduli agree, all boundary zeros cancel in the ratios by conjugate pairing, and the denominator has no interior zero. At the first differing coefficient of $f,f^*$ the two analytic products differ by at least $1/M(f)$, so the earlier disk coefficient estimate proves the bound.

**Upper bound on (5).** Put
$$
   H=(x^2-x+1)(x^m-1)P
     = x^{m+2}-x^{m+1}+x^m-x-x^{U+2}+2x^{U+1}-x^U .
$$
All prefactors have Mahler measure one. Write $h_i$ for the coefficients of $H$. For $m=1$, the $x$ terms cancel and $\sum h_i^2=8$, $\sum h_i h_{i+1}=-5$. For $m\ge3$, the three displayed blocks have disjoint supports since $|U|\ge6$ and $U\ge2m$ or $U<0$. Then $\sum h_i^2=10$ and $\sum h_i h_{i+1}\le-6$. The only additional adjacency possible is $U=m+3$, contributing $-1$. Multiply by $1+3x/5$, also of Mahler measure one. Jensen and Parseval give
$$
    M(P)^2\le (1+9/25)\sum h_i^2+(6/5)\sum h_i h_{i+1}
              \le32/5 .
$$
But $e^{8\eta}=((1+\sqrt{17})/4)^8>32/5$. Every nonmonomial $P_i$ is nonreciprocal up to a Laurent unit by the root test above. Their Mahler measures multiply, contradicting this upper bound when there are four or more. The proof in fact bounds the number of nonconstant irreducible factors of $P$ with multiplicity by three.

## Exact refinement to three factors

A short finite computation sharpens the four-factor conclusion to **three**, without the stronger divisibilities in [Note 12](../jones-moment-12/transport.md). Thus for any three or more of these tangles, including repetitions, only the distinguished rational slope can give a unit. This refinement is independent of the preceding analytic argument for four.

For $H$ above put $y=|H|^2$. Interpolate $\log y$ in value and derivative at the seven positive rational nodes in the following Python code, by a polynomial of degree at most 13. The Hermite remainder is nonpositive for $y>0$ since the fourteenth derivative is negative and the node factors are squared. Hence twice $\log M(P)$ is at most the integral of that polynomial. At each node $t$ the code uses the Lagrange cardinal polynomial $L$, its derivative at $t$ named slope, and the two Hermite terms $h\log t+g$, with $h=L^2(1-2(y-t)L'(t))$ and $g=L^2(y-t)/t$.

Each coefficient is rounded upward. The truncated series for $\log$ after reducing to $[1,2]$ has error at most $2(1/3)^{61}/(1-1/9)$ per term of the form $\log 2$ or the reduced logarithm, so the total error per node is below $10^{-25}$. Since $y\ge0$, these rounds preserve the upper bound. Parseval gives the integral of $y^k$ as the sum of squares of the coefficients of $H^k$.

For $0\le k\le13$, two terms of $H^k$ coincide in exponent precisely when
$$
     a+m(b+Xc)=0,\qquad |a|\le26,\quad |b|,|c|\le13
$$
for the differences of their respective exponents in $x,x^m,x^{Xm}$ viewed as independent monomials. For $m>26$ this is the same condition as for $m=27$. For $|X|>39$ it forces $c=0$, so $X$ may be replaced by $42$. Thus the given finite ranges cover all odd $m>0$ and nonzero even $X$ with $6\mid Xm$. The output is `336 27 2 1474894`. It proves $2\log M(P)<1.476<6\eta$ (the last comparison also follows by using the first two positive terms of the same logarithm series at $1.28<(1+\sqrt{17})/4$). This contradicts three nonreciprocal factors.

```python
from collections import defaultdict
from fractions import Fraction as Q

def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c

def series(x):
    z=(x-1)/(x+1)
    return sum(2*z**j/j for j in range(1,60,2))

def log_approx(x):
    k=0
    while x>=2: x/=2; k+=1
    while x<1: x*=2; k-=1
    return k*series(Q(2))+series(x)

nodes=[Q(i,10) for i in (9,48,149,277,407,528,611)]
bounds=[0]*14
for t in nodes:
    L=[Q(1)]
    slope=0
    for s in nodes:
        if s!=t:
            L=mul(L,[-s/(t-s),1/(t-s)])
            slope+=1/(t-s)
    h=mul(mul(L,L),[1+2*t*slope,-2*slope])
    g=mul(mul(L,L),[-1,1/t])
    for i in range(14):
        bounds[i]+=h[i]*log_approx(t)+abs(h[i])*Q(1,10**25)+g[i]
scale=10**35
coeff=[-((-x*scale)//1) for x in bounds]
def check(m,X):
    f={0:1}
    total=coeff[0]
    for c in coeff[1:]:
        nxt=defaultdict(int)
        for i,v in f.items():
            for j,w in ((m+2,1),(m+1,-1),(m,1),(1,-1),
                        (m*X+2,-1),(m*X+1,2),(m*X,-1)):
                nxt[i+j]+=v*w
        f=nxt
        total+=c*sum(v*v for v in f.values())
    return total
vals=[(check(m,X),m,X) for m in range(1,28,2)
      for X in range(-42,43,2) if X and (X*m)%6==0]
u,m,X=max(vals)
assert 1000*u < 1476*scale
print(len(vals),m,X,10**6*u//scale)
```

## Why one reflected pair already isolates its cap

For the reflected stack we have $P=\prod_{i\in S}Q_i$, a symmetric Laurent polynomial. It has positive span for nonempty $S$ since span adds under multiplication. It satisfies $P(1)=1$ and $P'(1)=0$. In the actual marking,
$$
      (A^2 b_T)/F_T=(1-P)/(x-1),
$$
so the longitude already equals $I$. A competing unit would have determinant one. Up to phase all determinant-one $W$ have coordinates
$$
       (a_W,b_W)=((x^j-1)/d,1), \qquad j\in\mathbb Z,
$$
by a quarter turn of a vertical braid, since $|b_W(1)|=1$. The cap is $j=0$. Substituting into the trace gives the reduced bracket up to phase as
$$
       1+(x^j-1)B,\qquad B=P+(1-P)/s .
$$
Here $B$ is symmetric Laurent integral by the double zero of $1-P$ at one. If this is a unit output at $j\ne0$, its bracket has modulus one on the circle. Taking squared moduli gives
$$
       (2-x^j-x^{-j}) B(B-1)=0 .
$$
But $B=1$ forces $P=1$, and $B=0$ would require $vP=1$ with $v$ a nonunit Laurent polynomial. This excludes every competing unit. Taking $j=2$ has determinant one and gives a knot by parity. Switching a crossing in the two half twists cancels both, yielding the $E$-cap. The Jones values differ, so the distance is exactly one.

## The topology of the stacks

For $k\ge2$ stripped tangles the cover of a stack is obtained by attaching their covers to a product of a disk with $k$ holes and a circle. The fiber at all boundaries is $E$, as seen by lifting the disks separating stacked pairs to annuli. Any other rational filling caps the outer boundary of the base by a disk with at most one cone point. The base becomes a sphere with $k$ holes and at most one cone point. This Seifert manifold has incompressible boundary and is irreducible, including the case $k=2$ with no cone, which gives a torus product. One may use the surface cover argument in [Note 18, §9](../jones-moment-18/fillings18.tex), or for one cone of order $p$ take the cyclic orbifold cover sending the cone loop and one boundary loop to opposite generators of $\mathbb Z/p$ and the other boundary loops to zero. The surface has at least two boundary components. Gluing preserves irreducibility and incompressibility of the seams. Thus the resulting knot after stripping is prime, by the double-cover sum formula and the branched covering theorem. Reattaching local knots restores only copies of $K$ or its mirror, so the Jones polynomial is unchanged.

Volume adds along the tori and under connected sum. For each site with no stripping, filling by $E$ gives $\Sigma_2(K)$, so the exterior contributes at least its volume by filling monotonicity. Each stripped site contributes that much via the local summand. This proves the claimed bounds on the original outputs. We do not assign the volume of a removed summand to the stripped prime.

## Scope and first gap

A second unit filling even once on a stack of three actual minimum crossing exteriors would force (G). The four-factor obstruction permits a single distinguished unit cap at every site and is compatible with all those caps being the original knot. The subset estimate would also force (G) if enough subsets had cheap competing fillings. I have no proof that the topology of the minimum diagram supplies those fillings or that some $Q_i$ must fail the norm test. In particular nonconstant norms are allowed, and a large norm does not violate the test.

No improvement to an attainable crossing number, reduced rank or prime count for actual exceptions follows. There is no certified exclusion against the frozen comparison. The prime and size results for the other fillings of Note 18 used a deliberate repeated box. Here the quantitative bound concerns arbitrary subsets of the original sites under failure of (G). No new asymptotic count of distinct competing knots is asserted. The arguments above are self-checked working results pending independent review.
