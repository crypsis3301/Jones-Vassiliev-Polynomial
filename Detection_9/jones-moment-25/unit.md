# Can one Jones unit force many?

## Initial exploration before archive comparison

The target is an arbitrary nontrivial knot in the oriented three-sphere with ordinary normalized Jones polynomial one. Prime decomposition gives at least one prime unit by multiplicativity and the value and derivative at one. The issue is to force other prime units. The initial route here is to rotate a symmetric tangle with six to ten boundary points in a connected sum of identical knots. If the move changes primeness, the full polynomial of the sum suffices. No information about a colored satellite is available.

Try a cyclic array of copies of the same companion, each traversed by several parallel strands. Encode each of the rotor arcs by a word in the companions it visits. After joining the arcs by an exterior pairing, freely cancelling adjacent inverse letters models isotoping a returning pair out of a companion. Seek a pairing yielding one uncancelled strand per companion whose reflection leaves an essential bundle. A successful construction would also require a proof of the isotopies in the first closure and primeness and distinctness in the second. This word test alone cannot give those conclusions.

## Repeated companion operations

The archive comparison below uses revision 9886e08473f894aaa4a4941c458e15037a510631 and the prototype through Paper VI. This is a candidate argument with self-review. It gives a finite certificate for a construction and a restriction on what such a construction could accomplish. It leaves the problem of obtaining a construction from one arbitrary unit open.

