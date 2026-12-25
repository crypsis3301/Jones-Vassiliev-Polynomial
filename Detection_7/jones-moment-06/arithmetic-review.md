# Counting connected sums of two prime tails

I reviewed §§26–28 of [unrolling.tex](unrolling.tex) at SHA-256
9a1c75811c95bceca7f964be249d88db951b59f6ae37a92cc8ae71f866462adc.
The earlier project revision is 1cef0bf04425265b9c0c4023190469d831350e9f.
I read the first proposition of Detection_4/02b-primefamilies.tex
and its proof first, as requested. I take that proposition and the
geometric properties of its residual tangle as inputs. I also take
the earlier rank, width and split-closure results of the current
draft as inputs. I reconstructed the two counts before comparing
them with the newly inserted proof.

**Verdict.** Both asymptotics and the stated leading constant hold for
the specified set of sums. A second construction below ensures the
existence of a family with positive rank slope under the same initial
two-unit, nonnugatory strip hypothesis. This is conditional throughout.
It does not imply that any such strip or nontrivial unit exists.

## Prime types and orientations

The earlier proposition gives a fixed oriented summand and a residual
twist family. Local extraction leaves the same endpoint permutation
at every full twist. If the residual crossing circle were nugatory all
residual knots would be isotopic, contradicting distinctness on the
tails. Opposite signs give zero linking number, so the two displayed
intersections are already minimal by parity and nonnugatoriness.

Choose a single orientation of each residual prime. Distinctness as
unoriented primes implies that neither a chosen prime nor its reverse
represents any other chosen prime. Oriented prime decomposition gives
one sum per finite multiplicity vector. Forgetting orientation on this
set is injective too. An unoriented equality preserves the multiplicities
of the underlying unoriented primes. The constants need not apply to
the larger set obtained by including independent reversals of every
noninvertible prime. Repeated numerical ranks carry distinct labels.

## Crossing count

Enumerate the tails alternately, starting at a common positive threshold.
Then \(2|n|=j+O(1)\). The two-index width inequality with the other
index fixed gives \(W(P_j)\ge j-O(1)\), and inserting the twists gives
\(c(P_j)\le j+O(1)\). The rank-one argument of §19 and reduced
Khovanov unknot detection give \(W(P_j)\ge1\). The reduced tensor
product over a field gives both extreme quantum degrees additively up
to a common shift. In particular \(W\) adds exactly. Diagram sums
give crossing subadditivity.

Choose one integer \(B\ge0\) covering both errors. The cost of a vector
lies between its weighted sums with weights \(\max(1,j-B)\) and \(j+B\).
Write \(P(X)\) for the ordinary cumulative partition count through
\(\lfloor X\rfloor\), including the empty partition. Erasing parts
of sizes 1 through \(B\) has fibers of size at most
\((1+\lfloor X\rfloor)^B\). The smaller weights allow exactly \(B\)
extra labels of size one, giving the same factor for the upper bound.
Consequently
\[
 (1+\lfloor X\rfloor)^{-B}P(X)\le A_c(X)
 \le (1+\lfloor X\rfloor)^B P(X).
\]
The largest ordinary partition number in this sum is the last, by
adjoining a part of size one. Hardy–Ramanujan therefore yields
\(\log A_c(X)=\pi\sqrt{2X/3}+O(\log X)\). This uses no additivity
conjecture for minimum crossings.

## Rank count

