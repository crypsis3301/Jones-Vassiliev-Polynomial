# Prime knots with normalized Jones polynomial one

Independent exploration for round 16, with the Jones repository at
ab17fb76c90e6d98f90120aca6980a79e43abd7a.  Let $P$ be the set of
oriented isotopy classes of nontrivial prime classical knots in $S^3$
with normalized Jones polynomial 1.  The targets are $|P|\leq 1$
and, more weakly, $|P|<\infty$.

## Starting ideas before comparison with the archive

Can one nontrivial example force infinitely many primes?  Iteration under
connected sum alone only gives composites.  Cutting a knot into a
four-ended tangle with one trivial-Jones closure fixes one eigenvalue of
its two-strand bracket.  Closure through the cup-cap after stacking those
tangles realizes connected sum again.  A possible escape would be a
rotant of a connected sum which is prime.  A different escape works if
the normalized three-dimensional color also equals 1, by applying a
wrapping-two satellite trivial on the unknot to connected powers.  For
the singleton alternative, reversal and mirroring force all four oriented
symmetries.  One can then seek an obstruction using the resulting
periodic symmetries and their quotient knots.

## Main conclusion

Neither upper bound is proved. A necessary condition for finite
$q=|P|$ concerns **all units simultaneously**. Here a unit is any
knot $K$ with $V_K=1$, including the unknot. Use zero-framed reduced
colored Jones polynomials $J_n$ indexed by dimension, with $J_1=1$,
$J_2=V$ and $J_n(U)=1$. Patterns are arbitrary knots in a solid
torus, inserted with preferred framing. Winding means absolute algebraic
winding. Wrapping counts minimum geometric intersection with a meridian
disk.

**Uniform theorem.** Suppose $0<q<\infty$. There is an integer $b$
with $1\le b\le q$ and a threshold $M$ such that the following holds.
Choose **any** $b$ distinct windings $m_i\ge M$, and **any** one
pattern $T_i$ at each winding, without a wrapping bound. On the entire
monoid of units,
```math
  V_{T_i(K)}=V_{T_i(L)}\quad (1\le i\le b)
  \quad\Longleftrightarrow\quad
  J_n(K)=J_n(L)\quad(n\ge1).
```
Moreover for any pair with different colored towers, at most $b-1$
windings above this threshold admit *even one* pattern giving equality.
Against $L=U$ this applies to every nontrivial unit. If $q=1$, any
single sufficiently large winding and any pattern there distinguish
**every pair of distinct units**. No general assertion about separating
oriented isotopy classes is intended for larger $q$.

The threshold can depend on the putative finite set of primes. A
consequence without a threshold assumption is that for each integer
$s\ge1$, if for arbitrarily high lower cutoffs one can find a pair
of units with distinct towers and $s$ distinct windings beyond that
cutoff each admitting an equality, then $q>s$. The pair can vary with
the cutoff.

### Satellite calculation

