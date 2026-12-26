# Independent check of the composition law

I reviewed the supplied Note 10, §§1–3, 33–39 and 42, against
the target at 9886e08473f894aaa4a4941c458e15037a510631. I assumed
Lemma 8 and the geometric probe and splitting results, including
§13. I found no gap in the polynomial implication or in the order
of quantifiers of the unknot test.

## Recovering the identity from one sample

The horizontal product in §35 gives through coefficient
\(A^9-A^5-A^{-7}\) and cap eigenvalue \(-A^{-3}\). After
division the stack acts by \(p+\rho^c(\rho^*)^{c'}(I-p)\).
The powers and their mirrors share a single projector, so one
factor of \(d\) per physical stack clears the denominator.
In the product of the raw bracket and its star each slot offers
at most one choice of \(\rho^c(\rho^*)^{c'}\) and one of its star,
even for a reflected slot. Hence each multiplicity is at most
\(m\). The two leading degrees recover both multiplicities by
a matrix of determinant 128. Their range is 0 through \(16m\).
Twist digits lie between \(-12m\) and \(12m\) after cancelling
the common phases between halves. Both digit ranges have width
less than \(40m+1\).

With power boxes replaced by identity or a single twist, and
stacks initially replaced by through strands, the result is a
knot. Each smoothing or cup-cap substitution adds at most one
component. A twist costs at most 18 degrees for six crossings
and smoothings plus 6 for the scalar, or 12 for the other
numerator term. This gives \(3C+2+2m+24M\) per half. For the
fixed comparison term, \(PP^*\) costs at most \(4s\) regardless
of the position of the support of \(P\). The remaining factors
cost at most \(4+4m+24M\). Both sides fit the stated \(D\).
The leading degrees of different power factors are separated by
at least \(2D+1\). Even when their lower terms overlap, the
highest nonzero group has an uncancellable leading term. This
forces the identity for all nonnegative choices of powers.

## From the identity to arbitrary inputs

At the chosen transcendental point, the conjugated projections
span the Hermitian operators on \(L\). Their phase products give
an open set by the inverse function theorem, and normalized
modulus squared is real analytic on the connected product of
unitary groups. For width two one phase suffices. For each input
of width at least two the nonzero component off the cap projector
at \(A=i\) follows by putting equal spins on the two endpoints
and opposite spins on their distinct partners. Thus the stacks
give infinitely many radii independently. Polynomials vanishing
on those spheres vanish along every real ray, successively in
each variable. Width one has a single normalized point.

The normalized exterior is a polynomial of constant modulus on
the full affine product, hence constant on every real line.
Comparing actual cuts with unknot cuts gives a rational identity
by transcendence. The signed monomial left after writhe correction
is fixed by value and first derivative at one. Consequently the
law applies to every replacement with the same pairings. A finite
span bound on one tuple supplies the test threshold. If the law
fails, threshold \(n\) supplies a witness of span greater than
\(n\) at linear diagram cost on each fixed tuple.

## The scope of the test

Fix markings, slots and a common bound on all fixed crossings,
including the final probes. Choose the powers before selecting
the exterior. The probes preserve the cap row up to phase and
are invertible by specialization at \(i\). Their normalized
affine maps therefore carry the dense sets to dense sets.
For each exterior within the bound a successful test gives the
law, and the test inputs are unknots, so the prefactor is one.
Conversely universal unit preservation includes that very test.
Nontriviality for a nonsplitting exterior uses §13 separately.
Nothing here constructs a successful nonsplitting exterior from
an arbitrary nontrivial prime unit. The unrestricted finiteness
question remains open in this argument.
