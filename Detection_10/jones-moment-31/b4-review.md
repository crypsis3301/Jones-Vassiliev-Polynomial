# Review of the four-strand argument

I reviewed [b4.md](b4.md) from [the round 31 target](target.md)
(reference checkout 86ed3865ded031693776f7a9decb3c9e98f73b95 and
prototype through round 30). The target asks whether every classical
oriented knot in \(S^3\) with \(V=1\) is unknotted, in particular in
genus one with Alexander polynomial one. The proposed intermediate
implication is \(V=1\Rightarrow J_3=1\) for the reduced zero-framed
third color.

**Verdict.** The conditional results and the two examples check out.
Read “normal” throughout as \(N\triangleleft B_m,\ N\subseteq H_m\).
Normality just in \(H_m\) would not justify conjugating by braid
generators. I use the generic commutant and ribbon facts in
[Note 15A](../../Detection_9/jones-moment-15/matrices15.tex#L149) and its cited
curve separation input for the unbounded sequence of levels. I
checked their application here and did not audit the external theorems
or the local Burau faithfulness preprint.

## Kernel and sectors

The normalized fundamental next-to-top block has one exceptional
eigenline for each generator. Their span is invariant since each
generator changes every vector by an element of its own line.
Irreducibility and the dimension \(m-1\) give a basis. Disjoint
generators preserve each other's lines and must fix them since the
lines are distinct. On adjacent lines the braid relation gives
\((1+t)(t-bc)=0\), allowing the indicated rescaling. This argument
also applies to the two-dimensional fundamental output zero on four
strands after folding, since the two paired labels must match. Thus
the three normalized blocks are \(1,\psi_4,\psi_3\phi\).

At \(t=-1\) the quotient by \(e_1+e_3\) sends generators 1 and 3 to
\(\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)\)
and generator 2 to
\(\left(\begin{smallmatrix}1&0\\-1&1\end{smallmatrix}\right)\).
The half twist and the product of generators 1 and 2 give the
standard free product factors projectively. Consequently
\(\psi_4(h)=I\) forces \(\phi(h)\) central, and the determinant
\((-t)^{e(h)}=1\) forces \(e(h)=0\). The folded central element is
therefore trivial. The reverse inclusion follows from the top and
next-to-top fundamental blocks. Specialization of the full tensor
representation gives purity.

The color-three multiplicities at width four, in increasing output
order, are \(3,6,6,3,1\). Output zero folds by matching paired
labels. For any \(m\ge4\), the output \(2m-2\) has one exceptional
line per generator because the first pair can drop from label 4 to
2 only with every subsequent fusion maximal. Normalizing by \(v^4\)
gives exceptional eigenvalue \(-v^{-8}\), so this block is reduced
Burau at \(t^2\) by the same calculation. The parameter substitution
preserves a generic identity. The top block is a writhe character.
Thus only outputs 2 and 4 can detect \(H_4\).

