# Curvature spectra and exact checks of four-point cuts

I checked [curvature.md](curvature.md) against [the target](target.md) at 9886e084 plus Notes 08–16. I used the bracket conventions of [free.md](free.md) and the geometric tree in [branch.md](branch.md), without using another review of the curvature argument. The numerical tests are in [curvcheck.py](curvcheck.py). The following are consequences of the splitting and tree arguments, submitted for separate review.

For oriented classical knots with determinant one, write $C$ for the second derivative of $\log|V(-e^{i\theta})|$ at zero. I obtain these exact sets of possible values, allowing connected sums and the unknot.
\[
 \begin{array}{c|c}
 \text{class}&\text{values of }C\\ \hline
 \text{rational trees}&48\mathbb Z_{\ge0}+216\mathbb Z_{\ge0}\\
 \text{all knots}&24\mathbb Z
 \end{array}
\]
In the first row $C=0$ detects the unknot. In the second there are explicit nonunits with $C=0$. There is also an exact description below of the curvature of **every** determinant-one rational filling of one fixed two-tangle, as the two-tangle varies.

## Arithmetic of a cut

Write $V(t)V(t^{-1})=f(t+t^{-1})$ with $f\in\mathbb Z[y]$, by the integral recurrence for $t^j+t^{-j}$. For a determinant-one knot, $f(j)=1$ at $j=-2,-1,0,1,2$. Indeed the determinant supplies $-2$, the cube-root evaluation supplies $-1$, and the fourth- and sixth-root evaluations give $0,1$ since the double branched cover has trivial first homology. These are exactly the inputs of [Note 16](../jones-moment-16/three-strands.md#two-small-evaluations). Since $t+t^{-1}=-2+\theta^2+O(\theta^4)$,
\[
 \prod_{j=-2}^2(y-j)\mid f(y)-1,\qquad C=f'(-2)\in24\mathbb Z.
\]

Normalize a side $T=aI+bE$ to primitive slope coordinates $(1,0)$ up to phase at zero. Here $z=A^{-2}=i e^{i\theta/2}$, $x=-z^2=e^{i\theta}$ and $d=-z-z^{-1}$. Let $U$ be vertical multiplication by $I+zE$, $S$ a quarter turn, and $L=SU^{-1}S$ in the bracket basis. Put $F=a+db$, the $E$-closure, and $h=(1-d^2)b/(dF)$. Then $h(0)=-X(T)$ as in the splitting formula. One can see the sign directly by writing $b=d\eta a$ with $\eta(0)$ real. The reflected Gram quotient at zero is $1+2\eta(0)$, hence $X=-\eta(0)$. For a second normalized side $W$ with coefficients $(c,e)$, turn it before gluing. The excess over $(a+db)(c+de)$ is exactly $(1-d^2)be$. Its ratio to that product starts with $+\theta^2 X(T)X(W)$, proving the positive sign of the correction to $C$.

On $(a,b)$ the shear $L$ acts by $(x^{-1}a+z^{-1}b,b)$. Thus the closure $F_n$ of $L^nT$ satisfies
\[
 F_n=x^{-n}F+(x^{-n}-1)(1-d^2)b/d,\qquad
 \frac{x^n F_n}{F}=1+(1-x^n)h .
\]
These are determinant-one knot closures for every integer $n$. At zero their cap coordinates are the neighbors of the longitude, exhausted by this shear since the second coordinate of such a cap is $\pm1$. Write $C_n$ for their curvatures. Expanding the squared modulus gives
\[
 C_n=C_0+nB+n^2 X(X-1), \qquad B=2\operatorname{Im} h'(0)
\]
with derivative in $\theta$. In particular $2X(X-1)=C_1+C_{-1}-2C_0\in24\mathbb Z$. Gluing $T$ to a turned copy of itself has determinant one. Splitting that knot gives $2X^2\in24\mathbb Z$. Subtraction gives $X\in12\mathbb Z$ without any integrality assumption on the limit defining $X$. Taking $n=1$ shows $B\equiv X\pmod{24}$. Every determinant-one cut therefore satisfies
\[
 C(K)\equiv C(K_T)+C(K_W)\pmod{288}.
\]

**Realizability.** Every triple
\[
 (C_0,B,X)\in24\mathbb Z\times\mathbb Z\times12\mathbb Z,\qquad B\equiv X\pmod{24}
\]
occurs. The data add under vertical stacking of normalized sides. In fact the two $F$'s multiply and
\[
 h_{12}=h_1+h_2-\frac{d^2 h_1 h_2}{1-d^2}.
\]
This follows by multiplying with $E^2=dE$. The last term vanishes to second order. Mirroring negates $B$ alone by reversing the shear. The following two normalized examples are checked by direct brackets below.

| Side | $C_{-1}$ | $C_0$ | $C_1$ | $B$ | $X$ |
|---|---:|---:|---:|---:|---:|
| $A$ | 216 | 0 | 48 | −84 | 12 |
| $D$ | 216 | 0 | 96 | −60 | −12 |

Stacking the mirror of $A$ with $D$ gives $(0,24,0)$, so one fixed family has $C_n=24n$ on all integers. This proves the unrestricted spectrum. Its mirror supplies $(0,-24,0)$. Copies of $A$ or $D$ first prescribe $X$, and these two stacks then give any allowed $B$. Tying a local knot of curvature $C_0$ into one arc multiplies all brackets by its Jones polynomial up to phase, so shifts only the constant term. This proves realizability. Independently choosing two such sides and turning the second before gluing realizes every pair of allowed triples at one determinant-one cut. This claim imposes no primality or essentiality condition on the cut or closures.

## The rational-tree spectrum

Here are my checks and the refinement of the induction in [curvature.md](curvature.md). A reduced tree has all terminal denominators at least two. As in that induction, a terminal braid is absorbed, and an $E$ leaf splits off two smaller closures whose determinants multiply to one. These reductions preserve the aim of proving membership in an additive set. Two rational leaves give the unknot in determinant one.

A pair of rational leaves meeting the same internal vertex has coprime denominators $p,q$ whenever the output meets an edge of the tree. At $d=0$ the two slope entries are $pq,qr+ps$ up to common phase, where $r,s$ are the numerators. A common factor would divide the determinant of the entire gluing. Thus
\[
 X=\frac{(p^2-1)(q^2-1)}{2}\ge12.
\]
More generally every side of an internal edge of a reduced tree satisfies $u=2X-1\ge23$. To check propagation, stack a side with squared through coordinate $a_0$ with a rational leaf of denominator $p$. The new $u$ is $p^2u+(p^2-1)a_0$. For two nonleaf sides with squared coordinates $a_0,b_0$, the output is $a_0b_0+a_0u_2+b_0u_1$. The two nonnegative integers $a_0,b_0$ cannot both vanish, since both coefficients of the product would then vanish at zero. This argument allows one zero coordinate, which really occurs in the tests below. Splitting along any internal edge replaces at least two leaves by one rational cap on each side. The two smaller closures have nonnegative curvature by induction, so every reduced determinant-one tree with at least four leaves has $C\ge288$.

For the three-leaf case, I checked the cubic sign in the swap. Put $\log\lambda=i z_0\theta-h_0\theta^2/2+i\beta\theta^3+O(\theta^4)$ with $h_0=1-m^{-2}$ and $z_0\ne0$. In the logarithm of $1+d^2/(\lambda-1)$ the terms in $1/z_0^3$ have coefficient $h_0^2/4-h_0/2+1/3=(1+3/m^4)/12$, and those in $1/z_0$ have coefficient $1/12-1/2=-5/12$. The other contributions are $\beta/z_0^2+z_0/12$, agreeing with the draft. The bound on the squared through coordinate uses the exponent variance for *positive* shear words only, after reducing the numerator modulo $p$. This reduction preserves that modulus since vertical twists preserve $a$ up to phase.

Let $H$ be the sum of the first four terms of the three-leaf lower bound, with $D_0=pqm$ and $\ell=p^{-2}+q^{-2}+m^{-2}$.
\[
 H=D_0^2(1-\ell)^2/4-D_0(p+q+m)/6-(p^2+q^2+m^2)/4-5/2.
\]
The remaining term $(1-D_0^{-2})/12$ is positive. The signed determinant equation fixes each numerator modulo its denominator since the denominators are pairwise coprime. After mirroring to make this sign positive, changing these numerators only redistributes an integer number of vertical twists with total zero, leaving the product of the $\lambda$'s and the through moduli unchanged. Thus the curvature depends only on the denominators.

| Sorted denominators | $H$ | Direct $C$ |
|---|---:|---:|
| $(2,3,5)$ | $67321/3600$ | 48 |
| $(2,3,7)$ | $470569/7056$ | 216 |
| $(2,3,11)$ | $3852121/17424$ | 360 |
| $(2,5,7)$ | $23355323/58800$ | 648 |
| $(3,4,5)$ | $6070561/14400$ | 600 |

Every other sorted admissible triple dominates one of the last three rows coordinatewise. Since $H/D_0^2$ is increasing there and positive, $H>216$ for all these triples. This proves that each reduced tree is trivial, has $C=48$, or has $C\ge216$. Every multiple of $24$ at least $216$ is a nonnegative combination of $48$ and $216$ by considering its residue modulo $48$. The reductions now give the upper inclusion in the claimed spectrum. The first two triples and their connected sums supply the reverse inclusion. Positivity for a nontrivial knot follows by the same reductions, since a connected sum of unknots is trivial.

## Exact computations and limitations

Run `python3 -I jones-moment-17/curvcheck.py` from the workspace root with Python 3.10 or later. No package or archive is required. For a Laurent bracket $g$ in $z$, the script uses the involution $g^*(z)=g(z^{-1})$ and $\Delta=z\,d/dz$. For determinant one, direct differentiation gives
\[
 C=-\tfrac18\Delta^2(gg^*)(i).
\]
It computes $X$ from $\Delta$ of the reflected gluing at $i$ divided by $\Delta d(i)=-2i$, independently of the propagation rule. Integer coefficient arrays for $V$ below run in increasing powers of $t=z^2$ after removal of a signed monomial. Inversion or the discarded phase cannot affect $C$.

Two diagrams came from the [Note 15 data source](../jones-moment-15/README.md#L66), with candidates found in [the stored table](../jones-moment-15/extended.jsonl). Only their explicit PD tuples in the script are needed. The code checks planarity by counting faces of the rotation system and checks one component by following opposite half-edges. It deletes one crossing and enumerates all $2^{13}$ smoothings of the others. The two adjacent pairings at each ordered quadruple are $(01)(23)$ and $(03)(12)$ with relative weights $1,z$. For a deleted crossing these same pairings give the basis $I,E$ of the complement. Joining it to $(1,z)$ recovers the full diagram. I verified this with both the first and fourth crossings removed in turn. No assumption about any prime census is used.

| Diagram | Coefficients | $C$ |
|---|---|---:|
| K14n10510 | $[-1,1,0,0,1,-1,1,-1,0,1,-1,1]$ | −96 |
| K14n21881 | $[1,0,1,0,0,0,0,0,-1]$ | 96 |

Their connected sum has determinant one, $C=0$, and nonconstant Jones polynomial by additivity of span. In the realizability proof $D$ is the complement of the fourth crossing of K14n21881. Write $R(p,r)$ for the rational side of slope $r/p$. The other generator is
\[
 A=U^{-5}L^{-1}\big(R(2,1)R(3,1)\big).
\]
Juxtaposition denotes vertical stack. The script computes both generators by their Laurent brackets and checks the quadratic law separately at all nine indices $-4\le n\le4$. It also checks the lower estimate on all 193 increasing pairwise coprime triples with entries between 2 and 18.

In the following tests both sides are normalized and the second side turned before gluing. The $C$ in the last column is computed directly from the resulting bracket.

| Test | $C_T$ | $C_W$ | $X(T)$ | $X(W)$ | $C$ |
|---|---:|---:|---:|---:|---:|
| $A,A$ | 0 | 0 | 12 | 12 | 288 |
| $LA,LA$ | 48 | 48 | 12 | 12 | 384 |
| Six leaves with three pairs at the central vertex | 23232 | 48 | 168 | 12 | 27312 |
| Six leaves with one internal through entry zero | 384 | 48 | 12 | 12 | 720 |
| Opposite signs of $X$ | 216 | 648 | −12 | 36 | 0 |
| Both $X$ positive | −1704 | 840 | 12 | 36 | 0 |

For the branching example put $J=LA$. Use $LU^{-5}L^{-1}((LUJ)(L^2UJ))$ and $J$. For the zero-entry example use $S((SJ)J)$ and $J$. In the last two rows the two transverse knots are nonrational, since a rational determinant-one knot has curvature zero. To reproduce those rows let $N$ denote the fourth-crossing complement of K14n10510. The pairs are
\[
 \begin{split}
 &(L^{-1}D,\ L^{-1}SL^{-3}U^{-2}L^{-1}(R(2,1)R(5,1))),\\
 &(L^{-2}SL^{11}UN,\ LU^{-9}L^{-1}(R(2,1)R(5,2))).
 \end{split}
\]
Their Jones spans are respectively 15 and 35, so both zero-curvature knots are nontrivial. The first pair shows that positive transverse curvatures alone do not force positive curvature under gluing. The second shows that even positive $X$ on both sides can coexist with zero curvature when a transverse curvature is negative.

These examples obstruct extending the sign test to arbitrary cuts without an additional hypothesis. They have nonconstant Jones polynomials and give no counterexample to detection. The arithmetic characterizations allow local knots and connected sums. They give no strict object exclusion against all [frozen comparison tests](target.md), and no change in attainable crossing numbers, reduced mod-two Khovanov ranks or counts of oriented prime Jones units through any crossing bound. Detection and the possibility $0<q<\infty$ remain unresolved.
