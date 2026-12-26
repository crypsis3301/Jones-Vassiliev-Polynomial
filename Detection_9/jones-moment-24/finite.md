# Finite positive prime fibre

## Independent starting argument (before archive comparison)

Let the oriented prime knot types with normalized Jones polynomial 1 in
the three-sphere form a finite nonempty set. Does this force a contradiction?
Every invisible knot (Jones polynomial 1) is a sum of these primes, since
Laurent units are monomials and the knot normalization fixes the value
and derivative at 1. I will test a global consequence for the bigraded
reduced Khovanov dimensions over a field. A nontrivial invisible prime has
rank greater than 1. Euler characteristics then force a vertical pair of
bidegrees at fixed quantum grading. A deformation to rank one with
strictly positive quantum shifts would force another quantum grading,
hence an affinely independent triple. Under connected sum the bigraded
dimension polynomials multiply. Finiteness would give a uniform planar
convolution estimate for every invisible knot of crossing number c.
One expects quadratically many distinct occupied bidegrees of exponential
rank, with maximum dimension comparable to total dimension divided by c.
The argument needs a check on the reduced deformation and a uniform
comparison of c with the number of summands. There is as yet no argument
giving an opposite bound.

## Comparison and result

The starting rank and lattice arguments overlap with
[trial 13](../../Detection_5/jones-trial-13/explore.md)
of the sibling archive at 9886e084. The rank-one deformation argument is
in [round 6](../../Detection_7/jones-moment-06/width-review.md). In the local rounds
01–23 the closest result I found is [round 5, Section 6](../../Detection_7/jones-moment-05/pairing.tex),
which gives strict log-concavity for a fixed displacement in the interior
of a large power. I therefore changed the question to one concerning
**every** site, including boundary sites, every displacement in a common
sublattice, and arbitrary products with no restrictions on multiplicities.
The proof below uses only nonnegativity and finite generation. It does
not need the deformation, unknot detection by homology, or any family
of additional Jones evaluations.

**Consequence.** If there are finitely many oriented prime Jones units,
then there exist an integer $M\ge1$ and $\eta>0$ with the following
property. For every nontrivial Jones unit $K$, put
$b(x)=\dim_{\mathbb F_2}\widetilde{Kh}^{i,j}(K)$ at $x=(i,j)$, using
ordinary integral homological and quantum degrees. For all
$x\in\mathbb Z^2$ and all $v\in M\mathbb Z^2$,
$$
b(x-v)b(x+v)\ \le\ \exp(-\eta |v|^2/c(K))\, b(x)^2. \tag{1}
$$
In particular any occupied endpoints at such spacing force an occupied
midpoint, even on a face. In each residue class modulo $2M$ at most one
global maximizer of $b$ can occur. There are at most $(2M)^2$ in total.

This also controls near-maxima after arbitrary exponential weighting.
For $\theta\in\mathbb R^2$ write $f(x)=e^{\theta\cdot x}b(x)$, let
$F=\max f$, and take $t\ge0$. Uniformly in $\theta$, at most
$$
C(1+c(K)t)
$$
sites satisfy $f(x)\ge e^{-t}F$, where $C$ depends only on $M,\eta$.
Indeed the exponential factors cancel in (1). Two such sites in the
same residue class modulo $2M$ are at distance at most
$2\sqrt{2c(K)t/\eta}$, by applying (1) at their midpoint and bounding
its value by $F$. Count lattice sites of each class in a square of
this diameter in each coordinate. The same statements hold within
any fixed convex window containing an occupied site since it contains
each relevant midpoint.

Indeed, the [prime decomposition argument](../../Detection_7/jones-moment-03/transfer.tex)
gives $n\ge1$ prime unit factors. Genus additivity and Seifert's algorithm
give $2n\le 2g(K)\le c(K)$. The reduced bigraded dimension polynomial is
the product of the prime ones. One can mark the joining arcs, identify
the two marked circles in each pair of smoothings and use the reduced
label on their common circle. This tensors the reduced cubes, with the
usual reduced normalization making the gradings additive. Künneth over
the field gives the assertion. Apply the following theorem with $n$
in the denominator, then weaken the bound.

## A coefficient theorem for finite supports

Fix a finite set $A\subset\mathbb Z^2$. Let $b(x)$ denote the coefficient
at $x$ in a product of $n\ge1$ Laurent polynomials with nonnegative real
coefficients supported in $A$. Then (1) holds with $c(K)$ replaced by $n$
and $M,\eta$ depending only on $A$. Individual factors can vary arbitrarily,
including their weights.

