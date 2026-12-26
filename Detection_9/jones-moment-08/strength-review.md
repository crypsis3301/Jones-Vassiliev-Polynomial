# Verifying the prime satellites at \(W^k\)

I reviewed [the target](target.md), [the pattern](fresh-wrap.md) and [the topology argument](top-review.md) at the stated baseline 9886e08473f894aaa4a4941c458e15037a510631, then read the corresponding part of [the draft](companions.tex). I took the two annular computations as inputs. My review concerns the topology and its counting consequences. The target asks whether any nontrivial oriented knot \(K\subset S^3\) has \(V_K=1\) and whether there are finitely many prime exceptions. All knots constructed below have a factor \(W\) of positive span. Those global questions remain open in this argument.

**Verdict.** The extension to \(k=1\) at \(W^k\) works. In fact, for \(P\) and nontrivial oriented \(C\), the oriented knot \(P_m(C)\) determines the pair \((m,C)\). Even its unoriented type determines \(m\) if ambient orientation is retained. Long twists with \(C=U\) give prime knots distinct from all the nontrivial-companion outputs. The two sets of lower bounds can therefore be added. I explain why below.

## The constant pattern exterior

Write \(M=E(P(U)\cup a)\) with unknotted axis \(a\), and denote the boundary tori by \(T_P,T_a\). Use preferred meridians and longitudes of the two components in this original link. With \(w=\operatorname{lk}(P(U),a)=\pm1\) one has
\[
 [\lambda_P]=w[\mu_a],\qquad [\lambda_a]=w[\mu_P]
 \quad\text{in }H_1(M).
\]
Both boundary inclusions induce isomorphisms on first homology, so both tori are incompressible. The exterior is irreducible because the link is nonsplit. It cannot be a product. Filling the pattern meridian in a product would make the filling core a core of the resulting solid torus, contradicting wrapping three.

Absorb all disk twists in the gluing at \(T_a\), keeping \(M\) fixed. Use the sign of \(m\) for which \(\mu_C,\lambda_C\) correspond to \(\lambda_a,\mu_a-m\lambda_a\) respectively. The other convention replaces \(m\) by \(-m\) throughout. The normalized Seifert class \(\phi\) of the oriented satellite satisfies
\[
 \phi(\mu_P)=1,\qquad \phi(\mu_a)=mw,\qquad
 \phi|_{E(C)}=w\phi_C .
\]
In particular its meridian and preferred longitude slopes in the fixed \(T_P\) are
\[
                 \mu_P,\qquad \lambda_P-mw^2\mu_P .                 \tag{1}
\]
These slope identities also hold for \(C=U\), when the gluing is filling on \(\mu_a-m\lambda_a\).

