# A common zero that excludes every knot closure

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

The final $L^2$ preserves zero. Gluing any complementary tangle pairs its bracket vector linearly with this zero vector. Writhe normalization is invertible. Consequently **every knot $J$ containing this tangle satisfies $V_J(30)=0$ modulo 97**. Equivalently $V_J$ belongs to the proper ideal $(97,t-30)$.

## A test for a possible global argument

Remove one crossing ball from a diagram and write the exterior bracket as $aI+bE$. Strip a power of $z$ separately from each nonzero entry to obtain polynomials in $t$. A common nonzero root over a finite field forbids a unit at this cut by the same gluing argument. The field and root may depend on the cut.

Here are the counts for the two [specific diagrams from Note 17](../jones-moment-17/curvcheck.py#L10). Positions start at one.

| Diagram | Cuts with a common nonzero root | One witness (position, characteristic, value of $t$) |
| --- | ---: | --- |
| $K14n10510$ | 11 of 14 | $(1,31,2)$ |
| $K14n21881$ | 7 of 14 | $(1,163,64)$ |

For each hit the program verifies a common root by direct substitution. Each miss has integral resultant of absolute value one, which gives a Bézout identity over the integers. These two diagrams have curvatures $-96$ and $96$. Neither tests the zero-curvature requirement on a hypothetical prime exception.

The next experiment is to look for a minimum diagram of a nontrivial prime of determinant one and zero curvature for which every crossing complement fails this test. Such a diagram would disprove the proposed assertion for **every** minimum diagram. If the assertion holds in general, a prime Jones unit is impossible. Restricting the cuts matters. Allowing a ball to isolate the whole knot on a single strand would simply put its Jones polynomial into the test.

Run `python3 -I jones-moment-26/check_cuts.py` from the prototype directory. The [script](check_cuts.py) uses the standard library and the original Note 17 bracket code.
