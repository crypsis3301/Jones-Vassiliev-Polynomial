# Review of the wrapping-two twist argument

I checked the proposed proof against [curves-review.md](curves-review.md) (SHA-256 `cc4e5d2ea8dbd84bb1a4e68ca2097213ba24fb1db4b80f68aef80638c5b4319c`) and the papers linked below. The proof works for knots. I give the direct grading calculation and an independent verification from periodicity of the filling complex. The latter also gives exact eventual linearity of two Khovanov spans.

## Statement and scope

Let \(K\subset S^3\) be a knot, let \(c\) be a disjoint unknot, and let the minimum of \(|D\cap K|\) over transverse embedded disks bounded by \(c\) equal two. Let \(K_n\) be obtained by \(-1/n\) surgery on \(c\), with \(K_0=K\). Write \(w_h,w_q\) for the maximum minus minimum homological and quantum degrees in reduced Khovanov homology over \(\mathbb F_2\). Then
\[
 c(K_n)=2|n|+O_{K,c}(1).
\]
In fact there are constants \(e_\pm,f_\pm\), depending on the fixed family, such that for all sufficiently large \(|n|\) of the indicated sign,
\[
 w_h(K_n)=2|n|+e_\pm,\qquad w_q(K_n)=4|n|+f_\pm .
\]
This yields the wrapping-two case of the [Baker–Motegi Stable Crossing Number Conjecture, Definition 1.2 and following](https://arxiv.org/pdf/2404.05308#page=3). Their Theorem 3.2 and Corollary 3.3 handle coherent winding, and [§5, Theorem 5.1](https://journals.sns.it/index.php/annaliscienze/article/download/6678/2106/3651#page=17) gives a polynomial hypothesis in the zero-winding case. The arguments here impose no such hypothesis. They do not imply the enhanced conjecture \(c(K_{n+1})=c(K_n)+2\) for large \(n\), nor the stable braid index conjecture. I found no prior unconditional resolution explicitly stated in searches for these conjectures, twist families and Khovanov homology. This is not a priority determination.

## Coordinates and hypotheses

Take a minimizing disk \(D\), and straighten the two transverse segments inside the ball \(B=D\times[-1,1]\). The equator \(\partial D\times\{0\}=c\) lies on its boundary. In product coordinates arrange the points of \(D\cap K\) side by side. Draw the untwisted filling as two vertical strands and the equator as the standard separating curve between the top and bottom pairs. This specifies the full parametrization using the product, since a partition of the four ends alone would not specify a slope. The complementary ball carries a pointed Conway tangle \(T\) with two open strands and no closed component. The vertical filling has slope \(\infty\), the equator slope \(0\). Twisting by \(n\) full turns inserts \(2n\) half twists about the lower pair, with overall sign depending on the reflection used in gluing. Thus the **mirrored source arc** has slope \(1/(2m)\), \(m=\epsilon n\) for a fixed sign \(\epsilon\), with \(m=0\) denoting \(\infty\). Compare [KLMWZ, §5, Figure 9 and p.16](https://arxiv.org/pdf/2109.14049#page=14) and [KWZ, Lemma 3.2](https://arxiv.org/pdf/2602.23442#page=14). The product model and the ungraded tangle are independent of whether the two strands are coherently oriented. The oriented normalizations change the complexes only by overall bigrading shifts. Full twists preserve the endpoint orientations and we may fix the orientation on \(T\) once and for all. An untwisted diagram adapted to the ball gives \(c(K_n)\le 2|n|+C\).

A horizontal splitting disk in the exterior ball has boundary isotopic to the equator in the four-punctured sphere. Extend this boundary isotopy in a collar, keeping the disk disjoint from the strands. Its new boundary is \(c\), so it is a disk in \(S^3\setminus K\) contradicting the minimum two. We need only exclusion of **horizontal** splitting. Other split exterior tangles, for instance some rational tangles, are allowed.

Use [KWZ, Theorems 2.38 and 2.40](https://arxiv.org/pdf/2602.23442#page=12) to identify the reduced homology up to overall shift as
\[
 H\operatorname{Mor}(A_m,X)
 =\bigoplus_{\gamma\subset\widetilde{\rm Kh}(T)}
 H\operatorname{Mor}(A_m,C_\gamma).
\]
Here \(X\) represents the compact reduced multicurve, \(A_m\) represents the source arc, and \(C_\gamma\) includes its actual relative grading. There is no extra two-dimensional factor in this arc pairing. The summands are bigraded, so an extremal term in the Euler polynomial of **one summand** forces a class even when the Euler polynomial of the whole knot cancels there.

By [KWZ, Definition 3.12 and Theorem 3.19](https://arxiv.org/pdf/2602.23442#page=17) the components have rational or special type, with one-dimensional local systems. If every component is horizontal, at least one is rational by [KWZ, Lemma 6.4, p.35](https://arxiv.org/pdf/2602.23442#page=35). That result is labelled Lemma in the displayed statement, though later called a theorem in the paper. At least one is special as well. Otherwise every component consists solely of black generators by Definition 3.12, and [KLMWZ, Theorem 3.1(4b)](https://arxiv.org/pdf/2109.14049#page=9) would give horizontal splitting. Condition (4b) is useful here because it covers hypothetical rational components of length greater than one without assuming a length bound of one.

## Direct Euler calculation

Use the integer Laurent sum of Euler monomials \((-1)^h z^j\) of the generators at each color, in black, white order, and set \(u=z+z^{-1}\). Normalize the white generator of the source arc to \((h,j)=(0,-4m)\). Reading the actual arrows in [KLMWZ, p.16](https://arxiv.org/pdf/2109.14049#page=16), the black generators for \(m>0\) have successive quantum degrees \(1-4m,3-4m,\ldots,-1\) and successive homological degrees \(1,\ldots,2m\). For \(m<0\) the quantum degrees are \(1,3,\ldots,-4m-1\), and the homological degrees are \(2m,\ldots,-1\). Thus including \(m=0\),
\[
 E(A_m)=\binom{(1-z^{-4m})/u}{z^{-4m}}.
\]
Equivalently this is \(z^{-6m}R^{2m}(0,1)^t\) with \(R\) from the reviewed note. The degree choices above are one common normalization, also valid for coherent strands up to an overall shift.

For a fixed component let \(E(C_\gamma)=(x,y)^t\) and let \(\chi_{\gamma,m}\) be the graded Euler polynomial of its arc pairing. The diagonal algebra corners have Hilbert series \((1+z^{-2})/(1-z^{-2})\) and off-diagonal corners \(z^{-1}/(1-z^{-2})\), from [KWZ, Definitions 2.6–2.11](https://arxiv.org/pdf/2602.23442#page=6). The morphism degree subtracts source degrees. Consequently
\[
 \begin{aligned}
 z(1-z^{-2})\chi_{\gamma,m}
 &=E(A_m)(z^{-1})^t
 \begin{pmatrix}u&1\\1&u\end{pmatrix}\binom{x}{y},\\
 z u(1-z^{-2})\chi_{\gamma,m}
 &=(u x+y)+(u^2-1)y\, z^{4m}.
 \end{aligned} \tag{1}
\]
The Euler calculation before clearing the series is legitimate degree by degree. Homological support is bounded, graded pieces are finite, and the homology is a summand of the finite-dimensional link homology. The factor on the left is \(z^2-z^{-2}\) of width four. No specialization at its zeros is used for division.

For a component of slope \(p/q\ne 0\), \(y(\mathrm i)\ne0\). One verification uses [curves-review.md, Euler vectors and twists](curves-review.md). Both normalized horizontal columns at \(z=\mathrm i\) are nonzero multiples of \((1,0)^t\). Their common length factor there is \(2\ell\), and each half twist acts on \((q,\mathrm i p)^t\) by the corresponding slope transformation up to a nonzero scalar. Thus \(E(C_\gamma)(\mathrm i)\) is a nonzero multiple of \((q,\mathrm i p)^t\). Alternatively, pair with the horizontal arc. Its Euler polynomial times \(z(1-z^{-2})\) is \(ux+y\). Its rank is \(\ell|p|\) by [KLMWZ, Lemma 2.10](https://arxiv.org/pdf/2109.14049#page=8), and all classes have the same \(j/2-h\) by [Thin links, Definition/Lemma 6.7](https://arxiv.org/pdf/2105.06308#page=32) applied after replacing the arc by its compact cone. The cone gives two copies of the same diagonal because multiplication by the central \(G\) is nullhomotopic on the target by [KWZ, Lemma 7.7](https://arxiv.org/pdf/2602.23442#page=36), and the two cone shifts differ by \((h,j)=(1,2)\). Hence the Euler value at \(\mathrm i\) has modulus \(\ell|p|>0\) before multiplying by the nonzero factor \(2\mathrm i\).

Since \(u(\mathrm i)=0\), both coefficients on the right of (1) are nonzero polynomials. For either sign, their translates are eventually disjoint, with combined width \(4|m|+O_\gamma(1)\). Subtracting the fixed width four gives the asserted lower bound on the quantum span.

For horizontal components put \(F_\ell=(1-z^2)\sum_{a=0}^{\ell-1}(-z^2)^a\). Up to a fixed signed monomial the two columns are
\[
 E(r_\ell(0))=F_\ell(1,0)^t,\qquad
 E(s_\ell(0))=F_\ell(1,-u)^t\quad(\ell\ {\rm even}).
\]
Indeed each black row progresses by \(-z^2\), and the bottom row differs by \(-z^2\). The four whites in the special case sum to \(-z^{-1}(1-z^2)(1-z^{2\ell})=-uF_\ell\), after normalizing the first top black generator. Equation (1) now gives a fixed nonzero Laurent polynomial for a rational summand and \(z^{4m}\) times a fixed nonzero Laurent polynomial for a special summand. Equivalently the two columns have \(R\)-eigenvalues \(-z^3\) and \(z\), giving the same relative shift under the \(2m\) twists after accounting for source dualization. This agrees with [KLMWZ, proof of Lemma 5.4](https://arxiv.org/pdf/2109.14049#page=16). Taking one class from each proves the lower bound on \(w_q\) in this case too.

For completeness \(w_q(K)\le 2c(K)\). In a connected diagram of \(d\) crossings let \(s_0,s_1\) denote all-zero and all-one circle counts. A spanning tree of the connected all-zero state graph merges its \(s_0\) circles to one with \(s_0-1\) switches. Each remaining switch adds at most one, so \(s_0+s_1\le d+2\). At cube height \(i\) the circle count is at most \(\min(s_0+i,s_1+d-i)\). Reduction removes one free circle label, so all quantum degrees lie up to common shift between \(1-s_0\) and \(d+s_1-1\). This proves the inequality and completes the crossing estimate.

## Independent verification via the homological grading

This proof of the nonhorizontal case requires neither the Euler specialization nor thinness. It also explains the assertion about exact eventual spans. It suffices to consider \(m>0\). Reflection gives the negative family of the original pair as the positive family of the mirror pair, and preserves crossing number and both spans by dualizing the cube of resolutions.

Let \(N=2m\). In the source arc of [KLMWZ, p.16](https://arxiv.org/pdf/2109.14049#page=16) the vertices lie in homological degrees \(i=0,\ldots,N\). Degree zero is white of quantum degree \(-2N\). Degrees \(i=1,\ldots,N\) are black of quantum degree \(-2N+2i-1\). The initial arrow is \(S\), and on the black run the arrows alternate \(D,S^2,D,S^2,\ldots,D\). These are ordinary cochain degrees because each arrow raises homological degree by one and algebra labels have homological degree zero. Fix \(X\) supported in homological degrees \([a,b]\) and set \(C_N=\operatorname{Mor}(A_m,X)\). Then
\[
 C_N^h=\bigoplus_{i=0}^{N}\operatorname{Hom}(A_m^i,X^{i+h}),
 \qquad a-N\le h\le b .
\]
To compute \(H^h\) only the three consecutive terms with degrees \(h-1,h,h+1\) and the two differentials between them enter. For
\[
 b-N+1\le h\le a-2 \tag{2}
\]
every source index needed in these terms lies between \(1\) and \(N\). Thus whenever \(h,h+2\) satisfy (2), replacing \((h,i)\) by \((h+2,i-2)\) preserves the target index, the colors, and both differentials, while increasing the morphism quantum grading by four. This identifies the groups in degrees \(h\) and \(h+2\) up to that quantum translation. More precisely, the quantum-graded vector space \(H^h\) in (2) is a fixed vector space depending only on the parity of \(h\), shifted by \(2N+2h\). Indeed for target index \(k=i+h+\delta\), \(\delta=-1,0,1\), the negative source quantum degree is \(2N+2h+2\delta-2k+1\), and all arrow parities depend only on \(k,\delta\) and the parity of \(h\).

The remaining indices belong to two intervals of fixed length. For \(h\in[a-N,b-N]\), translating to \(h+N\) and \(i-N\) identifies the three terms and both maps independently of large even \(N\), including quantum degrees. For \(h\in[a-1,b]\) the indices \(i\) stay bounded and the same data are fixed up to common quantum translation \(2N\). All the resulting homology groups are finite-dimensional, as each is realized in the homology of some finite knot, regardless of the unbounded negative quantum degrees in the algebra itself.

If there is a nonhorizontal component, [KLMWZ, Lemma 2.10](https://arxiv.org/pdf/2109.14049#page=8) gives rank \(\ell|q-Np|\) for its pairing for all sufficiently large \(N\). This is unbounded. Hence one parity in (2) has nonzero homology, and that parity contributes throughout the entire interval. Its outermost contributions already imply \(w_h\ge N-O_T(1)\) and \(w_q\ge 2N-O_T(1)\). The inequality \(w_h\le c\) follows immediately from the cube of resolutions. In the all-horizontal case, the two nonzero blocks separated in quantum degree by \(2N\) up to fixed shifts follow from the proof of KLMWZ Lemma 5.4 for the opposite orientations, or from (1) in either orientation. The KLMWZ argument applies to their horizontal connectivity. In the present all-horizontal case this connectivity also follows from [KWZ, Theorem 3.22 and Lemma 6.4](https://arxiv.org/pdf/2602.23442#page=19).

Finally, if an interior parity is present, its first index equals \(-N\) plus a fixed integer and its last is fixed, since \(N\) is even. The same description of the two extremes holds after including all nonzero endpoint groups. Their quantum extremes are respectively fixed and \(2N\) plus a fixed integer, by the translations just proved. If both interior parities vanish, the lower bound on quantum span forces both endpoint intervals to contribute, giving the identical conclusion for the two spans. This proves the exact eventual formulas on each side of the family.

## A bound in terms of a chosen exterior diagram

If an exterior diagram in the specified parametrization has \(d\) crossings, then for **every** integer \(n\),
\[
 2|n|-d-6\ \le\ w_h(K_n)\ \le\ c(K_n)\ \le\ 2|n|+d.
\]
For the lower bound use the unsimplified delooped cube followed by the single \(G\)-cone as \(X\), homotopy equivalent to the multicurve complex, so \(w=b-a\le d+1\). The endpoint descriptions in the previous proof already hold for \(N\ge w+2\). In the lower interval every relevant source index is at least \(N-w-1\ge 1\). In the upper interval each relevant source index is at most \(w+2\le N\). Thus both comparisons with every larger even \(N\) are valid. If an interior parity group survives, its first and last indices lie at most one step from the extremes of (2) once \(N>w+5\), yielding
\[
 w_h\ge(a-3)-(b-N+2)=N-w-5 .
\]
If both parity groups vanish, both stabilized endpoint blocks must be nonzero by the asymptotic span already proved. Their separation gives \(w_h\ge(a-1)-(b-N)=N-w-1\). For \(N\le w+5\) the weaker bound \(N-w-5\) follows from nonnegativity. This gives the displayed estimate, also for the reflected tangle. The upper bound uses the specified exterior diagram with the two-strand braid drawn in its complementary disk.

The contribution to the broader [Jones detection target](target.md) is confined to twisting about a specified disk. Neither the choice of such a family nor the constants in this proof are uniform over all knots. In particular these estimates cannot by themselves show global detection or finiteness of prime exceptions.
