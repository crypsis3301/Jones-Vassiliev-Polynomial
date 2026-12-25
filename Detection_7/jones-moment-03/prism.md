# Simultaneous realizations for almost all types in short intervals

Use the oriented convention and the two-crossing construction of
[Amplification from one ordinary Jones unit](amplify.md). Assume that
the number \(q\) of oriented nontrivial prime Jones units is finite and
positive. Write \(B_n\sim v n^q\) for the number of oriented units of
minimum crossing number at most \(n\), including the unknot.

**Claim.** Fix \(0<\varepsilon<1\). There is a constant \(a>0\),
depending on the unit monoid with its crossing costs and on \(\varepsilon\),
with the following property. For any integer sequence \(s=s(n)\to\infty\)
with \(s=o(n)\), at every sufficiently large \(n\) we can select at least
\[
                    (1-\varepsilon)qv\,s n^{q-1}
\]
distinct oriented units with \(n-s<c(K)\le n-2\). They split into
disjoint families of at least \(as\) types each. For each family there is
one reduced prime shadow with exactly \(n\) crossings, with all but at
most \(s-2\) signs fixed, on which **each** member has at least \(2^{as}\)
assignments. Shadows may vary between families.

In particular, for each fixed sequence the fraction of all interval
types \(n-s<c(K)\le n\) captured this way is at least \(1-\varepsilon\)
on a set of budgets of natural density one. Apply the claim with
\(\varepsilon/2\) and use the density conclusion of Theorem 1 in
[the interval argument](amplify.md). The constant \(a\) can shrink as
\(\varepsilon\) decreases.

## A finite choice of blocks

Identify units with their prime multiplicities \(x\in\mathbb Z_{\ge0}^q\)
and write \(c(x)\) for the minimum crossing number. We have
\(2\|x\|_1\le c(x)\) by ordinary genus additivity and
\(c(x+y)\le c(x)+c(y)\) by joining diagrams. Use the convex body from
[the earlier dilation proof, lines 163–185](https://github.com/crypsis3301/Jones-Vassiliev-Polynomial/blob/1cef0bf04425265b9c0c4023190469d831350e9f/Detection_5/jones-dilation.tex#L163-L185)
at the crossing budget alone,
\[
  D=\overline{\operatorname{conv}}\bigl(\{0\}\cup
                     \{w/c(w):0\ne w\in\mathbb Z_{\ge0}^q\}\bigr).
\]
It is bounded and contains a full-dimensional simplex from the prime
axes. Its volume is \(v\) under the oriented convention. Indeed, vectors
through budget \(n\) lie in \(nD\). For any finite hull
\(P=\operatorname{conv}(0,w_1/p_1,\ldots,w_m/p_m)\) with
\(p_i=c(w_i)\), every integral \(x=\sum_i b_iw_i\) with \(b_i\ge0\)
satisfies
\[
                c(x)\le\sum_i b_ip_i+O_P(1).
\]
Use \(\lfloor b_i\rfloor\) copies and pay for the remaining integral
vector, bounded coordinatewise by \(\sum_i w_i\), with individual
primes. Thus all lattice points of \((1-\delta)nP\) fit for fixed
\(\delta>0\) and large \(n\). Lattice Riemann sums give the volume claim
by taking increasing finite hulls and then \(\delta\downarrow0\). The
hulls exhaust the interior, since any interior point lies inside a
small simplex whose vertices can be approximated by finite convex
combinations of generators. The boundary has measure zero.

Fix \(0<\delta<1/2\) with
\((1-2\delta)(1-\delta)^q>1-\varepsilon\).
Choose a full-dimensional finite \(P\) of volume at least
\((1-\delta)v\). For each facet \(F\) of \(P\) missing the origin,
select one vertex \(w/p\) of \(F\), \(p=c(w)\). The unit of vector
\(w\) may be composite. Write \(Q_F=\operatorname{conv}(0,F)\).
The pyramids \(Q_F\) cover \(P\) up to a null set and have disjoint
interiors, by taking the last point of \(P\) on each ray from zero.
The open cones through the relative interiors of different such facets
are disjoint for the same reason. Adding any nonnegative multiple of
\(w\) keeps a point of the open cone over \(F\) in that cone, since a
convex combination of a relative interior point and \(w/p\) stays in
the relative interior when the first coefficient is positive.

## Counting integer lines with multiplicity

Put \(t=n-s\). For the chosen \(F,w,p\), count cosets modulo
\(\mathbb Z w\) in \(\mathbb Z^q\) which meet the half-open prism
\[
              t\bigl((1-\delta)\operatorname{relint}F+[0,1)w\bigr).
\]
The line direction \(w\) is transverse to the facet plane. Each
represented coset contributes exactly \(t\) lattice points to the
prism, since its parameter in direction \(w\) runs through a translate
of \(\mathbb Z\) in \([0,t)\). This counts all residue classes even
when \(w\) is nonprimitive. If the distance to the facet plane from
zero is \(h\), the normal height of the unscaled prism is \(ph\).
Its volume is consequently \((1-\delta)^{q-1}pq\,\operatorname{vol}Q_F\).
Lattice Riemann sums divided by \(t\) give the coset count
\[
      \bigl((1-\delta)^{q-1}pq\,\operatorname{vol}Q_F+o(1)\bigr)t^{q-1}.
\]
For \(q=1\) the facet is a point and the prism an interval, giving
exactly \(w\) cosets.

The first point of a represented coset in the prism has the form
\(x=t(1-\delta)y+\theta w\), \(y\in\operatorname{relint}F\),
\(0\le\theta<1\). The rounding estimate gives
\(c(x)\le t(1-\delta)+p+O_P(1)\le t\) uniformly for large \(t\).
Choose the last \(z=x+\ell w\), \(\ell\in\mathbb Z_{\ge0}\), with
\(c(z)\le t\). This exists by the genus bound. Every \(z+jw\),
\(j\ge1\) integral, has cost greater than \(t\), and stays in the
open cone over \(F\). This ensures disjoint output sets both between
facets and between cosets within a facet.

## One shadow for each family

Put \(r=\lfloor(s-2)/p\rfloor\). Take minimum diagrams for \(z\) and
\(r\) copies of the block \(w\), and add \(n-c(z)-rp-2\ge0\)
one-crossing unknot diagrams. The two-crossing construction in
[the prime-shadow proof](amplify.md) produces a reduced prime shadow
of size \(n\). Fix the cancelling pair, the diagram for \(z\), and
the extra unknot signs. On each copy of \(w\) independently choose
the original assignment or a descending unknot assignment. They
differ because \(w\ne0\). For each integer
\(\delta r\le j\le(1-\delta)r\), this realizes \(z+jw\) on at least
\(\binom rj\ge2^{\delta r}\) assignments, by symmetry and
\(\binom rk\ge(r/k)^k\) for \(1\le k\le r/2\). Its cost is at most
\(t+rp\le n-2\). There are \((1-2\delta)s/p+O(1)\) such types per
coset. Finitely many blocks suffice, so a common \(a>0\) works for
the size and multiplicity bounds.

Multiplying by the coset count and summing the pyramids gives
\[
 \bigl((1-2\delta)(1-\delta)^{q-1}q\,\operatorname{vol}P+o(1)\bigr)
                           s n^{q-1},
\]
as \(t/n\to1\). The choices of \(P\) and \(\delta\) prove the claim.
The fixed cancelling pair excludes exact minimum diagrams for these
assignments. This is a conditional result on composite units and
near-minimum realizations and leaves detection and finiteness open.
