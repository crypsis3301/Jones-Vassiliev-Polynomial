# Exponential reduced Khovanov rank for the approximation families

**Verdict.** The strategy in [rank.md](rank.md) works with the indicated choice among three stack lengths. One must check the determinant of the two-component cap closure of the **rotated** tangle. The resulting estimate concerns the dimension of actual reduced Khovanov homology over $\mathbb F_2$. It holds simultaneously with the conclusions of [the depth review](depth-review.md) on subfamilies of the same exponential counts. All these examples have nonconstant Jones polynomial. This gives no exclusion of a hypothetical nontrivial Jones unit in [the original target](target.md).

I read the proposed proof and the [word](word-review.md), [pattern](pattern-review.md) and [depth](depth.md) arguments before reconstructing this step. The baseline is the checkout at `9886e08473f894aaa4a4941c458e15037a510631` and Notes 08–10. I take the construction, minimal crossing bounds and multiplicity estimates from those reviews. The theorem numbers below refer to the linked preprints.

## Quantitative statement

Use a fixed target $K$ and the pattern $P$ chosen below. For an alternating companion $H$ set $B=H\#H^r$, with $r$ denoting orientation reversal, and $J=P(H)$. Write $L_E$ for the link obtained by capping the two top ends and the two bottom ends of the rotated tangle $E$. Let $D_E=\det L_E$. Then $D_E>0$ and
$$
 \dim_{\mathbb F_2}\widetilde{Kh}(J)
 \ \ge\ \dim_{\mathbb F_2}\widehat{HF}(\Sigma_2(J))
 \ \ge\ \det J + \frac{D_E}{2}\big(\det B-|\sigma(B)|-1\big).       \tag{1}
$$
Here $\det J=\det K$. The estimate also applies when the correction term is zero.

For every sufficiently large $N$, retain the following many prime types up to reflection and reversal in the crossing interval $N<c(J)\le N+O_K(1)$, keeping the other tests in the depth review.

| Companion $H$ | Number retained, at least | Reduced mod-two rank of each, greater than |
| --- | ---: | ---: |
| $C$ | $\exp(.08N)$ | $\exp(.16N)$ |
| $C\#(-C)$, with the ribbon concordance | $\exp(.038N)$ | $\exp(.157N)$ |

The constants follow from using the two occurrences of the variable positive word. A simpler proof with smaller rates appears at the end.

## The two fillings and the lifted knot

The cover of the parallel tangle is the exterior $X_B$ of $B$. Here are two ways to see its marking.

* Cap the parallel strands in the other ball. The result is the boundary of a strip following the long knot $H$, extended by the two short caps to an embedded disk $D$. In the cap ball use the ordinary core arc joining the cap midpoints. More precisely, model the cap ball with its two trivial arcs as $(D^2,\{a,b\})\times I$ and take $[a,b]\times\{1/2\}$. Its preimage is the core of the solid torus given by the annulus cover of $D^2$ times $I$. Choose the caps in a collar and $D$ meeting the cap ball only in their small cap disks, so the interior of the core arc is disjoint from $D$ and the arc completes the strip centerline by the trivial return path. Cutting $S^3$ open along $D$ gives a ball. Two copies glued crosswise along the disk faces form the branched cover $S^3$. The doubled disk is a separating sphere, and the lifted core meets it in just the two endpoints. In each ball close the corresponding proper arc along the disk face using the strip centerline. Pushing the return path slightly into that ball identifies its knot with $H$. Both copies carry the orientation induced by the base, so neither summand is reflected. Following the lifted core uses the two arcs in opposite directions, giving $H\#H^r$. Deleting the cap solid torus gives $X_B$.
* Equivalently, a closed tubular neighborhood of the long arc in its ball is $D^2\times I$ containing the two parallel branch arcs as $\{\pm a\}\times I$. Its exterior is the ordinary knot exterior with the collar at the trivial return arc removed. The strip joining the two branches lies inside this neighborhood, so the cover over the exterior is two disjoint copies. The middle piece is an annulus times $I$, meeting these copies in its two side annuli. Each is meridional on its copy. Joining along the resulting thickened meridional annulus is exactly the connected-sum decomposition of $X_B$. The lift of a circle enclosing both ends on the top disk consists of two parallel meridians.

