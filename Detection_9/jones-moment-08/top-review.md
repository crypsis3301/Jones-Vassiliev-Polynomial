# Topology and counting review

I checked [transfer.md](transfer.md) against [fresh-wrap.md](fresh-wrap.md), [the target](target.md) and [Trial 16 §1](../../Detection_6/jones-trial-16/satellite.md) at 9886e08473f894aaa4a4941c458e15037a510631. I used the proposed argument as a verifier. This review assumes the two skein computations for the explicit pattern and the algebraic reverse implication in the transfer note. I found no obstruction in the topology or counts. Below are details, including a stronger injectivity statement and the separate issue of an unknotted initial companion.

## Genus and twist range

Write \(M=E(Q(U)\cup a)\), where \(a\) is the axis. Write \(w=\operatorname{lk}(Q(U),a)=\pm1\). The link is nonsplit. Both boundary tori are incompressible, also clear from the injectivity of the inclusions on first homology since \(|w|=1\). For \(C\ne U\) glue \(E(C)\) to the axis torus. The result has an incompressible torus and in particular is a nontrivial knot exterior. The restriction of the oriented Seifert class to \(E(C)\) is \(w\phi_C\), with \(\phi_C\) equal to one on the positive meridian. The axis longitude maps to the companion meridian and the axis meridian maps to the preferred companion longitude plus or minus \(m\) meridians. Thus the restriction to \(M\) is \(u+mv\), where \(u\) is dual to the pattern meridian, and \(v\) is the dual of the axis meridian up to sign. We use duality to identify cohomology with relative surface classes.