For a temporary hyperbolic companion \(F\), the companion torus is a JSJ torus. Both sides are incompressible there, neither side is a product, and the hyperbolic side prevents a Seifert merger. Thus the tree is that of \(M\) with the new leaf \(E(F)\). The [JSJ criterion of Aschenbrenner–Friedl–Wilton](https://friedl.app.uni-regensburg.de/papers/3-manifold-groups-v3.pdf#page=11) and [Budney, Propositions 4.14–4.17 and Theorem 4.18](https://arxiv.org/pdf/math/0506523#page=19) give the following description.

* Each vertex on the path from the root to the parent of \(F\) has a child. Its possibilities are a hyperbolic piece, a cable space or a keychain piece.
* In the splice link \(L_0,L_1,\ldots,L_j\) the input components form an unlink. The input meridian is identified with \(\lambda_i\), of class \(\operatorname{lk}(L_0,L_i)\mu_0\) in the link exterior. Thus the product of signed winding factors along the path is \(w\), with consistent orientation choices. Each factor has absolute value one. A nondegenerate cable has winding at least two in absolute value, so no cable occurs along this path.
* The root is hyperbolic. A keychain root would express \(P_m(F)\) as a connected sum of at least two nontrivial knots by [Budney, Corollary 4.19](https://arxiv.org/pdf/math/0506523#page=21). This contradicts primeness. Here one uses the no-local-knot argument for \(P\), its invariance under disk twists, and wrapping three. The sphere argument in the construction survives the exterior-disk case because the larger ball still contains the original local summand and winding excludes the whole pattern lying in it.
* For any fixed \(m\) replace \(E(F)\) with \(E(C)\) by identifying their oriented meridians and preferred longitudes. This is exactly the intended satellite since the boundary data on the \(M\) side are unchanged. When \(C\ne U\), the root piece \(X\subset M\) survives in every such output. In fact all splice operations along the path have nontrivial outputs by Budney's Proposition 4.16. Hyperbolic vertices persist by Proposition 4.17. A terminal keychain with a composite input merges its composing space with the input's composing space. Its output is composite, and its parent is hyperbolic since consecutive keychain vertices are excluded. No other merger occurs.

In particular, \(X\) is one fixed hyperbolic manifold with distinguished boundary \(T_P\), in the same coordinates for all \(m\) and \(C\ne U\). Trees alone need not record the coordinates on the other boundary tori as \(m\) varies.

## Why the twist can be read from the output

An ambient-orientation-preserving isotopy of two outputs identifies their exteriors. By JSJ uniqueness the map may be adjusted to take their root pieces to one another. This gives an orientation-preserving self-homeomorphism \(h\) of \(X\) preserving \(T_P\) and its meridian slope.

The induced action on \(H_1(X)\) has finite order because a finite-volume hyperbolic manifold has finite outer automorphism group of its fundamental group, as in [Aschenbrenner–Friedl–Wilton, p. 24, item (1)](https://friedl.app.uni-regensburg.de/papers/3-manifold-groups-v3.pdf#page=24). The map \(H_1(T_P)\to H_1(X)\) is injective since its composite to \(H_1(M)\) is an isomorphism. Hence \(h_*\) on \(H_1(T_P)\) has finite order as well. In the basis of (1) at \(m=0\) it has the form
\[
                   \begin{pmatrix}\epsilon&b\\0&\epsilon\end{pmatrix},
           \qquad \epsilon=\pm1 .
\]
Indeed the boundary orientation is preserved and the meridian slope is fixed. Finite order forces \(b=0\). Now (1) gives \(m=m'\) since preferred longitudes must correspond. This works for unoriented knots. A mirror comparison would allow determinant \(-1\) on the boundary and is excluded.

## Recovering the oriented companion

Fix the now known \(m\). At a hyperbolic path vertex, the multiset of entire child exteriors, with each child's ambient orientation and the restriction of its parent's oriented Seifert class, is intrinsic. At this fixed \(m\), all off-path child exteriors and the restricted classes on them are fixed under substitution. The class on a child is the signed linking factor times the child's own Seifert class, as calculated above. This includes zero factors on other children. Cancel the fixed multiset, counting repetitions. The remaining marked child has known multiplier \(+1\) or \(-1\). Its oriented knot is determined. Indeed [Gordon–Luecke, as recalled by Lackenby on p. 2](https://people.maths.ox.ac.uk/lackenby/charslope300617.pdf#page=2), identifies the meridian slope under a homeomorphism of nontrivial knot exteriors. The generator of cohomology selects the positive meridian. Extending over the meridional filling then preserves ambient and knot orientations.

At a keychain, use the oriented prime factorization of the parent. Subtract the prime multisets of the fixed summands and undo the known orientation sign on the remaining knot. This works also if that knot is composite, without treating its original gluing torus as canonical. Continuing to the end recovers \(C\). No uniqueness of a particular edge in a multiset is needed.

For comparison, the genus-only argument of [the earlier review](top-review.md) also works. As \(m\) varies, whole off-path subtrees are fixed as oriented manifolds inside \(M\), hence give the same knots up to reversal. At every nonterminal keychain the variable child has hyperbolic root and is prime, and so are the other children by the exclusion of adjacent keychains. Unoriented prime multiplicities suffice there. At the last keychain, subtract the fixed genera. One should not infer an oriented companion by cancelling unoriented multisets.

There is also an extension to any fixed \(Q\) of absolute winding one and wrapping greater than one. Remove a local knot by replacing its arc with a trivial arc. For the new pattern \(R\) we have \(Q_m(C)=J\#R_m(C)\) for a fixed oriented nontrivial \(J\). The replacement preserves winding. Wrapping cannot decrease since the local knot can be retied in a tiny ball along \(R\) disjoint from a minimal disk. The process stops because the genus on a temporary \(F\) drops by \(g(J)\) each time. All fixed summands can be cancelled in oriented prime factorization before applying the hyperbolic-root proof to the final locally unknotted pattern. Thus the oriented pair \((m,C)\) is recovered for nontrivial \(C\) here too.

## Inserting the unknot

Let \(r\) be the number of JSJ pieces of \(M\). If \(C\ne U\), the satellite exterior has at least \(r+1\) pieces. The sole possible merger loses one piece only when \(C\) is composite, and a composite knot has at least three pieces.

If the path ends at a keychain, its splice has at least one nontrivial fixed summand in addition to \(F\). For each \(m\) putting \(U\) in place of \(F\) simply deletes that summand position. The splice with a trivial long knot uses the identity in that slot, directly by [Budney, Definition 4.8](https://arxiv.org/pdf/math/0506523#page=17). The remaining sum is nontrivial, even if only one summand survives. Its parent exists and is hyperbolic, so all higher vertices persist and the root is hyperbolic. There are at most \(r\) pieces. A single surviving summand removes that keychain vertex.

If the last piece is hyperbolic, fill just its \(T_a\) boundary along the pairwise distinct slopes \(\mu_a-m\lambda_a\). [Lackenby, Theorem 2.1](https://people.maths.ox.ac.uk/lackenby/charslope300617.pdf#page=3) implies the resulting piece remains hyperbolic for all sufficiently large \(|m|\). All other boundary tori remain incompressible. No adjacent Seifert pair has changed its gluing, and the new piece cannot merge with any neighbor. The JSJ criterion therefore gives exactly \(r\) pieces, with hyperbolic root, including when the filled piece itself is the root. This proves primeness and disjointness from every nontrivial-companion output for long fillings.

One can also distinguish the two signs of a long twist. When the root is unchanged, use (1) directly as above. If the filled piece is the root, Lackenby's same theorem gives the filling core as its unique shortest primitive geodesic for all sufficiently large \(|m|\). An identification of two such root pieces induces an isometry by [Mostow–Prasad rigidity](https://friedl.app.uni-regensburg.de/papers/3-manifold-groups-v3.pdf#page=11), hence identifies the cores. The isometry acts on the distinguished peripheral slopes as the original identification does. Indeed cusp subgroups have distinct conjugacy classes, and the ambiguity in identifying a fixed cusp group by conjugation acts trivially because it is abelian and [malnormal](https://friedl.app.uni-regensburg.de/papers/3-manifold-groups-v3.pdf#page=30). Drilling the cores gives a self-map of the original root that still carries the meridian to the meridian and the slopes in (1) to one another. The finite-order argument again forces equal twists. For a one-ray lower bound this last drilling argument is unnecessary.

## Exact genera and counts

The punctured axis disk has norm \(2\) by [Baker–Motegi, Lemma 2.2](https://arxiv.org/pdf/2404.05308#page=6), since the absolute winding is one and the wrapping is three. The ambient sphere satisfies the hypotheses of [Baker–Taylor, Theorem 5.3](https://arxiv.org/pdf/1608.02443#page=12). Thus \(g(P_{\pm n}(U))=n+b_\pm\) for all sufficiently large positive \(n\), using the mirror for the opposite ray. In particular the prime outputs at \(W\) occur at every sufficiently large integer genus \(G\) with crossing number at most \(6G+O(1)\).

For \(C\ne U\), the norm proof in [the earlier review](top-review.md) gives \(g(P_m(C))=g(C)+f(m)\), \(|f(m)-|m||\le30\), and \(|f(m+1)-f(m)|\le1\). Each integer \(s\ge31\) therefore occurs on both open rays, with \(|m|\le s+30\). Select one twist per ray and surplus. Fix an integer \(S\ge31\) large enough that both unknot rays also realize every first surplus \(s\ge S\) by long twists.

For a fixed \(k\ge1\) and any starting knot \(J\), including \(U\), the ordered surpluses \(s_i\ge S\) summing to \(G-g(J)\) and the two sign choices at each stage yield at least
\[
             2^k\binom{G-g(J)-kS+k-1}{k-1}
\]
distinct oriented prime knots of genus \(G\) with polynomial \(W^kV_J\), interpreting a negative surplus budget as zero. Recover the steps in reverse order by joint injectivity, using disjointness for \(U\) at the first step. The same argument separates different starting knots. With just one sign at the first unknot insertion the lower bound for \(U\) loses a factor of two and avoids drilling. The diagram estimate at each stage is \(c_i\le15c_{i-1}+6s_i+O(1)\). Hence \(c_k=O_k(G)\) whenever \(c(J)\le G\). For inputs \(J=U\) and all nontrivial units with \(c(J)\le G/2\), one has \(g(J)\le G/4\). Summation gives \(\gg_k G^{k-1}(1+B_{\lfloor G/2\rfloor})\) prime types at \(W^k\) for every sufficiently large \(G\), with \(B\) counting nontrivial oriented units through the indicated crossing bound. No conclusion here bounds the entire polynomial fiber from above.