Thus the slope on $X_B$ of the cap filling is the meridian $\mu$. Write $\lambda$ for the preferred longitude of $B$. The actual branched cover is $X_B\cup Y$ with $Y$ the cover of $E$, identifying the two marked boundary tori. Under this identification **$Y(\mu)=\Sigma_2(L_E)$**. The filling of $Y$ by the trivial parallel pair, which gives $\Sigma_2(K)$, uses the other pairing. We need no choice of diagrammatic convention to identify the latter slope with a specific pair of integers.

## Choosing the pattern

Write $d=-A^2-A^{-2}$. For a through summand with bracket $bI+ce$ put $a=b+dc$. Its two-cap closure has reduced bracket $a$. In a stack $a,b$ multiply separately. For each prime-factor summand the closure is a knot, so $a$ is nonzero at $\zeta=e^{\pi i/4}$ and at $1$. At $\zeta$, $d=0$ gives $b=a$. At $1$ the same equality follows from the straight pairing, by [the pattern calculation](pattern-review.md). Let $R$ be the product of $b/a$ over these summands, or $1$ for the empty stack.

With $\ell$ further copies of $S$, let $a_\ell$ denote the total cap value and $F_\ell=R\rho^\ell$ the ratio, where $\rho=A^{-4}+A^8-A^{12}$. Rotation exchanges the two planar pairings. Hence the identity coefficient of $E$ is
$$
 f_\ell=a_\ell(1-F_\ell)/d .
$$
The unknot closures of $S$ ensure $a_\ell$ is nonzero at both evaluation points. Since $\rho(1)=\rho(\zeta)=1$, $\rho'(1)=-8$ and $\zeta\rho'(\zeta)=24$, at most one $\ell$ kills $F'_\ell(1)$ and at most one kills $F'_\ell(\zeta)$. Choose $\ell\in\{3,4,5\}$ avoiding both. This retains the required simple zero of $f_\ell$ at $1$. At $\zeta$, the simple zero of $d$ gives
$$
 f_\ell(\zeta)=-a_\ell(\zeta)\,F'_\ell(\zeta)/d'(\zeta)\ne0 .