Fix a knot \(J\) and an unlink \(C_1,\ldots,C_b\) in its complement, where the unlink condition is in the three-sphere. Let \(D_i\) be disjoint spanning disks of the unlink meeting \(J\) in \(r_i\) points. Tie the strands through \(D_i\) along the zero-framed long knot \(X_i\), allowing either specified direction, with the orientation of ambient space unchanged. Write \(F(X_1,\ldots,X_b)\) for the output, \(F(X)\) for the diagonal output, and \(U\) for the unknot. In particular \(F(U)=J\). Put \(d=\#\{i:r_i\text{ odd}\}\). Call the system **local** if the circles admit simultaneous disjoint spanning disks each meeting \(J\) at most once. Then the output is a connected sum of \(J\) with the inputs in the odd slots, up to fixed traversal reversals. Call every other system nonlocal. There are no bounds on the genera, bridge numbers, or topological types of the knots in this definition.

**Theorem 1 (candidate).** For any such system there is an explicit computable \(B_F\), specified below. The following conditions are equivalent.

1. For one \(s>B_F\), with \(T\) a trefoil,
   \[
   V_{F(T^{\#s})}=V_T^{ds}.
   \]
2. For every \(X\), one has \(V_{F(X)}=V_X^d\).
3. The normalized diagonal expansion as a polynomial in the formal reduced colors is exactly \(z_2^d\).
4. That formal expansion becomes one on putting \(z_2=1\), with all higher colors left free.

Condition 2 also follows if \(V_J=1\) and the output value depends only on the input's ordinary Jones polynomial even just on determinant-one knots. A finite test on a single ordinary Jones fiber of determinant-one knots suffices for that part.

If these conditions hold and the system is nonlocal, **a nontrivial Jones unit exists independently of any supplied seed**. In fact twisting all the disks by the same sufficiently large positive integer gives nontrivial units. There are constants \(c>0,\ A>1\) such that the number \(U_N\) of oriented nontrivial prime Jones units through minimum crossing number \(N\) satisfies
\[
             \log U_N\ge cN A^{-\log^*N}
\]
for all sufficiently large \(N\), where the iterated natural logarithm stops at one. The conclusion holds even identifying mirrors and reversals. If some even slot remains in the nonsplit part containing \(J\), the conclusion improves to \(\log U_N\gg N\) at bounded genus and bridge number.

**Theorem 2 (candidate).** Fix any nontrivial \(K\), in particular any hypothetical nontrivial ordinary Jones unit. For every nonlocal system, one success
\[
                  V_{F(K^{\#s})}=1,\qquad s>B_F
\]
implies success at all nonnegative powers and \(U_N\gg_{F,K} N\). For a prime \(K\) distinct from its mirror even after reversal, \(U_N\gg_{F,K} N^2\). No second successful power or filling is assumed. Unless Theorem 1 already applies, this success for an ordinary unit forces two distinct allowed higher-color monomials to agree on \(K\). If one fixed nonlocal system carries **every nontrivial unit** to a unit and any nontrivial unit exists, the near-exponential estimate of Theorem 1 holds without its formal identity assumption.

## Expansion and the one-test bound

Work over \(\mathbb Q(x)\) with \(A_{\rm br}=-x^{-1}\) and \(t=x^4\). Use \(J_j\) for dimension \(j\) zero-framed reduced colors, \(J_1=1,\ J_2=V\). In the \(i\)-th bundle, the allowed dimensions are
\[
                    I_i=\{r_i+1,r_i-1,\ldots\}\cap\mathbb Z_{>0}.
\]
Use the ordinary Temperley–Lieb decomposition into simple channels on each bundle. A long knot on the bundle acts on a simple channel by its reduced value, identically on the multiplicity space. This follows by naturality for the inclusion and projection morphisms and the scalar action on a simple object. An unoriented reversal has identical zero-framed evaluation. Thus
\[
 V_{F(X_1,\ldots,X_b)}
 =\sum_{\mathbf j\in\prod I_i}a_{\mathbf j}(x)
                         \prod_i J_{j_i}(X_i).
 \tag{1}
\]
The coefficients include the fixed normalization, independent of the inputs since their zero framings preserve the writhe correction in the pattern. This is the [parallel operator calculation](../../Detection_1/JVP_disk.tex) on disjoint balls. Each projector is computable over \(\mathbb Q(x)\). Equivalently, one can interpolate (1) using for each input the first \(|I_i|\) nonnegative connected powers of a trefoil. The distinctness needed for the Vandermonde matrices follows below.

Set \(z_1=1\). Group (1) on the diagonal as
\[
 G(z)=\sum_{\alpha\in E} a_\alpha z_2^{d-e(\alpha)}
                             \prod_{j\ge3}z_j^{\alpha_j},
 \qquad e(\alpha)=\sum_{\substack{j\ge4\\j\ {\rm even}}}\alpha_j .
 \tag{2}
\]
Here \(E\) is the set of possible higher-color count vectors, including zero, with zero coefficients allowed. Every even dimension arises in an odd slot and every odd dimension in an even slot. This proves the exact exponent in (2). In particular condition 4 forces condition 3. Moreover one may use common input \(Y\) in all even slots and an unrelated common input \(X\) in all odd slots. Under condition 3 the answer is still \(V_X^d\).

Choose any common polynomial denominator for the \(a_\alpha\), including the coefficient 1, and let \(C\) be the length of a common exponent interval containing the resulting Laurent polynomials. Set
\[
       q=|E|+1,\qquad B_F=C+2(q-1)\binom{q-1}{2}(C+1).
\]
Here and below a width of zero is permitted. This bound can be read off from the fixed pattern without any unknown knot.

The [power Wronskian estimate of Trial 25](../../Detection_7/jones-trial-25/01/forward.md) applies to any relation \(\sum_i a_i f_i^s=0\) of at most \(q\) terms after grouping by equal rational functions with \(f_i(1)=1\). For \(s>B_F\) each grouped coefficient vanishes. To recall the argument, after discarding zero sums take a minimal constant dependence of \(k\ge2\) terms. The largest height \(D\) of any ratio of their distinct bases is at least one, with height the degree of a rational map. Divide by the term at one end of a maximizing pair. The resulting functions \(g_i\) include 1, have combined zero and pole set \(S\) of size at most \(2(k-1)(C+D)\), and one has height at least \(sD-C\). The Wronskians omitting one function are nonzero and proportional by minimality. At each point omit a function of minimum order. Differentiation in \(x\) loses at most \(\binom{k-1}{2}\) orders in total at a point of \(S\), with no loss elsewhere, including regular points at infinity. Summing orders bounds \(\sum_p-\min_i\operatorname{ord}_p g_i\) by \(\binom{k-1}{2}|S|\). The sum bounds every height since 1 occurs. Division by \(D\) gives \(s\le B_F\), a contradiction.

**Trefoil independence.** All \(J_j(T)\), \(j\ge2\), are multiplicatively independent. Indeed the [MMR diagonal as used in Trial 22](../../Detection_7/jones-trial-22/b.md) gives an even polynomial \(p_k(j)=[h^{2k}]\log J_j(T;e^h)\) of degree at most \(2k\) with leading coefficient
\[
 [j^{2k}]p_k(j)=-[u^{2k}]\log\Delta_T(e^u)
 =-[u^{2k}]\big(\log\cosh(3u/2)-\log\cosh(u/2)\big).
\]
The identity uses \(\Delta_T(e^u)=2\cosh u-1\). The coefficient is nonzero for every \(k\ge1\). Indeed the odd coefficients of \(\tan v\) are strictly positive by \(y'=1+y^2\), and \(\tanh v=-i\tan(iv)\) is the derivative of \(\log\cosh v\). Also \(p_k(1)=0\). Thus \(p_k(j)/(j^2-1)\) for \(1\le k\le m\) form a basis of polynomials of degree below \(m\) in \(j^2\). Evaluating on any \(m\) distinct dimensions above one gives an invertible matrix. Taking logarithms of a proposed relation proves the assertion.

For condition 1 subtract the target monomial from (2) before substituting the trefoil powers. Each remaining term has a distinct base by independence and multiplicativity. The Wronskian estimate forces every coefficient to vanish, proving condition 3. Conditions 3 to 2 to 1 are immediate. For Theorem 2 subtract 1 and use the same estimate with the bases evaluated on \(K\), grouping any equal ones. All grouped coefficients vanish, so every exponent works, including zero. When \(V_K=1\) the target base already occurs at \(\alpha=0\). Unless (2) is \(z_2^d\), at least two distinct higher-color count vectors give equal monomials on \(K\). This is a necessary relation only.

**A second finite test.** For the determinant-one pair \(L,R\) in [Trial 22](../../Detection_7/jones-trial-22/b.md), \(V_L=V_R=P\ne0\) and the ratios \(J_j(L)/J_j(R)\) for \(j\ge3\) are multiplicatively independent. I reran [the certificate](../../Detection_7/jones-trial-22/b_check.py) with Python in isolated mode. It reproduced the common Jones polynomial and the two Alexander polynomials \(1-8u^2-14u^3-7u^4-u^5,1\), \(u=t+t^{-1}-2\). The same diagonal proof works here starting at \(k=2\), dividing the log differences by \((j^2-1)(j^2-4)\). All leading coefficients are strictly positive because \(2\cosh h-2\) has positive coefficients in all positive even orders.

Put \(M=|E|-1\). Constancy of the ordinary output on the \(M+1\) inputs \(L^{\#i}\#R^{\#(M-i)}\) for \(0\le i\le M\) suffices. In (2) these evaluations are a Vandermonde system in \(i\) on the distinct ratio monomials, including the constant base at \(\alpha=0\). The factors multiplying the \(a_\alpha\) are nonzero because every color evaluates to one at \(t=1\). Thus the only possible term is \(a_0 z_2^d\), where \(a_0=V_J\) by taking the unknot. The parity observation eliminates the need to test any other ordinary fiber.

**One pair also suffices.** Use \(W=T(3,5)\), of determinant one. Its normalized Alexander polynomial is \(t^{-4}(1+t^5+t^{10})/(1+t+t^2)\). Indeed the reduced Burau matrix of the product of the two positive generators has characteristic polynomial \(z^2+tz+t^2\), so for its fifth power the closure formula gives this ratio up to the normalization monomial. Equivalently at \(t=e^h\) this is \(\sinh(15h/2)\sinh(h/2)/(\sinh(3h/2)\sinh(5h/2))\). The even coefficients of \(D(v)=\log(\sinh(v)/v)\) above order zero are all nonzero since \(D(2v)-D(v)=\log\cosh v\). The coefficient of order \(2k\) in \(\log\Delta_W(e^h)\) acquires the nonzero factor \((3^{2k}-1)(5^{2k}-1)/2^{2k}\) relative to \(D\). Thus the trefoil independence proof applies to \(W\), which can replace the trefoil in condition 1.

Let \(m_\alpha(H)\) denote the monomial of (2) on the colors of \(H\). Compute \(B'_F\) by the same formula as \(B_F\), using a common denominator and exponent interval for the coefficients
\[
                   a_\alpha(m_\alpha(L)-m_\alpha(R)).
\]
If all are zero take \(B'_F=0\). For any single \(s>B'_F\), the two determinant-one inputs \(W^{\#s}\#L\) and \(W^{\#s}\#R\) have the same ordinary polynomial. Equality of their output polynomials forces \(G=V_J z_2^d\). Indeed the difference is a sum with exactly these coefficients and distinct bases \(m_\alpha(W)\) raised to power \(s\). The Wronskian bound kills every coefficient, and the ratio independence above forces \(a_\alpha=0\) at every \(\alpha\ne0\). The converse holds immediately. In particular this pair decides whether the repeated satellite respects every equality of ordinary Jones polynomials, without assuming the value on the unknot.

## Why the construction itself supplies a seed

In (1) use \(n\) full positive twists, with individual framing curls, on every bundle in place of a zero-framed long knot. This substitutes \(\theta_j^n\) for every \(z_j\), with \(\theta_j=(-1)^{j-1}A_{\rm br}^{j^2-1}\) in the positive ribbon convention. It is the same substitution in every slot. The exponent correction for the zero framing of the output is a signed monomial. Thus condition 3 implies that the twisted knot has monomial Jones polynomial, hence one, by the value and derivative at one.

In fact let \(\ell_i=\operatorname{lk}(J,C_i)\). Each twist changes the framing by \(\ell_i^2\), by intersecting the twisting disk with the knot and a parallel copy. The disjoint disks give the sum with no mixed term. Consequently the answer is \(\theta_2^{n(d-\sum_i\ell_i^2)}\) up to reversing the common twist convention, as in the [single-axis calculation](../../Detection_6/jones-trial-16/satellite.md). It follows that \(\sum_i\ell_i^2=d\). Parity now implies \(|\ell_i|=1\) on the odd slots and zero on the even slots.

**Topological lemma.** For any nonlocal system, twisting on all the disks with integral counts of the same sign and with minimum absolute value tending to infinity gives nontrivial knots eventually. This assertion has no Jones hypothesis.

Here is a proof using the JSJ inputs of [Round 10](../jones-moment-10/jsj.md) and the [earlier filling review](../support/powers-review.md). The argument needs only incompressibility, so there is no need to recognize gluing maps across collapsed chains. Use common surgery coordinates \(\mu_i+n_i\lambda_i\), where \(\lambda_i\) is the preferred longitude.

* Discard split components away from \(J\). They form a split unlink there. Delete a circle bounding a disk with one puncture on \(J\) and none on the other circles. If two circles cobound an annulus off \(J\) and the other circles, the framing of the annulus is zero by the unlink assumption. A twist on the annulus changes the two counts by \(+1,-1\) in coherent surgery coordinates. Set one count to zero and add it to the other, then delete the zero-count circle. All deletions keep the original sublink. The common sign ensures that no surviving count approaches zero.
* If the process empties the list, the original system is local. In reverse, adding a split unlink is harmless. A restored one-puncture disk gives a meridian of \(J\) by the annulus obtained on deleting the puncture. It can be placed very near a point of \(J\) away from the finitely many existing disk punctures. A restored annulus supplies a zero-framed parallel of a remaining circle, which can be placed on a parallel copy of its current spanning disk. These isotopies are in the complement of the remaining link. Thus the disks can be chosen jointly.

For a nonempty reduced list the exterior is irreducible with incompressible boundary, as the link is nonsplit. A Hopf link would have given a deletion. Its JSJ pieces are hyperbolic or orientable planar-base Seifert pieces with number of boundary components plus genuine cone points at least three. Here we use the Seifert link classification and external markings in Budney, Propositions 2.4, 3.3, 3.7 and 3.8, as detailed in [the Round 10 proof](../jones-moment-10/jsj.md). In particular a Seifert fiber on an actual \(C_i\) boundary equal to \(\lambda_i\) occurs only at a key of a keychain. That piece has no other actual link boundary. Another crossing key would give the annulus deletion and a central \(J\) would give the disk deletion. A central \(C_j\) is impossible since \([\lambda_i]=\ell_i[\mu_J]\) cannot equal \(\pm[\mu_j]\) in link homology. If \(J\) were another key, the vertical annulus would make it a zero-framed parallel of \(C_i\) away from every other component, giving an unlink. This last check includes \(\ell_i=0\).

On a hyperbolic piece the long fillings retain a hyperbolic interior by hyperbolic Dehn filling. At least one boundary remains on every piece, either toward \(J\) or at \(J\). A nonlongitudinal Seifert fiber \(p_i\mu_i+q_i\lambda_i\) gives a new cone order \(|q_i-p_i n_i|\to\infty\). Boundary incompressibility persists by the planar-base description. A keychain with a single longitudinal key filled caps one hole of its base and retains at least two boundaries, possibly giving a torus product. Its remaining boundaries are all internal and incompressible. Gluing these boundary-incompressible pieces still leaves the \(J\) boundary incompressible by the amalgamated product theorem. It cannot be the boundary of an unknot exterior. This proves the lemma.

## Recovering a repeated input from a prime factor

This argument extends the [one-slot inverse bound](../../Detection_6/jones-trial-16/satellite.md) using the rooted tree description reviewed in [Round 8](../jones-moment-08/top-review.md). We use Budney's splice and knot classification, Propositions 4.14 and 4.17, Theorem 4.18 and Corollary 4.19, with their peripheral markings as there. The point requiring care is a composing vertex with both direct and indirect appearances of the same, possibly composite, input.

First discard the split sublink away from \(J\) without changing any output. For a nonlocal system the remaining nonsplit link is neither empty of axes nor Hopf. Its exterior has incompressible boundary. Insert the same temporary hyperbolic knot in every remaining slot, for instance a figure-eight. Each inserted exterior occurs as a distinguished hyperbolic leaf in the JSJ tree of the resulting knot. Indeed append these pieces to a minimal decomposition of the link exterior. Both sides are boundary-incompressible, no product piece occurs, and each new torus has a hyperbolic piece on one side. The torus separates the inserted knot exterior on the side away from the output knot. The meridian and preferred longitude agree with the ordinary zero-framed splice identifications because the axes are an unlink. In particular the longitude at a cut is still the one given by the embedding before the other insertions, since linking changes under an insertion factor through the two windings times the framing change, which is zero.

Replacing a distinguished leaf by any nontrivial \(X_i\) therefore evaluates the fixed splice tree at that input. A hyperbolic or cabling parent stays prime with its children recovered as a multiset up to reversal. A composing parent takes connected sum, flattening any composing child. All outputs at vertices remain nontrivial. These are precisely the rooted tree rules cited above. We ignore orientation when bounding the number of possible input multisets.

There is a top-level prime branch containing a variable leaf strictly below its own root. If the root is noncomposing, take the whole tree. At a composing root the branches are the children. If all the variable leaves were direct children, the fiber at the root would be a meridian of \(J\) and a meridian on each variable knot side, thus a longitude on each \(C_i\) side before splicing. Disjoint arcs in the planar base from those boundaries to the \(J\) boundary give disjoint annuli. Capping at meridians of \(J\) gives simultaneous once-punctured disks, contrary to nonlocality. This also shows that a retained even slot is always strictly below the root of some prime branch since it cannot itself be a meridian.

Fix a prime branch \(Q\) with such a leaf. Set every variable in it equal to the same nontrivial \(X\). One may also first freeze any subset of leaves at fixed nontrivial knots, provided one variable remains in \(Q\). For each fixed output type of \(Q(X)\), the number of possible **multisets of prime factors of \(X\) up to reversal, retaining ambient orientation** is bounded by a constant depending only on the fixed tree. We use multisets because merging copies of \(X\) and its reversal can lose individual orientation information. Identifying mirrors of the output costs at most another factor two.

To prove the bound, define \(w(H)\) to be the number of noncomposing vertices of the companionship tree of a nontrivial knot \(H\). This is positive, additive on connected sums, and equals one plus the sum of child weights at a hyperbolic or cabling parent. Flattening composing vertices does not change it. At the root of every subtree containing variables the weight is \(a+bw(X)\), with \(a\ge0\) fixed and \(b>0\) the number of variable occurrences. Thus the output determines \(w(X)\).

At a noncomposing vertex choose a child leading to a fixed variable leaf, with at most the original bounded number of children as possibilities. At a composing vertex cancel the fixed summands as multisets of unoriented prime types. A variable child which is not a direct \(X\) is prime and has weight at least \(1+w(X)\), since composing vertices were never adjacent in the initial tree. Each prime summand of a direct \(X\) has weight at most \(w(X)\). Hence if there are \(h>0\) direct copies, divide the multiplicities in the latter weight range by \(h\) to recover the desired multiset. If there are none, the variable children are a bounded list of primes, and we continue through one of them. A variable leaf terminates the search. The finite product of these branching bounds proves the claim.

## Counts through actual crossing number

For the fixed tree and all nontrivial inputs the chosen prime branch is a connected summand of the output. Each summand of a unit is a unit, because spans add and a monomial knot polynomial is one. A diagram for \(X\) with \(m\) crossings costs at most \(2m\) crossings after writhe correction. Each copy through \(r_i\) strands costs at most \(2r_i^2m\), plus fixed exterior cost. By Lackenby's connected sum inequality, in the [form used in Round 10](../jones-moment-10/universal.md), there are fixed integers \(a\ge1,\ A\ge2\) giving
\[
                       c(Q(X))\le a+A c(X).
\]
For example one can multiply the whole diagram bound by 152. This uses no monotonicity or additivity of minimum crossing number.

Under the first hypothesis of Theorem 2 use \(X=K^{\#m}\), \(m\ge1\). These give distinct prime multisets by prime decomposition, and have cost at most \(m c(K)\). The inverse bound proves \(U_N\gg N\).

In fact, include the constant monomial 1 along with all the monomials of (2). Let \(\mathcal H\) consist of the knots \(H\) satisfying every equality between two of these monomials that holds on \(K\). The grouped coefficient conclusion for \(G-1\) gives \(V_{F(H)}=1\) for every \(H\in\mathcal H\). This class is closed under connected sum by multiplicativity, and under mirroring by simultaneous variable inversion. It includes any knot with the same relevant colors as \(K\). If \(H_1,\ldots,H_r\) in this class have linearly independent multiplicity vectors of prime factors modulo reversal over \(\mathbb Q\), take sums with \(1\le n_i\le M\) copies of \(H_i\) for each \(i\). There are \(M^r\) distinct multisets, at cost \(O(M)\) with the list fixed. The inverse bound gives \(U_N\gg N^r\). Taking \(K\) and its mirror proves the chiral prime case. If arbitrarily large finite ranks occur, the prime count beats every fixed power. The hypothesis on \(K\) alone supplies rank one, and rank two in the chiral prime case.

Now assume every nontrivial unit maps to a unit and at least one exists. This includes the nonlocal case of Theorem 1 by the twisting lemma. Write \(p(n)\) for the prime-unit count identifying reversals and mirrors. It already grows at least linearly by the powers argument. Given any multiset of \(k\) such primes through cost \(x\), use its connected sum as \(X\). The inverse bound yields a constant \(D\) with
\[
             p(a+A k x)\ \ge\ D^{-1}\binom{p(x)+k-1}{k}.
\]
For completeness let \(L(n)=\log p(n)\). First take a large fixed \(k\) with \(k>(2Ak)^{3/4}\), and iterate \(n\mapsto a+Akn\) starting where \(L(n)>\log(Dk!)/(k-1)\) and \(a\le Akn\). The recurrence gives \(L(n)\gg n^{3/4}\) on this sequence and by monotonicity between successive values. Next take \(x=\lceil(\log n)^2\rceil\), \(k=\lfloor(n-a)/(Ax)\rfloor\). Since \(\log k/L(x)=O((\log n)^{-1/2})\),
\[
            \frac{L(n)}n\ge
            \frac{L(x)}{Ax}\left(1-O((\log n)^{-1/2})\right).
\]
Iterate to a large fixed threshold. The product of error factors is bounded below since \(x\le\sqrt n\) and the errors form a geometric upper bound in reverse order. The number of steps is at most \(\log^* n+O(1)\). Indeed if \(M_{i+1}=\exp M_i\) with \(M_0\) large, one step takes an argument at most \(M_{i+1}^3\) to at most \(9M_i^2+1\le M_i^3\). This proves the near-exponential bound by the recursion of [Trial 16, §2](../../Detection_6/jones-trial-16/satellite.md).

Finally suppose Theorem 1 applies and an even slot remains in the nonsplit part. Fix every odd input to the seed unit from the twisting lemma and let the common even input be any nontrivial \(Y\). By parity the output is a unit. Apply the inverse bound at a prime branch containing the even slot. Use the exponentially many two-bridge knots \(Y\) of bounded bridge and linear diagram cost from [Round 10](../jones-moment-10/inversion.md). Their unoriented prime multisets distinguish them up to bounded choices. The whole output has bounded bridge by running each fixed number of parallels along a bounded-bridge presentation with framing turns in monotone braid boxes. In particular the two-bridge inputs have the four-plat presentations of the cited construction. With the odd inputs fixed, the knot before the even insertions has zero linking with each even axis. The linking is unchanged by the odd insertions. Take a fixed Seifert surface for that knot and tube off opposite-sign intersection points along each even axis. This gives a fixed surface in their exterior. It remains an embedded spanning surface after insertion, bounding the genus uniformly. Genus additivity and bridge additivity minus one bound the corresponding prime summands. The crossing estimate and inverse bound now give exponential growth as stated.

## Rotor test and limits

For the original idea, suppose an order-three, four or five rotor carries a cyclic array of unlinked companion slots and its complement contains no slots. Suppose inserting any common input \(X\) gives a connected sum of \(m\) copies of \(X\) up to traversal reversals, and the rotated array is a rotor for every input. The [rotor theorem recalled in Round 10](../jones-moment-10/rotor.md) gives \(V_{F(X)}=V_X^m\) on the flipped side. The trefoil independence argument then gives \(G=z_2^m\), forcing \(m=d\) by (2). Thus if the flipped array is nonlocal it already supplies nontrivial units by twisting with no input knot. A local array gives only connected sums with the fixed factor \(F(U)\). In particular a nontrivial new fixed factor would itself be a unit.

There is also a short obstruction to the initial word search. Suppose \(n\) companion labels form one free orbit under a cyclic shift \(g\) of order \(n\), preserving the signs. Each rotor arc has freely reduced word \(g^i w\), with each \(i\) used once, read with sign \(\epsilon_i=\pm1\) according to traversal. If the cyclic product freely reduces to a word with each label occurring once, \(l=|w|\) is odd. Each label occurred \(l\) times before reduction, and its parity is preserved. No cancellations across two equally named ends of different arcs are possible, since distinct shifts of the first letter, or of the last, are distinct. Across opposite ends the first cancellation fixes a unique relative shift. At most \((l-1)/2\) letters can cancel at this seam, because a longer overlap would identify a shifted middle letter with an inverse middle letter, impossible by the signs. This bound holds at every seam up to a putative first disappearance of a block, so no block can disappear. For \(l>1\) final length \(n\) forces maximum overlap at every seam. Thus the traversal signs are all equal and the shifts advance by a constant. The flip negates traversal signs and replaces indices by \(i\mapsto c-i\) for a fixed \(c\). It preserves all these overlaps by reversing the order of the two inverted words at the corresponding seam up to a common shift. One middle letter remains in every block, again giving each label once. The case \(l=1\) is immediate. This is a test of free reduction only. It gives no geometric isotopy of embedded strands.

The one-slot estimates in [Trial 16](../../Detection_6/jones-trial-16/satellite.md), the [Trial 22 comparison pair](../../Detection_7/jones-trial-22/b.md), the [Trial 25 Wronskian](../../Detection_7/jones-trial-25/01/forward.md), and the [three-strand filling geometry](../jones-moment-10/jsj.md) are inherited. The additions here are the parity constraint on repeated slots, the one-pair criterion, the simultaneous positive-twist seed argument, and recovery of the repeated input's prime multiset despite merging composing vertices. For checks at the boundaries, a keychain of meridians on the unknot satisfies the polynomial identity and is local. A split even slot never gives new types. Two parallel twist circles with opposite counts can cancel by the annulus transfer, so the common sign in the seed argument matters. The test also uses the same companion up to reversal. A mirror changes its polynomial by variable inversion and is outside (2) unless included in the fixed exterior.

For an arbitrary nontrivial unit \(K\) there is no proof here that any nonlocal system satisfies the theorem's certificate, or that \(K\) itself gives any successful large-power presentation. The formal substitution \(z_2=1\) with the other variables free is stronger than the value on the actual colors of one knot. If the pattern is constructed using the unknown knot, the seed argument still depends on that pattern. This leaves both detection and the unconditional implication from one unit to infinitely many prime units unresolved. The counts concern the absolute population of hypothetical units under the stated conditions and give no improvement in the relative distribution bounds of Papers I–VI.
