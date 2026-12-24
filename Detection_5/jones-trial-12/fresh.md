# A weighted bound for all Jones-unit knot types

**Status.** For ordinary normalized Jones polynomials of classical knots in
$S^3$, write $M(N)$ for the number of unoriented types, mirrors distinct,
with $V_K=1$ and crossing number $c(K)\le N$. A nontrivial example forces
$M(N)\ge 1+\lfloor N/c(K)\rfloor$ by connected sums and genus additivity.
The estimate below falls short of excluding this.

**Starting point.** My independent idea was to insert an arbitrary
selection of copies of a fixed minimal counterexample into rooted unknot
diagrams and compare exponential growth. The coordinator then pointed me
to [Detection/05, §2](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/dcdfcce1e3889396c889ecd871b7abbe9cff4740/Detection/05-jones-growth/JVP_growth.tex),
which already gives a stronger ordered-list insertion inequality and proves
the equivalence of equal growth rates with detection. Pattern insertion
has broader precedents in [Chapman's work](https://arxiv.org/abs/1608.02638).
[Detection_4, Counts](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/dcdfcce1e3889396c889ecd871b7abbe9cff4740/Detection_4/jones-unit-counts.tex)
counts types with two cutoffs. [Trial 11](../jones-trial-11/growth.md)
tests twist lines. Here I combine an exact recursion, a crossing
replacement code and a multiset bound with no genus or family cutoff.

## Bound

Use the rooted directed spherical diagrams and notation $A(z),B(z)$ of
Detection/05 for unknot and Jones-unit counts. Write $\alpha,\beta$ for
their exponential growth constants. Put
$$
 x=B(1/\beta)^2/\beta,\qquad
 r=\frac{1-\sqrt{1-4x^2}}{2x},\qquad
 d=\sqrt{x}(\sqrt\beta-\sqrt\alpha).
$$
Then $0<1/\beta<x<r<1$. Let $\mathcal H$ be the oriented nontrivial
unit types admitting **some minimum-crossing diagram with connected
interlacement**. It includes all oriented prime examples. One has
$$
 \sum_{H\in\mathcal H} r^{c(H)}\le d,\qquad
 \sum_{H\in\mathcal H}\left(\frac{2c(H)}{\sqrt{1-4x^2}}-1\right)r^{c(H)}\le 1-4x.                 \tag{1}
$$
For all oriented unit types, including the unknot, write
$F(t)=\sum_K t^{c(K)}$. Then
$$
 F(t)\preceq \prod_{H\in\mathcal H}(1-t^{c(H)})^{-1},\qquad
 F(r)\le \exp(d/(1-r)),\qquad
 \sum_{N\ge1} N M(N) r^N <\infty.                               \tag{2}
$$
Here $\preceq$ is coefficientwise comparison. In particular
$M(N)=o(r^{-N}/N)$. The base is strictly smaller than
$1/x=\beta/B(1/\beta)^2$ and hence than $\beta$. The constants
involve unknown diagram counts. These estimates compare type growth with diagram growth. Their numerical
strength relative to general knot bounds has yet to be determined.

## Proof

For $D=A,B$, let $C_D(t)$ count its nonempty rooted diagrams with
connected interlacement. Use the component of the first letter in a
based Gauss word. Each other chord has both ends in a single gap of
that component, since otherwise its ends would separate the component
into two mutually noninterlacing nonempty parts. Each gap, including
the final one after the last retained letter, therefore contains a
whole based word. These words split off by two-point cuts as in
Detection/05. Each represents a unit in the unit case, by
multiplicativity and $V(1)=1,V'(1)=0$. In the unknot case use genus
additivity. Conversely arbitrary such words insert uniquely, so
$$
 D(z)=1+C_D(zD(z)^2).
$$
Signs and the overpass data determine the rooted rotation system, so
there is no symmetry factor. For $0<z<1/\beta$, set $u=zB(z)^2$.
Differentiation gives $2u C'_B(u)<B(z)$, since
$2u C'_B(u)/B(z)=2zB'(z)/(B(z)+2zB'(z))$. Consequently
$\sum_n(2n-1)[t^n]C_B(t)\,u^n<1$. Four possible rooted curls give
$4u\le1$. Monotone convergence gives finite $B(1/\beta)$,
$0<x\le1/4$, and the same bound on the sum at $x$ with $\le$.
The formula for $r$ now gives $x<r<1$.

Since $C_A\preceq C_B$, the value $L=1+C_A(x)$ is finite.
Iterating the recursion for $A$ starting at $1$ and evaluating at
$z=x/L^2$ gives iterates bounded by $L$. Coefficients stabilize to $A$
degree by degree, so $A(x/L^2)$ converges. Thus $L\ge\sqrt{\alpha x}$.
Subtract this from $1+C_B(x)=\sqrt{\beta x}$ to obtain
$$
 E(x):=C_B(x)-C_A(x)\le d .
$$

**Crossing replacement.** For each $H$ fix one based diagram witnessing
membership. At each crossing of sign $s$, substitute a two-strand twist
whose successive oriented crossing signs, read along the first visiting
strand, form a walk with steps $\pm1$ first reaching $s$ at its last
step. Such a walk has odd length, and the sum $s$ ensures cancellation
to the old crossing by Reidemeister II moves. For opposite strand
orientations all oriented signs differ from braid exponents by the
same fixed factor $-1$, so the cancellation argument is unchanged.
A walk of length $2k+1$ has $\mathrm{Cat}_k$ choices by deleting its
final step and counting excursions on the opposite side. The series
for one substitution is $r(t)=t\sum_{k\ge0}\mathrm{Cat}_k t^{2k}$,
so $r(x)=r$.

Every old interlacement edge gives all edges between its two clusters,
so connectivity persists since the original has more than one vertex.
The root stays on the original edge. Given $H$ one knows the chosen
original diagram. Scan its visits in order. On a first visit, read
the expanded word through first hitting the required signed sum and
record the length. On the matching visit skip exactly this many
letters. This recovers all choices even if adjacent twist strips merge.
Distinct $H$ give disjoint outputs because a root directs the knot.
Thus $E(t)\succeq\sum_H r(t)^{c(H)}$. For the second estimate
apply $2t\,d/dt-1$ to this coefficientwise inequality of series with
zero constant term and reserve the four curls in $C_B$. The identity
$t r'(t)/r(t)=1/\sqrt{1-4t^2}$ follows from $r=t(1+r^2)$, giving (1).

Running `python3 -I -B jones-trial-12/fresh_check.py` verified all
93,312 decoding trials on two abstract three-letter double-occurrence
words with both traversal directions for each second visit, all signs,
and lengths through seven. This tests the delimiter-free parsing
independently of planarity. The geometric argument is given above.

**Passing to types.** Split any minimum diagram recursively along
interlacement components. Each component is minimum for its own
oriented type, since replacing it by a shorter representative in
the connected sum would shorten the original. Hence every nonempty
component is nontrivial. For prime types there is just one component.
In general we obtain a multiset in $\mathcal H$ with total cost exactly
$c(K)$. Choose one such multiset per type. It determines the oriented
connected sum by commutativity, hence the selection is injective.
No assertion about additivity of crossing number for arbitrary
connected sums is needed. This proves the coefficientwise bound,
keeping both orientations of noninvertible knots. Forgetting
orientation can only lower counts. Taking logarithms of the product
at $r$ proves the second bound in (2) by
$-\log(1-u)\le u/(1-r)$ for $0\le u\le r$. Its logarithmic derivative
times $r$ is at most $\sum_H c(H)r^{c(H)}/(1-r)<\infty$ by (1).
Apply this first to finite products and use monotone convergence.
Multiplication by $1/(1-t)$ gives the cumulative bound in (2).

## What is missing

Even one possible generator of arbitrarily large cost $m$ consumes
only $r^m$ of the first allowance and $(2m/\sqrt{1-4x^2}-1)r^m$ of the second.
For positive allowances these tests admit the formal inventory
$F(t)=(1-t^m)^{-1}$ with linear cumulative growth. This is an
obstruction to inferring the desired sublinear count from these
bounds alone. This formal inventory supplies no actual knot. Proving $d=0$ would finish
but is exactly the old growth-rate equality. No proof of that
comparison or of an independent sublinear estimate was found.