For any pattern $T$ of winding $m\ge2$ and wrapping $w$, write
```math
 V_{T(K)}(e^x)=\sum_{j=w,w-2,\ldots\ge0} c_j(x)J_{j+1}(K;e^x).
```
These weights are regular at zero and independent of $K$.
Indeed choose framing zero under embedding into the unknot neighborhood.
It stays zero under preferred embedding, as the difference in linking
pairings of disjoint curves depends only on winding classes and vanishes
on preferred parallel cores. Use the Kauffman bracket basis
$e_0=1,e_1=z,e_{i+1}=ze_i-e_{i-1}$ in the solid torus and divide by
the bracket of the unknot. Resolution after cutting at the disk gives
the asserted parity and support. The coefficient of $e_j$ is weighted
by $\langle e_j\rangle_U/\langle e_1\rangle_U$, regular at
$A=-e^{-x/4}$ near $x=0$. See
[Detcherry–Kalfagianni–Yang, §2](https://users.math.msu.edu/users/kalfagia/paper2-2.pdf#page=5).

At $A=-1$ crossing switches and framing changes have no effect.
The free homotopy class of winding $m$ is represented by the
$(m,1)$ cable. At this specialization the skein class of the
winding-$m$ loop is $(-1)^{m-1}(e_m-e_{m-2})$.
To see this, let $L_i$ denote the class of a loop of winding $i$,
so $L_0=-2,L_1=z$. Create a Reidemeister II pair between such a loop and
a core, and resolve just one crossing of that pair. The two smoothings
merge them into single loops of absolute windings $i+1,i-1$, whence
$zL_i=-L_{i+1}-L_{i-1}$. This gives the formula by recurrence.
Since $\langle e_j\rangle_U=(-1)^j(j+1)$ at this specialization,
```math
 c_m(0)=(m+1)/2,\qquad c_{m-2}(0)=-(m-1)/2,
 \qquad c_j(0)=0\ \text{otherwise}.
 \tag{1}
```

For arbitrary knots $K,L$ with distinct towers let $k$ be the first
power of $x$ where they differ at any color, and let $F(n)$ be that
coefficient of $J_n(K;e^x)-J_n(L;e^x)$. It is also the first
coefficient of the difference of logarithms. By
[Habiro's expansion, (11)–(12)](https://arxiv.org/pdf/math/0508100#page=9)
it is an even polynomial of degree at most $k$. Indeed each factor
$2\cosh(nx)-2\cosh(ix)$ starts at order two and each coefficient
has degree at most its order, so a fixed order sees finitely many terms.
By (1), **every** pattern of winding $m$ gives the same first possible
coefficient of $V_{T(K)}-V_{T(L)}$, namely
```math
  \Phi_F(m)=\frac{(m+1)F(m+1)-(m-1)F(m-1)}{2}.
  \tag{2}
```
This even polynomial has degree $\deg F$ and leading coefficient
$(\deg F+1)\mathrm{lc}(F)$. It vanishes at zero since $F(1)=0$.
When $V_K=V_L$ it also vanishes at one. Consequently at most
$\lfloor k/2\rfloor-2$ distinct integer windings $m\ge2$ can admit
any pattern giving equality in that case. Orders four and five leave
none. Equation (2) also holds if the coefficient field is extended to
the reals.

### The uniform bound

Jones span is additive under connected sum and any monomial Jones
polynomial is one by value and derivative at one. Thus the entire unit
monoid is generated by the $q$ prime units. Take the rational span
$W$ of the formal series $\log J_n(Q;e^x)$ of those generators
$Q$, with coefficients in $\mathbb Q[n^2]$. Differences for arbitrary
units belong to this span by multiplicativity. For each $k$, let
$E_k$ be the coefficient space at order $k$ for series in $W$
vanishing at all smaller orders. The order filtration has zero
intersection and finite dimension, so it eventually vanishes and
$\sum_k\dim E_k=\dim W\le q$. Put $b=\max_k\dim E_k$.
The cable argument below at $m=2$ proves that the third color
of any nontrivial knot is nontrivial under finite $q$. In particular
$b\ge1$.

For each nonzero $E_k$, take a basis $f_i=\Phi_{F_i}$ of its
image, in strictly increasing degree by elimination. This is possible
because (2) is injective. Every prefix Wronskian is eventually nonzero
since its leading coefficient is the product of the leading coefficients
times the Vandermonde determinant of the degrees. Choose one threshold
$M\ge2$ for all of them. On this ray a nonzero linear combination of
$d$ basis elements in a prefix has at most $d-1$ distinct zeros.
For completeness divide by $f_1$ and differentiate. The prefix
Wronskians of $(f_i/f_1)'$, $2\le i\le j$, are the original ones
through $j$ divided by $f_1^j$, by the product rule. Induct using
Rolle's theorem, treating constant quotients separately. This proves
the theorem by (2). The converse uses the satellite expansion itself.
For $q=1$ the powers of the sole generator have distinct third colors
since it is nonconstant and equals one at $t=1$.

### A test for infinitely many primes

For any $K\ne U$ and $m\ge2$,
```math
  J_{m-1}(K)=J_{m+1}(K)=1\quad\Longrightarrow\quad q=\infty.
  \tag{3}
```
Use the preferred curve $C_{m,p}=m\lambda+p\mu$ for coprime $m,p$.
Taking ordinary color two in
[Kalfagianni–Tran, (3)](https://arxiv.org/pdf/1501.01574#page=11)
gives
```math
 (1-t^2)V_{C_{m,p}(K)}
 =t^{(p-1)(m-1)/2}\big((1-t^{m+1})J_{m+1}(K)
      -t^{p+1}(1-t^{m-1})J_{m-1}(K)\big).
 \tag{4}
```
The two color values persist on connected powers, so $C_{m,1}(K^{\#r})$
is a unit for every $r\ge1$. These knots have unbounded genus by
[Schubert's inequality](https://arxiv.org/pdf/1504.06496#page=2),
which gives the lower bound $mr\,g(K)$.

Here is a direct primeness check for these cables. The companion torus
is incompressible in the knot exterior, by nontriviality on the outside
and nonzero winding inside. A decomposing sphere minimizes intersection
with this torus after isotopy. Its twice-punctured annulus is
incompressible since an essential circle on it links the cable once.
The usual innermost disk argument for incompressible surfaces in the
irreducible exterior removes inessential intersection circles.
An essential one would link the cable once but every curve on the
torus links it a multiple of $m$. Thus the sphere lies in the solid
torus and bounds a ball there. Replacing the companion by the unknot
carries this ball and the arc it contains to a local arc of the
$(m,1)$ torus knot, an unknot. The arc is therefore trivial, a
contradiction. This proves (3) without a bounded-genus premise.

There is a converse test at each fixed $K,m$. The two color equalities
in (3) hold **if and only if** there is some winding-$m$ pattern $T$
of wrapping $w$ for which more than $\lfloor w/2\rfloor+1$ distinct
positive integers $r$ satisfy $V_{T(K^{\#r})}=1$. Necessity follows
from the cable. For sufficiency group the satellite sum by distinct
bases $J_{j+1}(K)$, also including the constant base one with weight
$-1$. There are at most $\lfloor w/2\rfloor+2$ bases. Specializing
at small positive real $x$, all distinct bases are positive and
distinct since their differences have isolated zeros. A nonzero sum
of $d$ exponentials of distinct real rates has at most $d-1$
distinct zeros by division by one exponential, differentiation and
Rolle's theorem. Hence every grouped weight vanishes for all such $x$
and at zero. In (1) neither weight is zero and together they sum to one.
Both must belong to the constant base group.

### What exactly one prime would imply for every cable

Assume $q=1$ and write $P$ for the unique oriented nontrivial prime unit.
For **every** $m\ge2$ and every nonzero $p$ coprime to $m$, the map
```math
            K\longmapsto V_{C_{m,p}(K)}
```
is injective on the full set of units, including $U$. There is no threshold
on the winding here. This conclusion concerns cables. The result at large
windings above allowed arbitrary patterns.

Indeed the only possibilities are $K=P^{\#u}$ for $u\ge0$. Mirroring and
reversal preserve the singleton, so these knots are amphicheiral. In
particular their zero-framed reduced colors are reciprocal. For any two
amphicheiral companions with equal ordinary cable polynomials, write
$D_j$ for their difference in color $j$. By (4),
```math
 D_{m+1}=R D_{m-1},\qquad
 R=t^{p+1}\frac{1-t^{m-1}}{1-t^{m+1}} .
```
Here (4) for negative $p$ follows by mirroring. Replacing $t$ by $t^{-1}$
replaces $R$ by $t^{-2p}R$ and leaves both differences fixed. Therefore
both differences vanish. For two different powers of $P$ this says each
of $J_{m-1}(P),J_{m+1}(P)$ has two equal distinct nonnegative powers.
Each is a nonzero Laurent polynomial equal to one at $t=1$, so both
are identically one. By (3) this would force infinitely many prime units.

More generally, for $q=1$ every cable just considered on a **nontrivial**
unit has a nontrivial ordinary Jones polynomial. This last statement
does not follow just from injectivity when $|p|>1$. Instead use the bridge
bound in [the satellite argument, Section 1](satellite.md). The companion
has bridge number at least $b(P)$ by the connected-sum formula. A prime
factor of a unit cable would have bridge at least $m b(P)> b(P)$, which
is impossible under the singleton assumption.

## Multiplicity and slope restrictions

The following gives additional tests for (3), using any companion, without
requiring it to be a unit. Write $D=K^{\#u}\#\bar K^{\#v}$ with $K\ne U$,
$N=u+v>0$, $u,v\ge0$ integers, and bar denoting mirror. Consider
all $(m,p,u,v)$ for which $m\ge2$, $p\ge1$, $\gcd(m,p)=1$ and
$V_{C_{m,p}(D)}=1$. Negative $p$ is covered by exchanging $u,v$
and mirroring.

* If (3)'s color equalities hold for some $m$, there are infinitely
  many prime units.
* Otherwise this entire set of quadruples is effectively finite.
  Each solution satisfies $N\le 2$ when $uv=0$, and $N\le4$
  in general. For $p=1$ at most one ordered pair $(u,v)$ works for
  each $m$, always with $u\ne v$. If $K$ is itself a unit, only
  $p=1$ can work, with at most $\lfloor k/2\rfloor-2$ possibilities
  in total, for $k$ the first order where the tower of $K$ differs
  from that of $U$.

### Multiplicity bound by a rational function

Let $A=J_{m+1}(K)$, $B=J_{m-1}(K)$, with spans $d_A,d_B$.
Write $F^*(t)=F(t^{-1})$ and put $h=1$ for $uv=0$, $h=2$
otherwise. If $p=1$ and either color equals one then (4) forces
both to equal one, since $F^u(F^*)^v=1$ forces span zero and
$F(1)=1,F'(1)=0$ force $F=1$. If $p>1$ the order-two calculation
below shows both colors are nonconstant except possibly $B=J_1$.
In every remaining case $A\ne1$. By Habiro, $A\equiv1\bmod t^{m+2}-1$.
A shorter span than $m+2$ would give distinct exponents modulo $m+2$
on its support and hence a monomial, impossible. Thus
$d=\max(d_A,d_B)\ge m+2$.

In (4) with companion $D$ and left-hand Jones value one divide by
$1-t^a$, $a=\gcd(2,m-1)$. Write the result $X-Y=Z$ with $Z$
the left side and $X,Y$ the two terms on the right, incorporating
their monomial factors. These Laurent polynomials have no common
nonzero root. The only possible one is $-1$ if $a=1$, when
$m$ is even and both color values there are odd integers by reduction
modulo two. Thus the three fibers over $0,1,\infty$ of $X/Z$
have at most
```math
 2+(2m+2-3a)+h(d_A+d_B)
```
distinct points in all, counting zero and infinity separately. The map
is nonconstant because the span of $X$ exceeds that of $Z$.
By Riemann–Hurwitz a degree $l$ rational function has at least
$l+2$ distinct points in these fibers, since their combined ramification
is at most $2l-2$. On the other hand $l$ is at least the larger
span of $X,Y$, by counting nonzero roots with multiplicities in the
first two fibers. Therefore
```math
 m-1-a+Nd\ \le\ 2m+2-3a+h(d_A+d_B),
 \qquad (N-2h)d\le m+3-2a<d.
```
This proves the asserted bounds.

The same argument applies to **any** connected sum
$D=\#_i K_i^{\#e_i}$, with $e_i\ge1$ and no hypotheses on the
summands. Put $s_i=\mathrm{span}J_{m+1}(K_i)+
\mathrm{span}J_{m-1}(K_i)$. Using the average of the two spans
for the lower bound gives
```math
  \sum_i(e_i-2)s_i\ \le\ 2m+4-4a.
  \tag{5}
```
Indeed the distinct nonzero roots from the colors are at most
$\sum_i s_i$. Even if $X/Z$ is constant, the nonzero root counts
of $X,Y$ vanish by coprimality, and (5) follows. If every $e_i\ge3$
and both colors of $D$ are nonconstant then
$\sum_i s_i\ge (m+2)+m$, impossible by (5). For $m=2,p>1$ the
second color is constant, but directly the first fiber yields
$\sum_i(e_i-1)\mathrm{span}J_3(K_i)\le m+1-2a=1$, also impossible.
In particular a unit cable of a nontrivial companion in which each
prime multiplicity is at least three forces (3) for a nontrivial summand.

### Unit longitudinal cables

For $p=1$, (4) becomes
```math
  A^u(A^*)^v-1=R(t)(B^u(B^*)^v-1),
  \quad R(t)=t^2(1-t^{m-1})/(1-t^{m+1}).
  \tag{6}
```
Balanced powers $u=v$ give reciprocal expressions on both sides
apart from $R\ne R^*$. Hence both colors must be one in that case.
Otherwise put $a(x)=\log A(e^x)$, $b(x)=\log B(e^x)$, and let
$j\ge2$ be the initial order of $b(x)$, assuming neither color is
one. Set $p_i=u+(-1)^i v\ne0$, $R_0=(m-1)/(m+1)$.
The two sides of (6) start at the same order, so $a$ also starts
at $j$. Since $R(e^x)=R_0(1+x+O(x^2))$, order $j+1$ gives
```math
 p_{j+1}(a_{j+1}-R_0 b_{j+1})=R_0p_j b_j
```
using coefficient subscripts. Thus $(u-v)/(u+v)$ is prescribed.
Two hits would be distinct positive multiples of a primitive pair.
For its mixed color values $a_0,b_0$ at a sufficiently small
positive real $x$, the three numbers $a_0,b_0,1$ are positive and
distinct. Neither mixed color can be identically one by its span,
and equality of the two in a hit would contradict $R\ne1$.
The function $a_0^s-R b_0^s+R-1$ of a real exponent $s$ then has
at most two zeros by Rolle's theorem as above. One is already $s=0$.

For $K$ with a nontrivial tower, let $k,F$ refer to its difference
from $U$ in (2). On an unbalanced sum the first coefficient becomes
$(u+(-1)^k v)F$, nonzero. A hit at $p=1$ therefore requires
$\Phi_F(m)=0$ since $C_{m,1}(U)=U$. The finite list is computable
by increasing the Taylor order and interpolating each coefficient at
finitely many colors through its degree bound. Excluding (3), the
third color is already nonconstant. This proves the claimed count
when $K$ is a unit, once the other slopes are excluded.

### Other slopes

For the tower of $K$, with $z=n^2-1$, write
```math
 \log J_n(K;e^x)=\alpha z x^2+\beta z x^3+
      (\gamma z+\delta z^2)x^4+O(x^5).
```
In Habiro's notation write $H_1(e^x)=\alpha+\beta x+h_2x^2+O(x^3)$,
$H_2(1)=h_0$. Expanding its first two products gives
$\gamma=h_2+\alpha/6-3h_0$,
$\delta=\alpha/12+h_0-\alpha^2/2$, so $\alpha,\beta,6\gamma,12\delta$
are integers. For $D$ the even coefficients multiply by $N$, the
odd by $u-v$.

For $p>1$, the second coefficient of (4) after dividing by $1-t^2$
forces
```math
 3m^2\alpha N=(m^2-1)(p^2-1)/8.
 \tag{7}
```
Hence $\alpha>0$, excluding ordinary units and ensuring both colors
above dimension one are nonconstant. Also $m^2-1\mid24\alpha N$
and $m^2\mid p^2-1$. Since $N\le4$, (7) alone gives an effective
finite list.

A sharper arithmetic obstruction is $m^2\mid8\alpha$ and
$m^4\mid p^2-1$. Here are details for checking the fourth order.
Write $y=m^2,\ c=(p^2-1)/y,\ U_0=\alpha N,\ B_0=\beta(u-v)$.
For each $i=\pm1$ put $n=m+i$, $z=n^2-1$,
```math
 w=p(m-i)/2,\quad L=(n^2-4)/24+U_0 z,\qquad
 H=-(n^4-16)/2880+N(\gamma z+\delta z^2).
```
The corresponding summand of (4) after division has expansion
$\frac{in}{2}\exp(wx+Lx^2+B_0 z x^3+Hx^4+O(x^5))$, by the
hyperbolic sine quotient. The second and third coefficients yield
$U_0=c(y-1)/24$ and $B_0=pU_0/(3m)$.
Summing the fourth coefficients
$\frac{in}{2}(H+w B_0 z+L^2/2+w^2L/2+w^4/24)$ and inserting those
values gives
```math
 0=\frac{c(y-1)}{576}
 \left[2(y-1)(y+4)+cy(y-2)(y+5)
 +24\frac{\delta}{\alpha}y(5y+4)+72\frac{\gamma}{\alpha}y\right].
```
Multiply the bracket by $\alpha$ and reduce modulo $y$ to get
$y\mid8\alpha$. Since $c(y-1)=24\alpha N$, we get $y\mid c$
as asserted. These two divisibilities also apply to an arbitrary
companion by taking $u=1,v=0$.

## Status, comparison and remaining issue

The common local baseline is
[trial 15](../jones-visibility.tex),
SHA-256 475f6143f9f11c9ecacc3c7307164a69b9dc07090e100211beac048d1a9bfb1e.
The earlier [trial 3](../../Detection_4/03-primes.tex) treated the
symmetry implications. [Trial 6](../../Detection_4/05-colors.tex)
and the Jones repository's `Detection_4/05-colors.tex` give the cable
identity at $p=1$, stronger bounded-genus growth for three consecutive
same-parity trivial colors and separation at coherent winding three.
The two-color test here concerns unrestricted genus. The simultaneous
theorem applies to arbitrary wrapping and all units. These results are
proposed additions relative to those notes. The independent [review](prime-review.md) corrected a fourth-order
coefficient and clarified the annular recurrence. The corrected coefficient is
checked in [the arithmetic test](check.py). The two divisibility conclusions
are unchanged because the correction to the bracket is a multiple of $y$.

There is still no argument compelling even one pair of adjacent
same-parity trivial colors from $V=1$, nor one compelling collisions
at large windings. For example, when the first colored difference from
the unknot occurs at order four, (2) automatically rules out all such
collisions with the unknot above winding one, compatibly with a sole
prime. A rotant route would require an actual construction changing
the prime decomposition while preserving the Jones value. I have no
such construction. The upper bounds on $q$ and the possibility
${q=1}$ remain unresolved.