$$
The reduced cap evaluation on $xI+ye$ is $x+dy$. Thus $D_E=|f_\ell(\zeta)|>0$, since writhe corrections have modulus one. This uses the usual [link determinant evaluation at $-1$, §3](https://arxiv.org/pdf/math/0611025#page=4) and [branched-cover homology formula, §3](https://arxiv.org/pdf/math/0309170#page=8). With no prime factors the computation gives $D_E=6\ell$, a check on the two different closures. Five copies are harmless for the stack topology and all fixed-pattern estimates.

## A transverse component and the coefficient of the bound

Since $Y(\mu)$ is a rational homology sphere, $Y$ is a rational homology solid torus. Indeed filling kills at most one rational first-homology generator, and $b_1(Y)\ge 1$ by its torus boundary. Let $\eta=p\mu+q\lambda$ be its primitive rational longitude in the common torus. Then $q\ne0$ by the cap test. Also $p\ne0$ because $X_B\cup Y$ is the branched cover of a knot, hence a rational homology sphere, and $\lambda$ dies in $X_B$.

Write $H_1(Y)=\mathbb Z\oplus T$, $t=|T|$, and let $n$ be the order of the image of $\eta$ in $T$. Then $n\eta$ is the integral homological longitude. In a basis $\eta,\beta$ the image of $\beta$ in the free quotient has absolute value $n$. In fact if that value is $b$, the cokernel of $H_1(\partial Y)\to H_1(Y)$ has order $bt/n$. This cokernel is $H_1(Y,\partial Y)\cong H^2(Y)$ of order $t$, by duality and universal coefficients. Therefore
$$
 D_E=nt|q|,\qquad \det J=nt|p|.                                  \tag{2}
$$
For the second identity, Mayer–Vietoris eliminates the free meridian generator of $H_1(X_B)$, leaving $H_1(Y)$ modulo the image of $\lambda$.

Use Hanselman–Rasmussen–Watson, [Corollary 6.6](https://arxiv.org/pdf/1604.03466#page=60). Forgetting the puncture, each component of the immersed multicurve of $Y$ is homologous to a multiple of $n\eta$, and for each of the $t$ absolute $\operatorname{Spin}^c$ structures the oriented sum represents $n\eta$ up to sign, with multiplicities. Consequently there is a component transverse in homology to $\mu$ in each such structure. This avoids drawing conclusions about a component merely from nonzero filling Floer homology. The elliptic involution in one convention for the pairing changes both signs and preserves all absolute intersections.

## The exact figure-eight count

The knot $B$ is alternating since reversal, reflection and connected sum preserve alternation. By [Ozsváth–Szabó, Theorem 1.3](https://arxiv.org/pdf/math/0209149#page=6), in Alexander degree $i$ its hat knot Floer homology is free, concentrated in Maslov degree $i+\sigma(B)/2$, of rank the absolute Alexander coefficient. The signed Euler characteristic then gives total mod-two rank $\det B$. In particular $B$ is thin with $2|\tau(B)|=|\sigma(B)|$.

The proof of [Petkova, Theorem 4 and §§3.1–3.2](https://arxiv.org/pdf/0911.2679#page=11) splits the thin complex into a single staircase contributing $2|\tau(B)|+1$ generators in the vertical column and squares contributing four apiece. [Figure 4 there](https://arxiv.org/pdf/0911.2679#page=13) performs the conversion to the bordered module separately on each summand. Each square becomes one loop, with no joining arrows to the other summands. The [curve conversion, Propositions 17–18 and the paragraph following](https://arxiv.org/pdf/1810.10355#page=12) identifies these as simple figure eights around adjacent lifts of the puncture in the meridional direction. Thus counted with multiplicity there are exactly
$$
 e_B=\frac{\det B-|\sigma(B)|-1}{4}                               \tag{3}
$$
such components besides the distinguished component of class $\pm\lambda$. [Hanselman, §§2.2–2.4 and Figures 3–5](https://arxiv.org/pdf/1906.06773#page=7) gives the cylinder convention, in which a simple figure eight has four intersections with the line through the punctures and two vertical segments when pulled tight. A parallel meridian **avoiding** the punctures used for a Dehn filling is a different test.

## Gluing

Use [HRW, Theorem 1.2](https://arxiv.org/pdf/1604.03466#page=2) with [Lemma 4.8 and Corollary 4.10](https://arxiv.org/pdf/1604.03466#page=44). The ungraded rank adds over component pairs. On incommensurable primitive curves it is geometric intersection number times the product of local-system dimensions. Multiple covers may be absorbed into the dimension of the corresponding local system. In particular the estimate below does not require trivial local systems on $Y$.

For the distinguished component on the knot side, algebraic intersection with the nonzero homology classes on the $Y$ side, taking absolute values before summing, gives at least $nt|p|$. The pairs used are incommensurable by $p\ne0$.

For a simple figure eight $F$ on the knot side and a curve $\gamma$ of nonzero homology on the other side we claim
$$
 i(F,\gamma)\ \ge\ 2\,|[\gamma]\cdot\mu| .
$$
These curves are incommensurable because $[F]=0$. A lift of $F$ in $\mathbb R^2\setminus\mathbb Z^2$ is a **closed** loop with nonzero opposite winding numbers at punctures $z,z+\mu$. This property persists through free homotopy, up to a simultaneous translation. It also shows that $F$ is primitive since a proper power of a null-homologous loop would have divisible winding numbers.

Take generic representatives and smooth all self-crossings of $\gamma$ compatibly with orientation, in disks missing $F$. This preserves homology and the total number of intersections with $F$. Discard the null-homologous simple curves. Each remaining simple curve $c$ can be straightened on the filled torus by an ambient isotopy, carrying the puncture and $F$ along. The lift of this isotopy commutes with integer translations and preserves winding numbers. The lifted parallel lines of $c$ separate the two punctures by exactly $|[c]\cdot\mu|$ lines, since $[c]$ is primitive. For each separating line the lifted $F$ must visit both sides, or its winding number about the puncture on the missed side would vanish. It therefore crosses the line at least twice. Each crossing contributes an intersection on the torus counted on the parameter circle of $F$. Summing over $c$ and using the triangle inequality proves the claim.

Sum over all nonzero classes of the $Y$ curves using Corollary 6.6. Each figure eight contributes at least $2nt|q|$. Adding the distinguished contribution gives $nt|p|+2nt|q|e_B$, as in (1)–(3). For the Khovanov inequality use [Ozsváth–Szabó, Theorem 1.1 and the ensuing inequality](https://arxiv.org/pdf/math/0309170#page=2), whose spectral sequence begins at reduced mod-two Khovanov homology of the mirror. Mirror duality preserves total dimension.

An independent shortcut to the exponential term is [HRW, Theorem 7.15](https://arxiv.org/pdf/1604.03466#page=71), pinching $Y$. The two pieces are rational homology solid tori with rational homology sphere union, so the glued rank is at least $nt$ times the rank of $p/q$ surgery on $B$. [Hanselman, Figure 4 and Proposition 15](https://arxiv.org/pdf/1906.06773#page=12) give at least $2|q|e_B$ for that surgery, because each simple figure eight contributes two vertical segments. Here $p\ne0$ and $q\ne0$ are both checked above.

## Exponential rates

Let $a=1,2$ denote the number of copies of $C$ or its reversed mirror in $H$. Then $\det B=y^{2a}$ for $y=\det C$ and $|\sigma(B)|\le 2a\,c(C)=O_K(N)$ by a Seifert surface from the diagram. It suffices to bound $y$ from below on almost all words.

For $g=LRRR\,u\,LLLL$ in [the positive braid identity](word-review.md), the word $P_+$ has the factorization
$$
 P_+=LRRR\,u\,A\,u^*\,LLR,\qquad
 u^*=\operatorname{swap}_{L,R}(\operatorname{reverse}(u))
$$
with $A$ positive. Indeed the sign changes internal to $W$ have total half-twist exponent zero. The last transition from $R^4$ to the start of the inverse suffix consumes one of its four initial $L^{-1}$ letters. After omitting the final $L^{-1}$ of $g^{-1}$, the unconsumed suffix becomes $R^3 u^* L^3$ when the half twist passes through. The last $L$ changes to $R$ on removing the half twist. This works at the level of individual letters even if boundary runs of $u$ merge.

Use the positive shear matrices in the word review. Let $M$ be the matrix of $u$, $A_0$ that of $A$, and $S$ the sum of the entries of $M$. Transposition interchanges the generators, so
$$
 y=(1,4)M A_0 M^{\mathsf T}(1,3)^{\mathsf T}
 \ \ge\ (1,1)M M^{\mathsf T}(1,1)^{\mathsf T}
 \ \ge\ S^2/2 .
$$
Here $A_0\ge I$ entry by entry. The vectors $M(1,1)^{\mathsf T}$ recover $u$ by subtracting the smaller entry from the larger until equality. At most $O(2^{.998m})$ such positive integer pairs have sum below $2^{.499m}$. Among $2^{m-8}$ words this removes an exponentially small fraction. Every retained one has $y\ge2^{.998m-1}$. Hence
$$
 \log\dim_{\mathbb F_2}\widetilde{Kh}(J)
 \ \ge\ 1.996\,a\,m\log 2-O_K(1).
$$
Use $m>.119N$ for $a=1$ and $m>.057N$ for $a=2$. The two resulting coefficients exceed $.16$ and $.157$. The retained counts survive the same bounded multiplicities and optional deletions as in [the depth review](depth-review.md). A shorter argument uses only that $0<x<y$ and the $2^{m-8}$ fractions are distinct. At most $O(2^{.998m})$ have $y<2^{.499m}$, which already gives rates $.08$ and $.078$ for the ranks.

As a finite check, `python3 -IB jones-moment-11/rk11_check.py` uses [the depth script](dep11_check.py) to obtain the signed shears and recovers the positive word by Euclidean subtraction. [The check](rk11_check.py) passed 1,838 conjugates including empty $u$, merged boundary runs and multiple choices of the second commutator branch. It checks the factorization, the injectivity of $M(1,1)^{\mathsf T}$ and the determinant bound. The Floer conclusions use the proof above.
