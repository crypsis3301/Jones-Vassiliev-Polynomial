# Repeated integral factors of the Jones polynomial

[Paper VIII](integral-factors.pdf) · [TeX](integral-factors.tex) · [Exact checks](verify_factors.py) · [Independent review](referee.md) · [Research state](STATE.json)

Count oriented nontrivial knot types through **minimum crossing number** $N$. For some $\tau,b>0$ and every sufficiently large $N$, all but a fraction at most $e^{-bN}$ satisfy

$$
 (1+t^2-t^6)^{\lceil\tau N\rceil}\mid V_K(t)
 \qquad\text{in }\mathbb Z[t^{\pm1}].
$$

The estimate holds separately for all types, primes, determinant-one types and determinant-one primes, with population-dependent constants. Each of the two real roots near $\pm1.15096$ has at least this multiplicity. Thus the Mahler measure is at least exponential in $N$ outside an exponentially small fraction. This is an integral factor theorem with a specified complex zero. The divisibility in [Paper VII](../jones-moment-25/all-knots.pdf) was by powers of ideals with finite residue fields.

* [Theorems 1–2, page 1](integral-factors.pdf#page=1) allow any finite selection of the factors $P_n=1+t^2-t^{n+1}$ for fixed $n\ge5$ coprime to six, and their reciprocals. After imposing the fixed tests of VII, take the indices in a suitable progression depending on the tests. The constants need not be uniform as the list grows.
* [Corollary 3 and Theorem 4, page 2](integral-factors.pdf#page=2) give high-multiplicity zeros on both sides in every fixed disk meeting the unit circle, and linearly many sign changes among coefficients of exponentially large magnitude. [Corollary 5, page 3](integral-factors.pdf#page=3) puts the coefficients in two linear end intervals exponentially below the maximum.
* [Sections 2–4, pages 3–7](integral-factors.pdf#page=3) construct a ball with two strings forcing the indicated factor under every closure to a knot. For $n=5$ it has a 35-crossing drawing. The orientation of the ambient ball matters. Mirroring gives the reciprocal factor.
* [Sections 5–7, pages 7–11](integral-factors.pdf#page=7) recognize each inserted ball as a whole subtree, control its packing under the preparations of VII, and prove the probability estimate. The last paragraph includes conditioning by initial Taylor agreement of logarithmic length.

**Detection and prime finiteness remain open.** A single prime exception and all its connected powers still fit the bound on the exceptional fraction. There is no stronger absolute bound for that set here.

## Checks and exploratory work

The [algebra](roots-audit.md), [topology](tree-audit.md), [coefficient estimates](sign-audit.md) and [integrated proof](referee.md) received separate model reviews using the stated inputs from the earlier papers. No external peer review, formal verification or priority claim is implied. The stronger estimates beyond the manuscript in the coefficient review, the [reflected cut calculations](arith.md) and the [geometry](geo.md) and [odd-color arguments](geo-all.md) are research leads outside the integrated paper.

The [crossing experiment](census.md) and [audit](census-audit.md) concern a possible deterministic detection theorem. A qualifying prime has determinant one and zero curvature as defined in [Note 17](../jones-moment-17/curvature17.pdf). Every qualifying diagram retained in the scan had a crossing exterior with a common nonzero finite-field root. The count is conditional on the census, tabulated entries and screening procedure. It covers one minimum diagram per qualifying prime through 18 crossings, plus a nonrandom sample at 19. It neither tests every minimum diagram nor gives an existence proof in general.

The [opening calculation](opening.md) is reproduced below. Run the following in this directory for the local checks. The last two checks use files of Notes 15 and 17. The full census instructions are in the crossing experiment.

~~~sh
sha256sum --check SHA256SUMS
python3 -I verify_factors.py | cmp - factors-check.txt
python3 -I check_cuts.py
python3 -I census.py
mkdir -p build
for pass in 1 2 3
do
    pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode -output-directory=build integral-factors.tex
done
~~~

## A common zero that excludes every knot closure

This calculation strengthens the example in [Note 17, §20](../jones-moment-17/curvature17.tex#L1041). Its distinguished closure has determinant one, zero curvature and Jones span 18. The norm argument there excludes all rational fillings with Jones polynomial one. The calculation below excludes **every complementary tangle that produces a knot**. A general detection theorem remains open.

## The calculation

Use the conventions of Note 17. Set $z=A^{-2}$, $t=z^2$ and $d=-z-z^{-1}$. The two basis tangles are $I$ and $E$, with $I$ the identity and $E^2=dE$. All bracket vectors are taken up to an invertible monomial. Work modulo 97 with $z^2=30$, so $z^{-1}=55z$ and $d=41z$. We may take $A$ in a finite extension.

For the example in Note 17 write

$$
B=U^{-5}L^{-1}\big(R(2,1)R(3,1)\big),\qquad
T=L^2\big((LB)(L^{-3}D)\big).
$$

Here $D$ is the fourth crossing complement in the specified diagram of $K14n21881$. Its two coefficients are given explicitly in Note 17. To check the reduction, start with

$$
R(2,1)=(37z,1),\quad R(3,1)=(57z,1),\quad D=(93z,-1).
$$

In coordinates $aI+bE$ the operations are

$$
U^{\pm1}(a,b)=(a,z^{\pm1}a-z^{\pm2}b),\qquad
L^{\pm1}(a,b)=(z^{\mp1}b-z^{\mp2}a,b).
$$

Multiplication gives $B=(69,12z)$ and hence

$$
LB=12zE,\qquad L^{-3}D=dI-E,\qquad
(LB)(L^{-3}D)=12z(dE-E^2)=0.
$$

The final $L^2$ preserves zero. Gluing any complementary tangle pairs its bracket vector linearly with this zero vector. Writhe normalization is invertible. Consequently **every knot $J$ containing an orientation-preserving copy of this tangle satisfies $V_J(30)=0$ modulo 97**. Equivalently $V_J$ belongs to the proper ideal $(97,t-30)$. A mirror copy gives the inverse value $55$ instead of $30$.

## A test for a possible global argument

Remove one crossing ball from a diagram and write the exterior bracket as $aI+bE$. Strip a power of $z$ separately from each nonzero entry to obtain polynomials in $t$. A common nonzero root over a finite field forbids a unit at this cut by the same gluing argument. The field and root may depend on the cut.

Here are the counts for the two [specific diagrams from Note 17](../jones-moment-17/curvcheck.py#L10). Positions start at one.

| Diagram | Cuts with a common nonzero root | One witness (position, characteristic, value of $t$) |
| --- | ---: | --- |
| $K14n10510$ | 11 of 14 | $(1,31,2)$ |
| $K14n21881$ | 7 of 14 | $(1,163,64)$ |

For each hit the program verifies a common root by direct substitution. Each miss has integral resultant of absolute value one, which gives a Bézout identity over the integers. These two diagrams have curvatures $-96$ and $96$. Neither tests the zero-curvature requirement on a hypothetical prime exception.

The [search](census.md) looked for a minimum diagram of a nontrivial prime of determinant one and zero curvature for which every crossing complement fails this test. Such a diagram would disprove the proposed assertion for **every** minimum diagram. Even the existence of one successful cut in **some** minimum diagram of each such knot would rule out prime Jones units. Restricting the cuts matters. Allowing a ball to isolate the whole knot on a single strand would simply put its Jones polynomial into the test.

Run `python3 -I jones-moment-26/check_cuts.py` from the prototype directory. The [script](check_cuts.py) uses the standard library and the original Note 17 bracket code.
