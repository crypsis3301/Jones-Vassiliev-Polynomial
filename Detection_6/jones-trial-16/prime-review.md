# Independent review of the prime-unit argument

I checked [prime.md](prime.md) at SHA-256
`7e8b8a78c567298af885e19ec21c1a0d20593fffa71594e390149e5b96c0dbcb`
against Jones repository revision
`ab17fb76c90e6d98f90120aca6980a79e43abd7a` and [trial 15](../jones-visibility.tex)
at SHA-256 `475f6143f9f11c9ecacc3c7307164a69b9dc07090e100211beac048d1a9bfb1e`.
The target is to bound the number $q$ of oriented nontrivial prime
classical knots in $S^3$ with normalized Jones polynomial one, first by
one or at least by a finite number.

**Verdict.** The uniform separation theorem, two-color implication (3),
finite-pattern test, effective finiteness alternative and multiplicity
bounds check out. The original draft first errs algebraically at lines
343–349, where the fourth-order summands are combined. Lines 81–83
also needed a geometric clarification. I verified that the revision at
SHA-256 `efe52c7bcf5f9ff38ef21808ef750a176e559cec3c0f29417c7922e035551d45`
incorporates both repairs. Both stated divisibilities survive. Neither
upper bound on $q$ follows. References below to the draft concern
the original version.

## Fourth order for positive slopes greater than one

Use $t=e^x$, $y=m^2$, $c=(p^2-1)/y$, $U_0=N\alpha$ and
$B_0=(u-v)\beta$ as in the draft. For $\epsilon=\pm1$, let
$n_\epsilon=m+\epsilon$, $z_\epsilon=n_\epsilon^2-1$. The signed
weight in (4), with the color omitted, is
```math
 W_\epsilon(x)=\epsilon e^{p(m-\epsilon)x/2}
             \frac{\sinh(n_\epsilon x/2)}{\sinh x}.
```
Put $M_h(r)=[x^h]\sum_\epsilon W_\epsilon z_\epsilon^r$.
Expanding the hyperbolic quotient with $n=n_\epsilon$ gives
```math
 \frac n2\left(1+\frac{n^2-4}{24}x^2+
       \frac{3n^4-40n^2+112}{5760}x^4+O(x^6)\right).
```
Multiplying by the signed exponential and adding the two contributions gives
```math
\begin{aligned}
 M_0(1)&=3y,& M_0(2)&=y(5y+4),\\
 M_1(1)&=pm(y-1),& M_2(1)&=y(y-1)(3p^2+5)/24,\\
 M_2(0)&=-(p^2-1)(y-1)/8,&
 M_3(0)&=-pm(p^2-1)(y-1)/24,\\
 M_4(0)&=-\frac{(p^2-1)(y-1)}{384}
       \big((3y+1)p^2+y-5\big).
\end{aligned}
```
For a unit cable the second and third coefficients vanish, giving
```math
 U_0=c(y-1)/24,\qquad B_0=pU_0/(3m).
```
In particular $\alpha>0$, so ordinary units cannot serve as $K$
here. Since $y$ and $y-1$ are coprime, $c$ is integral by (7).
At fourth order the coefficient is
```math
 M_4(0)+U_0M_2(1)+B_0M_1(1)+N\gamma M_0(1)
       +(N\delta+U_0^2/2)M_0(2).
```
Substitution yields the corrected necessary identity
```math
 0=\frac{c(y-1)}{576}
 \left[2(y-1)(y+4)+cy(y-2)(y+5)
 +24\frac{\delta}{\alpha}y(5y+4)+72\frac{\gamma}{\alpha}y\right].
```
The first two terms inside the bracket differ from the draft by
$-6cy^2$. As a check of the polynomial manipulation, take
$m=2,p=3,U_0=1/4,B_0=1/8,\gamma=\delta=0$. The coefficient is
$2$, while the draft gives $4$. These are formal test data, with
no assertion of realization by a knot.

I also verified the corrected expression over the rationals for
$2\le m\le19,\ 2\le p\le13$ and
$(\gamma/\alpha,\delta/\alpha)=(0,0),(1,0),(0,1)$, including
noncoprime inputs to test the algebra alone. For reproducibility,
put $a_\epsilon=(p-1)(m-1)/2+(p+1)(1-\epsilon)/2$. With
$C_\epsilon$ the degree-four truncation of
$\exp(U_0 z_\epsilon x^2+B_0 z_\epsilon x^3+
 N(\gamma z_\epsilon+\delta z_\epsilon^2)x^4)$,
form the series
```math
 \sum_{\epsilon=\pm1}\epsilon
 (e^{(a_\epsilon+n_\epsilon)x}-e^{a_\epsilon x})C_\epsilon
 -(e^{2x}-1).
```
All 648 cases vanish through order four and have fifth coefficient
twice the corrected right side. The moment calculation supplies the
general proof.