If \(\nu=0\), the growth theorem gives constant rank throughout the
family. Hence \(A_h(X)\) is infinite for all \(X\) at least that rank.
Otherwise \(b_j=h(P_j)=\nu j+O(1)\) with every \(b_j>1\). Thus
\(B(y)=\#\{j:b_j\le y\}=\lambda y+O(1)\) with \(\lambda=1/\nu\).
Each bounded rank admits finitely many vectors, since the available
labels and the total multiplicity are bounded. Rank multiplies, so
for \(\Re s>1\) absolute convergence gives
\[
 \log D(s)=\sum_{k\ge1}\frac{1}{k}\sum_j b_j^{-ks}.
\]
The \(k=1\) term is
\(\lambda s/(s-1)+s\int_1^\infty(B(y)-\lambda y)y^{-s-1}\,dy\).
The integral is holomorphic on \(\Re s>0\). The higher terms converge
locally uniformly on \(\Re s>1/2\), bounded there on every smaller
closed right half-plane by a convergent geometric majorant over \(k\)
and a convergent sum over \(j\). Thus subtracting \(\lambda/(s-1)\)
leaves \(G\) holomorphic near 1, including the constant \(\lambda\)
from the first term.

For \(s=\sigma+it\), \(1<\sigma\le2\), split the linear sum at
\(Y=2+|t|\), including equality in the initial sum. The head is
\(O(\log Y)\). Stieltjes integration of the tail gives
\[
 \lambda Y^{1-s}/(s-1)+O((1+|s|)Y^{-\sigma}),
\]
including the boundary contribution of the bounded discrepancy.
Away from \(|t|<\eta\) this proves the uniform polynomial growth of
\(D\) used in §28. Higher terms are uniformly bounded there.

The count \(A_h(e^L)\) vanishes at negative \(L\). Its exponential
tilt by \(e^{-\sigma L}\) is integrable by the convergent series
\(D(\sigma)/\sigma\). Compact smooth convolution justifies ordinary
Fourier inversion, since the tilted kernel has rapidly decreasing
transform uniformly for \(1\le\sigma\le2\). Put
\(r=\sqrt{\lambda/L}\), \(\sigma=1+r\). At zero the exponential
factor peaks at \(e^{L+2\lambda/r}\). The region \(|t|\ge\eta\)
contributes \(O(e^{\sigma L})\) for each fixed kernel and \(\eta\).
On \(r\le|t|\le\eta\) the exponent drops by at least
\(\lambda/(2r)\), and \(G\) is bounded for small enough \(\eta\).
On the central segment set \(t=r^{3/2}u/\sqrt\lambda\). The complex
linear term vanishes and the exponent relative to the peak tends
to \(-u^2\), with absolute exponential bounded by \(e^{-u^2/2}\).
Thus the multiplicative prefactor after Gaussian integration is
\[
 e^{G(1)}\Phi(1)\frac{r^{3/2}}{2\sqrt{\pi\lambda}}
 =e^{G(1)}\Phi(1)\frac{\lambda^{1/4}}{2\sqrt\pi}L^{-3/4}.
\]
For a probability kernel supported in \([-\epsilon,\epsilon]\), the
two smoothed values at \(L\pm\epsilon\) bracket the unsmoothed value,
including at jumps. The two limiting factors relative to the claimed
answer are \(e^{\pm\epsilon}\Phi(1)\). They tend to one as
\(\epsilon\downarrow0\) after \(L\to\infty\). This proves the formula
in the draft with its stated constant.

## Positive slope from a doubled residual tangle

Use the residual tangle \(T\) from the first proposition above.
It has horizontal matching, and its branched double cover \(M\)
is irreducible with incompressible torus boundary. Its skein is a
signed monomial times the horizontal matching \(H\). For the last
fact, as in the opening computation of the next proof in that file,
absorb the fixed writhe correction into \(xH+yD\), with \(D\)
vertical and \(\delta\) the bracket loop value. The denominator
closure gives \(x+\delta y=1\), and the constant turnback projector
in the all-unit twist expansion gives \(\delta x+y=\delta\).
Since \(\delta^2\ne1\) in the function field, \(x=1,y=0\).

Join two copies horizontally, and close the row with a vertical braid
of \(m\) full twists in the last slot, cyclically connecting upper ends
to upper ends and lower to lower. Both copies connect horizontally.
Tracing the resulting single component gives opposite orientations
on the two braid strands. Skein substitution leaves a capped braid,
an unknot, times a signed monomial. A knot Jones monomial is one by
its value and derivative at one. Hence every new filling is a unit.

The two-component resolution is the numerator closure of \(T+T\).
It has one filling mark on each component. A Conway sphere encloses
the first copy, leaving the other copy with straight extensions on
the opposite side. Its branched double cover is \(M\) glued to \(M\)
along the boundary torus. This union is irreducible by the standard
incompressible-boundary gluing lemma. A splitting sphere would lift
to two spheres, each nonseparating since both sides of the split
have connected branched covers and the other lifted sphere still
joins them. This is impossible in the irreducible union.

The split criterion and growth theorem now give positive slope for
the doubled family. Rank growth excludes a nugatory strip. Apply the
same first proposition to the doubled family. Extraction divides
all ranks by a single fixed positive factor \(h(J)\), so its residual
prime tails still have positive slope. This does not assert that the
original tails had positive slope. No exact formula for the new slope
or JSJ count is needed.

## A further divisibility check

For a unit family with horizontal matching, each \(\ell_\gamma p_\gamma\)
is even, by endpoint matching for rational components and even lengths
for specials. At \(z=\mathrm i\), the Euler columns of §11 and the
filling arc give
\[
 \left|\sum_\gamma\epsilon_\gamma\ell_\gamma
       (q_\gamma-2np_\gamma)\right|=1,
 \qquad \epsilon_\gamma^4=1 .
\]
Indeed the common filling phase has modulus one, and the target
columns retain their relative phases. Boundedness on even one tail
forces the coefficient of \(n\) to vanish. Divide
\(\sum_\gamma\epsilon_\gamma\ell_\gamma p_\gamma=0\) by two and
reduce modulo \(1+\mathrm i\) in the Gaussian integers. All fourth
roots become one. Thus \(\nu/2=\sum_\gamma\ell_\gamma|p_\gamma|/2\)
is even. In the growing case \(4\mid\nu\) and \(\lambda\le1/4\).