For every remaining even \(j\le 2m-4\), all three eigenvalues occur
since \(|j-l|\le 2m-4\) for \(l=0,2,4\), and \(m-2\ge2\) makes each
required complementary label available. The separation proof of
[Note 15A](../../Detection_9/jones-moment-15/matrices15.tex#L969) then applies to any
such block \(W\) active on \(N\). In detail, the translates of a
minimal \(N\)-module give a sum of simple modules. The finite-index
stabilizer of any isotypic component contains powers of all generators,
which recover the generators by interpolation. Thus \(W\) is
isotypic. Scalars on \(N\) would have determinant one by zero writhe
and would be constant roots of unity specializing to one on the
pure fundamental cable.

In the resulting projective factorization \(U\otimes M\), normalized
factor exponents add to \(\{0,1,3\}\), impossible for two nonscalar
factors. Conjugacy makes the scalar factor uniform across generators,
and nontrivial \(N\)-action forces it to be \(M\). Braid irreducibility
gives \(\dim M=1\). A second block containing \(W|_N\) would have to
carry the same generator spectra with scalar multiplier one and hence
the same braid action up to multiplicity. The full twist acts by
\(\theta_j/\theta_2^m\), distinguishing the outputs. The separate
matrix summand for \(W\) therefore survives the trace pairing with
every invertible closing matrix, whereas a constant functional on
the group factors through the trivial summand. This proves the
same-width equivalence including its quantifier over closing braids.

## Cabling

There is a short alternative check of the Brunnian intersection.
For each \(i\), let \(F_i\) be the kernel in \(P_4\) of deleting
strand \(i\). A pure braid centralizing \(F_i\) commutes with every
square of a half twist along an arc from \(i\) to another puncture.
It fixes the corresponding two-point curves by uniqueness of the
curve of a Dehn twist, hence the joining arcs and the half twists.
These half twists generate \(B_4\). Indeed, for a standard arc
between two other punctures choose a joining arc from \(i\) meeting
it only at one endpoint. Write \(a,b\) for the latter and standard
half twists respectively. Both \(a\) and \(bab^{-1}=a^{-1}ba\)
involve \(i\), giving \(b\) as well. Thus the centralizer is central.
Starting with any nonidentity \(h\in H_4\), replace it successively
for \(i=1,2,3,4\) by a nonidentity commutator with some element of
\(F_i\). Each replacement is possible because zero writhe excludes
nonidentity central braids. Normality in \(P_4\) retains all earlier
deletion identities and membership in \(H_4\).

For this Brunnian braid the first doubling uses deletion on every
summand with an \(X_0\). Later doublings use that \(X_2^{\otimes d}\)
contains every even label through \(2d\) for \(d\ge2\). Purity and
naturality justify simultaneous independent summands, including
their multiplicities. Indefinite failure would give identity on
every tuple of even labels. In the [kernel lemma](../../Detection_9/jones-moment-15/matrices15.tex#L1176)
only allowed input projectors need specialize. At odd \(r\) the
invertible \(X_{r-2}\) changes parity, and every pure pair twist
involving this extra label acts by a scalar. Thus each fixed boundary
sector has scalar action, contradicting separation of a moved pair
curve from its image at sufficiently high odd parameters as used
there. This step depends on the cited Freedman–Walker–Wang result.

At first detection \(m=4\cdot 2^r\), the preceding separation
argument already works. Tensoring with identities preserves both
kernel membership and detection at larger widths. The exponent has
no bound here. Width is presentation size and the construction
imposes no genus or Alexander restriction.

## Independent checks of the examples

Multiplying the [four-braid closure formula](../../Detection_1/JVP_four_braid.tex#L33)
by \(t\) inside the parentheses gives exactly the proposed unit
equation. I checked the cited writhe restriction and four-root
HOMFLY interpolation in that note. Writhe of absolute value five
would force breadth six, excluding genus one. The two signed
unknot stabilizations have the stated different folded traces.

I reran [b4.py](b4.py) and separately multiplied Laurent rows by
the Burau generators and their inverses. The shared coefficient
lists below are in increasing exponent order starting at the
specified exponent, in the order of the examples in b4.md.

| Pair | Trace | Start | Coefficients |
|---|---|---:|---|
| 1 | A | −5 | −1, 3, −6, 9, −13, 15, −15, 13, −9, 6, −3, 1 |
| 1 | B | −5 | −1, 4, −9, 15, −20, 20, −15, 8, −3 |
| 2 | A | −6 | 1, −2, 3, −4, 5, −5, 4, −3, 2, −1 |
| 2 | B | −3 | −2, 4, −7, 8, −6, 3, −1 |

I also computed the full fundamental quantum trace on the untwisted
eight-strand double at \(v=2\bmod 101\). Because the permutation is
a four-cycle, only constant choices in \((X_0\oplus X_2)^{\otimes4}\)
contribute to its trace. The all-zero contribution is one. Hence
the doubled trace \(C\) gives \(J_3=(C-1)v^{-8e}/[3]\). The values
of \(C\) were \(23,91,100,54\), giving \(13,44,39,27\). The
original four-strand calculation gave \(V=86,86,58,58\). The denominators
are nonzero. This independently recovers the fused calculation.

The examples disprove recovery from the two traces and writhe over
all four-braid knots. Neither pair belongs to the unit fiber. The
conditional kernel argument supplies no implication from a single
unit trace to an operator identity. The third-color implication
and the unknot question remain open here, including in the priority
genus-one case.
