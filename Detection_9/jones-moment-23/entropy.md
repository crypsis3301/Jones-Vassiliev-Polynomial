# Counting simultaneous choices at composing pieces

Round 23, starting from 9886e084 and the assigned finite counting
problem. This is a conditional proof for the target in [target.md](target.md).
The counting argument below uses the centered-triangle encoding and the
tree recursion of [site.md](site.md) for its application. The two local
hypotheses on tokens require separate geometric proofs.

## Counting lemma

Let \(X\) be a disjoint union of the child sets of \(q\) specified parents,
and \(r=|X|\). Allow a group \(G\) fixing the parents individually to act
on \(X\) and on an ambient set of tokens. The available tokens need not be
invariant under \(G\). For a list of \(t\) available tokens fixed in advance
let \(H\) be their pointwise stabilizer in \(G\). Write \(H_u\) for the
stabilizer in \(H\) of a further token \(u\).

Assume the following properties, uniformly over all such choices.

1. For each \(H\)-orbit \(S\) on \(X\) of size at least ten there is an
   available \(u\) for which every \(H_u\)-orbit in \(S\) has size at
   most \(0.9|S|\).
2. For every integer \(B\) there is \(L(B)\) such that on each orbit
   \(S\) of size at least \(L(B)\), one can choose \(B\) available
   tokens, pairwise inequivalent under \(H\), each with \(H_u\)
   intransitive on \(S\).
3. For either variable point sets in \(X\) or variable sets of available
   tokens, the number \(N_s\) of \(H\)-orbits represented by sets of
   size \(s\) satisfies
   \[
        \sum_{s\ge0} z^s N_s\le W\exp(C(q+t+1)),
        \qquad z=e^{-C},\qquad C\ge1.
   \]
   Here \(W\ge1\) is common to all choices. Equivalence uses one group
   element for the whole set. It suffices to have this bound for the
   families counted in the proof.

In (1) and (2) an equivariant partition on \(S\) whose cells are
individually preserved by \(H_u\) suffices to witness the orbit splits.
Distinct histograms under the setwise stabilizer of \(S\) suffice to
distinguish token classes in (2) if they are invariant under transport.
No quantitative growth rate for \(B\) as a function of \(|S|\) is needed.
In (3) any bound \(N_s\le W\exp(C_0(q+t+s+1))\) suffices by summing a
geometric series and taking \(C\ge C_0+1\).

**Conclusion.** There is a finite \(M\) depending only on \(C\) and the
function \(L\) such that
\[
                 \log W\ge 2r/M-C(q+2).
\]
All logarithms are natural. In particular if the specified parents have
degrees at least \(CM\), then \(\log W\ge r/M-2C\).

### Proof

Take an integer \(A\) with \(A\log(1+z)\ge 11C+2\), put \(D=A\), and
choose an integer \(B\) with \(\log(B/D)-C\ge 2(11C+2)\).
Set \(L=\max(10,\lceil L(B)\rceil)\), \(M=2AL\), and \(R=r/M\).
The case \(r=0\) is immediate. Start without fixed tokens.

While an orbit has size \(s>M\), fix one token as in (1), updating
the group to its stabilizer. Charge \(1/s\) per point of the orbit.
Successive charged sizes for any given point decrease by factors at
most \(0.9\), even when other operations refine its orbits in between.
Thus each point incurs a total charge at most \(10/M\) by a geometric
sum backwards from its last charge. At most \(10R\) tokens have been
fixed and every orbit has size at most \(M\).

Let \(h(H)\) be the total number of orbits on \(X\). While
\(h(H)<AR\) and some available \(u\) satisfies
\[
                    h(H_u)-h(H)\ge D,
\]
fix one such token and update \(H\). Count the gain on **all** the
child sets together. This uses at most \(AR/D+1=R+1\) further tokens,
including any last step overshooting the target. Thus \(t\le11R+1\).