**Reduction to signs.** Expand a product of two coefficients at targets
of total $2x$. For each factor record the unordered pair of exponents
chosen in the two expansions. Its weight is unchanged upon swapping.
Discard the equal pairs from the swap choices. Each remaining pair
supplies a vector $d\in D=(A-A)\setminus\{0\}$ with an independent fair
sign. The difference of the two target sums is the signed sum $S$. Each
fixed list of unordered pairs contributes its weight times the number
of choices of signs times $\Pr(S=2v)$ for $b(x-v)b(x+v)$ and times
$\Pr(S=0)$ in place of that probability for $b(x)^2$. Thus it suffices
to prove that for a fixed finite $D\subset\mathbb Z^2\setminus\{0\}$
there are $M\ge1$ and $\delta>0$ such that for every sum $S$ of $N\ge1$
independently signed members of $D$, repetitions allowed,
$$
\Pr(S=w)\le e^{-\delta |w|^2/N}\Pr(S=0)
\quad (w\in M\mathbb Z^2). \tag{2}
$$
Indeed $N\le n$ and $w=2v$. With no sign choices the assertion is immediate.

**Proof of (2).** If this fails, take violations for $M=m!$ and
$\delta=1/m$, along $m\to\infty$. Necessarily $w\ne0$ is attained, so
$|w|\to\infty$. Pass to a subsequence on which each multiplicity is
constant or tends to infinity. Denote by $U$ the nonempty set of vectors
of diverging multiplicities $n_d$, and put $W=\operatorname{span}_{\mathbb R} U$.
Write $S=T+B$, where $T$ uses $U$ and $B$ has a fixed finite symmetric law.
Every integral linear functional annihilating $W$ is bounded on the
attained $w$ and takes values in $m!\mathbb Z$ there. A finite basis of
such functionals shows $w\in W$ eventually, since $W$ is rational.
Only $B$-values $b\in W$ can contribute to either probability.

Use fixed integer coordinates for the rank $r$ lattice $W\cap\mathbb Z^2$.
Norms change by bounded factors and $w$ still lies in $m!\mathbb Z^r$.
Among bases $d_1,\ldots,d_r$ from $U$, choose one maximizing
$$
|\det L|,\qquad L=(\sqrt{n_{d_1}}d_1,\ldots,\sqrt{n_{d_r}}d_r).
$$
Pass to a subsequence fixing the basis vectors. By replacing one column
at a time, every coordinate of $L^{-1}\sqrt{n_d}d$ has modulus at most
one. Also $\|L^{-1}\|\to0$ and $\|L\|\le C\sqrt N$.
Put $a=L^{-1}w$ and $p(z)=\Pr(T=z)$.

Consider any fixed $b$ from the bounded part for which at least one
of $p(w+b),p(w-b)$ is positive. For all large $m$, $w$ belongs to
$2\sum_j\mathbb Z d_j$, by the factorial divisibility and the finite
index of this subgroup. Consequently
$$
b\equiv\sum_{d\in U} n_d d\pmod{2\sum_{d\in U}\mathbb Z d}.
\tag{3}
$$
We prove uniformly over these finitely many $b$ that
$$
p(b)\asymp |\det L|^{-1},\qquad
p(b)-\tfrac12[p(w+b)+p(w-b)]
\ \ge\ c |\det L|^{-1}\min(1,|a|^2). \tag{4}
$$
Here and below the constants may depend on the extracted subsequence
but are independent of its index, which suffices for a contradiction.

Use normalized Fourier measure on the torus of periods $2\pi$. The two
quantities on the left of (4) are the integrals of
$$
F_b(t)=\cos(b\cdot t)\prod_{d\in U}\cos(d\cdot t)^{n_d}
$$
with respective multipliers $1$ and $1-\cos(w\cdot t)$. Tile the torus
up to null boundaries by cells centered at the finitely many $t_0$
with $d_j\cdot t_0\in\pi\mathbb Z$ for all basis vectors. In each cell
write $t=t_0+L^{-\mathsf T}u$, with
$|u_j|\le \pi\sqrt{n_{d_j}}/2$. This is the pullback of the standard
boxes around the multiples of $\pi$ by the integer basis matrix transposed.
The Jacobian is $|\det L|^{-1}$. The basis factors bound $|F_b|$ by
$e^{-|u|^2/2}$ since $|\cos y|\le e^{-y^2/2}$ for $|y|\le\pi/2$.
On every cell the second multiplier is $1-\cos(a\cdot u)$ since
$w\in2\sum_j\mathbb Z d_j$. It is bounded above by
$2(1+|u|^2)\min(1,|a|^2)$.