Here is a direct check of additivity in this case. A minimal Seifert surface for the satellite can be made to meet the gluing torus only in essential circles, by incompressibility on both sides and removal of innermost circles. No cut component is a disk or sphere. Thus minus Euler characteristic bounds the sum of the two restricted norms from below. Conversely, minimize each restricted norm and make the boundary on each torus coherent. Cap inessential circles and join adjacent oppositely oriented parallels by annuli in a collar. Neither operation increases complexity or changes the relative class. Discard closed components, which vanish in relative homology for link exteriors in the sphere. On the gluing torus the resulting boundaries represent opposite primitive classes, so there is one circle on each side, and these glue. The outer knot torus also has primitive boundary. This realizes the sum as an upper bound. Hence
\[
g(Q_m(C))=g(C)+f_Q(m),\qquad 2f_Q(m)=x_M(u+mv).
\]
In particular the half norms are integers. The meridional class \(v\) is represented by the punctured axis disk. [Baker–Motegi, Lemma 2.2](https://arxiv.org/pdf/2404.05308#page=6) gives \(2=|w|+1\le x_M(v)\le 3-1=2\).

There is a uniform constant for the whole class of patterns. In Seifert's algorithm for the annular diagram with \(h\le60\) crossings, take the axis perpendicular to the plane through its missing point, completed at infinity. Of the \(s\) Seifert disks exactly the \(e\) bounded by essential circles meet the axis, once each, and bands miss the axis. Puncturing gives a connected representative of \(u\) with \(-\chi=h-s+e\le60\). Thus \(f_Q(0)\le30\). The triangle inequality gives
\[
\big|f_Q(m)-|m|\big|\le30,\qquad |f_Q(m+1)-f_Q(m)|\le1 .
\]
Each surplus has at most 122 possible integer twists. For every integer \(s\ge30\) choose the least \(m_Q(s)\ge0\) realizing it. This exists by the integral step bound and unbounded growth, and \(m_Q(s)\le s+30\). The eventual slope one on either ray follows too. The proof above requires \(C\ne U\).

## Variable twists and orientation

For fixed \(Q\) of absolute winding one and wrapping three, and all nontrivial oriented \(C\), the following two claims suffice.

1. The unoriented output \(Q_m(C)\), with ambient orientation retained, determines \(g(C)\) even as \(m\) varies.
2. For fixed \(m\), the oriented output determines \(C\) as an oriented knot.

In particular a single unoriented output permits at most \(2\cdot122\) oriented companions over all integer twists. For the deterministic choice \(m_Q(G-g(C))\), the oriented map is injective on \(0<g(C)\le G-30\). Neither conclusion depends on the companion being a power.

**Why the path is fixed.** Take a temporary hyperbolic companion \(F\), for instance the figure-eight. The exterior of \(Q_m(F)\) has the JSJ decomposition of \(M\) with a single hyperbolic leaf \(E(F)\) attached. The pattern piece cannot be \(T^2\times I\), as filling the pattern meridian would then make \(Q\) a core. The gluing torus is essential, and there is no Seifert merger with the hyperbolic leaf. See [Budney, Proposition 4.31](https://arxiv.org/pdf/math/0506523#page=27) for the equivalent splice description. As \(m\) varies the homeomorphisms from disk twists identify the pattern exteriors preserving their two distinguished boundary components and ambient orientations. The tree and the path from the root to the leaf are fixed, as are the homeomorphism types of the complete subtrees away from that path, regarded as oriented three-manifolds. Each such subtree is the exterior of its child knot. By Gordon–Luecke these child knots are fixed up to reversal. This does not require fixed peripheral markings of the vertex links as \(m\) varies.

For a given \(m\) take this actual splice description and substitute \(E(C)\) for \(E(F)\), matching the two oriented meridians and preferred longitudes. This changes only the input knot in the iterated splice, since the markings on \(M\) are held fixed at this \(m\). Each path vertex is hyperbolic, a cable, or a keychain by [Budney, Propositions 4.14 and 4.17, Theorem 4.18 and Corollary 4.19](https://arxiv.org/pdf/math/0506523#page=19). These alternatives are distinguished by hyperbolicity and, in the Seifert case, by one child versus at least two. Every path winding is \(\pm1\), since the winding factors multiply to \(w\). Indeed the meridian class of a child maps to its signed linking number with the distinguished component times the parent meridian, by the splice identifications. A genuine cable would have absolute winding greater than one, so only the hyperbolic and keychain cases are needed.

**Recovering the genus.** A hyperbolic vertex gives a prime parent for all nontrivial children and preserves the child subtrees by Budney's Proposition 4.17. A keychain gives connected sum. None of the substitutions produces an unknot. To descend the path, at a hyperbolic vertex recover the multiset of unoriented child knots from the JSJ tree and cancel the fixed multiset of other children. At a keychain other than the last vertex before \(F\), the variable child is prime, since in the temporary tree adjacent keychains are excluded and the variable child still has a hyperbolic root. All other children at this keychain are prime too. The same cancellation therefore works using the multiset of unoriented prime summands. At the last vertex, if it is a keychain, \(C\) can be composite and its torus can disappear. Subtracting the fixed summand genera still recovers \(g(C)\). This proves claim 1.

**Recovering the orientation for fixed \(m\).** At a hyperbolic vertex retain, on each ambient-oriented child exterior, the restriction of the oriented parent's Seifert cohomology class. The multiset of these marked exteriors is intrinsic by JSJ uniqueness. For child \(i\) the mark is \(\operatorname{lk}(L_0,L_i)\phi_i\) in the fixed splice conventions, since the child's meridian is identified with the longitude of \(L_i\) and the other input link components form an unlink. This mark on every other child is independent of the variable child. Cancel those marked exteriors. The remaining mark has known multiplier \(\pm1\). It recovers the oriented child, since an orientation-preserving homeomorphism of nontrivial knot exteriors preserves meridian slope by Gordon–Luecke, and the sign of the generator selects the positive meridian. See also [Lackenby's account, p. 2](https://people.maths.ox.ac.uk/lackenby/charslope300617.pdf#page=2). At a keychain, cancel fixed oriented summands by oriented prime factorization, with any fixed reversal of the variable input undone. This proves claim 2, including when the terminal keychain merges with a composite input.

**A second check for powers.** For \(C=K^{\#64}\), even the unoriented output determines \(K\) up to reversal as \(m\) varies. Only the terminal keychain needs more work than the genus recovery above. There are at most 30 fixed children there. Indeed at \(m=0\) the genus of \(Q(F)\) is at most \(g(F)+30\). Moving from \(F\) to the root cannot decrease genus since each path winding has absolute value one and the cut-surface lower bound applies. Every other child of the last keychain contributes at least one by genus additivity. Their number is independent of the twist. Choose either orientation of that keychain's output and round every oriented prime multiplicity divided by 64 down to the nearest integer. The result is the prime multiset of \(K\) or its reversal, since fewer than 64 extra prime factors entered the sum. Thus the ambiguity here is at most two, even without recording the cohomology markings.

## Counts in the specified test

Let \(d\) count the admissible oriented untwisted patterns. This is finite since cutting along the three-point seam gives finitely many plane tangle diagrams with bounded crossing count and fixed ordered ends. For the explicit \(P\), disk twists preserve wrapping and absence of local knots, and the sphere argument from Trial 16 gives prime outputs on every nontrivial companion. I also checked the local sphere reduction in the construction. In its exterior-disk surgery case the ball side away from the ambient torus boundary contains the old ball. It cannot contain the entire pattern by winding, and has at most two boundary punctures, hence exactly two. Its local arc contains the original knot summand. This explains why this surgery gives the required contradiction.

Assuming the Jones calculation and reverse implication, the bounds sharpen to
\[
 A_{(G-30)/64}\le F_G\le 122d\,A_{G/64}
\]
with empty negative cutoffs and infinite counts allowed. For the lower bound use \(P\) and the deterministic twist, then recover \(K\) from \(K^{\#64}\) by oriented prime decomposition. For the upper bound count presentations. For \(c(K)\le G/128\), \(64g(K)\le G/4\) and the lower-bound output costs at most \(60+960G/128+6(G+30)\le15G\) for \(G\ge160\). Thus the same lower construction with crossing cutoff \(15G\) yields at least \(B_{\lfloor G/128\rfloor}\) types. Positive-cost lattice simplices on any fixed finite set of oriented prime units give the stated exponent dichotomy, since products have diagrams of additive cost. No additivity of minimum crossing number is assumed.

Taking \(\lceil N/24\rceil\le G\le\lfloor N/18\rfloor\) works for every \(c(K)\le N/3000\) by the diagram bound \(60+960N/3000+6(N/18+30)<N\) eventually, with surplus at least \(N/24-32N/3000\). The lower bound follows by summing these distinct genus layers. The upper follows from \(2G\le c(R)\le N\), the 122 bound and [Lackenby, Theorems 1.1 and 1.2](https://arxiv.org/pdf/1106.3095#page=1), which give
\[
c(K)\le(152/64)c(K^{\#64})\le(152/64)10^{13}N .
\]
Consequently for all large \(N\),
\[
 (\lfloor N/18\rfloor-\lceil N/24\rceil+1)B_{\lfloor N/3000\rfloor}
 \le E_N\le122d\,\lfloor N/2\rfloor B_{\lfloor (152/64)10^{13}N\rfloor}.
\]
The upper estimates for \(F_G,E_N\) concern only the geometric test. The full polynomial fiber could be larger.

## Iteration and the unknot

Assume \(V_{P_m(C)}=W V_C\) for every twist and companion. For fixed nontrivial \(J\) and \(k\ge1\), write \(G-g(J)=s_1+\cdots+s_k\) in order with every \(s_i\ge30\). Apply \(P_{m_P(s_i)}\) in this order. At each step claim 1 determines the preceding genus and hence the surplus, and claim 2 recovers the preceding oriented knot. Thus these yield
\[
\binom{G-g(J)-30k+k-1}{k-1}
\]
distinct oriented prime types of exact genus \(G\) and Jones value \(W^k V_J\) when \(G\ge g(J)+30k\). The same recovery works across different nontrivial starting knots. From \(c_i\le15 c_{i-1}+6s_i+240\) the final crossing number is \(O_k(G)\) once \(G\ge c(J)\). One can therefore sum over unit inputs of cost at most \(G/2\), getting \(\gg_k G^{k-1} B_{\lfloor G/2\rfloor}\) prime types with value \(W^k\) for all sufficiently large \(G\).

For \(J=U\) use [Baker–Taylor, Theorem 5.3](https://arxiv.org/pdf/1608.02443#page=12) with the oriented twist convention of that theorem, or its mirror. It gives \(g(P_m(U))=m+b\) for all sufficiently large positive \(m\), by the norm computation above. This fills every sufficiently large first genus at linear cost. For \(k\ge2\) the first knot need only be nontrivial, and all higher stages are prime. Restrict the first surplus to be above this fixed threshold. The remaining composition count is still \(\gg_k G^{k-1}\).

Even \(P_m(U)\) is prime for all sufficiently large \(|m|\). The temporary tree for \(P_m(F)\) has a hyperbolic root by primeness and winding. If the vertex adjacent to \(F\) is a keychain, substituting \(U\) there leaves at least one nontrivial summand. Continuing up the path therefore gives a prime root. Otherwise the vertex adjacent to the axis boundary of \(M\) is hyperbolic. In the fixed manifold \(M\) the substitution of \(U\) fills that boundary along the distinct slopes \(\mu_a\pm m\lambda_a\). By [hyperbolic Dehn filling, Lackenby Theorem 2.1](https://people.maths.ox.ac.uk/lackenby/charslope300617.pdf#page=3), the filled piece remains hyperbolic for all sufficiently large \(|m|\). The remaining JSJ pieces are unchanged, all their gluing tori remain incompressible, and no new Seifert merger or product piece occurs. Hence this is still the JSJ decomposition with hyperbolic root (possibly a single piece), excluding a composite or trivial knot. This supplies the same conclusion for \(k=1\).

Taking the maximum of the two lower bounds from \(J=U\) and the nontrivial inputs gives \(\gg_k G^{k-1}(1+B_{\lfloor G/2\rfloor})\) prime types of genus \(G\), at cost \(O_k(G)\), with Jones value \(W^k\), for all large \(G\). This argument allows overlap of the two sets. These families have a fixed nonunit factor \(W\). Their existence alone settles neither detection nor finiteness of prime units.