If \(h(H)\ge AR\), take one representative point per orbit and allow
every subset of these points. Two different subsets cannot be
\(H\)-equivalent. Their weighted count is \((1+z)^{h(H)}\), whence
by (3)
\[
        \log W\ge AR\log(1+z)-C(q+11R+2)\ge 2R-C(q+2).
\]

Otherwise every available token splits fewer than \(D\) orbits, since
each orbit on which its stabilizer is intransitive contributes at least
one to the gain. Orbits of size less than \(L\) contain fewer than
\(ARL=r/2\) points. The remaining orbits \(S_1,\dots,S_k\) have size
at most \(M\), so \(k\ge R/2\). For each \(S_i\) choose a menu of \(B\)
tokens by (2). Choose one token per menu independently and retain their
unordered union, of size at most \(k\).

To bound the loss, fix one such union \(U\) representing an \(H\)-orbit
of unions. Let \(a_i\) count members \(u\in U\) whose stabilizer \(H_u\)
is intransitive on \(S_i\). For any choice with union equivalent to \(U\),
transport its tokens to \(U\) by a single element of \(H\). This element
fixes every \(S_i\) setwise, so the token chosen for \(i\) must map to
one of those \(a_i\) members. Each member determines at most one option
from menu \(i\), by inequivalence inside the menu. Thus the number of
choices yielding this orbit is bounded by
\[
                 \prod_i a_i\le
                 \left(\frac{\sum_i a_i}{k}\right)^k
                 \le (D|U|/k)^k\le D^k.
\]
This includes coincident choices at different menus. Only the representative
union needs to consist of available tokens for the gain bound. Consequently
the weighted count in (3) is at least \(z^k(B/D)^k\), giving
\[
        \log W\ge k(\log(B/D)-C)-C(q+11R+2)
                \ge 2R-C(q+2).
\]
This concludes the proof.

## Use with diagram systems

For (3), it suffices that the fixed parent pins, fixed tokens and
variable sets of size \(s\) can be recorded by a system of at most
\(b(q+t+s+1)\) members with at most \(b(q+t+s+1)\) auxiliary bits,
where matching data force the required comparison. Indeed the sum of
unweighted system counts through this size is at most
\(x^{-b(q+t+s+1)} W(x)\) for \(0<x<1\). The constant \(C\) may absorb
all fixed per-item costs including the pinning.

In applying the centered-triangle lists in [site.md](site.md), distinguish
the fixed and variable entries by flags. Use one cut in the oriented foot
order, fixed before choosing variable data. A cut in a gap of the
restricted system can be recorded by its rank. The fixed entries in each
list occur in the same order regardless of variable data, so matching
them fixes them individually. No description of the greedy selection
order is needed. If a recovered entry determines a child \(i\) and
requires a reference visiting \(i\), use the first eligible directed
tether in the full diagram order, with the first eligible visit along
its directed walk. Include this reference whenever the entry is used.
The same reference is first in the restricted order whenever all retained
candidates belonged to the original eligible family. Eligibility and visit
order must be intrinsic under comparison, or the candidate family must be
flagged. This observation avoids recording arbitrary matchings to references.

Finally, let \(Q\ge CM\) be a fixed integer and take all composing
vertices of degree at least \(Q\) as the specified parents. Conditional
on (1)–(3) we have \(r\le M(\log W+2C)\). Pin all these parents and all
their children individually, at cost \(O_x(q+r+1)\) in the logarithm.
For the resulting subgroup apply the vertex-subset recursion in
[site.md](site.md) to the full tree. The formerly large composing
pieces have only singleton child orbits, the others have child orbits
of size at most \(Q\), and the hyperbolic permutation estimate still
applies to a subgroup. Thus weighted vertex subsets have log count
at least \(c(x,Q)J\) for a sufficiently small positive fixed weight.
The same pin and mark encoding, allowing a factor \(1+z\) for the root,
gives
\[
              c(x,Q)J\le\log W+O_x(q+r+1).
\]
Together these yield \(J=O_x(1+\log W)\), provided the local thresholds
are uniform. This last use of the encoding allows arbitrary vertex marks,
as in the weighted orbit count of [site.md](site.md).