If some $d\in U$ has $d\cdot t_0\notin\pi\mathbb Z$, its factor tends
uniformly to zero on every bounded $u$-ball. At every other center
the sign of $F_b$ there is positive by (3), and remains positive on
each fixed ball for all large $m$. On the unit ball it is bounded
below by a positive constant, since
$\sum_{d\in U}n_d(d\cdot L^{-\mathsf T}u)^2\le r|U|\,|u|^2$
by the column bound, and the $b$-factor has absolute value tending to one.
The origin is one such center. On the unit ball the integral of
$1-\cos(a\cdot u)$ is at least $c_r\min(1,|a|^2)$ by Taylor expansion
at zero, strict positivity elsewhere and decay of the Fourier transform
of the ball at infinity. Taking a large fixed ball to control all tails
by the integrable Gaussian bounds, then taking $m$ large on that ball,
proves (4). Keeping the multiplier estimate at **every** cell is
important when the ratio of the largest and smallest variances diverges.

For large $|a|$ we also need decay. Split each $n_d$ into two halves
rounded down and up. Each independent part $T_i$ has maximal atom
at most $C/|\det L|$ by the same Gaussian bound on the basis cells,
since each basis multiplicity retains at least a third of its size.
Each coordinate of $L^{-1}T_i$ is a signed sum with squared weights
summing to at most $|U|$, by the column bound. The elementary exponential
moment estimate $\cosh z\le e^{z^2/2}$ and a union bound give
$\Pr(|L^{-1}T_i|\ge t)\le C e^{-ct^2}$. For $T_1+T_2=z$ one part
has rescaled norm at least $|L^{-1}z|/2$. Sum over that part and use
the maximal atom bound for the other, obtaining
$$
p(z)\le C|\det L|^{-1}\exp(-c|L^{-1}z|^2).
$$
As $L^{-1}b\to0$, this and (4) imply, for some $\gamma>0$,
$$
\tfrac12[p(w+b)+p(w-b)]\le e^{-\gamma |a|^2}p(b).
$$
Indeed the Gaussian estimate absorbs its prefactor beyond a fixed
radius, and (4) suffices up to that radius. The same inequality is
automatic when both terms vanish. Average over the symmetric law of
$B$, using symmetry of $T$ as well. Since $|a|^2\ge c'|w|^2/N$
in the original norm, we contradict the chosen violations for large $m$.
This proves (2) and the coefficient theorem.

## Scope and gap

The quantifier on $M$ matters. With support $\{0,1,3\}$ in one dimension,
the outermost coefficient of $(1+z+z^3)^n$ and the one two places below
it are positive, but their midpoint is zero for every $n$. A condition
only on a fixed proportion of the interior would miss this obstruction.
The proof gives existence of a common spacing, without a numerical bound.

Even in one dimension, the obvious attempt to take the least common
multiple of the individual two-term factor gaps fails. Consider
$$
(1+z)(1+z^6)^4(1+z^{10})^2(1+z^{15}).
$$
The gaps have least common multiple 30. The coefficients at 0 and
60 are both one and the coefficient at 30 is zero. Indeed representing
30 by the available exponents would require choosing 0 or 1 of the
15 and of the 1, with matching parity. Choosing neither would give
$3a+5b=15$ with $0\le a\le4$, $0\le b\le2$, which is impossible.
Choosing both would give $3a+5b=7$, equally impossible. Equivalently,
for signed steps $1,6,10,15$ with multiplicities $1,4,2,1$, the
target 60 has one sign assignment and 0 has none, although 60 belongs
to every $2d\mathbb Z$. This tests why divisibility at the Fourier
centers alone, without controlling small multiplicities, is insufficient.

The first missing step toward impossibility is to force violations for
arbitrarily coarse spacings from the existence of one nontrivial unit.
For example it would suffice to force unboundedly many global maximizers
on some sequence of units. All products from any finite list satisfy
the theorem by construction, even if one also permits mirrors and arbitrary
nonnegative weights on that finite support. Taking connected powers alone
therefore cannot supply such violations. I have no proof that finite
positive is impossible or that any nontrivial unit exists. The argument
is self-reviewed, with no claim of literature priority.
