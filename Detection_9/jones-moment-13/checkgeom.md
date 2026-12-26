# Review of the disk-twist corollary and the order-five example

I checked the two proposed additions against the local Note 13 draft in
levels.tex, using the labels motion, norm, one, many, allsmall and occur.
The starting target and comparison are those of target.md. Both arguments
work. The draft table I read had one incorrect nonzero entry.

## Disk twists and a fixed summand

Let \(V_K=1\), let \(c(P)\le D\), and suppose a sequence of disk twists
with counts in \(m\mathbb Z\) gives \(J_m=P\#Q_m\). For every root \(z\)
of order \(r\mid m\), \(r\ge3\), the proof of motion gives
\[
V_P(z)V_{Q_m}(z)=1.
\]
Indeed the normalized twist on the surviving color \(k\) has sign
\((-1)^{k-w^2}=1\) and exponent \(k(k+2)-3w^2\) in \(A\), divisible
by four for either parity \(k\equiv w\bmod 2\). Since \(A^{-4}=z\),
its \(m\)-th power is one. This checks each step individually, including
negative counts and changes of disk. Each shifted primitive irreducible
factor \(g\) of \(V_P\) has degree \(d\le D\) by span and is a unit
at every such \(z\) in \(\mathbb Z[z]\).

For \(m\ge B(D)\), a noncyclotomic \(g\) would give
\(\log R_g(m)\le H+d\log 2\), since at most the root \(-1\) is
untested and \(g(1)=1\). This contradicts norm. For a prime \(p\)
in the specified interval, occurrence forces \(R_g(p)=1\).
By many, one fixed noncyclotomic factor permits at most
\(\lfloor d/2\rfloor\) such primes. In particular more than
\(\lfloor D/2\rfloor\) primes leave only cyclotomic factors.
This uses no bound or uniformity on the complements.

For a normalized product of cyclotomic factors, pair the roots of
arguments \(\pm\theta\), with multiplicity. Neither \(1\) nor \(-1\)
can occur by evaluation of the factors at one. Near zero,
\[
 |V_P(e^{ix})|
 =\prod_{\theta}\frac{\cos x-\cos\theta}{1-\cos\theta}
 =1-\frac{x^2}{2}\sum_\theta\frac{1}{1-\cos\theta}+O(x^4).
\]
The same modulus has quadratic term \(3a_2(P)x^2\), since \(V'_P(1)=0\)
and \(V''_P(1)=-6a_2(P)\). The sign follows directly from the skein
relation in the draft. At an intercomponent switch, first differentiation
gives \(V'_+(1)-V'_-(1)=-3\) for the two-component link. The split
case gives zero derivative, hence \(V'_L(1)=-3\operatorname{lk}(L)\).
At a knot crossing, second differentiation gives the difference
\(-6\operatorname{lk}(L_0)\), which agrees with \(-6\) times the
Conway coefficient difference. Both invariants vanish on the unknot.
Thus every nonempty product has strictly negative \(a_2\), and the
empty product gives \(V_P=1\) by normalization.

For occurrence at every integer \(3\le m\le\lfloor 2X(D)\rfloor\),
the prime tests force cyclotomicity. Each possible factor \(\Phi_j\)
has \(3\le j<X(D)/2\) by the estimate in allsmall. Occurrence at
\(m=j\) would then give \(V_P(\zeta_j)=0\), impossible. This applies
the factor argument of allsmall directly, without assuming that
\(V_P(\zeta_m)=1\) or that one common output passes all tests.

Consequently if \(K\) is crossing-minimal among nontrivial Jones units,
no nontrivial \(P\) with \(c(P)\le D<c(K)\) can occur at even one
large order or at more than \(\lfloor D/2\rfloor\) interval primes
when \(a_2(P)\ge0\). Regardless of sign, it cannot occur at every order
in the stated range. This gives a conditional geometric obstruction.
Forcing such an occurrence remains open. The argument alone gives no
new numerical bound for minimal crossings, reduced mod-two Khovanov
rank or the count of prime exceptions, and no strict independent
exclusion against the frozen comparison has been established here.

## The example

[Dirk Schütz, Geometric Topology, Example 3.15, p. 23](https://maths.dur.ac.uk/users/andrew.lobb/gt2014_BAD/notes.pdf#page=23)
gives precisely the three polynomials in the chosen convention.
Set \(f=t^{-1}V_T,\ g=t^4V_{\overline T},\ h=t^2V_E\).
Modulo 11, the powers from the first through the fourth of 5 are
\((5,3,4,9)\), and those of 9 are \((9,4,3,5)\). Both have order
five and hence define ring homomorphisms from \(\mathbb Z[\zeta_5]\).
The correct residues are

| image | \(f\) | \(g\) | \(h\) | \(V_T\) | \(V_{\overline T}\) | \(V_E\) |
|---|---:|---:|---:|---:|---:|---:|
| 5 | 0 | 8 | 4 | 0 | 7 | 5 |
| 9 | 2 | 0 | 9 | 7 | 0 | 5 |

In particular \(f(9)=1+4-3=2\bmod11\), correcting the draft's 6.
All three complex evaluations are nonzero by the minimal polynomial
\(\Phi_5\). Cancel common copies over \(\mathbb C\) before reducing.
Each reduction rules out one remaining trefoil type. Finally
\((1+z)h(z)=2\) at \(z=\zeta_5\), so \(|V_E(z)|=2/|1+z|>1\),
which determines the remaining exponent. There is no multiplicity bound.