Habiro's integral expansion gives $2h_2\in\mathbb Z$ and
$h_0,\alpha,\beta\in\mathbb Z$. The draft's formulas for
$\gamma,\delta$ follow by using $z(z-3)$ in the second product and
subtracting $\alpha^2z^2/2$ for the logarithm. Thus $6\gamma$
and $12\delta$ are integral. Multiplying the corrected bracket by
$\alpha$ leaves $-8\alpha$ modulo $y$. Hence
$y\mid8\alpha$, and $c(y-1)=24\alpha N$ now gives $y\mid c$.
This establishes $m^4\mid p^2-1$.

## Annular skein and leading polynomial

Use the solid torus basis and unknot evaluations in
[Detcherry–Kalfagianni–Yang, §2](https://users.math.msu.edu/users/kalfagia/paper2-2.pdf#page=5),
with zero framing and the quotient by the corresponding unknot value
for reduced colors. Preferred embeddings preserve zero framing of the
pattern because the difference in linking pairings descends to a bilinear
form on the first homology of the solid torus and vanishes on two cores.
After cutting at a minimal meridian disk, each resolved state has at most
$w$ essential circles and their parity is $w\bmod 2$. The change
from powers of the core to $e_j$ preserves this parity and degree bound.
The sole denominator for the pattern weights is the unknot bracket,
which equals $-2$ at $A=-1$.

The coordinator flagged the phrase “introduce one crossing.” Two closed
curves in the annulus cannot have just one transverse intersection, by
the mod-two intersection pairing. To repair this, start with a diagram
of $L_i$ alongside a core and introduce a Reidemeister II pair between
their arcs. Resolve **one** of the pair. Each smoothing merges the two
components, traversing the core in one of two possible directions. The
windings are $i+1$ and $i-1$ for $i\ge1$. Any remaining crossings
are immaterial since switches and framing changes preserve the
specialized class. A generic free homotopy passes only through isotopies
and crossing changes. Thus $zL_i=-L_{i+1}-L_{i-1}$, with
$L_0=-2,L_1=z$. This gives the claimed $L_m$ and the weights in (1)
for every $m\ge2$, independently of wrapping.

For the first Taylor difference of two distinct reduced towers,
[Garoufalidis–Lê, (11)–(12)](https://arxiv.org/pdf/math/0508100#page=9)
allows all products beyond $k/2$ to be discarded at order $k$.
The remaining terms have degree at most $k$ in $n$ and are even.
All colors have constant term one, so passing to logarithms preserves
the first difference. Since the lower differences vanish, only the
values of the pattern weights at zero contribute to order $k$.
For $F(n)=n^d$ with even $d$, the resulting transform is
$\big((m+1)^{d+1}-(m-1)^{d+1}\big)/2$, with leading term
$(d+1)m^d$. This verifies (2) and injectivity. If ordinary Jones
values agree, $F(1)=F(2)=0$, so the transform as a polynomial in
$m^2$ has roots $0,1$. At most $\lfloor k/2\rfloor-2$
additional positive integer windings can give equality. A root gives
only a necessary condition.

For $L=U$, the transform and corresponding degree bound already
appear in [the baseline companion lemma and corollary](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/ab17fb76c90e6d98f90120aca6980a79e43abd7a/Detection_1/JVP_unity_extensions.tex#L110-L140).
The all-pairs version and the simultaneous conclusion below extend that
calculation.

For $0<q<\infty$, the unit monoid is generated by the $q$ prime
units by span additivity and normalization at one. The filtration of
the span of their logarithmic towers is separated and finite dimensional.
It has finitely many strict drops and stabilizes at zero. Its graded
pieces have dimensions summing to at most $q$. For each piece, the
ordered polynomial basis of its image under (2) has prefix Wronskians
with nonzero Vandermonde leading factors. All have no zero on a common
sufficiently high ray. Dividing by the first basis element and
differentiating preserves nonvanishing of the shorter prefix Wronskians
by the stated quotient identity. Rolle induction therefore bounds the
number of distinct zeros by the dimension minus one. This works
simultaneously for all pairs of units and arbitrary patterns at the
chosen distinct windings. The threshold depends on the finite generating
set. The converse follows from the satellite expansion.

## Cable test, multiplicity and finiteness

In [Kalfagianni–Tran, (3)](https://arxiv.org/pdf/1501.01574#page=11),
set the longitudinal winding to $m$ and the color to two.
For $[n]=(t^{n/2}-t^{-n/2})/(t^{1/2}-t^{-1/2})$, odd extension
and reduction give weights $t^{p(m-1)/2}[m+1]/[2]$ and
$-t^{p(m+1)/2}[m-1]/[2]$. These give (4), including the relative
power $p+1$. For $p=1$, the two trivial colors persist under
connected powers by multiplicativity and make all the cables units.
[Schubert's inequality](https://arxiv.org/pdf/1504.06496#page=2)
and genus additivity give unbounded genus since $K\ne U$.

The companion torus is incompressible on both sides. Intersection
circles with a decomposing annulus can be made essential by the
innermost disk argument in the irreducible exterior. Such a circle
would have linking number of absolute value one on the annulus and
a multiple of $m$ on the torus, impossible for $m\ge2$.
The sphere therefore lies in the solid torus and bounds a ball there.
Unknotting the companion preserves this ball-arc pair and makes the
pattern an unknot, whose local arcs are trivial. This proves primeness
even for a composite companion. Thus (3) holds. In particular finite
$q$ forces $J_3(K)\ne1$ for every nontrivial $K$, giving $b\ge1$
when $q>0$. For $q=1$, different powers of the generator have
different third-color spans.

I also checked the later singleton cable addition in revision
`9fd2c1521b6d42cb6d5fcce186a3c3cfc3f4354061b9f2c2c02f41ce76a09efe`.
All units are then powers of the same amphicheiral prime $P$, so
their reduced colors are reciprocal. Equal ordinary cable values for
two such powers imply $D_{m+1}=R D_{m-1}$ for the differences of
their colors. Inverting $t$ multiplies $R$ by $t^{-2p}$, forcing
both differences to vanish because $p\ne0$. For unequal powers,
both colors of $P$ would consequently be one by span and
normalization, contradicting (3). This proves injectivity for each
fixed cable of winding $m\ge2$. For a nontrivial unit the cable
polynomial differs from one when $|p|=1$ by comparison to the
unknot. For $|p|>1$, use (7) on the companion itself after mirroring
if needed. Its $\alpha$ is zero, contradicting (7). This also proves
the nontriviality assertion independently of the bridge argument.

The converse pattern test counts at most $\lfloor w/2\rfloor+2$
distinct bases including one. A single small interval of positive
$x$ separates these finitely many positive bases. At each $x$,
the assumed number of distinct powers exceeds the Rolle bound for
a nonzero sum of the associated exponentials. Therefore every grouped
coefficient vanishes up to the limit $x=0$. The only nonzero
contributions there are $(m+1)/2,-(m-1)/2,-1$. No proper nonempty
subset sums to zero, so both colors are one.

For the rational function argument assume throughout that the cable
is a unit. After dividing by $1-t^a$, $a=\gcd(2,m-1)$, the relation
$X-Y=Z$ makes any shared nonzero root common to all three terms.
The only candidate is $-1$ for even $m$, excluded by integrality
and $J_n(1)=1$ modulo two. Counting the three fibers over
$0,1,\infty$ gives the stated upper bound on distinct points.
Riemann–Hurwitz gives the lower bound $\deg(X/Z)+2$, and this
degree is at least either numerator span for the fibers over zero and
one. Habiro's first factor gives $J_n\equiv1\bmod(t^{n+1}-1)$.
A nonconstant color must have span at least $n+1$ since any shorter
support has distinct residues and the derivative at one excludes a
nonconstant monomial. Thus $d\ge m+2$ once simultaneous triviality
has been excluded, and $(N-2h)d\le m+3-2a<d$ proves $N\le2h$.
For general summands the average span is
$m-a+\sum_i e_i s_i/2$. Combining with the distinct-root bound gives
(5). The special case $m=2$ with $J_1=1$ follows from the first
fiber alone, as stated.

For $p=1$, $R^*=t^{-2}R$, excluding balanced powers unless
both colors are one. For unbalanced powers with neither color one,
the $j+1$ coefficient in (6) fixes the ratio $(u-v)/(u+v)$
because $j\ge2$ and both parity factors are nonzero. Two candidates
then lie on the same primitive ray. The three distinct positive bases
of the resulting exponential sum give at most two zeros including
zero, hence at most one positive multiplier. The leading polynomial
in (2) bounds all candidate $m$ because the multiplier of $F$ is
$u+(-1)^k v\ne0$. Under exclusion of (3), $J_3\ne1$ ensures that
the Taylor search terminates. For $p>1$, (7) and $N\le4$ bound
$m^2-1$ by a positive divisor condition and then determine $p^2$.
This proves effective finiteness for the specified fixed $K$ under
the stated alternative.

The unresolved step is to deduce a trigger such as the simultaneous
triviality of two colors from a nontrivial ordinary unit, or to bound
the number of prime units by some other argument. The tests above
supply no such implication. This review covers the candidate deductions
and makes no claim about priority in the literature.
